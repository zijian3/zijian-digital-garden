const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const repo = process.argv[2] || 'C:\\GenerativeGame\\GenerativeGame';
const author = 'wangweichao@autogame.ai';
const output = __dirname;

function git(args) {
  return execFileSync('git', args, {
    cwd: repo,
    encoding: 'utf8',
    maxBuffer: 128 * 1024 * 1024,
  });
}

function parseNumstat(lines) {
  return lines.flatMap((line) => {
    const match = line.match(/^(\d+|-)\t(\d+|-)\t(.+)$/);
    if (!match) return [];
    return [{
      added: match[1] === '-' ? null : Number(match[1]),
      deleted: match[2] === '-' ? null : Number(match[2]),
      file: match[3],
    }];
  });
}

function evidenceFiles(files) {
  const priority = (file) => {
    if (/\.(cpp|h|lua|py|js|ts|tsx)$/.test(file)) return 0;
    if (/^Tool\/Table\/.*\.json$/.test(file)) return 1;
    if (/\.(smap|scene\.json)$/.test(file)) return 2;
    if (/\.(uasset|umap)$/.test(file)) return 3;
    return 4;
  };
  const chosen = [...files]
    .sort((a, b) => priority(a.file) - priority(b.file) || a.file.localeCompare(b.file))
    .map((item) => path.basename(item.file));
  return [...new Set(chosen)].slice(0, 8).join('；');
}

const topicRules = [
  ['关卡与场景', /^(Content\/(Maps|SceneJsonExports)\/|Tool\/SceneMapEditor\/|Plugins\/SceneMapEditor\/)/],
  ['世界生成与生态', /^(Content\/(MapGen|Table\/BiomeMap)\/|Tool\/Table\/BiomeMap\/|Plugins\/BiomeGenerator\/)/],
  ['道具与放置物', /^(Content\/Table\/(Items\/DT_Items|DT_PlaceableItem)|Tool\/Table\/(Items\/DT_Items|DT_PlaceableItem))/],
  ['掉落与奖励', /(?:Drop|Reward|Rewards|掉落)/i],
  ['合成与配方', /(?:Composite|Recipe|Synthesize)/i],
  ['商店与价格', /(?:Store|PriceCalculator|ItemPrice)/i],
  ['装备与数值', /(?:Equip|ItemValueCalculator|AttributeCurve)/i],
  ['战斗与武器', /(?:AbilitySystem|CombatRule|Projectile|WeaponFramePivotFixer|Textures\/Weapon|Animations\/Weapon)/i],
  ['任务与流程', /(?:Quest|GlobalCondition|BossSummon|CalamityRift)/i],
  ['钓鱼与畜牧', /(?:Fishing|Livestock|Animals)/i],
  ['资源链路与Wiki', /(?:ResourceFlowGraph|Wiki)/i],
];

const raw = git([
  'log', '--all', `--author=${author}`, '--no-ext-diff', '--no-renames',
  '--date=short', '--format=%x1e%H%x1f%ad%x1f%P%x1f%s', '--numstat',
]);
const master = new Set(git(['log', 'master', `--author=${author}`, '--format=%H'])
  .trim().split(/\r?\n/));
const commits = raw.split('\x1e').filter(Boolean).map((record) => {
  const lines = record.trim().split(/\r?\n/);
  const [hash, date, parentText, subject] = lines.shift().split('\x1f');
  const parents = parentText.split(' ').filter(Boolean);
  let files = parseNumstat(lines);
  if (parents.length > 1) {
    files = parseNumstat(git(['diff', '--no-ext-diff', '--no-renames',
      '--numstat', parents[0], hash]).trim().split(/\r?\n/));
  }
  const binary = files.filter((item) => item.added === null).length;
  const directories = new Map();
  for (const item of files) {
    const pieces = item.file.split('/');
    const directory = pieces.slice(0, Math.min(pieces.length - 1, 3)).join('/') || '(root)';
    directories.set(directory, (directories.get(directory) || 0) + 1);
  }
  const topDirectories = [...directories.entries()]
    .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
    .slice(0, 3).map(([directory, count]) => `${directory} (${count})`);
  const snapshot = /^(index on|untracked files on|Codex worktree snapshot|!!UGit)/i.test(subject);
  const topics = topicRules.filter(([, expression]) => files.some((item) => expression.test(item.file)))
    .map(([name]) => name);
  return {
    hash, date, parents, subject, files, binary, topDirectories, snapshot, topics,
    evidence: evidenceFiles(files),
    onMaster: master.has(hash),
    added: files.reduce((sum, item) => sum + (item.added || 0), 0),
    deleted: files.reduce((sum, item) => sum + (item.deleted || 0), 0),
  };
});

function csv(value) {
  const text = String(value ?? '');
  return `"${text.replaceAll('"', '""')}"`;
}

function writeCsv(file, header, rows) {
  fs.writeFileSync(path.join(output, file),
    '\uFEFF' + [header, ...rows].map((row) => row.map(csv).join(',')).join('\r\n') + '\r\n',
    'utf8');
}

writeCsv('提交总表.csv',
  ['提交日期', '完整SHA', '原提交信息', '按路径推断的主题', '实际改动文件线索', '进入master', '快照类', '合并提交', '文件数', '二进制文件数', '文本新增行', '文本删除行', '主要目录'],
  commits.map((item) => [item.date, item.hash, item.subject,
    item.topics.join('；'), item.evidence, item.onMaster ? '是' : '否', item.snapshot ? '是' : '否',
    item.parents.length > 1 ? '是' : '否', item.files.length, item.binary,
    item.added, item.deleted, item.topDirectories.join('；')]));
writeCsv('提交文件明细.csv',
  ['完整SHA', '提交日期', '路径', '文本新增行', '文本删除行', '二进制文件', '进入master', '合并提交'],
  commits.flatMap((item) => item.files.map((file) => [item.hash, item.date,
    file.file, file.added, file.deleted, file.added === null ? '是' : '否',
    item.onMaster ? '是' : '否', item.parents.length > 1 ? '是' : '否'])));

const binaryCompanions = commits.flatMap((commit) => {
  const textFiles = new Set(commit.files.filter((file) => file.added !== null).map((file) => file.file));
  return commit.files.filter((file) => file.added === null).map((file) => {
    const table = file.file.match(/^Content\/Table\/(.+)\.uasset$/);
    const map = file.file.match(/^Content\/Maps\/.+\/([^/]+)\.umap$/);
    const candidates = [];
    let assetType = '其他资产';
    if (table) {
      assetType = '数据表资产';
      candidates.push(`Tool/Table/${table[1]}.json`);
    } else if (map) {
      assetType = '地图资产';
      candidates.push(`Content/SceneJsonExports/${map[1]}.scene.json`);
      candidates.push(`Tool/SceneMapEditor/Documents/${map[1]}.smap`);
      candidates.push(`Tool/SceneMapEditor/Documents/${map[1]}.smap.json`);
    }
    return [commit.hash, commit.date, file.file, assetType,
      candidates.filter((candidate) => textFiles.has(candidate)).join('；')];
  });
});
writeCsv('二进制资产与同提交文本关联.csv',
  ['完整SHA', '提交日期', '二进制资产路径', '资产类型', '同提交的对应JSON或场景文档'],
  binaryCompanions);

const monthly = new Map();
const touched = new Map();
const topics = new Map();
for (const commit of commits) {
  const month = commit.date.slice(0, 7);
  monthly.set(month, (monthly.get(month) || 0) + 1);
  for (const topic of commit.topics) topics.set(topic, (topics.get(topic) || 0) + 1);
  for (const file of commit.files) {
    const root = file.file.split('/').slice(0, 3).join('/');
    touched.set(root, (touched.get(root) || 0) + 1);
  }
}
const stats = {
  repository: repo,
  author,
  refs: 'git log --all',
  total: commits.length,
  onMaster: commits.filter((item) => item.onMaster).length,
  outsideMaster: commits.filter((item) => !item.onMaster).length,
  snapshots: commits.filter((item) => item.snapshot).length,
  merges: commits.filter((item) => item.parents.length > 1).length,
  fileChanges: commits.reduce((sum, item) => sum + item.files.length, 0),
  binaryChanges: commits.reduce((sum, item) => sum + item.binary, 0),
  binaryWithSameCommitCompanion: binaryCompanions.filter((row) => row[4]).length,
  monthly: Object.fromEntries([...monthly].sort()),
  topicCommitCounts: Object.fromEntries([...topics].sort((a, b) => b[1] - a[1])),
  topDirectories: [...touched.entries()].sort((a, b) => b[1] - a[1]).slice(0, 50),
};
fs.writeFileSync(path.join(output, '统计.json'), JSON.stringify(stats, null, 2) + '\n', 'utf8');
console.log(JSON.stringify(stats, null, 2));

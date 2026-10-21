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
  return {
    hash, date, parents, subject, files, binary, topDirectories, snapshot,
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
  ['提交日期', '完整SHA', '原提交信息', '进入master', '快照类', '合并提交', '文件数', '二进制文件数', '文本新增行', '文本删除行', '主要目录'],
  commits.map((item) => [item.date, item.hash, item.subject,
    item.onMaster ? '是' : '否', item.snapshot ? '是' : '否',
    item.parents.length > 1 ? '是' : '否', item.files.length, item.binary,
    item.added, item.deleted, item.topDirectories.join('；')]));
writeCsv('提交文件明细.csv',
  ['完整SHA', '提交日期', '路径', '文本新增行', '文本删除行', '二进制文件', '进入master', '合并提交'],
  commits.flatMap((item) => item.files.map((file) => [item.hash, item.date,
    file.file, file.added, file.deleted, file.added === null ? '是' : '否',
    item.onMaster ? '是' : '否', item.parents.length > 1 ? '是' : '否'])));

const monthly = new Map();
const touched = new Map();
for (const commit of commits) {
  const month = commit.date.slice(0, 7);
  monthly.set(month, (monthly.get(month) || 0) + 1);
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
  monthly: Object.fromEntries([...monthly].sort()),
  topDirectories: [...touched.entries()].sort((a, b) => b[1] - a[1]).slice(0, 50),
};
fs.writeFileSync(path.join(output, '统计.json'), JSON.stringify(stats, null, 2) + '\n', 'utf8');
console.log(JSON.stringify(stats, null, 2));

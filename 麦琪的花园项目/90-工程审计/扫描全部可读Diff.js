const fs = require('fs');
const path = require('path');
const readline = require('readline');
const { execFileSync, spawn } = require('child_process');

const repo = process.argv[2] || 'C:\\GenerativeGame\\GenerativeGame';
const output = __dirname;
const author = 'wangweichao@autogame.ai';
const selected = process.argv[3]?.startsWith('--only=')
  ? new Set(process.argv[3].slice('--only='.length).split(',')) : null;
const suffix = selected ? '.incremental' : '';

function git(args) {
  return execFileSync('git', args, { cwd: repo, encoding: 'utf8', maxBuffer: 16 * 1024 * 1024 });
}

function csv(value) {
  return `"${String(value ?? '').replaceAll('"', '""')}"`;
}

function writeCsv(name, header, rows) {
  fs.writeFileSync(path.join(output, name),
    '\uFEFF' + [header, ...rows].map((row) => row.map(csv).join(',')).join('\r\n') + '\r\n',
    'utf8');
}

function kind(file) {
  if (file.startsWith('Tool/Table/') && file.endsWith('.json')) return 'DataTable源';
  if (file.endsWith('.smap') || file.endsWith('.smap.json')) return '场景文档';
  if (file.startsWith('Content/SceneJsonExports/')) return '场景导出';
  if (/\.(cpp|h|lua|py|js|ts|tsx)$/.test(file)) return '代码';
  if (file.endsWith('.json')) return '其他JSON';
  return '其他文本';
}

function addLimited(set, value, limit = 1000) {
  if (value && set.size < limit) set.add(value);
}

function inspectLine(info, sign, content) {
  info[sign === '+' ? 'addedLines' : 'deletedLines']++;
  const trimmed = content.trim();
  if (info.kind === 'DataTable源' || info.kind === '场景文档' || info.kind === '场景导出' || info.kind === '其他JSON') {
    const property = trimmed.match(/^"([^"\\]+)"\s*:/);
    if (property) addLimited(info.keys, property[1]);
    const row = trimmed.match(/^"Name"\s*:\s*"([^"\\]*)"/);
    if (row) addLimited(sign === '+' ? info.addedNames : info.deletedNames, row[1]);
    const description = trimmed.match(/^"(?:Desc|description)"\s*:\s*"([^"\\]*)"/);
    if (description) addLimited(sign === '+' ? info.addedDescriptions : info.deletedDescriptions,
      description[1].slice(0, 100), 40);
  }
  if (info.kind === '代码' && sign === '+') {
    const symbol = trimmed.match(/(?:\b(?:def|function|class|struct)\s+([A-Za-z_][\w]*)|\b([A-Za-z_]\w*)::([A-Za-z_]\w*)\s*\()/);
    if (symbol) addLimited(info.codeSymbols, symbol[1] || `${symbol[2]}::${symbol[3]}`, 100);
  }
}

async function inspectCommit(commit) {
  const args = commit.parents.length
    ? ['diff', '--no-ext-diff', '--no-textconv', '--no-renames', '--no-color', '--unified=0',
      commit.parents[0], commit.hash, '--']
    : ['show', '--format=', '--no-ext-diff', '--no-textconv', '--no-renames', '--no-color',
      '--unified=0', commit.hash, '--'];
  const child = spawn('git', ['-c', 'core.quotePath=false', ...args], { cwd: repo, windowsHide: true });
  const fileMap = new Map();
  let current = null;
  let oldPath = null;
  let stderr = '';
  child.stderr.on('data', (chunk) => { stderr += chunk.toString('utf8'); });
  const reader = readline.createInterface({ input: child.stdout, crlfDelay: Infinity });
  for await (const line of reader) {
    if (line.startsWith('--- a/') || line === '--- /dev/null') {
      oldPath = line.startsWith('--- a/') ? line.slice(6) : null;
    } else if (line.startsWith('+++ b/') || line === '+++ /dev/null') {
      const file = line.startsWith('+++ b/') ? line.slice(6) : oldPath;
      if (!file) continue;
      const type = kind(file);
      current = fileMap.get(file) || {
        file, kind: type, addedLines: 0, deletedLines: 0, hunks: 0,
        keys: new Set(), addedNames: new Set(), deletedNames: new Set(),
        addedDescriptions: new Set(), deletedDescriptions: new Set(), codeSymbols: new Set(),
      };
      fileMap.set(file, current);
    } else if (line.startsWith('diff --git ')) {
      current = null;
      oldPath = null;
    } else if (current && line.startsWith('@@')) {
      current.hunks++;
    } else if (current && (line.startsWith('+') || line.startsWith('-'))
      && !line.startsWith('+++') && !line.startsWith('---')) {
      inspectLine(current, line[0], line.slice(1));
    }
  }
  const exitCode = await new Promise((resolve) => child.on('close', resolve));
  if (exitCode !== 0) throw new Error(`${commit.hash}: git diff exit ${exitCode}: ${stderr}`);
  return [...fileMap.values()];
}

function sample(values, limit = 8) {
  const array = [...values];
  return array.slice(0, limit).join('；') + (array.length > limit ? `（另${array.length - limit}项）` : '');
}

async function main() {
  const commits = git(['log', '--all', `--author=${author}`, '--date=short',
    '--format=%H%x1f%ad%x1f%P%x1f%s']).trim().split(/\r?\n/).map((line) => {
    const [hash, date, parents, subject] = line.split('\x1f');
    return { hash, date, parents: parents.split(' ').filter(Boolean), subject };
  }).filter((commit) => !selected || selected.has(commit.hash));
  const rows = [];
  const fileRows = [];
  for (let index = 0; index < commits.length; index++) {
    const commit = commits[index];
    const files = await inspectCommit(commit);
    const byKind = (type) => files.filter((file) => file.kind === type);
    const tableFiles = byKind('DataTable源');
    const codeFiles = byKind('代码');
    const sceneFiles = [...byKind('场景文档'), ...byKind('场景导出')];
    const nameSet = new Set(tableFiles.flatMap((file) => [...file.addedNames, ...file.deletedNames]));
    const keySet = new Set(tableFiles.flatMap((file) => [...file.keys]));
    const symbolSet = new Set(codeFiles.flatMap((file) => [...file.codeSymbols]));
    rows.push([
      commit.date, commit.hash, commit.subject, files.length,
      codeFiles.length, sample(codeFiles.map((file) => path.basename(file.file))),
      sample(symbolSet), tableFiles.length,
      sample(tableFiles.map((file) => path.basename(file.file))), sample(nameSet, 12),
      sample(keySet, 12), sceneFiles.length,
      sample(sceneFiles.map((file) => path.basename(file.file)), 12),
      files.reduce((sum, file) => sum + file.addedLines, 0),
      files.reduce((sum, file) => sum + file.deletedLines, 0),
    ]);
    for (const file of files) fileRows.push([
      commit.hash, file.file, file.kind, file.hunks, file.addedLines, file.deletedLines,
      sample(file.keys, 25), sample(file.addedNames, 25), sample(file.deletedNames, 25),
      sample(file.addedDescriptions, 5), sample(file.deletedDescriptions, 5),
      sample(file.codeSymbols, 20),
    ]);
    if ((index + 1) % 25 === 0 || index + 1 === commits.length) {
      process.stderr.write(`inspected ${index + 1}/${commits.length}\n`);
    }
  }
  writeCsv(`逐提交可读Diff审查${suffix}.csv`,
    ['日期', '完整SHA', '原提交信息', '可读改动文件数', '代码文件数', '代码文件', '新增代码符号',
      'DataTable源文件数', 'DataTable源文件', 'Diff出现的行ID', 'Diff出现的表字段',
      '场景文档及导出数', '场景文件', '实际新增文本行', '实际删除文本行'], rows);
  writeCsv(`逐文件可读Diff审查${suffix}.csv`,
    ['完整SHA', '路径', '类型', 'Diff片段数', '实际新增文本行', '实际删除文本行',
      'Diff出现的JSON字段', 'Diff新增的Name行', 'Diff删除的Name行',
      '新增描述样本', '删除描述样本', '新增代码符号'], fileRows);
  console.log(JSON.stringify({ commits: rows.length, readableFileDiffs: fileRows.length }, null, 2));
}

main().catch((error) => { console.error(error); process.exitCode = 1; });

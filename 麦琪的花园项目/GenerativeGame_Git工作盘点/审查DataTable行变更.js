const fs = require('fs');
const path = require('path');
const { execFileSync, spawn } = require('child_process');
const { isDeepStrictEqual } = require('util');

const repo = process.argv[2] || 'C:\\GenerativeGame\\GenerativeGame';
const output = __dirname;
const author = 'wangweichao@autogame.ai';
const zero = /^0+$/;

function git(args) {
  return execFileSync('git', ['-c', 'core.quotePath=false', ...args], {
    cwd: repo, encoding: 'utf8', maxBuffer: 64 * 1024 * 1024,
  });
}

function csv(value) {
  return `"${String(value ?? '').replaceAll('"', '""')}"`;
}

function writeCsv(file, header, rows) {
  fs.writeFileSync(path.join(output, file),
    '\uFEFF' + [header, ...rows].map((row) => row.map(csv).join(',')).join('\r\n') + '\r\n',
    'utf8');
}

function label(row) {
  for (const key of ['ItemName', 'DisplayName', 'EffectName', 'Desc', 'Description', 'Name']) {
    const value = row?.[key];
    if (typeof value === 'string' && value.trim()) return value.replace(/\s+/g, ' ').slice(0, 100);
  }
  return '';
}

function decodeJson(buffer) {
  if (buffer === null) return null;
  if (buffer[0] === 0xff && buffer[1] === 0xfe) {
    return JSON.parse(buffer.subarray(2).toString('utf16le'));
  }
  if (buffer[0] === 0xfe && buffer[1] === 0xff) {
    const bytes = Buffer.from(buffer.subarray(2));
    for (let i = 0; i + 1 < bytes.length; i += 2) [bytes[i], bytes[i + 1]] = [bytes[i + 1], bytes[i]];
    return JSON.parse(bytes.toString('utf16le'));
  }
  return JSON.parse(buffer.toString('utf8').replace(/^\uFEFF/, ''));
}

function rowMap(rows) {
  if (Array.isArray(rows)) {
    if (!rows.every((row) => row && typeof row === 'object' && 'Name' in row)) return null;
    const counts = new Map();
    return new Map(rows.map((row) => {
      const name = String(row.Name);
      const occurrence = (counts.get(name) || 0) + 1;
      counts.set(name, occurrence);
      return [occurrence === 1 ? name : `${name}#${occurrence}`, row];
    }));
  }
  if (rows && typeof rows === 'object') {
    return new Map(Object.entries(rows).map(([name, value]) => [name,
      value && typeof value === 'object' && !Array.isArray(value)
        ? { Name: name, ...value } : { Name: name, Value: value }]));
  }
  return null;
}

const commits = git(['log', '--all', `--author=${author}`, '--date=short',
  '--format=%H%x1f%ad%x1f%s']).trim().split(/\r?\n/).map((line) => {
  const [hash, date, subject] = line.split('\x1f');
  return { hash, date, subject };
});
const commitByHash = new Map(commits.map((commit) => [commit.hash, commit]));
const raw = git(['log', '--all', `--author=${author}`, '--raw', '--diff-merges=first-parent', '--no-abbrev', '--no-renames',
  '--format=%x1e%H', '--', 'Tool/Table']);
const entries = raw.split('\x1e').filter(Boolean).flatMap((record) => {
  const lines = record.trim().split(/\r?\n/);
  const hash = lines.shift();
  if (!commitByHash.has(hash)) return [];
  return lines.flatMap((line) => {
    const match = line.match(/^:[0-7]{6} [0-7]{6} ([a-f0-9]{40}) ([a-f0-9]{40}) [A-Z]\t(Tool\/Table\/[^\t]+\.json)$/);
    if (!match) return [];
    if (match[3].includes('/.claude/')) return [];
    return [{ hash, file: match[3], oldOid: match[1], newOid: match[2], oldDoc: null, newDoc: null }];
  });
});

const rowChanges = [];
const fileChanges = [];
const totals = new Map(commits.map((commit) => [commit.hash,
  { files: 0, added: 0, removed: 0, modified: 0, resaved: 0, errors: 0 }]));

function inspect(entry) {
  const result = totals.get(entry.hash);
  result.files++;
  let before;
  let after;
  try {
    before = decodeJson(entry.oldDoc);
    after = decodeJson(entry.newDoc);
  } catch (error) {
    result.errors++;
    fileChanges.push([entry.hash, entry.file, 0, 0, 0, 'JSON解析失败', error.message]);
    return;
  }
  const oldRows = rowMap(before || []);
  const newRows = rowMap(after || []);
  if (!oldRows || !newRows) {
    if (isDeepStrictEqual(before, after)) {
      result.resaved++;
      fileChanges.push([entry.hash, entry.file, 0, 0, 0, '结构相同，仅文本差异', '']);
    } else {
      fileChanges.push([entry.hash, entry.file, 0, 0, 0, '非Name行表结构变化', '']);
    }
    return;
  }
  let added = 0;
  let removed = 0;
  let modified = 0;
  for (const [name, row] of newRows) {
    if (!oldRows.has(name)) {
      added++;
      rowChanges.push([entry.hash, entry.file, name, '新增', Object.keys(row).join('；'), '', label(row)]);
    } else {
      const previous = oldRows.get(name);
      const keys = [...new Set([...Object.keys(previous), ...Object.keys(row)])]
        .filter((key) => !isDeepStrictEqual(previous[key], row[key]));
      if (keys.length) {
        modified++;
        rowChanges.push([entry.hash, entry.file, name, '修改', keys.join('；'), label(previous), label(row)]);
      }
    }
  }
  for (const [name, row] of oldRows) {
    if (!newRows.has(name)) {
      removed++;
      rowChanges.push([entry.hash, entry.file, name, '删除', Object.keys(row).join('；'), label(row), '']);
    }
  }
  if (!added && !removed && !modified) result.resaved++;
  result.added += added;
  result.removed += removed;
  result.modified += modified;
  fileChanges.push([entry.hash, entry.file, added, removed, modified,
    !added && !removed && !modified ? '结构相同，仅文本差异' : '行级变更', '']);
}

async function readBlobs() {
  const tasks = [];
  for (const entry of entries) {
    if (!zero.test(entry.oldOid)) tasks.push({ entry, side: 'oldDoc', oid: entry.oldOid });
    if (!zero.test(entry.newOid)) tasks.push({ entry, side: 'newDoc', oid: entry.newOid });
    if (zero.test(entry.oldOid) && zero.test(entry.newOid)) inspect(entry);
  }
  if (!tasks.length) return;
  const child = spawn('git', ['cat-file', '--batch'], { cwd: repo, windowsHide: true });
  let stderr = '';
  child.stderr.on('data', (chunk) => { stderr += chunk.toString('utf8'); });
  child.stdin.end(tasks.map((task) => task.oid).join('\n') + '\n');
  let pending = Buffer.alloc(0);
  let blobSize = null;
  let taskIndex = 0;
  await new Promise((resolve, reject) => {
    child.stdout.on('data', (chunk) => {
      try {
        pending = Buffer.concat([pending, chunk]);
        while (taskIndex < tasks.length) {
          if (blobSize === null) {
            const newline = pending.indexOf(10);
            if (newline < 0) break;
            const header = pending.subarray(0, newline).toString('ascii');
            const match = header.match(/^[a-f0-9]{40} blob (\d+)$/);
            if (!match) throw new Error(`Unexpected git cat-file header: ${header}`);
            blobSize = Number(match[1]);
            pending = pending.subarray(newline + 1);
          }
          if (pending.length < blobSize + 1) break;
          const task = tasks[taskIndex++];
          task.entry[task.side] = pending.subarray(0, blobSize);
          pending = pending.subarray(blobSize + 1);
          blobSize = null;
          if ((zero.test(task.entry.oldOid) || task.entry.oldDoc !== null)
            && (zero.test(task.entry.newOid) || task.entry.newDoc !== null)) {
            inspect(task.entry);
            task.entry.oldDoc = null;
            task.entry.newDoc = null;
          }
          if (taskIndex % 250 === 0) process.stderr.write(`read ${taskIndex}/${tasks.length} blobs\n`);
        }
      } catch (error) {
        child.kill();
        reject(error);
      }
    });
    child.on('error', reject);
    child.on('close', (code) => {
      if (code !== 0 || taskIndex !== tasks.length) {
        reject(new Error(`git cat-file exit ${code}; read ${taskIndex}/${tasks.length}: ${stderr}`));
      } else resolve();
    });
  });
}

readBlobs().then(() => {
  writeCsv('DataTable逐行审查.csv',
    ['完整SHA', '表文件', '行ID', '变更', '实际变化字段', '原行描述', '新行描述'], rowChanges);
  writeCsv('DataTable逐文件审查.csv',
    ['完整SHA', '表文件', '新增行', '删除行', '修改行', '结论', '解析信息'], fileChanges);
  writeCsv('DataTable逐提交汇总.csv',
    ['日期', '完整SHA', '原提交信息', '表源文件数', '新增行数', '删除行数', '修改行数', '仅文本重排文件数', '解析异常文件数'],
    commits.map((commit) => {
      const item = totals.get(commit.hash);
      return [commit.date, commit.hash, commit.subject,
        item.files, item.added, item.removed, item.modified, item.resaved, item.errors];
    }));
  console.log(JSON.stringify({ commits: commits.length, tableFileChanges: entries.length,
    rowChanges: rowChanges.length, parseErrors: [...totals.values()].reduce((a, x) => a + x.errors, 0) }, null, 2));
}).catch((error) => { console.error(error); process.exitCode = 1; });

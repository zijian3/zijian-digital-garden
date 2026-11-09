param(
    [string]$Folder = $PSScriptRoot
)

$commits = Import-Csv -LiteralPath (Join-Path $Folder '提交总表.csv')
$readable = Import-Csv -LiteralPath (Join-Path $Folder '逐提交可读Diff审查.csv')
$readableFiles = Import-Csv -LiteralPath (Join-Path $Folder '逐文件可读Diff审查.csv')
$tables = Import-Csv -LiteralPath (Join-Path $Folder 'DataTable逐提交汇总.csv')
$tableRows = Import-Csv -LiteralPath (Join-Path $Folder 'DataTable逐行审查.csv')
$tableFiles = Import-Csv -LiteralPath (Join-Path $Folder 'DataTable逐文件审查.csv')
$fileChanges = Import-Csv -LiteralPath (Join-Path $Folder '提交文件明细.csv')

$readableByHash = @{}
$tableByHash = @{}
$otherByHash = @{}
$binaryByHash = @{}
$rowsByHash = @{}
$tableFilesByHash = @{}
foreach ($row in $readable) { $readableByHash[$row.完整SHA] = $row }
foreach ($row in $tables) { $tableByHash[$row.完整SHA] = $row }
foreach ($row in $readableFiles) {
    if ($row.类型 -in @('场景文档', '场景导出', '代码')) { continue }
    if ($row.类型 -eq 'DataTable源' -and $row.路径 -notmatch '/\.claude/') { continue }
    if (-not $otherByHash.ContainsKey($row.完整SHA)) {
        $otherByHash[$row.完整SHA] = [System.Collections.Generic.List[object]]::new()
    }
    $otherByHash[$row.完整SHA].Add($row)
}
foreach ($row in $tableRows) {
    if (-not $rowsByHash.ContainsKey($row.完整SHA)) {
        $rowsByHash[$row.完整SHA] = [System.Collections.Generic.List[object]]::new()
    }
    $rowsByHash[$row.完整SHA].Add($row)
}
foreach ($row in $tableFiles) {
    if (-not $tableFilesByHash.ContainsKey($row.完整SHA)) {
        $tableFilesByHash[$row.完整SHA] = [System.Collections.Generic.List[object]]::new()
    }
    $tableFilesByHash[$row.完整SHA].Add($row)
}
foreach ($row in $fileChanges | Where-Object { $_.二进制文件 -eq '是' }) {
    if (-not $binaryByHash.ContainsKey($row.完整SHA)) {
        $binaryByHash[$row.完整SHA] = [System.Collections.Generic.List[object]]::new()
    }
    $binaryByHash[$row.完整SHA].Add($row)
}

function Short-Names($text, $limit = 5) {
    $values = @($text -split '；' | Where-Object { $_ })
    if ($values.Count -le $limit) { return ($values -join '、') }
    return (($values | Select-Object -First $limit) -join '、') + "等$($values.Count)项"
}

function Asset-Group($file) {
    if ($file -match '^Tool/Table/.*\.json$') { return '数据表源文件' }
    if ($file -match '^Content/Table/') { return '数据表资产' }
    if ($file -match '\.umap$|^Content/(MapGen|Maps)/') { return '地图与关卡资产' }
    if ($file -match '^Content/Textures/Weapon/') { return '武器贴图与帧资源' }
    if ($file -match '^Content/Tiled/') { return '地块与放置物图像' }
    if ($file -match '^Content/Blueprints/Animations/') { return '动画资产' }
    if ($file -match '^Content/Textures/(NPC|Monster|Animals|Player)/') { return '角色与生物图像' }
    if ($file -match '^Tool/ExportedIconMissingTextures/') { return '道具图标导出' }
    if ($file -match '^Content/Textures/(Items|Item|UI)/') { return '道具与界面贴图' }
    if ($file -match '^Content/(Audio|Sound|Sounds)/') { return '音频资产' }
    if ($file -match '^Content/Blueprints/') { return '蓝图资产' }
    return '其他资产'
}

function Asset-Work($group) {
    switch ($group) {
        '数据表源文件' { return '调整数据表源配置' }
        '数据表资产' { return '同步或调整游戏数据表' }
        '地图与关卡资产' { return '制作或调整地图和关卡' }
        '武器贴图与帧资源' { return '接入或校正武器方向帧' }
        '地块与放置物图像' { return '接入或调整地块、放置物图像' }
        '动画资产' { return '接入或调整角色和武器动画' }
        '角色与生物图像' { return '接入或调整角色、生物图像' }
        '道具图标导出' { return '补充道具图标导出' }
        '道具与界面贴图' { return '接入道具和界面贴图' }
        '音频资产' { return '接入或调整音效' }
        '蓝图资产' { return '修改游戏蓝图配置' }
        default { return '处理相关游戏资源' }
    }
}

function Row-Label($row) {
    $name = if ($row.变更 -eq '删除') { $row.原行描述 } else { $row.新行描述 }
    if ($name -match 'NSLOCTEXT\([^,]+,[^,]+,\s*"([^"]+)"\)') { $name = $Matches[1] }
    if (-not $name -or $name -match '^\d+$') { $name = $row.行ID }
    if ($name.Length -gt 35) { $name = $name.Substring(0, 35) + '…' }
    $tableName = [System.IO.Path]::GetFileNameWithoutExtension($row.表文件)
    return "$tableName/$name"
}

function Row-Samples($sha) {
    if (-not $rowsByHash.ContainsKey($sha)) { return '' }
    $rows = $rowsByHash[$sha]
    $samples = [System.Collections.Generic.List[string]]::new()
    foreach ($kind in @('新增', '删除', '修改')) {
        $limit = if ($kind -eq '修改') { 3 } else { 4 }
        $selected = @($rows | Where-Object { $_.变更 -eq $kind } | Select-Object -First $limit)
        if ($selected.Count -eq 0) { continue }
        $labels = @($selected | ForEach-Object {
            $label = Row-Label $_
            if ($kind -eq '修改') {
                $fields = @($_.实际变化字段 -split '；' | Select-Object -First 3) -join '/'
                "$label[$fields]"
            } else { $label }
        })
        $samples.Add("$kind $($labels -join '、')")
    }
    return ($samples -join '；')
}

function Describe-Commit($commit) {
    $sha = $commit.完整SHA
    $parts = [System.Collections.Generic.List[string]]::new()
    $diff = $readableByHash[$sha]
    $table = $tableByHash[$sha]

    if ($diff -and [int]$diff.代码文件数 -gt 0) {
        $names = Short-Names $diff.代码文件 5
        $symbols = Short-Names $diff.新增代码符号 4
        $sentence = "改动代码$($diff.代码文件数)个文件（$names）"
        if ($symbols) { $sentence += "，涉及$symbols" }
        $parts.Add($sentence)
    }
    if ($table -and [int]$table.表源文件数 -gt 0) {
        $names = Short-Names $diff.DataTable源文件 6
        $sentence = "更新DataTable源$($table.表源文件数)个（$names）：新增$($table.新增行数)行、删除$($table.删除行数)行、修改$($table.修改行数)行"
        $samples = Row-Samples $sha
        if ($samples) { $sentence += "；具体行例：$samples" }
        if ($tableFilesByHash.ContainsKey($sha)) {
            $structural = @($tableFilesByHash[$sha] | Where-Object { $_.结论 -eq '非Name行表结构变化' })
            if ($structural.Count) {
                $structuralNames = ($structural | ForEach-Object { [System.IO.Path]::GetFileName($_.表文件) }) -join '、'
                $sentence += "；另有对象结构变更：$structuralNames"
            }
        }
        $parts.Add($sentence)
    }
    if ($diff -and [int]$diff.场景文档及导出数 -gt 0) {
        $names = Short-Names $diff.场景文件 6
        $parts.Add("修改场景文档/导出$($diff.场景文档及导出数)个（$names）")
    }
    if ($otherByHash.ContainsKey($sha)) {
        $others = @($otherByHash[$sha])
        $names = @($others | Select-Object -ExpandProperty 路径 | ForEach-Object { Split-Path $_ -Leaf } | Sort-Object -Unique)
        $sample = (($names | Select-Object -First 5) -join '、')
        if ($names.Count -gt 5) { $sample += "等$($names.Count)项" }
        $parts.Add("修改其他配置/文档$($others.Count)个（$sample）")
    }
    if ($binaryByHash.ContainsKey($sha)) {
        $assets = @($binaryByHash[$sha])
        $groups = @($assets | Group-Object { Asset-Group $_.路径 } | Sort-Object Count -Descending)
        $groupsText = (($groups | Select-Object -First 5 | ForEach-Object { "$($_.Name)$($_.Count)个" }) -join '、')
        if ($groups.Count -gt 5) { $groupsText += '等' }
        $assetNames = @($groups | Select-Object -First 3 | ForEach-Object {
            $sample = @($_.Group | Select-Object -First 2 | ForEach-Object { [System.IO.Path]::GetFileNameWithoutExtension($_.路径) }) -join '、'
            "$($_.Name)：$sample"
        }) -join '；'
        $work = @($groups | Select-Object -First 3 | ForEach-Object { Asset-Work $_.Name }) -join '、'
        $parts.Add("$work；更新二进制资产$($assets.Count)个（$groupsText；例：$assetNames）")
    }
    if ($parts.Count -eq 0) { return '无可列出的文件差异；保留该提交作为合并或历史记录。' }
    return ($parts -join '；') + '。'
}

$lines = [System.Collections.Generic.List[string]]::new()
$lines.Add('# GenerativeGame 逐提交工作说明')
$lines.Add('')
$lines.Add('覆盖作者 wangweichao 在全部本地引用中的 900 条提交。每条说明由该提交的可读 diff、DataTable 结构化行比较和完整二进制资产路径生成；具体行例只是摘录，完整行变更见 DataTable逐行审查.csv。同次提交中的大批量导出、合并和快照内容会重复出现。二进制资产的用途按路径、名称及同提交文本归纳。原提交信息用于对照，工作说明用于查找具体改动。')
$lines.Add('')
$currentMonth = ''
foreach ($commit in $commits) {
    $month = $commit.提交日期.Substring(0, 7)
    if ($month -ne $currentMonth) {
        $lines.Add("## $month")
        $lines.Add('')
        $currentMonth = $month
    }
    $flags = [System.Collections.Generic.List[string]]::new()
    if ($commit.进入master -eq '否') { $flags.Add('仅其他引用') }
    if ($commit.合并提交 -eq '是') { $flags.Add('合并') }
    if ($commit.快照类 -eq '是') { $flags.Add('快照') }
    $flagText = if ($flags.Count) { ' [' + ($flags -join '、') + ']' } else { '' }
    $subject = $commit.原提交信息.Replace('`', "'")
    $lines.Add("- **$($commit.提交日期) ``$($commit.完整SHA.Substring(0, 10))``$flagText** $subject")
    $lines.Add('  - 实际改动：' + (Describe-Commit $commit))
}

$target = Join-Path $Folder '逐提交工作说明.md'
[System.IO.File]::WriteAllText($target, ($lines -join "`n") + "`n", [System.Text.UTF8Encoding]::new($false))
Write-Output "commits=$($commits.Count), lines=$($lines.Count), file=$target"

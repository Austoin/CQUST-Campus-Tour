param([string]$Godot = $env:GODOT4)
$ErrorActionPreference='Stop'
$base=Split-Path -Parent $PSScriptRoot
$workspace=Split-Path -Parent $base
if (-not $Godot) {
    $bundled=Join-Path $workspace '站姿游戏角色\Godot4\Godot_v4.8-stable_win64_console.exe'
    if (Test-Path -LiteralPath $bundled -PathType Leaf) {
        $Godot=$bundled
    } else {
        $Godot=(Get-Command godot4,godot -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1).Source
    }
}
if (-not $Godot) {throw '请用 -Godot 指定 Godot 4.8 控制台程序的完整路径。'}
$project=Join-Path $base '游戏'
$target=Join-Path $base '樱风庭院.exe'
if (-not (Test-Path -LiteralPath (Join-Path $PSScriptRoot 'godot_release.exe'))) {
    python (Join-Path $PSScriptRoot 'template.py')
    if ($LASTEXITCODE -ne 0) {throw "准备导出模板失败"}
}
& $Godot --headless --editor --import --path $project
if ($LASTEXITCODE -ne 0) {throw "项目导入失败"}
& $Godot --headless --path $project --export-release Windows $target
if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $target -PathType Leaf)) {throw "Windows 导出失败"}
Write-Output $target

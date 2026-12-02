# Run from a Windows Hermes host. Does not change the configured model.
[CmdletBinding()]
param([switch]$EnablePurchaseGuard)

$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$hermes = Join-Path $env:LOCALAPPDATA 'hermes'
$bundle = Join-Path $hermes 'tools/innovation-merch-report'
$fixtures = Join-Path $bundle 'fixtures'
$skillDir = Join-Path $hermes 'skills/innovation-center-weekly-materials-report'
if (!(Test-Path -LiteralPath $hermes -PathType Container)) {
    throw 'Install and open Hermes Desktop once before installing this workflow.'
}

New-Item -ItemType Directory -Path $bundle, $fixtures, $skillDir -Force | Out-Null
$skill = Join-Path $skillDir 'SKILL.md'
if (Test-Path -LiteralPath $skill) {
    $backup = Join-Path $bundle ('SKILL.pre-install.' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff') + '.md')
    Copy-Item -LiteralPath $skill -Destination $backup
}
Copy-Item -LiteralPath (Join-Path $repo 'tools/parse_merch.py') -Destination $bundle -Force
foreach ($script in @('run_report.py', 'run_scenario_report.py')) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot $script) -Destination $bundle -Force
}
foreach ($name in @('merch-routine.xlsx', 'merch-edge-cases.xlsx',
                    'merch-c07-overallocated.xlsx', 'merch-c08-missing-header.xlsx')) {
    Copy-Item -LiteralPath (Join-Path $repo "outputs/hermes-test/$name") -Destination $fixtures -Force
}
uv pip install --target (Join-Path $bundle 'dependencies') -r (Join-Path $PSScriptRoot 'requirements.txt')
if ($LASTEXITCODE) { throw 'Could not install report dependencies.' }
Copy-Item -LiteralPath (Join-Path $repo 'skill/SKILL.md') -Destination $skill -Force

if ($EnablePurchaseGuard) {
    $guard = Join-Path $hermes 'plugins/merch-purchase-guard'
    New-Item -ItemType Directory -Path $guard -Force | Out-Null
    foreach ($file in @('__init__.py', 'plugin.yaml')) {
        $target = Join-Path $guard $file
        if (Test-Path -LiteralPath $target) {
            $backup = $target + '.pre-install.' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff')
            Copy-Item -LiteralPath $target -Destination $backup
        }
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot "merch_purchase_guard/$file") -Destination $target -Force
    }
    hermes plugins enable merch-purchase-guard
    if ($LASTEXITCODE) { throw 'Could not enable purchase guard.' }
}

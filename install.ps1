param(
    [ValidateSet("all", "antigravity", "claude", "cursor", "codex", "windsurf")]
    [string]$Target = "all"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsSource = Join-Path $RepoRoot "skills"

$Targets = @{
    "antigravity" = Join-Path $HOME ".gemini\config\skills"
    "claude"      = Join-Path $HOME ".claude\skills"
    "cursor"      = Join-Path $HOME ".cursor\skills"
    "codex"       = Join-Path $HOME ".codex\skills"
    "windsurf"    = Join-Path $HOME ".codeium\windsurf\skills"
}

$SelectedKeys = if ($Target -eq "all") { $Targets.Keys } else { @($Target) }

foreach ($key in $SelectedKeys) {
    $destBase = $Targets[$key]
    New-Item -ItemType Directory -Force -Path $destBase | Out-Null

    Get-ChildItem -Directory $SkillsSource | ForEach-Object {
        $skillName = $_.Name
        $destSkill = Join-Path $destBase $skillName
        if (Test-Path $destSkill) {
            Remove-Item -Recurse -Force $destSkill
        }
        Copy-Item -Recurse -Force $_.FullName $destSkill
        Write-Host "[OK] $skillName -> $destSkill" -ForegroundColor Green
    }
}

Write-Host "`nConcluído! Reinicie ou abra uma nova sessão na sua IA para carregar as skills." -ForegroundColor Cyan

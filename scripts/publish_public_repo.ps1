param(
    [string]$RepoName = "professional-codex-setup",
    [string]$Description = "中文 Codex 专业化配置 skill：审计、生成、验证、插件策略、第三方 skill 审查与本地 plugin 打包。"
)

$ErrorActionPreference = "Stop"

$Gh = Get-Command gh -ErrorAction SilentlyContinue
if (-not $Gh) {
    $Fallback = "C:\Program Files\GitHub CLI\gh.exe"
    if (Test-Path $Fallback) {
        $GhPath = $Fallback
    } else {
        throw "GitHub CLI not found. Install it first: winget install --id GitHub.cli --exact"
    }
} else {
    $GhPath = $Gh.Source
}

git rev-parse --is-inside-work-tree | Out-Null

& $GhPath auth status | Out-Null
if ($LASTEXITCODE -ne 0) {
    throw "GitHub CLI is not authenticated. Run: gh auth login"
}

$Remote = git remote get-url origin 2>$null
if ($LASTEXITCODE -eq 0 -and $Remote) {
    git push -u origin main
    exit 0
}

& $GhPath repo create $RepoName --public --source . --remote origin --push --description $Description


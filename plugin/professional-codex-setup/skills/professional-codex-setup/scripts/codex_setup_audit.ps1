param(
  [string]$Workspace = (Get-Location).Path,
  [string]$CodexHome = "$env:USERPROFILE\.codex",
  [string]$CodexBin = ""
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$pythonScript = Join-Path $scriptDir "codex_setup_audit.py"

$argsList = @("--workspace", $Workspace, "--codex-home", $CodexHome)
if ($CodexBin -ne "") {
  $argsList += @("--codex-bin", $CodexBin)
}

python $pythonScript @argsList

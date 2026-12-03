# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
param(
    [string]$Python='python',
    [string]$OutputDirectory='',
    [string]$Config='',
    [string]$DitaHome='',
    [ValidateSet('','native','wsl')][string]$Backend='',
    [string]$WslDistribution='',
    [string]$Makeinfo='',
    [string]$Grammars=''
)
$ErrorActionPreference='Stop'
$root=Split-Path $PSScriptRoot -Parent
if (-not $OutputDirectory) {
    $stamp=(Get-Date -Format 'yyyyMMdd-HHmmss')+'-'+[Guid]::NewGuid().ToString('N').Substring(0,6)
    $OutputDirectory=Join-Path (Split-Path $root -Parent) "publication-manuels\$stamp"
}
$destination=[System.IO.Path]::GetFullPath($OutputDirectory)
Write-Host "Sortie neuve / Fresh output: $destination"
$arguments=@('-X','utf8',(Join-Path $PSScriptRoot 'publish_manual.py'),'--output',$destination)
foreach ($item in @(@('--config',$Config),@('--dita-home',$DitaHome),@('--backend',$Backend),
                    @('--wsl-distro',$WslDistribution),@('--makeinfo',$Makeinfo),@('--grammars',$Grammars))) {
    if ($item[1]) { $arguments+=@($item[0],$item[1]) }
}
Push-Location -LiteralPath $root
try {
    & $Python @arguments
    if ($LASTEXITCODE) { throw 'Publication incomplete. Consultez publication.json et logs. / Incomplete publication. Read publication.json and logs.' }
} finally { Pop-Location }

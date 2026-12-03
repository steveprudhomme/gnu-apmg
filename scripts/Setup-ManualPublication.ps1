# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
param([string]$Python='python',[string]$WslDistribution='Ubuntu')
$ErrorActionPreference='Stop'
$root=Split-Path $PSScriptRoot -Parent
$workspace=Split-Path $root -Parent
$tools=Join-Path $workspace 'outils-locaux'
$ditaRoot=Join-Path $tools 'dita-ot-4.4.2\dita-ot-4.4.2'
& wsl.exe -d $WslDistribution -- java -version
if ($LASTEXITCODE) { throw 'Java 17 requis dans Ubuntu. / Java 17 required in Ubuntu.' }
& wsl.exe -d $WslDistribution -- makeinfo --version
if ($LASTEXITCODE) { throw 'GNU Texinfo requis dans Ubuntu. / GNU Texinfo required in Ubuntu.' }
if (-not (Test-Path -LiteralPath (Join-Path $ditaRoot 'bin\dita'))) {
    $archive=Join-Path $tools 'dita-download\dita-ot-4.4.2.zip'
    New-Item -ItemType Directory -Path (Split-Path $archive -Parent) -Force | Out-Null
    Invoke-WebRequest -Uri 'https://github.com/dita-ot/dita-ot/releases/download/4.4.2/dita-ot-4.4.2.zip' -OutFile $archive
    if ((Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ne '9b2b2a1d883cf25eb690eb7fa2386d37c04ce4fd55f606dd853660c45d18c3a3') {
        throw 'Empreinte DITA-OT incorrecte. / Incorrect DITA-OT hash.'
    }
    $env:APMG_DITA_ARCHIVE=$archive
    $env:APMG_DITA_EXTRACT=Join-Path $tools 'dita-ot-4.4.2'
    try {
        @'
import os,stat
from pathlib import Path
from zipfile import ZipFile
output=Path(os.environ['APMG_DITA_EXTRACT']).resolve()
if output.exists():raise ValueError('Choose a new extraction directory')
with ZipFile(os.environ['APMG_DITA_ARCHIVE']) as z:
    for member in z.infolist():
        if not (output/member.filename).resolve().is_relative_to(output) or stat.S_ISLNK(member.external_attr>>16):
            raise ValueError('Unsafe archive path')
    output.mkdir(parents=True,exist_ok=False)
    z.extractall(output)
'@ | & $Python -X utf8 -
        if ($LASTEXITCODE) { throw 'Extraction refusee / Extraction refused.' }
    } finally {
        Remove-Item Env:\APMG_DITA_ARCHIVE -ErrorAction SilentlyContinue
        Remove-Item Env:\APMG_DITA_EXTRACT -ErrorAction SilentlyContinue
    }
}
$configFolder=Join-Path $tools 'manual-publication'
New-Item -ItemType Directory -Path $configFolder -Force | Out-Null
$data=@{dita_home=$ditaRoot;backend='wsl';wsl_distro=$WslDistribution;makeinfo='makeinfo';
        grammars=(Join-Path $tools 'dita-1.3\grammars\tech-content-grammars');
        dita_ot_version='4.4.2';dita_ot_archive_sha256='9b2b2a1d883cf25eb690eb7fa2386d37c04ce4fd55f606dd853660c45d18c3a3'}
[System.IO.File]::WriteAllText((Join-Path $configFolder 'toolchain.json'),($data|ConvertTo-Json),[System.Text.UTF8Encoding]::new($false))
Write-Host 'Configuration locale prete. / Local configuration ready.'

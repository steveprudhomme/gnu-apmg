# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
param([string]$Python='python')
$ErrorActionPreference='Stop'
$root=Split-Path $PSScriptRoot -Parent
$destination=Join-Path $root 'output\pdf'
if (-not (Get-Command xelatex -ErrorAction SilentlyContinue)) {
    throw 'XeLaTeX manque. Installez un outil TeX avant de compiler. / XeLaTeX is missing. Install a TeX tool before compiling.'
}
Push-Location -LiteralPath $root
try {
    & $Python -X utf8 scripts/export_manual_tex.py
    if ($LASTEXITCODE) { throw 'Export LaTeX refuse / LaTeX export refused.' }
    New-Item -ItemType Directory -Path $destination -Force | Out-Null
    foreach ($language in @('fr','en')) {
        $source=Join-Path $root "docs\manual\latex\gnu-apmg-manual-$language.tex"
        # Two passes resolve the contents and cross-topic links.
        foreach ($pass in 1..2) {
            & xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error "-output-directory=$destination" $source
            if ($LASTEXITCODE) { throw 'Compilation refusee. Lisez le journal. / Compilation refused. Read the log.' }
        }
    }
    & $Python -X utf8 scripts/manual_artifacts.py --write
    if ($LASTEXITCODE) { throw 'Empreintes refusees / Hash check refused.' }
} finally { Pop-Location }

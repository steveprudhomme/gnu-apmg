# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
param(
    [Parameter(Mandatory=$true)][ValidateSet('PrepareEvaluation','EvaluationPage','Score','BuildSearch','Search')][string]$Action,
    [string[]]$ObservationFiles = @(),
    [string]$Output = '',
    [string]$References = '',
    [string[]]$PreparedDirectories = @(),
    [string]$Index = '',
    [string]$Query = '',
    [ValidateSet('object','description','text')][string]$Kind = '',
    [int]$Limit = 20
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$python = Join-Path $root '.venv-phase2\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) { throw 'Python Phase 2 absent / missing.' }
Push-Location -LiteralPath $root
try {
    if ($Action -eq 'Search') {
        if (-not $Index -or -not $Query) { throw 'Index et Query requis / Index and Query required.' }
        $arguments = @('-X','utf8','-m','photosemantique.search','query','--index',$Index,$Query,'--limit',"$Limit")
        if ($Kind) { $arguments += @('--kind',$Kind) }
    } else {
        if (-not $ObservationFiles.Count -or -not $Output) { throw 'ObservationFiles et Output requis / required.' }
        $files = @($ObservationFiles | ForEach-Object { (Resolve-Path -LiteralPath $_).Path })
        if ($Action -eq 'BuildSearch') {
            $arguments = @('-X','utf8','-m','photosemantique.search','build','--output',$Output,'--observations') + $files
        } else {
            $operation = if ($Action -eq 'PrepareEvaluation') {'template'} elseif ($Action -eq 'EvaluationPage') {'page'} else {'score'}
            $arguments = @('-X','utf8','-m','photosemantique.evaluation',$operation,'--output',$Output)
            if ($operation -in @('score','page')) {
                if (-not $References) { throw 'References requis / required.' }
                $arguments += @('--references',$References)
            }
            if ($operation -eq 'page' -and $PreparedDirectories.Count) {
                $arguments += @('--prepared') + $PreparedDirectories
            }
            $arguments += @('--observations') + $files
        }
    }
    & $python @arguments
    if ($LASTEXITCODE) { throw 'Operation refusee / operation refused. Voir le diagnostic / see diagnostic.' }
} finally { Pop-Location }

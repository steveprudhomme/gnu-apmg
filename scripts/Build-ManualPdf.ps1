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
# Compatibility entry: publish all four formats from DITA.
& (Join-Path $PSScriptRoot 'Publish-Manual.ps1') @PSBoundParameters

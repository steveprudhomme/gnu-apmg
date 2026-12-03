# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
param(
    [Parameter(Mandatory=$true)][string]$Source,
    [Parameter(Mandatory=$true)][string]$Grammars
)
$ErrorActionPreference = 'Stop'
$sourcePath = (Resolve-Path -LiteralPath $Source).Path
$grammarPath = (Resolve-Path -LiteralPath $Grammars).Path
# OASIS DTDs use many parameter entities. The native XML reader supports them.
# Every external resource is restricted to the supplied local grammar directory.
if (-not ('ApmgGrammarResolver' -as [type])) {
    Add-Type -TypeDefinition @'
using System;
using System.IO;
using System.Net;
using System.Xml;
public sealed class ApmgGrammarResolver : XmlUrlResolver {
    private readonly string root;
    private readonly string source;
    public ApmgGrammarResolver(string directory, string sourceFile) {
        source = Path.GetFullPath(sourceFile);
        root = Path.GetFullPath(directory).TrimEnd(Path.DirectorySeparatorChar) + Path.DirectorySeparatorChar;
    }
    public override ICredentials Credentials { set { } }
    public override Uri ResolveUri(Uri baseUri, string relativeUri) {
        string name = Path.GetFileName(relativeUri);
        if (name == "concept.dtd" || name == "task.dtd" || name == "reference.dtd" || name == "map.dtd") {
            return new Uri(Path.Combine(root, "dtd", "technicalContent", "dtd", name));
        }
        Uri resolved = base.ResolveUri(baseUri, relativeUri);
        EnsureLocal(resolved);
        return resolved;
    }
    private void EnsureLocal(Uri uri) {
        if (!uri.IsFile || (!Path.GetFullPath(uri.LocalPath).StartsWith(root, StringComparison.OrdinalIgnoreCase) && !String.Equals(Path.GetFullPath(uri.LocalPath), source, StringComparison.OrdinalIgnoreCase))) {
            throw new XmlException("External XML resource refused; use local OASIS grammars.");
        }
    }
    public override object GetEntity(Uri absoluteUri, string role, Type returnType) {
        EnsureLocal(absoluteUri);
        return File.OpenRead(absoluteUri.LocalPath);
    }
}
'@
}
$files = @(Get-ChildItem -LiteralPath $sourcePath -Recurse -File | Where-Object { $_.Extension -in @('.dita','.ditamap') })
if (-not $files.Count) { throw 'Aucune source DITA / No DITA sources.' }
$failures = [System.Collections.Generic.List[string]]::new()
foreach ($file in $files) {
    if ($file.Length -gt 2000000) { throw 'Source trop grande / Source too large.' }
    $raw = [System.IO.File]::ReadAllText($file.FullName)
    if ($raw -notmatch '<!DOCTYPE') { throw 'Declaration DTD absente / Missing DTD declaration.' }
    if ($raw -match '<!ENTITY') { throw 'Entite interne refusee / Internal entity refused.' }
    $settings = [System.Xml.XmlReaderSettings]::new()
    $settings.DtdProcessing = [System.Xml.DtdProcessing]::Parse
    $settings.ValidationType = [System.Xml.ValidationType]::DTD
    $settings.MaxCharactersInDocument = 10000000
    $settings.MaxCharactersFromEntities = 100000000
    $settings.XmlResolver = [ApmgGrammarResolver]::new($grammarPath,$file.FullName)
    $settings.add_ValidationEventHandler({ param($sender,$event) $failures.Add($event.Message) })
    $reader = $null
    try {
        $reader = [System.Xml.XmlReader]::Create($file.FullName,$settings)
        while ($reader.Read()) { }
    } catch { $failures.Add($file.Name + ': ' + $_.Exception.Message) }
    finally { if ($reader) { $reader.Dispose() } }
}
if ($failures.Count) { throw ($failures -join "`n") }
Write-Host "DTD OASIS DITA 1.3 : $($files.Count) fichiers valides / valid files."

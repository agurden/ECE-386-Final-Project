# AI-generated with OpenAI Codex; see ATTRIBUTION.md, source collection step.
# A small, fixed collector; extraction rules are specific to these Duke pages.
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$sources = @(
    @{ source_id = 'academic-resources'; title = 'Academic Resources'; url = 'https://students.duke.edu/get-assistance/resources/academic-support/'; file = 'academic-resources.txt'; marker = 'Resources and support for your academic success.' },
    @{ source_id = 'ece110l'; title = 'ECE110L - Fundamentals of Electrical and Computer Engineering (2026-27)'; url = 'https://undergraduate.bulletins.duke.edu/courses/0171241'; file = 'ece110l.txt'; marker = 'ECE110L' },
    @{ source_id = 'ece230l'; title = 'ECE230L - Introduction to Microelectronic Devices and Circuits (2026-27)'; url = 'https://undergraduate.bulletins.duke.edu/courses/0174281'; file = 'ece230l.txt'; marker = 'ECE230L' }
)
$encoding = New-Object System.Text.UTF8Encoding($false)
$manifestPath = Join-Path $projectRoot 'data/sources.json'
$fixedIds = @($sources | ForEach-Object { $_.source_id })
$manifest = @()
if (Test-Path -LiteralPath $manifestPath) {
    # Refresh these three pages without discarding the bulletin PDF inventory.
    $manifest = @(Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json | Where-Object { $_.source_id -notin $fixedIds })
}
$documents = @()
foreach ($source in $sources) {
    $response = Invoke-WebRequest -Uri $source.url -UseBasicParsing -ErrorAction Stop
    $html = $response.Content
    # Remove executable/style content before stripping HTML tags.
    $html = [regex]::Replace($html, '(?is)<(script|style)\b[^>]*>.*?</\1>', '')
    $html = [regex]::Replace($html, '(?is)<!--.*?-->', '')
    $html = [regex]::Replace($html, '(?i)</(p|div|h[1-6]|li|section|br|tr)>|<br\s*/?>', "`n")
    $text = [System.Net.WebUtility]::HtmlDecode([regex]::Replace($html, '<[^>]+>', ' '))
    $lines = @($text -split "`n" | ForEach-Object { ($_ -replace '\s+', ' ').Trim() } | Where-Object { $_ })
    $text = $lines -join "`n"
    $markerMatch = [regex]::Match($text, '(?m)^' + [regex]::Escape($source.marker) + '$')
    $start = if ($markerMatch.Success) { $markerMatch.Index } else { -1 }
    if ($start -lt 0) { throw "Main-content marker missing: $($source.source_id)" }
    $text = $text.Substring($start)
    $endMarker = if ($source.source_id -eq 'academic-resources') { '305 Towerview Road' } else { 'Bulletin Links' }
    $end = $text.IndexOf($endMarker, [System.StringComparison]::Ordinal)
    if ($end -lt 0) { throw "End-content marker missing: $($source.source_id)" }
    $text = $text.Substring(0, $end).Trim()
    if ($text.Length -lt 100) { throw "Unexpectedly short source: $($source.source_id)" }
    $documents += @{ file = $source.file; text = "$($source.title)`n`n$text`n" }
    $manifest += [ordered]@{ source_id = $source.source_id; title = $source.title; url = $source.url; accessed_at = [TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([DateTime]::UtcNow, 'Eastern Standard Time').ToString('yyyy-MM-dd'); file = $source.file }
}
# Fetch and validate every page before replacing the local source inventory.
foreach ($document in $documents) {
    [System.IO.File]::WriteAllText((Join-Path $projectRoot "data/raw/$($document.file)"), $document.text, $encoding)
}
[System.IO.File]::WriteAllText((Join-Path $projectRoot 'data/sources.json'), (ConvertTo-Json -InputObject @($manifest) -Depth 4), $encoding)
Write-Output "Saved $($documents.Count) documents. Review data/raw, then run: python src/ingest.py"

<#
.SYNOPSIS
PowerShell runner for ai-speech-to-text.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Template', 'Validate')]
    [string]$Mode = 'Info',
    [string]$Path = ''
)

$ErrorActionPreference = 'Stop'
$SkillSlug = 'ai-speech-to-text'
$Fields = @('goal', 'context', 'audience', 'outputFormat')

$SuggestedPrompts = @(
    'Cleaning up raw Whisper/ASR text dumps that lack paragraph breaks, punctuation, or speaker labels',
    'Fixing homophone errors, misheard technical jargon, or mixed English-Vietnamese code-switching mistakes',
    'Converting raw interview, podcast, or meeting transcripts into structured clean-read or verbatim records'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{ Slug = $SkillSlug; Title = 'AI Speech to Text - Clean, diarize, punctuate, and structure raw ASR audio transcripts with domain terminology | Chuẩn hóa văn bản gỡ băng âm thanh, phân tách người nói và hiệu đính thuật ngữ chuyên ngành'; Fields = ($Fields -join ', ') } | Format-List
    }
    'Template' {
        $out = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($f in $Fields) { $tpl[$f] = '' }
        $tpl | ConvertTo-Json | Set-Content -Path $out -Encoding UTF8
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide -Path to JSON." }
        $obj = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @($Fields | Where-Object { [string]::IsNullOrWhiteSpace([string]$obj.$_) })
        [PSCustomObject]@{ Slug = $SkillSlug; Ready = ($missing.Count -eq 0); Missing = $missing } | ConvertTo-Json
    }
}

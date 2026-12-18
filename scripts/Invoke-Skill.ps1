<#
.SYNOPSIS
PowerShell runner for standalone skill repository sal-upsell-seat-tier-expansion.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sal-upsell-seat-tier-expansion'
)

$ErrorActionPreference = 'Stop'
$SkillId = '368'
$SkillSlug = 'sal-upsell-seat-tier-expansion'
$RepoUrl = 'https://github.com/vbc-official/sal-upsell-seat-tier-expansion.git'

$RequiredInputs = @(
    @{ Field = 'Usage & Entitlement Telemetry'; Detail = 'Seat utilization %, API/storage consumption vs. cap, and gated-feature click logs.' },
    @{ Field = 'Account Org Chart & Whitespace'; Detail = 'Current deployed departments vs. unpenetrated business units or subsidiaries.' },
    @{ Field = 'Health & Support Gate'; Detail = 'Current Health Score (>= 75) and zero open critical support escalations.' },
    @{ Field = 'Expansion Pricing & Packaging'; Detail = 'Tier upgrade paths, volume discount bands, and co-terming rules.' }
)
$Checklist = @(
    'Automated telemetry alert rules for seat/usage caps and gated-feature interest.',
    'Account whitespace map showing penetrated vs. target departments.',
    'Co-termed expansion proposal template and CSM-to-AE handoff rulebook.',
    'NRR and expansion pipeline dashboard segmented by upsell vs. cross-sell.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Identifying Usage-Triggered Expansion and Cross-Sell Opportunities'
            Category = 'Sales, CRM & Customer Success'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}

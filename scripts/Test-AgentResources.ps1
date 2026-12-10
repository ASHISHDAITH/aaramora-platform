# AARAMORA Agent Resource Validation
# Compatible with Windows PowerShell 5.1; read-only and dependency-free.

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot

$expectedSkills = @(
    "frontend-design",
    "web-design-guidelines",
    "accessibility",
    "test-driven-development",
    "systematic-debugging",
    "skill-authoring-quality",
    "static-site-architecture",
    "privacy-security-review",
    "wellbeing-content-safety",
    "india-support-source-verification",
    "release-qa",
    "self-compassion-and-self-care",
    "trauma-informed-content",
    "healthy-relationships-and-communication",
    "autonomy-supportive-motivation",
    "emotional-regulation-education",
    "grief-and-loss-content",
    "peer-support-and-human-connection"
)

$expectedAgents = @(
    "design-reviewer.toml",
    "accessibility-reviewer.toml",
    "privacy-security-reviewer.toml",
    "wellbeing-content-reviewer.toml",
    "source-verifier.toml",
    "test-engineer.toml",
    "docs-maintainer.toml",
    "self-compassion-content-reviewer.toml",
    "trauma-informed-reviewer.toml",
    "relationship-safety-reviewer.toml",
    "motivation-language-reviewer.toml",
    "emotional-wellbeing-reviewer.toml",
    "grief-support-reviewer.toml",
    "peer-support-reviewer.toml"
)

$skillRoot = Join-Path $root ".agents\skills"
foreach ($name in $expectedSkills) {
    $file = Join-Path (Join-Path $skillRoot $name) "SKILL.md"
    if (-not (Test-Path -LiteralPath $file -PathType Leaf)) {
        throw "Missing skill file: $file"
    }
    $content = Get-Content -LiteralPath $file -Raw
    if (-not $content.StartsWith("---")) {
        throw "Missing YAML frontmatter: $file"
    }
    $namePattern = '(?m)^name:\s*["'']?' + [regex]::Escape($name) + '["'']?\s*
    if ($content -notmatch "(?m)^description:\s*.+$") {
        throw "Skill description is missing: $name"
    }
}

$agentRoot = Join-Path $root ".codex\agents"
foreach ($name in $expectedAgents) {
    $file = Join-Path $agentRoot $name
    if (-not (Test-Path -LiteralPath $file -PathType Leaf)) {
        throw "Missing Codex agent profile: $file"
    }
    $content = Get-Content -LiteralPath $file -Raw
    foreach ($field in @("name", "description")) {
        $fieldPattern = '(?m)^' + [regex]::Escape($field) + '\s*=\s*["''].+["'']\s*
    }
    if ($content -notmatch '(?m)^developer_instructions\s*=\s*"""') {
        throw "Missing developer_instructions in $name"
    }
    if ($content -match '(?m)^(sandbox_mode|approval_policy)\s*=') {
        throw "Agent profile must inherit parent permissions: $name"
    }
}

$researchPath = Join-Path (Join-Path $root "docs") "WELLBEING_SKILLS_RESEARCH.md"
if (-not (Test-Path -LiteralPath $researchPath -PathType Leaf)) {
    throw "Missing wellbeing research catalogue: $researchPath"
}
$research = Get-Content -LiteralPath $researchPath -Raw
$ranks = [regex]::Matches($research, '(?m)^\|\s*(\d+)\s*\|') | ForEach-Object { $_.Groups[1].Value }
$expectedRanks = 1..50 | ForEach-Object { [string]$_ }
if (($ranks -join ",") -ne ($expectedRanks -join ",")) {
    throw "Research catalogue must contain ranked rows 1 through 50 exactly once."
}
if ($research -notmatch "project-fit shortlist" -or $research -notmatch "reference-only") {
    throw "Research catalogue must explain project-fit ranking and reference-only status."
}

Write-Host ""
Write-Host "AARAMORA agent resource checks passed." -ForegroundColor Green
Write-Host ("Skills: {0}" -f $expectedSkills.Count)
Write-Host ("Codex reviewer profiles: {0}" -f $expectedAgents.Count)
Write-Host ("Wellbeing/relationship repository candidates: {0}" -f $ranks.Count)
Write-Host "No files were modified."

    if ($content -notmatch $namePattern) {
        throw "Skill name does not match its folder: $name"
    }
    if ($content -notmatch "(?m)^description:\s*.+$") {
        throw "Skill description is missing: $name"
    }
}

$agentRoot = Join-Path $root ".codex\agents"
foreach ($name in $expectedAgents) {
    $file = Join-Path $agentRoot $name
    if (-not (Test-Path -LiteralPath $file -PathType Leaf)) {
        throw "Missing Codex agent profile: $file"
    }
    $content = Get-Content -LiteralPath $file -Raw
    foreach ($field in @("name", "description")) {
        if ($content -notmatch "(?m)^$field\s*=\s*['"].+['"]\s*$") {
            throw "Missing TOML $field in $name"
        }
    }
    if ($content -notmatch '(?m)^developer_instructions\s*=\s*"""') {
        throw "Missing developer_instructions in $name"
    }
    if ($content -match '(?m)^(sandbox_mode|approval_policy)\s*=') {
        throw "Agent profile must inherit parent permissions: $name"
    }
}

$researchPath = Join-Path (Join-Path $root "docs") "WELLBEING_SKILLS_RESEARCH.md"
if (-not (Test-Path -LiteralPath $researchPath -PathType Leaf)) {
    throw "Missing wellbeing research catalogue: $researchPath"
}
$research = Get-Content -LiteralPath $researchPath -Raw
$ranks = [regex]::Matches($research, '(?m)^\|\s*(\d+)\s*\|') | ForEach-Object { $_.Groups[1].Value }
$expectedRanks = 1..50 | ForEach-Object { [string]$_ }
if (($ranks -join ",") -ne ($expectedRanks -join ",")) {
    throw "Research catalogue must contain ranked rows 1 through 50 exactly once."
}
if ($research -notmatch "project-fit shortlist" -or $research -notmatch "reference-only") {
    throw "Research catalogue must explain project-fit ranking and reference-only status."
}

Write-Host ""
Write-Host "AARAMORA agent resource checks passed." -ForegroundColor Green
Write-Host ("Skills: {0}" -f $expectedSkills.Count)
Write-Host ("Codex reviewer profiles: {0}" -f $expectedAgents.Count)
Write-Host ("Wellbeing/relationship repository candidates: {0}" -f $ranks.Count)
Write-Host "No files were modified."

        if ($content -notmatch $fieldPattern) {
            throw "Missing TOML $field in $name"
        }
    }
    if ($content -notmatch '(?m)^developer_instructions\s*=\s*"""') {
        throw "Missing developer_instructions in $name"
    }
    if ($content -match '(?m)^(sandbox_mode|approval_policy)\s*=') {
        throw "Agent profile must inherit parent permissions: $name"
    }
}

$researchPath = Join-Path (Join-Path $root "docs") "WELLBEING_SKILLS_RESEARCH.md"
if (-not (Test-Path -LiteralPath $researchPath -PathType Leaf)) {
    throw "Missing wellbeing research catalogue: $researchPath"
}
$research = Get-Content -LiteralPath $researchPath -Raw
$ranks = [regex]::Matches($research, '(?m)^\|\s*(\d+)\s*\|') | ForEach-Object { $_.Groups[1].Value }
$expectedRanks = 1..50 | ForEach-Object { [string]$_ }
if (($ranks -join ",") -ne ($expectedRanks -join ",")) {
    throw "Research catalogue must contain ranked rows 1 through 50 exactly once."
}
if ($research -notmatch "project-fit shortlist" -or $research -notmatch "reference-only") {
    throw "Research catalogue must explain project-fit ranking and reference-only status."
}

Write-Host ""
Write-Host "AARAMORA agent resource checks passed." -ForegroundColor Green
Write-Host ("Skills: {0}" -f $expectedSkills.Count)
Write-Host ("Codex reviewer profiles: {0}" -f $expectedAgents.Count)
Write-Host ("Wellbeing/relationship repository candidates: {0}" -f $ranks.Count)
Write-Host "No files were modified."

    if ($content -notmatch $namePattern) {
        throw "Skill name does not match its folder: $name"
    }
    if ($content -notmatch "(?m)^description:\s*.+$") {
        throw "Skill description is missing: $name"
    }
}

$agentRoot = Join-Path $root ".codex\agents"
foreach ($name in $expectedAgents) {
    $file = Join-Path $agentRoot $name
    if (-not (Test-Path -LiteralPath $file -PathType Leaf)) {
        throw "Missing Codex agent profile: $file"
    }
    $content = Get-Content -LiteralPath $file -Raw
    foreach ($field in @("name", "description")) {
        if ($content -notmatch "(?m)^$field\s*=\s*['"].+['"]\s*$") {
            throw "Missing TOML $field in $name"
        }
    }
    if ($content -notmatch '(?m)^developer_instructions\s*=\s*"""') {
        throw "Missing developer_instructions in $name"
    }
    if ($content -match '(?m)^(sandbox_mode|approval_policy)\s*=') {
        throw "Agent profile must inherit parent permissions: $name"
    }
}

$researchPath = Join-Path (Join-Path $root "docs") "WELLBEING_SKILLS_RESEARCH.md"
if (-not (Test-Path -LiteralPath $researchPath -PathType Leaf)) {
    throw "Missing wellbeing research catalogue: $researchPath"
}
$research = Get-Content -LiteralPath $researchPath -Raw
$ranks = [regex]::Matches($research, '(?m)^\|\s*(\d+)\s*\|') | ForEach-Object { $_.Groups[1].Value }
$expectedRanks = 1..50 | ForEach-Object { [string]$_ }
if (($ranks -join ",") -ne ($expectedRanks -join ",")) {
    throw "Research catalogue must contain ranked rows 1 through 50 exactly once."
}
if ($research -notmatch "project-fit shortlist" -or $research -notmatch "reference-only") {
    throw "Research catalogue must explain project-fit ranking and reference-only status."
}

Write-Host ""
Write-Host "AARAMORA agent resource checks passed." -ForegroundColor Green
Write-Host ("Skills: {0}" -f $expectedSkills.Count)
Write-Host ("Codex reviewer profiles: {0}" -f $expectedAgents.Count)
Write-Host ("Wellbeing/relationship repository candidates: {0}" -f $ranks.Count)
Write-Host "No files were modified."

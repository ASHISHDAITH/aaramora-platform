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
    "peer-support-and-human-connection",
    "quiet-space-experience",
    "guided-reflection-and-puzzle"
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
    "peer-support-reviewer.toml",
    "quiet-space-reviewer.toml",
    "reflection-safety-reviewer.toml"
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
    $namePattern = '(?m)^name:\s*' + [regex]::Escape($name) + '\s*$'
    if ($content -notmatch $namePattern) {
        throw "Skill name does not match its folder: $name"
    }
    $descriptionPattern = '(?m)^description:\s*.+$'
    if ($content -notmatch $descriptionPattern) {
        throw "Skill description is missing: $name"
    }
}

$agentRoot = Join-Path $root ".codex\agents"
foreach ($name in $expectedAgents) {
    $file = Join-Path $agentRoot $name
    if (-not (Test-Path -LiteralPath $file -PathType Leaf)) {
        throw "Missing Codex agent profile: $file"
    }

    # Read individual lines. Get-Content removes CR/LF terminators, avoiding
    # end-of-line regex problems in Windows PowerShell 5.1 with CRLF files.
    $lines = @(Get-Content -LiteralPath $file)
    $expectedName = [System.IO.Path]::GetFileNameWithoutExtension($name)

    $nameLine = $lines | Where-Object { $_ -match '^\s*name\s*=\s*"[^"]+"\s*$' } | Select-Object -First 1
    if (-not $nameLine) {
        throw "Missing TOML name in $name"
    }
    $nameMatch = [regex]::Match($nameLine, '^\s*name\s*=\s*"([^"]+)"\s*$')
    if (-not $nameMatch.Success -or $nameMatch.Groups[1].Value -ne $expectedName) {
        throw "TOML name does not match filename in $name"
    }

    $descriptionLine = $lines | Where-Object { $_ -match '^\s*description\s*=\s*"[^"]+"\s*$' } | Select-Object -First 1
    if (-not $descriptionLine) {
        throw "Missing TOML description in $name"
    }

    $instructionsLine = $lines | Where-Object { $_ -match '^\s*developer_instructions\s*=\s*"""\s*$' } | Select-Object -First 1
    if (-not $instructionsLine) {
        throw "Missing developer_instructions in $name"
    }

    $permissionLine = $lines | Where-Object { $_ -match '^\s*(sandbox_mode|approval_policy)\s*=' } | Select-Object -First 1
    if ($permissionLine) {
        throw "Agent profile must inherit parent permissions: $name"
    }
}

$quietSpacePath = Join-Path $root "quiet-space.html"
$quietScriptPath = Join-Path $root "quiet-space.js"
$quietTestsPath = Join-Path (Join-Path $root "tests") "check_quiet_space.py"
$quietDecisionPath = Join-Path (Join-Path $root "docs") "QUIET_SPACE_DECISIONS.md"
foreach ($requiredPath in @($quietSpacePath, $quietScriptPath, $quietTestsPath, $quietDecisionPath)) {
    if (-not (Test-Path -LiteralPath $requiredPath -PathType Leaf)) {
        throw "Missing Quiet Space release file: $requiredPath"
    }
}

$researchPath = Join-Path (Join-Path $root "docs") "WELLBEING_SKILLS_RESEARCH.md"
if (-not (Test-Path -LiteralPath $researchPath -PathType Leaf)) {
    throw "Missing wellbeing research catalogue: $researchPath"
}
$research = Get-Content -LiteralPath $researchPath -Raw
$rankPattern = '(?m)^\|\s*(\d+)\s*\|'
$ranks = [regex]::Matches($research, $rankPattern) | ForEach-Object { $_.Groups[1].Value }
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
Write-Host "Quiet Space page, script, tests and decisions: present"
Write-Host "No files were modified."

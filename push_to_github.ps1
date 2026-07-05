#!/usr/bin/env pwsh
# Push AI Policy Generator to GitHub - Windows PowerShell Script
# Simply modify YOUR_USERNAME and run this script

param(
    [Parameter(Mandatory=$false)]
    [string]$GitHubUsername,
    
    [Parameter(Mandatory=$false)]
    [string]$BranchName = "main",
    
    [Parameter(Mandatory=$false)]
    [switch]$UseSSH = $false
)

# Colors for output
$Success = "Green"
$Warning = "Yellow"
$Error = "Red"
$Info = "Cyan"

Write-Host "`n========================================" -ForegroundColor $Info
Write-Host "AI Policy Generator - GitHub Push" -ForegroundColor $Info
Write-Host "========================================`n" -ForegroundColor $Info

# Check if GitHub username provided
if (-not $GitHubUsername) {
    Write-Host "GitHub username not provided!" -ForegroundColor $Warning
    $GitHubUsername = Read-Host "Please enter your GitHub username"
}

# Validate GitHub username
if ($GitHubUsername -match "^[a-zA-Z0-9]([a-zA-Z0-9-]{0,38}[a-zA-Z0-9])?$") {
    Write-Host "✓ Username valid: $GitHubUsername" -ForegroundColor $Success
} else {
    Write-Host "✗ Invalid GitHub username format" -ForegroundColor $Error
    exit 1
}

# Git path
$GitPath = "C:\Program Files\Git\bin\git.exe"

if (-not (Test-Path $GitPath)) {
    Write-Host "✗ Git not found. Please install Git for Windows." -ForegroundColor $Error
    exit 1
}

Write-Host "✓ Git found at: $GitPath`n" -ForegroundColor $Success

# Navigate to project
$ProjectPath = "C:\Users\taish\OneDrive\Desktop\new\ai-policy-generator"
if (-not (Test-Path $ProjectPath)) {
    Write-Host "✗ Project not found at: $ProjectPath" -ForegroundColor $Error
    exit 1
}

Set-Location $ProjectPath
Write-Host "✓ Working directory: $ProjectPath`n" -ForegroundColor $Success

# Determine repository URL
if ($UseSSH) {
    $RepoUrl = "git@github.com:$GitHubUsername/ai-policy-generator.git"
    Write-Host "Using SSH URL" -ForegroundColor $Info
} else {
    $RepoUrl = "https://github.com/$GitHubUsername/ai-policy-generator.git"
    Write-Host "Using HTTPS URL" -ForegroundColor $Info
}

Write-Host "Repository URL: $RepoUrl`n" -ForegroundColor $Info

# Check if remote already exists
$RemoteCheck = & $GitPath remote -v 2>&1
if ($RemoteCheck -match "origin") {
    Write-Host "⚠ Remote 'origin' already exists. Removing..." -ForegroundColor $Warning
    & $GitPath remote remove origin
}

# Add remote
Write-Host "Adding remote origin..." -ForegroundColor $Info
& $GitPath remote add origin $RepoUrl
if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ Failed to add remote" -ForegroundColor $Error
    exit 1
}
Write-Host "✓ Remote added successfully`n" -ForegroundColor $Success

# Verify remote
Write-Host "Verifying remote..." -ForegroundColor $Info
$RemoteUrl = & $GitPath remote get-url origin
Write-Host "✓ Remote verified: $RemoteUrl`n" -ForegroundColor $Success

# Rename branch to main
$CurrentBranch = & $GitPath rev-parse --abbrev-ref HEAD
if ($CurrentBranch -ne $BranchName) {
    Write-Host "Renaming branch from '$CurrentBranch' to '$BranchName'..." -ForegroundColor $Info
    & $GitPath branch -m $CurrentBranch $BranchName
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Branch renamed to '$BranchName'`n" -ForegroundColor $Success
    } else {
        Write-Host "⚠ Could not rename branch (might already be '$BranchName')`n" -ForegroundColor $Warning
    }
}

# Show commit history
Write-Host "Commit History:" -ForegroundColor $Info
& $GitPath log --oneline -5
Write-Host ""

# Confirm before pushing
Write-Host "About to push to GitHub. Continue?" -ForegroundColor $Warning
$Confirmation = Read-Host "Type 'yes' to continue, anything else to cancel"

if ($Confirmation -ne "yes") {
    Write-Host "❌ Push cancelled by user" -ForegroundColor $Warning
    exit 0
}

# Push to GitHub
Write-Host "`nPushing to GitHub..." -ForegroundColor $Info
& $GitPath push -u origin $BranchName

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n========================================" -ForegroundColor $Success
    Write-Host "✓ SUCCESS! Repository pushed to GitHub!" -ForegroundColor $Success
    Write-Host "========================================`n" -ForegroundColor $Success
    
    Write-Host "Your repository is available at:" -ForegroundColor $Info
    Write-Host "https://github.com/$GitHubUsername/ai-policy-generator`n" -ForegroundColor $Success
    
    Write-Host "Next steps:" -ForegroundColor $Info
    Write-Host "1. Visit your repository on GitHub" -ForegroundColor $Info
    Write-Host "2. Add topics: ai, python, fastapi, openai, saas" -ForegroundColor $Info
    Write-Host "3. Update repository description if needed" -ForegroundColor $Info
    Write-Host "4. Share your repository with others!" -ForegroundColor $Info
} else {
    Write-Host "`n========================================" -ForegroundColor $Error
    Write-Host "✗ Push failed! Check the error above." -ForegroundColor $Error
    Write-Host "========================================`n" -ForegroundColor $Error
    exit 1
}

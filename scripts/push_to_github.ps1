<#
.SYNOPSIS
  Helper script to push the current repository to GitHub.

.DESCRIPTION
  This script prepares a branch, commits local changes, and pushes to a remote GitHub repository.
  It supports creating the remote repo using the GitHub CLI (`gh`) if available, or adding a remote URL.

.NOTES
  You must run this script locally. The assistant cannot push on your behalf.
  Ensure you have authenticated git (credential manager) or `gh auth login` before running.

USAGE
  Set the variables below and run in PowerShell from the repository root:
    .\scripts\push_to_github.ps1 -GitHubUser "your-username" -RepoName "spam_email" -Branch "main"
#>

param(
    [Parameter(Mandatory=$true)][string]$GitHubUser,
    [Parameter(Mandatory=$true)][string]$RepoName,
    [string]$Branch = "main",
    [string]$CommitMessage = "chore: add project files for spam_email"
)

function ExitIfError($code, $msg) {
    if ($code -ne 0) {
        Write-Error $msg
        exit $code
    }
}

Write-Host "Repository root: $(Get-Location)"

# Ensure git is available
git --version > $null 2>&1
ExitIfError($LASTEXITCODE, "git is not installed or not on PATH")

# Check if gh is available
$ghAvailable = $false
try { gh --version > $null 2>&1; $ghAvailable = $true } catch { $ghAvailable = $false }

Write-Host "Using branch: $Branch"

if ($ghAvailable) {
    Write-Host "GitHub CLI detected. Will attempt to create repo if it doesn't exist."
    # Create repo under your account if it doesn't exist and set remote
    gh repo view $GitHubUser/$RepoName > $null 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Creating repository $GitHubUser/$RepoName via gh..."
        gh repo create $GitHubUser/$RepoName --public --confirm
        ExitIfError($LASTEXITCODE, "Failed to create repo via gh")
    } else {
        Write-Host "Remote repo already exists on GitHub."
    }
    # Set remote origin to the repo
    git remote remove origin 2>$null
    git remote add origin https://github.com/$GitHubUser/$RepoName.git
} else {
    Write-Host "GitHub CLI (gh) not found. Make sure you created the repository on GitHub and set credentials."
    $remoteUrl = "https://github.com/$GitHubUser/$RepoName.git"
    Write-Host "Adding remote origin -> $remoteUrl"
    git remote remove origin 2>$null
    git remote add origin $remoteUrl
}

# Create branch if not exists
git rev-parse --verify $Branch > $null 2>&1
if ($LASTEXITCODE -ne 0) {
    git checkout -b $Branch
} else {
    git checkout $Branch
}

# Stage and commit
git add .
git commit -m "$CommitMessage" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "No changes to commit or commit failed. Continuing to push existing branch."
}

Write-Host "Pushing to origin/$Branch..."
git push -u origin $Branch
ExitIfError($LASTEXITCODE, "git push failed. Check authentication and remote URL.")

Write-Host "Push complete. Visit https://github.com/$GitHubUser/$RepoName to view the repository."

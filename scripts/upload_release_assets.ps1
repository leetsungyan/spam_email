<#
Uploads model artifacts to a GitHub release using `gh` CLI.

Usage:
  .\scripts\upload_release_assets.ps1 -Tag v0.1

Requires:
  - GitHub CLI (`gh`) installed and authenticated (gh auth login)
  - The release tag must exist or you can pass -CreateRelease to create it
#>

param(
    [Parameter(Mandatory=$true)][string]$Tag,
    [switch]$CreateRelease
)

function ExitIfError($code, $msg) {
    if ($code -ne 0) { Write-Error $msg; exit $code }
}

git --version > $null 2>&1
ExitIfError($LASTEXITCODE, 'git not available')

gh --version > $null 2>&1
ExitIfError($LASTEXITCODE, 'GitHub CLI (gh) not available. Install and login: gh auth login')

if ($CreateRelease) {
    gh release create $Tag --title $Tag --notes "Release $Tag" --yes
    ExitIfError($LASTEXITCODE, "Failed to create release $Tag")
}

$assets = @('models/logreg_tuned.joblib','models/tfidf_vectorizer.joblib')
foreach ($a in $assets) {
    if (-Not (Test-Path $a)) { Write-Warning "$a not found; skipping"; continue }
    Write-Host "Uploading $a to release $Tag..."
    gh release upload $Tag $a --clobber
    ExitIfError($LASTEXITCODE, "Failed to upload $a")
}

Write-Host "Release assets uploaded (if present)."

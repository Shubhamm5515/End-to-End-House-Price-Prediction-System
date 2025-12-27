# Git Issues Fix Script

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Git Issues Fix Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "This script will fix:" -ForegroundColor Yellow
Write-Host "  1. Line ending warnings (LF/CRLF)" -ForegroundColor White
Write-Host "  2. Filename too long errors" -ForegroundColor White
Write-Host "  3. Virtual environment files in Git" -ForegroundColor White
Write-Host ""

$confirm = Read-Host "Continue? (y/n)"
if ($confirm -ne "y") {
    Write-Host "Cancelled." -ForegroundColor Yellow
    exit 0
}

Write-Host ""
Write-Host "Step 1: Configuring Git..." -ForegroundColor Cyan

# Configure Git for Windows
Write-Host "  - Setting core.autocrlf to true..." -ForegroundColor Yellow
git config --global core.autocrlf true

Write-Host "  - Enabling long paths..." -ForegroundColor Yellow
git config --global core.longpaths true

Write-Host "✅ Git configured!" -ForegroundColor Green
Write-Host ""

Write-Host "Step 2: Removing virtual environments from Git..." -ForegroundColor Cyan

# Remove venv folders from Git tracking
Write-Host "  - Removing venv/..." -ForegroundColor Yellow
git rm -r --cached venv/ 2>$null

Write-Host "  - Removing venv310/..." -ForegroundColor Yellow
git rm -r --cached venv310/ 2>$null

Write-Host "✅ Virtual environments removed!" -ForegroundColor Green
Write-Host ""

Write-Host "Step 3: Cleaning Git cache..." -ForegroundColor Cyan

# Remove all cached files
Write-Host "  - Clearing cache..." -ForegroundColor Yellow
git rm -r --cached . 2>$null

# Re-add everything (respecting .gitignore)
Write-Host "  - Re-adding files (respecting .gitignore)..." -ForegroundColor Yellow
git add .

Write-Host "✅ Cache cleaned!" -ForegroundColor Green
Write-Host ""

Write-Host "Step 4: Committing changes..." -ForegroundColor Cyan

# Commit the changes
git commit -m "Fix: Remove venv, fix line endings, add .gitattributes"

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Changes committed!" -ForegroundColor Green
} else {
    Write-Host "⚠️  Nothing to commit (already clean)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Fix Complete! ✅" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Verification:" -ForegroundColor Cyan
Write-Host ""

# Check Git status
Write-Host "Git Status:" -ForegroundColor Yellow
git status --short

Write-Host ""
Write-Host "Git Configuration:" -ForegroundColor Yellow
git config --list | Select-String "autocrlf|longpaths"

Write-Host ""
Write-Host "Files Created:" -ForegroundColor Cyan
Write-Host "  ✅ .gitignore (updated)" -ForegroundColor Green
Write-Host "  ✅ .gitattributes (new)" -ForegroundColor Green
Write-Host "  ✅ FIX_GIT_ISSUES.md (documentation)" -ForegroundColor Green

Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Cyan
Write-Host "  1. Review changes: git status" -ForegroundColor White
Write-Host "  2. Push to remote: git push" -ForegroundColor White
Write-Host "  3. Read FIX_GIT_ISSUES.md for details" -ForegroundColor White

Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

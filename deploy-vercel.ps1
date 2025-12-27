# Vercel Deployment Script for House Price Predictor

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Vercel Deployment - Frontend Only" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Vercel CLI is installed
Write-Host "Checking Vercel CLI..." -ForegroundColor Yellow
$vercelInstalled = Get-Command vercel -ErrorAction SilentlyContinue

if (-not $vercelInstalled) {
    Write-Host "❌ Vercel CLI not found!" -ForegroundColor Red
    Write-Host "Installing Vercel CLI..." -ForegroundColor Yellow
    npm install -g vercel
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Failed to install Vercel CLI!" -ForegroundColor Red
        Write-Host "Please install manually: npm install -g vercel" -ForegroundColor Yellow
        exit 1
    }
    Write-Host "✅ Vercel CLI installed!" -ForegroundColor Green
} else {
    Write-Host "✅ Vercel CLI found!" -ForegroundColor Green
}

Write-Host ""

# Check if vercel.json exists
if (-not (Test-Path "vercel.json")) {
    Write-Host "❌ vercel.json not found!" -ForegroundColor Red
    Write-Host "Please ensure vercel.json exists in the project root." -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ vercel.json found!" -ForegroundColor Green
Write-Host ""

# Prompt for backend URL
Write-Host "⚠️  IMPORTANT: You need a backend URL!" -ForegroundColor Yellow
Write-Host "Options:" -ForegroundColor Cyan
Write-Host "  1. Deploy backend to Railway first (recommended)" -ForegroundColor White
Write-Host "  2. Use existing backend URL" -ForegroundColor White
Write-Host "  3. Skip for now (use localhost)" -ForegroundColor White
Write-Host ""

$backendChoice = Read-Host "Enter choice (1/2/3)"

if ($backendChoice -eq "1") {
    Write-Host ""
    Write-Host "📝 Deploy Backend to Railway:" -ForegroundColor Cyan
    Write-Host "  1. Install Railway CLI: npm install -g @railway/cli" -ForegroundColor White
    Write-Host "  2. Login: railway login" -ForegroundColor White
    Write-Host "  3. Initialize: railway init" -ForegroundColor White
    Write-Host "  4. Deploy: railway up" -ForegroundColor White
    Write-Host "  5. Get URL: railway domain" -ForegroundColor White
    Write-Host ""
    Write-Host "After deploying, run this script again with option 2." -ForegroundColor Yellow
    exit 0
}
elseif ($backendChoice -eq "2") {
    Write-Host ""
    $backendUrl = Read-Host "Enter your backend URL (e.g., https://your-app.railway.app)"
    
    # Update frontend/app.js
    Write-Host "Updating frontend/app.js with backend URL..." -ForegroundColor Yellow
    
    $appJsPath = "frontend/app.js"
    $content = Get-Content $appJsPath -Raw
    $content = $content -replace "https://your-backend-url\.railway\.app", $backendUrl
    Set-Content $appJsPath $content
    
    Write-Host "✅ Backend URL updated!" -ForegroundColor Green
}
else {
    Write-Host "⚠️  Using localhost backend (for development only)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "🚀 Deploying to Vercel..." -ForegroundColor Cyan
Write-Host ""

# Check if logged in
Write-Host "Checking Vercel authentication..." -ForegroundColor Yellow
vercel whoami 2>$null

if ($LASTEXITCODE -ne 0) {
    Write-Host "Please login to Vercel..." -ForegroundColor Yellow
    vercel login
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Login failed!" -ForegroundColor Red
        exit 1
    }
}

Write-Host "✅ Authenticated!" -ForegroundColor Green
Write-Host ""

# Deploy
Write-Host "Deploying to Vercel..." -ForegroundColor Cyan
Write-Host ""

# Ask for deployment type
Write-Host "Deployment type:" -ForegroundColor Cyan
Write-Host "  1. Preview (test deployment)" -ForegroundColor White
Write-Host "  2. Production (live deployment)" -ForegroundColor White
Write-Host ""

$deployType = Read-Host "Enter choice (1/2)"

if ($deployType -eq "2") {
    Write-Host ""
    Write-Host "Deploying to PRODUCTION..." -ForegroundColor Yellow
    vercel --prod
} else {
    Write-Host ""
    Write-Host "Deploying PREVIEW..." -ForegroundColor Yellow
    vercel
}

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "❌ Deployment failed!" -ForegroundColor Red
    Write-Host "Check the error messages above." -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Deployment Complete! ✅" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📱 Your app is now live!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "  1. Open the URL shown above" -ForegroundColor White
Write-Host "  2. Test the prediction functionality" -ForegroundColor White
Write-Host "  3. Share the URL with users" -ForegroundColor White
Write-Host ""
Write-Host "📚 Documentation:" -ForegroundColor Cyan
Write-Host "  - Full guide: VERCEL_DEPLOYMENT.md" -ForegroundColor White
Write-Host "  - User guide: USER_GUIDE.md" -ForegroundColor White
Write-Host ""
Write-Host "🔧 Useful commands:" -ForegroundColor Cyan
Write-Host "  vercel logs        - View deployment logs" -ForegroundColor White
Write-Host "  vercel ls          - List deployments" -ForegroundColor White
Write-Host "  vercel --prod      - Deploy to production" -ForegroundColor White
Write-Host ""

Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

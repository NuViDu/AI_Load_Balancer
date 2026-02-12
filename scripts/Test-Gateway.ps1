# Test-Gateway.ps1
# This script tests your Portkey Gateway with the three configurations we created.

# 1. Load your API keys from .env
if (Test-Path ".env") {
    Get-Content .env | Where-Object { $_ -match "=" } | ForEach-Object {
        $name, $value = $_.Split('=', 2)
        [System.Environment]::SetEnvironmentVariable($name.Trim(), $value.Trim(), "Process")
    }
    Write-Host "✅ Loaded keys from .env" -ForegroundColor Green
} else {
    Write-Error "Could not find .env file. Please create it first!"
    exit
}

function Send-TestRequest {
    param($ConfigName, $ConfigFile, $Model)
    
    Write-Host "`n--- Testing: $ConfigName ---" -ForegroundColor Cyan
    $configJson = Get-Content $ConfigFile -Raw -ErrorAction Stop
    
    # NEW: Replace "env.VAR_NAME" placeholders with actual values from your environment
    $envVars = $configJson | Select-String -Pattern "env\.(\w+)" -AllMatches
    foreach ($match in $envVars.Matches) {
        $varName = $match.Groups[1].Value
        $realValue = [System.Environment]::GetEnvironmentVariable($varName, "Process")
        if ($realValue) {
            $configJson = $configJson.Replace("env.$varName", $realValue)
        } else {
            Write-Host "⚠️ Warning: Environment variable '$varName' not found." -ForegroundColor Yellow
        }
    }

    # Compress JSON for the header
    $configJson = $configJson -replace '[\r\n]', '' -replace '\s+', ' '
    
    $headers = @{
        "x-portkey-config" = $configJson
        "Content-Type"     = "application/json"
    }
    
    $body = @{
        model = $Model
        messages = @(
            @{ role = "user"; content = "Say 'Portkey is working!' in 3 words." }
        )
    } | ConvertTo-Json
    
    try {
        $response = Invoke-RestMethod -Uri "http://localhost:8787/v1/chat/completions" -Method Post -Headers $headers -Body $body
        Write-Host "Response: $($response.choices[0].message.content)" -ForegroundColor White
        Write-Host "✅ Success!" -ForegroundColor Green
    } catch {
        Write-Host "❌ Failed: $($_.Exception.Message)" -ForegroundColor Red
        if ($_.ErrorDetails) { Write-Host "Details: $($_.ErrorDetails.Message)" }
    }
}

# Run the tests
Write-Host "Starting tests via http://localhost:8787/v1..." -ForegroundColor Yellow

# Test 1: OpenAI (Skipped - Paid)
# Send-TestRequest "OpenAI (Load Balanced)" "configs/openai-load-balancer.json" "gpt-4o"

# Test 2: Google Gemini (Free Tier)
Send-TestRequest "Google Gemini (Free Tier)" "configs/google-load-balancer.json" "gemini-flash-latest"

# Test 3: Groq (Free Tier)
# Note: You need to add GROQ_API_KEY to .env first!
if ($env:GROQ_API_KEY) {
    Send-TestRequest "Groq (Free Tier)" "configs/groq-load-balancer.json" "llama-3.1-8b-instant"
} else {
    Write-Host "`n--- Testing: Groq (Skipped) ---" -ForegroundColor Yellow
    Write-Host "⚠️  Skipping Groq test because GROQ_API_KEY is missing from .env" -ForegroundColor Yellow
}

# Test 4: Free Tier Failover (Google -> Groq)
Send-TestRequest "Free Tier Failover" "configs/multi-provider-failover.json" "gemini-flash-latest"

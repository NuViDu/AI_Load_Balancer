# Publish AI Load Balancer to Docker Hub
# This script tags and pushes the image to Docker Hub

Write-Host "🐳 Publishing AI Load Balancer to Docker Hub..." -ForegroundColor Cyan
Write-Host ""

# Tag the image
Write-Host "📦 Tagging image as himmelvind2/ai-load-balancer:latest..." -ForegroundColor Yellow
docker tag aiproject-proxy:latest himmelvind2/ai-load-balancer:latest

Write-Host "📦 Tagging image as himmelvind2/ai-load-balancer:v1.0..." -ForegroundColor Yellow
docker tag aiproject-proxy:latest himmelvind2/ai-load-balancer:v1.0

# Push to Docker Hub
Write-Host ""
Write-Host "⬆️  Pushing himmelvind2/ai-load-balancer:latest..." -ForegroundColor Green
docker push himmelvind2/ai-load-balancer:latest

Write-Host ""
Write-Host "⬆️  Pushing himmelvind2/ai-load-balancer:v1.0..." -ForegroundColor Green
docker push himmelvind2/ai-load-balancer:v1.0

Write-Host ""
Write-Host "✅ Successfully published to Docker Hub!" -ForegroundColor Green
Write-Host "   Image: himmelvind2/ai-load-balancer" -ForegroundColor Cyan
Write-Host "   Tags: latest, v1.0" -ForegroundColor Cyan

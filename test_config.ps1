# Test script to verify MCP server configuration
Write-Host "Testing MCP Server Configuration..." -ForegroundColor Cyan
Write-Host ""

# Check if config file exists
$configPath = "$env:APPDATA\Claude\claude_desktop_config.json"
Write-Host "1. Config file exists: $(Test-Path $configPath)" -ForegroundColor $(if (Test-Path $configPath) { "Green" } else { "Red" })

# Check if config is valid JSON
try {
    $config = Get-Content $configPath -Raw | ConvertFrom-Json
    Write-Host "2. Config is valid JSON: True" -ForegroundColor Green
    Write-Host "   MCP Servers found: $($config.mcpServers.PSObject.Properties.Count)" -ForegroundColor Yellow
    foreach ($server in $config.mcpServers.PSObject.Properties) {
        Write-Host "   - $($server.Name): $($server.Value.command)" -ForegroundColor Yellow
    }
} catch {
    Write-Host "2. Config is valid JSON: False" -ForegroundColor Red
    Write-Host "   Error: $_" -ForegroundColor Red
}

# Check if node.exe exists
$nodePath = "C:\Program Files\nodejs\node.exe"
Write-Host "3. Node.exe exists: $(Test-Path $nodePath)" -ForegroundColor $(if (Test-Path $nodePath) { "Green" } else { "Red" })

# Check if server file exists
$serverPath = "C:\Users\nitin\Desktop\Trade\zerodha-trade\mcp_server.js"
Write-Host "4. Server file exists: $(Test-Path $serverPath)" -ForegroundColor $(if (Test-Path $serverPath) { "Green" } else { "Red" })

# Check if node_modules exists
$nodeModulesPath = "C:\Users\nitin\Desktop\Trade\zerodha-trade\node_modules"
Write-Host "5. node_modules exists: $(Test-Path $nodeModulesPath)" -ForegroundColor $(if (Test-Path $nodeModulesPath) { "Green" } else { "Red" })

# Check if MCP SDK is installed
$sdkPath = "C:\Users\nitin\Desktop\Trade\zerodha-trade\node_modules\@modelcontextprotocol\sdk"
Write-Host "6. MCP SDK installed: $(Test-Path $sdkPath)" -ForegroundColor $(if (Test-Path $sdkPath) { "Green" } else { "Red" })

# Test if server can start
Write-Host ""
Write-Host "7. Testing server startup..." -ForegroundColor Cyan
$testProcess = Start-Process -FilePath $nodePath -ArgumentList $serverPath -WorkingDirectory "C:\Users\nitin\Desktop\Trade\zerodha-trade" -NoNewWindow -PassThru -RedirectStandardError "test_error.txt" -RedirectStandardOutput "test_output.txt"
Start-Sleep -Seconds 2
if ($testProcess.HasExited) {
    Write-Host "   Server exited with code: $($testProcess.ExitCode)" -ForegroundColor Red
    if (Test-Path "test_error.txt") {
        Write-Host "   Error output:" -ForegroundColor Red
        Get-Content "test_error.txt" | ForEach-Object { Write-Host "   $_" -ForegroundColor Red }
    }
} else {
    Write-Host "   Server is running (PID: $($testProcess.Id))" -ForegroundColor Green
    Stop-Process -Id $testProcess.Id -Force
}
Remove-Item -Path "test_error.txt","test_output.txt" -ErrorAction SilentlyContinue

Write-Host ""
Write-Host "Configuration check complete!" -ForegroundColor Cyan









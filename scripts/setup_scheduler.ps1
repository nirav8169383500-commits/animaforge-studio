# AnimaForge Studio - Windows Task Scheduler Daily Automation Setup
$TaskName = "AnimaForgeStudioAutopilot"
$PythonExe = "C:\dev\projects\animaforge-studio\venv\Scripts\python.exe"
$ScriptPath = "C:\dev\projects\animaforge-studio\scripts\autopilot.py"

$Action = New-ScheduledTaskAction -Execute "$PythonExe" -Argument "$ScriptPath"
$Trigger = New-ScheduledTaskTrigger -Daily -At "09:00AM"
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable

Register-ScheduledTask -TaskName "$TaskName" -Action $Action -Trigger $Trigger -Settings $Settings -Description "Automated daily Category 4 YouTube Shorts generation using AnimaForge Studio (Remotion + Whisper + Edge-TTS)" -Force

Write-Host "Successfully registered daily Windows Task Scheduler job: $TaskName" -ForegroundColor Green

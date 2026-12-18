# OnyxIO capture. Read only: sends nothing to the keyboard, just restarts IO Center with its protocol log
# switched on and collects the logs. Serial numbers, user name and key presses are removed before zipping.
# -Tasten: key and macro lines stay in (only press the keys from the README!)  -Name: name of the zip
# -Pruefen <folder>: filter the logs of that folder into <folder>\out and stop, without IO Center (for testing)
param([switch]$Tasten, [string]$Name = '', [string]$Pruefen = '')
$ErrorActionPreference = 'Stop'
$de = (Get-UICulture).TwoLetterISOLanguageName -eq 'de'
function Say($german, $english, $color = 'Gray') { Write-Host $(if ($de) { $german } else { $english }) -F $color }

# Dropped: song titles, the raw USB packets (they repeat everything in hex, key presses too), and without -Tasten
# all key presses and macro contents
$bad = 'MediaDock|media_dock|SerialNumber|bq_hid\.dev:'
if (!$Tasten) { $bad += '|Input ?Event|Action ?Fired|Recording|macros|pressed|released' }

function Protect-Logs($from, $to) {
    $files = Get-ChildItem $from -File | Where-Object { $_.Extension -in '.log', '.txt' }
    $all = ($files | ForEach-Object { [IO.File]::ReadAllText($_.FullName) }) -join "`n"
    # serial numbers: as IO Center writes them, and as the last part of a USB device path
    $sn = '(?:Serial:\s*"?|\bSN:?\s*"?|VID_\w{4}&PID_\w{4}(?:&\w+)*[\\#]+)([\w.-]{6,})(?![\w&.-])'
    $serials = @([regex]::Matches($all, $sn, 'IgnoreCase') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique)
    $hex = @($serials | ForEach-Object { -join ([Text.Encoding]::ASCII.GetBytes($_) | ForEach-Object { $_.ToString('x2') }) })
    foreach ($f in $files) {
        $text = (([IO.File]::ReadAllText($f.FullName) -split '\r?\n') -notmatch $bad) -join "`r`n"
        foreach ($s in $serials + $hex) { $text = $text -replace [regex]::Escape($s), 'SERIAL' }
        $text = $text -replace '(Users[\\/]+)[^\\/"\r\n]+', '$1USER'
        foreach ($n in $env:USERNAME, $env:COMPUTERNAME) { if ($n) { $text = $text.Replace($n, 'USER') } }
        [IO.File]::WriteAllText((Join-Path $to $f.Name), $text)
    }
    $serials.Count
}

if ($Pruefen) {
    $Pruefen = (Resolve-Path $Pruefen).Path
    New-Item "$Pruefen\out" -ItemType Directory -Force | Out-Null
    "serials removed: " + (Protect-Logs $Pruefen "$Pruefen\out")
    exit
}

$io = "$env:ProgramFiles\IO Center\IO_Center.exe"
if (!(Test-Path $io)) { Say "IO Center nicht gefunden: $io" "IO Center not found: $io" Red; exit 1 }
$logs = "$env:LOCALAPPDATA\be quiet!\IO Center\logs"
$svc = "$env:ProgramData\be quiet!\bequietIOCenterService\logs"
$work = Join-Path $env:TEMP "onyxio-capture"
Remove-Item $work -Recurse -Force -EA SilentlyContinue
New-Item "$work\raw", "$work\out" -ItemType Directory | Out-Null

Say "IO Center wird neu gestartet ..." "Restarting IO Center ..." Cyan
Get-Process IO_Center -EA SilentlyContinue | Stop-Process -Force
Start-Sleep 2
$start = Get-Date
$env:QT_LOGGING_RULES = 'qlink*.debug=true;bq_hid*.debug=true'
Start-Process $io

Write-Host ""
Say "Mitschnitt laeuft. Jetzt in IO Center die Schritte aus der README machen." "Capturing. Now do the steps from the README in IO Center." Green
if ($Tasten) { Say "NUR die Tasten aus der README druecken, sie stehen im Mitschnitt." "Press ONLY the keys from the README, they end up in the capture." Yellow }
else { Say "Bitte nichts tippen, solange der Mitschnitt laeuft." "Please type nothing while capturing." }
Say "Fertig? Dann hier ENTER druecken." "Done? Press ENTER here." Yellow
while ($true) {
    # IO Center deletes old logs after a few seconds, so keep copying
    Get-ChildItem $logs, $svc -Filter *.log -EA SilentlyContinue |
        Where-Object LastWriteTime -ge $start |
        ForEach-Object { Copy-Item $_.FullName "$work\raw" -Force -EA SilentlyContinue }
    if ([Console]::KeyAvailable -and [Console]::ReadKey($true).Key -eq 'Enter') { break }
    Start-Sleep -Milliseconds 700
}

Say "Sammle und filtere ..." "Collecting and filtering ..." Cyan
@(
    "IO Center: " + (Get-Item $io).VersionInfo.ProductVersion
    "Windows:   " + [Environment]::OSVersion.VersionString
    ""
    Get-PnpDevice -EA SilentlyContinue | Where-Object InstanceId -match 'VID_373F' |
        Format-Table Status, Class, FriendlyName, InstanceId -AutoSize | Out-String -Width 300
) | Set-Content "$work\raw\geraet.txt" -Encoding UTF8
$n = Protect-Logs "$work\raw" "$work\out"

$zip = Join-Path ([Environment]::GetFolderPath('Desktop')) $(if ($Name) { "$Name.zip" } elseif ($Tasten) { "LightMount-Tasten.zip" } else { "LightMount-Mitschnitt.zip" })
Compress-Archive "$work\out\*" $zip -Force
Remove-Item $work -Recurse -Force
Write-Host ""
Say "Fertig: $zip" "Done: $zip" Green
Say "Entfernte Seriennummern: $n" "Serial numbers removed: $n"
Say "Diese Datei bitte in das GitHub-Issue ziehen. IO Center kann normal weiterlaufen." "Please drag this file into the GitHub issue. IO Center can keep running."
explorer.exe /select,"$zip"

# Technical Area installer. Double-click install.bat, or:
#   powershell -ExecutionPolicy Bypass -File install.ps1
#   powershell -ExecutionPolicy Bypass -File install.ps1 -GamePath "D:\Games\SP Football Life 2027"
#   ... -Check     look only: says what it would do and what is missing, changes nothing
#   ... -Remove    take Technical Area out again (career data is kept unless -Purge is given too)
#   ... -Version 0.57.1 / -NoIni / -Force (install even when a check fails)
# It copies the release (Technical Area, and the modules that come with it) into the game's SiderAddons folder, keeps a
# backup of every file it replaces, never replaces your own settings files, and puts the module lines in sider.ini in
# the right order. It never touches the game's own files or the save files. Everything it did is written to install.log.
param(
    [string]$GamePath = "",
    [string]$Version = "",
    [switch]$NoIni,
    [switch]$Check,
    [switch]$Remove,
    [switch]$Purge,
    [switch]$Force,
    [switch]$Elevated
)
$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$LINE = 'lua.module = "technical_area.lua"'
$NEED_TRANSFERS = 167                # the lowest AI transfers module this Technical Area works with (TA_INSTALL in technical_area.lua says the same)
$KNOWN_EXE = @(461007872)            # FL_2027.exe sizes of the game builds the in-memory features were measured on
# The games it can go into: the program and the name. Only the first has been tested.
$GAMES = @(@("FL_2027.exe", "SP Football Life 2027"), @("FL_2026.exe", "SP Football Life 2026"), @("PES2021.exe", "eFootball PES 2021"))
$script:log = @()
$script:problems = 0

function Say($text, $colour = "Gray") { Write-Host $text -ForegroundColor $colour; $script:log += $text }
function Good($text) { Say ("  ok   " + $text) "Green" }
function Warn($text) { Say ("  note " + $text) "Yellow" }
function Bad($text) { Say ("  STOP " + $text) "Red"; $script:problems++ }
function Done($code) {
    if ($script:taDir -and (Test-Path $script:taDir) -and -not $Check) {
        $stampNow = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
        Add-Content -Path (Join-Path $script:taDir "install.log") -Value (@("", "== " + $stampNow + " ==") + $script:log) -Encoding UTF8
    }
    exit $code
}
# where Sider is for the folder given: Football Life has it in SiderAddons; with PES 2021 it is a folder of its own, anywhere
function SiderOf($p) {
    if (-not $p) { return $null }
    if (Test-Path (Join-Path $p "SiderAddons\sider.ini")) { return (Join-Path $p "SiderAddons") }
    if ((Split-Path -Leaf $p) -ne "SiderAddons" -and (Test-Path (Join-Path $p "sider.ini")) -and (Test-Path (Join-Path $p "sider.exe"))) { return $p }
    return $null
}

# sider.ini is kept byte for byte: read with the encoding it has, written back the same way, same line ends
function ReadIni($path) {
    $b = [IO.File]::ReadAllBytes($path)
    if ($b.Length -ge 3 -and $b[0] -eq 0xEF -and $b[1] -eq 0xBB -and $b[2] -eq 0xBF) { $enc = New-Object Text.UTF8Encoding($true); $skip = 3 }
    elseif ($b.Length -ge 2 -and $b[0] -eq 0xFF -and $b[1] -eq 0xFE) { $enc = New-Object Text.UnicodeEncoding($false, $true); $skip = 2 }
    else { $enc = [Text.Encoding]::GetEncoding(28591); $skip = 0 }
    $text = $enc.GetString($b, $skip, $b.Length - $skip)
    $nl = "`r`n"; if ($text -notmatch "`r`n") { $nl = "`n" }
    return @{ enc = $enc; text = $text; nl = $nl; lines = [string[]]($text -split "`r?`n") }
}
function WriteIni($path, $ini, $lines) {
    $text = [string]::Join($ini.nl, $lines)
    $body = $ini.enc.GetBytes($text)
    $pre = $ini.enc.GetPreamble()
    [IO.File]::WriteAllBytes($path, [byte[]]($pre + $body))
}

Say "Technical Area installer" "White"

# 2. find the game: the folder given, where Windows says it was installed, the usual places on every drive, then ask
$guesses = @()
if ($GamePath) { $guesses += $GamePath.Trim('"').TrimEnd('\') }
$keys = @("HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*", "HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*", "HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*")
foreach ($k in $keys) {
    Get-ItemProperty $k -ErrorAction SilentlyContinue | Where-Object { $_.DisplayName -like "*Football Life 2027*" -and $_.InstallLocation } | ForEach-Object { $guesses += $_.InstallLocation.TrimEnd('\') }
}
$up = $here
for ($i = 0; $i -lt 4 -and $up; $i++) { $guesses += $up; $up = Split-Path -Parent $up }      # unzipped inside the game folder
foreach ($d in [IO.DriveInfo]::GetDrives() | Where-Object { $_.DriveType -eq "Fixed" -and $_.IsReady }) {
    foreach ($f in @("Games\SP Football Life 2027", "SP Football Life 2027", "Program Files (x86)\SP Football Life 2027", "Program Files\SP Football Life 2027", "Games\Football Life 2027")) { $guesses += (Join-Path $d.Name $f) }
}
$game = $null
foreach ($g in $guesses) { if (SiderOf $g) { $game = $g; break } }
if (-not $game -and $GamePath) { Warn ("No SiderAddons\sider.ini and no sider.exe in " + $GamePath) }
if (-not $game) {
    try {
        Add-Type -AssemblyName System.Windows.Forms
        $dlg = New-Object System.Windows.Forms.FolderBrowserDialog
        $dlg.Description = "Choose the game's folder, for example SP Football Life 2027 (the one that holds SiderAddons). For PES 2021, choose the folder of sider.exe"
        $dlg.ShowNewFolderButton = $false
        while (-not $game -and $dlg.ShowDialog() -eq "OK") {
            $p = $dlg.SelectedPath
            if ((Split-Path -Leaf $p) -eq "SiderAddons") { $p = Split-Path -Parent $p }
            if (SiderOf $p) { $game = $p } else { [void][System.Windows.Forms.MessageBox]::Show("Sider is not in that folder. Pick the game's main folder, or for PES 2021 the folder of sider.exe.", "Technical Area") }
        }
    } catch { }
}
while (-not $game) {
    $g = Read-Host "The game's folder, for example SP Football Life 2027 (the one that holds SiderAddons), for PES 2021 the folder of sider.exe, or Enter to give up"
    if (-not $g) { Bad "The game was not found."; Done 1 }
    $g = $g.Trim('"').TrimEnd('\')
    if (SiderOf $g) { $game = $g } else { Warn "Sider is not in that folder." }
}
$sider = SiderOf $game
$own = $sider -eq $game           # a Sider folder of its own: the game itself can be anywhere
$modules = Join-Path $sider "modules"
$script:taDir = Join-Path $modules "technical_area"
$iniPath = Join-Path $sider "sider.ini"
Good ("the game: " + $game)

# 1. that copy of the game must be closed (another copy running elsewhere does not matter)
$running = @(Get-Process -Name "FL_2027", "FL_2026", "PES2021" -ErrorAction SilentlyContinue | Where-Object { $own -or -not $_.Path -or $_.Path -like ($game + "\*") })
if ($running.Count) {
    Bad "The game is running. Close it and run the installer again."
    Done 1
}

# 3. may we write there? (a game under Program Files needs administrator rights: ask for them once)
$canWrite = $true
if (-not $Check) {
    try {
        if (-not (Test-Path $modules)) { New-Item -ItemType Directory -Force $modules | Out-Null }
        $probe = Join-Path $modules ("ta_write_test_" + [Guid]::NewGuid().ToString("N") + ".tmp")
        [IO.File]::WriteAllText($probe, "x"); Remove-Item $probe -Force
    } catch { $canWrite = $false }
    if (-not $canWrite) {
        if ($Elevated) { Bad ("Windows does not let this write to " + $modules + " even as administrator."); Done 1 }
        Warn "That folder needs administrator rights. Windows will ask once."
        $list = @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ('"' + $MyInvocation.MyCommand.Path + '"'), "-GamePath", ('"' + $game + '"'), "-Elevated")
        if ($Version) { $list += @("-Version", $Version) }
        foreach ($sw in @("NoIni", "Remove", "Purge", "Force")) { if ((Get-Variable $sw).Value) { $list += ("-" + $sw) } }
        try { $p = Start-Process powershell -ArgumentList $list -Verb RunAs -Wait -PassThru; exit $p.ExitCode }
        catch { Bad "Administrator rights were refused. Nothing was changed."; exit 1 }
    }
}

# ---- what this installer manages ------------------------------------------------------------------------------
# Modules in the order sider.ini must load them. Technical Area needs the transfers module; the others come in the
# same download when the release carries them. ML Home must load after Technical Area.
$CHAIN = @("fl27_write_guard.lua", "fl27_game.lua", "fl27_ai_transfers.lua", "fl27_regens.lua", "fl27_budget.lua", "technical_area.lua", "fl27_ml_home.lua", "ML_FastForward.lua")
# Settings files the user may have changed: an existing one is never replaced.
$KEEP_IF_THERE = @("fl27_ai_transfers.ini", "fl27_ai_transfers_advanced.ini", "fl27_budget.ini", "fl27_regens.ini", "settings.txt", "ta.ini")
# Other career mods that change the same things in the running game: the module, its name, what overlaps.
$OVERLAP = @(@("GafferLive.lua", "The Gaffer", "(transfers)"), @("GafferNative.lua", "The Gaffer", "(transfers)"), @("GrowthBridge.lua", "The Gaffer", "(player growth)"),
             @("MLManagerSacking.lua", "Touchline", "(the manager's dismissal)"), @("MLForcedTransfers.lua", "Touchline", "(transfers)"), @("BudgetSetter.lua", "BudgetSetter", "(budgets)"))
$manifestPath = Join-Path $script:taDir "install_manifest.txt"     # what the installer added: "file|<path under SiderAddons>" or "line|<module>"

function ModuleLineAt($lines, $name) {
    for ($i = 0; $i -lt $lines.Count; $i++) { if ($lines[$i] -match ('^\s*lua\.module\s*=\s*"' + [regex]::Escape($name) + '"')) { return $i } }
    return -1
}

# ---- taking it out again --------------------------------------------------------------------------------------
if ($Remove) {
    $added = @(); if (Test-Path $manifestPath) { $added = @(Get-Content $manifestPath) }
    $addedLines = @($added | Where-Object { $_ -like "line|*" } | ForEach-Object { $_.Substring(5) })
    $addedFiles = @($added | Where-Object { $_ -like "file|*" } | ForEach-Object { $_.Substring(5) })
    $ini = ReadIni $iniPath
    $drop = @(@("technical_area.lua") + $addedLines | Select-Object -Unique)
    $keep = @($ini.lines | Where-Object { $l = $_; -not ($drop | Where-Object { $l -match ('^\s*lua\.module\s*=\s*"' + [regex]::Escape($_) + '"') }) })
    if ($keep.Count -ne $ini.lines.Count) { Copy-Item $iniPath ($iniPath + ".before-removing-technical-area") -Force; WriteIni $iniPath $ini $keep; Good ("sider.ini no longer loads: " + ($drop -join ", ")) }
    # files the installer added: modules that were not there before, ML Home's content, TA's shipped data (crests,
    # portraits, ...). What Technical Area wrote itself (career data, reports) is not in the list and stays. The modules'
    # settings files are in it and stay too, unless -Purge is given: the user may have changed them.
    $gone = 0; $stay = @()
    foreach ($f in $addedFiles) {
        $p = Join-Path $sider $f
        if (-not $Purge -and (Test-Path $p) -and ($KEEP_IF_THERE -contains (Split-Path -Leaf $p))) { $stay += $f; continue }
        if (Test-Path $p) { Remove-Item $p -Force; $gone++ }
        $dir = Split-Path -Parent $p      # folders the installer made and left empty (ML Home's content)
        while ($dir -and $dir.Length -gt $sider.Length -and (Test-Path $dir) -and -not (Get-ChildItem $dir -Force)) { Remove-Item $dir -Force; $dir = Split-Path -Parent $dir }
    }
    if ($gone) { Good ("removed the " + $gone + " modules and files the installer had added") }
    if ($stay) { Good ("your settings files stay: " + (($stay | ForEach-Object { Split-Path -Leaf (Join-Path $sider $_) }) -join ", ")) }
    # a later install starts a new list. The settings files stay on it, so that -Remove -Purge finds them afterwards too
    if ($stay) { Set-Content -Path $manifestPath -Value @($stay | ForEach-Object { "file|" + $_ }) -Encoding UTF8 } elseif (Test-Path $manifestPath) { Remove-Item $manifestPath -Force }
    $lua = Join-Path $modules "technical_area.lua"
    if (Test-Path $lua) { Remove-Item $lua -Force; Good "technical_area.lua removed" }
    if (Test-Path $script:taDir) {
        if ($Purge) { Remove-Item $script:taDir -Recurse -Force; $script:taDir = $null; Good "the technical_area folder and all career data removed" }
        else {
            $dll = Join-Path $script:taDir "ta.dll"; if (Test-Path $dll) { Remove-Item $dll -Force }
            Good "ta.dll removed; career data kept in modules\technical_area (run again with -Remove -Purge to delete them too)"
        }
    }
    Say "Technical Area is removed. Modules that were there before it was installed stay." "Green"
    if (-not $Purge) { Say "Files it replaced when it was installed are in modules\technical_area\backup." "Gray" }
    Done 0
}

# 4. which release
if (-not $Version) {
    $Version = Get-ChildItem (Join-Path $here "release") -Directory -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -match '^\d+(\.\d+)+$' } | Sort-Object { [version]$_.Name } | Select-Object -Last 1 -ExpandProperty Name
}
$payload = Join-Path $here ("release\" + $Version)                 # mirrors SiderAddons: modules\..., content\...
$rel = Join-Path $payload "modules"
$srcLua = Join-Path $rel "technical_area.lua"
$srcDll = Join-Path $rel "technical_area\ta.dll"
if (-not $Version -or -not (Test-Path $srcLua) -or -not (Test-Path $srcDll)) {
    Bad "The release files are not beside this installer. Unzip the whole download first, then run install.bat from the unzipped folder."
    Done 1
}
Get-ChildItem $payload -Recurse -File | Unblock-File -ErrorAction SilentlyContinue      # a downloaded zip marks its files as blocked
Good ("release " + $Version)

function TransfersVersion($file) {
    if (-not (Test-Path $file)) { return 0 }
    $ver = $file + ".ver"                                   # a compiled module carries no readable version line: it is in this file
    if (Test-Path $ver) { return [int](Get-Content $ver -TotalCount 1) }
    $m = Select-String -Path $file -Pattern 'VERSION\s*=\s*"v(\d+)"' | Select-Object -First 1
    if ($m) { return [int]$m.Matches[0].Groups[1].Value } else { return 0 }
}

# 5. what Technical Area needs
$found = @($GAMES | Where-Object { Test-Path (Join-Path $game $_[0]) })
if ($own) { Warn ("Sider is in a folder of its own here, as it is with " + $GAMES[2][1] + ". Technical Area is made for " + $GAMES[0][1] + " and nobody has tested it in another game yet. Back up your saves first. What it does not recognise stays off.") }
elseif (-not $found.Count) { Bad ("None of the games Technical Area can go into is in that folder (" + (($GAMES | ForEach-Object { $_[0] }) -join ", ") + ").") }
elseif ($found[0][0] -ne $GAMES[0][0]) { Warn ("This is " + $found[0][1] + ". Technical Area is made for " + $GAMES[0][1] + " and nobody has tested it here yet. Back up your saves first. What it does not recognise in this game stays off.") }
elseif ($KNOWN_EXE -notcontains (Get-Item (Join-Path $game $GAMES[0][0])).Length) { Warn "This is a different build of the game than the one Technical Area was measured on. It installs and runs; the features that reach into the game (its own buttons, dismissal) switch themselves off and say so." }
else { Good "game build recognised" }
if (-not (Test-Path (Join-Path $sider "sider.exe"))) { Warn "sider.exe is not beside sider.ini. Technical Area only runs when the game is started through Sider." }

$ini = ReadIni $iniPath
foreach ($need in @("lua.enabled", "luajit.ext.enabled", "livecpk.enabled")) {
    $on = @($ini.lines | Where-Object { $_ -match ('^\s*' + [regex]::Escape($need) + '\s*=\s*1') }).Count
    if (-not $on) { Bad ("sider.ini must have " + $need + " = 1 (Technical Area and ML Home need it).") }
}
$tFile = Join-Path $modules "fl27_ai_transfers.lua"
$tBundled = Join-Path $rel "fl27_ai_transfers.lua"
$tHave = TransfersVersion $tFile; $tShip = TransfersVersion $tBundled
$skipFiles = @()
if ($tShip -gt 0) {
    if ($tHave -gt $tShip) { Warn ("AI transfers module v" + $tHave + " is newer than the one in this download (v" + $tShip + "): it stays."); $skipFiles += @("modules\fl27_ai_transfers.lua", "modules\fl27_ai_transfers.lua.ver") }
    elseif ($tHave -gt 0) { Good ("AI transfers module v" + $tHave + " -> v" + $tShip) }
    else { Good ("AI transfers module v" + $tShip + " (from this download)") }
} elseif ($tHave -eq 0) { Bad "The FL27 AI transfers module (modules\fl27_ai_transfers.lua) is missing from this download. Get TechnicalArea-<version>.zip from the Releases page; the green Code button on GitHub does not have everything." }
elseif ($tHave -lt $NEED_TRANSFERS) { Bad ("The AI transfers module is v" + $tHave + "; Technical Area " + $Version + " needs v" + $NEED_TRANSFERS + " or later. Update it first.") }
else { Good ("AI transfers module v" + $tHave) }
# Mod Studio has regens of its own and two modules would each rename them: ours stays out unless it was there already
if ((ModuleLineAt $ini.lines "fl26regen.lua") -ge 0 -and (ModuleLineAt $ini.lines "fl27_regens.lua") -lt 0) {
    Warn "Mod Studio's regens are on (fl26regen.lua), so the regens module in this download is left out. Promoting players from the Under 21s needs ours: INSTALL.md says how to change over."
    $skipFiles += @("modules\fl27_regens.lua", "modules\fl27_regens.ini", "modules\fl27_regens_names.txt", "modules\fl27_regens_faces.txt", "modules\fl27_regens_lightbeard.txt")
    $CHAIN = @($CHAIN | Where-Object { $_ -ne "fl27_regens.lua" })
}
foreach ($o in $OVERLAP) {
    if ((ModuleLineAt $ini.lines $o[0]) -ge 0) { Warn ($o[1] + " is on in sider.ini (" + $o[0] + "). It does the same job as Technical Area " + $o[2] + ", so use one of the two in a career. The installer leaves it on.") }
}
if (-not (Test-Path (Join-Path $rel "ML_FastForward.lua")) -and -not (Test-Path (Join-Path $modules "ML_FastForward.lua"))) { Warn "not installed, optional: ML_FastForward (Continue and sim to a date)" }

if ($script:problems -gt 0 -and -not $Force) {
    Say ""; Say ("Not installed: " + $script:problems + " thing(s) above need fixing first. Nothing was changed. (-Force installs anyway.)") "Red"
    Done 1
}
if ($Check) { Say ""; Say "Check only: nothing was changed. Run without -Check to install." "White"; exit 0 }

# 6. copy everything in the release into SiderAddons, file by file: a file that differs goes to the backup first;
#    settings files the user already has stay; files that were not there before go into the manifest (for -Remove)
New-Item -ItemType Directory -Force $script:taDir | Out-Null
$stamp = Get-Date -Format "yyyy-MM-dd_HHmmss"
$backup = Join-Path $script:taDir ("backup\" + $stamp)
$manifest = @(); if (Test-Path $manifestPath) { $manifest = @(Get-Content $manifestPath) }
$done = @()                     # @(source, destination, backup or $null) for the roll-back
try {
    $n = 0; $kept = 0
    foreach ($f in Get-ChildItem $payload -Recurse -File) {
        $relPath = $f.FullName.Substring($payload.Length + 1)
        if ($skipFiles -contains $relPath) { continue }
        $dst = Join-Path $sider $relPath
        $there = Test-Path $dst
        if ($there -and ($KEEP_IF_THERE -contains $f.Name)) { $kept++; continue }
        $saved = $null
        if ($there -and (Get-FileHash $dst -Algorithm SHA256).Hash -ne (Get-FileHash $f.FullName -Algorithm SHA256).Hash) {
            $saved = Join-Path $backup $relPath
            New-Item -ItemType Directory -Force (Split-Path -Parent $saved) | Out-Null
            Copy-Item $dst $saved -Force
        }
        New-Item -ItemType Directory -Force (Split-Path -Parent $dst) | Out-Null
        Copy-Item $f.FullName $dst -Force
        if ((Get-FileHash $f.FullName -Algorithm SHA256).Hash -ne (Get-FileHash $dst -Algorithm SHA256).Hash) { throw ("the copy of " + $relPath + " does not match") }
        $done += ,@($relPath, $there, $saved)
        if (-not $there -and ($manifest -notcontains ("file|" + $relPath))) { $manifest += ("file|" + $relPath) }
        $n++
    }
    Good ("files copied and checked: " + $n + $(if ($kept) { "; your own settings files kept: " + $kept } else { "" }))
    if (Test-Path $backup) { Good ("files it replaced are in " + $backup) }
} catch {
    Bad ("Copying failed: " + $_.Exception.Message)
    foreach ($d in $done) {
        $dst = Join-Path $sider $d[0]
        if ($d[2]) { Copy-Item $d[2] $dst -Force } elseif (-not $d[1]) { Remove-Item $dst -Force -ErrorAction SilentlyContinue }
    }
    Say "  Everything copied so far was put back as it was." "Yellow"
    Done 1
}

# 7. sider.ini: one line per module, in the order above (a line in the wrong place moves), and the JIT off
if ($NoIni) { Warn ('sider.ini left alone. Add the lua.module lines yourself, in this order: ' + ($CHAIN -join ", ")) }
else {
    if (-not (Test-Path ($iniPath + ".before-technical-area"))) { Copy-Item $iniPath ($iniPath + ".before-technical-area") }
    $ini = ReadIni $iniPath
    $lines = New-Object System.Collections.Generic.List[string]
    $ini.lines | ForEach-Object { $lines.Add($_) }
    $prev = -1; $changed = @()
    foreach ($mod in $CHAIN) {
        if (-not (Test-Path (Join-Path $modules $mod))) { continue }
        $at = ModuleLineAt $lines $mod
        if ($at -ge 0 -and $at -gt $prev) { $prev = $at; continue }
        $indent = ""
        if ($at -ge 0) { $indent = ([regex]::Match($lines[$at], '^\s*')).Value; $lines.RemoveAt($at); if ($at -lt $prev) { $prev-- }; $changed += ("moved " + $mod) }
        else { $changed += ("added " + $mod); if ($manifest -notcontains ("line|" + $mod)) { $manifest += ("line|" + $mod) } }
        if ($prev -lt 0) { for ($i = 0; $i -lt $lines.Count; $i++) { if ($lines[$i] -match '^\s*lua\.module\s*=') { $prev = $i } } }
        if ($prev -ge 0) { if (-not $indent) { $indent = ([regex]::Match($lines[$prev], '^\s*')).Value }; $lines.Insert($prev + 1, $indent + 'lua.module = "' + $mod + '"'); $prev++ }
        else { $lines.Add('lua.module = "' + $mod + '"'); $prev = $lines.Count - 1 }
    }
    # the LuaJIT 2.1 beta3 JIT miscounts hot loops (wrong numbers in Technical Area and the transfers module): keep it off
    $j = -1; for ($i = 0; $i -lt $lines.Count; $i++) { if ($lines[$i] -match '^\s*jit\.enabled\s*=') { $j = $i } }
    if ($j -ge 0 -and $lines[$j] -notmatch '=\s*0\s*$') { $lines[$j] = ([regex]::Match($lines[$j], '^\s*')).Value + "jit.enabled = 0"; $changed += "jit.enabled = 0" }
    elseif ($j -lt 0) { $k = -1; for ($i = 0; $i -lt $lines.Count; $i++) { if ($lines[$i] -match '^\s*luajit\.ext\.enabled\s*=') { $k = $i } }; if ($k -ge 0) { $lines.Insert($k + 1, "jit.enabled = 0"); $changed += "jit.enabled = 0" } }
    if ($changed.Count) {
        WriteIni $iniPath $ini $lines.ToArray()
        $again = ReadIni $iniPath
        if (@($again.lines | Where-Object { $_ -match '^\s*lua\.module\s*=\s*"technical_area\.lua"' }).Count -ne 1) {
            Copy-Item ($iniPath + ".before-technical-area") $iniPath -Force
            Bad "sider.ini could not be changed safely and was put back. Add the lines by hand (see INSTALL.md)."
            Done 1
        }
        Good ("sider.ini: " + ($changed -join ", ") + " (sider.ini.before-technical-area is the file from before Technical Area)")
    } else { Good "sider.ini already loads everything in the right order" }
}
Set-Content -Path $manifestPath -Value $manifest -Encoding UTF8

Say ""
Say ("Technical Area " + $Version + " is installed.") "Green"
Say "Start the game through Sider, load a Master League career, and press Alt+T (or push both sticks in)."
Done 0

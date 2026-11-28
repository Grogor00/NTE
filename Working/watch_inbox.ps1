$root = "C:\Users\gregw\My Drive\NTE_ZENODO_CLEAN"
$skip = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
[void]$skip.Add((Join-Path $root "Working\CURSOR_INBOX_LAST_SCAN.txt"))
[void]$skip.Add((Join-Path $root "Working\action_queue\ACTION_QUEUE.md"))
[void]$skip.Add((Join-Path $root "Working\_chk_once.py"))
[void]$skip.Add((Join-Path $root "Working\rebuild_map\DEPS_V2_SPEC_20261114.md"))
$ext = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
foreach ($e in ".md", ".txt", ".yaml", ".yml", ".py") { [void]$ext.Add($e) }

function Get-Snap {
    $map = @{}
    foreach ($dir in "Handoffs", "Working", "Book") {
        Get-ChildItem -LiteralPath (Join-Path $root $dir) -Recurse -File -ErrorAction SilentlyContinue | ForEach-Object {
            $name = $_.Name
            $own = $name -like "_span_*" -or $_.FullName -like "*\_spans\*" -or $_.FullName -like "*\gate\*" -or $name -like "REGISTER_v10_19_3_CursorA_*" -or $name -like "HANDOFF_CursorA_*"
            if ($ext.Contains($_.Extension) -and -not $skip.Contains($_.FullName) -and -not $own) {
                $map[$_.FullName] = "$($_.LastWriteTimeUtc.Ticks)|$($_.Length)"
            }
        }
    }
    return $map
}

$prev = Get-Snap
Write-Output "NTE file watch armed on Handoffs, Working, and Book"
while ($true) {
    Start-Sleep -Seconds 8
    $cur = Get-Snap
    $changed = New-Object System.Collections.Generic.List[string]
    foreach ($k in $cur.Keys) {
        if (-not $prev.ContainsKey($k) -or $prev[$k] -ne $cur[$k]) { $changed.Add($k) }
    }
    foreach ($k in @($prev.Keys)) {
        if (-not $cur.ContainsKey($k)) { $changed.Add($k) }
    }
    if ($changed.Count -eq 0) { continue }
    Start-Sleep -Seconds 4
    $cur = Get-Snap
    $changed = New-Object System.Collections.Generic.List[string]
    foreach ($k in $cur.Keys) {
        if (-not $prev.ContainsKey($k) -or $prev[$k] -ne $cur[$k]) { $changed.Add($k) }
    }
    foreach ($k in @($prev.Keys)) {
        if (-not $cur.ContainsKey($k)) { $changed.Add($k) }
    }
    if ($changed.Count -eq 0) { continue }
    $rel = $changed | ForEach-Object { $_.Substring($root.Length + 1) }
    $list = ($rel | Select-Object -First 30) -join " | "
    Write-Output ("AGENT_LOOP_WAKE_nte_inbox {""prompt"":""Files changed: $list. Read them. If a path is under Book, that chapter was amended: check it against Working\Book_Cleanup_Pointers_for_PC_20261128.md and the published corpus v10.19.3. Flag a claim the chapter states as current when the corpus has withdrawn it and the chapter does not already mark the withdrawal. Report that flag to PC. Do not edit the Book file. If a lane directed other work at Cursor, act within the fence. If the only changes are files Cursor just wrote, do not act and do not rewrite the scan. Do not start a timed sweep.""}")
    $prev = $cur
}

# Đưa cửa sổ chính của tiến trình <ProcessName> lên foreground và XÁC NHẬN foreground thuộc tiến trình đó.
# Dùng: powershell -NoProfile -ExecutionPolicy Bypass -File desktop_foreground.ps1 -ProcessName WINWORD
# exit 0 = OK (foreground là cửa sổ/hộp thoại của tiến trình); khác 0 = không đưa lên được
#   -> caller phải FAIL, tuyệt đối không gửi phím/click (sẽ rơi vào cửa sổ khác, vd terminal).
# Mã thoát: 1 NOT_FOREGROUND, 2 NO_PROCESS, 3 NO_WINDOW.
param([Parameter(Mandatory = $true)][string]$ProcessName)
$ProcessName = $ProcessName -replace '\.exe$', ''
Add-Type @"
using System; using System.Runtime.InteropServices;
public static class RtWin {
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
  [DllImport("user32.dll")] public static extern void keybd_event(byte k, byte s, uint f, UIntPtr e);
}
"@
$ids = @(Get-Process -Name $ProcessName -ErrorAction SilentlyContinue | ForEach-Object { $_.Id })
if (-not $ids) { Write-Output "NO_PROCESS:$ProcessName"; exit 2 }

function Test-AppForeground {
    $p = [uint32]0
    [void][RtWin]::GetWindowThreadProcessId([RtWin]::GetForegroundWindow(), [ref]$p)
    return ($ids -contains [int]$p)
}

if (Test-AppForeground) { Write-Output "OK"; exit 0 }

$proc = Get-Process -Name $ProcessName | Where-Object { $_.MainWindowHandle -ne [IntPtr]::Zero } | Select-Object -First 1
if (-not $proc) { Write-Output "NO_WINDOW:$ProcessName"; exit 3 }
$h = $proc.MainWindowHandle

for ($i = 0; $i -lt 5; $i++) {
    if ([RtWin]::IsIconic($h)) { [void][RtWin]::ShowWindow($h, 9) }   # SW_RESTORE
    # Nhấn-nhả ALT để Windows cho phép tiến trình nền đổi foreground (foreground lock).
    [RtWin]::keybd_event(0x12, 0, 0, [UIntPtr]::Zero)
    [RtWin]::keybd_event(0x12, 0, 2, [UIntPtr]::Zero)
    [void][RtWin]::SetForegroundWindow($h)
    Start-Sleep -Milliseconds 300
    if (Test-AppForeground) { Write-Output "OK"; exit 0 }
}
Write-Output "NOT_FOREGROUND:$ProcessName"
exit 1

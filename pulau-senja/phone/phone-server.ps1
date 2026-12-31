# Lets a phone on the same home network open Banana Creek in its browser.
# It can hand out two files only, the game page and its wiki, and it answers only to addresses inside a home network.
# Nothing is sent to the internet. Close the window and it is off.
param([int]$Port = 8420, [switch]$Quiet)
$ErrorActionPreference = 'Stop'
$page = Join-Path $PSScriptRoot '..'
$file = Join-Path $page 'Banana Creek 2.html'
if (-not (Test-Path -LiteralPath $file)) { Write-Host 'I cannot find "Banana Creek 2.html". Please unzip the whole folder first.' -ForegroundColor Red; return }
$game = [IO.File]::ReadAllBytes((Resolve-Path -LiteralPath $file).Path)
$book = Join-Path $page 'Banana Creek 2 Wiki.html'
$wiki = if (Test-Path -LiteralPath $book) { [IO.File]::ReadAllBytes((Resolve-Path -LiteralPath $book).Path) } else { $null }

function Test-Home([Net.IPAddress]$a) {
  if ($a.IsIPv4MappedToIPv6) { $a = $a.MapToIPv4() }
  $b = $a.GetAddressBytes(); if ($b.Length -ne 4) { return $false }
  return $b[0] -eq 127 -or $b[0] -eq 10 -or ($b[0] -eq 192 -and $b[1] -eq 168) -or ($b[0] -eq 172 -and $b[1] -ge 16 -and $b[1] -le 31)
}
function Get-HomeAddress { # this PC's addresses on networks that have a router, the one it really uses first
  $all = @(foreach ($n in [Net.NetworkInformation.NetworkInterface]::GetAllNetworkInterfaces()) {
    if ($n.OperationalStatus -ne 'Up') { continue }; $p = $n.GetIPProperties(); if (-not @($p.GatewayAddresses).Count) { continue }
    foreach ($u in $p.UnicastAddresses) { if ((Test-Home $u.Address) -and $u.Address.GetAddressBytes()[0] -ne 127) { "$($u.Address)" } }
  })
  $s = New-Object Net.Sockets.Socket ([Net.Sockets.AddressFamily]::InterNetwork), ([Net.Sockets.SocketType]::Dgram), ([Net.Sockets.ProtocolType]::Udp)
  try { $s.Connect('192.0.2.1', 9); $first = "$($s.LocalEndPoint.Address)" } catch { $first = '' } finally { $s.Close() } # asking sends no message
  return @($all | Sort-Object { $_ -ne $first } | Select-Object -Unique)
}
function Send-Reply($stream, [string]$status, [byte[]]$body, [string]$type, [bool]$withBody) {
  $head = "HTTP/1.1 $status`r`nContent-Type: $type`r`nContent-Length: $($body.Length)`r`nCache-Control: no-cache`r`nX-Content-Type-Options: nosniff`r`nConnection: close`r`n`r`n"
  $h = [Text.Encoding]::ASCII.GetBytes($head); $stream.Write($h, 0, $h.Length)
  if ($withBody) { $stream.Write($body, 0, $body.Length) }
  $stream.Flush()
}

$me = @(Get-HomeAddress)
$server = New-Object Net.Sockets.TcpListener ([Net.IPAddress]::Any), $Port
try { $server.Start() } catch { Write-Host "Something else is already using door $Port. Is this window open twice?" -ForegroundColor Red; return }
if (-not $Quiet) {
  Write-Host ''
  Write-Host '  BANANA CREEK, for your phone' -ForegroundColor Yellow
  Write-Host ''
  Write-Host '  1. Put your phone on the wifi of the same router as this PC.'
  Write-Host '  2. Open Safari or Chrome on the phone and type this:'
  Write-Host ''
  if ($me.Count) { Write-Host "       http://$($me[0]):$Port" -ForegroundColor Green } else { Write-Host '       I could not find a home network. Is the cable or the wifi connected?' -ForegroundColor Red }
  foreach ($m in ($me | Select-Object -Skip 1)) { Write-Host "       or, if that does not open: http://${m}:$Port" }
  if ($wiki -and $me.Count) { Write-Host "  The wiki is at http://$($me[0]):$Port/wiki" }
  Write-Host ''
  Write-Host '  If Windows asks, allow PRIVATE networks only.'
  Write-Host '  Keep this window open while you play. Close it to stop.'
  Write-Host ''
}
$none = [Text.Encoding]::UTF8.GetBytes('Not here.')
try {
  while ($true) {
    while (-not $server.Pending()) { Start-Sleep -Milliseconds 40 } # so that Ctrl+C works
    $c = $server.AcceptTcpClient()
    try {
      if (-not (Test-Home $c.Client.RemoteEndPoint.Address)) { continue }
      $c.ReceiveTimeout = 1200; $c.SendTimeout = 20000; $s = $c.GetStream(); $buf = New-Object byte[] 8192; $text = ''
      while ($text.Length -lt 8192 -and -not $text.Contains("`r`n`r`n")) { $n = $s.Read($buf, 0, $buf.Length); if ($n -le 0) { break }; $text += [Text.Encoding]::ASCII.GetString($buf, 0, $n) }
      $ask = ($text -split "`r`n")[0] -split ' '
      if ($ask[0] -ne 'GET' -and $ask[0] -ne 'HEAD') { Send-Reply $s '405 Method Not Allowed' $none 'text/plain; charset=utf-8' $true; continue }
      if (($ask[1] -split '\?')[0] -eq '/') { Send-Reply $s '200 OK' $game 'text/html; charset=utf-8' ($ask[0] -eq 'GET'); if (-not $Quiet -and $ask[0] -eq 'GET') { Write-Host "  $(Get-Date -Format HH:mm)  the game was opened by $($c.Client.RemoteEndPoint.Address)" } }
      elseif ($wiki -and ($ask[1] -split '\?')[0] -eq '/wiki') { Send-Reply $s '200 OK' $wiki 'text/html; charset=utf-8' ($ask[0] -eq 'GET') }
      else { Send-Reply $s '404 Not Found' $none 'text/plain; charset=utf-8' ($ask[0] -eq 'GET') }
    } catch { } finally { $c.Close() } # a phone that hangs up early is nothing to worry about
  }
} finally { $server.Stop() }

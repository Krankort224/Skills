$ErrorActionPreference = 'Stop'
$minor = if ($IsWindows) { '3.13' } else { '3.12' }
$executable = if ($IsWindows) { 'x64/python.exe' } else { 'x64/bin/python3.12' }
$version = Get-ChildItem -LiteralPath (Join-Path $env:RUNNER_TOOL_CACHE 'Python') -Directory |
  Where-Object { $_.Name -match ('^' + [regex]::Escape($minor) + '\.\d+$') -and
                 (Test-Path (Join-Path $_.FullName $executable) -PathType Leaf) } |
  Sort-Object { [version]$_.Name } -Descending | Select-Object -First 1
if (-not $version) { throw "The runner must already contain CPython $minor." }
$python = Join-Path $version.FullName $executable
$arguments = @($args)
& $python -E -s -B -X utf8 @arguments
exit $LASTEXITCODE

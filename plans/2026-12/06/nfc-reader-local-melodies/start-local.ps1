$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path (Join-Path $PSScriptRoot '../../../..')).Path
$lab = Join-Path $repo 'projects/nfc-reader/.cache/local-media-library'
$app = Join-Path $lab 'app'
$web = Join-Path $app 'webapp'
$database = Join-Path $lab 'local-catalog.db'
$python = Join-Path (Split-Path -Parent $repo) 'audio-context/.venv/Scripts/python.exe'
$url = 'http://127.0.0.1:4323'

foreach ($required in $database, $python, (Join-Path $web 'node_modules/astro/astro.js')) {
    if (!(Test-Path -LiteralPath $required -PathType Leaf)) {
        throw "The local workspace is missing $required. See the melody trial implementation record."
    }
}

$env:AUDIO_CONTEXT_HOME = $app
$env:AUDIO_CONTEXT_PYTHON = $python
$env:AUDIO_CONTEXT_DB = $database
$env:ASTRO_TELEMETRY_DISABLED = '1'
$env:BROWSER = 'none'

$node = (Get-Command node.exe).Source
$process = Start-Process -FilePath $node -WorkingDirectory $web -WindowStyle Hidden -PassThru `
    -ArgumentList @('node_modules/astro/astro.js', 'dev', '--host', '127.0.0.1', '--port', '4323') `
    -RedirectStandardOutput (Join-Path $lab 'workbench.log') -RedirectStandardError (Join-Path $lab 'workbench-errors.log')

"Started local Media Library (PID $($process.Id)) at $url/?kind=melody"

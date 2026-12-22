param(
    [int]$ImageSize = 1600,
    [int]$ImageScale = 2
)

$ErrorActionPreference = 'Stop'
$repositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$temporaryDirectory = $null
Push-Location $repositoryRoot

function Invoke-NativeCommand {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Executable,
        [Parameter(Mandatory = $true)]
        [string[]]$Arguments
    )

    & $Executable @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$Executable exited with code $LASTEXITCODE"
    }
}

try {
    $mise = Get-Command mise -ErrorAction Stop
    Invoke-NativeCommand -Executable $mise.Source -Arguments @('install')
    Invoke-NativeCommand -Executable $mise.Source -Arguments @(
        'exec', '--', 'npm', 'ci', '--prefix', 'config/documentation'
    )
    Invoke-NativeCommand -Executable $mise.Source -Arguments @(
        'exec', '--', 'npm', 'exec', '--prefix', 'config/documentation', '--',
        'puppeteer', 'browsers', 'install', 'chrome-headless-shell'
    )

    $temporaryDirectory = Join-Path ([System.IO.Path]::GetTempPath()) (
        'aegis-diagrams-' + [guid]::NewGuid().ToString('N')
    )
    foreach ($name in @('rad', 'sdd')) {
        [System.IO.Directory]::CreateDirectory(
            (Join-Path $temporaryDirectory $name)
        ) | Out-Null
    }

    $diagramDirectory = Join-Path $repositoryRoot 'docs/diagrams'
    $configuration = Join-Path $repositoryRoot 'config/documentation/mermaid-word.json'
    foreach ($name in @('rad', 'sdd')) {
        $files = Get-ChildItem -LiteralPath $diagramDirectory `
            -Filter "$name*.mmd" -File | Sort-Object Name
        if ($files.Count -eq 0) {
            throw "No $name Mermaid sources found in $diagramDirectory"
        }

        foreach ($file in $files) {
            if ($file.BaseName -notmatch "^$name([0-9]+)$") {
                throw "Unexpected Mermaid source name: $($file.Name)"
            }
            $number = $Matches[1]
            $outputPath = Join-Path $temporaryDirectory (
                "$name/$name$number.png"
            )
            $arguments = @(
                'exec', '--', 'npm', 'exec', '--prefix', 'config/documentation',
                '--', 'mmdc', '--configFile', $configuration,
                '--input', $file.FullName, '--output', $outputPath,
                '--outputFormat', 'png', '--size', "$ImageSize",
                '--scale', "$ImageScale"
            )
            if ($env:PUPPETEER_CONFIG) {
                $arguments += @('--puppeteerConfigFile', $env:PUPPETEER_CONFIG)
            }
            Invoke-NativeCommand -Executable $mise.Source -Arguments $arguments
        }
    }

    $renderer = Join-Path $repositoryRoot 'config/documentation/render-word-images.mjs'
    $radDirectory = Join-Path $temporaryDirectory 'rad'
    $sddDirectory = Join-Path $temporaryDirectory 'sdd'
    $outputDirectory = Join-Path $repositoryRoot 'generated/images'
    Invoke-NativeCommand -Executable $mise.Source -Arguments @(
        'exec', '--', 'node', $renderer,
        $radDirectory, $sddDirectory, $outputDirectory
    )
}
finally {
    if ($temporaryDirectory -and
        [System.IO.Directory]::Exists($temporaryDirectory)) {
        [System.IO.Directory]::Delete($temporaryDirectory, $true)
    }
    Pop-Location
}

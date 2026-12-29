$ErrorActionPreference = 'Stop'

# Use the same generator as GitHub Actions to keep the index format consistent.
$generator = Join-Path $PSScriptRoot 'update_readme.py'
python $generator
if ($LASTEXITCODE -ne 0) {
    throw "README / REVIEW_INDEX generation failed (exit code $LASTEXITCODE)."
}

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

function Invoke-Step {
    param(
        [string]$Label,
        [scriptblock]$Command
    )
    Write-Host "==> $Label"
    & $Command
    if ($LASTEXITCODE -ne 0) {
        throw "Falha na etapa: $Label (exit code $LASTEXITCODE)"
    }
}

Invoke-Step "1/5 Verificação de segredos e arquivos proibidos" {
    uv run python scripts/check-secrets.py
}

Invoke-Step "2/5 Contrato OpenAPI (apps/api -> packages/api-contracts)" {
    uv run python scripts/export-openapi.py --check
}

Invoke-Step "3/5 Python (ruff, mypy, pytest)" {
    uv run ruff check apps/api apps/worker scripts
    if ($LASTEXITCODE -ne 0) { return }
    uv run ruff format --check apps/api apps/worker scripts
    if ($LASTEXITCODE -ne 0) { return }
    uv run mypy apps/api apps/worker
    if ($LASTEXITCODE -ne 0) { return }
    uv run pytest
}

Invoke-Step "4/5 Formatação JS/TS (prettier)" {
    corepack pnpm run format:check
}

Invoke-Step "5/5 Workspaces JS/TS (build, lint, typecheck, test)" {
    corepack pnpm -r run build
    if ($LASTEXITCODE -ne 0) { return }
    corepack pnpm -r run lint
    if ($LASTEXITCODE -ne 0) { return }
    corepack pnpm -r run typecheck
    if ($LASTEXITCODE -ne 0) { return }
    corepack pnpm -r run test
}

Write-Host "VERIFY: OK"

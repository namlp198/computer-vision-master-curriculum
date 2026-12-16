# Dựng môi trường Python cho M01 trên Windows. Chạy từ bất kỳ đâu:
#   powershell -ExecutionPolicy Bypass -File env\windows\setup.ps1
# Cần Python 3.12 trong PATH (lệnh "py -3.12" hoặc "python").
$ErrorActionPreference = "Stop"
$root = (Resolve-Path "$PSScriptRoot\..\..").Path
$venv = Join-Path $root ".venv"
$python = Join-Path $venv "Scripts\python.exe"

if (-not (Test-Path $python)) {
    if (Get-Command py -ErrorAction SilentlyContinue) { py -3.12 -m venv $venv }
    else { python -m venv $venv }
    if ($LASTEXITCODE -ne 0) { throw "Không tạo được venv" }
}
if (Get-Command uv -ErrorAction SilentlyContinue) {
    uv pip install --python $python -r "$root\env\requirements-m01.txt"
} else {
    & $python -m pip install -r "$root\env\requirements-m01.txt"
}
if ($LASTEXITCODE -ne 0) { throw "Cài thư viện thất bại" }

Write-Host "Xong. Kích hoạt: .venv\Scripts\Activate.ps1"

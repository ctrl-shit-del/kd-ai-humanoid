# Activate venv and run KD backend in dev mode
param(
  [switch]$Install
)

if ($Install) {
  python -m venv ..\backend\.venv
  ..\backend\.venv\Scripts\Activate.ps1
  pip install -U pip
  pip install -e ..\backend
}
else {
  ..\backend\.venv\Scripts\Activate.ps1
}

uvicorn app.main:app --reload --app-dir ..\backend

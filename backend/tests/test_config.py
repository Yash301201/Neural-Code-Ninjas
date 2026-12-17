"""Configuration smoke tests that do not require a running MySQL server."""
import os
from pathlib import Path
import subprocess
import sys


BACKEND = Path(__file__).resolve().parents[1]


def run_python(code: str, cwd: Path, overrides: dict[str, str] | None = None):
    env = os.environ.copy()
    env.update({
        "PYTHONPATH": str(BACKEND),
        "DATABASE_URL": "mysql+pymysql://user:password@localhost/learnpath_ai",
        "JWT_SECRET": "configuration-tests-only-secret-with-48-characters",
    })
    env.update(overrides or {})
    return subprocess.run(
        [sys.executable, "-c", code],
        cwd=cwd,
        env=env,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def test_env_file_is_resolved_from_backend_not_current_directory(tmp_path):
    output = run_python(
        "from app.config import settings; print(settings.model_config['env_file'])",
        tmp_path,
    )

    assert Path(output) == BACKEND / ".env"



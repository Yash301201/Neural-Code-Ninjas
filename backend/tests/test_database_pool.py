"""Database engine configuration tests that do not open a MySQL connection."""
import os
from pathlib import Path
import subprocess
import sys


BACKEND = Path(__file__).resolve().parents[1]


def test_pool_settings_reach_the_mysql_engine(tmp_path):
    env = os.environ.copy()
    env.update({
        "PYTHONPATH": str(BACKEND),
        "DATABASE_URL": "mysql+pymysql://user:password@localhost/learnpath_ai",
        "JWT_SECRET": "configuration-tests-only-secret-with-48-characters",
        "DATABASE_POOL_SIZE": "3",
        "DATABASE_MAX_OVERFLOW": "4",
        "DATABASE_POOL_TIMEOUT_SECONDS": "22",
        "DATABASE_POOL_RECYCLE_SECONDS": "900",
        "DATABASE_CONNECT_TIMEOUT_SECONDS": "7",
    })
    code = (
        "from app.db import engine; "
        "print(','.join(map(str, (engine.pool.size(), engine.pool._max_overflow, "
        "engine.pool._timeout, engine.pool._recycle, "
        "engine.dialect.create_connect_args(engine.url)[1]['connect_timeout']))))"
    )
    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=tmp_path,
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )

    assert result.stdout.strip() == "3,4,22,900,7"


def test_pool_configuration_rejects_invalid_values(tmp_path):
    env = os.environ.copy()
    env.update({
        "PYTHONPATH": str(BACKEND),
        "DATABASE_URL": "mysql+pymysql://user:password@localhost/learnpath_ai",
        "JWT_SECRET": "configuration-tests-only-secret-with-48-characters",
        "DATABASE_POOL_SIZE": "0",
    })
    result = subprocess.run(
        [sys.executable, "-c", "from app.config import settings"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
    )

    assert result.returncode != 0
    assert "database_pool_size" in result.stderr

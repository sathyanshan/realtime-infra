from pathlib import Path

from dynaconf import Dynaconf


PROJECT_ROOT = Path(__file__).resolve().parent.parent
settings = Dynaconf(
    settings_files=[
        str(PROJECT_ROOT / "settings.yaml"),
        str(PROJECT_ROOT / ".secrets.yaml"),
    ],
    environments=True,
    merge_enabled=True,
)

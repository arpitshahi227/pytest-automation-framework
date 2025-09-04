import json
from pathlib import Path

ROOT = Path(__file__).parent


def load_env(env: str = "dev"):
    cfg_path = ROOT / "environments.json"
    data = json.loads(cfg_path.read_text())
    return data.get(env, data["dev"])


def load_test_data():
    td = json.loads((ROOT / "test_data.json").read_text())
    return td
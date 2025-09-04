from pathlib import Path

def save_screenshot(driver, nodeid: str, folder="screenshots"):
    p = Path(folder)
    p.mkdir(parents=True, exist_ok=True)
    safe = nodeid.replace("::", "__").replace("/", "_")
    path = p / f"{safe}.png"
    driver.save_screenshot(str(path))
    return path
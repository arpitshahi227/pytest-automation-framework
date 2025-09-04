import pytest
from config.config import load_env, load_test_data
from utilities.driver_manager import create_driver
from utilities.screenshot import save_screenshot
from api.auth_api import AuthApi


def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="dev", help="environment to run tests against")
    parser.addoption("--browser", action="store", default="chrome", help="browser: chrome or firefox")
    parser.addoption("--headless", action="store_true", default=False, help="run browsers headless")


@pytest.fixture(scope="session")
def env(request):
    env_name = request.config.getoption("--env")
    return load_env(env_name)


@pytest.fixture(scope="session")
def test_data():
    return load_test_data()


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    drv = create_driver(browser=browser, headless=headless)
    yield drv
    drv.quit()


@pytest.fixture(scope="session")
def auth_api(env):
    return AuthApi(env["api_base"])


# Hook to capture screenshots on failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        # try to capture screenshot if driver fixture is present
        driver = item.funcargs.get("driver")
        if driver:
            path = save_screenshot(driver, item.nodeid)
            print(f"Screenshot saved to {path}")
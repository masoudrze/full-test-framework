from pathlib import Path
import shutil


def pytest_sessionstart(session):
    results_dir = session.config.getoption("allure_report_dir", default=None)
    if results_dir:
        destination = Path(results_dir)
        destination.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(__file__).parent / "categories.json", destination / "categories.json")

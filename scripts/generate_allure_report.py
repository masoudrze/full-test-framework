import json
import shutil
import subprocess
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]

RESULTS_DIR = ROOT_DIR / "allure-results"
REPORT_DIR = ROOT_DIR / "allure-report"

HISTORY_SOURCE = REPORT_DIR / "history"
HISTORY_DESTINATION = RESULTS_DIR / "history"


def copy_history():

    if not HISTORY_SOURCE.exists():
        print("No previous history found. First execution.")
        return

    if HISTORY_DESTINATION.exists():
        shutil.rmtree(HISTORY_DESTINATION)

    shutil.copytree(HISTORY_SOURCE, HISTORY_DESTINATION)

    print("Previous Allure history copied successfully.")


def get_next_build_number():

    trend_file = HISTORY_SOURCE / "history-trend.json"

    if not trend_file.exists():
        return 1

    with trend_file.open("r", encoding="utf-8") as file:
        history = json.load(file)

    build_numbers = [
        item["buildOrder"]
        for item in history
        if isinstance(item.get("buildOrder"), int)
    ]

    return max(build_numbers, default=0) + 1


def create_executor_info():

    build_number = get_next_build_number()

    executor_info = {
        "name": "Local Execution",
        "buildOrder": build_number,
        "buildName": f"Build #{build_number}",
        "reportName": f"RMS API Automation - Run {build_number}",
    }

    executor_file = RESULTS_DIR / "executor.json"

    with executor_file.open("w", encoding="utf-8") as file:
        json.dump(executor_info, file, indent=4)

    print(f"Executor information created. Run #{build_number}")


def generate_report():

    if not RESULTS_DIR.exists():
        raise FileNotFoundError("Allure results directory not found.")

    if not any(RESULTS_DIR.glob("*-result.json")):
        raise RuntimeError("No Allure test results found.")

    allure = shutil.which("allure")

    if not allure:
        raise FileNotFoundError("Allure CLI not found in PATH.")

    copy_history()
    create_executor_info()

    subprocess.run(
        [
            allure,
            "generate",
            str(RESULTS_DIR),
            "--clean",
            "-o",
            str(REPORT_DIR),
        ],
        cwd=ROOT_DIR,
        check=True,
    )

    print("Allure report generated successfully.")


if __name__ == "__main__":
    generate_report()
import subprocess
import sys
from pathlib import Path

if __package__:
    from .generate_allure_report import generate_report
else:
    from generate_allure_report import generate_report


ROOT_DIR = Path(__file__).resolve().parents[1]


def run_tests():

    print("Running automated tests...")

    pytest_args = sys.argv[1:] or ["projects/rms/api"]

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            *pytest_args,
        ],
        cwd=ROOT_DIR,
    )

    return result.returncode


def main():

    exit_code = run_tests()

    if exit_code in (0, 1):

        print("Generating Allure report...")

        try:
            generate_report()

        except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
            print(f"Report generation failed: {error}")
            return exit_code or 1

    else:
        print(f"Pytest execution error. Exit code: {exit_code}")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
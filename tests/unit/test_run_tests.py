import subprocess
import sys
from unittest.mock import Mock

import pytest

from scripts import run_tests as runner


def test_run_tests_default_path(monkeypatch):

    monkeypatch.setattr(sys, "argv", ["run_tests.py"])

    mock_run = Mock(return_value=subprocess.CompletedProcess([], 0))

    monkeypatch.setattr(runner.subprocess, "run", mock_run)

    exit_code = runner.run_tests()

    mock_run.assert_called_once_with(
        [
            sys.executable,
            "-m",
            "pytest",
            "projects/rms/api",
        ],
        cwd=runner.ROOT_DIR,
    )

    assert exit_code == 0


def test_run_tests_custom_path(monkeypatch):

    test_path = "projects/rms/api/Authentication"

    monkeypatch.setattr(
        sys, "argv", ["run_tests.py", test_path, "-v"]
    )

    mock_run = Mock(return_value=subprocess.CompletedProcess([], 0))

    monkeypatch.setattr(runner.subprocess, "run", mock_run)

    runner.run_tests()

    mock_run.assert_called_once_with(
        [
            sys.executable,
            "-m",
            "pytest",
            test_path,
            "-v",
        ],
        cwd=runner.ROOT_DIR,
    )


@pytest.mark.parametrize("exit_code", [0, 1, 2, 3, 4, 5])
def test_run_tests_preserves_exit_code(monkeypatch, exit_code):

    monkeypatch.setattr(sys, "argv", ["run_tests.py"])

    mock_run = Mock(
        return_value=subprocess.CompletedProcess([], exit_code)
    )

    monkeypatch.setattr(runner.subprocess, "run", mock_run)

    assert runner.run_tests() == exit_code


@pytest.mark.parametrize("exit_code", [0, 1])
def test_main_generates_report(monkeypatch, exit_code):

    monkeypatch.setattr(
        runner, "run_tests", Mock(return_value=exit_code)
    )

    mock_report = Mock()

    monkeypatch.setattr(runner, "generate_report", mock_report)

    result = runner.main()

    mock_report.assert_called_once_with()

    assert result == exit_code


@pytest.mark.parametrize("exit_code", [2, 3, 4, 5])
def test_main_skips_report_on_pytest_error(monkeypatch, exit_code):

    monkeypatch.setattr(
        runner, "run_tests", Mock(return_value=exit_code)
    )

    mock_report = Mock()

    monkeypatch.setattr(runner, "generate_report", mock_report)

    result = runner.main()

    mock_report.assert_not_called()

    assert result == exit_code


@pytest.mark.parametrize(
    "error",
    [
        FileNotFoundError("Allure CLI not found"),
        RuntimeError("No test results found"),
        ValueError("Invalid history data"),
        subprocess.CalledProcessError(1, "allure"),
    ],
)
@pytest.mark.parametrize("exit_code", [0, 1])
def test_main_report_generation_failure(
    monkeypatch, error, exit_code, capsys
):

    monkeypatch.setattr(
        runner, "run_tests", Mock(return_value=exit_code)
    )

    mock_report = Mock(side_effect=error)

    monkeypatch.setattr(runner, "generate_report", mock_report)

    result = runner.main()

    captured = capsys.readouterr()

    mock_report.assert_called_once_with()

    assert result == 1
    assert "Report generation failed" in captured.out
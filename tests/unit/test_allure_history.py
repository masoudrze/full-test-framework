import json
import subprocess
from unittest.mock import Mock

import pytest

from scripts import generate_allure_report as report


@pytest.fixture
def allure_paths(tmp_path, monkeypatch):

    results_dir = tmp_path / "allure-results"
    report_dir = tmp_path / "allure-report"

    results_dir.mkdir()
    report_dir.mkdir()

    monkeypatch.setattr(report, "ROOT_DIR", tmp_path)
    monkeypatch.setattr(report, "RESULTS_DIR", results_dir)
    monkeypatch.setattr(report, "REPORT_DIR", report_dir)

    monkeypatch.setattr(
        report, "HISTORY_SOURCE", report_dir / "history"
    )

    monkeypatch.setattr(
        report, "HISTORY_DESTINATION", results_dir / "history"
    )

    return report


def test_copy_history_first_execution(allure_paths):

    allure_paths.copy_history()

    assert not allure_paths.HISTORY_DESTINATION.exists()


def test_copy_history_successfully(allure_paths):

    allure_paths.HISTORY_SOURCE.mkdir()

    history_file = allure_paths.HISTORY_SOURCE / "history.json"
    history_file.write_text('{"test": 1}', encoding="utf-8")

    allure_paths.copy_history()

    copied_file = allure_paths.HISTORY_DESTINATION / "history.json"

    assert copied_file.exists()
    assert copied_file.read_text(encoding="utf-8") == '{"test": 1}'


def test_copy_history_replaces_old_history(allure_paths):

    allure_paths.HISTORY_SOURCE.mkdir()
    allure_paths.HISTORY_DESTINATION.mkdir()

    old_file = allure_paths.HISTORY_DESTINATION / "old.json"
    old_file.write_text("{}", encoding="utf-8")

    new_file = allure_paths.HISTORY_SOURCE / "new.json"
    new_file.write_text("{}", encoding="utf-8")

    allure_paths.copy_history()

    assert not old_file.exists()
    assert (allure_paths.HISTORY_DESTINATION / "new.json").exists()


def test_first_build_number(allure_paths):

    build_number = allure_paths.get_next_build_number()

    assert build_number == 1


def test_next_build_number(allure_paths):

    allure_paths.HISTORY_SOURCE.mkdir()

    trend_file = allure_paths.HISTORY_SOURCE / "history-trend.json"

    history = [
        {"buildOrder": 3},
        {"buildOrder": 1},
        {"buildOrder": 5},
    ]

    trend_file.write_text(json.dumps(history), encoding="utf-8")

    build_number = allure_paths.get_next_build_number()

    assert build_number == 6


def test_empty_history_build_number(allure_paths):

    allure_paths.HISTORY_SOURCE.mkdir()

    trend_file = allure_paths.HISTORY_SOURCE / "history-trend.json"
    trend_file.write_text("[]", encoding="utf-8")

    assert allure_paths.get_next_build_number() == 1


def test_create_executor_info(allure_paths):

    allure_paths.create_executor_info()

    executor_file = allure_paths.RESULTS_DIR / "executor.json"

    assert executor_file.exists()

    executor = json.loads(executor_file.read_text(encoding="utf-8"))

    assert executor["name"] == "Local Execution"
    assert executor["buildOrder"] == 1
    assert executor["buildName"] == "Build #1"
    assert executor["reportName"] == "RMS API Automation - Run 1"


def test_missing_results_directory(allure_paths):

    allure_paths.RESULTS_DIR.rmdir()

    with pytest.raises(FileNotFoundError, match="results directory"):
        allure_paths.generate_report()


def test_empty_results_directory(allure_paths):

    with pytest.raises(RuntimeError, match="No Allure test results"):
        allure_paths.generate_report()


def test_allure_cli_not_found(allure_paths, monkeypatch):

    result_file = allure_paths.RESULTS_DIR / "test-result.json"
    result_file.write_text("{}", encoding="utf-8")

    monkeypatch.setattr(allure_paths.shutil, "which", lambda _: None)

    with pytest.raises(FileNotFoundError, match="Allure CLI"):
        allure_paths.generate_report()


def test_generate_report_successfully(allure_paths, monkeypatch):

    result_file = allure_paths.RESULTS_DIR / "test-result.json"
    result_file.write_text("{}", encoding="utf-8")

    monkeypatch.setattr(
        allure_paths.shutil, "which", lambda _: "allure"
    )

    mock_run = Mock()

    monkeypatch.setattr(allure_paths.subprocess, "run", mock_run)

    allure_paths.generate_report()

    mock_run.assert_called_once_with(
        [
            "allure",
            "generate",
            str(allure_paths.RESULTS_DIR),
            "--clean",
            "-o",
            str(allure_paths.REPORT_DIR),
        ],
        cwd=allure_paths.ROOT_DIR,
        check=True,
    )

    assert (allure_paths.RESULTS_DIR / "executor.json").exists()


def test_generate_report_failure(allure_paths, monkeypatch):

    result_file = allure_paths.RESULTS_DIR / "test-result.json"
    result_file.write_text("{}", encoding="utf-8")

    monkeypatch.setattr(
        allure_paths.shutil, "which", lambda _: "allure"
    )

    mock_run = Mock(
        side_effect=subprocess.CalledProcessError(1, "allure")
    )

    monkeypatch.setattr(allure_paths.subprocess, "run", mock_run)

    with pytest.raises(subprocess.CalledProcessError):
        allure_paths.generate_report()
import pytest
from main import greet, calculate_stats, get_system_info


class TestGreet:
    def test_basic_greeting(self):
        assert greet("Vihaan") == "Hello, Vihaan! Welcome to the test_Cursor repo."

    def test_empty_name(self):
        assert greet("") == "Hello, ! Welcome to the test_Cursor repo."

    def test_special_characters(self):
        result = greet("O'Brien")
        assert "O'Brien" in result


class TestCalculateStats:
    def test_basic_list(self):
        result = calculate_stats([1, 2, 3, 4, 5])
        assert result["count"] == 5
        assert result["sum"] == 15
        assert result["mean"] == 3.0
        assert result["min"] == 1
        assert result["max"] == 5

    def test_single_element(self):
        result = calculate_stats([42])
        assert result["count"] == 1
        assert result["mean"] == 42

    def test_empty_list(self):
        result = calculate_stats([])
        assert "error" in result

    def test_negative_numbers(self):
        result = calculate_stats([-5, -1, -10])
        assert result["min"] == -10
        assert result["max"] == -1

    def test_floats(self):
        result = calculate_stats([1.5, 2.5, 3.0])
        assert result["sum"] == pytest.approx(7.0)
        assert result["mean"] == pytest.approx(7.0 / 3)


class TestGetSystemInfo:
    def test_returns_dict(self):
        info = get_system_info()
        assert isinstance(info, dict)

    def test_has_required_keys(self):
        info = get_system_info()
        for key in ["python_version", "platform", "platform_version", "machine", "timestamp"]:
            assert key in info

    def test_timestamp_is_iso_format(self):
        from datetime import datetime
        info = get_system_info()
        datetime.fromisoformat(info["timestamp"])

import importlib
from unittest import mock

import pytest

conv = importlib.import_module("deepseek_python_20260629_1d2cba")


class TestTemperature:
    @pytest.mark.parametrize(
        "celsius, expected",
        [(0, 32), (100, 212), (-40, -40), (37, 98.6)],
    )
    def test_celsius_to_fahrenheit(self, celsius, expected):
        assert conv.celsius_to_fahrenheit(celsius) == pytest.approx(expected)

    @pytest.mark.parametrize(
        "fahrenheit, expected",
        [(32, 0), (212, 100), (-40, -40), (98.6, 37)],
    )
    def test_fahrenheit_to_celsius(self, fahrenheit, expected):
        assert conv.fahrenheit_to_celsius(fahrenheit) == pytest.approx(expected)

    def test_temperature_round_trip(self):
        assert conv.fahrenheit_to_celsius(
            conv.celsius_to_fahrenheit(25)
        ) == pytest.approx(25)


class TestLength:
    @pytest.mark.parametrize(
        "km, expected",
        [(0, 0), (1, 0.621371), (10, 6.21371)],
    )
    def test_km_to_miles(self, km, expected):
        assert conv.km_to_miles(km) == pytest.approx(expected)

    @pytest.mark.parametrize(
        "miles, expected",
        [(0, 0), (1, 1.60934), (5, 8.0467)],
    )
    def test_miles_to_km(self, miles, expected):
        assert conv.miles_to_km(miles) == pytest.approx(expected)


class TestWeight:
    @pytest.mark.parametrize(
        "kg, expected",
        [(0, 0), (1, 2.20462), (10, 22.0462)],
    )
    def test_kg_to_pounds(self, kg, expected):
        assert conv.kg_to_pounds(kg) == pytest.approx(expected)

    @pytest.mark.parametrize(
        "pounds, expected",
        [(0, 0), (1, 0.453592), (10, 4.53592)],
    )
    def test_pounds_to_kg(self, pounds, expected):
        assert conv.pounds_to_kg(pounds) == pytest.approx(expected)


class TestMain:
    def test_main_temperature(self, capsys):
        with mock.patch("builtins.input", side_effect=["1", "100"]):
            conv.main()
        out = capsys.readouterr().out
        assert "212" in out

    def test_main_length(self, capsys):
        with mock.patch("builtins.input", side_effect=["2", "1"]):
            conv.main()
        out = capsys.readouterr().out
        assert "0.621371" in out

    def test_main_weight(self, capsys):
        with mock.patch("builtins.input", side_effect=["3", "1"]):
            conv.main()
        out = capsys.readouterr().out
        assert "2.20462" in out

    def test_main_invalid_choice(self, capsys):
        with mock.patch("builtins.input", side_effect=["9"]):
            conv.main()
        out = capsys.readouterr().out
        assert "نامعتبر" in out

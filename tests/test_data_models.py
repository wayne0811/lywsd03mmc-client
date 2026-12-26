from dataclasses import asdict, is_dataclass

from lywsd03mmc.lywsd03mmc_client import (
    Lywsd03mmcData,
    Lywsd03mmcOneHourHistoryData,
)


def test_current_data_is_dataclass_with_expected_properties():
    data = Lywsd03mmcData(2926, 49, 2990)

    assert is_dataclass(data)
    assert data.temperature == 29.26
    assert data.humidity == data.hum == 49
    assert data.battery_vol == data.bat_vol == 2990
    assert data.battery_percentage == 89
    assert asdict(data) == {
        "temperature_row": 2926,
        "humidity": 49,
        "battery_vol": 2990,
    }


def test_history_data_is_dataclass_with_temperature_properties():
    data = Lywsd03mmcOneHourHistoryData(1, 2, 250, 60, 200, 50)

    assert is_dataclass(data)
    assert data.temperature_max == 25
    assert data.temperature_min == 20

import json

from lywsd03mmc import cli
from lywsd03mmc.lywsd03mmc_client import Lywsd03mmcData


class FakeClient:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        pass

    def get_data(self):
        return Lywsd03mmcData(2926, 49, 2990)


def test_json_output(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv", ["lywsd03mmc", "--json", "00:00:DE:AD:BE:EF"]
    )
    monkeypatch.setattr(
        cli, "Lywsd03mmcClientSyncContext", lambda *args, **kwargs: FakeClient()
    )

    cli.main()

    assert json.loads(capsys.readouterr().out) == {
        "mac": "00:00:DE:AD:BE:EF",
        "temperature": 29.26,
        "humidity": 49,
        "battery_percentage": 89,
    }


def test_json_output_reports_device_errors(monkeypatch, capsys):
    class FailingClient(FakeClient):
        def get_data(self):
            raise RuntimeError("device unavailable")

    monkeypatch.setattr("sys.argv", ["lywsd03mmc", "--json", "sensor"])
    monkeypatch.setattr(
        cli, "Lywsd03mmcClientSyncContext", lambda *args, **kwargs: FailingClient()
    )

    cli.main()

    assert json.loads(capsys.readouterr().out) == {
        "mac": "sensor",
        "error": "device unavailable",
    }

import argparse
import json

from .lywsd03mmc_client import Lywsd03mmcClientSyncContext


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mac", help="MAC address or UUID of LYWSD03MMC device", nargs="+")
    parser.add_argument("--json", action="store_true", help="Output one JSON object per device")
    args = parser.parse_args()

    for mac in args.mac:
        try:
            with Lywsd03mmcClientSyncContext(mac, timeout_sec=60) as client:
                data = client.get_data()
                if args.json:
                    print(json.dumps({
                        "mac": mac,
                        "temperature": data.temperature,
                        "humidity": data.humidity,
                        "battery_percentage": data.battery_percentage,
                    }))
                else:
                    print("Fetching data from {}".format(mac))
                    print("Temperature: {}°C".format(data.temperature))
                    print("Humidity: {}%".format(data.humidity))
                    print("Battery: {}%".format(data.battery_percentage))
                    print()
        except Exception as error:
            if args.json:
                print(json.dumps({"mac": mac, "error": str(error)}))
            else:
                print(error)


if __name__ == "__main__":
    main()

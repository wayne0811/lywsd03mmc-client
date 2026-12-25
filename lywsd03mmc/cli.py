import argparse

from .lywsd03mmc_client import Lywsd03mmcClientSyncContext


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mac", help="MAC address or UUID of LYWSD03MMC device", nargs="+")
    args = parser.parse_args()

    for mac in args.mac:
        try:
            with Lywsd03mmcClientSyncContext(mac, timeout_sec=60) as client:
                print("Fetching data from {}".format(mac))
                data = client.get_data()
                print("Temperature: {}°C".format(data.temperature))
                print("Humidity: {}%".format(data.humidity))
                print("Battery: {}%".format(data.battery_percentage))
                print()
        except Exception as error:
            print(error)


if __name__ == "__main__":
    main()

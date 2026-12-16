import time

import pywifi


def wifi_scanner():
    wifi = pywifi.PyWiFi()
    iface = wifi.interfaces()[0]

    iface.scan()
    time.sleep(3)

    print("🛜 Neraby Wi-Fi networks\n")

    for net in iface.scan_results():
        print(f"📡 {net.ssid}")


if __name__ == "__main__":
    wifi_scanner()

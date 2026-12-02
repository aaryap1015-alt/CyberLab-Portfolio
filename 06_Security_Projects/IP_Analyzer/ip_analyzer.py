


import requests
import ipaddress

print("\n===== ADVANCED IP ANALYZER =====")

ip = input("Enter an IPv4 or IPv6 address: ").strip()

try:
    address = ipaddress.ip_address(ip)

    print("\n===== IP ANALYSIS =====")
    print("IP Address:", address)
    print("Version:", "IPv4" if address.version == 4 else "IPv6")

    if address.is_private:
        print("Category: Private IP")
        print("Purpose: Used inside a local network.")
        print("Global Location: Not available")
        print("ISP: Not available from this private IP")
        print("Network Address:", address)

    elif address.is_loopback:
        print("Category: Loopback IP")
        print("Purpose: Refers to this device itself.")

    elif address.is_link_local:
        print("Category: Link-local IP")
        print("Purpose: Used on a local network link.")

    elif not address.is_global:
        print("Category: Special-use or non-global IP")
        print("Public geolocation lookup is unavailable.")

    else:
        print("Category: Public IP")

        url = f"https://ipwho.is/{ip}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if not data.get("success"):
            print("API Error:", data.get("message", "Unknown error"))
        else:
            print("Country:", data.get("country"))
            print("Region:", data.get("region"))
            print("City:", data.get("city"))
            print("Postal Code:", data.get("postal"))
            print("ISP:", data.get("connection", {}).get("isp"))
            print("Organization:", data.get("connection", {}).get("org"))
            print("Latitude:", data.get("latitude"))
            print("Longitude:", data.get("longitude"))
            print("Timezone:", data.get("timezone", {}).get("id"))

except ValueError:
    print("Invalid IP address format.")

except requests.exceptions.RequestException as error:
    print("Network/API error:", error)

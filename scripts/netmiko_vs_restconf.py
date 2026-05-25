import requests
import urllib3
from netmiko import ConnectHandler

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

DEVICE = {
    "host": "devnetsandboxiosxec9k.cisco.com",
    "username": "csucharita",
    "password": "0E_8E_w74dLgP",
    "device_type": "cisco_ios"
}

def get_via_netmiko():
    print("\n" + "="*50)
    print("NETMIKO — Unstructured Output")
    print("="*50)
    conn = ConnectHandler(**DEVICE)
    output = conn.send_command("show interfaces summary")
    conn.disconnect()
    print(output)

def get_via_restconf():
    print("\n" + "="*50)
    print("RESTCONF — Structured Output")
    print("="*50)
    url = f"https://{DEVICE['host']}/restconf/data/ietf-interfaces:interfaces"
    headers = {"Accept": "application/yang-data+json"}
    response = requests.get(
        url,
        auth=(DEVICE["username"], DEVICE["password"]),
        headers=headers,
        verify=False
    )
    data = response.json()
    interfaces_data = data.get("ietf-interfaces:interfaces", {})
    interfaces = interfaces_data.get("interface", [])
    if not interfaces:
        print("  No interfaces found or empty payload.")
        return
    for intf in interfaces:
        print(f"  Name     : {intf['name']}")
        print(f"  Type     : {intf.get('type', 'N/A')}")
        print(f"  Enabled  : {intf.get('enabled', 'N/A')}")
        print("-" * 30)

if __name__ == "__main__":
    get_via_netmiko()
    get_via_restconf()
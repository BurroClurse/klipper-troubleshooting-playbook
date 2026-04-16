# Network Setup

## Summary

This document captures the network environment and stabilization notes relevant to the printer host.

## Network environment

| Area | Documented value |
| --- | --- |
| Primary router | TP-Link BE9300 |
| Mesh satellite | TP-Link AX1800 EasyMesh satellite connected via Ethernet |
| Host wireless outcome | Raspberry Pi later stabilized on 2.4 GHz Wi-Fi |
| Temporary setup interface | USB-Ethernet used during parts of setup and testing |

## Host-side stability measures

The following host-side measures were documented:

- BSSID pinned
- power management off
- MAC randomization disabled
- clean NetworkManager profile used

## Observed operating state

The documented state is that the Raspberry Pi later stabilized on 2.4 GHz Wi-Fi with BSSID pinning, power management disabled, MAC randomization disabled, and a clean NetworkManager profile.

Final sequence, exact configuration snippets, and validation method were not provided. `Needs confirmation`

## Documentation and privacy boundaries

- No private IP addresses are included.
- No SSIDs are included.
- No credentials are included.
- No DHCP reservation details are included. `Needs confirmation`

## Related document

- `troubleshooting/wifi-stability-and-bssid-pinning.md`

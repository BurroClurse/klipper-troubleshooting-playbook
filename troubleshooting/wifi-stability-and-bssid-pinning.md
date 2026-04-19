# Wi-Fi Stability and BSSID Pinning

## Summary

Network stability on the Raspberry Pi host is documented here as part of the printer control environment, not as a separate convenience feature. The documented outcome is that the Raspberry Pi later stabilized on 2.4 GHz Wi-Fi after a targeted set of network profile and interface changes. Exact validation data and chronology were not provided.

## Environment

| Area | Documented value |
| --- | --- |
| Host | Raspberry Pi 3 A+ |
| Host OS | Raspberry Pi OS 64-bit Lite |
| Primary router | TP-Link BE9300 |
| Mesh satellite | TP-Link AX1800 EasyMesh satellite connected via Ethernet |
| Control stack | Klipper, Moonraker, Mainsail, KlipperScreen |
| Temporary interface used during setup | USB-Ethernet |

## Symptoms

- network stability required active troubleshooting on the printer host
- the host later stabilized on 2.4 GHz Wi-Fi
- exact prior failure pattern, disconnect frequency, and service impact were not provided. `Needs confirmation`

## Possible causes considered

- roaming or access-point selection instability in a mesh environment
- host-side Wi-Fi profile behavior
- power management behavior affecting wireless stability
- MAC randomization interfering with consistent network association

The relative weight of these causes was not documented. `Needs confirmation`

## What was tested

The documented changes and validation path included:

- moving the host to 2.4 GHz Wi-Fi
- pinning the BSSID
- disabling power management
- disabling MAC randomization
- rebuilding the connection as a clean NetworkManager profile
- using a temporary USB-Ethernet interface during parts of setup and testing

Exact order of operations and intermediate observations were not provided. `Needs confirmation`

## What changed

The stabilized host configuration was documented with the following characteristics:

- connected on 2.4 GHz Wi-Fi
- BSSID pinned
- power management off
- MAC randomization disabled
- clean NetworkManager profile in use

## Result

The Raspberry Pi later stabilized on 2.4 GHz Wi-Fi with the above changes in place. No claim is made here about which single change was decisive because the supplied facts do not isolate that variable.

## Documentation value

This issue is a useful portfolio example because it shows that printer reliability work can extend beyond firmware and mechanics into host networking, profile management, and infrastructure hygiene.

## Remaining uncertainty

- whether one change or the combined change set produced the improvement
- whether mesh steering behavior was a primary factor
- whether the same result would hold across future router or firmware changes
- whether Ethernet was retained only for setup or also for fallback operations

## Preventive guidance

- document wireless band, BSSID, and profile assumptions for infrastructure hosts
- avoid changing multiple network variables without recording sequence and outcome
- use temporary wired access during recovery work to prevent loss of management access
- keep private IPs, SSIDs, and credentials out of repository documentation

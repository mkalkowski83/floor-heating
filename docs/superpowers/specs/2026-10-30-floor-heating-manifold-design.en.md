# Underfloor heating manifold control — design

[Polski](2026-10-30-floor-heating-manifold-design.md) · **English**

Date: 2026-10-30 · Revised: 2026-10-30 (temperature, wireless network, boiler heat demand and pump)

Repository: `floor-heating`. Related work: ESPHome and Home Assistant (HA) in `tank-level` and `GageGateSens`, plus the boiler's eBUS interface.

[Phase 1 BOM](../../bom/floor-heating-manifold-phase1.en.xlsx) · [Wiring diagram](../../README-schematic.en.md) · [KiCad project](../../kicad/floor-heating-manifold/floor-heating-manifold.kicad_pro)

Boiler: Vaillant ecoTEC plus **VC 15CS/1-5** (15 kW, 0010024646), eBUS system controller and ebusd.

## Goal

Control the underfloor heating loops using an ESP module at each manifold. Start with the upstairs manifold and off-the-shelf room thermostats connected through HA. Add an identical downstairs module later.

## Decisions

- **Architecture:** HA handles control decisions. Each ESPHome module operates the same set of outputs.
- **Room control, phase 1:** off-the-shelf thermostats (Zigbee, Wi-Fi or similar) → HA `climate` → valve `switch`. HA handles local setpoint changes from the thermostat.
- **Path C, later:** leave room for a direct thermostat-to-module link without implementing it now.
- **Network:** connect the module to HA over a separate Wi-Fi IoT network without WAN access. No Zigbee on the module.
- **Actuators:** normally closed, 230 V AC. Provide eight channels from the start and test with three or four actuators in phase 1.
- **Relays:** use off-the-shelf 8 + 2 relay modules for eight valves, one pump and one heat demand (HD) contact. Build the rest and document the wiring in KiCad.
- **Heat demand:** HA requests heat primarily via **eBUS**. The system controller retains the heating curve and away mode. A normally open dry contact on the module also enables central heating via the boiler's RT terminal, subject to confirmation at installation. Do **not** use Burner off.
- **Burner off:** reserve this input for the separate underfloor heating high-limit thermostat (Maximalthermostat).
- **Loss of HA or Wi-Fi:** the ESP energises the valves and opens the HD contact. Once fitted, the pump runs in this mode. HA resumes control of the contact and eBUS on recovery.
- **Pump:** reserve one output per module. Do not purchase or install a pump or hydraulic separator in phase 1. Decide with the heating installer later. The intended secondary pump logic is ON whenever at least one valve is on.
- **Temperature:** surface-mount two DS18B20 sensors on the shared manifold flow and return headers, not on individual loops.
- **Option A, later:** fit the same sensors in two immersion pockets (e.g. G½″). Confirm the thread and retain the manifold drain.
- **Overtemperature protection:** HA monitors the flow/return difference (ΔT), raises alerts and can stop heat demand during the day without changing valve states. A separate, higher ESP temperature limit also disables HD.
- **Firmware:** ESPHome. HA combines valve states to control the pump and heat demand.

## Scope

**Included:** upstairs ESPHome controller, 8 + 2 relays, KiCad wiring, fallback behaviour, heat demand via eBUS and dry contact, two surface-mounted DS18B20 sensors and IoT Wi-Fi. Use names that also accommodate the downstairs module.

**Excluded for now:** downstairs hardware, pump and separator installation, Zigbee on the module, immersion pockets (optional in the BOM), direct thermostat-to-ESP communication and professional electrical or plumbing design approval.

## Acceptance criteria

1. HA switches each of the eight channels independently. The three or four connected actuators respond physically.
2. With any valve on, the HD contact closes and eBUS heat demand follows HA policy. With all valves off, the contact opens and there is no zone demand over eBUS.
3. Losing HA or Wi-Fi turns the valves on and HD off. HA resumes control on recovery.
4. KiCad shows the ESP, both relay modules, valve/pump/HD terminals and 1-Wire sensors. The documentation distinguishes RT from Burner off on the VC 15CS/1-5.
5. The downstairs module can reuse the YAML and HA entities without changing the output interface.
6. HA displays flow and return temperatures and ΔT, raises alerts and can inhibit heat demand. The ESP enforces its own HD cut-off temperature.

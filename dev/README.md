# PipSpool test builds

These builds are for manual testing with a disposable OrcaSlicer project. Keep the stable PipSpool copy disabled while testing a development build. Install the wheel from **Plugins → Install local plugin** and look for the amber **Development build** notice.

## 3.0.3-dev.3

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev3-py3-none-any.whl) to test Slot Sync on a Klipper / Moonraker printer, including the SV08 INDX. [Test request on #29](https://github.com/Gadonk/pipspool-orcaslicer/issues/29#issuecomment-7816318027)

1. Select the saved Moonraker connection in **Printer connections** and link it to the Orca printer preset. Confirm the printer uses the same Spoolman server as PipSpool and supplies spool IDs in Moonraker’s `lane_data`.
2. Select that printer in **Prepare**, make sure the needed slots exist, and sync the spool profiles before testing. Restart Orca if needed to load new profiles.
3. Open **Plugins → PipSpool → Slot Sync**. Check the warning, review the T0 and T7 destinations, choose **Preview loadout** and then **Apply slot assignments**. Verify that both slots select the expected presets in Prepare.

SHA-256 `a0bff40b17effeba0b101aae561297f0ffb5ac78849c788b493cc5682677af6e`

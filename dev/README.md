# PipSpool test builds

These builds are for manual testing with a disposable OrcaSlicer project. Keep the stable PipSpool copy disabled while testing a development build. Install the wheel from **Plugins → Install local plugin** and look for the amber **Development build** notice.

## 3.0.3-dev.6 for issue #29

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev6-py3-none-any.whl) for the INDX retest. This build corrects the Moonraker request error in dev.3. Expected connection and permission failures show a message in Orca’s Plugins window and keep PipSpool active. SliceSync also shows why it skipped a stock check.

1. Disable other PipSpool copies and pause any standalone automatic slot syncing. Install the wheel via **Plugins → Install local plugin** and look for the amber **Development build · PipSpool 3.0.3-dev.6** notice.
2. With the INDX selected, confirm the saved Moonraker connection in **Printer connections** is linked to the active Orca preset and uses the same Spoolman server. Make sure the intended slots and spool presets are available.
3. Open **Plugins → PipSpool → Slot Sync**. Check **T0 → slot 1**, **T4 → slot 5** if present, and **T7 → slot 8**. Choose **Preview loadout** and **Apply slot assignments**, then verify the selected presets in Prepare.
4. For SliceSync, enable experimental stock checks and leave the separate **Printer connections** window open. On a disposable plate, check whether a supported slice shows stock rows, or whether SliceSync gives a specific refusal. Refreshing printer state should preserve the refusal.

Report the spool ID and selected preset for T0 and T7 on [issue #29](https://github.com/Gadonk/pipspool-orcaslicer/issues/29). Checking in Prepare is enough.

SHA-256 `4151e8f17b8326141bee7cd7a97a5b2d6da380835c6710fdea27b4490acc61d1`

## 3.0.3-dev.3 (previous test build)

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev3-py3-none-any.whl) to test Slot Sync on a Klipper / Moonraker printer, including the SV08 INDX. [Test request on #29](https://github.com/Gadonk/pipspool-orcaslicer/issues/29#issuecomment-7816318027)

1. Select the saved Moonraker connection in **Printer connections** and link it to the Orca printer preset. Confirm the printer uses the same Spoolman server as PipSpool and supplies spool IDs in Moonraker’s `lane_data`.
2. Select that printer in **Prepare**, make sure the needed slots exist, and sync the spool profiles before testing. Restart Orca if needed to load new profiles.
3. Open **Plugins → PipSpool → Slot Sync**. Check the warning, review the T0 and T7 destinations, choose **Preview loadout** and then **Apply slot assignments**. Verify that both slots select the expected presets in Prepare.

SHA-256 `a0bff40b17effeba0b101aae561297f0ffb5ac78849c788b493cc5682677af6e`

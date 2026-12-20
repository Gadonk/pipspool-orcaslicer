# PipSpool test builds

These builds are for manual testing with a disposable OrcaSlicer project. Keep the stable PipSpool copy disabled while testing a development build. Install the wheel from **Plugins → Install local plugin** and look for the amber **Development build** notice.

## PipSpool 3.0.3-dev.14 for issue #29

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev14-py3-none-any.whl) for the INDX reslice check.

SliceSync recognizes a logical slot index that OrcaSlicer 2.5.4 can carry over from an earlier INDX slice. The estimate uses the spools consumed by the current slice.

1. In a separate OrcaSlicer 2.5.4 test profile, disable the other PipSpool copies, install this wheel, and check for the amber dev.14 notice. After any Orca Cloud update, check that the stable copy is still disabled.
2. Open **SliceSync** once. In one unpainted project, slice a plate using slots 3 and 8. Delete the slot 3 object or assign it to slot 8, then slice the same plate again without opening a new project.
3. Confirm only slot 8 / spool #4 appears in SliceSync and its grams match Orca. The supplied export used **13.31 g**. **Present** should show **Unknown** and **Apply recorded loadout** should stay disabled.
4. If Orca asks to read the generated slice file, approve it and reslice. No print is needed.

SHA-256 `d5ff059d21414474fee50fe806b9c9fa889e70372e1ee3a76c4f9a8ce30ab85f`

## PipSpool 3.0.3-dev.13 for issue #29

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev13-py3-none-any.whl) for the SliceSync weight display check.

SliceSync's workspace now displays gram amounts with up to two decimal places. Stock and reserve decisions use the original values.

1. Install the wheel in a separate OrcaSlicer 2.5.4 test profile and confirm the amber dev.13 notice. Disable other PipSpool copies while testing.
2. Open **SliceSync** once after starting Orca and repeat a supported unpainted slice. Check that the **Remaining** column shows a compact value such as **478.13 g** and that the estimate still matches Orca.
3. If Orca asks to read the new slice file, approve that file and reslice. The INDX stock-only check should show **Present** as **Unknown**. No print or loadout Apply is needed.

SHA-256 `94b3c1db0e5442974c4db3cb8df14d205bbd7aef53f0e964271caadb418c7298`

## PipSpool 3.0.3-dev.12 for issue #29

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev12-py3-none-any.whl) for the INDX stock-check retest.

This build accepts OrcaSlicer 2.5.4's verified logical routing update for the reported INDX setup. SliceSync still shows physical presence as **Unknown** for these estimates.

1. In a separate OrcaSlicer 2.5.4 test profile, disable other PipSpool copies, install this wheel and check the amber dev.12 notice.
2. With experimental stock checks enabled, open **SliceSync** once after starting Orca. Slice the same unpainted object using slot 8 / spool #4. If Orca asks to read the generated slice file, approve that file and reslice.
3. Slice the two-object plate using slots 1 / #3 and 8 / #4, or your three-slot test plate. Compare each spool's estimate with Orca's grams. Check **Present** shows **Unknown** and the recorded loadout preview stays empty.
4. Report the rows you see or quote the first refusal. No print or loadout Apply is needed.

SHA-256 `ba6a84e6c558b1a0cc4450d0825f6dbda02b413b5229a61f89e6e81d296c201d`

## PipSpool 3.0.3-dev.11 for issue #29

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev11-py3-none-any.whl) for the Orca 2.5.4 INDX stock-check retest.

This test build lets SliceSync check stock by the saved spool preset when OrcaSlicer 2.5.4 exports the legacy INDX routing shape. It leaves physical tool presence unknown.

1. Install the wheel in a separate OrcaSlicer 2.5.4 test profile and confirm the amber dev.11 notice. Disable other PipSpool copies while testing.
2. Keep **Printer connections** open with experimental stock checks enabled. Slice the same unpainted test plate with slot 1 using spool #3. Check that **Slice stock check** shows spool #3 and the estimated grams.
3. Slice a simple unpainted plate using separate objects with slot 1 / spool #3 and slot 8 / spool #4. Check the two spool IDs and gram estimates. **Presence** should be **Unknown**. SliceSync should leave the recorded loadout preview empty.
4. Report the rows you see or quote the first refusal. No print or loadout Apply is needed.

SHA-256 `a326caa9943bad0ba1358d8c783c47bbb501fb2fc23776185a9f4179f2f84b6e`

## PipSpool 3.0.3-dev.10 for issue #29

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev10-py3-none-any.whl) for the Orca 2.5.4 dialog contrast check.

This development wheel restores readable text in PipSpool Settings and Printer connections when OrcaSlicer uses its light theme.

1. Install the wheel in a separate OrcaSlicer 2.5.4 test profile and confirm the amber dev.10 notice. Set the **OrcaSlicer** theme to light with **PipSpool Classic** selected.
2. Open **PipSpool Settings**. Check **Language**, **Server address**, the name format, and their fields and buttons.
3. Open **Printer connections**. Check the headings, saved connection list, text fields, checkbox labels, and table headers. Switch Orca to dark and reopen both dialogs.

The SliceSync routing refusal on the INDX is under investigation.

SHA-256 `c9327d24096bf3d1ca928d928daf06a0de87ade61880b370530c0eabf2b7d497`

## PipSpool 3.0.3-dev.9 for issue #29

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev9-py3-none-any.whl) for the Orca 2.5.4 INDX retest.

This universal development wheel keeps the dev.7 Windows Slot Sync changes. It adds SliceSync support for Orca 2.5.4 projects that retain an earlier model's native temporary backup directory. PipSpool still requires a fresh verified slice and matching export events before it reads that output.

1. Install the wheel in a separate OrcaSlicer 2.5.4 test profile and confirm the amber dev.9 notice. Disable other PipSpool copies and any automatic slot assignment during the check.
2. On Windows, run **Slot Sync** without a saved loopback socket permission. Confirm PipSpool stays active. Preview and apply the expected mappings in Prepare. For the reported INDX setup, **T0 → slot 1 → #3**, **T7 → slot 8 → #4**, and empty **T4** should leave slot 5 alone.
3. For SliceSync, enable experimental stock checks in **Printer connections** and leave that window open. On a disposable plate, make a fresh slice of a simple unpainted model from the managed preset in slot 1. Unused slots can share a generic preset. Report the estimated grams and spool ID, or the exact refusal if the check is skipped. See whether the result stays visible after printer refresh. No print or loadout Apply is needed.

Both test suites and a replay of retained Orca 2.5.4 G-code passed. A live INDX retest remains pending.

SHA-256 `7ebb8f39b317ff4aabb5c52a8495bf328c6c72c96517a91323dd269e4e970589`

## PipSpool 3.0.3-dev.7 for issue #29

[Download the universal wheel](https://raw.githubusercontent.com/Gadonk/pipspool-orcaslicer/main/dev/pipspool-3.0.3.dev7-py3-none-any.whl) for the Windows Slot Sync retest.

This universal test build runs Slot Sync on Orca's Script worker without creating an asyncio loop. It also lets a slice use distinct presets while unused slots share a default preset. A repeated preset still prevents a stock check if any of its slots are used.

1. In a separate OrcaSlicer 2.5.4 test profile, disable other PipSpool installs and other automatic slot assignment. Install the wheel via **Plugins -> Install local plugin** and confirm the amber dev.7 notice.
2. On Windows, use a test profile without a saved loopback socket permission. Run **Slot Sync**. Check that PipSpool stays active and that Orca only asks for any required remote printer or Spoolman access. Retry Slot Sync after approving the relevant host if needed.
3. Preview and apply the INDX loadout. Verify the expected assignments in Prepare. For the reported setup, **T0 -> slot 1 -> #3**, **T7 -> slot 8 -> #4**, and **T4 -> slot 5** keeps its existing preset while empty. Close Slot Sync and open it again.
4. If testing SliceSync, keep **Printer connections** open with experimental stock checks enabled. Slice an unpainted model from a uniquely named spool in slot 1 while unused slots share one default preset. Report the exact stock-check message. Native-output verification can still refuse that slice, so the Windows launch check is the priority. No print is needed.

SHA-256 `03844ac20021d65833fe25f9f1c35f6078794f9a2408db21a40b1d0cab506fa8`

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

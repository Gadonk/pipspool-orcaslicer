# Changelog

All notable PipSpool changes are documented here.

## [3.0.16] - 2027-01-01

# | New release 3.0.16! Slot Sync now finds matching presets in your PipSpool bundle. SliceSync can ask for folder access at startup, and a single toolhead no longer stretches across the whole dashboard. Thanks to HappyPants9999 for testing and helping track these down! |

- **Slot Sync** now checks both user presets and verified PipSpool bundle presets in the sidebar preview and the separate Slot Sync action. Ambiguous matches stay unavailable. The warning about unsaved filament edits names the filament when possible and explains how an older project can trigger it. [#32](https://github.com/Gadonk/pipspool-orcaslicer/issues/32)
- **SliceSync** can request read access to the Orca model backup folder at startup even when Orca loads the plugin on a background thread. Select your saved printer, enable stock checking and restart Orca. Review the requested hosts and folder before approving. [#36](https://github.com/Gadonk/pipspool-orcaslicer/issues/36)
- **Printer Gates/Toolheads** keeps the same tile width on short rows as on a full row of eight. Gate numbers and assignments stay unchanged. [#35](https://github.com/Gadonk/pipspool-orcaslicer/issues/35)

## [3.0.15] - 2026-12-31

# | New release 3.0.15! One toolhead on one printer and eight on another? PipSpool now shows the counts you saved, even before you assign a spool. Restart Orca after saving a printer to request access at startup. SliceSync can also ask for its folder up front on Orca 2.5.4 and 2.5.5. Thanks for the reports, HappyPants9999! |

- **Printer Gates/Toolheads** now uses the manual toolhead count for each saved printer on the current Spoolman server. With **Show empty gate tiles** enabled, printers appear even before you assign a spool. Assignments above the saved count stay visible with their original numbers. [#35](https://github.com/Gadonk/pipspool-orcaslicer/issues/35)
- **Printer permissions** now include saved HTTP and HTTPS printer hosts for the current server at startup. Restart Orca after adding a connection. With SliceSync enabled for the active connection, Orca 2.5.4 and 2.5.5 can also request read access to the Orca model backup folder, covering dated subfolders. Review each requested host and folder before approving. Orca may ask again after an update. [#36](https://github.com/Gadonk/pipspool-orcaslicer/issues/36)

## [3.0.14] - 2026-12-30

# | New release 3.0.14! Got a CANVAS spool that shows up in Live Link but says No in SliceSync? SliceSync now checks the lane sensor, so a spool can show as present even when it is not loaded into the toolhead. Thanks to gashog7 for helping track this down! |

- Fixed **SliceSync** showing **Present: No** for spools that **Live Link** correctly identified in CANVAS lanes on compatible COSMOS setups. When the printer is ready and one lane matches the active spool, SliceSync uses that lane's sensor. Missing or ambiguous lane evidence displays as **Unknown**. [Issue #33](https://github.com/Gadonk/pipspool-orcaslicer/issues/33)
- This changes the presence display only. Estimated grams, stock checks, loaded status and the safeguards for assigning spools to tools are unchanged.

## [3.0.13] - 2026-12-29

# | New release 3.0.13! Slot Sync now has a sidebar preview, and SliceSync works with Orca 2.5.5! You can save your field choices without updating Spoolman, and shared tuning conflicts are easier to read. Thanks to everyone testing with real printers and spools! |

- **Save field selection** asks before writing to Spoolman in Two-way mode. Cancel saves the field choices locally. One-way modes save preferences only. Shared tuning conflicts identify the affected spools, and the temperature summary separates first-layer and other-layer values. [#23](https://github.com/Gadonk/pipspool-orcaslicer/issues/23)
- **Slot Sync** now has a read-only sidebar preview for supported Moonraker setups. To change presets, open the separate Slot Sync action and review the assignments before choosing Apply. [#32](https://github.com/Gadonk/pipspool-orcaslicer/issues/32)
- **SliceSync** supports OrcaSlicer 2.5.5. Keep PipSpool open while slicing. Stock checks leave inventory and printer assignments unchanged. [#33](https://github.com/Gadonk/pipspool-orcaslicer/issues/33)

## [3.0.12] - 2026-12-28

# | New release 3.0.12! Got a new spool stuck on the wrong temperature? From Orca can now apply your saved first-layer and other-layer temperatures when all variants agree. Distinct calibrations stay protected. Thanks to HappyPants9999 for tracking this down! |

- **From Orca** can now repair missing first-layer and other-layer nozzle temperatures on newly created spool profiles that inherited a uniform temperature from a verified single-extruder parent. Choose the saved source in Preview. Each field can have its own value, and differing variant calibrations remain protected. [Issue #23](https://github.com/Gadonk/pipspool-orcaslicer/issues/23)

## [3.0.11] - 2026-12-28

# | New release 3.0.11! Live Link now shows CANVAS lanes on compatible COSMOS setups and matches the Spoolman IDs already assigned by the printer. Thanks to gashog7 for testing! |

- **Live Link:** Show CANVAS lanes on compatible COSMOS setups and read the Spoolman IDs already assigned by the printer. Confirm the same Spoolman server in **Printer connections** before matching IDs to inventory. Live Link reads saved assignments without writing to the printer. Tested with simulated responses. A retest on the reporter's hardware is pending. [Issue #33](https://github.com/Gadonk/pipspool-orcaslicer/issues/33)

## [3.0.10] - 2026-12-27

# | New release 3.0.10! Slot Sync now reads spool IDs from the Creality K2 Plus CFS on compatible community firmware when Moonraker's lane data has no IDs. See the changelog for details! |

- **Slot Sync:** When valid Moonraker lane data supplies no spool IDs, read the reported IDs of occupied physical CFS slots from the ready Creality K2 Plus community firmware Box API. Lane IDs still take precedence. Empty slots, the external spool, and an active print remap produce no assignments from this fallback. [Issue #34](https://github.com/Gadonk/pipspool-orcaslicer/issues/34)

## [3.0.9] - 2026-12-25

# | New release 3.0.9! PipSpool can sync again after Orca creates empty machine and process folders in its local preset bundle. See the changelog for details! |

- **Local preset bundles:** Accept empty machine and process folders that Orca creates after a restart in a verified PipSpool-owned bundle. **Preview sync** and **Synchronize now** work with live loading enabled or disabled. Unexpected content remains protected. [Issue #23](https://github.com/Gadonk/pipspool-orcaslicer/issues/23)

## [3.0.8] - 2026-12-24

# | New release 3.0.8! PipSpool can sync uniform nozzle temperatures across older profile copies with a verified layout. Skipped fields are easier to spot, and printer setup shows where to approve your address once in Orca. See the changelog for details! |

- **Temperature sync:** Reconcile account and default copies when their own system parent verifies the same single-extruder layout. Uniform updates keep the existing single-value format. Ambiguous layouts and nonuniform writes to a single-value copy remain protected. [Issue #23](https://github.com/Gadonk/pipspool-orcaslicer/issues/23)
- **Sync reports:** List protected missing-variant-map skips under **Skipped fields** with the tuning group name.
- **Printer access:** Show where to approve the saved printer URL once in Orca after saving an HTTP connection or when a printer read is blocked. Spoolman errors retain separate guidance. [Issue #32](https://github.com/Gadonk/pipspool-orcaslicer/issues/32)

## [3.0.7] - 2026-12-23

# | New release 3.0.7! On INDX, SliceSync can check the slot your slice uses after you move a spool, even when the old slot still has the same preset. Slot Sync now shows the selected preset after Apply. See the changelog for details! |

- **SliceSync:** For supported legacy Klipper maps in OrcaSlicer 2.5.4, use the consumed slot when it shares its verified filament identity with an unused slot. Physical presence stays unknown. [Issue #32](https://github.com/Gadonk/pipspool-orcaslicer/issues/32)
- **Slot Sync:** Refresh the **Current preset** column after Orca confirms the assignment, so the preview shows the verified result of Apply. [Issue #31](https://github.com/Gadonk/pipspool-orcaslicer/issues/31)

## [3.0.6] - 2026-12-22

# | New release 3.0.6! Slot Sync is here! Open it in Orca for your Moonraker printer, preview the spool presets for each tool, and apply the assignments you approve. Handy for INDX and other supported Klipper setups. See the changelog for details! |

- Add manual **Slot Sync** for a saved Moonraker connection linked to the active Orca printer preset and the same Spoolman server.
- Preview printer tools and Orca slots, then apply verified installed presets. Empty, mixed and ambiguous slots and existing printer/nozzle calibrations are protected.
- Slot Sync updates preset selections in the current Orca project. Reads from Moonraker and Spoolman verify the spool assignments. [Issue #31](https://github.com/Gadonk/pipspool-orcaslicer/issues/31)

## [3.0.5] - 2026-12-20

# | New release 3.0.5! SliceSync is a little smoother on INDX. It now checks stock for supported Klipper setups in Orca 2.5.4, even after you switch filaments and reslice the same plate. Gram amounts are tidier, too. See the changelog for details! |

- Show SliceSync stock estimates for supported legacy Klipper filament maps in OrcaSlicer 2.5.4, including the reported eight-tool INDX setup.
- After changing filament assignments on the same plate, accept the logical index Orca can retain on an unused slot. Estimates cover the spools used in the current slice.
- Display SliceSync gram values with up to two decimal places. Stock and reserve comparisons retain their full precision. [Issue #29](https://github.com/Gadonk/pipspool-orcaslicer/issues/29)

SliceSync remains experimental on OrcaSlicer 2.5.0 through 2.5.4. The legacy Klipper stock check shows physical presence as **Unknown** and leaves the recorded loadout preview empty.

## [3.0.4] - 2026-12-19

# | New release 3.0.4! A little easier on the eyes. PipSpool Settings and Printer connections are readable with Orca's light theme. SliceSync also handles fresh Orca 2.5.4 slices that reuse a backup folder or share presets on unused slots. See the changelog for details! |

- SliceSync accepts a reused OrcaSlicer 2.5.4 backup folder when a fresh slice and matching export events verify the native output.
- Unused filament slots can share a default preset. A preset shared with a used slot still prevents ambiguous spool attribution.
- Settings and Printer connections keep readable labels and controls when OrcaSlicer uses its light theme. [Issue #29](https://github.com/Gadonk/pipspool-orcaslicer/issues/29)

SliceSync stock checks remain experimental on OrcaSlicer 2.5.0 through 2.5.4. The INDX physical-routing case is still under test.

## [3.0.3] - 2026-12-18

# | New release 3.0.3! Small fixes for smoother updates. PipSpool now loads the new code after an upgrade, and SliceSync keeps the reason for a skipped stock check visible after printer refresh. See the changelog for details! |

- Corrected an upgrade case where Python reused cached code from the previous PipSpool wheel.
- SliceSync shows the specific reason it skipped a stock check in the SliceSync tab and in Printer connections. The reason remains visible after a printer-state refresh. A new slice or printer connection clears it. [Issue #29](https://github.com/Gadonk/pipspool-orcaslicer/issues/29)
- Experimental stock checks support OrcaSlicer 2.5.0 through 2.5.4. Some slices still lack the project or tool data that PipSpool needs to verify them.

## [3.0.2] - 2026-12-16

# | New release 3.0.2! On OrcaSlicer 2.5.4? SliceSync’s experimental stock check now works there too. Open Printer connections, enable Check stock after slicing (experimental), keep PipSpool open and give it a slice! See the changelog for details. |

Experimental SliceSync now supports the stock check on OrcaSlicer 2.5.4. Open **Printer connections**, enable **Check stock after slicing (experimental)** for your connection and keep PipSpool open while slicing. [Issue #29](https://github.com/Gadonk/pipspool-orcaslicer/issues/29)

## [3.0.1] - 2026-12-11

The PipSpool wheel now imports its bundled helpers directly from its own Python package. This removes the standalone development loader and its writes to Python’s shared module table from the wheel.

Settings migration checks known PipSpool installation folders, skips redirected files and folders, and gives newer settings precedence when recovering multiple copies.

GitHub release logs now show the Orca Cloud publish status, version and risk level. Detailed scan reports stay with the plugin owner.

## [3.0.0] - 2026-12-11

### Changes in 3.0.0

- **Find a roll in the new workspace.** Connection status and numbered toolheads stay at the top of every tab. Spools show their colours and remaining grams. Multicolour rolls show the full palette in PipSpool and use the first colour for the Orca preset. In **Settings → Display**, choose your layout width or hide empty gate tiles while keeping the original gate numbers.
- **See what your printer reports.** Live Link reads local status from Bambu LAN, Klipper/Moonraker, OctoPrint and PrusaLink. Happy Hare can report individual gates. OctoPrint spool IDs require its Spoolman plugin. PrusaLink supplies printer status. Identity, presence and loaded state appear separately.
- **Identify RFID spools.** Look up a stored tag or match a printer-reported tag to an active spool. When the printer confirms filament is present or loaded and reports a new hardware tag, link an existing spool or add a new one against an existing Filament.
- **Check whether the roll will finish the print.** Enable **Check stock after slicing (experimental)** and keep PipSpool open. On supported OrcaSlicer 2.5.0–2.5.3 slices, SliceSync compares estimated grams per spool with stock and your reserve. Review verified slot assignments before explicitly applying a recorded loadout to Spoolman. The printer integration handles active-spool tracking and filament consumption.
- **Keep different calibrations for the same roll.** Share flow ratio, pressure advance, maximum volumetric speed and XY/Z shrinkage for each spool, printer preset and nozzle diameter. You can choose an installed system filament preset as the base for a new calibration and keep the ordinary spool profile portable. Select the matching calibration manually in Orca. [Printer-specific bases, #28](https://github.com/Gadonk/pipspool-orcaslicer/issues/28) · [XY/Z shrinkage, #29](https://github.com/Gadonk/pipspool-orcaslicer/issues/29)
- **Protect saved profiles during sync.** PipSpool checks inherited fan, flow, volumetric speed and pressure advance against the profile’s own parent. Saved Direct Drive SF/HF values and hidden variants keep their own tuning when the mapping can be verified. Ambiguous values stay protected. A saved preset that inherits from a managed profile also protects its parent during rename and cleanup.
- **Set the number of digits in new spool profile names.** In **Settings → Display → Profile naming**, set **Minimum spool ID digits** from 0 to 10. The default 0 keeps the usual `(#4)`. Select 3 to create spool 4 as `(#004)`. Changing only this setting preserves existing names and Spoolman IDs. [Issue #30](https://github.com/Gadonk/pipspool-orcaslicer/issues/30)
- **Try two opt-in Orca tools.** Experimental profile loading can add eligible new spool presets to Orca’s chooser without a restart. **Apply U1 loadout** previews recorded toolheads and selects verified presets for the active Snapmaker U1 project slots.

**Compatibility and testing.** RFID add/link, recorded-loadout writes and calibration sharing support Spoolman 0.27.0 and 0.27.1. In the Windows OrcaSlicer 2.5.3 editor, saving SF pressure advance from 0.02 to 0.075 with only SF/HF visible produced a per-variant update in two-way Sync Preview. HF stayed at 0.03. A separate check against the saved profile and its backup verified all 124 hidden values. This used synthetic Spoolman inventory and stopped at Preview. Native Orca slices also exercised the stock and calibration checks. Physical printer, tag-reader and U1 workflows still need hardware confirmation. Orca may install NumPy on first activation.

[Full changelog](https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md)

## [2.2.35] - 2026-11-29

### Changes in 2.2.35

- Fix the sync error reported by CroVlado after saving a profile with only Direct Drive SF and HF in OrcaSlicer 2.5.3. PipSpool keeps the visible retraction distances and recovers the excluded variants from a verified backup, matching parent or Orca's defined default. Ambiguous values still stop the sync.
- Keep minimum fan speeds and maximum volumetric speeds distinct across extruder variants. A single legacy Spoolman flow limit can no longer overwrite different saved SF/HF calibrations. Conflicting edits remain available for review. [Issue #26](https://github.com/Gadonk/pipspool-orcaslicer/issues/26)
- Preserve inherited settings when switching newly filtered profiles back to **All variants**. Regenerating a deleted spool profile preserves its displaced backup and avoids writing old inherited values into the new profile. Protect printer-specific copies of the same spool, overlapping syncs, and saves with long profile names.
- Protect unrelated Spoolman custom fields during advanced sync, cleanup and field migration. Partial Filament updates require Spoolman 0.26.0 or later and partial Spool updates require 0.22.0 or later. When the server cannot confirm safe updates, **From Spoolman** and create-only sync are still available.
- Use the first valid colour from a multicolour spool for its Orca preset and existing single-colour swatch. A malformed palette preserves the existing preset colour.
- Shorten the German sync buttons to **Sync-Vorschau** and **Synchronisieren** and allow the action row to fit the available width.

If an older sync already overwrote calibration values, restore them from a known-good profile or backup.

[Full changelog](https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md)

## [2.2.34] - 2026-11-26

### Changes in 2.2.34

- Fix a sync error after OrcaSlicer 2.5.2 saves a filament preset filtered to selected extruder variants, such as Direct Drive Standard (SF) and High Flow (HF). Orca can add two settings to the saved profile, `long_retractions_when_ec` and `filament_ramming_travel_time_nc`. PipSpool now reconciles those settings when it can verify the excluded values. If a value is ambiguous, PipSpool preserves the profile and reports the field. Thanks to CroVlado for the report.
- Preserve distinct first-layer and subsequent-layer nozzle temperatures across extruder variants during ordinary sync. Previously, Spoolman’s single inventory temperature could overwrite those differences even when no advanced temperature fields were selected. For example, a Standard variant tuned to 230 °C now keeps that value when the High Flow variant and Spoolman use 210 °C. When either nozzle temperature is selected for advanced sync, values follow the matching extruder variant. PipSpool flags ambiguous changes to a legacy single temperature for review.

**If an earlier sync overwrote your temperatures**, restore the affected values from a known-good filament profile or backup. Updating PipSpool protects future syncs. It cannot reconstruct tuning that has already been lost.

[Full changelog](https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md)

## [2.2.33] - 2026-11-19

### Changes in 2.2.33

- Add **Settings → Extruder variants**. Keep **All variants (default)** or choose matching Direct Drive/Bowden variants, including Standard (SF) and High Flow (HF). Save, synchronize and restart Orca to apply the selection. No missing variant tuning is generated.
- Keep excluded tuning in local backing for restoration, including later synchronized values. Returning to All restores the full values and parent. Keep Orca's persistent `pipspool/variant-profiles/` folder; backing is specific to the original profile path and Spoolman server. Subset tuning is materialized rather than restored to sparse inheritance text.
- Preserve spool/profile identity and exact variant correspondence across flow, speed, retraction, nozzle, fan and other variant-specific values. Preview stays read-only. Unverified parents/IDs, unsupported includes, ambiguous vectors, failed writes and unresolved conflicts preserve the affected profile and report an error. Create-only mode still skips existing profiles.
- Prevent Orca's stale full layout from exporting an excluded value after a backing-only import on repeated synchronization. Genuine included edits still synchronize. Shared-Filament and per-variant conflict protection remain enabled.
- Keep accepted scalar imports from being reversed by older loaded Orca values during repeated two-way synchronization. [Issue #23](https://github.com/Gadonk/pipspool-orcaslicer/issues/23)
- Translate changed-field labels in the displayed synchronization change list, including Russian. User-entered profile names, raw values and saved report data retain their content. Thanks to GNUGiminot for reporting the mixed-language labels. [Issue #24](https://github.com/Gadonk/pipspool-orcaslicer/issues/24)

All variants remains the default for new and existing settings. Variant selection is optional and does not assign printer/toolhead slots. This release does not claim to resolve the outstanding reporter-specific cases in issues #17, #18 or #19.

Both complete suites passed against the stable wheel: 117 private and 398 focused tests, with 17 development/experimental checks skipped. Settings passed 72 simulated-browser checks across six languages and three widths. Native Orca reload, cross-platform permissions and printer workflows remain pending user feedback; no physical print or reporter confirmation is claimed.

One universal wheel supports Windows x86-64, Linux x86-64/ARM64 and macOS Intel/Apple Silicon, with 28 separate artwork resources, six bundled translation catalogs and the MIT license.

[Full changelog](https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md)

## [2.2.32] - 2026-11-15

### Changes in 2.2.32

- Add Russian to PipSpool's interface languages. Choose **Русский** in Settings or let PipSpool follow OrcaSlicer's language. Thanks to GNUGiminot for contributing the translation. [Issue #24](https://github.com/Gadonk/pipspool-orcaslicer/issues/24)
- Translate the summary in **Last synchronization** when the dashboard first opens. Spool and profile names and saved report data keep their original values.

One universal wheel supports Windows x86-64, Linux x86-64 and ARM64, and macOS Intel and Apple Silicon. It includes bundled translations, artwork and the MIT license.

[Full changelog](https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md)

## [2.2.31] - 2026-11-15

### Changes in 2.2.31

- Use explicitly saved Orca filament values for automatic **From Orca** exports. This prevents inherited defaults from filling unrelated Spoolman fields and keeps older loaded values from undoing a recent import. A partially inherited variant field is preserved when a required value is unavailable. [Issue #23](https://github.com/Gadonk/pipspool-orcaslicer/issues/23)
- Move **Sync direction** next to **Active spool G-code** in **Printer Gates/Toolheads**. The matching controls stay aligned as the dashboard narrows.
- Keep **G-code** together when the active spool label wraps in any of the five supported languages.

The stable wheel passed 117 private and 321 focused tests. Seventeen checks for development or experimental features were skipped. The reporter confirmed the Flatpak restart warning fix from 2.2.30. The new export behavior still awaits a live retest.

One universal wheel supports Windows x86-64, Linux x86-64 and ARM64, and macOS Intel and Apple Silicon. It includes separate artwork and translation resources and the MIT license.

[Full changelog](https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md)

## [2.2.30] - 2026-11-13

### Changes in 2.2.30

- Choose Two-way, From Orca, or From Spoolman for selected advanced fields on each dashboard sync. Two-way remains the default. From Orca shares eligible saved Orca edits with Spoolman and matching Orca profiles. From Spoolman applies eligible Spoolman edits to Orca without writing back.
- Review the direction, planned profile changes and Spoolman exports in Preview sync. Apply from the preview with or without a supported conflict choice. Skipped fields retain their values and last agreed sync state. A directional run can preserve a whole field when its variants have edits in both directions.
- Add tooltips to the sync controls and explain how product-name and colour matching affect shared tuning. Existing spool identity and basic profile settings still govern ordinary profile sync.
- Tie the restart notice to the running Orca session so a reused process ID cannot display an old notice after a full restart. The saved synchronization report remains available.

The stable wheel passed 117 private and 317 focused tests, with two development-only checks skipped. Browser checks used a simulated Orca connection. Native Orca and the exact reporter setup remain pending. [Issue #23](https://github.com/Gadonk/pipspool-orcaslicer/issues/23)

One universal wheel supports Windows x86-64, Linux x86-64 and ARM64, and macOS Intel and Apple Silicon. It includes separate artwork and translation resources and the MIT license.

[Full changelog](https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md)

## [2.2.29] - 2026-11-09

### Changes in 2.2.29

- Add English, German, French, Spanish and Brazilian Portuguese interface text. Follow Orca's interface language by default, with a saved manual override in Settings and an English fallback for unsupported or unavailable host languages.
- Translate dashboard controls, Settings, field selection, diagnostics controls, sync preview and the experimental Bambu export form. Preserve user-entered names, profile identity, field keys, G-code, conflict tokens and canonical diagnostic/report data. Raw exception details and technical examples can remain English.
- Adjust narrow dashboard layouts for longer labels and give the active-spool G-code switch its own space.
- Add an icon-only coffee-Pip support button beside Feedback. Clicking opens the fixed Ko-fi page in the system browser. Opening or refreshing PipSpool makes no Ko-fi request.
- Run the automatic initial inventory read in the background on hosts supporting the combined permission API. Keep the UI read for older builds and explicit Allow connection recovery. Publish inventory before profile checks finish and ignore delayed replies from a previously configured server.
- Point OrcaSlicer 2.5.0 permission recovery to Plugins > Permissions, distinguish thread and network denial, and retain deliberate retries after approval.

Shared-Filament, per-variant and custom-ID safeguards remain enabled. The bed-temperature ownership choices and optional experimental exports from 2.2.28 are retained. This release does not claim to resolve the reporter-specific cases in issues #17, #18, #19 or #22.

Both complete suites pass against the stable wheel: 117 private and 307 focused tests passed, with two development-only skips. The development source passes 117 private and 309 focused tests without skips. Browser checks cover all five languages across five UI surfaces at desktop and narrow widths using a mocked Orca bridge. No JavaScript errors or external requests were observed in those checks.

Native Orca installation, restart/update permissions, actual server timings and native-speaker wording review remain pending. Earlier RC restart approval persistence was confirmed locally. Automated browser timings are not a measured native Orca speedup.

One universal wheel supports Windows x86-64, Linux x86-64/ARM64 and macOS Intel/Apple Silicon, with 28 separate artwork resources, five bundled translation catalogs and the MIT license.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.28] - 2026-11-09

### Changes in 2.2.28

- Keep saved Orca bed temperatures by default and inherit missing plate values. Add Settings > Bed temperatures > Use Spoolman for all plates as an optional override, disabled for new and existing configurations. Selected advanced plate fields still synchronize with conflict protection.
- Preserve resolved variant layouts when saving inherited tuning, including supported same-parent packed presets. Keep values unchanged when the parent, layout or writable mapping is ambiguous.
- Protect imported variant values from being exported back as the preceding loaded Orca value during a repeat sync.
- Retain affected baselines after failed or partial Orca profile saves and block ambiguous outbound retries, including overlapping tuning scopes. Independent successful profiles can continue; completed server writes are not rolled back.
- Show the reason a variant field was preserved in the dashboard, including conflicting edits, scalar/map ambiguity and invalid mappings.
- Add experimental Bambu Studio JSON export, disabled by default. Use a matching standalone Studio template, keep its tuning, and optionally apply a range-checked Spoolman nozzle temperature. Stable export identity supports repeated exports for the same server/spool/printer. Bambu Studio owns import and cloud synchronization; PipSpool does not connect directly to Bambu Cloud.

Previously flattened bed temperatures need manual restoration in Orca; existing saved values are not deleted or guessed. Turning the all-plate option off prevents further blanket updates but does not undo earlier ones.

A Bambu Studio same-name import updated the local test preset, while a native Studio edit/save was needed to queue its cloud update. Cloud read-back and printer-touchscreen availability remain unverified.

Both complete suites pass against the stable wheel: 117 private and 255 focused tests passed, with two development-only skips. The development source passes all 374 tests. Shared-Filament, per-variant and custom-ID protection remain enabled. Live Orca testing and reporter-specific confirmation for issues #17, #18, #19 and #22 remain pending; these reports are not claimed fully resolved.

One universal wheel supports Windows x86-64, Linux x86-64/ARM64 and macOS Intel/Apple Silicon, with separate artwork resources and the MIT license.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.27] - 2026-11-05

### Changes in 2.2.27

- Preserve a standalone profile's valid custom filament ID when its saved JSON omits the inherits field. This extends the earlier explicit-empty-inheritance fix and matches Orca RC's handling of parentless profiles. Profiles without a valid custom ID and profiles with explicit nonempty inheritance retain their established parenting.
- Disable Cleanup in individual-spool and Create missing profiles only modes, including after refresh and background operations finish. Explain that unchecking a field stops synchronization, while Cleanup permanently deletes unselected shared Filament definitions and their values.
- Retain the RC-compatible combined permission requests and Python/UI cleanup from 2.2.26.

The custom-ID fix covers a reproduced, source-verified case related to issue #18. Confirmation with the reporter's actual Filament ID Fixer/U1 workflow is still pending.

The Cleanup control fix addresses one part of issue #17. Its remaining volumetric-speed conflicts still need the requested warning and saved-profile evidence. This release does not broadcast one scalar over distinct extruder variants or relax conflict protection. Issue #19 also remains awaiting profile evidence.

Both complete suites pass against the stable wheel: 117 private and 224 focused tests passed, with two development-only skips. Coverage includes repeated custom-ID sync, unrelated-field preservation, ordinary parenting, and Cleanup mode/busy-state transitions. Manual reporter testing remains pending.

One universal wheel supports Windows x86-64, Linux x86-64/ARM64 and macOS Intel/Apple Silicon. Artwork remains separate package resources.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.26] - 2026-11-05

### Changes in 2.2.26

- Group supported settings-file, background-thread and saved Spoolman-host permission requests into one approval dialog on OrcaSlicer 2.5.0 RC.
- Keep compatibility with older permission APIs through the existing filesystem declaration and first-use network/thread flow.
- Declare only the configured Spoolman host. Credentials, URL paths, queries and ports are excluded from the host target; a fresh configuration does not request access to the default server automatically.
- Keep plugin registration free of network requests, worker startup and settings migration. Declined operations retain their explicit retry handling.
- Clean up Python runtime and build code, remove unused calculations, and give shared-group/individual-spool writers explicit state.
- Format embedded JavaScript and CSS in the dashboard, Settings and field selector. Preserve the existing controls and synchronization behavior.

Local testing confirmed the combined permission dialog and persistence after restarting Orca. Approval may still appear during startup. Configuring a new server, contacting another destination or changing plugin identity can require another approval. Permission persistence across plugin updates is still awaiting a real update test.

Both complete regression suites pass against the stable wheel: 117 private and 218 focused tests passed, with two development-only skips. Browser checks cover dashboard rendering, sync preview and conflict-choice submission; the formatted JavaScript syntax trees were compared. A complete Orca smoke test after UI cleanup remains pending.

One universal wheel supports Windows x86-64, Linux x86-64/ARM64 and macOS Intel/Apple Silicon. Artwork remains separate package resources. The optional tuning groups introduced in 2.2.25 remain experimental.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.25] - 2026-11-04

### Changes in 2.2.25

- Add opt-in Create missing profiles only. New spool profiles are created while existing profiles, archive/duplicate cleanup, and advanced exports to Spoolman are skipped.
- Add Preview sync for planned profile changes, Spoolman exports and conflicts. Preview performs no synchronization writes.
- Show supported conflicting Orca/Spoolman values with an explicit choice of which value to use. Choices are rechecked against current conflict values at synchronization; unresolved or invalid mappings remain protected.
- Add experimental tuning groups in Settings, disabled by default. Share selected advanced fields across matching brand/material records, optionally also matching product name and colour. Product and colour matching default on. Physical spool identity, colour, inventory and active spool commands remain separate.
- Preserve differing existing Spoolman group values and report them for manual alignment. Group writes span several Filament records and are not a server transaction; an interrupted operation can require review before retrying.
- Shorten bundled artwork filenames from 69 to 8 characters, reducing extracted image paths by 61 characters for portable installations. Artwork remains separate package resources. The reported portable Beta case still awaits confirmation.
- Align Settings controls and simplify sharing/group descriptions.

Both complete suites pass against the stable wheel: 117 private and 212 focused tests passed, with two development-only skips. One universal wheel supports all five platforms. Shared-Filament and per-variant conflict protection remain enabled. Reporter-specific Linux, U1 and saved-profile cases remain pending evidence or retesting.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.24] - 2026-10-31

### Changes in 2.2.24

- Resolve Orca's sparse saved variant values before synchronization. Unchanged numeric/Boolean variant entries stored as nil inherit from a known parent by extruder/variant identity; explicit decimal edits such as flow ratio 1.0053 are retained.
- Keep disabled filament retraction/ironing overrides disabled. Missing or ambiguous parent mappings still preserve values and report a conflict instead of guessing.
- Clarify Spoolman field pairs with “single value / legacy” and “per-variant values” display names. Existing field keys, types, values, defaults, units and ordering are preserved; incompatible types are reported without deletion or recreation.
- Add an expandable explanation to the PipSpool dashboard and plugin-menu selector. A blank or retained legacy scalar is not the value for every variant when they differ; the companion map is authoritative. In that map, legacy: null does not mean the variant values are missing.
- Apply the updated display names when saving the selected fields or synchronizing. Shared-Filament and per-variant conflict protection remain intact, including independent-spool mode.

Both complete regression suites pass against the stable wheel. Coverage includes reordered parent mappings, decimal export and repeat sync, missing-parent preservation, sibling conflicts, metadata-only label updates and existing defaults. A local browser check covers the explanation and report controls.

This fixes a source-verified sparse-inheritance case related to issue #19. The reporter's exact saved profile and macOS confirmation are still pending; this does not claim every synchronization report is resolved. No profile deletion or Spoolman field removal is required. If a problem remains, attach reviewed before/after Diagnostics, the exact warning and expected/actual values to the relevant issue. Issue #17's requested create-only mode is not included.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.23] - 2026-10-30

### Changes in 2.2.23

- Preserve standalone profiles with their own filament ID instead of reattaching them to a generic parent. This addresses the reproduced ID-reset case in #18 while retaining Spoolman spool matching and managed G-code.
- Decode Orca percentage suffixes, Z-hop/surface enums and ramming text correctly. Preserve disabled nullable overrides without reporting their intentional nil values as corrupt API data (#19). Malformed values still fail safely.
- Add pressure advance, its enable option, and adaptive pressure-advance enable, measurements, within-feature enable and bridge value to Advanced field synchronization (#20). Preserve per-variant values, shared-Filament conflict protection and independent-spool mode.
- Keep Last synchronization output within a scrollable, wrapping panel. Add Show / hide output and Clear saved report; clearing persists without changing profiles, baselines or a genuine restart requirement (#21).
- Retain the menu/dashboard field-selection fix from 2.2.22.

Automated coverage includes custom root IDs, repeated synchronization, percentage export, disabled overrides, typed per-variant pressure-advance round trips, sibling conflicts and report controls. Both full suites pass against the stable wheel; a local browser check covers 300 long warnings.

Reporter confirmation on macOS and the actual Filament ID Fixer/U1 workflow is still pending. The ID change covers standalone profiles with an explicit own ID; it does not claim every external-tool layout is resolved. Issue #13 remains pending Linux/upstream permission retesting. If problems remain, attach reviewed before/after Diagnostics and expected/actual values to the relevant issue. Issues remain open.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.22] - 2026-10-29

### Changes in 2.2.22

- Fix the plugin-menu field selector sending a JSON string where Orca's configuration bridge expects an object. This addresses the menu/dashboard selection mismatch reported in issue #17.
- Follow Orca configuration updates so restored or updated selections populate the menu checkboxes correctly.
- Recover older string-wrapped menu configurations and respect an explicitly saved empty selection instead of restoring cached dashboard fields.
- Preserve the dashboard fallback for untouched legacy menu configurations, per-variant synchronization and shared-Filament conflict protection.
- Add regression coverage for the generated menu JavaScript, host configuration callbacks, legacy settings and empty selections.

In-Orca reporter confirmation is still pending. If synchronization remains incorrect, attach reviewed Diagnostics exports from before and after synchronization to [issue #17](https://github.com/Gadonk/pipspool-orcaslicer/issues/17), including your Orca build and expected/actual values. This release does not address the separate Filament ID Fixer compatibility report in issue #18.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.21] - 2026-10-27

### Changes in 2.2.21

- Fix the Invalid variant layout errors caused by reading Orca's live preset API values as Python lists. Orca's API returns serialized strings; these are now decoded before synchronization.
- Decode comma-separated numeric vectors and semicolon-separated, quoted string vectors using Orca's escaping rules. Preserve quotes, backslashes, semicolons and escaped newlines inside labels and G-code.
- Normalize live extruder-variant labels, numeric extruder IDs and system material types at the API boundary. Native-vector bindings remain compatible.
- Keep per-variant volumetric-speed and flow-ratio synchronization, saved-edit protection, and shared-Filament conflict protection. Malformed live data is reported and preserved rather than silently ignored or overwritten.
- Add source-format and decoding-status information to Diagnostics without exporting raw serialized strings.
- Add regression tests using the actual serialized API format, including non-first variant edits, stale live snapshots, conflicting sibling edits, quoted labels and diagnostic mappings.

This corrects the live API decoding failure reported after 2.2.20 in [issue #17](https://github.com/Gadonk/pipspool-orcaslicer/issues/17). Reporter confirmation in Orca is still pending. If a problem remains, attach reviewed Diagnostics exports from before and after synchronization, with the selected fields, Orca build and expected/actual values.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.20] - 2026-10-26

### Changes in 2.2.20

- Fix volumetric-speed and flow-ratio synchronization for Orca profiles with multiple extruder variants. All variant values are preserved instead of reading only the first value and replacing the list with a singleton.
- Match values to extruder/variant identities, so reordering a variant list cannot swap values. Edits to non-first variants now synchronize too.
- Reconcile each variant independently. Compatible edits to different variants merge; conflicting edits to the same variant across shared Filament siblings or account copies are preserved and reported.
- Prevent stale matching live values or an old live variant order from hiding a saved edit. Failed remote writes do not commit a successful synchronization baseline.
- Keep shared Filament settings as the default and preserve independent per-spool mode. Returning to shared mode requires sibling agreement.
- Retain the existing numeric Spoolman fields and add companion Text fields for variant maps. When variants differ, the companion map is authoritative and the original numeric field remains a legacy scalar. Uniform maps update that scalar. A scalar edit conflicting with distinct variant values is reported rather than silently broadcast.
- Show variant labels and corresponding numeric values in diagnostic reports, including server and baseline maps. Recognized Orca labels are readable; custom labels are anonymized.
- Preserve and report malformed or ambiguous mappings instead of discarding values. Existing plain scalar profiles remain compatible. No manual deletion of profile values should be needed as a normal workaround.

This addresses the multi-variant data-loss cases reproduced from [issue #17](https://github.com/Gadonk/pipspool-orcaslicer/issues/17). The issue remains open pending reporter confirmation. If a problem remains, attach reviewed Diagnostics exports from before and after synchronization, with your Orca build and expected/actual values.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.19] - 2026-10-25

### Changes in 2.2.19

- Show connection and spool inventory as soon as Spoolman responds, then check Orca profiles in the background. Pending profiles clearly show Checking.
- Reduce repeated profile-file scans and avoid resending unchanged theme artwork on Refresh. Add local loading timings for troubleshooting.
- Improve initial connection approval on OrcaSlicer 2.5.0 Alpha with a real read-only UI request, followed by background checks. Denied access offers Allow connection and an explicit retry; failed writes are never replayed automatically. Host permission prompts can still occur.
- Add a Settings button on the dashboard.
- Add an Advanced setting scope option: shared Spoolman Filament settings remain the default; individual mode keeps selected advanced values on each spool. Conflicting sibling edits remain protected.
- Check all saved account copies during synchronization and prevent an unchanged live cache from hiding a saved edit. Preserve profiles when reconciliation fails and improve restart notices for actual sibling/copy imports.
- Add a theme-matched Diagnostics popup with a preview of anonymous numeric saved/live/server/baseline comparisons. Export the exact reviewed JSON to an explicitly chosen full path; existing files are preserved. No automatic reporting or upload. Orca currently has no native Save As picker exposed to plugins.
- Load artwork on first UI use and defer settings migration to the capability lifecycle, preserving saved page visibility and settings. A narrow own-settings read remains necessary during page registration.
- Continue using one universal wheel for all five platforms, with artwork as separate package resources.

Existing-profile sync-back reports in [issue #17](https://github.com/Gadonk/pipspool-orcaslicer/issues/17) and host permission persistence in [issue #13](https://github.com/Gadonk/pipspool-orcaslicer/issues/13) remain under investigation. This release adds protections and diagnostic tools; it does not claim every reported case is resolved.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.18] - 2026-10-24

### Included from 2.2.16

- Saved dashboard theme selector beside Feedback: Classic, Light, Forest, rich-red Rosewood and Bonus Treat.
- Custom JSON palettes and optional local PNG, JPEG or WebP wallpapers, with colours and wallpaper settings together in one JSON file.
- Editable starter theme and a theme guide with default paths on every supported platform, image limits and sharing instructions.
- Improved dropdowns, selected filters, advanced-field tabs and reports; the active-spool table fills its card's scrolling area.

### Included from 2.2.17

- Reduced artwork size by about 91%, addressing the upload-size failure affecting 2.2.16 while retaining full-resolution wallpapers and transparent Pip artwork.
- Loaded and empty gate/toolhead cards follow built-in and custom palettes, including labels and borders. Fixed unreadable Light-theme material and printer labels.
- Preserved filament-path colours, remaining-weight gauges, low-stock indicators and problem borders when switching themes; Classic restores its original appearance.
- Updated the theme guide's toolhead-card palette reference and added release upload-size checks.

### New in 2.2.18

- Switched to one universal Python wheel for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.
- Moved bundled artwork out of Python source into separate local package resources. The wheel is about 4 MB, and its Python entry file is about 228 KB. No remote artwork downloads or additional dependencies.
- Retained existing settings and custom-theme locations, spool identification, per-spool synchronization and shared-Filament conflict protection.
- Validated wheel metadata, file hashes, artwork and the stable build; both test suites pass. The development wheel also passed manual testing in OrcaSlicer.
- Updated manual installation instructions and the GitHub draft/publishing workflows for wheel packages. Disable any local test copy before activating the released version.

This packaging change makes the Python source easier to inspect; Orca Cloud determines the security rating after its own review. A lower risk rating is not guaranteed.

Further sync-back reports in existing profiles remain under investigation in [#17](https://github.com/Gadonk/pipspool-orcaslicer/issues/17); this release does not claim to fix that follow-up.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.17] - 2026-10-23

### 2.2.17

- Reduced embedded artwork size by about 91% while retaining full-resolution wallpapers and transparent, appropriately sized Pip artwork. The complete five-platform payload is now about 27 MB instead of 294 MB, addressing the upload-size failure affecting 2.2.16.
- Fixed gate/toolhead cards retaining blue Classic styling when another theme is selected. Loaded and empty cards now follow built-in and custom palettes, including their labels and borders.
- Fixed unreadable gate-material and printer labels in Light theme; empty-slot labels remain readable without fading the entire card.
- Preserved filament-path colours, remaining-weight gauges, low-stock indicators and problem borders when switching themes. Classic restores its original appearance.
- Updated the theme guide with the palette keys controlling loaded and empty toolhead cards.
- Added aggregate upload-size checks before draft creation and Orca Cloud publishing, with headroom below the release limit.
- Passed 198 automated tests and populated-dashboard browser checks across all built-in themes and a custom palette. Spool identification, synchronization and shared-Filament conflict protection are unchanged.
- Further sync-back reports in existing profiles remain under investigation in [#17](https://github.com/Gadonk/pipspool-orcaslicer/issues/17); this update does not claim to fix that follow-up.
- Included Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon packages.

### Included from 2.2.16

These features are included here because the 2.2.16 upload did not reach Orca Cloud:

- Saved dashboard theme selector beside Feedback, with Classic, Light, Forest, rich-red Rosewood and Bonus Treat.
- Custom JSON palettes and optional local PNG, JPEG or WebP wallpapers, with colours and wallpaper settings together in one JSON file.
- Editable starter theme and a theme guide covering default paths on all five supported platforms, image limits and sharing instructions.
- Improved dashboard colour coverage for dropdowns, selected filters, advanced-field tabs and reports; the active-spool table fills its card's scrolling area.
- Theme changes remain separate from spool identity, synchronization and shared-Filament conflict handling. Custom themes do not execute code or download remote images.

Full history: https://github.com/Gadonk/pipspool-orcaslicer/blob/main/CHANGELOG.md

## [2.2.16] - 2026-10-23

- Added a saved dashboard theme selector beside Feedback, with Classic, Light, Forest, rich-red Rosewood and a Bonus Treat appearance.
- Added custom JSON palettes and optional local PNG, JPEG or WebP wallpapers. Colours and wallpaper settings share one JSON file; custom options show the filename for easy editing.
- Included an editable starter theme and a GitHub-ready theme guide with default installation paths for all five supported platforms, image limits and sharing instructions.
- Improved dashboard colour coverage and readable controls, including dropdowns, selected filters, advanced-field tabs and reports. The active-spool table now fills its card's available scrolling area.
- Kept theme changes separate from spool identification, profile synchronization and shared-Filament conflict handling. Custom theme data never executes code or downloads remote images.
- Passed 195 automated tests, rendered-dashboard checks and text-contrast checks. All five stable packages share the same verified source and numeric 2.2.16 metadata.
- Known issue: further reports of sync-back failures in some existing profiles are being investigated in [#17](https://github.com/Gadonk/pipspool-orcaslicer/issues/17); this theme release does not claim to fix that follow-up.
- Included Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon packages.

## [2.2.15] - 2026-10-23

- Fixed a synchronization precedence defect investigated for issue #17: live parent-preset defaults no longer mask explicit values saved in an individual spool profile; matching live spool-profile values remain authoritative.
- Preserved per-field shared-Filament reconciliation and conflicting sibling edits. Conflicted advanced nozzle/plate temperatures retain their original override or inheritance instead of falling back to ordinary generated Spoolman temperatures.
- Fixed the manual synchronization action's restart notice to use direction-aware tracking: pure exports need no restart, while sibling imports or other profile changes can still require one.
- Passed 117 private regression tests and 44 focused tests, including multi-field edits, exact live-profile matching, sibling conflicts, temperature preservation and restart behavior. Reporter-specific manual OrcaSlicer validation remains pending.
- Included matching Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon packages.

## [2.2.14] - 2026-10-20

- Added a configurable spool-ID command in PipSpool Settings for issue #16, keeping `SET_ACTIVE_SPOOL ID={spool_id}` as the default.
- Replaced `{spool_id}` with each physical Spoolman spool ID when generating profiles; templates are validated as single-line commands with exactly one spool-ID placeholder.
- Added an example preview, reset-to-default control and durable command preferences through Orca configuration and the existing settings mirror.
- Added printer/firmware examples for Klipper/Moonraker, issue-reported Anycubic GoKlipper M555 bridges, custom macro aliases, and setups where spool-ID injection should be disabled.
- Retained per-spool custom Start G-code overrides and added literal `{spool_id}` substitution while preserving other Orca/Klipper expressions.
- Preserved the existing dashboard off switch, including removal of configured managed commands while retaining unrelated Start G-code. Changing the template does not re-enable disabled output.
- Applied managed spool identity after advanced/shared Start G-code so sibling data cannot restore the wrong spool ID or defeat the off switch.
- Passed 117 regression tests and 39 focused tests; validated Settings preview/reset/save/reload behavior and all five stable packages for Python syntax, numeric metadata, matching contents and the localhost default.
- Included Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon packages.

## [2.2.13] - 2026-10-20

- Added a per-spool **Sync** action. When advanced fields are selected, the action reconciles the selected spool's shared-Filament group with existing sibling conflict protection; unrelated Filaments and archived-profile cleanup remain outside its scope.
- Added configurable profile naming for issue #15, with a live example, reset control and durable saved preferences. The default remains `(#42) PETG Galaxy Black - Prusament - PipSpool`.
- Kept one mandatory spool-ID marker and the managed suffix, prevented descriptive text from introducing another identity, and strengthened managed-profile lookup and safe rename/collision handling.
- Preserved unrelated Orca settings during profile renames; the new naming format is applied only during synchronization.
- Distinguished denied network operations from an offline Spoolman server, with recoverable approval-and-retry guidance.
- Stopped full and per-spool synchronization before profile writes when field setup or shared-Filament reconciliation is denied, without automatically replaying mutating network requests.
- Documented Orca's upstream permission fix #16658 (`6626377`), included in nightly `069bd402`. The original Orca 2.5.0 Alpha predates the fix; upgrading PipSpool alone does not resolve repeated prompts in older Orca builds.
- Passed 117 regression tests and 26 focused tests, and validated all five packages for syntax, numeric stable metadata, matching contents and the localhost default.
- Included Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon packages.

## [2.2.12] - 2026-10-18

- Aligned PipSpool with the public OrcaSlicer 2.5.0 Alpha plugin contract.
- Declared OrcaSlicer's bundled Python 3.12 runtime in the PEP 723 plugin metadata.
- Added recoverable handling for Orca 2.5's audited background-thread permission when synchronizing, resetting filament fields, using dashboard actions or testing the Spoolman connection.
- Prevented a deferred lifecycle worker permission from leaking an unhandled `PermissionError`; PipSpool skips that single refresh and retries normally on the next event.
- Retained compatibility guards for older Orca builds and did not bypass Orca's permission storage.
- Kept the recurring targetless `socket.__new__` prompt documented as upstream OrcaSlicer issue #15724.
- Validated 117 synchronization, dashboard, lifecycle, persistence, packaging and architecture tests.
- Added stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.

## [2.2.11] - 2026-10-12

- Fixed the **Select all** and **Clear** controls in every Advanced field synchronization tab so they update the checkboxes in the complete active tab panel.
- Added regression coverage for the field-group action scope and validated Python syntax for all five stable packages.
- Added stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.

## [2.2.10] - 2026-10-06

- Added debounced Orca lifecycle-event integration from issue #10 so supported filament-preset and project events refresh PipSpool without performing network or UI work inside Orca's callback thread.
- Added concrete synchronization reasons for saved Orca filament presets while keeping preset selection informational and retaining the compatibility path for Orca builds without lifecycle events.
- Made the Settings window reload-safe after Orca restores its HTML on Linux/WebKit by requesting the current Python/backend state whenever the document is recreated.
- Stored the Spoolman address, dashboard visibility and low-stock threshold through Orca's supported capability configuration, automatically migrating existing settings and retaining PipSpool's shared JSON file as a compatibility mirror.
- Removed PipSpool's eager startup request for installation-specific Python IDNA files, avoiding an inherently unstable permission target on Linux AppImage launches.
- Corrected the automatic Moonraker command from `SET_SPOOL_ID` to `SET_ACTIVE_SPOOL` for issue #12.
- Migrated older PipSpool-managed G-code blocks on synchronization while preserving unrelated filament Start G-code and explicit per-spool custom G-code.
- Renamed the dashboard control to **Active spool G-code** and retained its existing enabled/disabled setting.
- Documented that Orca's recurring `socket.__new__`/IDNA permission prompt remains upstream issue #15724; PipSpool does not suppress a legitimate security prompt.
- Validated 112 synchronization, dashboard, lifecycle, persistence, packaging and architecture tests.
- Added stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.

## [2.2.9] - 2026-09-24

- Added live Orca system-preset discovery for vendor `.opc` caches while preserving the JSON fallback for older Orca installations, based on the approach contributed by JP-Reitsma in PR #7.
- Improved parent selection for exact vendors, portable generic presets and custom material families.
- Synchronized shared Spoolman Filament settings across every associated physical-spool profile, based on JP-Reitsma's issue #9.
- Propagated a single Orca-side sibling edit to the other profiles while preserving and clearly reporting conflicting simultaneous edits.
- Added dashboard filters with live counts for all, loaded, low-filament, synchronization-needed and profile-problem spools.
- Added ascending and descending sorting by spool number, material, remaining weight, manufacturer and gate/toolhead.
- Made synchronization warnings diagnostic by naming affected spools and the specific missing, renamed, duplicate or changed profile data.
- Fixed persistent synchronization warnings after successful synchronization, Orca restarts and shared-Filament conflicts.
- Excluded Orca-only profile inheritance from Spoolman change detection while retaining manual parent repair.
- Removed the unnecessary vertical scrollbar from Advanced field tabs and retained horizontal access on narrow windows.
- Preserved the 2.2.8 compatibility-list recovery and validated 104 synchronization, dashboard, configuration, packaging and architecture tests.
- Added stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.

## [2.2.8] - 2026-09-20

- Fixed a critical regression that could hide every PipSpool filament profile in OrcaSlicer after synchronizing Compatible Printers.
- Repaired malformed quoted-empty compatibility lists created by 2.2.7.
- Prevented inherited printer and print compatibility restrictions from being copied into every filament.
- Added automatic recovery: synchronize once and restart OrcaSlicer to restore affected profiles.
- Preserved valid explicitly selected dependency values and bidirectional advanced-field synchronization.
- Validated the recovery through repeated synchronization and OrcaSlicer restart.
- Added stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.

## [2.2.7] - 2026-09-17

- Added a prominent **Spool ID G-code** toggle to the Printer Gates/Toolheads card.
- Kept managed `SET_SPOOL_ID` generation enabled by default for existing users.
- Allowed `SET_SPOOL_ID` to be disabled for printers and firmware that do not support the command while preserving unrelated filament start G-code.
- Fixed HTTP 400 errors when synchronizing list-valued dependency fields such as Compatible Printers and Compatible Prints.
- Preserved dependency lists through their complete Spoolman-to-Orca round trip.
- Removed PipSpool's external Python networking dependency and retained the public localhost default.
- Added mandatory Python syntax and embedded-image validation for every generated platform package.
- Validated stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.

## [2.2.6] - 2026-09-13

- Redesigned Advanced field synchronization with Orca-style tabs instead of expanding lists.
- Added Setting Overrides, Advanced, Dependencies and Notes alongside Filament, Cooling and Multimaterial.
- Added synchronization support and matching Spoolman units for retraction, Z-hop, wiping and ironing settings.
- Added explicit synchronization for filament start, change and end G-code plus filament notes.
- Added opt-in synchronization for compatible printers, compatible print profiles and their conditions.
- Kept Orca dependency restrictions untouched unless the corresponding dependency field is explicitly selected.
- Added stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.
- Validated all five packages for Python syntax, stable metadata and public-safe defaults.

## [2.2.5] - 2026-09-02

- Added stable bidirectional synchronization for selected Filament, Cooling and Multimaterial fields.
- Added native Spoolman field types and units for numbers, temperatures, percentages, booleans and choices.
- Added safe migration of older PipSpool text fields while preserving existing values.
- Filled newly selected Spoolman fields from Orca's resolved filament profiles.
- Persisted PipSpool settings, field selections and synchronization history across plugin updates.
- Added pending-change detection to Refresh with separate synchronize and restart notices.
- Prevented repeated profile updates, false restart notices and synchronization loops.
- Improved portable material inheritance so generated profiles remain visible across printers.
- Added optional Gate/Toolhead and Profile status columns, remaining-weight gauges and direct Spoolman links.
- Simplified synchronization totals to count each changed spool once with clear field-level details.
- Added stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.
- Confirmed all 94 synchronization, dashboard, configuration, packaging and architecture tests pass.

## [2.2.4] - 2026-08-30

- Added a compact **Columns** menu to the Active spools table.
- Added saved visibility choices for Filament, Manufacturer, Colour, Nozzle, Bed and Remaining.
- Added Spoolman Location as an optional searchable column, hidden by default.
- Kept Spool and Material permanently visible for a clear minimum table layout.
- Fixed synchronization freezing after changing visible columns.
- Fixed unchecked columns remaining visible until the page was reopened.
- Kept Active spools column headings visible while scrolling through the spool list.
- Added stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.
- Confirmed all 66 synchronization, dashboard, configuration, packaging and architecture tests pass.

## [2.2.3] - 2026-08-30

- Added optional dashboard visibility while keeping all core synchronization actions active.
- Added configurable low-filament warnings and compact remaining-weight gauges to gate/toolhead tiles.
- Added duplicate gate-assignment warnings with clear hover explanations.
- Added per-spool profile health for synced, missing, outdated and error states.
- Added detailed synchronization bullets describing which profiles and fields changed.
- Preserved exact custom Spoolman material types, including arbitrary names such as PLA-XS.
- Added stable packages for Windows x86-64, Linux x86-64, Linux ARM64, macOS Intel and macOS Apple Silicon.
- Confirmed all 62 synchronization, dashboard, configuration, packaging and architecture tests pass.

## [2.2.1] - 2026-08-28

- Added a colour-aware Printer Gates/Toolheads overview based entirely on gate assignments already stored in Spoolman.
- Added compact toolhead tiles with gate number, spool number, material, printer name and remaining weight, arranged eight per row with support for larger systems.
- Added nozzle and bed temperatures to the searchable Active spools table.
- Added PipSpool's native pinstripe icon to the OrcaSlicer page tab.
- Reworked the dashboard into a deep navy and electric-blue Pip theme, including a full-height page background and a 75/25 Active spools/Last synchronization layout.
- Added a direct Feedback action that opens PipSpool GitHub Issues in the user's default browser.
- Added clear, stable connection-loss text instead of exposing raw HTTP exceptions.
- Added version, copyright and project information to the dashboard footer.
- Improved the first-open and refresh handshake so connection state and spool data populate reliably.
- Added regression protection for stable metadata, runtime version and the public localhost default.
- Confirmed all 44 synchronization, dashboard, configuration, packaging and architecture tests pass.

## [2.2.0] - 2026-08-27

- Added an integrated PipSpool page to OrcaSlicer's main interface.
- Added clear green/red connection artwork with Happy and Sad Pip states.
- Added live connection status, active-spool count, and a searchable spool table.
- Added **Refresh** and **Synchronize now** actions with an immediate synchronization report.
- Added page controls for Filament, Cooling, and Multimaterial field selection.
- Added deliberate cleanup controls for obsolete unselected PipSpool fields.
- Rendered initial data directly from Python so the page remains informative before its live bridge initializes.
- Repaired the page's generated JavaScript newline escaping, which had prevented all interactive controls from loading.
- Reworked the page script for compatibility with OrcaSlicer's Windows webview backend.
- Confirmed all 33 behavior, dashboard, configuration, and architecture tests pass.

## [2.1.0] - 2026-08-27

- Added Orca-master synchronization for selected Filament, Cooling, and Multimaterial settings.
- Added a grouped opt-in Plugin configuration checklist; advanced fields are disabled by default.
- Creates, initializes, and reads only the advanced fields selected by the user.
- Added an explicit warned option to remove unselected PipSpool fields and their values from Spoolman.
- Uses exact material-type inheritance so PLA, ASA, composites, and other families do not cross.
- Retains Spoolman text-field values through their required encoded round trip.
- Reset Filament Settings now follows the most recently synchronized field selection.
- Confirmed all 26 behavior, configuration, and architecture tests pass.

## [2.0.8] - 2026-08-27

- Moved the filament material immediately after the spool number in generated profile names.
- Changed the remaining name order to filament name, manufacturer, and PipSpool.
- Avoided duplicate material text when the Spoolman filament name already begins with its material.
- Existing profiles continue to be renamed by stable spool ID without creating duplicates.
- Confirmed all 17 behavior and architecture tests pass.

## [2.0.7] - 2026-08-27

- Added optional per-spool Start G-code synchronized from Spoolman.
- Automatically creates the spool-level Spoolman `start_gcode` text field when needed.
- Falls back to the managed `SET_SPOOL_ID ID=<id>` command when custom Start G-code is blank.
- Preserves unrelated OrcaSlicer filament Start G-code while updating PipSpool's managed block.
- Added compatibility with JSON-encoded and double-encoded Spoolman extra-field values.
- Changed automatic setup so the settings window opens only when no valid saved configuration exists.
- Expanded automated verification to 17 behavior and architecture tests.

## [2.0.6] - 2026-08-27

- Released the first stable PipSpool improvement build for Windows x86-64.
- Adopted Orca Cloud's target-platform filename convention.
- Removed development markers from the release filename and plugin metadata.
- Removed generated Orca profiles when their Spoolman spools are archived.
- Added a defensive client-side archive check in addition to `allow_archived=false`.
- Moved the spool number to the beginning of profile names for spool-ID sorting.
- Confirmed all ten behavior and architecture tests pass.
- Added trusted GitHub Release publishing to Orca Cloud with OIDC and release-safety checks.

## [2.0.5-dev] - 2026-08-27

- Published the working clean 2.0 development build confirmed on OrcaSlicer nightly `142c63ab` for Windows.
- Corrected dependency metadata for Orca's bundled installer.
- Added a simple settings dialog with connection testing and automatic opening on activation.
- Embedded the original PipSpool logo directly in the single-file plugin.
- Added stable spool-ID preset updating and rename migration.
- Added managed `SET_SPOOL_ID ID=<id>` filament start G-code.
- Corrected Spoolman temperature fields to `settings_extruder_temp` and `settings_bed_temp`.
- Applied Spoolman temperatures to Orca's nozzle and all supported build-plate temperature fields.
- Removed Orca-side filament deduction and duplicate process-profile generation.
- Added focused cleanup for legacy pipeline profiles and references.
- Expanded automated verification to eight behavior and architecture tests.

## [1.1.4-dev] - 2026-08-27

- Rebranded the maintained plugin as PipSpool.
- Added an original PipSpool logo.
- Added stable spool-ID preset updating and rename migration.
- Added managed `SET_SPOOL_ID ID=<id>` filament start G-code.
- Removed Orca-side filament deduction.
- Removed duplicate process-profile generation.
- Added focused cleanup for legacy pipeline profiles and references.
- Centralized the development Spoolman URL with a release reminder.

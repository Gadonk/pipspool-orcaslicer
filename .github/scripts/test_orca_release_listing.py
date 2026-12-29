"""Exercise the listing metadata produced for a stable GitHub release."""
import copy
import re
import unittest

from orca_release_listing import make_metadata


PLUGIN_ID = "3673f4fa-5691-4fae-9f20-f2507bd74c30"
OLD_HEADING = "# | New release 3.0.1! Explore the PipSpool workspace. |"
NEXT_VERSION = "3.0.2"
NOTES = "Restore spool colors when refreshing the workspace."
HEADINGS = (
    "Cover", "Workspace", "Find the right roll", "See what the printer reports",
    "Match an RFID tag", "Link an RFID tag", "Check slice stock", "Printer and nozzle tuning",
)


def example_listing():
    paragraphs = []
    attachments = []
    for index, caption in enumerate(HEADINGS):
        image_id = f"00000000-0000-4000-8000-{index:012d}"
        image = f"https://api.orcaslicer.com/api/v1/bundles/media/{image_id}/content"
        attachments.append({"id": image_id, "original_filename": f"{index}-screen.png"})
        if index:
            paragraphs.append(f"## {caption}")
        paragraphs.append(f"[![{caption}]({image})]({image})")
        if index == 0:
            paragraphs.extend([OLD_HEADING, "Intro edited by the listing owner."])
    paragraphs.append("Footer with an owner’s custom note and the historical version 3.0.1.")
    return {
        "id": PLUGIN_ID, "public": True, "revision": 20, "version": "3.0.1",
        "description": "\n\n".join(paragraphs),
        "media_attachments": attachments,
        "main_image": {"id": "00000000-0000-4000-8000-000000000022"},
    }


class OrcaReleaseListingTests(unittest.TestCase):
    def test_3013_updates_only_the_banner_and_slice_range(self):
        live = example_listing()
        sentence = "Experimental SliceSync supports OrcaSlicer 2.5.0 through 2.5.4."
        live["description"] += "\n\n" + sentence + " Other notes about 2.5.4."
        banner = "# | New release 3.0.13! Preview your loadout. |"
        expected = live["description"].replace(OLD_HEADING, banner).replace(
            sentence, sentence.replace("2.5.4", "2.5.5")
        )
        self.assertEqual(make_metadata("3.0.13", banner, live)["description"], expected)

    def banner(self, metadata, version=NEXT_VERSION):
        matches = [line for line in metadata["description"].splitlines()
                   if line.startswith("# | New release ")]
        self.assertEqual(len(matches), 1)
        line = matches[0]
        self.assertRegex(line, r"^# \| New release " + re.escape(version) + r"\b.* \|$")
        self.assertLessEqual(len(line), 425)
        return line

    def test_only_the_existing_banner_changes_and_icon_is_never_submitted(self):
        for separator, ending in (("\n", ""), ("\n", "\n"), ("\r\n", ""), ("\r\n", "\r\n")):
            with self.subTest(separator=repr(separator), ending=repr(ending)):
                live = example_listing()
                live["description"] = live["description"].replace("\n", separator) + ending
                original = copy.deepcopy(live)
                data = make_metadata(NEXT_VERSION, NOTES, live)
                self.assertEqual(set(data), {"version", "changelog", "description"})
                self.assertEqual(data["version"], NEXT_VERSION)
                self.assertEqual(data["changelog"], NOTES)
                new_heading = self.banner(data)
                self.assertIn("spool colors", new_heading.lower())
                self.assertEqual(data["description"],
                                 original["description"].replace(OLD_HEADING, new_heading, 1))
                self.assertEqual(live, original)

    def test_notes_with_a_heading_and_formatted_bullet_have_a_plain_text_highlight(self):
        notes = "### Changes\n\n- **Preserve nozzle tuning** for the selected printer. [Issue 29](https://example.test/29)"
        metadata = make_metadata(NEXT_VERSION, notes, example_listing())
        line = self.banner(metadata)
        self.assertIn("Preserve nozzle tuning", line)
        for markup in ("###", "**", "https://", "]("):
            self.assertNotIn(markup, line)
        self.assertEqual(metadata["changelog"], notes)

    def test_long_unicode_release_notes_stay_intact_in_the_changelog(self):
        multi_sentence = "Préserve les couleurs 🧵. " + "Another updated spool setting. " * 35
        one_sentence = "Préserve les couleurs 🧵 " + "et les paramètres de la bobine " * 35 + "."
        for notes in (multi_sentence, one_sentence):
            with self.subTest(single_sentence=notes == one_sentence):
                data = make_metadata(NEXT_VERSION, notes, example_listing())
                line = self.banner(data)
                self.assertIn("Préserve les couleurs 🧵", line)
                self.assertEqual(data["changelog"], notes)

    def test_listing_owner_can_include_a_fenced_example(self):
        live = example_listing()
        example = "\n\n```markdown\n" + OLD_HEADING + "\n```"
        live["description"] += example
        metadata = make_metadata(NEXT_VERSION, NOTES, live)
        self.assertTrue(metadata["description"].endswith(example))
        self.assertEqual(metadata["description"].count("# | New release 3.0.2"), 1)

    def test_authored_release_highlight_is_used_verbatim(self):
        heading = "# | New release 3.0.2 is here! Your printer remembers its spool colors. |"
        notes = heading + "\n\n- Preserve spool colors after refresh."
        data = make_metadata(NEXT_VERSION, notes, example_listing())
        self.assertEqual(self.banner(data), heading)
        self.assertEqual(data["changelog"], notes)

    def test_numeric_version_order_handles_minor_and_patch_rollovers(self):
        live = example_listing()
        live["version"] = "3.9.9"
        live["description"] = live["description"].replace(OLD_HEADING, OLD_HEADING.replace("3.0.1", "3.9.9"))
        for newer in ("3.9.10", "3.10.0", "4.0.0"):
            with self.subTest(newer=newer):
                self.banner(make_metadata(newer, NOTES, live), newer)

    def test_invalid_or_non_increasing_stable_version_is_rejected(self):
        for version in ("3.0.1", "2.9.99", "3.0.2-dev.1", "v3.0.2", "3.2", "03.0.2"):
            with self.subTest(version=version), self.assertRaises(ValueError):
                make_metadata(version, NOTES, example_listing())
        live = example_listing()
        live["version"] = "unknown"
        with self.assertRaises(ValueError):
            make_metadata(NEXT_VERSION, NOTES, live)

    def test_a_different_plugin_is_rejected(self):
        live = example_listing()
        live["id"] = "00000000-0000-4000-8000-000000000001"
        with self.assertRaises(ValueError):
            make_metadata(NEXT_VERSION, NOTES, live)

    def test_malformed_missing_or_duplicate_banner_is_rejected(self):
        for wrong in ("An ordinary paragraph.", "# | New release 3.0.1! Missing closing pipe",
                      "# | New release unknown! Unreadable version. |", OLD_HEADING + "\n\n" + OLD_HEADING):
            with self.subTest(heading=wrong), self.assertRaises(ValueError):
                live = example_listing()
                live["description"] = live["description"].replace(OLD_HEADING, wrong)
                make_metadata(NEXT_VERSION, NOTES, live)

    def test_bad_release_copy_stops_before_upload(self):
        for notes in ("", "## Changes\n", "# | New release 3.0.1! Old copy. |",
                      "# | New release 3.0.2! " + "x" * 425 + " |"):
            with self.subTest(notes=notes), self.assertRaises(ValueError):
                make_metadata(NEXT_VERSION, notes, example_listing())

    def test_cloud_size_limits_count_listing_characters_and_changelog_bytes(self):
        live = example_listing()
        notes = "Keep spool colours.\n\n" + "🧵" * 1100
        data = make_metadata(NEXT_VERSION, notes, live)
        limited = data["changelog"].encode("utf-8")
        self.assertTrue(notes.encode("utf-8").startswith(limited))
        self.assertLessEqual(len(limited), 4000)
        self.assertGreater(len(limited), 3996)
        live["description"] += "x" * 10_000
        with self.assertRaises(ValueError):
            make_metadata(NEXT_VERSION, NOTES, live)


if __name__ == "__main__":
    unittest.main()

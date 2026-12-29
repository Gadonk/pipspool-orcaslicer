"""Build the Orca Cloud release metadata from the published notes and live listing."""
import argparse
import json
from pathlib import Path
import re
import textwrap

PLUGIN_ID = "3673f4fa-5691-4fae-9f20-f2507bd74c30"
VERSION = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
BANNER = re.compile(rf"# \| New release ({VERSION})(?=[\s!,]|\. )[^|\r\n]* \|[ \t]*")
MAX_BANNER = 425


def version_tuple(text):
    if not isinstance(text, str) or not re.fullmatch(VERSION, text):
        raise ValueError("Expected a numeric stable version.")
    return tuple(map(int, text.split(".")))


def markdown_lines(source):
    """Yield visible lines and their original offsets. A code block is a paragraph break."""
    fence = None
    offset = 0
    for line in source.splitlines(keepends=True):
        body = line.rstrip("\r\n")
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", body)
        if marker:
            run, tail = marker.groups()
            if fence is None:
                fence = run
                yield offset, ""
            elif run.startswith(fence) and not tail.strip():
                fence = None
        elif fence is None:
            yield offset, body
        offset += len(line)


def release_banner(version, notes):
    """Use the first release highlight or an explicitly written release heading."""
    prefix = f"# | New release {version}! "
    paragraph = []
    for _, raw in markdown_lines(notes):
        line = raw.strip()
        if not paragraph and line.startswith("# | New release "):
            match = BANNER.fullmatch(line)
            if match and match[1] == version and len(line) <= MAX_BANNER:
                return line
            raise ValueError("Use the release version in the banner and keep it within 425 characters.")
        if not line or line.startswith("#") or line in ("---", "***"):
            if paragraph:
                break
            continue
        bullet = re.match(r"^(?:[-*+]|\d+[.)])\s+(.*)", line)
        if bullet and paragraph:
            break
        paragraph.append(bullet[1] if bullet else line)

    text = " ".join(paragraph)
    text = re.sub(r"!?\[([^\]]*)\]\([^\s)]*\)", r"\1", text)
    text = re.sub(r"<[^>]*>", "", text)
    text = text.replace("**", "").replace("__", "").replace("`", "").replace("|", " ")
    text = " ".join(text.split())
    if not text:
        raise ValueError("Start the release notes with a short, user-facing highlight.")
    budget = MAX_BANNER - len(prefix) - len(" |")
    if len(text) > budget:
        # Prefer complete sentences, then whole words for a long first sentence.
        endings = list(re.finditer(r"[.!?](?=\s)", text[:budget + 1]))
        text = (text[:endings[-1].end()] if endings else
                textwrap.shorten(text, width=budget, placeholder="…"))
        if text == "…":
            raise ValueError("The release highlight must contain words that fit the banner.")
    return f"{prefix}{text} |"


def make_metadata(version, notes, live):
    if not isinstance(live, dict) or live.get("id") != PLUGIN_ID:
        raise ValueError("The live listing does not identify PipSpool.")
    if version_tuple(version) <= version_tuple(live.get("version")):
        raise ValueError("The release version must be newer than the live listing.")
    description = live.get("description")
    if not isinstance(description, str) or not isinstance(notes, str):
        raise ValueError("Missing the live listing description or GitHub release notes.")
    locations = [(offset, offset + len(line)) for offset, line in markdown_lines(description)
                 if line.startswith("# | New release ")]
    if len(locations) != 1:
        raise ValueError("Expected exactly one release heading in the live PipSpool listing.")
    start, end = locations[0]
    if not BANNER.fullmatch(description[start:end]):
        raise ValueError("The release heading in the live listing has an unexpected format.")
    updated = description[:start] + release_banner(version, notes) + description[end:]
    if version == "3.0.13":
        updated = updated.replace(
            "Experimental SliceSync supports OrcaSlicer 2.5.0 through 2.5.4.",
            "Experimental SliceSync supports OrcaSlicer 2.5.0 through 2.5.5.",
            1,
        )
    if not 100 <= len(updated) <= 10_000:
        raise ValueError("The updated listing must be between 100 and 10,000 characters.")
    changelog = notes.encode("utf-8")[:4000].decode("utf-8", errors="ignore")
    return {"version": version, "description": updated, "changelog": changelog}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    parser.add_argument("event", type=Path)
    parser.add_argument("listing", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    event = json.loads(args.event.read_text(encoding="utf-8"))
    live = json.loads(args.listing.read_text(encoding="utf-8"))
    try:
        metadata = make_metadata(args.version, event["release"]["body"], live)
    except (KeyError, ValueError) as error:
        parser.exit(1, f"Could not prepare the Orca Cloud listing: {error}\n")
    args.output.write_text(json.dumps(metadata, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()

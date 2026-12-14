"""Build the public partner site from the current GameSheet sources."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import shutil
from urllib.parse import unquote, urlsplit


OWNER = "TomasHusivarga"
REPOSITORY = "last-stop-market-design"
BRANCH = "main"
PAGE_SOURCE = Path("17_Game_Presentation/outputs/GAME_PRESENTATION_STANDALONE.html")
OLD_PRESENTATION = Path("17_Game_Presentation/GAME_PRESENTATION.html")
START_FILES = (
    Path("MASTER_GAME_DESIGN.md"),
    Path("PROJECT_STATUS.md"),
)


class HtmlLinks(HTMLParser):
    """Collect local navigation and asset references from an HTML file."""

    def __init__(self) -> None:
        super().__init__()
        self.values: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Record href and src values that may point to local files."""
        attributes = dict(attrs)
        for name in ("href", "src"):
            value = attributes.get(name)
            if value and not value.startswith(("data:", "http:", "https:", "mailto:", "#", "javascript:")):
                self.values.append(value)


def markdown_links(text: str) -> list[str]:
    """Return link targets used by Markdown source files."""
    return re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)


def local_targets(source_file: Path, text: str, source_root: Path) -> list[Path]:
    """Resolve existing local links that stay inside the GameSheet tree."""
    if source_file.suffix.lower() in {".html", ".htm"}:
        parser = HtmlLinks()
        parser.feed(text)
        targets = parser.values
    else:
        targets = markdown_links(text)

    resolved: list[Path] = []
    for raw_target in targets:
        target = raw_target.split("#", 1)[0].split("?", 1)[0].strip("<>")
        if not target or target.startswith(("/", "\\")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
            continue
        path = (source_file.parent / unquote(target)).resolve()
        if path.exists() and source_root in path.parents:
            resolved.append(path)
    return resolved


def source_root_for(path: Path) -> Path:
    """Return the directory treated as the GameSheet publication boundary."""
    return path.resolve()


def collect_sources(source_root: Path) -> set[Path]:
    """Collect the linked design files without entering sibling projects."""
    roots = [source_root / PAGE_SOURCE, *(source_root / item for item in START_FILES)]
    pending = list(roots)
    collected: set[Path] = set()
    while pending:
        current = pending.pop().resolve()
        if current in collected:
            continue
        if current.name.casefold() == "agents.md":
            continue
        if current == (source_root / OLD_PRESENTATION).resolve():
            continue
        if not current.is_file() or source_root not in current.parents:
            continue
        collected.add(current)
        if current.suffix.lower() in {".md", ".html", ".htm"}:
            try:
                text = current.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            pending.extend(local_targets(current, text, source_root))
    return collected


def public_file_url(relative_path: Path) -> str:
    """Build a GitHub file-view URL for a mirrored design document."""
    path = "/".join(part.replace(" ", "%20") for part in relative_path.parts)
    return f"https://github.com/{OWNER}/{REPOSITORY}/blob/{BRANCH}/design/{path}"


def update_markdown_links(text: str, source_file: Path, source_root: Path) -> str:
    """Redirect out-of-package links to the public note and fix known paths."""
    def replace_link(match: re.Match[str]) -> str:
        raw_target = match.group(1)
        clean_target = raw_target.split("#", 1)[0].split("?", 1)[0].strip("<>")
        if not clean_target or clean_target.startswith(("/", "\\")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", clean_target):
            return match.group(0)
        resolved = (source_file.parent / unquote(clean_target)).resolve()
        if resolved == (source_root / OLD_PRESENTATION).resolve():
            return f"](https://{OWNER.lower()}.github.io/{REPOSITORY}/)"
        if source_root not in resolved.parents:
            note = f"https://github.com/{OWNER}/{REPOSITORY}/blob/{BRANCH}/design/PUBLIC_RESEARCH_REFERENCES.md"
            return f"]({note})"
        return match.group(0)

    text = re.sub(r"\]\(([^)]+)\)", replace_link, text)
    text = re.sub(
        r"[A-Za-z]:[\\/]+GameAssetAutomation[\\/]+GameIdea[\\/]+IndieGameResearchAndDesign",
        "the separate research workspace, which is not mirrored in this public repository",
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(
        r"[A-Za-z]:[\\/]+Users[\\/]+[^\\/\s]+[\\/]+\.codex[\\/]+attachments[\\/]+[^\\/\s]+[\\/]+goal-objective\.md",
        "the project's original goal brief",
        text,
        flags=re.IGNORECASE,
    )
    text = text.replace(
        "../../12_Simulation_and_Validation/SIMULATION_AND_AUTOMATION.md",
        "../12_Simulation_and_Validation/SIMULATION_AND_AUTOMATION.md",
    )
    text = text.replace(
        "../../outputs/simulations/no_purchase_campaign_results.json",
        "../outputs/simulations/no_purchase_campaign_results.json",
    )
    if source_file.as_posix().endswith("11_Technical_Architecture/schemas/README.md"):
        text = text.replace(
            "../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md",
            "../../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md",
        )
    if source_file.as_posix().endswith((
        "11_Technical_Architecture/schemas/README.md",
        "05_Economy_and_Balancing/simulations/campaign_budget_results.md",
    )):
        text = text.replace(
            "../12_Simulation_and_Validation/SIMULATION_AND_AUTOMATION.md",
            "../../12_Simulation_and_Validation/SIMULATION_AND_AUTOMATION.md",
        )
    return text


def update_landing_page(html: str) -> str:
    """Point the presentation's source links at the mirrored design files."""
    source_links = {
        "../../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md": Path("15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md"),
        "../../MASTER_GAME_DESIGN.md": Path("MASTER_GAME_DESIGN.md"),
        "../GAME_OVERVIEW.md": Path("17_Game_Presentation/GAME_OVERVIEW.md"),
        "../PARTNER_DECISION.md": Path("17_Game_Presentation/PARTNER_DECISION.md"),
        "../FIRST_VERTICAL_SLICE.md": Path("17_Game_Presentation/FIRST_VERTICAL_SLICE.md"),
        "../ASSET_PROVENANCE.md": Path("17_Game_Presentation/ASSET_PROVENANCE.md"),
        "../../09_Art_and_Audio/CREATIVE_DIRECTION_CANDIDATES.md": Path("09_Art_and_Audio/CREATIVE_DIRECTION_CANDIDATES.md"),
        "../../09_Art_and_Audio/CREATIVE_DIRECTION_RESEARCH.md": Path("09_Art_and_Audio/CREATIVE_DIRECTION_RESEARCH.md"),
        "../../09_Art_and_Audio/ART_DIRECTION.md": Path("09_Art_and_Audio/ART_DIRECTION.md"),
        "../../09_Art_and_Audio/GAME_FEEL_AND_FEEDBACK.md": Path("09_Art_and_Audio/GAME_FEEL_AND_FEEDBACK.md"),
        "../../09_Art_and_Audio/VISUAL_PROGRESSION_SPEC.md": Path("09_Art_and_Audio/VISUAL_PROGRESSION_SPEC.md"),
        "../../05_Economy_and_Balancing/ECONOMY_AND_BALANCING.md": Path("05_Economy_and_Balancing/ECONOMY_AND_BALANCING.md"),
        "../../06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md": Path("06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md"),
        "../../13_Production_Planning/PRODUCTION_ROADMAP.md": Path("13_Production_Planning/PRODUCTION_ROADMAP.md"),
        "../../14_Quality_Assurance/QA_AND_TESTING_PLAN.md": Path("14_Quality_Assurance/QA_AND_TESTING_PLAN.md"),
    }
    for old_target, file_path in source_links.items():
        html = html.replace(f'href="{old_target}"', f'href="{public_file_url(file_path)}"')
    return html


def write_readme(site_root: Path) -> None:
    """Write the partner-facing repository overview and maintenance steps."""
    content = f"""# Last Stop Market — Partner Design

This public repository is the shared partner reference for the current Last Stop Market design. The [website](https://{OWNER.lower()}.github.io/{REPOSITORY}/) is the quick walkthrough; the `design/` folder contains its linked design documents, structured content and supporting validation material.

The detailed source files are mirrored from the project's `GameSheet` folder. Raw market research records, unrelated asset-automation files, credentials, local caches and Unity project files are intentionally excluded. Links to those research records point to the research note in `design/PUBLIC_RESEARCH_REFERENCES.md`.

After a design change is accepted in the project source, refresh this mirror from the current `GameSheet` folder:

```powershell
py tools/sync_from_gamesheet.py 'D:\\path\\to\\GameSheet'
```

Review the changed files, then commit and push them to `main`; GitHub Pages republishes the site from that branch. Keep changes made here in sync with the project source before treating them as approved design decisions. Partner suggestions can be submitted as issues or pull requests. Direct write access requires adding a GitHub collaborator.
"""
    (site_root / "README.md").write_text(content, encoding="utf-8")


def build_site(source_root: Path, site_root: Path) -> tuple[int, int]:
    """Copy the linked design package and prepare the Pages entry point."""
    source_root = source_root_for(source_root)
    site_root.mkdir(parents=True, exist_ok=True)
    design_root = site_root / "design"
    design_root.mkdir(parents=True, exist_ok=True)
    sources = collect_sources(source_root)
    page_source = (source_root / PAGE_SOURCE).resolve()
    expected_files = {
        source.relative_to(source_root)
        for source in sources
        if source != page_source
    }
    expected_files.add(Path("PUBLIC_RESEARCH_REFERENCES.md"))
    resolved_design_root = design_root.resolve()
    for existing in design_root.rglob("*"):
        if not existing.is_file():
            continue
        resolved_existing = existing.resolve()
        if resolved_design_root not in resolved_existing.parents:
            raise ValueError(f"Refusing to remove a file outside the design mirror: {existing}")
        if resolved_existing.relative_to(resolved_design_root) not in expected_files:
            existing.unlink()
    copied = 0
    for source in sorted(sources):
        if source == page_source:
            continue
        relative = source.relative_to(source_root)
        destination = design_root / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix.lower() in {".md", ".html", ".htm"}:
            text = source.read_text(encoding="utf-8")
            text = update_markdown_links(text, source, source_root)
            destination.write_text(text, encoding="utf-8")
        else:
            shutil.copy2(source, destination)
        copied += 1

    page_html = page_source.read_text(encoding="utf-8")
    (site_root / "index.html").write_text(update_landing_page(page_html), encoding="utf-8")
    research_note = (
        "# Research references\n\n"
        "The game's research sources, sampled reviews and source ledgers remain in a separate project workspace and are not copied into this public design mirror. "
        "The design documents distinguish researched observations from assumptions and untested player-value hypotheses. Ask the project owner for access if source-level research review is needed.\n"
    )
    (design_root / "PUBLIC_RESEARCH_REFERENCES.md").write_text(research_note, encoding="utf-8")
    (site_root / ".nojekyll").write_text("", encoding="utf-8")
    write_readme(site_root)
    return copied, (site_root / "index.html").stat().st_size


def main() -> None:
    """Build the partner site from a supplied GameSheet directory."""
    parser = argparse.ArgumentParser(description="Sync the partner website from GameSheet.")
    parser.add_argument("gamesheet", type=Path, help="Path to the authoritative GameSheet folder")
    parser.add_argument("--site-root", type=Path, default=Path(__file__).resolve().parents[1])
    arguments = parser.parse_args()
    copied, page_bytes = build_site(arguments.gamesheet, arguments.site_root.resolve())
    print(f"Mirrored {copied} linked files; index.html is {page_bytes:,} bytes.")


if __name__ == "__main__":
    main()

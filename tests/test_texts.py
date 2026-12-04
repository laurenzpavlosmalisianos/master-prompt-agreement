"""Tests for the shipped texts: the block, the templates, the skills, and the commands in the README."""

import json
import re
import shlex
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Largest size in bytes of the templates and in characters of a description, which load in every session.
CAPS = {"templates/block.md": 1170, "templates/AGENTS.template.md": 1700}
DESCRIPTION_CAP = 320
# A skill body loads on demand. The Agent Skills format recommends fewer than 5,000 tokens for it,
# which is 15,000 bytes at three bytes a token.
SKILL_CAP = 15000
# The words in a row of the catalogue that mark a stack skill.
STACK_MARK = "release changes"
SECTIONS = {"Added", "Changed", "Removed", "Fixed", "Security"}
FRONTMATTER = re.compile(r"---\nname: (.+)\ndescription: (.+)\n---\n")
COVERAGE = re.compile(r"Current to (?P<covered>.+)\."
                      r" The entries are the changes that are easy to miss, not the full release notes:"
                      r" for a change they do not mention, and for anything newer than (?P<newer>.+),"
                      r" read the release notes \(https:/{2}\S+(?:, https:/{2}\S+)*\) before relying on this file\.")
DATE = re.compile(r"\b(?:19|20)\d{2}-\d{2}-\d{2}\b")
# A version, a revision date, or a standard number in a coverage line; a portable release carries a p suffix.
VERSION = re.compile(r"(?<![\w.])v?\d+(?:[.-]\d+)*(?:p\d+)?(?![\w.])")
# A link with a scheme, or a link without one that starts with the usual host prefix.
LINK = re.compile(r"(?:https?|ftp):/{2}\S|(?<![\w.@/:-])www\.[\w-]+\.\S", re.I)
NAME = re.compile(r"\bmpa-[a-z0-9]+(?:-[a-z0-9]+)*\b")
SHELL = re.compile(r"^```sh\n(.*?)^```$", re.M | re.S)


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8", errors="replace")


def skills():
    """Return {name: text of its SKILL.md} for every skill directory."""
    names = sorted(path.name for path in (ROOT / "skills").iterdir() if path.is_dir())
    return {name: read(f"skills/{name}/SKILL.md") for name in names}


def catalogue():
    """Return the (name, group, covers) rows of the table in skills/README.md."""
    return re.findall(r"^\| `(mpa-[^`]+)` \| (\w+) \| (.+) \|$", read("skills/README.md"), re.M)


def stack_skills():
    return {name for name, _, covers in catalogue() if STACK_MARK in covers}


def named(version, text):
    """Return True when the text holds the version as a whole, not as the start or the end of a longer one."""
    return re.search(rf"(?<![\w.]){re.escape(version)}(?!\.?\w)", text) is not None


def repository_files():
    """Return the tracked and unignored files, or every file outside dot directories when git cannot list them."""
    try:
        done = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                              capture_output=True, check=True)
        names = done.stdout.decode("utf-8", "replace").split("\0")
    except (OSError, subprocess.CalledProcessError):
        paths = (path.relative_to(ROOT) for path in ROOT.rglob("*"))
        names = [path.as_posix() for path in paths if not any(part.startswith(".") for part in path.parts)]
    return sorted(name for name in names if name and (ROOT / name).is_file())


class TextTests(unittest.TestCase):
    def test_readme_and_agents_file_hold_the_block(self):
        block = read("templates/block.md")
        for rel in ("README.md", "AGENTS.md"):
            with self.subTest(rel):
                self.assertIn(block, read(rel), f"replace the copy of the block in {rel} with templates/block.md")

    def test_always_loaded_texts_stay_within_their_caps(self):
        for rel, cap in CAPS.items():
            with self.subTest(rel):
                self.assertLessEqual(len(read(rel).encode("utf-8")), cap)
        for name, text in skills().items():
            with self.subTest(name):
                self.assertLessEqual(len(text.encode("utf-8")), SKILL_CAP)
                self.assertLessEqual(len(json.loads(FRONTMATTER.match(text)[2])), DESCRIPTION_CAP)

    def test_each_skill_is_one_file_in_the_catalogue_with_a_name_and_a_description_that_says_when_to_use_it(self):
        texts = skills()
        self.assertEqual(sorted(row[0] for row in catalogue()), sorted(texts))
        for name, text in texts.items():
            with self.subTest(name):
                self.assertEqual([path.name for path in (ROOT / "skills" / name).iterdir()], ["SKILL.md"])
                match = FRONTMATTER.match(text)
                self.assertIsNotNone(match)
                self.assertEqual(match[1], name)
                self.assertRegex(match[2], r'^"(?:[^"\\]|\\.)*"$')
                self.assertNotRegex(json.loads(match[2]), "[<>]")
                self.assertRegex(json.loads(match[2]), r"\bUse (?:when|for)\b")

    def test_a_skill_outside_the_stack_rows_of_the_catalogue_holds_no_coverage_line_and_no_date(self):
        stack = stack_skills()
        for name, text in skills().items():
            if name not in stack:
                with self.subTest(name):
                    body = text.split("\n---\n", 1)[1]
                    self.assertNotRegex(body, r"(?m)^Current to", f'a stack row of the catalogue says "{STACK_MARK}"')
                    # The refresh reaches only skills with a coverage line, so a dated fact here would go stale.
                    self.assertNotRegex(body, DATE)

    def test_a_stack_skill_opens_with_a_coverage_line_that_agrees_with_its_text_and_the_changelog(self):
        changelog = read("CHANGELOG.md")
        stack = stack_skills()
        for name, text in skills().items():
            if name not in stack:
                continue
            with self.subTest(name):
                body = text.split("\n---\n", 1)[1]
                lines = [row for row in body.splitlines() if row.startswith("Current to")]
                first = next(row for row in body.splitlines() if row.strip() and not row.startswith("#"))
                self.assertEqual(lines, [first])
                match = COVERAGE.fullmatch(first)
                self.assertIsNotNone(match, first)
                covered, newer = match["covered"], match["newer"]
                self.assertTrue(newer == "those versions" or named(newer, covered), f"newer than {newer}")
                for version in VERSION.findall(covered):
                    self.assertTrue(named(version, changelog), f"CHANGELOG.md does not name {version}")
                description = json.loads(FRONTMATTER.match(text)[2])
                # A version that the description names is covered by the line, at the same or a finer level.
                claim = re.search(r"(?:through|current to) (.+?)(?: and (?:easy-to-miss )?checks|\. Use)", description)
                self.assertIsNotNone(claim, description)
                versions = re.findall(r"\bv?\d+(?:[.-]\d+)*\b", claim[1])
                self.assertTrue(versions, claim[1])
                for version in versions:
                    self.assertRegex(covered, rf"(?<![\w.]){re.escape(version)}(?!\w)")

    def test_links_sit_only_in_the_licence_the_runtime_document_and_coverage_lines(self):
        anywhere = ("LICENSE", "docs/runtimes.md")
        coverage = {f"skills/{name}/SKILL.md" for name in stack_skills()}
        for rel in repository_files():
            for number, row in enumerate(read(rel).splitlines(), 1):
                if LINK.search(row) and rel not in anywhere:
                    self.assertTrue(rel in coverage and COVERAGE.fullmatch(row), f"{rel}:{number} holds a link")

    def test_skill_cross_references_resolve(self):
        texts = skills()
        found = 0
        for name, text in texts.items():
            for ref in NAME.findall(text):
                found += 1
                self.assertIn(ref, texts, f"{name} names the unknown skill {ref}")
        self.assertGreater(found, len(texts))

    def test_changelog_sections_carry_one_of_five_names(self):
        sections = set(re.findall(r"^### (.+)$", read("CHANGELOG.md"), re.M))
        self.assertEqual(sections - SECTIONS, set(), "a section of a release is named " + ", ".join(sorted(SECTIONS)))

    def test_security_policy_supports_the_major_version_of_the_newest_release(self):
        major = re.search(r"^## (\d+)\.\d+\.\d+ - ", read("CHANGELOG.md"), re.M)[1]
        self.assertIn(f"\nVersion {major}.x.\n", read("SECURITY.md"))

    @unittest.skipUnless(shutil.which("sh") and shutil.which("awk"), "the README commands need a POSIX shell and awk")
    def test_readme_commands_set_up_a_project_and_update_it(self):
        blocks = SHELL.findall(read("README.md"))
        self.assertEqual(len(blocks), 2, "README.md holds the setup commands and the update commands")
        placeholder = "mpa=/path/to/master-prompt-agreement\n"
        self.assertIn(placeholder, blocks[0])
        checkout = f"mpa={shlex.quote(str(ROOT))}\n"
        block, review = read("templates/block.md"), read("skills/mpa-review/SKILL.md")
        with tempfile.TemporaryDirectory() as project:
            def run(script):
                return subprocess.run(["sh", "-c", script], cwd=project, capture_output=True, text=True)

            agents = Path(project, "AGENTS.md")
            skill = Path(project, ".agents", "skills", "mpa-review", "SKILL.md")
            done = run(blocks[0].replace(placeholder, checkout))
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(agents.read_text(encoding="utf-8"), block + "\n" + read("templates/AGENTS.template.md"))
            self.assertEqual(skill.read_text(encoding="utf-8"), review)
            self.assertEqual(Path(project, "CLAUDE.md").read_text(encoding="utf-8"), "@AGENTS.md\n")
            # An older installation: a changed skill, a retired skill, and an older block between project text.
            first, *_, last = block.splitlines()
            skill.write_text("older\n", encoding="utf-8")
            retired = skill.parent.parent / "mpa-retired"
            retired.mkdir()
            agents.write_text(f"# Project\n\n{first}\nolder\n{last}\n\n## Approvals\n\nkept\n", encoding="utf-8")
            done = run(checkout + blocks[1])
            self.assertEqual(skill.read_text(encoding="utf-8"), review)
            self.assertEqual(agents.read_text(encoding="utf-8"), f"# Project\n\n{block}\n## Approvals\n\nkept\n")
            self.assertIn("not shipped any more: .agents/skills/mpa-retired\n", done.stdout)
            self.assertTrue(retired.is_dir())


if __name__ == "__main__":
    unittest.main()

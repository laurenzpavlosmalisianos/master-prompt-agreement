# Contributing

## Commands

- Test: `uv run --no-project --python '>=3.11' python -E -S -B -m unittest discover -s tests`
- Hygiene: `uv run --no-project --python '>=3.11' python -E -S -B tools/hygiene.py`

Python 3.11 or newer, standard library only. Run Python with `-B`. Without `uv`, `python3 -B -m unittest discover -s tests` runs the tests too. Before a release, run the tests on Python 3.11 as well.

## Hygiene

`tools/hygiene.py` reports local paths, mail addresses, IP addresses, private key headers, and token shapes of common services. Samples use the values that it accepts: IPv4 addresses in 192.0.2.0/24, 198.51.100.0/24, or 203.0.113.0/24, and email addresses at `example.com`, `example.net`, `example.org`, or under `.test`, `.example`, or `.invalid`. Without an argument it scans the work tree; `--staged` suits a pre-commit hook and `--commit-msg FILE` a commit-msg hook.

## Skills

- The tests check the form: `skills/<name>/SKILL.md` and nothing else in that directory; a frontmatter of exactly `name`, equal to the directory name, and `description`, a double-quoted, single-line string without `<` or `>`; a row in the table of `skills/README.md`; and the size caps, which are `CAPS`, `DESCRIPTION_CAP`, and `SKILL_CAP` in `tests/test_texts.py`. The block, the template, and the descriptions load in every session, so their caps are tight; a skill body loads on demand, and its cap is the body size that the Agent Skills format recommends as the most.
- `description` says what the skill covers and when to use it, because it is all an agent sees before it opens the skill. It stays short: every installed description loads in every session. It names another skill only where matching the wrong one would lead to a harmful step; it does not ask for a second skill alongside.
- The rule an agent most needs comes first in a skill body: some tools keep only the start of a long skill after the context is compacted.
- A line is in a skill because it changes what an agent does. Sentences are plain imperatives, with the reason attached where it is not obvious.
- A rule lives in one skill. Another skill refers to it by skill name.
- A statement about a tool's behaviour is true for the versions it names.
- A stack skill states the current state of named products, so that an agent does not write an outdated pattern from memory: what the newest versions add, change, remove, and deprecate, and the release to require. Its row in the table says "release changes", and it opens with a coverage line in the wording of the other stack skills: the products and versions it is current to and the official addresses of the release notes, which are the only links a skill holds. Entries run newest first and give the version, the exact name of the setting or directive, and what breaks.
- A skill names versions, not dates. A change is named by the first released version that contains it. What holds now, such as the supported branches, the release to require, or the behaviour of a hosted service, is stated in the present tense and is true for the versions on the coverage line. An announcement, a deadline, or a transition schedule becomes the rule that a project follows today, or stays out. A specification revision that is named by a date is a version.
- A fact that changes with releases belongs in a stack skill: the refresh below reaches no other skill.
- The order that a publisher prescribes for a procedure, such as an upgrade path or a migration sequence, is a fact: the skill gives the steps complete and in that order, in its own words.
- An entry about a product before its 1.0 release holds what its documentation promises to keep (the requirement, where its own guides are, its upgrade procedure), not an API, a file inside it, or a count of releases.
- A skill earns its own file only when its body holds enough distinct, non-obvious rules to outweigh its always-loaded description.

## Refreshing the stack skills

1. For each product on a coverage line, read the newest release of each branch named on the line (stable, and mainline where named) from the product's official release page or tag list. A version from memory or from the summary of a search result does not count, and neither does a pre-release. For a hosted service without versions, the line names the parts that have them, such as its runner.
2. For each product that is behind, read the release notes at the addresses in its coverage line, from the covered version to the newest one, and add, change, or remove entries. An entry names the first released version that contains the change, the exact setting or directive, and what breaks. Where notes disagree or name a version that was never released, the tagged artifact decides: the file at the tag, or the commits between two tags.
3. A version in a coverage line moves only after that product's notes were read. When a page cannot be read, the version stays.
4. A security section names the release to require on each supported branch, and a single fix only when it changes what an agent writes or what it asks a host.
5. An entry that rests on a page outside the coverage line, such as a policy, an advisory, or a product's own documentation, is read again from that page. Where no agent can fetch the page, a person supplies a copy, or the entry goes. Each statement in `docs/runtimes.md` is checked against the page it links in the same way.
6. A second reader checks every new or changed entry against the primary source before the release, and checks that the addresses in each coverage line are unchanged or were changed on purpose.

## The block

`README.md` and this repository's `AGENTS.md` each hold a copy of `templates/block.md`. After a change to that file, replace both copies with it.

## Releases

A change to the block or to a skill needs a minor release; a patch release leaves every installed file unchanged. The changelog names the versions each stack skill now covers, and its sections carry the names in `SECTIONS` in `tests/test_texts.py`. Removing or renaming a skill needs a major release, and the changelog names the directory to delete.

## Commits

- The subject is an imperative description of the change, and the body lists what changed.
- Commit messages hold no email addresses, so they carry no sign-off trailers.

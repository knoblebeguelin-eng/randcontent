"""Checks for the generators and the documented command-line examples."""

from __future__ import annotations

import csv
import io
import json
import random
import subprocess
import sys
import unittest
from pathlib import Path

from randcontent import __version__
from randcontent.generate import (
    generate_names,
    generate_records,
    generate_text,
    records_to_csv,
    records_to_json,
)

ROOT = Path(__file__).resolve().parents[1]

SEEDED_NAMES = """\
Isla Duarte
Sofia Costa
Lucas Walsh
Yuki Walsh
Freya Sato
"""

SEEDED_TEXT = """\
The editor checked the draft and then opened an empty crate. A mechanic labeled a box of samples before lunch.

Once the rain stopped, a mechanic left a box of samples. The courier labeled a paper map on a Tuesday.
"""

SEEDED_JSON = """\
[
  {
    "id": 1,
    "name": "Isla Duarte",
    "email": "isla.duarte@example.com",
    "city": "Nairobi",
    "joined": "2017-08-25",
    "active": true,
    "score": 66.7
  },
  {
    "id": 2,
    "name": "Freya Sato",
    "email": "freya.sato@example.com",
    "city": "Oslo",
    "joined": "2023-01-27",
    "active": true,
    "score": 62.2
  }
]
"""

SEEDED_CSV = """\
id,name,email,city,joined,active,score
1,Isla Duarte,isla.duarte@example.com,Nairobi,2017-08-25,true,66.7
2,Freya Sato,freya.sato@example.com,Oslo,2023-01-27,true,62.2
3,Ava Khan,ava.khan@example.org,Nairobi,2019-10-04,false,3.1
"""


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "randcontent", *args],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )


class GeneratorTests(unittest.TestCase):
    def test_names_are_repeatable_and_styled(self) -> None:
        seeded = generate_names(5, rng=random.Random(1))
        self.assertEqual(seeded, SEEDED_NAMES.splitlines())
        self.assertEqual(
            generate_names(3, style="first", rng=random.Random(2)),
            ["Liam", "Ethan", "Chloe"],
        )
        self.assertTrue(all(" " not in name for name in generate_names(4, style="last", rng=random.Random(3))))

    def test_text_snippets_have_the_requested_shape(self) -> None:
        snippets = generate_text(2, sentences=2, rng=random.Random(1))
        self.assertEqual("\n\n".join(snippets) + "\n", SEEDED_TEXT)
        for snippet in snippets:
            self.assertEqual(snippet.count("."), 2)
            self.assertTrue(snippet.endswith("."))

    def test_records_round_trip_through_json_and_csv(self) -> None:
        records = generate_records(3, rng=random.Random(1))
        parsed = json.loads(records_to_json(records))
        self.assertEqual(parsed, records)
        rows = list(csv.DictReader(io.StringIO(records_to_csv(records))))
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["name"], "Isla Duarte")
        self.assertEqual(rows[2]["active"], "false")
        self.assertEqual(
            [row["id"] for row in rows],
            ["1", "2", "3"],
        )

    def test_count_must_be_in_range(self) -> None:
        with self.assertRaises(ValueError):
            generate_names(0)
        with self.assertRaises(ValueError):
            generate_text(1, sentences=0)
        with self.assertRaises(ValueError):
            generate_records(10_001)


class CommandLineTests(unittest.TestCase):
    def test_help_lists_every_generator(self) -> None:
        result = run_cli("--help")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertIn("random names", result.stdout)
        readme = (ROOT / "README.md").read_text()
        for name in ("names", "text", "data"):
            self.assertIn(name, result.stdout)
            self.assertIn(name, readme)

    def test_version_matches_the_package(self) -> None:
        result = run_cli("--version")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), f"randcontent {__version__}")
        project = (ROOT / "pyproject.toml").read_text()
        self.assertIn(f'version = "{__version__}"', project)

    def test_documented_examples(self) -> None:
        names = run_cli("names", "--count", "5", "--seed", "1")
        text = run_cli("text", "--count", "2", "--sentences", "2", "--seed", "1")
        data_json = run_cli("data", "--format", "json", "--count", "2", "--seed", "1")
        data_csv = run_cli("data", "--format", "csv", "--count", "3", "--seed", "1")
        readme = (ROOT / "README.md").read_text()

        for result, expected in (
            (names, SEEDED_NAMES),
            (text, SEEDED_TEXT),
            (data_json, SEEDED_JSON),
            (data_csv, SEEDED_CSV),
        ):
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, expected)
            self.assertIn(expected.strip(), readme)

    def test_rejects_a_missing_command_and_a_zero_count(self) -> None:
        missing = run_cli()
        self.assertEqual(missing.returncode, 2)
        zero = run_cli("names", "--count", "0")
        self.assertEqual(zero.returncode, 2)
        self.assertIn("at least 1", zero.stderr)


if __name__ == "__main__":
    unittest.main()

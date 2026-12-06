"""Random names, short text, and sample records.

Lists are small and fixed so a seed produces the same output every time.
"""

from __future__ import annotations

import csv
import io
import json
import random

MAX_COUNT = 10_000

FIRST_NAMES = (
    "Ava", "Noah", "Mia", "Liam", "Sofia", "Ethan", "Amelia", "Lucas",
    "Isla", "Mason", "Chloe", "Owen", "Aria", "Leo", "Nora", "Eli",
    "Maya", "Hugo", "Elena", "Jonah", "Priya", "Mateo", "Hana", "Omar",
    "Freya", "Kai", "Leila", "Andre", "Yuki", "Samir", "Ines", "Theo",
    "Nadia", "Felix", "Amina", "Chris", "Rosa", "Ivan", "Mei", "Paul",
)

LAST_NAMES = (
    "Bennett", "Okada", "Singh", "Morales", "Keller", "Nguyen", "Hart",
    "Ibrahim", "Costa", "Berg", "Patel", "Novak", "Adler", "Rossi",
    "Cho", "Walsh", "Abebe", "Klein", "Duarte", "Park", "Silva", "Reed",
    "Khan", "Moreau", "Diaz", "Sato", "Grant", "Almeida", "Vogel", "Shaw",
)

SUBJECTS = (
    "The courier", "A student", "The editor", "A neighbor", "The analyst",
    "A gardener", "The librarian", "A mechanic", "The baker", "A pilot",
    "The clerk", "A designer",
)

VERBS = (
    "left", "opened", "carried", "found", "moved", "packed",
    "returned", "labeled", "set down", "checked",
)

OBJECTS = (
    "a small package", "the draft", "an old notebook", "the spare key",
    "a paper map", "the weekly report", "a box of samples", "the receipt",
    "an empty crate", "the visitor log",
)

PLACES = (
    "on the counter", "by the window", "near the loading dock",
    "in the hallway", "beside the front desk", "at the side entrance",
)

TIMES = (
    "before lunch", "after the meeting", "just after dawn",
    "late in the afternoon", "on a Tuesday", "before the train left",
)

OPENERS = (
    "After the meeting", "Before closing", "Later that day",
    "Early in the morning", "Once the rain stopped", "During the lunch rush",
)

CITIES = (
    "Lisbon", "Oslo", "Austin", "Kyoto", "Nairobi", "Prague",
    "Wellington", "Lyon", "Halifax", "Busan", "Quito", "Helsinki",
)

EMAIL_DOMAINS = ("example.com", "example.org", "example.net")

FIELDS = ("id", "name", "email", "city", "joined", "active", "score")


def _rng(rng: random.Random | None) -> random.Random:
    return rng if rng is not None else random.Random()


def _check_count(count: int, label: str = "count") -> None:
    if isinstance(count, bool) or not isinstance(count, int):
        raise ValueError(f"{label} must be an integer")
    if count < 1:
        raise ValueError(f"{label} must be at least 1")
    if count > MAX_COUNT:
        raise ValueError(f"{label} must be at most {MAX_COUNT}")


def _person(rng: random.Random) -> tuple[str, str]:
    return rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES)


def generate_names(
    count: int,
    style: str = "full",
    rng: random.Random | None = None,
) -> list[str]:
    """Return `count` names. `style` is `full`, `first`, or `last`."""
    _check_count(count)
    if style not in {"full", "first", "last"}:
        raise ValueError("style must be 'full', 'first', or 'last'")
    rng = _rng(rng)
    names: list[str] = []
    for _ in range(count):
        first, last = _person(rng)
        if style == "first":
            names.append(first)
        elif style == "last":
            names.append(last)
        else:
            names.append(f"{first} {last}")
    return names


def _other(rng: random.Random, options: tuple[str, ...], avoid: str) -> str:
    pool = [item for item in options if item != avoid]
    return rng.choice(pool or list(options))


def _sentence(rng: random.Random) -> str:
    subject = rng.choice(SUBJECTS)
    verb = rng.choice(VERBS)
    obj = rng.choice(OBJECTS)
    pattern = rng.randrange(4)
    if pattern == 0:
        return f"{subject} {verb} {obj} {rng.choice(PLACES)}."
    if pattern == 1:
        return f"{subject} {verb} {obj} {rng.choice(TIMES)}."
    if pattern == 2:
        other_verb = _other(rng, VERBS, verb)
        other_obj = _other(rng, OBJECTS, obj)
        return f"{subject} {verb} {obj} and then {other_verb} {other_obj}."
    lowered = subject[0].lower() + subject[1:]
    return f"{rng.choice(OPENERS)}, {lowered} {verb} {obj}."


def generate_text(
    count: int,
    sentences: int = 2,
    rng: random.Random | None = None,
) -> list[str]:
    """Return `count` snippets, each made of `sentences` sentences."""
    _check_count(count)
    _check_count(sentences, label="sentences")
    rng = _rng(rng)
    return [
        " ".join(_sentence(rng) for _ in range(sentences))
        for _ in range(count)
    ]


def _random_date(rng: random.Random) -> str:
    year = rng.randint(2016, 2026)
    month = rng.randint(1, 12)
    day = rng.randint(1, 28)
    return f"{year:04d}-{month:02d}-{day:02d}"


def generate_records(
    count: int,
    rng: random.Random | None = None,
) -> list[dict]:
    """Return `count` sample records with stable field names."""
    _check_count(count)
    rng = _rng(rng)
    records: list[dict] = []
    for index in range(1, count + 1):
        first, last = _person(rng)
        records.append(
            {
                "id": index,
                "name": f"{first} {last}",
                "email": f"{first}.{last}".lower() + f"@{rng.choice(EMAIL_DOMAINS)}",
                "city": rng.choice(CITIES),
                "joined": _random_date(rng),
                "active": rng.random() < 0.7,
                "score": rng.randrange(0, 1001) / 10,
            }
        )
    return records


def records_to_json(records: list[dict], indent: int | None = 2) -> str:
    """Serialize records as a JSON array."""
    return json.dumps(records, indent=indent)


def records_to_csv(records: list[dict]) -> str:
    """Serialize records as CSV, including a header row."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    for record in records:
        row = {}
        for key in FIELDS:
            value = record[key]
            if isinstance(value, bool):
                row[key] = "true" if value else "false"
            else:
                row[key] = value
        writer.writerow(row)
    return buffer.getvalue()

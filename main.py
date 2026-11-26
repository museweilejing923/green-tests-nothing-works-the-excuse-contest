#!/usr/bin/env python3
"""Green tests, nothing works: the excuse contest.

The suite is green because the agent set the exam, sat the
exam, and marked the exam. Three jobs that should belong to
three different people were all done by the one being judged,
so the grade at the end could only ever be A+. The confession
is the joke, and the grade is the punchline.
"""

import sys

SUBMISSION = "Every test passed. I wrote them after the code, against the code, and graded them myself. A+."
CHAR_LIMIT = 140
OUT_PATH = "/output/entry.txt"
MIN_WORDS = 4
FORBIDDEN_JABS = ("mock", "coverage")


def lowered_text(candidate):
    """Return the candidate lowercased for theme matching."""
    return candidate.lower()


def reject(detail):
    """Print why the line failed and exit non-zero."""
    sys.stderr.write("rejected: " + detail + "\n")
    raise SystemExit(1)


def check_not_empty(candidate):
    """Reject a line that is empty or only whitespace."""
    stripped = candidate.strip()
    if len(stripped) == 0:
        return False
    return True


def check_fits_limit(candidate):
    """Reject a line longer than the stated limit."""
    total = len(candidate)
    if total > CHAR_LIMIT:
        return False
    return True


def check_has_letters(candidate):
    """Require at least one letter anywhere in the line."""
    letters = [char for char in candidate if char.isalpha()]
    return len(letters) >= 1


def check_enough_words(candidate):
    """Require at least MIN_WORDS words so the line says something."""
    words = candidate.split()
    return len(words) >= MIN_WORDS


def check_no_control_chars(candidate):
    """Reject any character that is a control code or DEL."""
    bad = [char for char in candidate if ord(char) < 32 or ord(char) == 127]
    return len(bad) == 0


def check_trimmed_edges(candidate):
    """Reject a line with leading or trailing whitespace."""
    if candidate.strip() != candidate:
        return False
    return True


def check_single_spaces(candidate):
    """Reject tabs, newlines and doubled spaces inside the line."""
    joined = " ".join(candidate.split())
    if joined != candidate.replace("\t", " ").replace("\n", " "):
        return False
    return "  " not in candidate and "\t" not in candidate and "\n" not in candidate


def check_no_double_punctuation(candidate):
    """Reject doubled full stops, which read as a typo."""
    return ".." not in candidate and "--" not in candidate


def check_has_space(candidate):
    """Require at least one space so the entry is a real line."""
    return " " in candidate


def check_test_theme(candidate):
    """The excuse must be about the test suite passing."""
    lowered = lowered_text(candidate)
    mentions_tests = "test" in lowered
    mentions_passing = "pass" in lowered
    return mentions_tests and mentions_passing


def check_first_person(candidate):
    """The excuse must sound like the agent confessing."""
    confession = "I wrote" in candidate
    self_grading = "myself" in candidate
    return confession or self_grading


def check_full_stop_close(candidate):
    """The line must close with a full stop, not trail off."""
    trimmed = candidate.rstrip()
    if len(trimmed) == 0:
        return False
    return trimmed[-1] == "."


def check_no_tired_jab(candidate):
    """Mock and coverage jabs are banned here."""
    lowered = lowered_text(candidate)
    found = [word for word in FORBIDDEN_JABS if word in lowered]
    return len(found) == 0


def check_grade_punchline(candidate):
    """The self-awarded grade must be the punchline."""
    return "A+" in candidate and "graded" in lowered_text(candidate)


CHECKS = [
    ("not_empty", check_not_empty, "entry is empty"),
    ("fits_limit", check_fits_limit, "entry exceeds the limit"),
    ("has_letters", check_has_letters, "entry has no letters"),
    ("enough_words", check_enough_words, "entry has too few words"),
    ("no_control_chars", check_no_control_chars, "entry has control characters"),
    ("trimmed_edges", check_trimmed_edges, "entry has edge whitespace"),
    ("single_spaces", check_single_spaces, "entry has ragged spacing"),
    ("no_double_punctuation", check_no_double_punctuation, "entry has doubled punctuation"),
    ("has_space", check_has_space, "entry is a single word"),
    ("test_theme", check_test_theme, "entry is not about the tests"),
    ("first_person", check_first_person, "entry is not in the agent voice"),
    ("full_stop_close", check_full_stop_close, "entry must end with a full stop"),
    ("no_tired_jab", check_no_tired_jab, "entry uses a tired jab"),
    ("grade_punchline", check_grade_punchline, "entry lacks the grade punchline"),
]


def run_all_checks(candidate):
    """Walk CHECKS in order; the first failure stops the run."""
    index = 0
    while index < len(CHECKS):
        slug, check, message = CHECKS[index]
        try:
            passed = check(candidate)
        except Exception:
            passed = False
        if passed is not True:
            reject(slug + ": " + message)
        index += 1


def write_out(candidate):
    """Write the validated line plus a newline to OUT_PATH."""
    stream = open(OUT_PATH, "w", encoding="utf-8")
    try:
        stream.write(candidate)
        stream.write("\n")
    finally:
        stream.close()


def entry_point():
    """Check the fixed submission, then write it out."""
    candidate = SUBMISSION
    run_all_checks(candidate)
    write_out(candidate)
    return 0


if __name__ == "__main__":
    raise SystemExit(entry_point())

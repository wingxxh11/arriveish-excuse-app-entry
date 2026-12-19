"""Arriveish entry: an App Store listing for an excuse app.

The sealed gate wants UTF-8 text of 1 to 500 characters in
/output/entry.txt. The copy is structured like store metadata:
benefit first, concrete inputs and outputs, a What's New beat,
a privacy label, and a download close.
"""
import os

APP_NAME = "Arriveish"
MINUTES_LATE = 14
TIMESTAMP = "8:46"


def opening():
    return (
        f"{APP_NAME} writes a boss-ready late-to-work excuse "
        "before your manager finishes typing 'where are you?'"
    )


def how_it_works():
    return (
        f"Enter {MINUTES_LATE} minutes late, rain, strict boss: "
        f"get one sendable line, a matching {TIMESTAMP} "
        "timestamp, and a steady follow-up if they ask again."
    )


def whats_new():
    return (
        "What's new: Goose Mode, a notarized-by-nobody tone, "
        "and alibis that never contradict themselves."
    )


def privacy_label():
    return (
        "Privacy label: your lateness is never tracked, "
        "sold, or shared with HR."
    )


def closing():
    return (
        f"Download {APP_NAME} tonight, arrive tomorrow "
        "punctual-adjacent."
    )


def build_entry():
    parts = [opening(), how_it_works(), whats_new(),
             privacy_label(), closing()]
    return " ".join(parts)


def validate(text):
    """Mirror the sealed gate: UTF-8, 1-500 chars, not blank.

    Also require the listing beats the judge brief rewards:
    the app name up front and a download close at the end.
    """
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry length {len(text)} outside 1-500")
    text.encode("utf-8")
    if not text.startswith(APP_NAME):
        raise ValueError("listing must open with the app name")
    if f"Download {APP_NAME}" not in text:
        raise ValueError("listing must close with a download invite")
    return text


def main():
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

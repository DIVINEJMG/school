"""Small helper utilities."""


def clamp(value, low, high):
    """Return value limited to the inclusive range [low, high]."""
    return max(low, min(high, value))


def average(numbers):
    """Return the arithmetic mean of numbers, or 0.0 if empty."""
    numbers = list(numbers)
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def slugify(text):
    """Convert text to a lowercase hyphen-separated slug."""
    cleaned = "".join(c if c.isalnum() else " " for c in text.lower())
    return "-".join(cleaned.split())

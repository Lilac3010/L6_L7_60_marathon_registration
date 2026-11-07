import re

BIB_NAME_LENGTH = 12

# H:MM:SS using ASCII digits only. Hours are capped at two digits so a huge
# digit string can never reach int() (which rejects strings over 4300 digits).
FINISH_TIME_PATTERN = re.compile(r"(\d{1,2}):([0-5]\d):([0-5]\d)", re.ASCII)

# A single split in whole minutes, ASCII digits only, at most three digits.
SPLIT_PATTERN = re.compile(r"\d{1,3}", re.ASCII)


def format_bib_name(name):
    """
    Upper-cases a runner's name and cuts it to 12 characters for the bib.
    Returns None if name is not a string or is empty/whitespace only.
    """
    if not isinstance(name, str):
        return None
    cleaned = name.strip()
    if not cleaned:
        return None
    return cleaned.upper()[:BIB_NAME_LENGTH].rstrip()

def parse_finish_time(text):
    """
    Converts a finish time written as H:MM:SS into seconds.
    Returns None unless text is exactly three ASCII numeric parts with
    minutes and seconds in the range 00-59.
    """
    if not isinstance(text, str):
        return None
    match = FINISH_TIME_PATTERN.fullmatch(text.strip())
    if match is None:
        return None
    hours, minutes, seconds = (int(part) for part in match.groups())
    return hours * 3600 + minutes * 60 + seconds

def average_split(text):
    """
    Averages split times given in minutes, separated by spaces.
    Returns None if there are no splits or any split is not a whole number.
    """
    if not isinstance(text, str):
        return None
    parts = text.split()
    if not parts:
        return None
    if not all(SPLIT_PATTERN.fullmatch(part) for part in parts):
        return None
    splits = [int(part) for part in parts]
    return sum(splits) / len(splits)

def main():
    print("==== Running format_bib_name ====")
    value = input("Enter the name to print on the bib: ")
    result = format_bib_name(value)
    if result is None:
        print("Invalid name: please enter a non-empty name.")
    else:
        print("Bib name:", result)

    print("\n==== Running parse_finish_time ====")
    value = input("Enter a finish time as H:MM:SS (e.g. 3:45:10): ")
    result = parse_finish_time(value)
    if result is None:
        print("Invalid finish time: use H:MM:SS with minutes and seconds from 00 to 59.")
    else:
        print("Finish time in seconds:", result)

    print("\n==== Running average_split ====")
    value = input("Enter your 5 km split times in minutes separated by spaces (e.g. 25 26 24): ")
    result = average_split(value)
    if result is None:
        print("Invalid splits: enter at least one whole number of minutes, separated by spaces.")
    else:
        print("Average split (minutes):", result)

if __name__ == "__main__":
    main()

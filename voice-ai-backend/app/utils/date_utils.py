import dateparser
import re


def extract_due_date(text):

    try:

        date = dateparser.parse(
            text, settings={"PREFER_DATES_FROM": "future", "RELATIVE_BASE": None}
        )

        if not date:
            return None, text

        # remove common date words
        cleaned = re.sub(
            r"(today|tomorrow|next\s+\w+|monday|tuesday|wednesday|thursday|friday|saturday|sunday|at\s+\d+\s*(am|pm)?)",
            "",
            text,
            flags=re.IGNORECASE,
        )

        cleaned = cleaned.strip()

        return date.strftime("%Y-%m-%d %H:%M:%S"), cleaned

    except Exception as e:

        print("DATE PARSE ERROR:", str(e))

        return None, text

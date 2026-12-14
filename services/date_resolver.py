
from datetime import date
import calendar
import re

months = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12
}


class DateResolver:

    def resolve(self, query: str) -> dict:
        today = date.today()
        normalized_query = query.lower()

        if any(word in normalized_query for word in [
            "currently", "today", "current", "right now"
        ]):
            return {
                "start_date": today.isoformat(),
                "end_date": today.isoformat(),
                "query_type": "point_in_time"
            }

        for month_name, month_num in months.items():
            if month_name in normalized_query:

                year_match = re.search(
                    r"\b(19\d{2}|20\d{2})\b",
                    normalized_query
                )

                if not year_match:
                    return {
                        "start_date": None,
                        "end_date": None,
                        "query_type": "unknown"
                    }

                year = int(year_match.group(1))
                days_in_month = calendar.monthrange(year, month_num)[1]

                return {
                    "start_date": f"{year}-{month_num:02d}-01",
                    "end_date": f"{year}-{month_num:02d}-{days_in_month}",
                    "query_type": "date_range"
                }

        return {
            "start_date": None,
            "end_date": None,
            "query_type": "unknown"
        }

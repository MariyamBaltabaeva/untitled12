# regex_parser.py
import re

class FinanceLog:
    def __init__(self):
        self.records = []

    def parse_line(self, line):
        pattern = r"(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) (Income|Expense) \+?(-?\d+\.?\d*)"

        match = re.fullmatch(pattern, line)

        if match:
            date, time, type_, amount = match.groups()

            record = {
                "date": date,
                "time": time,
                "type": type_,
                "amount": float(amount)
            }

            self.records.append(record)
            return record

        return None
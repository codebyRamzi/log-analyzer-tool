import re
import pandas as pd

def parse_logs(file_path):

    logs = []

    pattern = r'(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) (\w+) (.+)'

    with open(file_path, 'r') as file:

        for line in file:

            match = re.match(pattern, line)

            if match:

                date, time, level, message = match.groups()

                logs.append({
                    'Date': date,
                    'Time': time,
                    'Level': level,
                    'Message': message
                })

    return pd.DataFrame(logs)
import streamlit as st
import pandas as pd
import re
import matplotlib.pyplot as plt

# Title
st.title("Log Analyzer Tool")

# Function to parse logs
def parse_logs(file_path):

    logs = []

    pattern = r'(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) (\w+) (.+)'

    with open(file_path, 'r') as file:

        for line in file:

            match = re.match(pattern, line)

            if match:

                date, time, level, message = match.groups()

                logs.append({
                    "Date": date,
                    "Time": time,
                    "Level": level,
                    "Message": message
                })

    return pd.DataFrame(logs)

# Read log file
df = parse_logs("data/sample_logs.txt")

# Show dataframe
st.subheader("Parsed Logs")
st.dataframe(df)

# Count log levels
counts = df['Level'].value_counts()

# Show counts
st.subheader("Log Counts")
st.write(counts)

# Create graph
st.subheader("Log Visualization")

fig, ax = plt.subplots()

counts.plot(kind='bar', ax=ax)

plt.xlabel("Log Level")
plt.ylabel("Count")
plt.title("Log Analysis")

st.pyplot(fig)

# Show only errors
st.subheader("Error Logs")

errors = df[df['Level'] == 'ERROR']

st.dataframe(errors)

# Search feature
st.subheader("Search Logs")

search = st.text_input("Enter keyword")

if search:

    filtered = df[df['Message'].str.contains(search, case=False)]

    st.dataframe(filtered)
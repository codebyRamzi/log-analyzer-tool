from log_parser import parse_logs
from analyzer import count_log_levels, get_errors
from visualizer import plot_log_levels

# Read logs
df = parse_logs("data/sample_logs.txt")

# Print logs
print("\nAll Logs:\n")
print(df)

# Count levels
counts = count_log_levels(df)

print("\nLog Counts:\n")
print(counts)

# Show errors
errors = get_errors(df)

print("\nErrors:\n")
print(errors)

# Plot graph
plot_log_levels(counts)
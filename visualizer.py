import matplotlib.pyplot as plt

def plot_log_levels(counts):

    counts.plot(kind='bar')

    plt.title("Log Level Count")
    plt.xlabel("Log Type")
    plt.ylabel("Count")

    plt.show()
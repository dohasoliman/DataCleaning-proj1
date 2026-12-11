import matplotlib.pyplot as plt

def visualize_data(df):

    df["gender"].value_counts().plot(kind="bar")

    plt.title("Patients by Gender")
    plt.xlabel("Gender")
    plt.ylabel("Count")

    plt.show()

    plt.figure(figsize=(8, 8))

    condition_counts = df["condition"].value_counts()

    plt.pie(
        condition_counts,
        labels=condition_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.4, "edgecolor": "white"}
    )

    plt.title("Patient Distribution by Medical Condition")
    plt.tight_layout()
    plt.show()
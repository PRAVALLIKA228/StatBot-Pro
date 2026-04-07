import pandas as pd
import matplotlib.pyplot as plt

def load_data(file):
    try:
        df = pd.read_csv(file)
        print("\n✅ Data Loaded Successfully!\n")
        return df
    except Exception as e:
        print("Error loading file:", e)
        return None

def show_menu():
    print("\n--- StatBot Pro Menu ---")
    print("1. Show Data")
    print("2. Show Summary")
    print("3. Column Analysis")
    print("4. Plot Graph")
    print("5. Exit")

def show_data(df):
    print("\n--- Data Preview ---")
    print(df.head())

def summary(df):
    print("\n--- Data Summary ---")
    print(df.describe())

def column_analysis(df):
    col = input("Enter column name: ")
    if col in df.columns:
        print(f"\nMean: {df[col].mean()}")
        print(f"Max: {df[col].max()}")
        print(f"Min: {df[col].min()}")
    else:
        print("❌ Column not found!")

def plot_graph(df):
    col = input("Enter column for graph: ")
    if col in df.columns:
        df[col].plot()
        plt.title(f"{col} Graph")
        plt.savefig("output.png")
        print("📊 Graph saved as output.png")
        plt.show()
    else:
        print("❌ Column not found!")

def main():
    file = input("Enter CSV file name (example: sample_data.csv): ")
    df = load_data(file)

    if df is None:
        return

    while True:
        show_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            show_data(df)
        elif choice == "2":
            summary(df)
        elif choice == "3":
            column_analysis(df)
        elif choice == "4":
            plot_graph(df)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class HappinessAnalysis:

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    # 1. Load dataset
    def load_data(self):
        try:
            self.df = pd.read_csv(self.file_path)

            print("\nDataset loaded successfully!")
            print("Total Rows:", self.df.shape[0])
            print("Total Columns:", self.df.shape[1])

            return True

        except FileNotFoundError:
            print("\nError: CSV file not found!")
            print("Keep 2019.csv in the same folder as this Python file.")
            return False

        except Exception as e:
            print("\nError while loading dataset:", e)
            return False

    # 2. Clean dataset
    def clean_data(self):
        if self.df is None:
            print("Please load the dataset first.")
            return

        print("\n========== DATA CLEANING ==========")

        # Remove unwanted spaces from column names
        self.df.columns = self.df.columns.str.strip()

        # Remove unwanted spaces from country names
        self.df["Country or region"] = (
            self.df["Country or region"].astype(str).str.strip()
        )

        # Check duplicate records
        duplicate_count = self.df.duplicated().sum()
        print("Duplicate Records:", duplicate_count)

        if duplicate_count > 0:
            self.df.drop_duplicates(inplace=True)
            print("Duplicate records removed.")

        # Check missing values before cleaning
        print("\nMissing Values Before Cleaning:")
        print(self.df.isnull().sum())

        # Fill missing numerical values with their median
        numeric_columns = self.df.select_dtypes(include=np.number).columns

        for column in numeric_columns:
            self.df[column] = self.df[column].fillna(
                self.df[column].median()
            )

        # Fill missing categorical values with their mode
        categorical_columns = self.df.select_dtypes(
            include="object"
        ).columns

        for column in categorical_columns:
            if self.df[column].isnull().any():
                self.df[column] = self.df[column].fillna(
                    self.df[column].mode()[0]
                )

        print("\nMissing Values After Cleaning:")
        print(self.df.isnull().sum())

        print("\nData cleaning completed successfully!")

    # 3. Dataset overview
    def dataset_overview(self):
        if self.df is None:
            print("Please load the dataset first.")
            return

        print("\n========== DATASET OVERVIEW ==========")

        print("\nFirst Five Records:")
        print(self.df.head())

        print("\nDataset Information:")
        self.df.info()

        print("\nStatistical Summary:")
        print(self.df.describe())

        print("\nTotal Countries:", self.df["Country or region"].nunique())
        print("Average Happiness Score:", round(np.mean(self.df["Score"]), 3))
        print("Highest Happiness Score:", self.df["Score"].max())
        print("Lowest Happiness Score:", self.df["Score"].min())

    # 4. Country ranking analysis
    def country_analysis(self):
        if self.df is None:
            print("Please load the dataset first.")
            return

        print("\n========== COUNTRY RANKING ANALYSIS ==========")

        # Top 10 happiest countries
        top_10 = self.df.nsmallest(10, "Overall rank")

        print("\nTop 10 Happiest Countries:")
        print(
            top_10[["Overall rank", "Country or region", "Score"]]
            .to_string(index=False)
        )

        # Bottom 10 countries
        bottom_10 = self.df.nlargest(10, "Overall rank")

        print("\nBottom 10 Countries:")
        print(
            bottom_10[["Overall rank", "Country or region", "Score"]]
            .to_string(index=False)
        )

        # Country with the highest and lowest score
        highest = self.df.loc[self.df["Score"].idxmax()]
        lowest = self.df.loc[self.df["Score"].idxmin()]

        print("\nHappiest Country:", highest["Country or region"])
        print("Happiness Score:", highest["Score"])

        print("\nLowest Happiness Country:", lowest["Country or region"])
        print("Happiness Score:", lowest["Score"])

    # 5. Correlation analysis
    def correlation_analysis(self):
        if self.df is None:
            print("Please load the dataset first.")
            return

        print("\n========== CORRELATION ANALYSIS ==========")

        # Select only numerical columns
        numeric_df = self.df.select_dtypes(include=np.number)

        # Calculate correlation matrix
        correlation_matrix = numeric_df.corr()

        print("\nCorrelation Matrix:")
        print(correlation_matrix.round(3))

        # Find correlation of each factor with happiness score
        score_correlation = (
            correlation_matrix["Score"]
            .drop(["Score", "Overall rank"], errors="ignore")
            .sort_values(ascending=False)
        )

        print("\nCorrelation of Factors with Happiness Score:")
        print(score_correlation.round(3))

        strongest_factor = score_correlation.idxmax()
        weakest_factor = score_correlation.idxmin()

        print("\nFactor with the Strongest Positive Correlation:")
        print(strongest_factor, ":", round(score_correlation.max(), 3))

        print("\nFactor with the Weakest Correlation:")
        print(weakest_factor, ":", round(score_correlation.min(), 3))

        print(
            "\nNote: Correlation shows the strength and direction of "
            "a relationship. It does not prove causation."
        )

    # 6. Data visualization
    def visualization(self):
        if self.df is None:
            print("Please load the dataset first.")
            return

        print("\n========== DATA VISUALIZATION ==========")

        sns.set_theme(style="whitegrid")

        # Create a 3 x 3 grid for all visualizations
        fig, axs = plt.subplots(3, 3, figsize=(20, 16))
        fig.suptitle(
            "Global Happiness Report Analysis - 2019",
            fontsize=20,
            fontweight="bold"
        )

        # 1. Bar chart - Top 10 happiest countries
        top_10 = self.df.nsmallest(10, "Overall rank").sort_values(
            "Score", ascending=True
        )

        sns.barplot(
            data=top_10,
            x="Score",
            y="Country or region",
            color="steelblue",
            ax=axs[0, 0]
        )
        axs[0, 0].set_title("Top 10 Happiest Countries")
        axs[0, 0].set_xlabel("Happiness Score")
        axs[0, 0].set_ylabel("Country")

        # 2. Bar chart - Bottom 10 countries
        bottom_10 = self.df.nlargest(10, "Overall rank").sort_values(
            "Score", ascending=True
        )

        sns.barplot(
            data=bottom_10,
            x="Score",
            y="Country or region",
            color="salmon",
            ax=axs[0, 1]
        )
        axs[0, 1].set_title("Bottom 10 Countries")
        axs[0, 1].set_xlabel("Happiness Score")
        axs[0, 1].set_ylabel("Country")

        # 3. Scatter plot - GDP per capita vs Happiness score
        sns.regplot(
            data=self.df,
            x="GDP per capita",
            y="Score",
            ax=axs[0, 2],
            scatter_kws={"alpha": 0.7}
        )
        axs[0, 2].set_title("GDP per Capita vs Happiness")
        axs[0, 2].set_xlabel("GDP per Capita")
        axs[0, 2].set_ylabel("Happiness Score")

        # 4. Scatter plot - Social support vs Happiness score
        sns.regplot(
            data=self.df,
            x="Social support",
            y="Score",
            ax=axs[1, 0],
            scatter_kws={"alpha": 0.7}
        )
        axs[1, 0].set_title("Social Support vs Happiness")
        axs[1, 0].set_xlabel("Social Support")
        axs[1, 0].set_ylabel("Happiness Score")

        # 5. Scatter plot - Healthy life expectancy vs Happiness score
        sns.regplot(
            data=self.df,
            x="Healthy life expectancy",
            y="Score",
            ax=axs[1, 1],
            scatter_kws={"alpha": 0.7}
        )
        axs[1, 1].set_title("Life Expectancy vs Happiness")
        axs[1, 1].set_xlabel("Healthy Life Expectancy")
        axs[1, 1].set_ylabel("Happiness Score")

        # 6. Scatter plot - Freedom vs Happiness score
        sns.regplot(
            data=self.df,
            x="Freedom to make life choices",
            y="Score",
            ax=axs[1, 2],
            scatter_kws={"alpha": 0.7}
        )
        axs[1, 2].set_title("Freedom vs Happiness")
        axs[1, 2].set_xlabel("Freedom to Make Life Choices")
        axs[1, 2].set_ylabel("Happiness Score")

        # 7. Scatter plot - Generosity vs Happiness score
        sns.regplot(
            data=self.df,
            x="Generosity",
            y="Score",
            ax=axs[2, 0],
            scatter_kws={"alpha": 0.7}
        )
        axs[2, 0].set_title("Generosity vs Happiness")
        axs[2, 0].set_xlabel("Generosity")
        axs[2, 0].set_ylabel("Happiness Score")

        # 8. Scatter plot - Perceptions of corruption vs Happiness score
        sns.regplot(
            data=self.df,
            x="Perceptions of corruption",
            y="Score",
            ax=axs[2, 1],
            scatter_kws={"alpha": 0.7}
        )
        axs[2, 1].set_title("Perceived Corruption vs Happiness")
        axs[2, 1].set_xlabel("Perceptions of Corruption")
        axs[2, 1].set_ylabel("Happiness Score")

        # 9. Heatmap - Correlation between numerical variables
        correlation_matrix = self.df.select_dtypes(
            include=np.number
        ).drop(columns=["Overall rank"], errors="ignore").corr()

        sns.heatmap(
            correlation_matrix,
            annot=True,
            cmap="coolwarm",
            fmt=".2f",
            linewidths=0.5,
            ax=axs[2, 2]
        )
        axs[2, 2].set_title("Correlation Heatmap")

        plt.tight_layout(rect=[0, 0, 1, 0.96])

        # Save the complete dashboard
        plt.savefig("happiness_analysis.png", dpi=300, bbox_inches="tight")
        print("\nVisualization saved as happiness_analysis.png")

        plt.show()

    # 7. Complete project report
    def generate_report(self):
        if self.df is None:
            print("Please load the dataset first.")
            return

        print("\n========== GLOBAL HAPPINESS REPORT ==========")

        average_score = self.df["Score"].mean()
        highest = self.df.loc[self.df["Score"].idxmax()]
        lowest = self.df.loc[self.df["Score"].idxmin()]

        correlations = (
            self.df.select_dtypes(include=np.number)
            .corr()["Score"]
            .drop(["Score", "Overall rank"], errors="ignore")
            .sort_values(ascending=False)
        )

        print("Total Countries Analyzed:", len(self.df))
        print("Average Happiness Score:", round(average_score, 3))

        print(
            "\nHappiest Country:",
            highest["Country or region"],
            "- Score:",
            highest["Score"]
        )

        print(
            "Lowest Happiness Country:",
            lowest["Country or region"],
            "- Score:",
            lowest["Score"]
        )

        print("\nFactors Ranked by Correlation with Happiness:")
        print(correlations.round(3))

        print(
            "\nInterpretation: In this dataset, the factors with higher "
            "positive correlations tend to increase alongside happiness "
            "scores. This is an association, not proof of cause and effect."
        )


# ================= MAIN PROGRAM =================

print(" GLOBAL HAPPINESS REPORT ANALYSIS ".center(60, "="))

# Keep 2019.csv in the same folder as this Python file.
store = HappinessAnalysis("2019.csv")

if store.load_data():

    store.clean_data()

    while True:

        print("\n")
        print(" MAIN MENU ".center(50, "="))
        print("1. Dataset Overview")
        print("2. Country Ranking Analysis")
        print("3. Correlation Analysis")
        print("4. Data Visualization")
        print("5. Generate Complete Report")
        print("6. Run Complete Analysis")
        print("0. Exit")

        try:
            choice = int(input("\nEnter Your Choice: "))

            if choice == 1:
                store.dataset_overview()

            elif choice == 2:
                store.country_analysis()

            elif choice == 3:
                store.correlation_analysis()

            elif choice == 4:
                store.visualization()

            elif choice == 5:
                store.generate_report()

            elif choice == 6:
                store.dataset_overview()
                store.country_analysis()
                store.correlation_analysis()
                store.generate_report()
                store.visualization()

            elif choice == 0:
                print("\nThank You for Using the Project!")
                break

            else:
                print("\nInvalid Choice! Please Enter a Valid Option.")

        except ValueError:
            print("\nPlease Enter a Numeric Choice.")
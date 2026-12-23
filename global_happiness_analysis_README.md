# Global Happiness Report Analysis (2019)

## Description
This project analyzes the World Happiness Report 2019 dataset to understand the factors that contribute to happiness in different countries.

It explores the relationship between happiness scores and variables such as GDP per capita, social support, healthy life expectancy, freedom, generosity, and perceptions of corruption.

## Dataset
- Dataset: World Happiness Report 2019
- File: `2019.csv`
- Total Records: 156 countries
- Total Columns: 9

## Libraries Used
- Pandas – Data cleaning and data manipulation
- NumPy – Numerical operations
- Matplotlib – Data visualization
- Seaborn – Statistical visualization

## Project Features
1. Load and clean the dataset.
2. Display dataset information and statistical summary.
3. Analyze the top 10 happiest countries.
4. Analyze the bottom 10 countries.
5. Calculate correlations between happiness scores and other factors.
6. Visualize relationships using scatter plots.
7. Generate a correlation heatmap.
8. Generate a complete happiness analysis report.

## Visualizations
- Top 10 Happiest Countries (Bar Chart)
- Bottom 10 Countries (Bar Chart)
- GDP per Capita vs Happiness (Scatter Plot)
- Social Support vs Happiness (Scatter Plot)
- Healthy Life Expectancy vs Happiness (Scatter Plot)
- Freedom vs Happiness (Scatter Plot)
- Generosity vs Happiness (Scatter Plot)
- Perceptions of Corruption vs Happiness (Scatter Plot)
- Correlation Heatmap

## How to Run

1. Clone the repository or download the project files.
2. Keep `2019.csv` and the Python file in the same folder.
3. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

4. Run the Python file:

```bash
python global_happiness_analysis.py
```

5. Select an option from the main menu.

## Output
The project displays analytical results and generates a visualization dashboard saved as:

`happiness_analysis.png`

## Note
This project uses only 2019 data. It focuses on comparing countries and analyzing relationships between happiness scores and different factors.

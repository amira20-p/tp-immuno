import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import seaborn as sns
from dash import Dash, dcc, html
# 1. Create a dataset
data = {
    "Patient": ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10"],
    "Age": [22, 35, 28, 42, 31, 25, 50, 39, 33, 46],
    "IgG": [12.5, 14.2, 11.8, 16.1, 13.7, 12.9, 17.3, 15.0, 14.5, 16.8],
    "IgM": [1.4, 2.1, 1.7, 2.3, 1.8, 2.0, 2.4, None, 1.6, 2.2],
}

df = pd.DataFrame(data)

# 2. Display the dataset
print(df)
import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import seaborn as sns
from dash import Dash, dcc, html



# 3. Save the dataset in CSV
df.to_csv("immunologie.csv", index=False)

# 4. Read the CSV file
df = pd.read_csv("immunologie.csv")

# 5. Display first five and last five rows
print(df.head())
print(df.tail())

# 6. Display dataset information
print(df.info())

# 7. Calculate descriptive statistics
print(df.describe())

# 8. Extract the IgM column
print(df["IgM"])

# 9. Extract patients with IgM > 1.9
result = df[df["IgM"] > 1.9]
print(result)

# 10. Detect missing values
print(df.isnull())

# 11. Remove rows with missing values
df_clean = df.dropna()
print(df_clean)

# 12. Replace missing values with the mean of IgM
df["IgM"] = df["IgM"].fillna(df["IgM"].mean())
print(df)

# 13. Calculate correlation
correlation = df[["Age", "IgG", "IgM"]].corr()
print(correlation)

# 14. Create correlation heatmap
sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# 15. Create an interactive plot using Plotly
fig = px.scatter(
    df,
    x="Age",
    y="IgM",
    title="Age and IgM Concentration",
    hover_data=["Patient"],
)
fig.show()

# 16. Create an interactive dashboard using Dash
app = Dash(name)

app.layout = html.Div([
    html.H1("Immunological Data Analysis"),
    html.P("Analysis of IgM concentration"),
    dcc.Graph(figure=fig),
])

if name == "main":
  app.run(debug=True)
  
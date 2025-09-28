# ================================
# Pandas Notes 4: Creating plots in pandas 
# ================================

import pandas as pd
import matplotlib.pyplot as plt

# Artist dataset
artist = pd.DataFrame({
    "Name": ["Beyoncé Knowles", "Rihanna Fenty", "Teyana Taylor"],
    "Age": [41, 35, 33],
    "Albums": [7, 9, 3],
    "Awards": [28, 9, 5]
})

# -----------------------------
# 1. Quick visual check of the data
# -----------------------------
artist.plot(x="Name", y=["Age", "Albums", "Awards"], kind="line")
plt.title("Line Plot of Artist Data")
plt.show()
# Creates a line plot with Name on x-axis, and Age, Albums, Awards as lines.

# -----------------------------
# 2. Plot only a single column
# -----------------------------
artist["Awards"].plot(kind="bar", x=artist["Name"])
plt.title("Number of Awards per Artist")
plt.xlabel("Artist")
plt.ylabel("Awards")
plt.show()
# Bar chart of awards for each artist.

# -----------------------------
# 3. Compare two values (scatter plot)
# -----------------------------
artist.plot.scatter(x="Albums", y="Awards", alpha=0.5)
plt.title("Albums vs Awards")
plt.show()
# Scatter plot comparing number of albums to awards.

# -----------------------------
# 4. Boxplot of numerical data
# -----------------------------
artist.plot.box()
plt.title("Boxplot of Age, Albums, and Awards")
plt.show()
# Shows a boxplot for each numeric column.

# -----------------------------
# 5. Separate subplots for each column
# -----------------------------
axs = artist.plot.area(
    x="Name",
    subplots=True,
    figsize=(10, 6)
)
plt.suptitle("Area Plots for Each Artist Attribute")
plt.show()
# Area plots of Age, Albums, and Awards shown as separate subplots.

# -----------------------------
# 6. Customize with Matplotlib
# -----------------------------
fig, ax = plt.subplots(figsize=(8, 4))
artist.plot(x="Name", y="Albums", kind="bar", ax=ax, color="purple")
ax.set_ylabel("Number of Albums")
ax.set_title("Albums Released by Each Artist")
fig.savefig("artist_albums.png")
plt.show()
# Customized bar plot of Albums, saved as "artist_albums.png".


✅ Key points 
# - Use .plot() on DataFrame or Series
# - kind="line", "bar", "scatter", "box", etc. change the plot type
# - subplots=True makes separate graphs for each column
# - pandas plots return Matplotlib objects, so you can customize with plt
# - fig.savefig() saves the plot to a file


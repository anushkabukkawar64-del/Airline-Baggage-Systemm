import pandas as pd  
import matplotlib.pyplot as plt

data = pd.read_csv("baggage.csv")

# Pie chart for baggage status
status_counts = data["status"].value_counts()
plt.figure()
status_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Baggage Status Distribution")
plt.ylabel("")
plt.show()

# Bar chart for baggage weight
plt.figure()
plt.bar(data["tag_id"], data["weight"])
plt.title("Baggage Weight per Tag")
plt.xlabel("Baggage Tag")
plt.ylabel("Weight (kg)")
plt.show()

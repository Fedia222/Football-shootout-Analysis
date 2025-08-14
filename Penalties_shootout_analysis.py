import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import norm
import datetime as dtime
import time


#Let's first analyse "total stats": Number of games, more right or left foot shooters, etc.

WCS = pd.read_csv("WCS.csv")

print("the number of games is: ", max(WCS["Game_id"]))

right_foot = (WCS["Foot"] == "R").sum()
left_foot = (WCS["Foot"] == "L").sum()  


print("Right foot shooters: ", right_foot, "Left foot shooters: ", left_foot)
print("the total number of penalties is: ", right_foot + left_foot)

#so no lets loog at the repartiion of penalites in the cage:


edges = np.arange(0.5, 10.5, 1)
plt.figure(figsize=(10, 6))
plt.hist(WCS["Zone"], bins=edges, edgecolor='black', alpha=0.7)



plt.xticks(np.arange(1, 10))
plt.xlabel('Zone')
plt.ylabel('Number of Penalties')
plt.title('Distribution of Penalties by Zone')
plt.show()

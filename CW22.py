import pandas as pd

mydata = {"cars": ["BMW", "Audi", "Highlander"], "Price": [75000, 72000, 55000]}

mydf = pd.DataFrame(mydata)

print(mydf.head(3))


import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data.csv")
'''
#df.head(15)
#df.loc[[2,15]]
#df.dropna()
#df.fillna(120, inplace=True)
x = df['Calories'].mean
df.fillna({"Calories":x}, inplace=True)
#---------------------------------------
x_duration_mean = df['Duration'].mean
df.fillna({"Duration":x_duration_mean}, inplace=True)
#---------------------------------------
x_pulse_mean = df['Pulse'].mean
df.fillna({"Pulse":x_pulse_mean}, inplace=True)


myPulse = df['Pulse']
myCalories = df['Calories']

plt.plot(myPulse)
plt.plot(myCalories)
plt.show()
df.head(100)
'''





















'''
import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("grades.csv", delimiter=",", skiprows=1, dtype=str)

courses = data[:, 0]
grades = data[:, 1]. astype(float)

plt.scatter(courses, grades)
plt.show()
'''
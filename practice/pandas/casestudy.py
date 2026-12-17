import numpy as np
import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt

car_crashes=sns.load_dataset('car_crashes')
print(car_crashes)


total_crashes_np=car_crashes['total'].to_numpy()
print("number array - total crashes :\n",total_crashes_np)


total_crashes_by_acholhol=car_crashes['alcohol'].to_numpy()
print("number array - total crashes :\n",total_crashes_by_acholhol)

miss_not_distraction=car_crashes['not_distracted'].mean()
car_crashes['not_distracted']=car_crashes['not_distracted'].fillna(miss_not_distraction)
print('\n median is not distracted:',miss_not_distraction)
print("\n filling not distraction missing values:\n",car_crashes['not_distracted'])


medain_speeding=car_crashes['speeding']>car_crashes['speeding'].mean()
print("\n rows where sppending is higher than median :\n",medain_speeding)
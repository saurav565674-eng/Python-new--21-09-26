import numpy as np
import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt

tips=sns.load_dataset('tips')

total_bill_np=tips['total_bill'].to_numpy()
tip_np=tips['tip'].to_numpy()

print("Numpy Array - total_bill :\n",total_bill_np[:10])
print("Numpy Araay - tip: \n",tip_np[:10])

miss_total_bill=tips['total_bill'].isna().sum()
miss_tip=tips['tip'].isna().sum()

print("missing total_bill values : \n",miss_total_bill)
print("missing tip values :\n",miss_tip)

median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)

print("\nmedain tip: \n",median_tip)
print("\nmissing tip values after filling:\n ",tips['tip'].isna().sum())

tips['tip_percent']=(tips['tip']/tips['total_bill'])*100
tips['tip_rank']=tips['tip_percent'].rank(ascending=False)

print("\n top 5 ranked customer by tip percentage")
print(tips[['total_bill','tip','tip_percent','tip_rank']].head(4))

plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'],tips['tip'])
plt.xlabel('Toatl Bill ($)')
plt.ylabel('Tip ($)')
plt.title('scatter plot : total bill vs tip')
plt.grid(True)
plt.show()

#create numpy array of total crashes from dataset.

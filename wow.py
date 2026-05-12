import pandas as pd
import matplotlib.pyplot as plt

countries_df = pd.read_csv('Countries Data.csv')

c_52 = countries_df.loc[countries_df['year'] == 1952]
c_07 = countries_df.loc[countries_df['year'] == 2007]
c_merge = c_52.merge(c_07, on='country')
c_merge = c_merge.drop(['year_x', 'year_y'], axis=1)
c_merge['population_growth'] = c_merge['population_y'] - c_merge['population_x']
c_merge= c_merge.sort_values('population_growth', ascending=False).head(10)

names = c_merge['country']
pop_grow = c_merge['population_growth'] / 10**6

plt.figure(figsize=(15,9))
plt.bar(names, pop_grow, width=0.6)

plt.xlabel('country')
plt.ylabel('Population Growth(millions)')
plt.title("Top 10 countries with the biggest Population Growth(1952-2007)")

for x,y in zip(names, pop_grow):
    label = "{:.2f}M".format(y)
    plt.annotate(label, (x, y), textcoords = "offset points", xytext=(0,10), ha='center')

plt.show()
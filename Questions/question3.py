""" Question 3: What can the relationships of the distribution of the board 
game "weights" from different decades tell us?

Expected Answer: We believe that the relationships of the normal distributions 
of the weights of board games through certain periods of time would shift to being 
"easier" from the start as more board games are being developed, then start 
spreading out to different complexity levels as the board game space gets more 
diverse over time (and is suitable for harder and more complex games) """

import pandas as pd
import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt
import platform

#create a file path to the csv file
file_path = '../boardgames1.csv'
#read the file path as a pandas data frame
data_df = pd.read_csv(file_path)

#separate the weights by their decade/time period using conditionals and pd.loc. 
#the decade/time period is shown as the two numbers in the ".between(x,y)" condition
bc_weights = data_df.loc[data_df['yearpublished']<=0,'avgweight']
firsts_weights = data_df.loc[data_df['yearpublished'].between(1,1500),'avgweight']
seconds_weights = data_df.loc[data_df['yearpublished'].between(1501,1899),'avgweight']
nineteenhundo_weights = data_df.loc[data_df['yearpublished'].between(1900,1909),'avgweight']
nineteentens_weights = data_df.loc[data_df['yearpublished'].between(1910,1919),'avgweight']
twenties_weights = data_df.loc[data_df['yearpublished'].between(1920,1929),'avgweight']
thirties_weights = data_df.loc[data_df['yearpublished'].between(1930,1939),'avgweight']
fourties_weights = data_df.loc[data_df['yearpublished'].between(1940,1949),'avgweight']
fifties_weights = data_df.loc[data_df['yearpublished'].between(1950,1959),'avgweight']
sixties_weights = data_df.loc[data_df['yearpublished'].between(1960,1969),'avgweight']
seventies_weights = data_df.loc[data_df['yearpublished'].between(1970,1979),'avgweight']
eighties_weights = data_df.loc[data_df['yearpublished'].between(1980,1989),'avgweight']
nineties_weights = data_df.loc[data_df['yearpublished'].between(1990,1999),'avgweight']
twothousands_weights = data_df.loc[data_df['yearpublished'].between(2000,2009),'avgweight']
twentytens_weights = data_df.loc[data_df['yearpublished'].between(2010,2019),'avgweight']
twentytwenties_weights = data_df.loc[data_df['yearpublished']>2020,'avgweight']

#find the mean and std of all weights
weight_u = data_df['avgweight'].mean()
weight_std = data_df['avgweight'].std()
#apply a normal fit to all weights and make a probability density function using 
#the linspace, mean of all weights, and std of all weights and make the normal dist
#the x-axis and the pdf the y-axis
x_all = np.linspace(data_df['avgweight'].min(), data_df['avgweight'].max(), 100000)
y_all = norm.pdf(x_all, loc = weight_u, scale = weight_std)
#do this for all of the different decade/time periods using their respective linspace,
#mean, and std
x1 = np.linspace(bc_weights.min(), bc_weights.max(), 100000)
bc_pdf1 = norm.pdf(x1, loc = bc_weights.mean(), scale = bc_weights.std())
y1 = bc_pdf1

x2 = np.linspace(firsts_weights.min(), firsts_weights.max(), 100000)
bc_pdf2 = norm.pdf(x2, loc = firsts_weights.mean(), scale = firsts_weights.std())
y2 = bc_pdf2

x3 = np.linspace(seconds_weights.min(), seconds_weights.max(), 100000)
bc_pdf3 = norm.pdf(x3, loc = seconds_weights.mean(), scale = seconds_weights.std())
y3 = bc_pdf3

x4 = np.linspace(nineteenhundo_weights.min(), nineteenhundo_weights.max(), 100000)
bc_pdf4 = norm.pdf(x4, loc = nineteenhundo_weights.mean(), scale = nineteenhundo_weights.std())
y4 = bc_pdf4

x5 = np.linspace(nineteentens_weights.min(), nineteentens_weights.max(), 100000)
bc_pdf5 = norm.pdf(x5, loc = nineteentens_weights.mean(), scale = nineteentens_weights.std())
y5 = bc_pdf5

x6 = np.linspace(twenties_weights.min(), twenties_weights.max(), 100000)
bc_pdf6 = norm.pdf(x6, loc = twenties_weights.mean(), scale = twenties_weights.std())
y6 = bc_pdf6

x7 = np.linspace(thirties_weights.min(), thirties_weights.max(), 100000)
bc_pdf7 = norm.pdf(x7, loc = thirties_weights.mean(), scale = thirties_weights.std())
y7 = bc_pdf7

x8 = np.linspace(fourties_weights.min(), fourties_weights.max(), 100000)
bc_pdf8 = norm.pdf(x8, loc = fourties_weights.mean(), scale = fourties_weights.std())
y8 = bc_pdf8

x9 = np.linspace(fifties_weights.min(), fifties_weights.max(), 100000)
bc_pdf9 = norm.pdf(x9, loc = fifties_weights.mean(), scale = fifties_weights.std())
y9 = bc_pdf9

x10 = np.linspace(sixties_weights.min(), sixties_weights.max(), 100000)
bc_pdf10 = norm.pdf(x10, loc = sixties_weights.mean(), scale = sixties_weights.std())
y10 = bc_pdf10

x11 = np.linspace(seventies_weights.min(), seventies_weights.max(), 100000)
bc_pdf11 = norm.pdf(x11, loc = seventies_weights.mean(), scale = seventies_weights.std())
y11 = bc_pdf11

x12 = np.linspace(eighties_weights.min(), eighties_weights.max(), 100000)
bc_pdf12 = norm.pdf(x12, loc = eighties_weights.mean(), scale = eighties_weights.std())
y12 = bc_pdf12

x13 = np.linspace(nineties_weights.min(), nineties_weights.max(), 100000)
bc_pdf13 = norm.pdf(x13, loc = nineties_weights.mean(), scale = nineties_weights.std())
y13 = bc_pdf13

x14 = np.linspace(twothousands_weights.min(), twothousands_weights.max(), 100000)
bc_pdf14 = norm.pdf(x14, loc = twothousands_weights.mean(), scale = twothousands_weights.std())
y14 = bc_pdf14

x15 = np.linspace(twentytens_weights.min(), twentytens_weights.max(), 100000)
bc_pdf15 = norm.pdf(x15, loc = twentytens_weights.mean(), scale = twentytens_weights.std())
y15 = bc_pdf15

x16 = np.linspace(twentytwenties_weights.min(), twentytwenties_weights.max(), 100000)
bc_pdf16 = norm.pdf(x16, loc = twentytwenties_weights.mean(), scale = twentytwenties_weights.std())
y16 = bc_pdf16

#make separate plots for each group of decades as to not overload on one singular plot 
#first group of weights are the b.c. games and both time periods before the 1900s
plt.plot(x1, y1, label= 'B.C. Weights')
plt.plot(x2, y2, label = '1-1500 Weights')
plt.plot(x3, y3, label = '1501-1899 Weights')
#label each axis
plt.xlabel('Weights')
plt.xlim(right=5)
plt.ylabel('Probability Density')
#make a clear title to differentiate it from the rest
plt.title('Early Board Games')
#make a lengend for the plot
plt.legend()
#show the plot
plt.show()

#repeat for each group of decades(early 1900s,late 1900s, early 2000s)
plt.plot(x4, y4, label = "1900s")
plt.plot(x5, y5, label = "1910s")
plt.plot(x6, y6, label = "1920s")
plt.plot(x7, y7, label = "1930s")
plt.plot(x8, y8, label = "1940s")
plt.xlabel('Weights')
plt.xlim(right=5)
plt.ylabel('Probability Density')
plt.title('Early 1900s')
plt.legend()
plt.show()


plt.plot(x9, y9, label = "1950s")
plt.plot(x10, y10, label = "1960s")
plt.plot(x11, y11, label = "1970s")
plt.plot(x12, y12, label = "1980s")
plt.plot(x13, y13, label = "1990s")
plt.xlabel('Weights')
plt.ylabel('Probability Density')
plt.title('Late 1900s')
plt.legend()
plt.show()


plt.plot(x14, y14, label = "2000s")
plt.plot(x15, y15, label = "2010s")
plt.plot(x16, y16, label = "2020s")
plt.xlabel('Weights')
plt.ylabel('Probability Density')
plt.title('Early 2000s')
plt.legend()
plt.show()


#make one more plot to show all of weights
plt.plot(x_all, y_all, label = 'All Weights')

plt.title('Fitted Normal Distribution for All Board Game Weights')
plt.xlabel('Weights')
plt.ylabel('Probability Density')
plt.legend()
plt.show()
print("All stats (mean, std)")
print("B.C. stats:\n",bc_weights.mean(),bc_weights.std())

print("1-1500 Stats:\n",firsts_weights.mean(),firsts_weights.std())
print("1501-1899 Stats:\n",seconds_weights.mean(),seconds_weights.std())
print("1900s Stats:\n",nineteenhundo_weights.mean(),nineteenhundo_weights.std())
print("1910s Stats:\n",nineteentens_weights.mean(),nineteentens_weights.std())
print("1920s Stats:\n",twenties_weights.mean(),twenties_weights.std())
print("1930s Stats:\n",thirties_weights.mean(),thirties_weights.std())
print("1940s Stats:\n",fourties_weights.mean(),fourties_weights.std())
print("1950s Stats:\n",fifties_weights.mean(),fifties_weights.std())
print("1960s Stats:\n",sixties_weights.mean(),sixties_weights.std())
print("1970s Stats:\n",seventies_weights.mean(),seventies_weights.std())
print("1980s Stats:\n",eighties_weights.mean(),eighties_weights.std())
print("1990s Stats:\n",nineties_weights.mean(),nineties_weights.std())
print("2000s Stats:\n",twothousands_weights.mean(),twothousands_weights.std())
print("2010s Stats:\n",twentytens_weights.mean(),twentytens_weights.std())
print("2020s Stats:\n",twentytwenties_weights.mean(),twentytwenties_weights.std())
print("All Weights Stats:\n",data_df['avgweight'].mean(),data_df['avgweight'].std())


weight_list = []
unique_years = sorted(data_df['yearpublished'].unique())

for i in range(0,len(unique_years)):
    alvin = data_df[data_df['yearpublished']==unique_years[i]]
    simon = alvin['avgweight']
    theodore = simon.mean()
    weight_list.append(theodore)
x01 = unique_years
y01 = weight_list
plt.scatter(x01, y01, s=5)
plt.xlabel('Year Published')
plt.xlim(right=1)
plt.ylabel('Weights')
plt.title('B.C. Board Games')
plt.show()


x02 = unique_years
y02 = weight_list
plt.scatter(x02, y02, s=5)
plt.xlabel('Year Published')
plt.xlim(left=0,right=1901)
plt.ylabel('Weights')
plt.title('Early Board Games')
plt.show()


x03 = unique_years
y03 = weight_list
plt.scatter(x03, y03, s=5)
plt.xlabel('Year Published')
plt.xlim(left=1899,right=1950)
plt.ylabel('Weights')
plt.title('Early 1900s')
plt.show()



x04 = unique_years
y04 = weight_list
plt.scatter(x04, y04, s=5)
plt.xlabel('Year Published')
plt.xlim(left=1950, right = 2000)
plt.ylabel('Weights')
plt.title('Late 1900s')
plt.show()


x05 = unique_years
y05 = weight_list
plt.scatter(x05, y05, s=5)
plt.xlabel('Year Published')
plt.xlim(left=2000, right = 2024)
plt.ylabel('Weights')
plt.title('Early 2000s')
plt.show()

trend =np.polyfit(unique_years, weight_list, 1)
tline = np.poly1d(trend)
plt.plot(unique_years,tline(unique_years),c='red',label='Trendline')
x06 = unique_years
y06 = weight_list
plt.scatter(x06, y06, s=2)
plt.xlabel('Year Published')
plt.ylabel('Weights')
plt.title('All Weights')
plt.legend()
plt.show()
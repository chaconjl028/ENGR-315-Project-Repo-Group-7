#Question 1: How have board games over time been suitable for families?

#To answer this quesiton, we wil assign the best metrics for a family board game. We will explore the following aspects of board games throughout the years:
# 1) Player count, 2) estimated play time, 3) player age rating, 4) board game "weight", and 5) average user rating

#We will asign a value or range of values that would best fit a family setting for each of these criteria. This is so we can
#compare the board games to how suitable they are to families. 

#For Player count: 
#Having a value between 3-5 is most likely best for the average nuclear family of 2 parents with their kids. Let's say that the
#best number for this would be 4 players and anything else could eihter be ignored or not weighted as much.

#For Estimated playtime:
#Having this be a range from 20-60 minutes is most likely best for families as they would prefer a reasonable time to finish the game.
#Anything past this range would most likely be weighted less in the code later. 

#For Player age rating:
#Having this be 10+ is most likely the best for families since they would want a game that is outright stated that their children should
#be able to play and not lean too much towards a "kids game" 

#For Board game weight:
#Since the range for this criteria is from 1-5, and the best games offer some sort of challenge, the best number for this would 
#most likely be either 2 or 2.5 since that is in the middle and would be not too difficult or too easy.

#For Average user rating:
#Having this number be somewhere higher up on the rating scale (thats out of 10) should represent the replayability and engagement
#of the game. That being said, a good number for this criteria could be between 7-8. 


#Lets import all the important python packages we need:
import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from scipy.stats import norm, chisquare, ttest_rel

#Lets set up the dataset to be easily read later
path = '../dataset/boardgames1.csv' #this is the relative path for the dataset (assuming we are starting on the questions folder)
data = pd.read_csv(path) #this will turn the board game dataset into a DataFrame thanks to Pandas

#The dataframe should only have the criteria we need for determining if a board game is suitable for families
family_data = data[['yearpublished', 'minplayers', 'maxplayers', 'minplaytime', 'maxplaytime', 'minage', 'average', 'avgweight']]

#Lets add a "family score" that tells us if a game is more or less suitable for families based on the criteria stated earlier. This is like a rubric, kinda
def family_values(row):
    fam_value=0
    #first criteria: player count (3 points max)
    if row['minplayers'] == 3 or row['minplayers']==4 and row['maxplayers']==5 or row['minplayers']==4:
        fam_value = fam_value + 3 #add 3 if the player count is between 3-5, the optimal family player count
    elif row['minplayers'] <3 and row['maxplayers']>5:
        fam_value=fam_value+1 #add 1 if the board game "can" play 4 poeple, may not even be recomended but can still work
    else:
        fam_value=fam_value #nothing happens if all else fails. The game might be only for 1-2 players or from 5 beyond

    #second criteria: playtime (3 points max)
    if row['minplaytime']==20 and row['maxplaytime']==60:
        fam_value=fam_value+3  #add 3 if the playtime is in the golden zone between 20-60 minutes
    elif row['minplaytime'] == 20 or row['maxplaytime'] == 60:
        fam_value=fam_value+2 #add 2 if it has at least 1 of the correct min or max playtimes.
    elif row['minplaytime'] <20 and row['maxplaytime']>60:
        fam_value=fam_value+1 #add 1 if the range of playtimes has the playtime we are looking for. 
    else:
        fam_value=fam_value #nothing happens here. playtime might be too high or too low to count for points
   
    #third criteria: player age rating (3 points max)
    if row['minage'] == 10:
        fam_value=fam_value+3 #add 3 if the age rating is exactly 10. 
    elif row['minage'] >8 and row['minage']<12 and not row['minage']==10 :
        fam_value=fam_value+1 #add 1 if the age rating is around 10 (but not exactly 10)
    else:
        fam_value=fam_value #noting happens if the age rating is not even close to 10

    #fourth criteria: board game weight (3 points max)
    if row['avgweight']>=2 and row['avgweight']<= 2.5:
        fam_value=fam_value+3 #add 3 if the weight score is between 2 and 2.5

    elif row['avgweight'] <2:
        fam_value=fam_value+1 #add 1 if the weight score is less than 2
    else:
        fam_value=fam_value #nothing happens if the weight score is too hard for the kids
        
    #fifth criteria: average user rating (3 points max)
    if row['average'] >=7.5:
        fam_value = fam_value+3 #add 3 if the board game has great user score ratings

    elif row['average']>=7 and row['average'] <7.5:
        fam_value = fam_value +1 #add 1 if the ratings are average but not great

    else:
        fam_value=fam_value #nothing happens if the score is not good
    return fam_value #max value is 15
family_data['familyscore'] = family_data.apply(lambda row: family_values(row), axis=1) #this adds onto the dataframe a column called familyscore 



def multifamily(row):
    fam_value=0
    #this is another function that will do a multivariable equation with its inputs and weights to determine the family values score in the end. 
    #the number of weight must equal the nummber of columns/inputs we used earlier. This is a bit different than the example in class. Instead
    #of applying a weight to a number, the input will be a small equation using that input to determine the family value for that column.
    #the max score for each input has changed to be 10 for each category. The input will be put in this short abs equation, which the operators inside the abs determine the best value
    bx1= -3*abs(row['minplayers']-3)+5 #Here, 3 is the best value
    bx2= -3*abs(row['maxplayers']-5)+5 #for this one, 5 is. I've also halved the max value in order to 
    bx3= -(1/10)*abs(row['minplaytime']-20) +5 #for this one and the next, I have changed the beginging coeficient to match the differences in the playtimes
    bx4= -(1/10)*abs(row['maxplaytime'] -60) +5 #The playtimes are different as everyone like to write it down in terms of tens of minutes (e.g. 30, 40, 50 minutes)
    bx5= -2*abs(row['minage']-10) +10 #this one has a magnitude of -2 since age deals with higher numbers than the other categories
    
    x=row['avgweight']
    bx6= np.piecewise(x, [x<2, 2>=x>=2.5,x>2.5], [5*x, 10,-5*x+22.5]) #this is a piecewise function so that values between 2 and 2.5 return a perfect score and everything else decreases it
    
    y=row['average']
    bx7= np.piecewise(y, [y<7.5, y>=7.5], [3*x-12.5,10]) #this is a simpler piecewise function that returns a perfect score on 7.5 or higher and decreases it on anything else

    fam_value = bx1+bx2+bx3+bx4+bx5+bx6+bx7 #heres the multivariable equation, which will determine the new multifamily score for all the board games
    
    return fam_value #max value is 50

family_data['Multifamilyscore'] = family_data.apply(lambda row: multifamily(row), axis=1) #this adds the new multifamily score to the dataframe

#lets make a loop that gets the average of the family scores for each unique year. This includes both familyscore and multifamilyscore
uniqueyears_array= sorted(family_data['yearpublished'].unique())

 
gamex= []
multigamex= [] #make empty lists to append the average values later


for i in range(0,len(uniqueyears_array)): #this is a loop that takes the average family scores for each unique year and appends it to the empty lists
    year= family_data[family_data['yearpublished']==uniqueyears_array[i]]
    gamescore= year['familyscore']
    multigamescore=year['Multifamilyscore']
    game =gamescore.mean()
    multigame = multigamescore.mean()
    gamex.append(game)
    multigamex.append(multigame)



#here are the plots for the different methods used to determine family scores. Also, another graph shows the scores from 1800-2022, which ignores all the very old board games and makes it look more organized
plt.plot(uniqueyears_array, gamex)
plt.xlabel('Year Published')
plt.ylabel('Average of Familyscore')
plt.title('Family scores throughout the years using Rubric method')
plt.show()
plt.plot(uniqueyears_array, gamex)
plt.xlabel('Year Published')
plt.ylabel('Average of Familyscore')
plt.title('Family scores throughout the years using Rubric method (1800-2022)')
plt.xlim(1800,2022)
plt.show()

plt.plot(uniqueyears_array, multigamex)
plt.xlabel('Year Published')
plt.ylabel('Average of MultiFamilyscore')
plt.title('Family scores throughout the years using Multivariable method')
plt.show()
plt.plot(uniqueyears_array, multigamex)
plt.xlabel('Year Published')
plt.ylabel('Average of MultiFamilyscore')
plt.title('Family scores throughout the years using Multivariable method (1800-2022)')
plt.xlim(1800,2022)
plt.show()

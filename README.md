# Project Title: **More Than Just Monopoly: Analyzing Data from All Sorts of Game Nights**
### Team Name: *The Monty Pythons*
#### Contributors: Jhoel Chacon-Perez, Mathias Chacon-Perez, Jacob Mitchell

## Objectives and Motivations
The dataset [1] used in this project is composed of 20,000 board games scraped from the Board Game Geek website [2]. This dataset comes with 52 columns of information about the 20,000 board games. Notable columns include (but are not limited to):

- name - name of the game 
- sortindex - rank of the game on bbg.com
- minage - minimum age requirement per the publishers
- average - user average rating from 1-10

Throughout this project, we will ask questions about the dataset and try to explain and analyze our findings. The questions we will ask are below (with an expected answer):
> Question 1: How have board games over time been suitable for families?
><p> Expected Answer: There are too many variables to check the suitability for families over time, so we will have to give our best guess. Our best guess is that there is not a singular simple answer to this question. It seems very likely that some board games have been "suitable for families only" for the last decades while some publishers and designers like to put their own spin on the genre. Our guess is that there could be 2 groups of games, one being less suitable and one being more suitable, that the data converges to. Since the family genre is so big, the majority will most likely lean towards suitable.


> Question 2: How consistent is the distribution of the game rankings when considering the game's average user rating? 
><p> Expected answer: We believe that the distributions won't be much different from an even distribution. We are looking to see if the distribution of the rankings of the board games is even and how different the rankings are from an even distribution; whether ratings are greater than, less than, or equal to the "expected" ratings of an even distribution. 


> Question 3: What can the relationships of the distributions of the board game "weights" from different decades tell us? 
><p> Expected Answer: We believe that the relationships of the normal distributions of the weights of board games through certain periods of time would shift to being "easier" from the start as more board games are being developed, then start spreading out to different complexity levels as the board game space gets more diverse over time (and is suitable for harder and more complex games)

From asking these questions, we benefit from the knowledge that our analysis can give us. For example, by answering question 1, we would learn the trend of the board gaming space and whether or not it goes in a predicted direction. Finding this could tell us possible trends for the future of board games. Answering question 2 could help us see the consistency of the BGG website and its rankings of the board games. We could see how different the rankings are from the user ratings of the board games on the website. By answering question 3, we would get a relationship from the complexities of the early board game space and compare it to the modern board gaming era. We could explain/infer what is happening based on the changes in the normal distributions of the complexities for each decade of board games. Just looking at the dataset tells us nothing compared to analyzing it for useful information.   


## Implementation Details
For this section, we will explain the methods used to answer the question posted earlier and the metrics we are using to pair with the answers. 

For question 1, we will find out the best metrics for a family board game. For now, we will look at the player count, age rating, "weight" of the board game, playtime, and, of course, the year the board game was published to see the trends over time for the multiple variables. We will examine which games fit our "family" criteria (e.g., 4 players, not too complex, 30-60 minutes, ages 8+, etc.) and see what board games fit it over time. We could make a weighted scale for "family" suitability, assign the different criteria with those weights, and find which games fit it or are close to it to see if the board game space converges on being more suitable for families or diverges into other genres. 

For question 2, we will figure out how different the two distributions are; we can use a chi-squared goodness-of-fit test to see if the ratings distribution over the rankings of the board games is a good fit with our sample of an even distribution of ratings. We can even use a line of regression to visualize the differences between the distributions of the two samples by comparing them to the even distribution. This will determine if there is a predictable relationship between board game rank and user ratings. 

For question 3, we will find the shapes of the normal distribution for the "weight" of board games throughout the decades by fitting the weight rating (from 1-5, usually with 2-3 decimal places) to a normal distribution and plotting them all together and seeing what we can infer from those results. If the shapes shift around (left or right), then that means that games are getting harder or easier with time. If the shapes are wider or thinner, then that could mean that the board games either have similar complexities or that decade has a wide range of complexity ratings. 


## Results
## Question 1: How have board games over time been suitable for families?

### Methodology
In order to answer this question, we had to assign some subjective numerical values to the board game metrics that define a game. The data itself was not subjective, but the way we determined what would be the best for families is subjective. Our reasoning for selecting each criteria for the metrics are explained in the code for Question 1. 

We examined the data from `minplayers`, `maxplayers`, `minplaytime`, `maxplaytime`, `minage`, `average`, and `avgweight`, and made different desireable criteria for each column. The closer the column is to that criteria, the higher their meassured "family value" score would be. This would be averaged for each unique value in the `yearpublished` column, and put on a graph that could help visualize the performance of the board games. 

2 methods used to figure out this "family value" scores would be what we call the Rubric Method and the Multivariable Method:
#### **The Rubric Method**
The Rubric Method was used earlier in the process and involves comparing the different criterias we wanted to look at to see if it was in between what we were looking for. To put it simply, it gave a board games points based on the criteria that fit our family metrics, like a teacher using a rubric to score a student performance. For example:
```
#third criteria: player age rating (3 points max)
    if row['minage'] == 10:
        fam_value=fam_value+3 #add 3 if the age rating is exactly 10. 
    elif row['minage'] >8 and row['minage']<12 and not row['minage']==10 :
        fam_value=fam_value+1 #add 1 if the age rating is around 10 (but not exactly 10)
    else:
        fam_value=fam_value #noting happens if the age rating is not even close to 10
```
In these lines of code, we determiend that 10 and up was the best for a board game's age rating, giving it the maximum family score for this criteria. This was then repeated for the other columns, giving each board game a possible maximum score of 15. The average for each year was found and graphed in a line chart, showing the family score for board games throughout the ages. Using this method, we found that the highest family score was 10/15 and the lowest family score was a 0/15. 
#### **The Multivariable Method**
The Multivariable Method was created after learning about multivariable linear regression in class. We did not write our code to be a linear regression, rather we used the idea of a multivariable function to help with measuring the family scores across different criteria. Each criteria was assigned a variable to be later put into the multivariable equation and added together. Taking a look into the code,
```
    bx1= -3*abs(row['minplayers']-3)+5 #Here, 3 is the best value
    bx3= -(1/10)*abs(row['minplaytime']-20) +5 #for this one and the next, I have changed the beginging coeficient to match the differences in the playtimes    
    bx4= -(1/10)*abs(row['maxplaytime'] -60) +5 #The playtimes are different as everyone like to write it down in terms of tens of minutes (e.g. 30, 40, 50 minutes)
    ...
    fam_value = bx1+bx2+bx3+bx4+bx5+bx6+bx7 #heres the multivariable equation, which will determine the new multifamily score for all the board games
```
In these lines of code, the variables are assinging each criteria a unique way of measuring the family score. While each criteria can get a maximum of 10 points (either by itself or with a very similar criteria like minimum and maximum playtime), the further they stray away from our "family-friendly" metric, the score starts to drop, as seen with the negative absolute value functions that each column is being put through. This was done for each board game, with the possible maximum family score of 50 this time. Each variable was added up together to form that board game's family score, then was averaged for each year, and finally put onto a graph to show possible trends and relationships. Using this method, the highest family score was 33.5/50 and the lowest family score was a -296.625/50. 

The graphs found using both methods (and a condensed version of each showing only values from 1800-2021) can be found in the "Figures" folder in the GitHub Repo. 


## Question 2: How consistent is the distribution of the game rankings when considering the game's average user rating?

### Methodology
To answer this question, we examined two columns from the dataset: `sortindex`, representing the board game ranking, and `average`, representing the average user rating on a scale from 1 to 10. The dataset contained no missing values in either column. However, 95 games contained invalid rankings or ratings and were removed, leaving 19,905 games for analysis.

Four statistical methods were used:
Pearson Correlation: Measures the strength of the linear relationship between rankings and ratings.
Spearman Correlation: Measures the strength of the monotonic relationship between rankings and ratings.
Linear Regression: Models the relationship between rankings and ratings.
Chi-Square Goodness-of-Fit Test: Compares the observed rating distribution to a uniform distribution.

A significance level of 0.05 was used.

#### Descriptive Statistics

| Metric | Value |
|---|---:|
| Original sample size | 20,000 |
| Valid sample size | 19,905 |
| Excluded games | 95 |
| Mean rating | 6.3054 |
| Median rating | 6.3577 |
| Standard deviation | 0.9755 |
| Minimum rating | 1.0000 |
| Maximum rating | 9.4429 |

#### Correlation and Linear Regression

| Metric | Result |
|---|---:|
| Pearson correlation | -0.7186 |
| Spearman correlation | -0.7485 |
| Regression slope | -0.00012190 |
| Regression intercept | 7.5189 |
| R-squared | 0.5164 |

Both correlation coefficients demonstrate a strong negative relationship between numerical ranking and average user rating. Better-ranked games generally receive higher user ratings. The linear regression model accounts for 51.64% of the variation in average user ratings. For every increase of 1,000 positions in numerical ranking, the predicted rating decreases by 0.1219 points.

#### Chi-Square Goodness-of-Fit Test

The average user ratings were divided into nine equal intervals between 1 and 10. The observed frequencies were compared against the expected frequencies of a uniform distribution.

Null Hypothesis: Average user ratings follow a uniform distribution.
Alternative Hypothesis: Average user ratings do not follow a uniform distribution.

| Metric | Result |
|---|---:|
| Significance level | 0.05 |
| Expected frequency per interval | 2,211.67 |
| Chi-square statistic | 32,008.5423 |
| Degrees of freedom | 8 |
| P-value | < 0.0001 |
| Null hypothesis | Rejected |

Since the p-value was less than 0.05, the null hypothesis was rejected. Average user ratings do not follow a uniform distribution. Of the games analyzed, 88.39% received ratings between 5 and below 8. The most common rating interval was 6 to below 7, containing 41.55% of the games.

## Question 3: How consistent is the distribution of the game rankings when considering the game's average user rating?

### Methodology
First, to help visualize the difference between the weights in each decade, we will divide the dataset using `yearpublished` to get the `avgweight` of board games throughout the decades and apply it to a normal distribution. Then, using this normal distribution, create a probability density curve to observe any changes in board game weight over time. Since we have a lot of data over a very long period of time, groups were used in order to decrease all of the visual clutter. These groups include board games from the B.C. era, from the year 1-1500, 1500-1899, the decades from the early 1900s, the decades from the late 1900s, and the decades of the early 2000s. In addition to plotting the probability density curves for each grouping of data and labeling each decade on the plot, scatter plots were also made to see if we can establish a linear trendline from all board game weights across time. While the scatter plots were also grouped and labeled similarly to the probability density curves, these scatter plots were formatted differently since they looked at each year and the average weight of every board game released in every year. Additionally, one big scatter plot using every year was made to show the trendline. These density curves and scatter plots will be used to determine what we can infer about board game design in each decade using their weights.



## Conclusions
For question 1, we found out that the choices for the methods used to find the family scores for the board games would determine the overall shape for the trend over time. This would be a result of the way the 2 methods find and distribute the scores to each game. The rubric method has a low score ceiling and has can only offer its partial points if the board game meets the requirements. This leads to some games being heavily carried by 1 or 2 criteria while lacking the "family-friendly"-ness for the other criteria. Additionally, it has no room for any negative score. Meanwhile, the multivariable method can give board games more partial points if it just barely missed the perfect mark, but can heavily punish unusual and unique board games with wild board game metrics. One example would be a game in the dataset with over 1000 minutes of maximum playtime. Our results did support the idea that the trend would not have a simple answer. Both graphs show the wild changes in the family scores of board games for each unique year. It does seem like both graphs show that the family scores stay in that positive area, disregarding outliers from the multivariable method. 

For question 2, our results did not support our initial expectation of a uniform distribution. Most board game ratings were concentrated between 5 and 8, with few games receiving extremely high or low ratings. The correlation and regression analyses demonstrated a strong relationship between board game rankings and average user ratings. However, some lower-ranked games still received high ratings, meaning that average user ratings alone do not fully explain board game rankings. Other factors, such as the number of user ratings, may influence rankings but were not examined in this analysis.

For question 3, using the `Figures` folder as a reference, in certain plots, there sometimes seem to be similar density curves between neighboring decades before suddenly shifting to a new shape. Using these graphs, we can make an assumption that these similarities in density curves could be due to the fact that board game designers adopted a certain "style" of making board games based on the target demographics and/or market. Even the shape of a decade curve could provide some insight on design choices and their most likely cause. For example, we see a sharp increase in lower-weighted games during the 1920s, which could be due to a rise in board games designed for small children. In the 1930s and 40s, these two decades saw a slight shift from easier board games into a more diverse and slightly more difficult curve since the means were higher in weight and the curves were wider, which could mean a shift away from the children's board games from the previous decade and into more difficult-to-learn board games. In fact, we see curves being similar again during the 50s and 60s, when games once again focused on easier games to learn with a lower weight score. Like the previous time, we can infer that this could be caused by the baby boom after World War II, which could have led to an increase in children's board games to capitalize on the growing demographic. During the late 1900s, we see another slight increase in weight across board games, likely caused by the growing competition from recent entertainment technology like TV and video games becoming more dominant, and board games having to catch up. Not much has changed since then; however, during the 2020s, we can spot a drastic spike in difficulty, likely due to the rise of "nerd culture" and its adoption of board games as a hobby. Unlike the other decades, since the 2020s have the least amount of data; this inference is the weakest. Looking at the scatter plots, there seems to be no clear pattern up until the very late 1900s, when we see a slight variation in average difficulty before we get to the 2020s, where there is a sharp increase in game weight, just like in the density curves. Using this information and the trendline from the big scatter plot, we can assume that there probably isn't some pattern in game weight across the decades that we can find; however, it seems like recently, when only taking into account games from the previous couple of decades, there seems to be a trend of increasing difficulty. However, similarly to the density curve from the 2020s, since there isn't a lot of information around this decade, this is a weak inference.



## Individual Reflections
**Jhoel Chacon-Perez:** The overall process of analyzing our dataset was in both ways more challenging and easier than I thought, but for different reasons. I found that having more freedom with how to analyze this dataset was a bit more limiting, to me, than I thought. I was surprised that picking an appropriate question for this assignment and thinking of what type code to write would be the hardest parts of this project. I was stuck for a while on the brainstorming phase as I kept thinking of more ideas instead of picking a few and trying to see where it would go. After figuring out what type of question we were asking and how to approach each question using familiar coding skills, I had little problems making progress on the project. I learned that thinking ahead during the question forming phase would be important later on when I got stuck thinking of how to answer the questions we just made. If I were to do this again, I would give myself more time to settle on well-thought-out questions with some ideas on how to find the answers then and there. I would also repeatedly go back to the code to see if I can add more to it as the project would go on. 

Before this class, I had very little coding experience. Now that I have some experience with coding for a whole semester, I can definately see an improvement in other related engineering skills, like being able to understand functions and looking back to trouble shoot something that has failed. I was worried that I wouldn't be able to understand the more complex topics, but I was able to see the logic in the code and understand the function of the code. I feel like coding will be implemented more and more into the world of engineering. Having this skill in my toolbox makes me feel relieved for any potential future engagement with coding in my career. 

Jacob Mitchell: Throughout this project, I learned a lot about applying statistical methods to datasets and how coding can be used to analyze information. My biggest contribution to the project was Question 2, where we analyzed the relationship between board game rankings and average user ratings. I found this to be one of the more challenging parts of the project because applying the different statistical methods to our dataset was not always straightforward. Understanding how to use the methods and what the results actually meant required more thought than I initially expected.

One thing that surprised me was how much I learned about the application of statistics throughout this process. Before this project, I had a general understanding of some of the statistical methods we used, but I had less experience applying them through coding and interpreting the results. Working through the different analyses helped me better understand what the statistics were actually telling us and how they could be used to identify relationships and patterns in a dataset. I also became more comfortable with coding and learned how it can be used as a tool to solve problems and analyze information.

If I were to do this project again, one thing I would change is spending more time working with my group members. I think having more time to collaborate, discuss our approaches, and work through challenges together would have improved the project. My key takeaways from this project was a better understanding of how statistical analysis and coding work together, and I feel more confident applying these skills to future engineering projects.

Mathias Chacon-Perez: During the beginning of this process, I was struggling to come up with ways on how to make interesting and thought-provoking questions for this dataset and I found this part of the process to be the most challenging. However, after working through it, the rest became a lot simpler than I realized since I had a solid understanding of how the relevant code works. I had a clear vision of how I wanted to approach solving my question. Something that surprised me was how long the code took, and how tedious writing it was, even though I was mainly copying and pasting lines of code and adjusting variables with each new line. I learned how to use probability density curves to visualize changes in patterns and how to make inferences using the plotted data. If I were given the chance to do it over again, I would include more code that would make the inferences for me; for example, I could add code that could tell when curves are similar and when there is a drastic shift in the shapes of the curves, so that more of my coding skills can be shown off. 

Before this class, I only had a basic understanding of coding and how to use it to interpret data. Now, my knowledge of coding and data interpretation has definitely improved, and I feel confident in working on coding projects in the future. However, I feel as if my work habits have not improved as much as I would have preferred since I found myself working very close to the deadline and often turning in late or unsatisfactory work because I procrastinated. I understand that this is something I need to work on if I want to succeed in engineering, and I hope I can continue to improve in the future.


## References / Source files

[1] Data repo: https://www.kaggle.com/datasets/extralime/20000-boardgames-dataset/data   
[2] Board Game Geek (BGG): https://boardgamegeek.com/   
[3] Project Proposal file: https://docs.google.com/document/d/1MiPtbqioRYVy6Vr_-MrIxCGHCek8KwtFG9M4FCeXsSw/edit?usp=sharing \
[4] Project Presentation file: https://docs.google.com/presentation/d/11yVNcMWu2ZuIrrioNuDQoWAOF04SD1-pvl8WcZ84nLk/edit?usp=sharing

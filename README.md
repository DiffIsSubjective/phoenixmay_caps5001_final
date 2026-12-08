# phoenixmay_caps5001_final
Final Project for CAPS 5001-01 Fall 2026


## 1: Dataset

This analysis uses the below linked dataset about drug usage statistics. This contains substance abuse data for cigarattes, marijuana, cocaine, and alcohol for different age groups and different US states. It was collected during a study from 2002 to 2018. It has many columns, mostly numeric, including but not limited to: State (50 states + Washington DC), Year, Estimated populations for each age group (12-17, 18-25, and 26+), and rates per 1000 people of substance usage for new users, and all users for the past month and year for each substance.

Drugs dataset taken from here: https://corgis-edu.github.io/corgis/csv/drugs/

## 2: Starting Questions and Hypotheses

1. This analysis will focus solely on marijuana statistics. The main question here is whether there is a statistically significant difference between age groups in terms of the rate of new users. This is expressed by the following null and alternate hypotheses:

Null hypothesis: For the populations of each age group and for the means of the rate of new marijuana users, all three population means are equal.

Alternate hypothesis: For the populations of each age group and for the means of the rate of new marijuana users, at least one population mean is different.

My prediction is that the null hypothesis will be rejected, since many people tend to quit smoking marijuana as they get older (anecdotally), so I think at least the oldest age group (26+) will be different.

2. To explore the dataset further, I came up with an additional question: Are there more differences in marijuana usage patterns between states or within states? I predict there will be more differences within states, since in my experience, your locale is more important than the overall state you live in when it comes to push/pull factors for marijuana.

## 3: Approach

This analysis uses several different approaches, as outlined in the initial proposal. Some focus directly on the question above and some explore related topics within the dataset. Before any of these methods will be used, the dataset will be preprocessed in a separate module (using all 6 steps discussed in class) to ensure it is clean and ready for testing. The preprocessing module can be found in preprocessing.py and contains code comments and docstrings to explain the exact approach taken to prepare the data for testing.

1. One-way ANOVA: This is the most direct way to decide whether to reject the null hypothesis. It will be tested at the 0.05 level of significance, which is a standard level for testing of statistical significance. For a visual, I will include a side-by-side box plot showing the distributions of the usage rate for each age group.

2. Linear Regression: This will be used to determine if the rate of current marijuana users is a good predictor for the rate of new marijuana users for each age group. A separate model will be made for each age group. This related to the question above by further analyzing differences between marijuana usage rates in each age group, while also shedding light on whether peer pressure is a significant factor in each age group. For a visual, I will create scatter plots showing the relationship between the rates of new and past-year users before creating the models to give an idea of how they may perform.

3. Clustering: This will address the second question in the prior section. I will remove the states from the dataset, examine a correlation heatmap to perform feature selection, and then perform KMeans and Hierarchical clustering to identify the ideal number of clusters. If it's around 51 (50 states + Washington DC), this could suggest that each state has a unique profile for marijuana usage statistics (more differences between states). If it's way higher or lower, it would suggest that each state does not have a unique profile (more differences within states). Finally, I will create a function that forces 51 clusters and create a heatmap to show which states are assigned to which cluster, and if some states have a more unique profile than others.

## 4: Results

The results of the analysis are summarized below:

1. One-way ANOVA: We had an F-statistic of 7,261.626 and a p-value so low Python rounded it to zero (I printed the result as as "Less than 0.001," which I discovered was a common practice after researching what to do when p is calculated as zero). This means my prediction was correct and we can reject the null hypothesis and say that there is a statistically significant chance (95% confidence level) that at least one of the three means is different. From the box plot, it is clear that the rates of marijuana users for the 26+ age group are much lower than for the other two age groups.

2. Linear Regression: The box plots showed strong positive correlation between the first two age groups, but a weaker correlation for the 26+ age group. This was corroborated by the linear regression models, which showed the highest R-squared of 88% for 12-17 year-olds but only 65% for ages 26 and up. This shows that the annual usage rate for marijuana becomes a weaker predictor for new users as people get older, which suggests that peer pressure starts off as a significant factor but declines as people age. Since people 26+ don't smoke marijuana much in general, it could be because there aren't many peers to pressure! Or it could be that older people don't succumb to peer pressure as easily.

3. Clustering: The KMeans and Hierarchical clustering approaches suggested a relatively low number of ideal clusters at 5-6 and 2, respectively. This is nowhere near 51, which suggests that most states don't have a unique marijuana usage profile. This is further supported by the heatmap when 51 clusters are forced, showing that most states have their observations spread between multiple clusters fairly evenly. This suggests that my prediction was correct and there is more of a difference within states than between states.


For further details, see the code and MarkDown cells in the Jupyter Notebook file phoenix_may_final_project.ipynb.
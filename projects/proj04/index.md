# "Mom, when will our power be up?" - A study on long power outages

**Name(s)**: Ryo Ide

## Introduction

As per the description on the course website, "this dataset has major power outage data in the continental U.S. from January 2000 to July 2016." I chose this dataset because I wanted to systematically discover the optimal resource allocation based on past trends, how many anomalies there are in a specific area, etc. Moreover, as a data science and physics student, Energy is an industry that I've had my eyes on for a while, and I wanted to get exposure through this project.

As you can see, there is a total of 1535 rows in the original dataset. For our purposes, we'll keep the columns `MONTH`, `POSTAL.CODE`, `NERc.REGION`, `CLIMATE.REGION`, `CLIMATE.CATEGORY`, `CAUSE.CATEGORY`, `OUTAGE.START`, `OUTAGE.RESTORATION`, `OUTRAGE.DURATION (mins)`, `DEMAND.LOSS.MW (Megawatt)`, `POPPCT_URBAN (%)`.

More specifically, we'll focus on the question, 

>> What causes severe power outages?

Answering this will question will be beneficial to two key stakeholders. One of which are utilities companies, which this project will help assess the causes of power outages, but will also help them to allocate resources efficiently. The other of which are ordinary citizens. Based on the cause of power outages (e.g., geoegraphic location), citizens may seek to change their living plans.

As you can see, there is a total of 1,535 rows (1,534 outages) in the original dataset. For our purposes, we'll keep the columns `MONTH`, `POSTAL.CODE`, `NERC.REGION`, `CLIMATE.REGION`, `CLIMATE.CATEGORY`, `CAUSE.CATEGORY`, `OUTAGE.START`, `OUTAGE.RESTORATION`, `OUTAGE.DURATION (mins)`, `DEMAND.LOSS.MW (Megawatt)`, `POPPCT_URBAN (%)`.

## Data Cleaning and Exploratory Data Analysis

### Data Cleaning

Here, we clean the dataset by giving column names their respective units(if they have one). We drop the first column (which just has units. This is appended to the actual column names), and convert numericals into floats/ints, because the default dataset stores them as strings. Then, we convert dates and time into Pandas `datetime`. Finally, we extract only the columns that we want.

Now, we're left with 1534 rows with 11 columns.

| MONTH | POSTAL.CODE | NERC.REGION | CLIMATE.REGION | CLIMATE.CATEGORY | CAUSE.CATEGORY | OUTAGE.START | OUTAGE.RESTORATION | OUTAGE.DURATION (mins) | DEMAND.LOSS.MW (Megawatt) | POPPCT_URBAN (%) |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | MN | MRO | East North Central | normal | severe weather | 2011-07-01 17:00:00 | 2011-07-03 20:00:00 | 3060 | nan | 73.27 |
| 5 | MN | MRO | East North Central | normal | intentional attack | 2014-05-11 18:38:00 | 2014-05-11 18:39:00 | 1 | nan | 73.27 |
| 10 | MN | MRO | East North Central | cold | severe weather | 2010-10-26 20:00:00 | 2010-10-28 22:00:00 | 3000 | nan | 73.27 |
| 6 | MN | MRO | East North Central | normal | severe weather | 2012-06-19 04:30:00 | 2012-06-20 23:00:00 | 2550 | nan | 73.27 |
| 7 | MN | MRO | East North Central | warm | severe weather | 2015-07-18 02:00:00 | 2015-07-19 07:00:00 | 1740 | 250 | 73.27 |

For now, we keep the missing values, as we'll need them for our missingness analysis ("Assessment of Missigness"). If I were to have deleted the missing values, then we wouldn't even be able to do a missigness analysis on our column of choice! We only drop the missing values only when needed, after we've conducted our missigness analysis. 

### Univariate Analysis

Below is the univariate analysis for the variable `OUTAGE.DURATION (mins)`. According to the [data dictionary](https://www.sciencedirect.com/science/article/pii/S2352340918307182#t0005), this is the "Duration of outage events (in minutes)".

<iframe src="assets/duration-histogram.html" width="800" height="600" frameborder="0"></iframe>

With the mean so skewed (mean > median), it looks like we have some outliers (namely the 108,653.00 minute outage. Those poor people!).

Below is the univariate analysis for the variable `POPPCT_URBAN (%)`. According to the [data dictionary](https://www.sciencedirect.com/science/article/pii/S2352340918307182#t0005), this is the "Percentage of the total population of the U.S. state represented by the urban population (in %)"

<iframe src="assets/urban-histogram.html" width="800" height="600" frameborder="0"></iframe>

There is no well-defined mode, but it appears as though in urban centers (above the mean at around ~81% of the state population living in it), there are more outages.

### Bivariate Analysis

Below is the bivariate analysis for the variables `CAUSE.CATEGORY` and `OUTAGE.DURATION (mins)`. According to the [data dictionary](https://www.sciencedirect.com/science/article/pii/S2352340918307182#t0005), the former is the "Categories of all the events causing the major power outages"

<iframe src="assets/cause-duration-box.html" width="800" height="600" frameborder="0"></iframe>

Here, we have a variety of causes and their respective box plots. What stands out is that "severe weather" and "fuel supply emergency" seem to have the highest median outage duration. "Intentional attack" and "islanding" seem to result in lower median outage durations. This gives us a hint on what features to use in our later classification model.

Below is the bivariate analysis for the variables `CLIMATE.CATEGORY` and `OUTAGE.DURATION (mins)`. According to the [data dictionary](https://www.sciencedirect.com/science/article/pii/S2352340918307182#t0005), the former is the "climate episodes corresponding to the years. The categories—“Warm”, “Cold” or “Normal” episodes of the climate are based on a threshold of ± 0.5 °C for the Oceanic Niño Index (ONI)."

<iframe src="assets/climate-duration-box.html" width="800" height="600" frameborder="0"></iframe>

Here, we see that all climate categories have roughly the same median ouage duration. We expect that a model trained on only climate category may not be a good classifier for outage severity.

### Interesting Aggregates

For some aggregate analysis, we pivot on `CAUSE.CATEGORY` for every `CLIMATE.CATEGORY`, taking the mean `OUTAGE.DURATION (mins)`.

| CAUSE.CATEGORY | cold | normal | warm |
|---|---|---|---|
| equipment failure | 308.24 | 3201.43 | 505 |
| fuel supply emergency | 17433 | 7658.82 | 22799.67 |
| intentional attack | 497.28 | 426.82 | 312.56 |
| islanding | 259.27 | 142.18 | 209.83 |
| public appeal | 2125.91 | 1376.53 | 596.23 |
| severe weather | 3279.95 | 4059.33 | 4416.69 |
| system operability disruption | 601.86 | 941.02 | 478.20 |

A few things stand out; during warm climates, the mean outage duration due to fuel supply emergencies seem to be larger. In cold climates, public appeal seems to cause the longest mean outage duration (perhaps due to climate conservationism?). Severe weather and fuel supply emergencies stand out as the causes for the longest outage durations.

Finally, we examine which state had the highest mean `OUTAGE.DURATION (mins)`.

<iframe src="assets/state-duration-map.html" width="800" height="600" frameborder="0"></iframe>

We see that mean outage duration is higher in certain regions. This again gives us a hint to use geographical information to classify an outage as severe or not.

## Assessment of Missingness

In this section, we'll assess the missingness mechanisms of various variables. This will allow us to effectively filter out which variables we want to leave out in our analysis so that we have more data to work with. Let's begin by looking at how much data is missing from each column; we'll select the top 5 columns with the most missing data.

| Column | Proportion missing |
|---|---|
| DEMAND.LOSS.MW (Megawatt) | 0.459583 |
| OUTAGE.RESTORATION | 0.037810 |
| OUTAGE.DURATION (mins) |  0.037810 |
| OUTAGE.START | 0.005867 |
| CLIMATE.CATEGORY | 0.005867 |

### NMAR Analysis

We see that `DEMAND.LOSS.MW (Megawatt)` is missing ~46% of its values. This can be interpreted as likely being Not Missing at Random (NMAR), since utility companies may not measure nor report demand loss when it was small. This means that the chance of the value being missing is inherently tied to the value itself. With that being said, it's entirely possible that the missigness may also depend on something like `CAUSE.CATEGORY`. In other words, some causes may cause such a low demand loss that utilities companies may consider it not worth the time to record it. As such, we would need the data for the policy that triggered each report.

### Missingness Dependency

Now, let's examine columns that are likely to be Missing at Random (MAR). We shift our focus to the column `OUTAGE.DURATION (mins)`. Intuitively, it's likely that outages in different regions may have different criteria for being recorded (due to different utility companies' policies). To this end, we'll run a permutation test conditioned on `NERC.REGION`. 

First, let's plot the distribution `NERC.REGION` when `OUTAGE.DURATION (mins) is missing, and when it's not missing.

<iframe src="assets/missingness-nerc.html" width="800" height="600" frameborder="0"></iframe>

- **Null Hypothesis:** The missingness of the `OUTAGE.DURATION (mins)` column does not depend on the `NERC.REGION` column. 
- **Alternative Hypothesis:** The missingness of the `OUTAGE.DURATION (mins)` column does depend on the `NERC.REGION` column.
- **Test Statistic:** The Total Variation Distance (TVD) bewteen the distribution of `NERC.REGION` when `OUTAGE.DURATION (mins)` is missing and its when it's not missing.
- **Significance Level:** 0.05

The `NERC.REGION`s `WECC`, `RFC`, `SERC` definitely make it suspcious that the missigness of outage duration is MAR on `NERC.REGION`. Let's confirm our suspicious by performing a permutation test;

With a $p \approx 0.0$ and a $\text{TVD} \approx 0.32$, we reject the null hypothesis that the missingness of the `OUTAGE.DURATION (mins)` column does not depend on the `NERC.REGION` column.

Finally, to confirm that we didn't just get lucky, we'll do a similar permutation with another column, this time not (intuitively) linked to the missingness of `OUTAGE.DURATION (mins)`, like the column `MONTH`. What's neat is that because both `MONTH` and `NERC.REGION` are categortical variables, we can stick with TVD as our test statistic!

- **Null Hypothesis:** The missingness of the `OUTAGE.DURATION (mins)` column does not depend on the `MONTH` column. 
- **Alternative Hypothesis:** The missingness of the `OUTAGE.DURATION (mins)` column does depend on th
e `MONTH` column.
- **Test Statistic:** The Total Variation Distance (TVD) bewteen the distribution of `MONTH` when `OUTAGE.DURATION (mins)` is missing and its when it's not missing.
- **Significance Level:** 0.05

With a $p \approx 0.1215$, and a $\text{TVD} \approx 0.22$, we fail to reject the null hypothesis that the missingness of the `OUTAGE.DURATION (mins)` column does not depend on the `MONTH` column.

With the knowledge that `OUTAGE.DURATION (mins)` isn't missing much columns, and the fact that we know in some way linked to other columns, we can move on to further analysis of this column!

## Hypothesis Testing

Here, we examine whether severe-weather outages last longer in less urban regions than in more urban regions. Namely, less urban regions are likely to have less infrastructure, and are therefore more likely to be impacted by longer outages. Moreover, answering this question will further inform which regions to allocate the most repair resources to.

- **Null Hypothesis:** Less urban states have the same porportion of severe-weather outages longer than 24 hours than those of urban states.
- **Alternative Hypothesis:** Less urban states have a larger porportion of severe-weather outages longer than 24 hours than those of urban states.
- **Test Statistic:** The proportion of outages longer than 24 hours in less urban states minus proportion of outages longer than 24 hours in urban states.  
- **Significance Level:** 0.05

We consider the outages over 24 hours, as that's what we'll consider to be "severe outages" in later sections. Moreover, we chose a percentage cutoff of 80% for "less urban", because in our EDA, we observed that many of the outages occured in states where the much of the state population (a mean of ~81%) was living in urban centers. We consider the *signed* difference of proportions, because we want to establish whether either category has *more* severe outages or not. Finally, we want a permutation test because we are comparing two samples, "urban" and "less urban".

With $p\approx0.4893$, we fail to reject the null hypothesis. A possible interpretation is that there is no evidence of a difference in the proportion of >24 hour outages based on how urban a region is.

## Framing a Prediction Problem

The binary classification problem we will be tackling is the following.

>> Classify whether a major power outage is severe (whether it will last more than 24 hours or not) based on region.

This definition of "severe" is apt for this task because a power outage usually goes from a minor inconvenience to a major problem once the power has been out for an entire day. Moreover, at this point, the community will likely hurl their complaints at power companies, and they will likely need to decide whether or not to send in repair crews. 

Namely, we'll consider the features `NERC.REGION`, `CLIMATE.REGION` (used in baseline model), `CAUSE.CATEGORY`, `POPPCT_URBAN`, `MONTH` (used in flagship model alongside the first two features). All features are known at the time of the outage (we assume `CAUSE.CATEGORY` is known when the outage starts, as causes like "public appeal" can be anticipated.) Because this is a classification task, we'll use the F1 score as our primary metric. We choose F1 over accuracy because false positives and false negatives carry a lot of weight here; when we falsely predict that an outage is severe, we need to spend extra money and time allocating resources to that region. On the contrary, when we falsely predict that an outage is not severe, we run the risk of worsening the outage by not responding to it. This is the kind of sensitivity that F1 captures.

## Baseline Model

As for my baseline model, we will use a simple logistic regression model based on two nominal features; `NERC.REGION` and `CLIMATE.REGION`, both of which we'll one-hot-encode accordingly. Both of these features are used due to our EDA showing how geographic information may be an indicator of longer outage durations. Again, we'll use F1 score to evaluate our model. Our response variable is whether or not the outage duration is longer than a day, or if it's longer than $24\times60$ minutes.

Recall that we want a true/false for whether the outage duration is longer than a day, meaning whether it's longer than $24\times60$ minutes.

An F1 score of ~0.25 is not very good, to say the least. This is somewhat to be expected; in our EDA, we saw that `CLIMATE.REGION` consisted of just three columns, and that across each column, the median outage duration.


## Final Model

My final model will use all parameters from the baseline model, and will also include `CAUSE.CATEGORY`, `POPPCT_URBAN`, and `MONTH`. In our EDA, we stablished `CAUSE.CATEGORY` as being a possible indicator for longer durations. Moreover, we found that in this dataset, states with high urban populations (>~80% of the state population) have large numbers of outages. Finally, the `MONTH` can be a proxy for the season, which can represent the "storminess" or the suscpetibility to natural disasters. One-hot encoding will be done accordingly on on the first categorical feature. The second feature will be rescaled with a binarizer, with a threshold of 80% (which we consider to relatively urban). The third feature will be transformed with a custom function that encodes season, turning it from months to the four seasons. These seasons will then be one-hot encoded. Moreover, I will not use logistic regression, and will use random forest as the flagship model. A key hyperparameter of random forest is max depth `max_depth` and `min_samples_split`. Because this is a highly influential hyperparameter, I will use 5-fold `GridSearchCV` to tune the 42 combinations of hyperparameters. Finally, to obtain a fair comparison between the baseline and final model, I will use the same training and test set, with the test set being mutually exclusive from the training set to ensure no leakages. F1 for quantitative evaluation.

A jump of F1 score from ~0.25 to ~0.74 is quite good! Through `GridSearchCV`, we found our best hyperparameters, which were `max_depth` = 6, `min_samples_split` = 16.
## Fairness Analysis

As we learned in COGS 9, in data visualization and collection literature, rural communities tend to be underrepresented [(Peck et al., 2019)](https://drive.google.com/file/d/1kO1D5ngAOMAWR99HjyKduOC0guU6TxSA/view). In the United States, rural communities are largely situated in the midwest. As such, if a bias were to exist in our model, it may be that the model consistently performs worse for midwest data points than the rest of the US. As such, we will perform a permutation test, permutated on the state and binarized based on if they are in the midwest or not. We will not use `NERC.REGION` as preliminary testing found that there were too few samples of the midwest region (`MRO`) for the permutation test. Instead, we'll select pre-defined postal codes thay lie in the midwest region. The null and alternative hypothesis are as follows. Formally, Group X will be "Midwest" states, which we define as states with a postal code of `'IL', 'IN', 'IA', 'KS', 'MI', 'MN', 'MO', 'NE', 'ND', 'OH', 'SD', 'WI'`. Group Y will be "non-Midwest" states, which will be states with a postal code not in the aforementioned list.

- **Null Hypothesis:** Our model is fair. Its F1 score for the midwest and the rest of the US are roughly the same, and any difference is due to random chance.
- **Alternative Hypothesis.** Our model is unfair. Its F1 score for the midwest is lower than that of the rest of the US.
- **Test Statistic:** The difference in F1 Scores between non-Midwest and Midwest states
- **Significance Level:** 0.05

We fail to reject our null hypothesis ($p$ = 0.1568 > $\alpha$ = 0.05), so we've found no significant evidence that the model is unfair according to the alternative hypothesis. However, this does not decisively prove that our model is fair. As mentioned above, there were too few samples with a `NERC.REGION` of `MRO` (i.e., midwest region), and even with the alternate approach of hand-picking midwest states, there were only 55 states.

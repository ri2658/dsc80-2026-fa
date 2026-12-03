---
layout: default
title: Do Southeast Power Outages Last Longer?
---

By Ryo Ide

## Introduction

This project analyzes **1,534 major power outages** in the United States from January 2000 to July 2016 ([Mukherjee et al., 2018](https://www.sciencedirect.com/science/article/pii/S2352340918307182)). Each row is one outage, recorded with where and when it happened, what caused it, how long it lasted, and the economic and population characteristics of the affected state.

The question driving this analysis:

> **Do severe-weather outages last longer in the Southeast than in the rest of the country?**

The Southeast climate region (Alabama, Florida, Georgia, North Carolina, South Carolina, and Virginia) takes the brunt of many Atlantic hurricanes, and storms that damage power lines across a wide area should take longer to repair. If outages there really do last longer, that would be a reason to stage more repair crews and equipment in the region ahead of storm season.

The columns used in this analysis:

| Column | Description |
|---|---|
| `CAUSE.CATEGORY` | Broad cause of the outage (severe weather, intentional attack, etc.) |
| `CLIMATE.REGION` | One of nine U.S. climate regions defined by the National Centers for Environmental Information |
| `POSTAL.CODE` | State where the outage occurred |
| `OUTAGE.START.DATE`, `OUTAGE.START.TIME` | When the outage began |
| `OUTAGE.RESTORATION.DATE`, `OUTAGE.RESTORATION.TIME` | When power was fully restored |
| `OUTAGE.DURATION` | Length of the outage, in minutes |

---

## Data Cleaning and Exploratory Data Analysis

### Cleaning

The raw file needed four fixes before analysis:

1. **Dropped the `variables` column.** It holds no data, only the label "Units" for the units row described next.
2. **Moved units into column names.** The first row of the file lists each column's units rather than an outage. We appended the units to the column names (for example, `OUTAGE.DURATION` became `OUTAGE.DURATION (mins)`) and then dropped that row.
3. **Converted numbers from text.** Because the units row mixed text into the data, most columns were read in as text, even the numeric ones. We converted each column that parses as numbers back to a numeric type and left text columns, such as state names and causes, as they were.
4. **Combined dates and times.** Start dates and start times were stored in separate columns, so we merged them into one `OUTAGE.START` timestamp, and did the same for `OUTAGE.RESTORATION`.

The cleaned data has 1,534 rows and 56 columns. Here are the first five rows, showing the columns relevant to this analysis:

| YEAR | POSTAL.CODE | CLIMATE.REGION | CAUSE.CATEGORY | OUTAGE.START | OUTAGE.RESTORATION | OUTAGE.DURATION (mins) |
|---|---|---|---|---|---|---|
| 2011 | MN | East North Central | severe weather | 2011-07-01 17:00:00 | 2011-07-03 20:00:00 | 3060 |
| 2014 | MN | East North Central | intentional attack | 2014-05-11 18:38:00 | 2014-05-11 18:39:00 | 1 |
| 2010 | MN | East North Central | severe weather | 2010-10-26 20:00:00 | 2010-10-28 22:00:00 | 3000 |
| 2012 | MN | East North Central | severe weather | 2012-06-19 04:30:00 | 2012-06-20 23:00:00 | 2550 |
| 2015 | MN | East North Central | severe weather | 2015-07-18 02:00:00 | 2015-07-19 07:00:00 | 1740 |

### Outage durations are heavily skewed

Of the 1,476 outages with a recorded duration, the median lasted about **12 hours**, but the mean is about **44 hours**. A small number of outages lasted for weeks, and the longest lasted about 75 days. 82 outages (5.6%) lasted more than a week.

<iframe src="assets/duration-hist.html" width="100%" height="450" frameborder="0"></iframe>

With a tail this long, a handful of extreme events can pull an average around, so the results below report medians alongside means.

### Severe weather causes the most outages, and some of the longest

| Cause | Outages | Median duration (hours) |
|---|---|---|
| Severe weather | 763 | 41.0 |
| Intentional attack | 418 | 0.9 |
| System operability disruption | 127 | 3.6 |
| Public appeal | 69 | 7.6 |
| Equipment failure | 60 | 3.7 |
| Fuel supply emergency | 51 | 66.0 |
| Islanding | 46 | 1.3 |

Severe weather accounts for about half of all outages (763 of 1,534), and its median outage lasts about 41 hours, compared with under an hour for intentional attacks. Only fuel supply emergencies run longer at the median, and they are rare. Hurricanes fall under severe weather, so the rest of this analysis looks only at severe-weather outages.

### How long severe-weather outages last in each region

<iframe src="assets/region-box.html" width="100%" height="450" frameborder="0"></iframe>

*Regions are sorted by median duration. The y-axis is cut at 250 hours, which leaves 22 very long outages off the chart.*

| Climate region | Outages | Mean (hours) | Median (hours) |
|---|---|---|---|
| West North Central | 4 | 40.7 | 1.4 |
| West | 67 | 48.8 | 16.0 |
| **Southeast** | **116** | **44.4** | **22.6** |
| Central | 133 | 54.2 | 28.0 |
| South | 106 | 73.2 | 33.8 |
| Southwest | 10 | 192.9 | 40.4 |
| Northeast | 175 | 73.8 | 53.2 |
| Northwest | 25 | 80.6 | 58.4 |
| East North Central | 104 | 73.9 | 66.8 |

On this plot, the Southeast does not look like a slow region. Its median severe-weather outage (about 23 hours) is shorter than every other region's except the West and West North Central, which has only four outages. The hypothesis test below checks the original expectation formally.

---

## Hypothesis Testing

The test uses the 744 severe-weather outages with a recorded duration: 116 in the Southeast and 628 everywhere else.

- **Null hypothesis:** Severe-weather outages in the Southeast have the same distribution of duration as severe-weather outages in the rest of the US.
- **Alternative hypothesis:** On average, severe-weather outages in the Southeast last longer than severe-weather outages in the rest of the US.
- **Test statistic:** Mean outage duration in the Southeast minus mean outage duration in the rest of the US (in minutes).
- **Significance level:** 0.05

We used a **permutation test**. If the null hypothesis is true, whether an outage is labeled "Southeast" has nothing to do with how long it lasted. So we shuffled the labels 10,000 times and recomputed the difference in means each time, which shows the range of differences that chance alone produces.

<iframe src="assets/perm-test.html" width="100%" height="450" frameborder="0"></iframe>

**Result:** The observed difference is **−1,447 minutes**. Southeast severe-weather outages averaged about 44 hours, versus about 69 hours elsewhere, roughly a full day shorter. The p-value is **0.9992**, so we **fail to reject the null hypothesis**. The data give no support to the idea that Southeast outages last longer.

**Why the p-value is so close to 1:** The observed difference falls at the far *opposite* end of the distribution. Only 8 of the 10,000 shuffles produced a difference that low. The data don't just fail to show longer Southeast outages; Southeast outages were noticeably *shorter*, and the medians tell the same story (about 23 hours versus 45 hours). Because the test's direction was chosen in advance, we don't count this as a significant result in the other direction. It's an observation that a future, separately planned test could check.

### Caveats

- **"Southeast" is not the same as "hurricane-prone."** Texas and Louisiana are in the South climate region, and New York and New Jersey, which were hit by Hurricane Sandy, are in the Northeast. Many hurricane outages therefore land in the "rest of the US" group. This test compares one climate region with everything else; it does not isolate the effect of hurricane exposure.
- **Hawaii has no climate region.** Its 4 severe-weather outages are counted in the "rest of the US" group.
- **Some events appear twice.** Six severe-weather outages appear in the data twice, with the same state, start time, and duration; one example is a Texas outage during Hurricane Ike in 2008. The permutation test assumes each row is an independent outage. Removing the duplicates gives the same conclusion (p ≈ 0.9994).

# Python program to read image using OpenCV
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm
from scipy import stats
import random
from scipy.stats import ttest_ind


# Ages of the stroke survivors
ages = np.array([33, 45, 49, 54, 55, 57, 59, 60, 61, 67, 68, 70, 72, 76, 81])

# Descriptive statistics
mean_age = np.mean(ages)
median_age = np.median(ages)
mode_age = 70  # Mode

standard_deviation_age = np.std(ages)
range_age = np.max(ages) - np.min(ages)
skewness_age = np.mean((ages - mean_age) ** 3) / (standard_deviation_age ** 3)
kurtosis_age = np.mean((ages - mean_age) ** 4) / (standard_deviation_age ** 4) - 3

# Plotting histogram
plt.hist(ages, bins=8, color='skyblue', edgecolor='black', density=True)
plt.title('Age Distribution of Stroke Survivors')
plt.xlabel('Age')
plt.ylabel('Density')

# Plotting the distribution line
xmin, xmax = plt.xlim()
x = np.linspace(xmin, xmax, 100)
p = norm.pdf(x, mean_age, standard_deviation_age)
plt.plot(x, p, 'k', linewidth=2)

# Plotting descriptive statistics
plt.axvline(mean_age, color='red', linestyle='dashed', linewidth=1, label='Mean: {:.2f}'.format(mean_age))
plt.axvline(median_age, color='green', linestyle='dashed', linewidth=1, label='Median: {:.2f}'.format(median_age))
plt.axvline(mode_age, color='purple', linestyle='dashed', linewidth=1, label='Mode: {}'.format(mode_age))
plt.axvline(standard_deviation_age, color='orange', linestyle='dashed', linewidth=1, label='Standard Deviation: {:.2f} years'.format(standard_deviation_age))

# Annotating skewness value
plt.axvline(skewness_age, color='blue', linestyle='dashed', linewidth=1, label='Skewness: {:.2f}'.format(skewness_age))
plt.axvline(skewness_age , color='black', linestyle='dashed', linewidth=1, label='Kurtosis: {:.2f}'.format(kurtosis_age))

plt.legend()
plt.grid(True)

# Display descriptive statistics
print("Mean Age: {:.2f} years".format(mean_age))
print("Median Age: {:.2f} years".format(median_age))
print("Mode Age: {} years".format(mode_age))
print("Standard Deviation: {:.2f} years".format(standard_deviation_age))
print("Range: {} years".format(range_age))
print("Skewness: {:.2f}".format(skewness_age))
print("Kurtosis: {:.2f}".format(kurtosis_age))

plt.show()
scores = random.randint(3, 5)
arm_stages = random.randint(3, 5)



# Perform T-tests




import matplotlib.pyplot as plt

# Sample data (replace with actual data)
ages = [33, 45, 49, 54, 55, 57, 59, 60, 61, 67, 68, 70, 72, 76, 81]
arm_stages = [3, 4, 5, 3, 4, 5, 3, 4, 5, 3, 4, 5, 3, 4, 5]  # Example arm stages for each age

arm_stage_3_scores = [score for score, stage in zip(ages, arm_stages) if stage == 3]
arm_stage_4_scores = [score for score, stage in zip(ages, arm_stages) if stage == 4]
arm_stage_5_scores = [score for score, stage in zip(ages, arm_stages) if stage == 5]

# Plot histogram for all stages together
plt.figure(figsize=(8, 6))
plt.hist([arm_stage_3_scores, arm_stage_4_scores, arm_stage_5_scores],
         bins=10, color=['blue', 'green', 'orange'], alpha=0.7, label=['Arm Stage 3', 'Arm Stage 4', 'Arm Stage 5'])

# Add labels
plt.title('Histogram of Arm Stage Scores & Ages')
plt.xlabel('Scores')
plt.ylabel('Frequency')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()





# Sample data (replace with your actual data)
scores_stage_3 = np.array([68, 70, 72, 76, 81])
scores_stage_4 = np.array([57, 59, 60, 61, 67])
scores_stage_5 = np.array([33, 45, 49, 54, 55])

# Calculate means and standard deviations
mean_3 = np.mean(scores_stage_3)
mean_4 = np.mean(scores_stage_4)
mean_5 = np.mean(scores_stage_5)

std_3 = np.std(scores_stage_3, ddof=1)  # ddof=1 for sample standard deviation
std_4 = np.std(scores_stage_4, ddof=1)
std_5 = np.std(scores_stage_5, ddof=1)

# Calculate standard errors of the mean
sem_3 = std_3 / np.sqrt(len(scores_stage_3))
sem_4 = std_4 / np.sqrt(len(scores_stage_4))
sem_5 = std_5 / np.sqrt(len(scores_stage_5))

# Calculate T-values
t_stat_3_4 = (mean_3 - mean_4) / np.sqrt(sem_3**2 + sem_4**2)
t_stat_3_5 = (mean_3 - mean_5) / np.sqrt(sem_3**2 + sem_5**2)
t_stat_4_5 = (mean_4 - mean_5) / np.sqrt(sem_4**2 + sem_5**2)

# Calculate degrees of freedom
df = len(scores_stage_3) + len(scores_stage_4) + len(scores_stage_5) - 3

# Find critical T-value for 95% confidence level
critical_t_value = stats.t.ppf(0.975, df)

# Calculate P-values
p_value_3_4 = 2 * (1 - stats.t.cdf(abs(t_stat_3_4), df))
p_value_3_5 = 2 * (1 - stats.t.cdf(abs(t_stat_3_5), df))
p_value_4_5 = 2 * (1 - stats.t.cdf(abs(t_stat_4_5), df))

# Plot results
plt.figure(figsize=(12, 8))

# Plot T-distribution for T-statistics
plt.subplot(2, 1, 1)
x = np.linspace(-4, 4, 1000)
plt.plot(x, stats.t.pdf(x, df), 'k-', label='T-distribution')

# Plot vertical lines for T-statistics
plt.axvline(t_stat_3_4 , color='blue', linestyle='--', label='T-statistic (Group Stage 3 vs. Group Stage 4): {:.2f}'.format(t_stat_3_4))
plt.axvline(t_stat_3_5 , color='green', linestyle='--', label='T-statistic (Group Stage 3 vs. Group Stage 5): {:.2f}'.format(t_stat_3_5))
plt.axvline(t_stat_4_5 , color='orange', linestyle='--', label='T-statistic (Group Stage 4 vs. Group Stage 5): {:.2f}'.format(t_stat_4_5))

# Add labels and legend
plt.xlabel('T-statistic')
plt.ylabel('Probability Density')
plt.title('T-distribution and T-statistics for Stage Comparison')
plt.legend()
plt.grid(True)

# Plot P-values
plt.subplot(2, 1, 2)
x_p = np.linspace(0, 1, 1000)
plt.plot(x_p, stats.beta.pdf(x_p, 1, df), 'r-', label='P-value Distribution')

# Plot vertical lines for P-values
plt.axvline(p_value_3_4 , color='blue', linestyle='--', label='P-value (Group Stage 3 vs. Group Stage 4): {:.4f}'.format(p_value_3_4))
plt.axvline(p_value_3_5 , color='green', linestyle='--', label='P-value (Group Stage 3 vs.Group Stage 5): {:.4f}'.format(p_value_3_5))
plt.axvline(p_value_4_5 , color='orange', linestyle='--', label='P-value (Group Stage 4 vs.Group Stage 5): {:.4f}'.format(p_value_4_5))

# Add labels and legend
plt.xlabel('P-value')
plt.ylabel('Probability Density')
plt.title('P-value Distribution for Stage Comparisons')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

# Print results
print("T-tests results:")
print("Stage 3 vs. Stage 4:")
print("T-statistic:", t_stat_3_4)
print("P-value:", p_value_3_4)
print("Significant? ", "Yes" if p_value_3_4 < 0.05 else "No")
print()
print("Stage 3 vs. Stage 5:")
print("T-statistic:", t_stat_3_5)
print("P-value:", p_value_3_5)
print("Significant? ", "Yes" if p_value_3_5 < 0.05 else "No")
print()
print("Stage 4 vs. Stage 5:")
print("T-statistic:", t_stat_4_5)
print("P-value:", p_value_4_5)
print("Significant? ", "Yes" if p_value_4_5 < 0.05 else "No")










import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

# Sample data for stages 3, 4, and 5
ages_stage_3 = np.array([33, 45, 49, 54, 55])
ages_stage_4 = np.array([57, 59, 60, 61, 67])
ages_stage_5 = np.array([68, 70, 72, 76, 81])

# Calculate the mean and standard deviation for each stage
mean_3 = np.mean(ages_stage_3)
mean_4 = np.mean(ages_stage_4)
mean_5 = np.mean(ages_stage_5)

std_dev_3 = np.std(ages_stage_3, ddof=1)  # Use ddof=1 for sample standard deviation
std_dev_4 = np.std(ages_stage_4, ddof=1)
std_dev_5 = np.std(ages_stage_5, ddof=1)

# Calculate the z-score for each stage
z_scores_3 = (ages_stage_3 - mean_3) / std_dev_3
z_scores_4 = (ages_stage_4 - mean_4) / std_dev_4
z_scores_5 = (ages_stage_5 - mean_5) / std_dev_5

# Plot z-scores on the standard normal distribution
plt.figure(figsize=(10, 6))

# Generate x values for plotting the standard normal distribution
x = np.linspace(-4, 4, 1000)

# Plot the standard normal distribution
plt.plot(x, stats.norm.pdf(x, 0, 1), color='black', label='Standard Normal Distribution')

# Plot z-scores for stage 3
plt.plot(z_scores_3, stats.norm.pdf(z_scores_3, 0, 1), 'o', label='Stage 3')
# Label each point with its corresponding age
for i, txt in enumerate(ages_stage_3):
    plt.text(z_scores_3[i], stats.norm.pdf(z_scores_3[i], 0, 1), str(txt), ha='right')

# Plot z-scores for stage 4
plt.plot(z_scores_4, stats.norm.pdf(z_scores_4, 0, 1), 'o', label='Stage 4')
# Label each point with its corresponding age
for i, txt in enumerate(ages_stage_4):
    plt.text(z_scores_4[i], stats.norm.pdf(z_scores_4[i], 0, 1), str(txt), ha='right')

# Plot z-scores for stage 5
plt.plot(z_scores_5, stats.norm.pdf(z_scores_5, 0, 1), 'o', label='Stage 5')
# Label each point with its corresponding age
for i, txt in enumerate(ages_stage_5):
    plt.text(z_scores_5[i], stats.norm.pdf(z_scores_5[i], 0, 1), str(txt), ha='right')

# Add labels, title, and legend
plt.title('Z-scores for Stages 3, 4, and 5 on Standard Normal Distribution')
plt.xlabel('Z-score')
plt.ylabel('Probability Density')
plt.legend()

plt.grid(True)
plt.show()










import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# Sample age data
ages = np.array([33, 45, 52, 59, 60, 62, 65, 70, 72, 74, 76, 78, 80, 81, 81])

# Calculate mean and standard deviation
mean_age = np.mean(ages)
std_dev_age = np.std(ages)

# Calculate Z-scores
z_scores = (ages - mean_age) / std_dev_age

# Create a range of values for the standard normal distribution
x = np.linspace(-4, 4, 1000)

# Calculate the probability density function (PDF) for the standard normal distribution
pdf_standard_normal = norm.pdf(x, 0, 1)  # mean=0, std_dev=1

# Plot the Z-distribution against the Standard Normal Distribution
plt.figure(figsize=(10, 6))
plt.plot(x, pdf_standard_normal, 'b-', label='Standard Normal Distribution')
plt.hist(z_scores, bins=10, density=True, color='salmon', edgecolor='black', alpha=0.7, label='Z-scores Distribution')
plt.title('Z-scores Distribution vs Standard Normal Distribution')
plt.xlabel('Z-score')
plt.ylabel('Probability Density')
plt.legend()
plt.grid(True)
plt.show()



import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

# Sample age data
ages = np.array([33, 45, 52, 59, 60, 62, 65, 70, 72, 74, 76, 78, 80, 81, 81])

# Calculate mean and standard deviation of ages
mean_age = np.mean(ages)
std_dev_age = np.std(ages)

# Calculate the standard error of the mean (SEM) for ages
sem_age = std_dev_age / np.sqrt(len(ages))

# Calculate the confidence interval (CI) for ages (95% confidence level)
ci = stats.norm.interval(0.95, loc=mean_age, scale=sem_age)

# Generate a range of ages for plotting the PDF
x = np.linspace(min(ages) - 10, max(ages) + 10, 1000)

# Calculate the probability density function (PDF) for the normal distribution of ages
pdf_ages = stats.norm.pdf(x, mean_age, std_dev_age)

# Plot the PDF of the age distribution
plt.figure(figsize=(10, 6))
plt.plot(x, pdf_ages, 'b-', label='Age Distribution')

# Fill the area representing the confidence interval
plt.fill_between(x, 0, pdf_ages, where=(x >= ci[0]) & (x <= ci[1]), color='lightgrey')


# Add vertical lines for the confidence interval bounds
plt.axvline(ci[0], color='red', linestyle='--', label='95% CI Lower Bound: {:.2f}'.format(ci[0]))
plt.axvline(ci[1], color='red', linestyle='--', label='95% CI Upper Bound: {:.2f}'.format(ci[1]))

# Add labels and legend
plt.title('Age Distribution with 95% Confidence Interval')
plt.xlabel('Age')
plt.ylabel('Probability Density')
plt.legend()

plt.grid(True)
plt.show()

print("95% Confidence Interval for Ages:", ci)



# importing OpenCV(cv2) module
import cv2
 
# Save image in set directory
# Read RGB image
#img = cv2.imread('HandElevation.png') 
#img2 = cv2.imread('ReachDistance.png') 
 
# Output img with window name as 'image'
#cv2.imshow('Reach Distance', img2) 
 
# Maintain output window until
# user presses a key
#cv2.waitKey(0)        
 
# Destroying present windows on screen
#cv2.destroyAllWindows() 


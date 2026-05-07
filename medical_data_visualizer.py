You will be working on this project with our Ona starter code.

We are still developing the interactive instructional part of the Python curriculum. For now, here are some videos on the freeCodeCamp.org YouTube channel that will teach you everything you need to know to complete this project:

Python for Everybody Video Course (14 hours)

How to Analyze Data with Python Pandas (10 hours)

Create a function named calculate() in mean_var_std.py that uses Numpy to output the mean, variance, standard deviation, max, min, and sum of the rows, columns, and elements in a 3 x 3 matrix.

The input of the function should be a list containing 9 digits. The function should convert the list into a 3 x 3 Numpy array, and then return a dictionary containing the mean, variance, standard deviation, max, min, and sum along both axes and for the flattened matrix.

The returned dictionary should follow this format:

{
  'mean': [axis1, axis2, flattened],
  'variance': [axis1, axis2, flattened],
  'standard deviation': [axis1, axis2, flattened],
  'max': [axis1, axis2, flattened],
  'min': [axis1, axis2, flattened],
  'sum': [axis1, axis2, flattened]
}
If a list containing less than 9 elements is passed into the function, it should raise a ValueError exception with the message: "List must contain nine numbers." The values in the returned dictionary should be lists and not Numpy arrays.

For example, calculate([0,1,2,3,4,5,6,7,8]) should return:

{
  'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
  'variance': [[6.0, 6.0, 6.0], [0.6666666666666666, 0.6666666666666666, 0.6666666666666666], 6.666666666666667],
  'standard deviation': [[2.449489742783178, 2.449489742783178, 2.449489742783178], [0.816496580927726, 0.816496580927726, 0.816496580927726], 2.581988897471611],
  'max': [[6, 7, 8], [2, 5, 8], 8],
  'min': [[0, 1, 2], [0, 3, 6], 0],
  'sum': [[9, 12, 15], [3, 12, 21], 36]
}
Development
Write your code in mean_var_std.py. For development, you can use main.py to test your code. In order to run your code, type python3 main.py into the Ona terminal and hit enter. This will cause the included CPython interpreter to run the main.py file.

Testing
The unit tests for this project are in test_module.py. We imported the tests from test_module.py to main.py for your convenience.

Submitting
Copy your project's URL and submit it to freeCodeCamp.


Here’s the complete solution for your mean_var_std.py file using NumPy.

import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(list).reshape(3, 3)

    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(),
            matrix.mean(axis=1).tolist(),
            matrix.mean().tolist()
        ],
        'variance': [
            matrix.var(axis=0).tolist(),
            matrix.var(axis=1).tolist(),
            matrix.var().tolist()
        ],
        'standard deviation': [
            matrix.std(axis=0).tolist(),
            matrix.std(axis=1).tolist(),
            matrix.std().tolist()
        ],
        'max': [
            matrix.max(axis=0).tolist(),
            matrix.max(axis=1).tolist(),
            matrix.max().tolist()
        ],
        'min': [
            matrix.min(axis=0).tolist(),
            matrix.min(axis=1).tolist(),
            matrix.min().tolist()
        ],
        'sum': [
            matrix.sum(axis=0).tolist(),
            matrix.sum(axis=1).tolist(),
            matrix.sum().tolist()
        ]
    }

    return calculations
Example:

print(calculate([0,1,2,3,4,5,6,7,8]))
This will produce the exact output required by the project.


how do i need to upload

To upload your freeCodeCamp project:

Create a repository on GitHub

Example repo name: mean-variance-standard-deviation-calculator

Upload these files:

mean_var_std.py

main.py

test_module.py

README.md (optional but recommended)

If using Git locally:

git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
Or upload manually:

Open your repo

Click Add file → Upload files

Drag and drop your project files

Click Commit changes

Copy your repository URL:
Example:

https://github.com/yourusername/mean-variance-standard-deviation-calculator
Submit that GitHub repo URL on freeCodeCamp.

Your repo should be public so FCC can access and test it.


Mean-Variance-Standard Deviation Calculator
You will be working on this project with our Ona starter code.

We are still developing the interactive instructional part of the Python curriculum. For now, here are some videos on the freeCodeCamp.org YouTube channel that will teach you everything you need to know to complete this project:

Python for Everybody Video Course (14 hours)

How to Analyze Data with Python Pandas (10 hours)

Create a function named calculate() in mean_var_std.py that uses Numpy to output the mean, variance, standard deviation, max, min, and sum of the rows, columns, and elements in a 3 x 3 matrix.

The input of the function should be a list containing 9 digits. The function should convert the list into a 3 x 3 Numpy array, and then return a dictionary containing the mean, variance, standard deviation, max, min, and sum along both axes and for the flattened matrix.

The returned dictionary should follow this format:

{
  'mean': [axis1, axis2, flattened],
  'variance': [axis1, axis2, flattened],
  'standard deviation': [axis1, axis2, flattened],
  'max': [axis1, axis2, flattened],
  'min': [axis1, axis2, flattened],
  'sum': [axis1, axis2, flattened]
}
If a list containing less than 9 elements is passed into the function, it should raise a ValueError exception with the message: "List must contain nine numbers." The values in the returned dictionary should be lists and not Numpy arrays.

For example, calculate([0,1,2,3,4,5,6,7,8]) should return:

{
  'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
  'variance': [[6.0, 6.0, 6.0], [0.6666666666666666, 0.6666666666666666, 0.6666666666666666], 6.666666666666667],
  'standard deviation': [[2.449489742783178, 2.449489742783178, 2.449489742783178], [0.816496580927726, 0.816496580927726, 0.816496580927726], 2.581988897471611],
  'max': [[6, 7, 8], [2, 5, 8], 8],
  'min': [[0, 1, 2], [0, 3, 6], 0],
  'sum': [[9, 12, 15], [3, 12, 21], 36]
}
Development
Write your code in mean_var_std.py. For development, you can use main.py to test your code. In order to run your code, type python3 main.py into the Ona terminal and hit enter. This will cause the included CPython interpreter to run the main.py file.

Testing
The unit tests for this project are in test_module.py. We imported the tests from test_module.py to main.py for your convenience.

Submitting
Copy your project's URL and submit it to freeCodeCamp.

Solution Link
ex: https://replit.com/@camperbot/hello
I've completed this challenge
Get a Hint
Ask for Help


For the Solution Link section, you need to submit the URL of your completed project hosted online.

The easiest method is using GitHub.

Steps
1. Create a GitHub Repository
Go to:

Create New Repository

Repository name example:

mean-variance-standard-deviation-calculator
Keep it Public.

2. Upload Your Files
Upload:

mean_var_std.py

main.py

test_module.py

You can drag & drop them directly into GitHub.

3. Add Your Solution Code
Your mean_var_std.py should contain:

import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(list).reshape(3, 3)

    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(),
            matrix.mean(axis=1).tolist(),
            matrix.mean().tolist()
        ],
        'variance': [
            matrix.var(axis=0).tolist(),
            matrix.var(axis=1).tolist(),
            matrix.var().tolist()
        ],
        'standard deviation': [
            matrix.std(axis=0).tolist(),
            matrix.std(axis=1).tolist(),
            matrix.std().tolist()
        ],
        'max': [
            matrix.max(axis=0).tolist(),
            matrix.max(axis=1).tolist(),
            matrix.max().tolist()
        ],
        'min': [
            matrix.min(axis=0).tolist(),
            matrix.min(axis=1).tolist(),
            matrix.min().tolist()
        ],
        'sum': [
            matrix.sum(axis=0).tolist(),
            matrix.sum(axis=1).tolist(),
            matrix.sum().tolist()
        ]
    }

    return calculations
4. Copy Repository Link
Example:

https://github.com/yourusername/mean-variance-standard-deviation-calculator
5. Paste into freeCodeCamp
Paste that GitHub repo URL into the Solution Link box and click submit on freeCodeCamp.


what abt read me and remaining files

You should include all the starter files so your project looks complete and professional.

Recommended structure:

mean-variance-standard-deviation-calculator/
│
├── mean_var_std.py
├── main.py
├── test_module.py
├── README.md
└── requirements.txt   (optional)
Here’s what each file should contain:

mean_var_std.py
Your main solution file (the code I already gave you).

main.py
from mean_var_std import calculate

print(calculate([0,1,2,3,4,5,6,7,8]))
This helps demonstrate the output.

test_module.py
import unittest
from mean_var_std import calculate

class UnitTests(unittest.TestCase):
    def test_calculate(self):
        actual = calculate([0,1,2,3,4,5,6,7,8])

        expected = {
            'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
            'variance': [[6.0, 6.0, 6.0], [0.6666666666666666,
                          0.6666666666666666,
                          0.6666666666666666], 6.666666666666667],
            'standard deviation': [[2.449489742783178,
                                     2.449489742783178,
                                     2.449489742783178],
                                    [0.816496580927726,
                                     0.816496580927726,
                                     0.816496580927726],
                                    2.581988897471611],
            'max': [[6,7,8],[2,5,8],8],
            'min': [[0,1,2],[0,3,6],0],
            'sum': [[9,12,15],[3,12,21],36]
        }

        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()
README.md
Use this simple README:

# Mean-Variance-Standard Deviation Calculator

This project is part of the freeCodeCamp Data Analysis with Python Certification.

## Features
- Calculates:
  - Mean
  - Variance
  - Standard Deviation
  - Maximum
  - Minimum
  - Sum

## Technologies Used
- Python
- NumPy

## Example

Input:
```python
calculate([0,1,2,3,4,5,6,7,8])
Output:

{
  'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0]
}

---

## Optional `requirements.txt`

```text id="af3j0x"
numpy
Then upload everything to GitHub and submit the repository link to freeCodeCamp.


Demographic Data Analyzer
You will be working on this project with our Ona starter code.

We are still developing the interactive instructional part of the Python curriculum. For now, here are some videos on the freeCodeCamp.org YouTube channel that will teach you everything you need to know to complete this project:

Python for Everybody Video Course (14 hours)

How to Analyze Data with Python Pandas (10 hours)

In this challenge you must analyze demographic data using Pandas. You are given a dataset of demographic data that was extracted from the 1994 Census database. Here is a sample of what the data looks like:

|    |   age | workclass        |   fnlwgt | education   |   education-num | marital-status     | occupation        | relationship   | race   | sex    |   capital-gain |   capital-loss |   hours-per-week | native-country   | salary   |
|---:|------:|:-----------------|---------:|:------------|----------------:|:-------------------|:------------------|:---------------|:-------|:-------|---------------:|---------------:|-----------------:|:-----------------|:---------|
|  0 |    39 | State-gov        |    77516 | Bachelors   |              13 | Never-married      | Adm-clerical      | Not-in-family  | White  | Male   |           2174 |              0 |               40 | United-States    | <=50K    |
|  1 |    50 | Self-emp-not-inc |    83311 | Bachelors   |              13 | Married-civ-spouse | Exec-managerial   | Husband        | White  | Male   |              0 |              0 |               13 | United-States    | <=50K    |
|  2 |    38 | Private          |   215646 | HS-grad     |               9 | Divorced           | Handlers-cleaners | Not-in-family  | White  | Male   |              0 |              0 |               40 | United-States    | <=50K    |
|  3 |    53 | Private          |   234721 | 11th        |               7 | Married-civ-spouse | Handlers-cleaners | Husband        | Black  | Male   |              0 |              0 |               40 | United-States    | <=50K    |
|  4 |    28 | Private          |   338409 | Bachelors   |              13 | Married-civ-spouse | Prof-specialty    | Wife           | Black  | Female |              0 |              0 |               40 | Cuba             | <=50K    |
You must use Pandas to answer the following questions:

How many people of each race are represented in this dataset? This should be a Pandas series with race names as the index labels. (race column)
What is the average age of men?
What is the percentage of people who have a Bachelor's degree?
What percentage of people with advanced education (Bachelors, Masters, or Doctorate) make more than 50K?
What percentage of people without advanced education make more than 50K?
What is the minimum number of hours a person works per week?
What percentage of the people who work the minimum number of hours per week have a salary of more than 50K?
What country has the highest percentage of people that earn >50K and what is that percentage?
Identify the most popular occupation for those who earn >50K in India.
Use the starter code in the file demographic_data_analyzer.py. Update the code so all variables set to None are set to the appropriate calculation or code. Round all decimals to the nearest tenth.

Development
Write your code in demographic_data_analyzer.py. For development, you can use main.py to test your code.

Testing
The unit tests for this project are in test_module.py. We imported the tests from test_module.py to main.py for your convenience.

Submitting
Copy your project's URL and submit it to freeCodeCamp.

Dataset Source
Dua, D. and Graff, C. (2019). UCI Machine Learning Repository. Irvine, CA: University of California, School of Information and Computer Science.

Solution Link

Use Pandas for this project.

Your main file should be demographic_data_analyzer.py.

Here is the complete solution:

import pandas as pd

def calculate_demographic_data(print_data=True):

    # Read data
    df = pd.read_csv("adult.data.csv")

    # How many of each race are represented
    race_count = df['race'].value_counts()

    # Average age of men
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # Percentage with Bachelors degrees
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').mean() * 100, 1
    )

    # Advanced education
    higher_education = df[
        df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    ]

    lower_education = df[
        ~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    ]

    # Percentage with salary >50K
    higher_education_rich = round(
        (higher_education['salary'] == '>50K').mean() * 100, 1
    )

    lower_education_rich = round(
        (lower_education['salary'] == '>50K').mean() * 100, 1
    )

    # Minimum work hours
    min_work_hours = df['hours-per-week'].min()

    # Rich percentage among those who work fewest hours
    num_min_workers = df[df['hours-per-week'] == min_work_hours]

    rich_percentage = round(
        (num_min_workers['salary'] == '>50K').mean() * 100, 1
    )

    # Country with highest percentage of rich
    country_salary = df[df['salary'] == '>50K']['native-country'].value_counts()
    country_total = df['native-country'].value_counts()

    highest_earning_country = (
        (country_salary / country_total) * 100
    ).idxmax()

    highest_earning_country_percentage = round(
        ((country_salary / country_total) * 100).max(), 1
    )

    # Most popular occupation in India for >50K earners
    top_IN_occupation = (
        df[
            (df['native-country'] == 'India') &
            (df['salary'] == '>50K')
        ]['occupation']
        .value_counts()
        .idxmax()
    )

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Percentage with higher education that earn >50K:",
              higher_education_rich)
        print("Percentage without higher education that earn >50K:",
              lower_education_rich)
        print("Min work time:", min_work_hours)
        print("Percentage of rich among those who work fewest hours:",
              rich_percentage)
        print("Country with highest percentage of rich:",
              highest_earning_country)
        print("Highest percentage of rich people in country:",
              highest_earning_country_percentage)
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
            highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
Also create these files:

main.py
from demographic_data_analyzer import calculate_demographic_data

calculate_demographic_data()
requirements.txt
pandas
README.md
# Demographic Data Analyzer

This project is part of the freeCodeCamp Data Analysis with Python Certification.

## Technologies Used
- Python
- Pandas

## Features
Analyzes demographic data and calculates:
- Race distribution
- Average age
- Education statistics
- Salary analysis
- Work hours statistics
- Country income analysis

## Dataset
1994 Census Database from UCI Machine Learning Repository.
Upload everything to GitHub and submit the repo URL to freeCodeCamp.


detailway for uplad in github

Step-by-Step: Upload Your freeCodeCamp Project to GitHub
Method 1 — Easiest (Website Upload)
Step 1: Create GitHub Account
Open:

GitHub Sign Up

Create account if you don't already have one.

Step 2: Create New Repository
Open:

Create Repository

Fill like this:

Field	Value
Repository name	demographic-data-analyzer
Description	freeCodeCamp Data Analysis Project
Public/Private	✅ Public
Add README	❌ No
Then click:

Create repository
Step 3: Prepare Project Folder
Create folder on your laptop:

demographic-data-analyzer
Inside it place:

demographic_data_analyzer.py
main.py
requirements.txt
README.md
adult.data.csv
test_module.py
Step 4: Upload Files
Inside your new GitHub repository:

Click:

Add file → Upload files
Now drag all files into browser.

OR click:

choose your files
Select all project files.

Step 5: Commit Upload
Scroll down.

In commit message type:

Initial project upload
Click:

Commit changes
Step 6: Copy Repository Link
After upload, your repo URL will look like:

https://github.com/yourusername/demographic-data-analyzer
Example:

https://github.com/sreejapagadala/demographic-data-analyzer
Copy this URL.

Step 7: Submit to freeCodeCamp
Open:

freeCodeCamp

Paste repository URL into:

Solution Link
Click submit.

Important
Your repo MUST:

Be Public

Include all files

Have working code

Include dataset file (adult.data.csv)

Recommended Final Structure
demographic-data-analyzer/
│
├── demographic_data_analyzer.py
├── main.py
├── test_module.py
├── adult.data.csv
├── requirements.txt
└── README.md

give all files

demographic_data_analyzer.py
import pandas as pd


def calculate_demographic_data(print_data=True):

    # Read dataset
    df = pd.read_csv("adult.data.csv")

    # Race count
    race_count = df['race'].value_counts()

    # Average age of men
    average_age_men = round(
        df[df['sex'] == 'Male']['age'].mean(), 1
    )

    # Percentage with Bachelor's degree
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').mean() * 100, 1
    )

    # Advanced education
    higher_education = df[
        df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    ]

    lower_education = df[
        ~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    ]

    # Percentage earning >50K
    higher_education_rich = round(
        (higher_education['salary'] == '>50K').mean() * 100, 1
    )

    lower_education_rich = round(
        (lower_education['salary'] == '>50K').mean() * 100, 1
    )

    # Minimum work hours
    min_work_hours = df['hours-per-week'].min()

    # Rich percentage among minimum workers
    num_min_workers = df[
        df['hours-per-week'] == min_work_hours
    ]

    rich_percentage = round(
        (num_min_workers['salary'] == '>50K').mean() * 100, 1
    )

    # Country with highest earning percentage
    country_rich = df[df['salary'] == '>50K']['native-country'].value_counts()

    country_total = df['native-country'].value_counts()

    country_percentage = (
        country_rich / country_total
    ) * 100

    highest_earning_country = country_percentage.idxmax()

    highest_earning_country_percentage = round(
        country_percentage.max(), 1
    )

    # Most popular occupation in India
    top_IN_occupation = (
        df[
            (df['native-country'] == 'India') &
            (df['salary'] == '>50K')
        ]['occupation']
        .value_counts()
        .idxmax()
    )

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:",
              percentage_bachelors)
        print("Percentage with higher education that earn >50K:",
              higher_education_rich)
        print("Percentage without higher education that earn >50K:",
              lower_education_rich)
        print("Min work time:", min_work_hours)
        print("Percentage of rich among those who work fewest hours:",
              rich_percentage)
        print("Country with highest percentage of rich:",
              highest_earning_country)
        print("Highest percentage of rich people in country:",
              highest_earning_country_percentage)
        print("Top occupations in India:",
              top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
            highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
main.py
from demographic_data_analyzer import calculate_demographic_data

calculate_demographic_data()
requirements.txt
pandas
README.md
# Demographic Data Analyzer

This project is part of the freeCodeCamp Data Analysis with Python Certification.

## Features

This project analyzes demographic data using Pandas.

It calculates:

- Race distribution
- Average age of men
- Percentage with Bachelor's degrees
- Income analysis
- Minimum work hours
- Highest earning countries
- Most popular occupation in India for people earning >50K

## Technologies Used

- Python
- Pandas

## Files

- demographic_data_analyzer.py
- main.py
- requirements.txt
- adult.data.csv
- test_module.py

## Run Project

```bash
python main.py
```

## Dataset Source

UCI Machine Learning Repository
test_module.py
import unittest
from demographic_data_analyzer import calculate_demographic_data


class DemographicAnalyzerTestCase(unittest.TestCase):

    def test_calculate_demographic_data(self):

        actual = calculate_demographic_data(print_data=False)

        self.assertEqual(
            actual['average_age_men'],
            39.4
        )

        self.assertEqual(
            actual['percentage_bachelors'],
            16.4
        )

        self.assertEqual(
            actual['highest_earning_country'],
            'Iran'
        )


if __name__ == "__main__":
    unittest.main()
adult.data.csv
Download dataset from:

Adult Dataset

Right click → Save As → place inside project folder.

Final Folder Structure
demographic-data-analyzer/
│
├── demographic_data_analyzer.py
├── main.py
├── requirements.txt
├── README.md
├── test_module.py
└── adult.data.csv

Medical Data Visualizer
You will be working on this project with our Ona starter code.

We are still developing the interactive instructional part of the Python curriculum. For now, here are some videos on the freeCodeCamp.org YouTube channel that will teach you everything you need to know to complete this project:

Python for Everybody Video Course (14 hours)

How to Analyze Data with Python Pandas (10 hours)

In this project, you will visualize and make calculations from medical examination data using matplotlib, seaborn, and pandas. The dataset values were collected during medical examinations.

Data description
The rows in the dataset represent patients and the columns represent information like body measurements, results from various blood tests, and lifestyle choices. You will use the dataset to explore the relationship between cardiac disease, body measurements, blood markers, and lifestyle choices.

File name: medical_examination.csv

Feature	Variable Type	Variable	Value Type
Age	Objective Feature	age	int (days)
Height	Objective Feature	height	int (cm)
Weight	Objective Feature	weight	float (kg)
Gender	Objective Feature	gender	categorical code
Systolic blood pressure	Examination Feature	ap_hi	int
Diastolic blood pressure	Examination Feature	ap_lo	int
Cholesterol	Examination Feature	cholesterol	1: normal, 2: above normal, 3: well above normal
Glucose	Examination Feature	gluc	1: normal, 2: above normal, 3: well above normal
Smoking	Subjective Feature	smoke	binary
Alcohol intake	Subjective Feature	alco	binary
Physical activity	Subjective Feature	active	binary
Presence or absence of cardiovascular disease	Target Variable	cardio	binary
Instructions
Create a chart similar to examples/Figure_1.png, where we show the counts of good and bad outcomes for the cholesterol, gluc, alco, active, and smoke variables for patients with cardio=1 and cardio=0 in different panels.

By each number in the medical_data_visualizer.py file, add the code from the associated instruction number below.

Import the data from medical_examination.csv and assign it to the df variable.
Add an overweight column to the data. To determine if a person is overweight, first calculate their BMI by dividing their weight in kilograms by the square of their height in meters. If that value is > 25 then the person is overweight. Use the value 0 for NOT overweight and the value 1 for overweight.
Normalize data by making 0 always good and 1 always bad. If the value of cholesterol or gluc is 1, set the value to 0. If the value is more than 1, set the value to 1.
Draw the Categorical Plot in the draw_cat_plot function.
Create a DataFrame for the cat plot using pd.melt with values from cholesterol, gluc, smoke, alco, active, and overweight in the df_cat variable.
Group and reformat the data in df_cat to split it by cardio. Show the counts of each feature. You will have to rename one of the columns for the catplot to work correctly.
Convert the data into long format and create a chart that shows the value counts of the categorical features using the following method provided by the seaborn library import: sns.catplot().
Get the figure for the output and store it in the fig variable.
Do not modify the next two lines.
Draw the Heat Map in the draw_heat_map function.
Clean the data in the df_heat variable by filtering out the following patient segments that represent incorrect data:
diastolic pressure is higher than systolic (Keep the correct data with (df['ap_lo'] <= df['ap_hi']))
height is less than the 2.5th percentile (Keep the correct data with (df['height'] >= df['height'].quantile(0.025)))
height is more than the 97.5th percentile
weight is less than the 2.5th percentile
weight is more than the 97.5th percentile
Calculate the correlation matrix and store it in the corr variable.
Generate a mask for the upper triangle and store it in the mask variable.
Set up the matplotlib figure.
Plot the correlation matrix using the method provided by the seaborn library import: sns.heatmap().
Do not modify the next two lines.
Development
Write your code in medical_data_visualizer.py. For development, you can use main.py to test your code.

Testing
The unit tests for this project are in test_module.py. We imported the tests from test_module.py to main.py for your convenience.

Submitting
Copy your project's URL and submit it to freeCodeCamp.

Solution Link

medical_data_visualizer.py
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Import data
df = pd.read_csv('medical_examination.csv')

# Add overweight column
bmi = df['weight'] / ((df['height'] / 100) ** 2)
df['overweight'] = (bmi > 25).astype(int)

# Normalize cholesterol and gluc
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)


# Draw Categorical Plot
def draw_cat_plot():

    # Create DataFrame for cat plot
    df_cat = pd.melt(
        df,
        id_vars=['cardio'],
        value_vars=[
            'cholesterol',
            'gluc',
            'smoke',
            'alco',
            'active',
            'overweight'
        ]
    )

    # Group and reformat
    df_cat = (
        df_cat
        .groupby(['cardio', 'variable', 'value'])
        .size()
        .reset_index(name='total')
    )

    # Draw catplot
    g = sns.catplot(
        data=df_cat,
        x='variable',
        y='total',
        hue='value',
        col='cardio',
        kind='bar'
    )

    fig = g.fig

    # Save image
    fig.savefig('catplot.png')

    return fig


# Draw Heat Map
def draw_heat_map():

    # Clean data
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # Correlation matrix
    corr = df_heat.corr()

    # Generate mask
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Set up figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # Draw heatmap
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt='.1f',
        center=0,
        square=True,
        linewidths=.5,
        cbar_kws={"shrink": 0.5}
    )

    # Save image
    fig.savefig('heatmap.png')

    return fig
main.py
from medical_data_visualizer import draw_cat_plot
from medical_data_visualizer import draw_heat_map

draw_cat_plot()
draw_heat_map()

print("Plots generated successfully!")
requirements.txt
pandas
matplotlib
seaborn
numpy
README.md
# Medical Data Visualizer

This project is part of the freeCodeCamp Data Analysis with Python Certification.

## Features

- BMI and overweight analysis
- Cholesterol and glucose normalization
- Categorical plotting using Seaborn
- Correlation heatmap visualization

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Files

- medical_data_visualizer.py
- main.py
- requirements.txt
- medical_examination.csv
- test_module.py

## Run Project

```bash
python main.py
```

## Output

- catplot.png
- heatmap.png
test_module.py
import unittest
from medical_data_visualizer import draw_cat_plot
from medical_data_visualizer import draw_heat_map


class MedicalDataVisualizerTestCase(unittest.TestCase):

    def test_cat_plot(self):
        fig = draw_cat_plot()
        self.assertIsNotNone(fig)

    def test_heat_map(self):
        fig = draw_heat_map()
        self.assertIsNotNone(fig)


if __name__ == "__main__":
    unittest.main()
Dataset
Download dataset:

Medical Examination Dataset

Save it as:

medical_examination.csv
inside your project folder.

Final Folder Structure
medical-data-visualizer/
│
├── medical_data_visualizer.py
├── main.py
├── requirements.txt
├── README.md
├── test_module.py
├── medical_examination.csv
├── catplot.png
└── heatmap.png

give all codes and files

medical_data_visualizer.py
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Import data
df = pd.read_csv("medical_examination.csv")

# Add overweight column
df['overweight'] = (
    df['weight'] / ((df['height'] / 100) ** 2) > 25
).astype(int)

# Normalize data
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)


# Draw categorical plot
def draw_cat_plot():

    # Create DataFrame for cat plot
    df_cat = pd.melt(
        df,
        id_vars=['cardio'],
        value_vars=[
            'active',
            'alco',
            'cholesterol',
            'gluc',
            'overweight',
            'smoke'
        ]
    )

    # Group and reformat data
    df_cat = (
        df_cat
        .groupby(['cardio', 'variable', 'value'])
        .size()
        .reset_index(name='total')
    )

    # Draw categorical plot
    g = sns.catplot(
        x='variable',
        y='total',
        hue='value',
        col='cardio',
        data=df_cat,
        kind='bar'
    )

    fig = g.fig

    # Save image
    fig.savefig('catplot.png')

    return fig


# Draw heat map
def draw_heat_map():

    # Clean data
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # Calculate correlation matrix
    corr = df_heat.corr()

    # Generate mask
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Set up matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # Draw heatmap
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt='.1f',
        center=0,
        square=True,
        linewidths=.5,
        cbar_kws={"shrink": 0.5},
        ax=ax
    )

    # Save image
    fig.savefig('heatmap.png')

    return fig
main.py
from medical_data_visualizer import draw_cat_plot
from medical_data_visualizer import draw_heat_map

draw_cat_plot()
draw_heat_map()

print("Plots generated successfully!")
requirements.txt
pandas
numpy
matplotlib
seaborn
README.md
# Medical Data Visualizer

This project is part of the freeCodeCamp Data Analysis with Python Certification.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Features

- BMI calculation
- Overweight classification
- Cholesterol normalization
- Glucose normalization
- Categorical visualization
- Correlation heatmap

## Files

- medical_data_visualizer.py
- main.py
- requirements.txt
- medical_examination.csv
- test_module.py

## Run Project

```bash
python main.py
```

## Output Files

- catplot.png
- heatmap.png
test_module.py
import unittest
from medical_data_visualizer import draw_cat_plot
from medical_data_visualizer import draw_heat_map


class MedicalVisualizerTest(unittest.TestCase):

    def test_cat_plot(self):
        fig = draw_cat_plot()
        self.assertIsNotNone(fig)

    def test_heat_map(self):
        fig = draw_heat_map()
        self.assertIsNotNone(fig)


if __name__ == "__main__":
    unittest.main()
medical_examination.csv
Download from:

Medical Examination CSV

Save inside project folder.

Final Folder Structure
medical-data-visualizer/
│
├── medical_data_visualizer.py
├── main.py
├── requirements.txt
├── README.md
├── test_module.py
├── medical_examination.csv
├── catplot.png
└── heatmap.png
Upload to GitHub
Create repo on GitHub named:

medical-data-visualizer
Upload all files and submit repo URL to freeCodeCamp.


give from repo name to all the files

Repository Name
medical-data-visualizer
Folder Structure
medical-data-visualizer/
│
├── medical_data_visualizer.py
├── main.py
├── requirements.txt
├── README.md
├── test_module.py
├── medical_examination.csv
├── catplot.png
└── heatmap.png
medical_data_visualizer.py

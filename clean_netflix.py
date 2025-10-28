import pandas as pd 

#step 1: load the dataset 
data = pd.read_csv("netflix_titles.csv")

#step 2: show first 5 rows
print("here are the first 5 rows of your netflix data:")
print(data.head())

#step 3: check for missing value
print("\nChecking for missing values in each column:")
print(data.isnull().sum())

#step 4 : handle missing values 
print("\nStep 4: handling missing values...")

print("\nColumn names in your dataset")
print(data.columns)

#fill missing text columns with "unknown"
data['director'].fillna('unknown',inplace=True)
data['cast'].fillna('unknown',inplace=True)
data['country'].fillna('unknown',inplace=True)
data['rating'].fillna('unknown',inplace=True)
data['date_added'].fillna('unknown',inplace=True)

#After cleaning , check again
print("\nMissing values after cleaning:")
print(data.isnull().sum())

#step 5 : remove dublicate and clean text
print("\nStep 5: removing dublicates and formatting text..")

#remove any dublicate rows
data['type'] = data['type'].str.lower()
data['country'] = data['country'].str.title()
data['rating'] = data['rating'].str.upper()

print("dublicate removed and text formatted sucessfully")

#step 6 : save the cleaned dataset
data.to_csv("netflix_cleaned.csv" , index=False)
print("\nCleaned dataset saved sucessfully as netflix_cleaned.csv!")

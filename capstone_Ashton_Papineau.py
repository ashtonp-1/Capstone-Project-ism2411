#ism2411 Capstone - Accounting dataset analysis
#Author: Ashton Papineau
#date: 12/6/26

#Business Questions:
#1. Which venders have the highest late-payment rates?
#2. which expense categories account for the largest net spending?
#3. How does spending change throughout the year? 

#imports
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import pathlib as path

#1. Load the data
df = pd.read_csv('data/capstone_accounting.csv')

print("uncleaned data:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe())

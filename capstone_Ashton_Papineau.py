#ism2411 Capstone - Accounting dataset analysis
#Author: Ashton Papineau
#date: 12/6/26

#Business Questions:
#1. Which venders have the highest late-payment rates?
#2. How does spending change throughout the year?
#3. Which departments spend the most, and on what? 

#Ai Disclosure - Used Built in helper in VS Code (fairly certain its an AI)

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

#2. Clean the data

#Standardize column names
df.columns = df.columns.str.lower().str.replace(' ', '_', regex=False)

#Fix Dates
df['invoice_date'] = pd.to_datetime(
    df['invoice_date'], format="mixed", errors='coerce'
)

# Remove $ signs and commas from amounts

df['amount'] = pd.to_numeric(
    df['amount'].str.replace('$', '', regex=False).str.replace(',', '', regex=False), 
    errors='coerce'
)

#Fix capitalization, spaces, and spelling

df['expense_category'] = df['expense_category'].str.strip().str.title()
df['expense_category'] = df['expense_category'].replace({
    'Office Supplies': 'Office Supplies',
    'Sofware': 'Software',
})

#convert payment days to numbers
df['days_to_pay'] = pd.to_numeric(df['days_to_pay'], errors='coerce')

#fill missing departments and remove extra spaces
df['department'] = df['department'].fillna('Unknown').str.strip()
df['vendor'] = df['vendor'].fillna('Unknown').str.strip()

#remove impossible payment time
df.loc[df['days_to_pay'] == 9999, 'days_to_pay'] = pd.NA

#remove duplicates
df = df.drop_duplicates()

print("\ncleaned data:", df.shape)
print(df.isnull().sum())

#3. derived columns

# Get allowed payment days from payment terms 
df['payment_terms_days'] = pd.to_numeric(
    df['payment_terms'].str.extract(r'(\d+)')[0],
    errors='coerce'
)

#identify late payments
df['late_payment'] =(
    df['days_to_pay'] > df['payment_terms_days']
)

#get invoice month
df['month'] = df['invoice_date'].dt.month

#4. Descriptive summary

print('\nDescriptive Statistics:')
print(df.describe())

print('\nspending by department:')
print(df.groupby('department')['amount'].sum())

#Set chart style
sns.set_theme(style='whitegrid')

#5. Business Question 1:
# Which vendors have the highest late-payment rates?

payments = df.dropna(
    subset=['days_to_pay','payment_terms_days']
)

vendor_late = (
    payments.groupby('vendor')['late_payment'].mean()*100
).sort_values().reset_index(name='late_payment')

term_late = (
    payments.groupby('payment_terms')['late_payment'].mean()*100  
).sort_values().reset_index(name='late_payment')

print('\nLate Payment Rates by Vendor:')
print(vendor_late)

print('\nLate Payment Rates by Payment Terms:')
print(term_late)

#Creating chart

sns.barplot(data=vendor_late, x='late_payment', y='vendor')
plt.title('Late Payment Rates by Vendor')
plt.xlabel('Late Payment Rate (%)')
plt.ylabel('Vendor')
plt.tight_layout()
plt.savefig('charts/late_payment_by_vendor.png')
plt.show()
plt.close()

# Bar graph of percent rate of latepayments (x) in relation to Vendors (y).

#6.
# Business Question 2:
#2. How does spending change throughout the year?
#Creates variables for use then prints them

monthly_spending = (
    df.dropna(subset=['invoice_date'])
    .groupby('month')['amount'].sum()
    .reindex(range(1, 13), fill_value=0)
    .rename_axis('month')
    .reset_index(name='amount')
)

print('\nMonthly Net Spending:')
print(monthly_spending)

#Creates lineplot

sns.lineplot(
    data=monthly_spending,
    x='month',
    y='amount',
    marker='o'
)

#Edits the Plot

plt.title('Monthly Net Invoice Spending')
plt.xlabel('Month')
plt.ylabel('Net Amount ($M)')
plt.xticks(range(1,13))
plt.tight_layout()
plt.savefig('charts/monthly_net_invoice_spending.png', dpi=150)
plt.show()
plt.close()

#Shows the Collective amount spent on invoicesin the Millions by month 


#7.
#Business Question 3.
# Which departments spend the most, and on what? 

#Set variable
department_spending = (
    df.groupby('department', as_index=False)['amount']
    .sum()
    .sort_values('amount')
)

category_spending =df.groupby(
    ['department', 'expense_category']
)['amount'].sum().sort_values(ascending=False)

print('\nSpending by Department:')
print(department_spending)

print('\n Spending by Department and Category')
print(category_spending)

#Seaborn Set up of chart

sns.barplot(
    data = department_spending,
    x = 'amount',
    y = 'department'
)
#Labling the Chart

plt.title("Net Spending by department")
plt.xlabel('Netamount ($M)')
plt.ylabel('Department')
plt.tight_layout()
plt.savefig('charts/net_spending_by_department')
plt.show()
plt.close()

# Net spending measured in millions is compared to the department

#8. Saving Clean Data

df.to_csv('data/clean_data.csv', index = False)

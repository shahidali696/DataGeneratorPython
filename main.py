import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import uuid

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
NUM_COMPANIES = 10
NUM_EMPLOYEES_PER_COMPANY = 60
NUM_TRANSACTIONS_PER_COMPANY = 2500
NUM_SALES_RECORDS_PER_COMPANY = 2500
NUM_EXPENSES_PER_COMPANY = 1500

# Date range for generating time-based data
START_DATE = datetime(2020, 1, 1)
END_DATE = datetime(2023, 12, 31)

# Oil and gas company names
COMPANY_NAMES = [
    "ExxonMobil", "Shell", "BP", "Chevron", "TotalEnergies",
    "ConocoPhillips", "Eni", "Equinor", "Repsol", "Sinopec"
]

# Oil and gas products
PRODUCTS = [
    "Crude Oil", "Natural Gas", "Gasoline", "Diesel", "Jet Fuel",
    "Liquefied Natural Gas (LNG)", "Petrochemicals", "Lubricants", "Kerosene", "Fuel Oil"
]

# Department names
DEPARTMENTS = [
    "Exploration", "Drilling", "Production", "Refining", "Transportation",
    "Marketing", "Finance", "HR", "IT", "Health & Safety", "Research & Development"
]

# Job titles
JOB_TITLES = [
    "Petroleum Engineer", "Geologist", "Drilling Engineer", "Reservoir Engineer",
    "Refinery Operator", "Pipeline Engineer", "Health & Safety Officer", "Financial Analyst",
    "HR Manager", "IT Specialist", "Research Scientist", "Field Technician"
]

# Chart of Accounts Structure for Oil & Gas Companies
CHART_OF_ACCOUNTS = {
    "1000": {"name": "Assets", "type": "Balance Sheet"},
    "1100": {"name": "Current Assets", "type": "Balance Sheet", "parent": "1000"},
    "1110": {"name": "Cash and Cash Equivalents", "type": "Balance Sheet", "parent": "1100"},
    "1120": {"name": "Accounts Receivable", "type": "Balance Sheet", "parent": "1100"},
    "1130": {"name": "Inventory", "type": "Balance Sheet", "parent": "1100"},
    "1140": {"name": "Prepaid Expenses", "type": "Balance Sheet", "parent": "1100"},
    "1200": {"name": "Non-Current Assets", "type": "Balance Sheet", "parent": "1000"},
    "1210": {"name": "Property, Plant & Equipment", "type": "Balance Sheet", "parent": "1200"},
    "1220": {"name": "Oil and Gas Properties", "type": "Balance Sheet", "parent": "1200"},
    "1230": {"name": "Accumulated Depreciation", "type": "Balance Sheet", "parent": "1200"},
    "1240": {"name": "Intangible Assets", "type": "Balance Sheet", "parent": "1200"},
    "1250": {"name": "Long-term Investments", "type": "Balance Sheet", "parent": "1200"},
    
    "2000": {"name": "Liabilities", "type": "Balance Sheet"},
    "2100": {"name": "Current Liabilities", "type": "Balance Sheet", "parent": "2000"},
    "2110": {"name": "Accounts Payable", "type": "Balance Sheet", "parent": "2100"},
    "2120": {"name": "Short-term Debt", "type": "Balance Sheet", "parent": "2100"},
    "2130": {"name": "Accrued Expenses", "type": "Balance Sheet", "parent": "2100"},
    "2140": {"name": "Taxes Payable", "type": "Balance Sheet", "parent": "2100"},
    "2200": {"name": "Non-Current Liabilities", "type": "Balance Sheet", "parent": "2000"},
    "2210": {"name": "Long-term Debt", "type": "Balance Sheet", "parent": "2200"},
    "2220": {"name": "Deferred Tax Liabilities", "type": "Balance Sheet", "parent": "2200"},
    "2230": {"name": "Asset Retirement Obligations", "type": "Balance Sheet", "parent": "2200"},
    
    "3000": {"name": "Equity", "type": "Balance Sheet"},
    "3100": {"name": "Share Capital", "type": "Balance Sheet", "parent": "3000"},
    "3200": {"name": "Retained Earnings", "type": "Balance Sheet", "parent": "3000"},
    "3300": {"name": "Treasury Stock", "type": "Balance Sheet", "parent": "3000"},
    
    "4000": {"name": "Revenue", "type": "Income Statement"},
    "4100": {"name": "Oil Sales", "type": "Income Statement", "parent": "4000"},
    "4200": {"name": "Gas Sales", "type": "Income Statement", "parent": "4000"},
    "4300": {"name": "Refined Product Sales", "type": "Income Statement", "parent": "4000"},
    "4400": {"name": "Other Revenue", "type": "Income Statement", "parent": "4000"},
    
    "5000": {"name": "Cost of Goods Sold", "type": "Income Statement"},
    "5100": {"name": "Lifting Costs", "type": "Income Statement", "parent": "5000"},
    "5200": {"name": "Transportation Costs", "type": "Income Statement", "parent": "5000"},
    "5300": {"name": "Refining Costs", "type": "Income Statement", "parent": "5000"},
    
    "6000": {"name": "Operating Expenses", "type": "Income Statement"},
    "6100": {"name": "Exploration Expenses", "type": "Income Statement", "parent": "6000"},
    "6110": {"name": "Seismic Costs", "type": "Income Statement", "parent": "6100"},
    "6120": {"name": "Exploratory Drilling", "type": "Income Statement", "parent": "6100"},
    "6200": {"name": "Production Expenses", "type": "Income Statement", "parent": "6000"},
    "6300": {"name": "General & Administrative", "type": "Income Statement", "parent": "6000"},
    "6400": {"name": "Selling & Marketing", "type": "Income Statement", "parent": "6000"},
    "6500": {"name": "Research & Development", "type": "Income Statement", "parent": "6000"},
    "6600": {"name": "Depreciation & Amortization", "type": "Income Statement", "parent": "6000"},
    
    "7000": {"name": "Other Income/Expenses", "type": "Income Statement"},
    "7100": {"name": "Interest Income", "type": "Income Statement", "parent": "7000"},
    "7200": {"name": "Interest Expense", "type": "Income Statement", "parent": "7000"},
    "7300": {"name": "Gain/Loss on Asset Sales", "type": "Income Statement", "parent": "7000"},
    "7400": {"name": "Foreign Exchange Gain/Loss", "type": "Income Statement", "parent": "7000"},
    
    "8000": {"name": "Taxes", "type": "Income Statement"},
    "8100": {"name": "Income Tax Expense", "type": "Income Statement", "parent": "8000"},
}

# Generate random date within range
def random_date(start, end):
    return start + timedelta(
        seconds=random.randint(0, int((end - start).total_seconds()))
    )

# Generate company data
def generate_companies(n):
    companies = []
    for i in range(n):
        company_id = f"CMP{str(i+1).zfill(3)}"
        name = COMPANY_NAMES[i]
        
        # Generate realistic financial metrics for oil and gas companies
        revenue = random.randint(50000, 500000)  # in millions
        operating_income = revenue * random.uniform(0.1, 0.3)
        net_income = operating_income * random.uniform(0.6, 0.9)
        total_assets = revenue * random.uniform(1.2, 2.5)
        total_liabilities = total_assets * random.uniform(0.4, 0.7)
        equity = total_assets - total_liabilities
        
        companies.append({
            "company_id": company_id,
            "name": name,
            "founded_year": random.randint(1950, 2010),
            "country": random.choice(["USA", "UK", "Netherlands", "France", "Norway", "China", "Brazil"]),
            "revenue_millions": revenue,
            "operating_income_millions": operating_income,
            "net_income_millions": net_income,
            "total_assets_millions": total_assets,
            "total_liabilities_millions": total_liabilities,
            "equity_millions": equity,
            "employees_count": random.randint(10000, 50000)
        })
    
    return pd.DataFrame(companies)

# Generate chart of accounts for each company
def generate_chart_of_accounts(companies_df):
    accounts = []
    for _, company in companies_df.iterrows():
        for account_code, account_details in CHART_OF_ACCOUNTS.items():
            # Determine if this is a parent account (has children)
            is_parent = any(acc["parent"] == account_code for acc in CHART_OF_ACCOUNTS.values() if "parent" in acc)
            
            # Generate opening balance based on account type
            if account_details["type"] == "Balance Sheet":
                if account_code.startswith("1"):  # Assets
                    balance = random.uniform(100000, 5000000) if not is_parent else 0
                elif account_code.startswith("2"):  # Liabilities
                    balance = random.uniform(50000, 2000000) if not is_parent else 0
                else:  # Equity
                    balance = random.uniform(100000, 3000000) if not is_parent else 0
            else:  # Income Statement accounts start with 0 balance
                balance = 0
            
            accounts.append({
                "account_id": f"ACC{account_code}_{company['company_id']}",
                "company_id": company["company_id"],
                "account_code": account_code,
                "account_name": account_details["name"],
                "account_type": account_details["type"],
                "parent_account": account_details.get("parent", ""),
                "opening_balance": round(balance, 2),
                "currency": "USD",
                "is_active": True
            })
    
    return pd.DataFrame(accounts)

# Generate journal entries
def generate_journal_entries(accounts_df, start_date, end_date):
    journal_entries = []
    transactions = []
    
    # Group accounts by company
    companies = accounts_df['company_id'].unique()
    
    for company_id in companies:
        company_accounts = accounts_df[accounts_df['company_id'] == company_id]
        income_accounts = company_accounts[company_accounts['account_type'] == 'Income Statement']
        balance_accounts = company_accounts[company_accounts['account_type'] == 'Balance Sheet']
        
        # Generate monthly journal entries
        current_date = start_date
        while current_date <= end_date:
            # Create monthly closing entry
            je_id = f"JE{len(journal_entries)+1:06d}"
            journal_entries.append({
                "journal_id": je_id,
                "company_id": company_id,
                "entry_date": current_date.replace(day=1).strftime("%Y-%m-%d"),
                "description": f"Monthly closing for {current_date.strftime('%B %Y')}",
                "debit_total": 0,  # Will be calculated
                "credit_total": 0,  # Will be calculated
                "status": "Posted"
            })
            
            # Generate revenue transactions
            revenue_amount = random.uniform(500000, 5000000)
            revenue_account = income_accounts[income_accounts['account_code'].str.startswith('4')].iloc[0]
            cash_account = balance_accounts[balance_accounts['account_code'] == '1110'].iloc[0]
            
            transactions.extend([
                {
                    "transaction_id": f"TRX{len(transactions)+1:08d}",
                    "journal_id": je_id,
                    "account_id": revenue_account['account_id'],
                    "debit_amount": 0,
                    "credit_amount": round(revenue_amount, 2),
                    "description": f"Revenue for {current_date.strftime('%B %Y')}"
                },
                {
                    "transaction_id": f"TRX{len(transactions)+1:08d}",
                    "journal_id": je_id,
                    "account_id": cash_account['account_id'],
                    "debit_amount": round(revenue_amount, 2),
                    "credit_amount": 0,
                    "description": f"Cash receipt for {current_date.strftime('%B %Y')}"
                }
            ])
            
            # Generate expense transactions
            for expense_code in ['6100', '6200', '6300', '6400']:
                expense_accounts = income_accounts[income_accounts['account_code'].str.startswith(expense_code)]
                if not expense_accounts.empty:
                    expense_amount = random.uniform(10000, 500000)
                    expense_account = expense_accounts.iloc[0]
                    ap_account = balance_accounts[balance_accounts['account_code'] == '2110'].iloc[0]
                    
                    transactions.extend([
                        {
                            "transaction_id": f"TRX{len(transactions)+1:08d}",
                            "journal_id": je_id,
                            "account_id": expense_account['account_id'],
                            "debit_amount": round(expense_amount, 2),
                            "credit_amount": 0,
                            "description": f"{expense_account['account_name']} for {current_date.strftime('%B %Y')}"
                        },
                        {
                            "transaction_id": f"TRX{len(transactions)+1:08d}",
                            "journal_id": je_id,
                            "account_id": ap_account['account_id'],
                            "debit_amount": 0,
                            "credit_amount": round(expense_amount, 2),
                            "description": f"AP for {expense_account['account_name']}"
                        }
                    ])
            
            # Move to next month
            if current_date.month == 12:
                current_date = current_date.replace(year=current_date.year + 1, month=1)
            else:
                current_date = current_date.replace(month=current_date.month + 1)
    
    # Calculate totals for journal entries
    for je in journal_entries:
        je_transactions = [t for t in transactions if t['journal_id'] == je['journal_id']]
        je['debit_total'] = sum(t['debit_amount'] for t in je_transactions)
        je['credit_total'] = sum(t['credit_amount'] for t in je_transactions)
    
    return pd.DataFrame(journal_entries), pd.DataFrame(transactions)

# Generate budget data
def generate_budgets(companies_df, accounts_df):
    budgets = []
    for _, company in companies_df.iterrows():
        company_accounts = accounts_df[accounts_df['company_id'] == company['company_id']]
        income_accounts = company_accounts[company_accounts['account_type'] == 'Income Statement']
        
        for year in range(2020, 2024):
            for _, account in income_accounts.iterrows():
                # Skip parent accounts
                if any(acc["parent"] == account['account_code'] for acc in CHART_OF_ACCOUNTS.values() if "parent" in acc):
                    continue
                
                # Base budget amount based on account type
                if account['account_code'].startswith('4'):  # Revenue
                    base_amount = random.randint(500000, 5000000)
                else:  # Expenses
                    base_amount = random.randint(10000, 500000)
                
                # Some variance year to year
                variance = random.uniform(0.8, 1.2)
                budgeted = round(base_amount * variance, 2)
                
                # Generate actuals (typically within 80-120% of budget)
                actual_variance = random.uniform(0.8, 1.2)
                actual = round(budgeted * actual_variance, 2)
                
                budgets.append({
                    "budget_id": f"BUD{str(len(budgets)+1).zfill(6)}",
                    "company_id": company["company_id"],
                    "account_id": account["account_id"],
                    "year": year,
                    "budgeted_amount": budgeted,
                    "actual_amount": actual,
                    "variance": round(actual - budgeted, 2),
                    "variance_percentage": round((actual - budgeted) / budgeted * 100, 2)
                })
    
    return pd.DataFrame(budgets)

# Generate employee data
def generate_employees(companies_df):
    employees = []
    for _, company in companies_df.iterrows():
        for i in range(NUM_EMPLOYEES_PER_COMPANY):
            hire_date = random_date(START_DATE, END_DATE)
            birth_date = random_date(datetime(1960, 1, 1), datetime(1995, 12, 31))
            
            employees.append({
                "employee_id": f"EMP{str(len(employees)+1).zfill(5)}",
                "company_id": company["company_id"],
                "first_name": f"First{len(employees)+1}",
                "last_name": f"Last{len(employees)+1}",
                "email": f"employee{len(employees)+1}@{company['name'].lower().replace(' ', '')}.com",
                "department": random.choice(DEPARTMENTS),
                "job_title": random.choice(JOB_TITLES),
                "salary": random.randint(50000, 250000),
                "hire_date": hire_date.strftime("%Y-%m-%d"),
                "birth_date": birth_date.strftime("%Y-%m-%d")
            })
    
    return pd.DataFrame(employees)

# Generate sales data
def generate_sales(companies_df):
    sales = []
    for _, company in companies_df.iterrows():
        for i in range(NUM_SALES_RECORDS_PER_COMPANY):
            sale_date = random_date(START_DATE, END_DATE)
            quantity = random.randint(100, 10000)
            price_per_unit = round(random.uniform(10, 500), 2)
            total_amount = round(quantity * price_per_unit, 2)
            
            sales.append({
                "sale_id": f"SAL{str(len(sales)+1).zfill(6)}",
                "company_id": company["company_id"],
                "date": sale_date.strftime("%Y-%m-%d"),
                "product": random.choice(PRODUCTS),
                "quantity": quantity,
                "price_per_unit": price_per_unit,
                "total_amount": total_amount,
                "customer": f"Customer{random.randint(1, 1000)}",
                "region": random.choice(["North America", "Europe", "Asia", "Middle East", "Africa", "South America"])
            })
    
    return pd.DataFrame(sales)

# Generate expense data
def generate_expenses(companies_df):
    expenses = []
    for _, company in companies_df.iterrows():
        for i in range(NUM_EXPENSES_PER_COMPANY):
            expense_date = random_date(START_DATE, END_DATE)
            amount = round(random.uniform(100, 100000), 2)
            
            expenses.append({
                "expense_id": f"EXP{str(len(expenses)+1).zfill(6)}",
                "company_id": company["company_id"],
                "date": expense_date.strftime("%Y-%m-%d"),
                "amount": amount,
                "category": random.choice(["Exploration", "Drilling", "Production", "Refining", "Transportation", "Marketing"]),
                "description": f"Expense for {company['name']}",
                "approved_by": f"Manager{random.randint(1, 100)}",
                "status": random.choice(["Approved", "Pending", "Rejected"])
            })
    
    return pd.DataFrame(expenses)

# Generate financial statements
def generate_financial_statements(companies_df, accounts_df, transactions_df):
    financials = []
    
    for _, company in companies_df.iterrows():
        company_accounts = accounts_df[accounts_df['company_id'] == company['company_id']]
        
        for year in range(2020, 2024):
            for quarter in range(1, 5):
                # Calculate period end date
                if quarter == 1:
                    period_end = datetime(year, 3, 31)
                elif quarter == 2:
                    period_end = datetime(year, 6, 30)
                elif quarter == 3:
                    period_end = datetime(year, 9, 30)
                else:
                    period_end = datetime(year, 12, 31)
                
                # Get all transactions up to period end
                period_transactions = transactions_df[
                    transactions_df['account_id'].isin(company_accounts['account_id'])
                ]
                
                # Calculate account balances
                account_balances = []
                for _, account in company_accounts.iterrows():
                    account_transactions = period_transactions[
                        period_transactions['account_id'] == account['account_id']
                    ]
                    
                    debit_total = account_transactions['debit_amount'].sum()
                    credit_total = account_transactions['credit_amount'].sum()
                    
                    if account['account_type'] == 'Balance Sheet':
                        if account['account_code'].startswith('1'):  # Assets
                            balance = account['opening_balance'] + debit_total - credit_total
                        elif account['account_code'].startswith('2'):  # Liabilities
                            balance = account['opening_balance'] + credit_total - debit_total
                        else:  # Equity
                            balance = account['opening_balance'] + credit_total - debit_total
                    else:  # Income Statement
                        if account['account_code'].startswith('4'):  # Revenue
                            balance = credit_total - debit_total
                        else:  # Expenses
                            balance = debit_total - credit_total
                    
                    account_balances.append({
                        "account_id": account['account_id'],
                        "balance": balance
                    })
                
                # Calculate key financial metrics
                revenue = sum(b['balance'] for b in account_balances 
                             if b['account_id'].startswith('ACC4') and b['balance'] > 0)
                expenses = sum(b['balance'] for b in account_balances 
                              if b['account_id'].startswith('ACC5') or b['account_id'].startswith('ACC6'))
                net_income = revenue - expenses
                total_assets = sum(b['balance'] for b in account_balances 
                                  if b['account_id'].startswith('ACC1') and b['balance'] > 0)
                total_liabilities = sum(b['balance'] for b in account_balances 
                                       if b['account_id'].startswith('ACC2') and b['balance'] > 0)
                total_equity = sum(b['balance'] for b in account_balances 
                                  if b['account_id'].startswith('ACC3') and b['balance'] > 0)
                
                financials.append({
                    "statement_id": f"FS{len(financials)+1:06d}",
                    "company_id": company['company_id'],
                    "period": f"Q{quarter} {year}",
                    "period_end": period_end.strftime("%Y-%m-%d"),
                    "revenue": round(revenue, 2),
                    "expenses": round(expenses, 2),
                    "net_income": round(net_income, 2),
                    "total_assets": round(total_assets, 2),
                    "total_liabilities": round(total_liabilities, 2),
                    "total_equity": round(total_equity, 2)
                })
    
    return pd.DataFrame(financials)

# Main function to generate all data and save to Excel
def generate_oil_gas_data():
    print("Generating companies data...")
    companies_df = generate_companies(NUM_COMPANIES)
    
    print("Generating chart of accounts...")
    accounts_df = generate_chart_of_accounts(companies_df)
    
    print("Generating journal entries and transactions...")
    journal_entries_df, transactions_df = generate_journal_entries(accounts_df, START_DATE, END_DATE)
    
    print("Generating budgets data...")
    budgets_df = generate_budgets(companies_df, accounts_df)
    
    print("Generating employees data...")
    employees_df = generate_employees(companies_df)
    
    print("Generating sales data...")
    sales_df = generate_sales(companies_df)
    
    print("Generating expenses data...")
    expenses_df = generate_expenses(companies_df)
    
    print("Generating financial statements...")
    financials_df = generate_financial_statements(companies_df, accounts_df, transactions_df)
    
    # Create Excel writer object
    filename = "data/oil_gas_companies_financial_data.xlsx"
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        companies_df.to_excel(writer, sheet_name='Companies', index=False)
        accounts_df.to_excel(writer, sheet_name='Chart_of_Accounts', index=False)
        journal_entries_df.to_excel(writer, sheet_name='Journal_Entries', index=False)
        transactions_df.to_excel(writer, sheet_name='Transactions', index=False)
        budgets_df.to_excel(writer, sheet_name='Budgets', index=False)
        employees_df.to_excel(writer, sheet_name='Employees', index=False)
        sales_df.to_excel(writer, sheet_name='Sales', index=False)
        expenses_df.to_excel(writer, sheet_name='Expenses', index=False)
        financials_df.to_excel(writer, sheet_name='Financial_Statements', index=False)
    
    print(f"Data generation complete. File saved as {filename}")
    
    # Also save individual CSV files for easier database upload
    companies_df.to_csv('data/companies.csv', index=False)
    accounts_df.to_csv('data/chart_of_accounts.csv', index=False)
    journal_entries_df.to_csv('data/journal_entries.csv', index=False)
    transactions_df.to_csv('data/transactions.csv', index=False)
    budgets_df.to_csv('data/budgets.csv', index=False)
    employees_df.to_csv('data/employees.csv', index=False)
    sales_df.to_csv('data/sales.csv', index=False)
    expenses_df.to_csv('data/expenses.csv', index=False)
    financials_df.to_csv('data/financial_statements.csv', index=False)

    print("CSV files also created for database upload.")

if __name__ == "__main__":
    generate_oil_gas_data()
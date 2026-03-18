import pandas as pd
import numpy as np
import os

df = pd.read_csv('data/raw/transactions.csv', parse_dates=['date'])

df['year']     = df['date'].dt.year
df['month']    = df['date'].dt.month
df['yr_month'] = df['date'].dt.to_period('M').astype(str)
df['hour_band'] = pd.cut(df['hour'],
                   bins=[-1,5,11,17,21,23],
                   labels=['Night (0-5)','Morning (6-11)',
                           'Afternoon (12-17)','Evening (18-21)','Late Night (22-23)'])
df['amount_band'] = pd.cut(df['amount'],
                    bins=[0,50,200,500,1000,15000],
                    labels=['$0-50','$50-200','$200-500','$500-1K','$1K+'])

os.makedirs('data/processed', exist_ok=True)

# 1. master
df.to_csv('data/processed/master_transactions.csv', index=False)

# 2. by channel
df.groupby('channel').agg(
    total_txn   =('transaction_id','count'),
    total_amount=('amount','sum'),
    fraud_count =('is_fraud','sum'),
    fraud_rate  =('is_fraud','mean'),
    avg_amount  =('amount','mean'),
).reset_index().assign(fraud_rate=lambda x: x['fraud_rate']*100
).sort_values('fraud_rate', ascending=False
).to_csv('data/processed/by_channel.csv', index=False)

# 3. by merchant category
df.groupby('merchant_cat').agg(
    total_txn   =('transaction_id','count'),
    total_amount=('amount','sum'),
    fraud_count =('is_fraud','sum'),
    fraud_rate  =('is_fraud','mean'),
    avg_amount  =('amount','mean'),
).reset_index().assign(fraud_rate=lambda x: x['fraud_rate']*100
).sort_values('fraud_rate', ascending=False
).to_csv('data/processed/by_merchant.csv', index=False)

# 4. by card type
df.groupby('card_type').agg(
    total_txn   =('transaction_id','count'),
    fraud_count =('is_fraud','sum'),
    fraud_rate  =('is_fraud','mean'),
    avg_amount  =('amount','mean'),
).reset_index().assign(fraud_rate=lambda x: x['fraud_rate']*100
).to_csv('data/processed/by_card_type.csv', index=False)

# 5. by hour band
df.groupby('hour_band', observed=True).agg(
    total_txn   =('transaction_id','count'),
    fraud_count =('is_fraud','sum'),
    fraud_rate  =('is_fraud','mean'),
).reset_index().assign(fraud_rate=lambda x: x['fraud_rate']*100
).to_csv('data/processed/by_hour_band.csv', index=False)

# 6. by amount band
df.groupby('amount_band', observed=True).agg(
    total_txn   =('transaction_id','count'),
    fraud_count =('is_fraud','sum'),
    fraud_rate  =('is_fraud','mean'),
    total_fraud_amount=('amount', lambda x: x[df.loc[x.index,'is_fraud']==1].sum()),
).reset_index().assign(fraud_rate=lambda x: x['fraud_rate']*100
).to_csv('data/processed/by_amount_band.csv', index=False)

# 7. monthly trend
df.groupby('yr_month').agg(
    total_txn   =('transaction_id','count'),
    total_amount=('amount','sum'),
    fraud_count =('is_fraud','sum'),
    fraud_rate  =('is_fraud','mean'),
).reset_index().assign(fraud_rate=lambda x: x['fraud_rate']*100
).to_csv('data/processed/monthly_trend.csv', index=False)

# 8. by state
df.groupby('state').agg(
    total_txn   =('transaction_id','count'),
    fraud_count =('is_fraud','sum'),
    fraud_rate  =('is_fraud','mean'),
    total_amount=('amount','sum'),
).reset_index().assign(fraud_rate=lambda x: x['fraud_rate']*100
).to_csv('data/processed/by_state.csv', index=False)

# 9. hourly fraud heatmap
df.groupby(['hour','merchant_cat']).agg(
    fraud_rate=('is_fraud','mean'),
    fraud_count=('is_fraud','sum'),
).reset_index().assign(fraud_rate=lambda x: x['fraud_rate']*100
).to_csv('data/processed/hourly_heatmap.csv', index=False)

print("All CSVs saved.")
print(f"\nFraud rate: {df['is_fraud'].mean()*100:.1f}%")
print(f"Total transactions: {len(df):,}")
print(f"Fraud transactions: {df['is_fraud'].sum():,}")
print(f"\nFraud by channel:")
print(df.groupby('channel')['is_fraud'].mean().mul(100).round(1).sort_values(ascending=False))
print(f"\nFraud by merchant:")
print(df.groupby('merchant_cat')['is_fraud'].mean().mul(100).round(1).sort_values(ascending=False))
import pandas as pd
import numpy as np
from datetime import date, timedelta
import random

np.random.seed(42)
random.seed(42)

N = 50000

states = ['CA','TX','FL','NY','IL','PA','OH','GA','NC','MI','NJ','VA','WA','AZ','TN']
_sw = [0.15,0.12,0.10,0.10,0.06,0.05,0.05,0.05,0.05,0.04,0.04,0.04,0.04,0.04,0.03]
sw = [x/sum(_sw) for x in _sw]

card_types    = ['Visa','Mastercard','Amex','Discover']
ct_weights    = [0.40,0.35,0.15,0.10]
channels      = ['Online','POS','Mobile','ATM']
ch_weights    = [0.40,0.35,0.15,0.10]
merch_cats    = ['Retail','Travel','Food','Electronics','Entertainment','Gas','Healthcare']
mc_weights    = [0.25,0.15,0.20,0.15,0.10,0.10,0.05]

start = date(2023,1,1)
delta = (date(2024,12,31)-start).days

dates    = [start + timedelta(days=random.randint(0,delta)) for _ in range(N)]
_hw = [0.02,0.01,0.01,0.01,0.01,0.02,0.03,0.04,0.05,0.06,0.06,0.06,0.06,0.06,0.06,0.06,0.06,0.05,0.05,0.05,0.05,0.04,0.03,0.02]
hours = np.random.choice(range(24), N, p=[x/sum(_hw) for x in _hw])

amounts = np.where(
    np.random.random(N) < 0.05,
    np.clip(np.random.lognormal(6.5, 0.8, N), 500, 15000),
    np.clip(np.random.lognormal(3.8, 0.9, N), 1, 499)
)
amounts = np.round(amounts, 2)

card_type_arr = np.random.choice(card_types, N, p=ct_weights)
channel_arr   = np.random.choice(channels, N, p=ch_weights)
merch_arr     = np.random.choice(merch_cats, N, p=mc_weights)
state_arr     = np.random.choice(states, N, p=sw)

def fraud_prob(amount, hour, channel, merch, card):
    base = 0.025
    if amount > 1000: base *= 3.5
    elif amount > 500: base *= 2.0
    if hour in [0,1,2,3,4]: base *= 2.8
    elif hour in [22,23]: base *= 1.8
    if channel == 'Online': base *= 1.6
    if channel == 'ATM': base *= 2.2
    if merch == 'Electronics': base *= 2.0
    if merch == 'Travel': base *= 1.5
    if card == 'Amex': base *= 0.7
    return min(base, 0.85)

is_fraud = []
for i in range(N):
    p = fraud_prob(amounts[i], hours[i], channel_arr[i], merch_arr[i], card_type_arr[i])
    is_fraud.append(1 if np.random.random() < p else 0)

is_fraud = np.array(is_fraud)

df = pd.DataFrame({
    'transaction_id': [f'T{str(i).zfill(7)}' for i in range(1,N+1)],
    'date':           dates,
    'hour':           hours,
    'amount':         amounts,
    'card_type':      card_type_arr,
    'channel':        channel_arr,
    'merchant_cat':   merch_arr,
    'state':          state_arr,
    'is_fraud':       is_fraud,
})
df.to_csv('data/raw/transactions.csv', index=False)
print("Done.")
print(f"Total: {N:,} transactions")
print(f"Fraud: {is_fraud.sum():,} ({is_fraud.mean()*100:.1f}%)")
print(f"Total amount: ${df['amount'].sum():,.0f}")
print(f"Fraud amount: ${df[df['is_fraud']==1]['amount'].sum():,.0f}")
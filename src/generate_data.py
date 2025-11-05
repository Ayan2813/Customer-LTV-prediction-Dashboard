import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)

num_customers = 1000

customer_ids = np.arange(1000, 1000 + num_customers)

ages = np.random.randint(18, 65, num_customers)
genders = np.random.choice(['Male', 'Female', 'Other'], num_customers, p=[0.48, 0.48, 0.04])
cities = np.random.choice(['Hyderabad', 'Delhi', 'Mumbai', 'Bangalore', 'Chennai'], num_customers)

signup_dates = [datetime.now() - timedelta(days=np.random.randint(30, 730)) for _ in range(num_customers)]
last_order_dates = [signup + timedelta(days=np.random.randint(1, 365)) for signup in signup_dates]

total_orders = np.random.randint(1, 50, num_customers)
avg_order_values = np.random.uniform(200, 2000, num_customers)
total_spent = total_orders * avg_order_values

site_visits = np.random.randint(5, 200, num_customers)
support_tickets = np.random.randint(0, 5, num_customers)
return_rate = np.random.uniform(0, 0.3, num_customers)
acquisition_channel = np.random.choice(['Instagram Ads', 'Google Search', 'Referral', 'Direct', 'Influencer Collab'], num_customers)

retention_factor = np.random.uniform(0.7, 1.1, num_customers)
ltv = total_spent * retention_factor

df = pd.DataFrame({
    'customer_id': customer_ids,
    'age': ages,
    'gender': genders,
    'city': cities,
    'signup_date': signup_dates,
    'last_order_date': last_order_dates,
    'total_orders': total_orders,
    'avg_order_value': avg_order_values.round(2),
    'total_spent': total_spent.round(2),
    'site_visits': site_visits,
    'support_tickets': support_tickets,
    'return_rate': return_rate.round(2),
    'acquisition_channel': acquisition_channel,
    'ltv': ltv.round(2)
})

df.to_csv("customers_raw.csv", index=False)
print("Synthetic data generated ✅ ~1000 customers saved to customers_raw.csv")

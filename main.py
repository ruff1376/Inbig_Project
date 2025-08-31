import pandas as pd
import matplotlib.pyplot as plt

# 1.
df1 = pd.read_csv('data.csv')
df1['installments'] = df1['installments'].fillna(1)

# 2.
df1['time'] = df1['time'].apply(lambda x: x[0:5])
df1['hour'] = df1['time'].apply(lambda x: x[0:2])
df1['minute'] = df1['time'].apply(lambda x: x[3:5])
df1['minute'] = df1['minute'].astype(int)
df1.loc[df1['minute'] < 30, 'minute'] = 15
df1.loc[df1['minute'] > 30, 'minute'] = 45
df1['minute'] = df1['minute'].astype(str)
df1['time'] = df1['hour'] + ':' + df1['minute']
# print(df1.head())

# 3. (미해결)
# grouped = df1['amount'].groupby(df1['card_id'])
# idx_cid = df1[grouped.sum() <= 0].index
# df1 = df1.drop(idx_cid)
# df2 = grouped.sum().sort_values() # card id 별 amount 합을 오름차순으로 저장
# df3 = df1['card_id'].unique()
# print(df2.shape) # 922522
# print(df3.shape)

# card_id_amount = df1['amount'].groupby(df1['card_id'])
# card_id_amount_sum = card_id_amount.apply(sum)
# card_id_amount_sum.to_csv('data.csv')
# df1_and = df1[(df1['amount'] <= 0)]
# df1['installments_bullien'] = df1['card_id'].isin(df1_and['card_id'])
# df1 = df1[df1['installments_bullien'] == False]
# df1.drop('installments_bullien', axis = 1, inplace = True)

# 4.
df1.loc[df1['days_of_week'] == 0, 'days_of_week'] = '월'
df1.loc[df1['days_of_week'] == 1, 'days_of_week'] = '화'
df1.loc[df1['days_of_week'] == 2, 'days_of_week'] = '수'
df1.loc[df1['days_of_week'] == 3, 'days_of_week'] = '목'
df1.loc[df1['days_of_week'] == 4, 'days_of_week'] = '금'
df1.loc[df1['days_of_week'] == 5, 'days_of_week'] = '토'
df1.loc[df1['days_of_week'] == 6, 'days_of_week'] = '일'
# print(df1)

# 5.
df1['is_weekend'] = df1['days_of_week']
df1.loc[df1['is_weekend'] == '월', 'is_weekend'] = 0
df1.loc[df1['is_weekend'] == '화', 'is_weekend'] = 0
df1.loc[df1['is_weekend'] == '수', 'is_weekend'] = 0
df1.loc[df1['is_weekend'] == '목', 'is_weekend'] = 0
df1.loc[df1['is_weekend'] == '금', 'is_weekend'] = 0
df1.loc[df1['is_weekend'] == '토', 'is_weekend'] = 1
df1.loc[df1['is_weekend'] == '일', 'is_weekend'] = 1
# print(df1['days_of_week'].tail())
# print(df1['is_weekend'].tail())

# 6.
grouped = df1['amount'].groupby(df1['card_id'])
df4 = grouped.sum().sort_values(ascending=False)
# print(df4.head())
df5 = df1['card_id'].unique()
# print(df4.shape)
# print(df5.shape)

# 7.(미해결)
# df1['year.month'] = df1['date'].apply(lambda x: x[0:4]) + '.' + df1['date'].apply(lambda x: x[5:7])
# groupby_store_id = df1['amount'].groupby(df1['year.month'].groupby(df1['store_id'] == 0))
# store_id_amount = groupby_store_id[groupby_store_id['store_id'] == 0].sum().sort_values(ascending=False)

# groupby_store_id = df1['amount'].groupby(df1['store_id'])
# store_id_amount = groupby_store_id[groupby_store_id['store_id'] == 0].sum().sort_values(ascending=False)
# store_id_amount['year'] = df1['date'].apply(lambda x: x[0:4])
# store_id_amount['month'] = df1['date'].apply(lambda x: x[5:7])

# 8.(미해결)
# store_id_amount_mean = df1['amount'].groupby(df1['store_id']).mean()
# store_id_amount_mean = store_id_amount_mean.rename(columns = ['store_id', 'avg_total_income'])
# print(store_id_amount_mean.head())
# ati['store_id'] = store_id_amount_mean['store_id']
# ati['avg_total_income'] = store_id_amount_mean['amount']
# ati.to_excel(excel_writer='avg_total_income.xlsx')

# 9.
week_amount = df1['amount'].groupby(df1['is_weekend']).sum()
# print(week_amount)

# 10.
weekday_amount = df1[df1['is_weekend'] == 0]
weekday_amount = weekday_amount['amount'].groupby(weekday_amount['days_of_week']).sum()
print(weekday_amount)
plt.plot(weekday_amount)
plt.show()

# print(store_id_amount.head())
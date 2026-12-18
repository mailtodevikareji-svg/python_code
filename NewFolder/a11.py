# import pandas as pd
# data={'Stock_Price':[100,120,140,160,180],\
#       'Earnings_Per_Share':[5,6,7,8,9]}
# df=pd.DataFrame(data)
# df['PE_Ratio']=df['Stock_Price']/df['Earnings_Per_Share']
# print(df)
# import pandas as pd
# data={'Weight':[60,70,80,90,100],
#       'Height':[1.60,1.70,1.75,1.80,1.85]}
# df=pd.DataFrame(data)
# df['BMI']=df['Weight']/(df['Height']**2)
# def bmi_category(bmi):
#     if bmi < 18.5:
#         return 'Underweight'
#     elif 18.5 <= bmi < 24.9:
#         return 'Normal weight'
#     elif 25 <=bmi < 29.9:
#         return 'Overwight'
#     else:
#         return 'Obese'
# df['BMI_Category']=df['BMI'].apply(bmi_category)
# print(df)
# import pandas as pd
# data={'timestamp':['2023-01-01 12:00:00',\
#                 '2023-02-01 14:30:00','2023-03-01 16:45:00']}
# df=pd.DataFrame(data)
# df['timestamp']=pd.to_datetime(df['timestamp'])
# df['year']=df['timestamp'].dt.year
# df['month']=df['timestamp'].dt.month
# df['day']=df['timestamp'].dt.day
# df['hour']=df['timestamp'].dt.hour
# df['minute']=df['timestamp'].dt.minute
# df['weekday']=df['timestamp'].dt.weekday
# print(df)
# import pandas as pd
# df=pd.DataFrame(data)
# def price_range(price):
#     if price < 50:
#         return 'Cheap'
#     elif 50 <= price < 200:
# data={'product':['A','B','C','D','E'],\
#      'price':[15,100,250,50,300]}
#         return 'Medium'
#     else:
#         return 'Expensive'
# df['Price_Range']=df['price'].apply(price_range)    
# print(df)
# import pandas as pd
# data={'Age':[12,35,45,23,67,89]}
# df=pd.DataFrame(data)
# bins=[0,18,35,55,100]
# labels=['0-18','19-35','36-55','56+']
# df['Age_Group']=pd.cut(df['Age'],bins=bins,\
#                                labels=labels)
# print(df)
# import pandas as pd
# data={'Category':['A','B','A','C','B']}
# df=pd.DataFrame(data)
# df=pd.get_dummies(df,columns=['Category'])
# print(df)
# import pandas as pd 
# data={'Category':['cat','dog','dog','cat',\
#                   'rabbit','rabbit']}
# df=pd.DataFrame(data)
# df['Category_Encoded']=pd.factorize(df['Category'])[0]
# print(df)
# import pandas as pd
# data={
#     'Feature1':[1,3,5,7,9],
#     'Feature2':[2,4,6,8,10]
# }
# df=pd.DataFrame(data)
# min_value=df['Feature1'].min()
# max_value=df['Feature2'].max()
# df['Feature1_normalized']=(df['Feature1']-min_value)/(max_value-min_value)
# print("Orginal DataFrame:\n",df[['Feature1',\
#                                 'Feature2']])
# print("\nDataFrame with normalized'Feature1':\n",
# df[['Feature1','Feature1_normalized','Feature2']])
# import numpy as np
# import pandas as pd
# data={'Value':[1,4,9,16,25]}
# df=pd.DataFrame(data)
# df['Log_Value']=np.log(df['Value'])
# df['Log_Value_safe']=np.log(df['Value']+1)
# print(df) 

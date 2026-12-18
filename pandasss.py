# import pandas as pd
# print(pd.__version__)
# import numpy as np
# data=[1,2,3,4]
# s=pd.Series(data)
# print(s)
# data=np.array(['a','b','c','d'])
# s=pd.Series(data)
# print(s)
# data=np.array(['a','b','c','d'])
# s=pd.Series(data,index=[100,101,102,103])
# print(s)
# data={'a':0.,'b':1.,'c':2.}
# s=pd.Series(data,index=['b','c','d','a'])
# print(s)
# s=pd.Series(5,index=[0,1,2,3])
# print(s)
# s=pd.Series([1,2,3,4,5],index=['a','b','c','d','e'])
# print(s)
# print(s[-3:])
# s=pd.Series([1,2,3,4,5],index=['a','b','c','d','e'])
# print(s)
# print(s[['b','c','d']])
# df=pd.DataFrame()
# print(df)
# data=[1,2,3,4,5]
# df=pd.DataFrame(data)
# print(df)
# data=[['Alex',10],['Bob',12],['Clarke','13']]
# df=pd.DataFrame(data,columns=['Name','Age'])
# print(df)
# data={'Name':['Tom','Jack','Steve','Ricky'],\
#       'Age':[28,34,29,42]}
# df=pd.DataFrame(data)
# print(df)
# Name_arr=np.array(['Tom','Jack','Steve','Ricky'])
# Age_arr=np.array([28,34,29,42])
# data={'Name':Name_arr,'Age':Age_arr}
# df=pd.DataFrame(data,index=['rank1','rank2','rank3','rank4'])
# print(df)
# data=[{'a':1,'b':2},{'a':5,'b':10,'c':20}]
# df=pd.DataFrame(data)
# print(df)
# d={'one':pd.Series([])}
# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20])}
# df=pd.DataFrame(data)
# print("Our data series is:")
# print(df)
# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20])}
# df=pd.DataFrame(data)
# print("The transpose of data series is:")
# print(df.T)
# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20])}
# df=pd.DataFrame(data)
# print("Row axis labels and column axis labels are:")
# print(df.axes)
# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20])}
# df=pd.DataFrame(data)
# print("The data types of each column are:")
# print(df.dtypes)
# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20])}
# df=pd.DataFrame(data)
# print("Is the object empty?")
# print(df.empty)
# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20])}
# df=pd.DataFrame(data)
# print("Our object is:")
# print(df)
# print("The dimension of the object is:")
# print(df.ndim)
# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20])}
# df=pd.DataFrame(data)
# print("Our object is:")
# print(df)
# print("The shape of the object is:")
# print(df.shape)
# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20])}
# df=pd.DataFrame(data)
# print("Our object is:")
# print(df)
# print("The total number of elements in our objects is:")
# print(df.size)
# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20])}
# df=pd.DataFrame(data)
# print("Our object is:")
# print(df)
# print("The actual data in our data frame:")
# print(df.values)
# import pandas as pd
# data={'one':pd.Series([1,2,3],index=['a','b','c']),
#       'two':pd.Series([1,2,3,4],index=['a','b','c','d'])}
# df=pd.DataFrame(data)
# print(df)
# print(df.iloc[2])
# import pandas as pd
# data={'one':pd.Series([1,2,3],index=['a','b','c']),
#       'two':pd.Series([1,2,3,4],index=['a','b','c','d'])}
# df=pd.DataFrame(data)
# print(df)
# print(df[2:4])
# import pandas as pd
# from sklearn.datasets import load_iris
# iris=load_iris()
# df=pd.DataFrame(iris.data,columns=iris.feature_names)
# df['Species']=iris.target
# print("First few rows of the iris dataset:")
# print(df.head())
# import pandas as pd
# import numpy as np
# from scipy.stats import skew,kurtosis
# def descriptive_statistics(df,column):
#     mean=df[column].mean()
#     median=df[column].median()
#     mode=df[column].mode()
#     variance=df[column].var()
#     std_dev=df[column].std()
#     data_range=df[column].max()-df[column].min()
#     min_value=df[column].min()
#     max_value=df[column].max()
#     skewness=skew(df[column])
#     kurt=kurtosis(df[column],fisher=True)
#     percentiles=[\
#     df[column].quantile(0.25),\
#     df[column].quantile(0.50),\
#     df[column].quantile(0.75)\
#     ]
#     statistics={
#         'Mean':mean,
#         'Median':median,
#         'Mode':mode,
#         'Variance':variance,
#         'Standard Deviation':std_dev,
#         'Range':data_range,
#         'Min':min_value,
#         'Max':max_value,
#         'Skewness':skewness,
#         'Kurtosis':kurt,
#         '25th Percentile':percentiles[0],
#         '50th percentile (Median)':percentiles[1],
#         '75th Percentile':percentiles[2]
#     }
        
#     return pd.Series(statistics)
# d={'Name':pd.Series(['Tom','James','Ricky',\
#         'Vin','Steve','Smith','Jack','Lee','David',\
#         'Gasper','Betina','Andres']),
#         'Age':pd.Series([25,26,25,23,30,29,23,34,\
#                          40,30,51,46]),
#         'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,4.6,\
#                             3.8,3.78,2.98,4.80,4.10,3.65])}
# df=pd.DataFrame(d)
# age_statistics=descriptive_statistics(df,'Age')
# print(age_statistics)
# import pandas as pd
# data={'Value':[2,3,5,7,11,13]}
# df=pd.DataFrame(data)
# df['Cumulative Sum']=df['Value'].cumprod()
# df['Cumulative Product']=df['Value'].cumprod()
# print("DataFrame with Cumculative Sum and Cumulative Product:")
# print(df)
# import pandas as pd
# data={'column1':[10,20,30,40,100,200,300,500,1000]}
# df=pd.DataFrame(data)
# Q1=df['column1'].quantile(0.25)
# Q3=df['column1'].quantile(0.75)
# IQR=Q3-Q1
# lower_bound=Q1-1.5*IQR
# upper_bound=Q3+1.5*IQR
# df_no_outliers=df[(df['column1']>= lower_bound)& \
# (df['column1']<= upper_bound)]
# print(df_no_outliers)
# import pandas as pd
# import numpy as np
# N=20
# df=pd.DataFrame({
#     'A':pd.date_range(start='2016-01-01',periods=N,freq='D'),\
#     'x':np.linspace(0,stop=N-1,num=N),\
#     'y':np.random.rand(N),\
#     'C':np.random.choice(['Low','Medium','High'],N),\
#     'D':np.random.normal(100,10,size=(N))\
# })
# print(df)
# df_reindexed=df.reindex(index=[0,2,5],columns=['A','C',\
# 'B'])
# print(df_reindexed)
# import pandas as pd
# import numpy as np
# N=20
# df=pd.DataFrame({
#     'A':pd.date_range(start='2016-01-01',periods=N,freq='D'),\
#     'x':np.linspace(0,stop=N-1,num=N),\
#     'y':np.random.rand(N),\
#     'C':np.random.choice(['Low','Medium','High'],N),\
#     'D':np.random.normal(100,10,size=(N))\
# })
# print(df)
# for col in df:
#     print(col)
# import pandas as pd
# import numpy as np
# df=pd.DataFrame(np.random.randn(4,3),columns=\
#    ['col1','col2','col3'])
# print(df)
# for row_index,row in df.iterrows():
#     print("Row Index:",row_index)
#     print("Row")
#     print(row)
# import pandas as pd
# import numpy as np
# df=pd.DataFrame(np.random.randn(4,3),columns=\
#    ['col1','col2','col3'])
# print(df)
# for row in df.itertuples():
#     print(row)
# import pandas as pd
# import numpy as np
# unsorted_df=pd.DataFrame(np.random.randn(10,2),\
#             index=[1,4,6,2,3,5,9,8,0,7],\
#             columns=['col2','col1']) 
# print(unsorted_df)  
# import pandas as pd
# import numpy as np
# unsorted_df=pd.DataFrame(np.random.randn(10,2),\
#             index=[1,4,6,2,3,5,9,8,0,7],\
#             columns=['col2','col1']) 
# print(unsorted_df)  
# sorted_df=unsorted_df.sort_index()
# print(sorted_df)
# import pandas as pd
# import numpy as np
# unsorted_df=pd.DataFrame(np.random.randn(10,2),\
#             index=[1,4,6,2,3,5,9,8,0,7],\
#             columns=['col2','col1'])
# sorted_df=unsorted_df.sort_index(ascending=False) 
# print(sorted_df)  
# import pandas as pd
# import numpy as np
# unsorted_df=pd.DataFrame(np.random.randn(10,2),\
#             index=[1,4,6,2,3,5,9,8,0,7],\
#             columns=['col2','col1'])
# sorted_df=unsorted_df.sort_index(axis=1) 
# print(sorted_df)  
# import pandas as pd
# import numpy as np
# unsorted_df=pd.DataFrame({'col1':[2,1,1,1],\
#                           'col2':[1,3,2,4]})
# print(unsorted_df)
# sorted_df=unsorted_df.sort_values(by='col1') 
# print(sorted_df)  
# import pandas as pd
# import numpy as np
# unsorted_df=pd.DataFrame({'col1':[2,1,1,1],\
#                            'col2':[1,3,2,4]})
# print(unsorted_df)
# sorted_df=unsorted_df.sort_values(by=['col1','col2']) 
# print(sorted_df)  
# import pandas as pd
# import numpy as np
# unsorted_df=pd.DataFrame({'col1':[2,1,1,1],\
#                            'col2':[1,3,2,4]})
# print(unsorted_df)
# sorted_df=unsorted_df.sort_values(by='col1',kind='mergesort') 
# print(sorted_df)  
# import pandas as pd
# import numpy as np
# s=pd.Series(['Tom','William Rack','John',\
#              'Alber@t',np.nan,'1234','SteveSmith'])
# print(s.str.lower())
# import pandas as pd
# import numpy as np
# s=pd.Series(['Tom','William Rack','John',\
#              'Alber@t',np.nan,'1234','SteveSmith'])
# print(s.str.upper())
# import pandas as pd
# import numpy as np
# s=pd.Series(['Tom','William Rack','John',\
#             'Alber@t',np.nan,'1234','SteveSmith'])
# print(s.str.len())
# import pandas as pd
# import numpy as np
# s=pd.Series(['Tom','William Rack','John',\
#              'Alber@t',np.nan,'1234','SteveSmith'])
# print(s.str.upper())
# import pandas as pd
# import numpy as np
# s=pd.Series(['Tom','William Rack','John',\
#              'Alber@t',np.nan,'1234','SteveSmith'])
# print(s.str.split())
# import pandas as pd
# s=pd.Series(['Tom','William Rack','John',\
#              'Alber@t'])
# print(s.str.contains())
# import pandas as pd
# df=pd.DataFrame({'Name':['RACHEL','MONICA',\
#                          'PHOEBE','ROSS','CHANDLER','JOEY'],\
#                   'Age':[30,35,37,33,34,30],\
#                   'Salary':[100000,93000,88000,120000,94000,95000],\
#                    'Job':['DESIGNER','CHEF','MASUS','PALENTOLOGY',\
#                           'IT','ARTIST']})
# print(df)
# import pandas as pd
# df=pd.DataFrame({'Name':['RACHEL','MONICA',\
#                          'PHOEBE','ROSS','CHANDLER','JOEY'],\
#                   'Age':[30,35,37,33,34,30],\
#                   'Salary':[100000,93000,88000,120000,94000,95000],\
#                    'Job':['DESIGNER','CHEF','MASUS','PALENTOLOGY',\
#                           'IT','ARTIST']})
# print(df.loc[(df['Salary']>=100000)&
#              (df['Age']<40)&\
#              (df['Job'].str.startswith('D')),\
#              ['Name','Job']])
# import pandas as pd
# import numpy as np
# df=pd.DataFrame({'Name':['RACHEL','MONICA',\
#                          'PHOEBE','ROSS','CHANDLER','JOEY'],\
#                   'Age':[30,35,37,33,34,30],\
#                   'Salary':[100000,93000,88000,120000,94000,95000],\
#                    'Job':['DESIGNER','CHEF','MASUS','PALENTOLOGY',\
#                           'IT','ARTIST']})
# filtered_values=np.where((df['Salary']>=100000)&\
#                          (df['Age']<40)&\
#                          (df['Job'].str.startswith('D')))
# print(df.loc[filtered_values])
# import pandas as pd
# import numpy as np
# df=pd.DataFrame({'Name':['RACHEL','MONICA',\
#                          'PHOEBE','ROSS','CHANDLER','JOEY'],\
#                   'Age':[30,35,37,33,34,30],\
#                   'Salary':[100000,93000,88000,120000,94000,95000],\
#                    'Job':['DESIGNER','CHEF','MASUS','PALENTOLOGY',\
#                           'IT','ARTIST']})
# print(df.query('Salary<=100000&\
#                Age<40&\
#                Job.str.startswith("D").values'))

# import pandas as pd
# import numpy as np
# df=pd.DataFrame({'Name':['RACHEL','MONICA',\
#                          'PHOEBE','ROSS','CHANDLER','JOEY'],\
#                   'Age':[30,35,37,33,34,30],\
#                   'Salary':[100000,93000,88000,120000,94000,95000],\
#                    'Job':['DESIGNER','CHEF','MASUS','PALENTOLOGY',\
#                           'IT','ARTIST']})
# print(df[df.eval("Salary<=100000&\
#                  Age<40&\
#                  Job.str.startswith('D').values")])
# import pandas as pd
# import numpy as np
# df=pd.DataFrame({'Name':['RACHEL','MONICA',\
#                          'PHOEBE','ROSS','CHANDLER','JOEY'],\
#                   'Age':[30,35,37,33,34,30],\
#                   'Salary':[100000,93000,88000,120000,94000,95000],\
#                    'Job':['DESIGNER','CHEF','MASUS','PALENTOLOGY',\
#                           'IT','ARTIST']})
# df['Salary_in_Thousands']=df.eval('Salary/1000')
# print(df)
# import pandas as pd
# left=pd.DataFrame({
#     'id':[1,2,3,4,5],
#     'Name':['Alex','Amy','Allen','Alice','Ayoung'],
#     'subject_id':['sub1','sub2','sub4','sub6','sub5']})
# right=pd.DataFrame({
#     'id':[1,2,3,4,5],\
#      'Name':['Billy','Brian','Bran','Bryce','Betty'],\
#      'subject_id':['sub2','sub4','sub3','sub6','sub5']})
# print(left)
# print(right)
# import pandas as pd
# left=pd.DataFrame({
#     'id':[1,2,3,4,5],
#     'Name':['Alex','Amy','Allen','Alice','Ayoung'],
#     'subject_id':['sub1','sub2','sub4','sub6','sub5']})
# right=pd.DataFrame({
#     'id':[1,2,3,4,5],\
#      'Name':['Billy','Brian','Bran','Bryce','Betty'],\
#      'subject_id':['sub2','sub4','sub3','sub6','sub5']})
# print(left)
# print(right)
# print(pd.merge(left,right,on='id'))
# import pandas as pd
# left=pd.DataFrame({
#     'id':[1,2,3,4,5],
#     'Name':['Alex','Amy','Allen','Alice','Ayoung'],
#     'subject_id':['sub1','sub2','sub4','sub6','sub5']})
# right=pd.DataFrame({
#     'id':[1,2,3,4,5],\
#      'Name':['Billy','Brian','Bran','Bryce','Betty'],\
#      'subject_id':['sub2','sub4','sub3','sub6','sub5']})
# print(left)
# print(right)
# print(pd.merge(left,right,on=['id','subject_id']))
# import pandas as pd
# left=pd.DataFrame({
#     'id':[1,2,3,4,5],
#     'Name':['Alex','Amy','Allen','Alice','Ayoung'],
#     'subject_id':['sub1','sub2','sub4','sub6','sub5']})
# right=pd.DataFrame({
#     'id':[1,2,3,4,5],\
#      'Name':['Billy','Brian','Bran','Bryce','Betty'],\
#      'subject_id':['sub2','sub4','sub3','sub6','sub5']})
# print(left)
# print(right)
# print(pd.merge(left,right,on='subject_id',how='left'))
# import pandas as pd
# left=pd.DataFrame({
#     'id':[1,2,3,4,5],
#     'Name':['Alex','Amy','Allen','Alice','Ayoung'],
#     'subject_id':['sub1','sub2','sub4','sub6','sub5']})
# right=pd.DataFrame({
#     'id':[1,2,3,4,5],\
#      'Name':['Billy','Brian','Bran','Bryce','Betty'],\
#      'subject_id':['sub2','sub4','sub3','sub6','sub5']})
# print(left)
# print(right)
# print(pd.merge(left,right,on='subject_id',how='right'))
# import pandas as pd
# left=pd.DataFrame({
#     'id':[1,2,3,4,5],
#     'Name':['Alex','Amy','Allen','Alice','Ayoung'],
#     'subject_id':['sub1','sub2','sub4','sub6','sub5']})
# right=pd.DataFrame({
#     'id':[1,2,3,4,5],\
#      'Name':['Billy','Brian','Bran','Bryce','Betty'],\
#      'subject_id':['sub2','sub4','sub3','sub6','sub5']})
# print(left)
# print(right)
# print(pd.merge(left,right,how='outer',on='subject_id'))
# import pandas as pd
# left=pd.DataFrame({
#     'id':[1,2,3,4,5],
#     'Name':['Alex','Amy','Allen','Alice','Ayoung'],
#     'subject_id':['sub1','sub2','sub4','sub6','sub5']})
# right=pd.DataFrame({
#     'id':[1,2,3,4,5],\
#      'Name':['Billy','Brian','Bran','Bryce','Betty'],\
#      'subject_id':['sub2','sub4','sub3','sub6','sub5']})
# print(left)
# print(right)
# print(pd.merge(left,right,on='subject_id',how='inner'))
# import pandas as pd
# left=pd.DataFrame({
#     'id':[1,2,3,4,5],
#      'Name':['Alex','Amy','Allen','Alice','Ayoung'],
#      'subject_id':['sub1','sub2','sub4','sub6','sub5']})
# right=pd.DataFrame({
#      'id':[1,2,3,4,5],\
#       'Name':['Billy','Brian','Bran','Bryce','Betty'],\
#       'subject_id':['sub2','sub4','sub3','sub6','sub5'],\
#        'Marks_scored':[98,9-0,87,69,] })
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# print(df.head(10))
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# print(df.to_string())
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# print(df.isnull().sum())
# print(df.isnull().sum().sum())
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# df.dropna(inplace=True)
# print(df.to_string())
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# df.fillna(130,inplace=True)
# print(df.to_string())
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# x=df["Calories"].mean()
# print(df.to_string())
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# x=df["Calories"].mean()
# df["Calories"].
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# print(df['Date'].dtype)
# df['Date']=pd.to_datetime(df['Date'],format='mixed')
# print(df['Date'].dtype)
# print(df.to_string())
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# df.loc[7,'Duration']=45
# print(df.to_string())
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# for x in df.index:
#     if df.loc[x,"Duration"]>120:
#         df.loc[x,"Duration"]=120
# print(df)
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# for x in df.index:
#     if df.loc[x,"Duration"]>120:
#         df.drop(x,inplace=True)
# print(df)
# import pandas as pd
# df=pd.read_csv('projecttt\\dirtydata.csv')
# df.drop_duplicates(inplace=True)
# print(df.to_string())
# import pandas as pd
# import numpy as np
# df1=pd.DataFrame(np.random.randn(6,3),\
#        columns=['col1','col2','col3'])
# print(df1)
# print("After renaming the rows and columns:")
# df2=df1.rename(columns={'col1':'c1','col2':'c2'},\
#                index={0:'apple',1:'banana',2:'durian'})
# print(df2)/
# import pandas as pd
# import numpy as np
# df1=pd.DataFrame(np.random.randn(6,3),\
#        columns=['A1','B2','C3'])
# print(df1)
# df1.columns=df1.columns.str.replace(r'\d+','',regex=True)
# print(df1)
# import pandas as pd
# data={
#     'Gender':['m','f','f','m','f','m','m'],
#     'Height':[172,171,169,173,170,175,178]
# }
# df_sample=pd.DataFrame(data)
# df_sample
# f_filter=df_sample['Gender']=='f'
# print(df_sample[f_filter])
# m_filter=df_sample['Gender']=='m'
# print(df_sample[m_filter])
# f_avg=df_sample[f_filter]['Height'].mean()
# m_avg=df_sample[m_filter]['Height'].mean()
# print(f_avg,m_avg)
# df_output=pd.DataFrame({'Gender':['f','m'],'Height':
# [f_avg,m_avg]})
# print(df_output)
# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#    'kings','kings','kings','Riders','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#     'Year':
#     [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# print(df)
# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#    'kings','kings','kings','Riders','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#     'Year':
#               [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#    'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# print(df.groupby('Team'))
# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#    'kings','kings','kings','Riders','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#     'Year':
#               [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#    'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# print(df.groupby('Team').groups)



# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#     'kings','kings','kings','Riders','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#      'Year':
#               [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# print(df.groupby(['Team','Year']).groups)


# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#     'kings','kings','kings','Riders','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#      'Year':
#               [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# grouped=df.groupby('Year')
# for year,group in grouped:
#     print(year)
#     print(group)


# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#     'kings','kings','kings','Riders','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#      'Year':
#               [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# grouped=df.groupby('Year')
# print(grouped.get_group(2014))


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#     'kings','kings','kings','Riders','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#      'Year':
#               [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# grouped=df.groupby('Year')
# print(grouped['Points'].agg(np.mean))


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#      'kings','kings','kings','Riders','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#       'Year':
#                [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#      'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# grouped=df.groupby('Team')
# print(grouped['Points'].agg([np.sum,np.mean,np.std]))


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#      'kings','kings','kings','Riders','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#       'Year':
#                [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#      'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# grouped=df.groupby("Team").agg(\
# avg_points=("Points","mean"),\
# max_Points=("Points","max"))
# print(grouped)


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#       'kings','kings','kings','Riders','Royals','Riders'],
#      'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#        'Year':
#                 [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#       'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# df1=df.groupby("Team",as_index=False).agg(\
# avg_points=("Points","mean")\
# ).sort_values(by="avg_points",ascending=False).head()
# print(df1)


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#        'kings','kings','kings','Riders','Royals','Riders'],
#       'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#         'Year':
#                  [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#        'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# df1=df.groupby("Team",as_index=False).agg(\
# number_of_unique_values=("Year","nunique")\
# )
# print(df1)


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#        'kings','kings','kings','Riders','Royals','Riders'],
#       'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#         'Year':
#                  [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#        'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# df1=df.groupby("Team").agg(total_points_in_hundreds=(\
# "Points",lambda x:round(x.sum()/100,1)))
# print(df1)


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#        'kings','kings','kings','Riders','Royals','Riders'],
#       'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#         'Year':
#                  [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#        'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# df['NormalizedPoints']=\
#       df.groupby('Team')['Points'].transform(\
# lambda x:(x-x.mean())/ x.std())
# print(df)


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#        'kings','kings','kings','Riders','Royals','Riders'],
#       'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#         'Year':
#                  [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#        'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# def custom_transform(x):
#     return x-x.max()
# df['PointsDifferenceForMax']=\
# df.groupby('Team')['Points'].transform(custom_transform)
# print('mean',df['Points'].max())
# print(df)
# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings',
#        'kings','kings','kings','Riders','Royals','Riders'],
#       'Rank':[1,2,2,3,3,4,1,1,2,4,2],
#         'Year':
#                  [2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015],
#        'Points':[876,789,863,673,741,812,756,788,694,701,804]}
# df= pd.DataFrame(ipl_data)
# print(df.groupby('Team').filter(lambda x:len(x)>=3))
# import pandas as pd
# df=pd.read_excel('projecttt\\sample_pivot.xlsx',parse_dates=['Date'])
# print(df.head())
# import pandas as pd
# df=pd.read_excel('projecttt\\sample_pivot.xlsx',parse_dates=['Date'])
# pivot=
# print(df.head())
import pandas as pd
df=pd.read_excel('projecttt\\sample_pivot.xlsx',parse_dates=['Date'])
pivot=pd.pivot_table(\
    )
print(df.head())
















import pandas as pd

df=pd.DataFrame(index=['a','b','c'],data=[1,2,3])
print(df.loc['b'])
print(list(df.loc['b']))
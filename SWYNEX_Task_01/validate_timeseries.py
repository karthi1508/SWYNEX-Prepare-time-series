import pandas as pd
print("\ntest 1:")

df=pd.read_csv("input/practice-data.csv")
if df.empty:
    print("test 1 failed: validation failed!!!")
    print("\nthe data set is empty")
else:
    print("test 1 passed: the validation is done succcesfully")
    print("the total number of record is",len(df))
print("\ntest 2:empty dataset:")
empty_df=pd.DataFrame()
if empty_df.empty:
    print("test 2 passed: empty dataset dectected!!!")
else:
    print("test 2 failed: empty dataset is not detected")
print("\ntest 3:duplicate sku-data combination:")
invalid_df=pd.DataFrame({
    "data":["2026-01-01","2026-01-01"],
    "sku":["SKU-01","SKU-01"],
    "units":[24,25],
    "promotion":[0,1]

})
if df.duplicated(subset=["date","sku"]).any:
    print("test 3 passed : duplicate date-suk combination found!!!")
else:
    print("test 3 failed : no duplicate dat2-sku combination found")

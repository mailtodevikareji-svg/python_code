
# import pandas as pd

# marks = [85, 72, 90, 68, 78]

# s = pd.Series(marks)

# print(s)
# import pandas as pd
#Create a Series from a dictionary of items and prices.
# items = {
#     "Pen": 10,
#     "Notebook": 50,
#     "Bag": 500,
#     "Bottle": 150,
#     "Pencil": 5
# }

# s = pd.Series(items)

# print(s)
# import pandas as pd

# s = pd.Series(7, index=['a', 'b', 'c', 'd'])

# print(s)
import pandas as pd

s = pd.Series([10, 20, 30, 40, 50])

print(s.iloc[2])
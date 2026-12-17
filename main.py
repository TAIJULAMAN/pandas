import pandas as pd

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

import utils.transport
import utils.session
#list

# data = [1, 2, 3, 4, 5]
# series = pd.Series(data)

#custom index(ata key value pair na so auto index nei or custom add kore newa jay.)

# series = pd.Series(data, index=['a', 'b', 'c', 'd', 'e'])
#series.loc['c'] = 10  # Modifying the value at index 'c'

#usage

# print(pd.__version__)
# print(series)
# print(series.loc['c'])  # Accessing the value at index 'c'
# print(series.iloc[2])  # Accessing the value at position 2

# print(series[series > 3])  # Filtering values greater than 3


#dictionary(aikhane key value pair use kore series create kora jay.alda index use kora jay na. key value pair er jonno auto index create hoy.)

# calories_data = {'day1': 2000,'day2': 2500,'day3': 3000}
# calories_series = pd.Series(calories_data)

# print(calories_series)



# names =["Bulbasaur","Ivysaur","Venusaur", "Charmander", "Squirtle", "Pikachu"]
# series = pd.Series(names, index=['1', '2', '3', '4', '5', '6'])
# print(series)


names = {'1': "Bulbasaur", '2': "Ivysaur", '3': "Venusaur", '4': "Charmander", '5': "Squirtle", '6': "Pikachu"}
series = pd.Series(names)
print(series)
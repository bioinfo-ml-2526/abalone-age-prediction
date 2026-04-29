import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

def pre_processing(file_path):
    # opening the file
    df = pd.read_csv(file_path, sep=',', names=['Sex', 'Length', 'Diameter', 'Height', 'Whole_weight', 'Shucked_weight', 'Viscera_weight', 'Shell_weight', 'Rings'])
    print('Sample number ---------------------------------------------')
    print(len(df))

    #Verificar se existem duplicados

    # removing duplicates
    df.drop_duplicates(inplace=True)

    #Verificar se existem valores falta
    missing = df.isnull().sum()
    print("\nValores em falta por coluna:")

    
    # one hot encoding for sex column
    
    #df = pd.get_dummies(df, columns=['Sex'], prefix='Cat', drop_first=True, dtype=int)
     
    #print('\nCleaned dataset ---------------------------------------------')
    #print(df.to_string(index=False, max_rows=10, max_cols=11))

    # splitting df into training and testing sets
    #X = df.drop(columns=['Rings'])
    #y = df['Rings']
    
    #_train, X_test, y_train, y_test = train_test_split(X, y, random_state=104, test_size=0.25, shuffle=True)

    # printing out train and test sets
    #print('X_train: ')
    #print(X_train.head())
    #print('')
    #print('X_test: ')
    #print(X_test.head())
    #print('')
    #print('y_train: ')
    #print(y_train.head())
    #print('')
    #print('y_test: ')
    #print(y_test.head())

#if __name__ == '__main__':
 #   file_path = 'abalone/abalone.data'
  #  cleaned_data = pre_processing(file_path)
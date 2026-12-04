# lab.py


import pandas as pd
import numpy as np
np.set_printoptions(legacy='1.21')
from pathlib import Path
import plotly.express as px

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import FunctionTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer


# ---------------------------------------------------------------------
# QUESTION 1
# ---------------------------------------------------------------------


def simple_pipeline(data):

    pipeline = Pipeline([
        ('log-scale', FunctionTransformer(func=np.log)),
        ('lin-reg', LinearRegression()) 
    ])

    return pipeline.fit(data[['c2']], data['y']), pipeline.predict(data[['c2']])


# ---------------------------------------------------------------------
# QUESTION 2
# ---------------------------------------------------------------------


def multi_type_pipeline(data):

    preprocessor = ColumnTransformer(
            transformers = [
                ('log', FunctionTransformer(func=np.log), ['c2']),
                ('one-hot', OneHotEncoder(), ['group']),
            ],
            remainder = 'passthrough'
        )

    pipeline = Pipeline([
        ('pre-process', preprocessor),
        ('lin-reg', LinearRegression()) 
    ])

    return pipeline.fit(data[['c1', 'c2', 'group']], data['y']), pipeline.predict(data[['c1', 'c2', 'group']])


# ---------------------------------------------------------------------
# QUESTION 3
# ---------------------------------------------------------------------


# Imports
from sklearn.base import BaseEstimator, TransformerMixin

class StdScalerByGroup(BaseEstimator, TransformerMixin):

    def __init__(self):
        pass

    def fit(self, X, y=None):
        # X might not be a pandas DataFrame (e.g. a numpy array)
        df = pd.DataFrame(X)

        # Store the means and SDs for each column (e.g. 'c1' and 'c2'), 
        # for each group (e.g. 'A', 'B', 'C').  
        self.grps_ = df.groupby(df.columns[0]).agg(['mean', 'std'])
        self.means = self.grps_.xs('mean', axis=1, level=1)
        self.stds = self.grps_.xs('std', axis=1, level=1)

        return self

    def transform(self, X, y=None):
        # X might not be a pandas DataFrame (e.g. a numpy array)
        df = pd.DataFrame(X)

        try:
            getattr(self, "grps_")
        except AttributeError:
            raise RuntimeError("You must fit the transformer before transforming the data!")

        def standardize(row):
            group = row.iloc[0]
            
            return (row.iloc[1:].astype(float) - self.means.loc[group])/self.stds.loc[group]
        
        # Hint: Define a helper function here!
        return df.apply(standardize, axis=1)


# ---------------------------------------------------------------------
# QUESTION 4
# ---------------------------------------------------------------------

def eval_toy_model():
    return [
        (2.755108697451811, 0.39558507345910754),
        (2.3148336164355263, 0.5733249315673331),
        (2.315733947782385, 0.5729929650348397)
    ]


# ---------------------------------------------------------------------
# QUESTION 5
# ---------------------------------------------------------------------

def tree_reg_perf(galton):
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeRegressor
    from sklearn.metrics import root_mean_squared_error


    X_train, X_test, y_train, y_test = train_test_split(
        galton[['father', 'mother', 'children', 'childNum', 'gender']], galton['childHeight'], test_size=0.25, random_state=42)

    train_errs = []
    test_errs = []

    for depth in range(1, 20+1):
        decision_tree = DecisionTreeRegressor(
            max_depth=depth, random_state=42
        )
        decision_tree.fit(X_train, y_train)
        train_errs.append(root_mean_squared_error(y_train, decision_tree.predict(X_train)))
        test_errs.append(root_mean_squared_error(y_test, decision_tree.predict(X_test)))

    return pd.DataFrame(
        {
            'train_err' : train_errs,
            'test_err' : test_errs
        },
        index = range(1, 20+1)
    )

def knn_reg_perf(galton):
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsRegressor
    from sklearn.metrics import root_mean_squared_error

    X_train, X_test, y_train, y_test = train_test_split(
        galton[['father', 'mother', 'children', 'childNum', 'gender']], galton['childHeight'], test_size=0.25, random_state=42)

    train_errs = []
    test_errs = []

    for k in range(1, 20+1):
        decision_tree = KNeighborsRegressor(
            n_neighbors=k
        )
        decision_tree.fit(X_train, y_train)
        train_errs.append(root_mean_squared_error(y_train, decision_tree.predict(X_train)))
        test_errs.append(root_mean_squared_error(y_test, decision_tree.predict(X_test)))

    return pd.DataFrame(
        {
            'train_err' : train_errs,
            'test_err' : test_errs
        },
        index = range(1, 20+1)
    )
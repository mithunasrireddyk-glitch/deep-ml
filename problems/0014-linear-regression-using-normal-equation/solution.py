import numpy as np
from sklearn.linear_model import LinearRegression
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round

    le=LinearRegression(fit_intercept=False)
    le.fit(X,y)
    return np.round(le.coef_,4).tolist()
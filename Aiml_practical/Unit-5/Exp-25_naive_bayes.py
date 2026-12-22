
 # Experiment 25: Write a Python program (using scikit-learn or NumPy) to compute probabilities using the Naive Bayes Classification approach for a small dataset.




from sklearn.naive_bayes import GaussianNB
import pandas as pd
import numpy as np

data = {
    'hours': [2, 3, 4, 5, 6],
    'result': ['fail', 'fail', 'pass', 'pass', 'pass']
}

df = pd.DataFrame(data)
print(df)

x=df[['hours']]
y=df[['result']]

model = GaussianNB()
model.fit(x,y)

h=float(input("Enter the number of hours studied: "))
nh = pd.DataFrame([[h]],columns=['hours'])   #new hours data for prediction
predicted_result = model.predict(nh)

prob = model.predict_proba(nh)

print(f"The predicted result for studying {h} hours is: {predicted_result[0]}")
print("Probabilities:", np.round(prob*100, 2))








# output:

#    hours result
# 0      2   fail
# 1      3   fail
# 2      4   pass
# 3      5   pass
# 4      6   pass

# Enter the number of hours studied: 4

# The predicted result for studying 4.0 hours is: pass

# Probabilities: [[ 2.5 97.5]]

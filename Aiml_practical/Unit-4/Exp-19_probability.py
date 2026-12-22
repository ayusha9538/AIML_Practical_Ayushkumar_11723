
#  Experiment 19: Write a Python program to calculate conditional and posterior probabilities using Bayes' Theorem for a given diagnostic scenario.


p_a = 100/1000    # probability of a 
p_na = 1-p_a      # probability of not a
p_b_a= 900/1000   #probability of(b/a)
p_tpb_a = 90/100  #probability of p(b/a)*p(a)
p_tpb_na = 45/900 # probability of p(b/a-)*p(a-)
p_a_b = (p_b_a * p_a) / ((p_tpb_a * p_a) +( p_tpb_na * 0.9))   # p(a/b) = (p(b/a)*p(a))/p(b/a)
print("Posterior = ",p_a_b)  




# output:
# Posterior =  0.6666666666666666
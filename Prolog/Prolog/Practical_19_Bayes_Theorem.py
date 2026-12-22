# Practical 19: Conditional and posterior probability using Bayes' theorem

p_disease = 0.01
p_positive_given_disease = 0.99
p_positive_given_no_disease = 0.05

p_positive = (p_positive_given_disease * p_disease) + \
             (p_positive_given_no_disease * (1 - p_disease))

p_disease_given_positive = (
    p_positive_given_disease * p_disease
) / p_positive

print("P(Positive) =", round(p_positive, 4))
print("P(Disease | Positive) =", round(p_disease_given_positive, 4))

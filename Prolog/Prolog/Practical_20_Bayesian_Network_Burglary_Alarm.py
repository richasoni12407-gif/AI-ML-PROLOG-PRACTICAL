# Practical 20: Simple Bayesian Network - Burglary and Alarm
# Calculate P(Burglary, Earthquake, Alarm)

p_burglary = 0.001
p_earthquake = 0.002
p_alarm_given_both = 0.95

# Burglary and earthquake are assumed independent.
joint_probability = (
    p_burglary * p_earthquake * p_alarm_given_both
)

print("P(Burglary, Earthquake, Alarm) =",
      round(joint_probability, 8))


from fuzzywuzzy import fuzz

# Membership Values
high = [0.9, 0.7, 0.5, 0.3]
low = [0.1, 0.3, 0.5, 0.7]

ratio = sum(high) / sum(low)

print("High Membership:", sum(high))
print("Low Membership:", sum(low))
print("Ratio:", ratio, ": 1")

# String Similarity
str1 = "Python Programming"
str2 = "Python Program"

print("\nSimilarity Ratio:", fuzz.ratio(str1, str2))

# Fuzzy Matching Techniques
str1 = "Python Data Science"
str2 = "Data Science Python"

print("\nRatio:", fuzz.ratio(str1, str2))
print("Partial Ratio:", fuzz.partial_ratio(str1, str2))
print("Token Sort Ratio:", fuzz.token_sort_ratio(str1, str2))
print("Token Set Ratio:", fuzz.token_set_ratio(str1, str2))

import pandas as pd

# Load the CSV files
csv1 = pd.read_csv('data/reviews.csv')
csv2 = pd.read_csv('data/unique.csv')

print(csv1.shape)
print(csv2.shape)
csv3 = pd.read_csv('data/reviews_combined.csv')
print(csv3.shape)

# # Combine the CSVs
# combined = pd.concat([csv1, csv2], ignore_index=True)

# # Save the combined CSV
# combined.to_csv('data/reviews_combined.csv', index=False)

# print("CSV files combined and saved as 'reviews_combined.csv'")

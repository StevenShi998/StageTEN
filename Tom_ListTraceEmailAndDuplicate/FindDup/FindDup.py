import pandas as pd

# Ask for the path of the CSV file
input_path = input("Please enter the path of the CSV file: ")

# Load the input data
input_data = pd.read_csv(input_path)

# Create 'Duplicate' column
input_data['Duplicate'] = input_data.groupby('Website').cumcount() + 1

# Replace 1 with '' in 'Duplicate' column
input_data['Duplicate'] = input_data['Duplicate'].replace(1, '')

# Save the output
input_data.to_csv('output.csv', index=False)

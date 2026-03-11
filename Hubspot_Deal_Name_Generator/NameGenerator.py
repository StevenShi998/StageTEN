import csv

# Ask the user for the input CSV file path
input_file_path = input("Please enter the path of the input CSV file: ")

# Define the output file path
output_file_path = 'output.csv'

# Define the output data
output_data = []

# Read the input CSV file
with open(input_file_path, 'r') as input_file:
    reader = csv.DictReader(input_file)

    # Process each row
    for row in reader:
        # Determine the prefix based on the 'Type' column
        if row['Type'] == 'P':
            prefix = 'PROD_'
        elif row['Type'] == 'L':
            prefix = 'SaaS_'
        else:
            prefix = 'N/A type_'

        # Construct the 'Name' value
        name = f"{prefix}{row['Customer']}_{row['Contract length']}month_230515"

        # Append to the output data
        output_data.append({'Name': name})

# Write the output CSV file
try:
    with open(output_file_path, 'w', newline='') as output_file:
        fieldnames = ['Name']
        writer = csv.DictWriter(output_file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(output_data)

    print('Success')
except Exception as e:
    print(f'Error: {e}')

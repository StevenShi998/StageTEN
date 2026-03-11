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
        # Process 'Deal Amount'
        if row['Deal Amount'] == '':
            deal_amount = 'N/A k*'
        else:
            deal_amount = str(int(row['Deal Amount']) / 1000) + ' k*'

        # Process 'Contract Length'
        if row['Contract Length'] == '':
            contract_length = 'N/A'
        elif int(row['Contract Length']) > 12:
            contract_length = '12 Note: @Tina Updated next year'
        else:
            contract_length = row['Contract Length']

        # Append to the output data
        output_data.append({'Deal': deal_amount + ' ' + contract_length})

# Write the output CSV file
try:
    with open(output_file_path, 'w', newline='') as output_file:
        fieldnames = ['Deal']
        writer = csv.DictWriter(output_file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(output_data)

    print('Success')
except Exception as e:
    print(f'Error: {e}')

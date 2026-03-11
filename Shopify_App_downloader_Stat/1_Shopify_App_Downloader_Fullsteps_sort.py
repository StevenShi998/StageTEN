import csv

# Ask the user for the input CSV file path
input_file = input("Please enter the path of the input CSV file: ")

# Read the input CSV file
with open(input_file, 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    data = [row for row in reader]

# Read the downloader list CSV file
downloader_list_file = input("please input the path for '3_Downloader_list_ASADSF_UPDATE.csv':")
with open(downloader_list_file, 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    downloader_emails = set(row['Shop email'] for row in reader)

# Step 1: Find emails with "Installed" first, then "Uninstalled"
installed_but_uninstalled = []
installed_emails = set()
uninstalled_emails = set()

for row in data:
    event = row['Event']
    email = row['Shop email']

    if event == 'Installed':
        installed_emails.add(email)
    elif event == 'Uninstalled':
        uninstalled_emails.add(email)

installed_but_uninstalled = list(installed_emails.intersection(uninstalled_emails))

# Write the result to a CSV file
with open('installed_but_uninstalled_list.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Shop email'])
    for email in installed_but_uninstalled:
        writer.writerow([email])

# Step 2: Find emails with "Installed" first and never "Uninstalled" or "Store closed"
installed_and_kept = []
closed_emails = set()

for row in data:
    event = row['Event']
    email = row['Shop email']

    if event == 'Store closed':
        closed_emails.add(email)

kept_emails = installed_emails - uninstalled_emails - closed_emails

# Write the result to a CSV file
with open('installed_and_kept_list.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Shop email'])
    for email in kept_emails:
        writer.writerow([email])

# Step 3: Find emails that only occur in the input file but not in the downloader list
input_emails = set([row['Shop email'] for row in data])
unique_emails = input_emails - downloader_emails

# Write the result to a CSV file
with open('unique_emails_list.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Shop email'])
    for email in unique_emails:
        writer.writerow([email])

print("the program finished, you should see 3 additional files in the same directory as your python file")
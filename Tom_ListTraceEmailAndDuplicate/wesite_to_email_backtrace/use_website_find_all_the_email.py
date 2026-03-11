import csv

# Ask the user for the input CSV file paths
websites_file = input("Please enter the path of the websites CSV file: ")
websites_emails_file = input("Please enter the path of the websites and emails CSV file: ")

# Read the websites CSV file
with open(websites_file, 'r') as csvfile:
    reader = csv.reader(csvfile)
    websites = [row[0] for row in reader if row]

# Read the websites and emails CSV file
with open(websites_emails_file, 'r') as csvfile:
    reader = csv.reader(csvfile)
    websites_emails = {row[0]: row[1] for row in reader if len(row) > 1}

# Find websites from list 1 that also appear in list 2, and get their corresponding emails
common_websites_emails = {website: websites_emails[website] for website in websites if website in websites_emails}

# Write the result to a CSV file
with open('common_websites_emails.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Website', 'Email'])
    for website, email in common_websites_emails.items():
        writer.writerow([website, email])

print("The program has finished. You should see a new CSV file called 'common_websites_emails.csv' in the current directory.")

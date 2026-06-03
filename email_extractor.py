import re

file = open("emails.txt", "r")
text = file.read()
file.close()

emails = re.findall(r'\S+@\S+', text)

output = open("extracted_emails.txt", "w")

for email in emails:
    output.write(email + "\n")

output.close()

print("Emails extracted successfully!")

for email in emails:
    print(email)
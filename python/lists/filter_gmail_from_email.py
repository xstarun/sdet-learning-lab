
def filter_gmail(email_list):
    gmail_email =[]
    for email in email_list:
        if "gmail.com" in email:
            gmail_email.append(email)

    print ("filtered gmails are ", gmail_email)        







email_list =  [
    "tarun@gmail.com",
    "admin@company.com",
    "john@gmail.com",
    "qa@test.com"
]

filter_gmail(email_list)
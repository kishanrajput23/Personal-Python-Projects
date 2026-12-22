"""
coding_buddies2021@gmail.com

user name = coding_buddies2021

domain name = gmail.com
"""

# taking email id from the user (ask again until it looks like an email address)
while True:
    emailId = input("Enter your email address ").strip()
    if emailId.count("@") == 1 and not emailId.startswith("@") and not emailId.endswith("@"):
        break
    print("That doesn't look like an email address. Example: name@gmail.com")

# getting username from the email id
user_name = emailId[:emailId.index("@")]

# getting domain name from the email id
domain_name = emailId[emailId.index("@")+1:]

# storing username and domain name in final output variable
final_output = f"Your username is {user_name} and your domain name is {domain_name}"

# printing final output
print(final_output)

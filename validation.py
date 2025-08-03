import re
def is_name_valid(name):
    return isinstance(name, str) and len(name.strip())>= 3
def is_age_valid(age):
    return isinstance(age, int) and 0 < age < 120
def is_email_valid(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)
def is_pass_valid(password):
    return (len(password)>8)
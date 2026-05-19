import random
import string

# ---------------- RANDOM NUMBER ---------------- #

def generate_random_number(start, end):
    return random.randint(start, end)


# ---------------- RANDOM LIST ---------------- #

def generate_random_list(size, start, end):
    random_list = []

    for _ in range(size):
        random_list.append(random.randint(start, end))

    return random_list


# ---------------- RANDOM PASSWORD ---------------- #

def generate_random_password(length):
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


# ---------------- RANDOM OTP ---------------- #

def generate_otp(length=6):
    otp = ""

    for _ in range(length):
        otp += str(random.randint(0, 9))

    return otp
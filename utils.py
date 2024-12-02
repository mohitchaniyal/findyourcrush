import random

def generate_numeric_otp(length=6):
    # Ensure the OTP is of the desired length
    range_start = 10**(length - 1)
    range_end = 10**length - 1
    return random.randint(range_start, range_end)

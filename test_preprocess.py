from preprocess import clean_text

sample = """
URGENT!!

Your PayPal account has been suspended.

Click https://paypal-login.xyz immediately
to verify your account.

Thank you.
"""

print(clean_text(sample))
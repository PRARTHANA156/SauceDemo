# utils/test_data.py
# ===========================================================
# LESSON 14 – Centralised Test Data
#
# Never hard-code usernames, passwords, or URLs inside tests.
# Keep them in ONE place → easy to update.
# ===========================================================

class Users:
    """Valid and invalid users provided by saucedemo.com"""
    STANDARD    = {"username": "standard_user",        "password": "secret_sauce"}
    LOCKED_OUT  = {"username": "locked_out_user",      "password": "secret_sauce"}
    PROBLEM     = {"username": "problem_user",         "password": "secret_sauce"}
    PERF_GLITCH = {"username": "performance_glitch_user", "password": "secret_sauce"}
    INVALID     = {"username": "wrong_user",           "password": "wrong_pass"}


class Products:
    SAUCE_LABS_BACKPACK    = "Sauce Labs Backpack"
    SAUCE_LABS_BIKE_LIGHT  = "Sauce Labs Bike Light"
    SAUCE_LABS_BOLT_TSHIRT = "Sauce Labs Bolt T-Shirt"


class CheckoutInfo:
    VALID   = {"first_name": "John", "last_name": "Doe", "postal_code": "12345"}
    INVALID = {"first_name": "",     "last_name": "",     "postal_code": ""}


class Messages:
    LOGIN_ERROR_LOCKED  = "Epic sadface: Sorry, this user has been locked out."
    LOGIN_ERROR_INVALID = "Epic sadface: Username and password do not match"
    CHECKOUT_CONFIRM    = "Thank you for your order!"
    CHECKOUT_ERROR      = "Error: First Name is required"

from flask import request

def validate_title():
    title = request.form.get("title", "").strip()
    if not title:
        raise Exception("company_exception title")
    if len(title) > 255:
        raise Exception("company_exception title")
    return title

def validate_date_from():
    date_from = request.form.get("date_from", "").strip()
    if not date_from:
        raise Exception("company_exception date_from")
    return date_from

def validate_date_to():
    date_to = request.form.get("date_to", "").strip()
    if not date_to:
        raise Exception("company_exception date_to")
    return date_to

def validate_username():
    username = request.form.get("username", "").strip()
    if len(username) < 3:
        raise Exception("company_exception username")
    return username

def validate_password():
    password = request.form.get("password", "").strip()
    if len(password) < 6:
        raise Exception("company_exception password")
    return password

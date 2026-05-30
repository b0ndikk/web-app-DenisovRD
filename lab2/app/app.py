from flask import Flask, render_template, request, make_response, redirect, url_for
import re

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/url_params')
def url_params():
    return render_template('params.html')

@app.route('/headers')
def headers():
    return render_template('headers.html')

@app.route('/cookies', methods=['GET', 'POST'])
def cookies():
    has_cookie = 'my_cookie' in request.cookies
    if request.method == 'POST':
        response = make_response(redirect(url_for('cookies')))
        if has_cookie:
            response.delete_cookie('my_cookie')
        else:
            response.set_cookie('my_cookie', 'some_value')
        return response
    return render_template('cookies.html', has_cookie=has_cookie)

@app.route('/form_params', methods=['GET', 'POST'])
def form_params():
    return render_template('form_params.html')

def validate_phone(phone_input):
    if not phone_input:
        return False, "Недопустимый ввод. В номере телефона встречаются недопустимые символы.", None
    
    allowed_chars = set("0123456789 ()-.+")
    if any(c not in allowed_chars for c in phone_input):
        return False, "Недопустимый ввод. В номере телефона встречаются недопустимые символы.", None
    
    digits = "".join(c for c in phone_input if c.isdigit())
    
    stripped_for_prefix = phone_input.lstrip(" ()-.")
    starts_with_plus_7 = stripped_for_prefix.startswith("+7")
    starts_with_8 = stripped_for_prefix.startswith("8")
    
    if starts_with_plus_7 or starts_with_8:
        expected_len = 11
    else:
        expected_len = 10

    if len(digits) != expected_len:
        return False, "Недопустимый ввод. Неверное количество цифр.", None

    if expected_len == 11:
        core_digits = digits[1:]
    else:
        core_digits = digits
        
    formatted = f"8-{core_digits[0:3]}-{core_digits[3:6]}-{core_digits[6:8]}-{core_digits[8:10]}"
    return True, "", formatted

@app.route('/phone', methods=['GET', 'POST'])
def phone():
    error_message = None
    formatted_number = None
    phone_input = ""
    is_invalid = False
    
    if request.method == 'POST':
        phone_input = request.form.get('phone', '')
        is_valid, error, formatted = validate_phone(phone_input)
        if not is_valid:
            is_invalid = True
            error_message = error
        else:
            formatted_number = formatted
            
    return render_template('phone.html', 
                           phone_input=phone_input, 
                           is_invalid=is_invalid, 
                           error_message=error_message, 
                           formatted_number=formatted_number)

if __name__ == '__main__':
    app.run(debug=True)

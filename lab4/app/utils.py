import re

def validate_password(password):
    if not password:
        return False, "Поле не может быть пустым"
    if len(password) < 8 or len(password) > 128:
        return False, "Пароль должен быть от 8 до 128 символов"
    
    # как минимум одна заглавная и одна строчная буква
    if not re.search(r'[a-zа-яё]', password, re.IGNORECASE):
        return False, "Пароль должен содержать буквы"
    
    # Check lowercase and uppercase
    has_lower = bool(re.search(r'[a-zа-яё]', password))
    has_upper = bool(re.search(r'[A-ZА-ЯЁ]', password))
    if not (has_lower and has_upper):
        return False, "Пароль должен содержать как минимум одну заглавную и одну строчную букву"
    
    # как минимум одна цифра
    if not re.search(r'\d', password):
        return False, "Пароль должен содержать как минимум одну цифру"
    
    # без пробелов
    if ' ' in password:
        return False, "Пароль не должен содержать пробелы"
    
    # только латинские или кириллические буквы, арабские цифры и разрешенные спецсимволы
    allowed_special = r'~!\?@#\$%\^&\*_\-\+\(\)\[\]\{\}><\/\\|"\'\.,:;'
    pattern = f'^[-a-zA-Zа-яА-ЯёЁ0-9{allowed_special}]+$'
    if not re.match(pattern, password):
        return False, "Пароль содержит недопустимые символы"
    
    return True, ""

def validate_login(login):
    if not login:
        return False, "Поле не может быть пустым"
    if len(login) < 5:
        return False, "Логин должен содержать не менее 5 символов"
    if not re.match(r'^[a-zA-Z0-9]+$', login):
        return False, "Логин должен состоять только из латинских букв и цифр"
    return True, ""

def validate_user_form(form_data, is_edit=False):
    errors = {}
    
    if not is_edit:
        login_valid, msg = validate_login(form_data.get('login', ''))
        if not login_valid:
            errors['login'] = msg
            
        pass_valid, msg = validate_password(form_data.get('password', ''))
        if not pass_valid:
            errors['password'] = msg
            
    if not form_data.get('last_name'):
        errors['last_name'] = "Поле не может быть пустым"
        
    if not form_data.get('first_name'):
        errors['first_name'] = "Поле не может быть пустым"
        
    return len(errors) == 0, errors

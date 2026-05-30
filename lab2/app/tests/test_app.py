import pytest

# --- URL Params Tests ---
def test_url_params_displays_params(client):
    """На странице "Параметры URL" отображаются все переданные в запросе параметры."""
    response = client.get('/url_params?myparam=myvalue&another=123')
    assert response.status_code == 200
    assert b'myparam' in response.data
    assert b'myvalue' in response.data
    assert b'another' in response.data
    assert b'123' in response.data

# --- Headers Tests ---
def test_headers_displays_headers(client):
    """На странице "Заголовки запроса" отображаются все заголовки запроса."""
    response = client.get('/headers', headers={'X-My-Custom-Header': 'SecretValue'})
    assert response.status_code == 200
    assert b'X-My-Custom-Header' in response.data
    assert b'SecretValue' in response.data

# --- Cookies Tests ---
def test_cookies_sets_cookie(client):
    """На странице "Cookie" корректно устанавливается куки."""
    response = client.post('/cookies')
    assert response.status_code == 302
    # The cookie should be set in the response headers
    assert 'Set-Cookie' in response.headers
    assert 'my_cookie=' in response.headers['Set-Cookie']

def test_cookies_deletes_cookie(client):
    """На странице "Cookie" корректно удаляется куки, если было установлено."""
    client.set_cookie('my_cookie', 'test')
    response = client.post('/cookies')
    assert response.status_code == 302
    assert 'Set-Cookie' in response.headers
    assert 'my_cookie=;' in response.headers['Set-Cookie'] or 'my_cookie=""' in response.headers['Set-Cookie'] or 'Expires=Thu, 01 Jan 1970' in response.headers['Set-Cookie']

# --- Form Params Tests ---
def test_form_params_displays_values(client):
    """На странице "Параметры формы" отображаются введенные значения после отправки."""
    response = client.post('/form_params', data={'username': 'testuser', 'email': 'test@email.com'})
    assert response.status_code == 200
    assert b'testuser' in response.data
    assert b'test@email.com' in response.data

# --- Phone Validation Tests ---
def test_phone_validation_valid_10_digits(client):
    """Валидация: правильный номер 10 цифр форматируется корректно."""
    response = client.post('/phone', data={'phone': '9991234567'})
    assert response.status_code == 200
    assert b'8-999-123-45-67' in response.data
    assert b'is-invalid' not in response.data

def test_phone_validation_valid_11_digits_starts_with_8(client):
    """Валидация: правильный номер 11 цифр (начинается на 8) форматируется корректно."""
    response = client.post('/phone', data={'phone': '8(999)123-45-67'})
    assert response.status_code == 200
    assert b'8-999-123-45-67' in response.data

def test_phone_validation_valid_11_digits_starts_with_plus7(client):
    """Валидация: правильный номер 11 цифр (начинается на +7) форматируется корректно."""
    response = client.post('/phone', data={'phone': '+7 999 123 45 67'})
    assert response.status_code == 200
    assert b'8-999-123-45-67' in response.data

def test_phone_validation_valid_with_dots(client):
    """Валидация: правильный номер с точками форматируется корректно."""
    response = client.post('/phone', data={'phone': '123.456.75.90'})
    assert response.status_code == 200
    assert b'8-123-456-75-90' in response.data

def test_phone_validation_invalid_chars(client):
    """Валидация: ошибка при недопустимых символах."""
    response = client.post('/phone', data={'phone': '89991234567a'})
    assert response.status_code == 200
    assert b'is-invalid' in response.data
    assert 'Недопустимый ввод. В номере телефона встречаются недопустимые символы.'.encode('utf-8') in response.data

def test_phone_validation_invalid_length_10_starting_with_plus7(client):
    """Валидация: ошибка количества цифр (10 цифр, но начинается с +7 -> ожидалось 11)."""
    response = client.post('/phone', data={'phone': '+7(99)123-45-67'})
    assert response.status_code == 200
    assert b'is-invalid' in response.data
    assert 'Недопустимый ввод. Неверное количество цифр.'.encode('utf-8') in response.data

def test_phone_validation_invalid_length_9(client):
    """Валидация: ошибка количества цифр (9 цифр)."""
    response = client.post('/phone', data={'phone': '123456789'})
    assert response.status_code == 200
    assert b'is-invalid' in response.data
    assert 'Недопустимый ввод. Неверное количество цифр.'.encode('utf-8') in response.data

def test_phone_validation_invalid_length_12(client):
    """Валидация: ошибка количества цифр (12 цифр)."""
    response = client.post('/phone', data={'phone': '899912345678'})
    assert response.status_code == 200
    assert b'is-invalid' in response.data
    assert 'Недопустимый ввод. Неверное количество цифр.'.encode('utf-8') in response.data

def test_phone_validation_empty_input(client):
    """Валидация: ошибка при пустом вводе."""
    response = client.post('/phone', data={'phone': ''})
    assert response.status_code == 200
    assert b'is-invalid' in response.data
    assert 'Недопустимый ввод. В номере телефона встречаются недопустимые символы.'.encode('utf-8') in response.data

def test_phone_validation_bootstrap_classes(client):
    """Валидация: используются классы is-invalid и invalid-feedback при ошибке."""
    response = client.post('/phone', data={'phone': 'invalid'})
    html = response.data.decode('utf-8')
    assert 'is-invalid' in html
    assert 'invalid-feedback' in html

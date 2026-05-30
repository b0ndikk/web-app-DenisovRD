from datetime import datetime
import pytest


# ─── /posts page ────────────────────────────────────────────────────────────

def test_posts_index_status(client):
    """GET /posts returns 200."""
    response = client.get("/posts")
    assert response.status_code == 200


def test_posts_index_heading(client):
    """Страница постов содержит заголовок 'Последние посты'."""
    response = client.get("/posts")
    assert "Последние посты" in response.text


def test_posts_index_uses_correct_template(client, captured_templates, mocker, posts_list):
    """При рендеринге /posts используется шаблон posts.html."""
    with captured_templates as templates:
        mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
        client.get("/posts")
        assert len(templates) == 1
        template, _ = templates[0]
        assert template.name == "posts.html"


def test_posts_index_passes_title(client, captured_templates, mocker, posts_list):
    """В шаблон posts.html передаётся title='Посты'."""
    with captured_templates as templates:
        mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
        client.get("/posts")
        _, context = templates[0]
        assert context["title"] == "Посты"


def test_posts_index_passes_posts(client, captured_templates, mocker, posts_list):
    """В шаблон posts.html передаётся список постов."""
    with captured_templates as templates:
        mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
        client.get("/posts")
        _, context = templates[0]
        assert len(context["posts"]) == 1


# ─── /posts/<index> page ─────────────────────────────────────────────────────

def test_post_page_status(client, mocker, posts_list):
    """GET /posts/0 возвращает 200."""
    mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
    response = client.get("/posts/0")
    assert response.status_code == 200


def test_post_page_uses_correct_template(client, captured_templates, mocker, posts_list):
    """При рендеринге /posts/0 используется шаблон post.html."""
    with captured_templates as templates:
        mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
        client.get("/posts/0")
        assert any(t.name == "post.html" for t, _ in templates)


def test_post_page_contains_title(client, mocker, posts_list):
    """Страница поста содержит заголовок поста."""
    mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
    response = client.get("/posts/0")
    assert posts_list[0]["title"] in response.text


def test_post_page_contains_author(client, mocker, posts_list):
    """Страница поста содержит имя автора."""
    mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
    response = client.get("/posts/0")
    assert posts_list[0]["author"] in response.text


def test_post_page_contains_text(client, mocker, posts_list):
    """Страница поста содержит текст поста."""
    mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
    response = client.get("/posts/0")
    assert posts_list[0]["text"] in response.text


def test_post_page_date_format(client, mocker, posts_list):
    """Дата публикации отображается в формате ДД.ММ.ГГГГ."""
    mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
    response = client.get("/posts/0")
    expected_date = posts_list[0]["date"].strftime("%d.%m.%Y")
    assert expected_date in response.text


def test_post_page_contains_image(client, mocker, posts_list):
    """Страница поста содержит тег img c image_id поста."""
    mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
    response = client.get("/posts/0")
    assert posts_list[0]["image_id"] in response.text


def test_post_page_passes_post_to_template(client, captured_templates, mocker, posts_list):
    """В шаблон post.html передаётся объект post."""
    with captured_templates as templates:
        mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
        client.get("/posts/0")
        post_templates = [(t, c) for t, c in templates if t.name == "post.html"]
        assert len(post_templates) == 1
        _, context = post_templates[0]
        assert "post" in context
        assert context["post"]["title"] == posts_list[0]["title"]


def test_post_page_comment_form_present(client, mocker, posts_list):
    """На странице поста есть форма для добавления комментария."""
    mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
    response = client.get("/posts/0")
    assert "Оставьте комментарий" in response.text
    assert "<form" in response.text
    assert "Отправить" in response.text


def test_post_page_404_for_nonexistent(client, mocker, posts_list):
    """Запрос несуществующего поста возвращает 404."""
    mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
    response = client.get("/posts/999")
    assert response.status_code == 404


def test_base_template_has_footer(client):
    """Базовый шаблон содержит footer с ФИО и номером группы."""
    response = client.get("/posts")
    assert "<footer" in response.text


def test_post_page_base_template_used(client, captured_templates, mocker, posts_list):
    """Шаблон post.html наследует base.html (navbar присутствует)."""
    mocker.patch("app.posts_list", return_value=posts_list, autospec=True)
    response = client.get("/posts/0")
    assert "navbar" in response.text


def test_posts_page_shows_multiple_posts(client):
    """На странице /posts отображаются карточки нескольких постов."""
    response = client.get("/posts")
    assert response.text.count("card") >= 2

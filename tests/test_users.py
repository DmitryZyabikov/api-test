import requests


BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_posts_list():
    response = requests.get(f"{BASE_URL}/posts?_limit=10", timeout=10)

    assert response.status_code == 200
    
    data = response.json()
    assert len(data) == 10

    first_post = data[0]
    assert "id" in first_post
    assert "title" in first_post
    assert "userId" in first_post


def test_get_single_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=5)

    assert response.status_code == 200
    
    post = response.json()
    assert post["id"] == 1
    assert post["userId"] == 1
    assert "title" in post


def test_post_not_found():
    response = requests.get(f"{BASE_URL}/posts/9999", timeout=5)
    assert response.status_code == 404
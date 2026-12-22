"""API tests derived from docs/API_SPEC.md (success, bad input, status update, errors)."""


def _create(client, title="Write CI"):
    return client.post("/tasks", json={"title": title})


def test_create_task_starts_as_todo(client):
    response = _create(client)
    assert response.status_code == 201
    body = response.json()
    assert body["id"] >= 1
    assert body["title"] == "Write CI"
    assert body["status"] == "todo"


def test_create_task_accepts_title_of_120_characters(client):
    assert _create(client, "x" * 120).status_code == 201


def test_create_task_rejects_empty_title(client):
    assert _create(client, "").status_code == 422


def test_create_task_rejects_title_longer_than_120_characters(client):
    assert _create(client, "x" * 121).status_code == 422


def test_list_tasks_returns_tasks_ordered_by_id(client):
    first = _create(client, "first").json()["id"]
    second = _create(client, "second").json()["id"]
    ids = [task["id"] for task in client.get("/tasks").json()]
    assert ids == [first, second]


def test_update_status_to_done_is_persisted(client):
    task_id = _create(client).json()["id"]
    response = client.patch(f"/tasks/{task_id}", json={"status": "done"})
    assert response.status_code == 200
    assert response.json()["status"] == "done"
    assert client.get("/tasks").json()[0]["status"] == "done"


def test_update_status_to_in_progress(client):
    task_id = _create(client).json()["id"]
    response = client.patch(f"/tasks/{task_id}", json={"status": "in_progress"})
    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"


def test_update_status_rejects_invalid_value(client):
    task_id = _create(client).json()["id"]
    response = client.patch(f"/tasks/{task_id}", json={"status": "finished"})
    assert response.status_code == 422


def test_update_unknown_task_returns_404(client):
    assert client.patch("/tasks/9999", json={"status": "done"}).status_code == 404


def test_delete_task_removes_it(client):
    task_id = _create(client).json()["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204
    assert client.get("/tasks").json() == []


def test_delete_unknown_task_returns_404(client):
    assert client.delete("/tasks/9999").status_code == 404

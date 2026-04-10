from unittest.mock import patch

from clickup_exporter.clickup.api_client import ClickupAPIClient


@patch("clickup_exporter.clickup.api_client.requests.get")
def test_search_docs_hits_docs_endpoint(mock_get):
    mock_get.return_value.json.return_value = {"docs": []}
    client = ClickupAPIClient()
    client.search_docs(workspace_id="ws123")
    call_url = mock_get.call_args[0][0]
    assert call_url.endswith("docs")


@patch("clickup_exporter.clickup.api_client.requests.get")
def test_get_doc_pages_url_contains_doc_id_and_pages(mock_get):
    mock_get.return_value.json.return_value = []
    client = ClickupAPIClient()
    client.get_doc_pages(doc_id="doc_abc")
    call_url = mock_get.call_args[0][0]
    assert "doc_abc" in call_url
    assert "pages" in call_url


@patch("clickup_exporter.clickup.api_client.requests.get")
def test_get_doc_url_contains_doc_id(mock_get):
    mock_get.return_value.json.return_value = {}
    client = ClickupAPIClient()
    client.get_doc(doc_id="doc_xyz")
    call_url = mock_get.call_args[0][0]
    assert "doc_xyz" in call_url


@patch("clickup_exporter.clickup.api_client.requests.get")
def test_requests_sent_with_authorization_header(mock_get):
    mock_get.return_value.json.return_value = {"docs": []}
    client = ClickupAPIClient()
    client.search_docs(workspace_id="ws123")
    call_headers = mock_get.call_args[1]["headers"]
    assert "Authorization" in call_headers


@patch("clickup_exporter.clickup.api_client.requests.get")
def test_search_docs_returns_parsed_json(mock_get):
    expected = {"docs": [{"id": "d1"}]}
    mock_get.return_value.json.return_value = expected
    client = ClickupAPIClient()
    result = client.search_docs(workspace_id="ws123")
    assert result == expected


@patch("clickup_exporter.clickup.api_client.requests.get")
def test_get_doc_pages_returns_parsed_json(mock_get):
    expected = [{"id": "p1", "name": "Page"}]
    mock_get.return_value.json.return_value = expected
    client = ClickupAPIClient()
    result = client.get_doc_pages(doc_id="doc_abc")
    assert result == expected

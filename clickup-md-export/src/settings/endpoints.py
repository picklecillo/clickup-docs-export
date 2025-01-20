from settings.config import Config


class Endpoints:
    search_docs = f"{Config.base_url}/docs"
    get_doc = f"{Config.base_url}/docs/{{doc_id}}"
    get_doc_pages = f"{Config.base_url}/docs/{{doc_id}}/pages"

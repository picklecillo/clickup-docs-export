import logging
from urllib.parse import urljoin

import requests

from clickup_exporter.clickup.endpoints import Endpoints
from clickup_exporter.settings.config import Config

logger = logging.getLogger(__name__)


class FailedSearchException(Exception):
    pass


class ClickupAPIClient:
    """
    Clickup API Client

    * make requests
    * handle exceptions
    * return json responses
    * no data classes here
    """

    config = None

    def __init__(self, config: Config | None = None):
        self.config = config if config is not None else Config()

    def _url(self, url: str) -> str:
        return urljoin(self.config.base_url, url)

    def _get(self, url: str) -> requests.Response:
        request_url = self._url(url)
        logger.info('GET from %s', request_url)

        return requests.get(request_url, headers=self.config.headers, timeout=10)

    def search_docs(self, workspace_id: str) -> dict:
        logger.info("Getting docs from workspace %s", workspace_id)

        url = Endpoints.search_docs

        response = self._get(url)

        if response.status_code == 500:
            raise FailedSearchException()

        # TODO: go thru following result pages ("next_cursor" key)

        return response.json()

    def get_doc_pages(self, doc_id: str) -> dict:
        logger.debug("Getting doc pages for doc %s", doc_id)
        url = Endpoints.get_doc_pages.format(doc_id=doc_id)

        response = self._get(url)

        return response.json()

    def get_doc(self, doc_id: str) -> dict:
        logger.debug("Getting doc %s", doc_id)
        url = Endpoints.get_doc.format(doc_id=doc_id)

        response = self._get(url)

        return response.json()

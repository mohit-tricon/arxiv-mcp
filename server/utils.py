import ssl
import certifi
import arxiv
from pathlib import Path
from typing import List, TYPE_CHECKING
from arxiv import Client


if TYPE_CHECKING:
    from arxiv import Result


class ArxivClient:
    _client: Client = Client()
    _entry_url_predix: str = "https://arxiv.org/abs/{pdf_id}"
    _download_url_prefix: str = "https://arxiv.org/pdf/{pdf_id}"

    def list_papers(self, query: str, max_results: int = 100) -> List[arxiv.Result]:
        """
        Show list of papers matching the query
        :param query: title of the paper
        :type query: str
        :param max_results: Maximum number of results to return
        :type max_results: int
        :return: List of Result objects containing all papers
        :rtype: List[arxiv.Result]
        """
        search = arxiv.Search(
            query=query,
            max_results=max_results,
        )
        return list(self._client.results(search=search))

    def get_paper_from_title(self, title: str) -> arxiv.Result | None:
        """
        Get a paper by title
        :param title: Paper title
        :type title: str
        :return: Result object
        :rtype: arxiv.Result
        """

        search = arxiv.Search(
            query=f"ti:{title}",
            max_results=1,
        )
        results = list(self._client.results(search=search))

        if len(results) == 0:
            return None

        result = results[0]
        if result.title in [None, "This paper has been withdrawn"]:
            return None

        return result


    def download_paper(
            self,
            title: str,
            save_dir: str | Path,
            filename: str
    ) -> None:
        """
        Download a paper with given title to save_dir path
        :param title: title of the paper
        :type title: str
        :param save_dir: Path to download the paper
        :type save_dir: Path | str
        :param filename: Filename to save the paper
        :type filename: str
        :rtype: None
        """
        ssl._create_default_https_context = lambda: ssl.create_default_context(cafile=certifi.where())

        result: Result = self.get_paper_from_title(title=title)
        if result is None:
            return

        result.download_pdf(dirpath=save_dir, filename=filename)

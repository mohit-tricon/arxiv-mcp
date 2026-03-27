import shutil
from pathlib import Path
import pytest

from server import ArxivClient
from config import ProjectPaths

@pytest.fixture
def arxiv_client():
    return ArxivClient()

@pytest.fixture
def tmp_path():
    test_path = Path(ProjectPaths.DOWNLOADS_DIR, "tmp")
    test_path.mkdir(parents=True, exist_ok=True)
    yield test_path

    shutil.rmtree(str(test_path))

def test_download_paper(tmp_path, arxiv_client):
    title = "End-to-End Portfolio Optimization with Quantum Annealing"
    # os.environ[""]
    arxiv_client.download_paper(
        title=title,
        save_dir=tmp_path,
        filename=f"{title}.pdf"
    )

    assert Path(tmp_path).joinpath(f"{title}.pdf").exists()

    # Check file is not empty
    assert Path(tmp_path).joinpath(f"{title}.pdf").stat().st_size > 0


def test_download_paper_negative(tmp_path, arxiv_client):
    title = "Some Random Paper Which is non-existent"
    # os.environ[""]
    arxiv_client.download_paper(
        title=title,
        save_dir=tmp_path,
        filename=f"{title}.pdf"
    )

    assert not Path(tmp_path).joinpath(f"{title}.pdf").exists()

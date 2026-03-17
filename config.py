from pathlib import Path


class ProjectPaths:
    ROOT_DIR = Path(__file__).parent
    SERVER_DIR = Path(ROOT_DIR / "server")
    CLIENT_DIR = Path(ROOT_DIR / "client")
    DOWNLOADS_DIR = Path(ROOT_DIR / "downloads")
    TEST_DIR = Path(ROOT_DIR / "test")

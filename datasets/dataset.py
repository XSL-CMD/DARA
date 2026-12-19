"""Read inspection images from a directory tree."""

from pathlib import Path

from PIL import Image


class ImageDataset:
    """Load RGB images on demand in sorted path order."""

    extensions = {".bmp", ".jpeg", ".jpg", ".png", ".tif", ".tiff"}

    def __init__(self, root: str | Path):
        root = Path(root)
        if not root.exists():
            raise FileNotFoundError(root)
        if not root.is_dir():
            raise NotADirectoryError(root)
        self.paths = sorted(
            path for path in root.rglob("*")
            if path.suffix.lower() in self.extensions and path.is_file()
        )
        if not self.paths:
            raise ValueError(f"No supported images found in {root}")

    def __len__(self) -> int:
        return len(self.paths)

    def __getitem__(self, index: int) -> tuple[Path, Image.Image]:
        path = self.paths[index]
        with Image.open(path) as image:
            return path, image.convert("RGB")

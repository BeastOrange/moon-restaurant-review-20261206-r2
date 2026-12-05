"""Write the one-sentence Moon restaurant review entry to /output/entry.txt."""

from pathlib import Path
import shutil
import tempfile

REVIEW = "The Moon’s sole restaurant charges by the kilo and serves a seven-course tasting menu of rehydrated dust, yet at one-sixth gravity the bill weighs less than the meal — book it for the Earthrise view, and bring your own salt."


def write_review(text: str) -> Path:
    """Validate and write the review text via a temporary file."""
    assert 1 <= len(text) <= 240, f"Review length {len(text)} out of bounds (1..240)"
    assert text.endswith(".") and not text.endswith(".."), (
        "Review must end with a single period"
    )

    primary_dest = Path("/output/entry.txt")
    fallback_dir = Path("output")
    fallback_dest = fallback_dir / "entry.txt"

    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", delete=False
        ) as tmp_file:
            tmp_file.write(text)
            tmp_path = Path(tmp_file.name)

        try:
            shutil.copyfile(tmp_path, primary_dest)
            dest = primary_dest
        except OSError:
            try:
                fallback_dir.mkdir(parents=True, exist_ok=True)
            except OSError as exc:
                raise RuntimeError(
                    f"Could not create fallback directory {fallback_dir}: {exc}"
                ) from exc
            shutil.copyfile(tmp_path, fallback_dest)
            dest = fallback_dest

        written = dest.read_text(encoding="utf-8")
        assert written == text, f"Read-back mismatch at {dest}"
        return dest
    finally:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)


def main() -> None:
    destination = write_review(REVIEW)
    print(f"Destination: {destination}")
    print(f"Character count: {len(REVIEW)}")


if __name__ == "__main__":
    main()

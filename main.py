from my_module.en_extract import extract_en
from my_module.ja_extract import extract_ja


def main() -> None:
    """Main function to run the extraction tasks."""  # noqa: D401
    extract_en()
    extract_ja()


if __name__ == "__main__":
    main()

from pathlib import Path

from .generator import CatalogGenerator


def main():

    generator = CatalogGenerator(

        cache_dir=Path(
            "awspa/iam/cache/authorization"
        ),

        output_file=Path(
            "awspa/iam/data/actions.json"
        ),

        refresh=False,

        workers=16,
    )

    generator.generate()

    print()
    print("Catalog generated successfully.")
    print()


if __name__ == "__main__":
    main()

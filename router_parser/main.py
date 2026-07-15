import csv
import json
import typer

from router_parser.models import Router
from router_parser.utils import warning, error

app = typer.Typer()


@app.command()
def main(
    input: str = typer.Option(..., help="Input CSV file"),
    output: str = typer.Option(..., help="Output JSON file"),
):
    routers = []
    skipped = 0

    try:
        with open(input, newline="") as csv_file:
            reader = csv.DictReader(csv_file)

            for line_no, row in enumerate(reader, start=2):
                router = Router(
                    row["hostname"],
                    row["ip_address"],
                    row["model"],
                    row["site"],
                )

                if not router.hostname:
                    warning(f"Row {line_no}: Invalid hostname")
                    skipped += 1
                    continue

                if not router.ip_address:
                    warning(f"Row {line_no}: Invalid IP address")
                    skipped += 1
                    continue

                if not router.site:
                    warning(f"Row {line_no}: Missing site")
                    skipped += 1
                    continue

                routers.append(router)

        data = [router.to_config_block() for router in routers]

        with open(output, "w") as json_file:
            json.dump(data, json_file, indent=4)

        print(f"\nLoaded {len(routers)} valid routers")
        print(f"Skipped {skipped} invalid rows")
        print(f"Output written to {output}")

    except FileNotFoundError:
        error(f"Could not find '{input}'")

    except Exception as exc:
        error(str(exc))


if __name__ == "__main__":
    app()
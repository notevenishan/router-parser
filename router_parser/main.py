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
    try:
        # Open and read the input CSV file
        with open(input, newline="") as file:
            reader = csv.DictReader(file)

            routers = []
            skipped = 0

            # Process each router entry from the CSV
            for row_number, row in enumerate(reader, start=2):

                # Create a Router object (cleaning happens automatically)
                router = Router(
                    hostname=row["hostname"],
                    ip_address=row["ip_address"],
                    model=row["model"],
                    site=row["site"],
                )

                # Skip rows with invalid hostname
                if router.hostname is None:
                    warning(f"Row {row_number}: Invalid hostname '{row['hostname']}'")
                    skipped += 1
                    continue

                # Skip rows with invalid IP address
                if router.ip_address is None:
                    warning(f"Row {row_number}: Invalid IP '{row['ip_address']}'")
                    skipped += 1
                    continue

                # Skip rows where the site is missing
                if router.site is None:
                    warning(f"Row {row_number}: Missing site")
                    skipped += 1
                    continue

                routers.append(router)

        print(f"Loaded {len(routers)} valid routers.")
        print(f"Skipped {skipped} invalid rows.")

        # Convert Router objects into dictionaries for JSON export
        router_data = []

        for router in routers:
            router_data.append(router.to_config_block())

        # Write the cleaned router data to a JSON file
        with open(output, "w") as file:
            json.dump(router_data, file, indent=4)

        print(f"Saved {len(router_data)} routers to {output}")

    # Handle missing input file
    except FileNotFoundError:
        error(f"Input file '{input}' not found.")

    # Catch any other unexpected errors
    except Exception as e:
        error(f"Unexpected error: {e}")


if __name__ == "__main__":
    app()
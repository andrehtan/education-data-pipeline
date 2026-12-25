import dlt
from dlt.sources.rest_api import rest_api_source

NEBRASKA_FIPS = 31

def districts_source(year):
    return rest_api_source({
        "client": {
            "base_url": "https://educationdata.urban.org/api/v1/",
            "paginator": {"type": "json_link", "next_url_path": "next"},
        },
        "resources": [
            {
                "name": "districts",
                "write_disposition": "merge",
                "primary_key": ["leaid", "year"],
                "endpoint": {
                    "path": f"school-districts/ccd/directory/{year}/",
                    "params": {"fips": NEBRASKA_FIPS},
                    "data_selector": "results",
                },
            },
        ],
    })

pipeline = dlt.pipeline(
    pipeline_name="nebraska_districts",
    destination="duckdb",
    dataset_name="raw",
)

for year in range(2015, 2025):
    print(pipeline.run(districts_source(year)))

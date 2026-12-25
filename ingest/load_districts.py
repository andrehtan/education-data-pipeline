import dlt
from dlt.sources.rest_api import rest_api_source

source = rest_api_source({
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
                "path": "school-districts/ccd/directory/2024/",
                "params": {"fips": 31},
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

print(pipeline.run(source))
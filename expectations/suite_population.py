import great_expectations as gx

context = gx.get_context()

datasource = context.sources.add_postgres(
    name="knbs_postgres",
    connection_string="postgresql+psycopg2://admin:password@localhost/knbs_db",
)

asset = datasource.add_table_asset(name="raw_population", table_name="raw_population")
batch_request = asset.build_batch_request()

suite = context.add_or_update_expectation_suite("population_suite")
validator = context.get_validator(batch_request=batch_request, expectation_suite=suite)

# No nulls on critical columns
validator.expect_column_values_to_not_be_null("county")
validator.expect_column_values_to_not_be_null("year")
validator.expect_column_values_to_not_be_null("population")

# Population must be positive
validator.expect_column_values_to_be_between("population", min_value=1)
validator.expect_column_values_to_be_between("male", min_value=0)
validator.expect_column_values_to_be_between("female", min_value=0)

# No duplicate counties per year
validator.expect_compound_columns_to_be_unique(["county", "year"])

# Year range
validator.expect_column_values_to_be_between("year", min_value=2000, max_value=2030)

validator.save_expectation_suite()
print("Expectation suite saved.")

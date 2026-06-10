import great_expectations as gx

context = gx.get_context()

checkpoint = context.add_or_update_checkpoint(
    name="population_checkpoint",
    validations=[
        {
            "batch_request": {
                "datasource_name": "knbs_postgres",
                "data_asset_name": "raw_population",
            },
            "expectation_suite_name": "population_suite",
        }
    ],
    action_list=[
        {
            "name": "store_validation_result",
            "action": {"class_name": "StoreValidationResultAction"},
        },
        {
            "name": "send_email_on_failure",
            "action": {
                "class_name": "EmailAction",
                "notify_on": "failure",
                "smtp_address": "smtp.gmail.com",
                "smtp_port": 587,
                "sender_login": "your@email.com",
                "sender_password": "yourpassword",
                "receiver_emails": ["you@email.com"],
            },
        },
    ],
)

result = checkpoint.run()
print("Checkpoint result:", result["success"])

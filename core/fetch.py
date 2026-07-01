import json
import os
from apify_client import ApifyClient
from config.settings import LOCAL_FILE


def run_actor(actor_id, input_data):

    APIFY_TOKEN = os.environ["APIFY_TOKEN"]

    client = ApifyClient(APIFY_TOKEN)
    run = client.actor(actor_id).call(run_input=input_data)

    dataset_id = run.default_dataset_id
    raw = list(client.dataset(dataset_id).iterate_items())

    file_out = open(LOCAL_FILE, "w")
    json.dump(raw, file_out)
    file_out.close()

    return []
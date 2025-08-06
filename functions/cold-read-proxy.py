from azure.cosmos import CosmosClient, exceptions
from azure.storage.blob import BlobClient
import redis, json

def get_billing_record(record_id, customer_id):
    try:
        return cosmos_container.read_item(record_id, customer_id)
    except exceptions.CosmosResourceNotFoundError:
        cached = redis_client.get(record_id)
        if cached:
            return json.loads(cached)

        # Lookup in index
        index = index_container.read_item(record_id, customer_id)
        blob = BlobClient.from_blob_url(index["blobUri"])
        data = json.loads(blob.download_blob().readall())
        redis_client.set(record_id, json.dumps(data), ex=3600)
        return data

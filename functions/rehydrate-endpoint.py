def rehydrate_record(record_id, customer_id):
    index = index_container.read_item(record_id, customer_id)
    blob = BlobClient.from_blob_url(index["blobUri"])
    record = json.loads(blob.download_blob().readall())

    # Insert back to hot store
    cosmos_container.upsert_item(record)
    index["rehydrationStatus"] = "hot"
    index_container.upsert_item(index)
    return {"status": "rehydrated"}

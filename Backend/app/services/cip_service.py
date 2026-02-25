import os
import datetime

# The base path where all our "cloud" resources will be created.
LOCAL_CLOUD_STORAGE_PATH = "local_cloud_storage"

def create_local_bucket(bucket_name, provider):
    """Creates a folder on the local file system to simulate a cloud bucket."""
    try:
        # Create a provider-specific directory (e.g., local_cloud_storage/aws)
        provider_path = os.path.join(LOCAL_CLOUD_STORAGE_PATH, provider.lower())
        os.makedirs(provider_path, exist_ok=True)

        # Create the actual "bucket" folder
        bucket_path = os.path.join(provider_path, bucket_name)
        if os.path.exists(bucket_path):
            return {"status": "error", "message": f"Bucket '{bucket_name}' already exists."}
        
        os.makedirs(bucket_path)

        # Create a metadata file inside for proof
        with open(os.path.join(bucket_path, "metadata.txt"), "w") as f:
            f.write(f"Created On: {datetime.datetime.now()}\nProvider: {provider}\nStatus: Secured")

        return {"status": "success", "message": f"Local bucket '{bucket_name}' created at '{bucket_path}'."}
    
    except Exception as e:
        return {"status": "error", "message": str(e)}
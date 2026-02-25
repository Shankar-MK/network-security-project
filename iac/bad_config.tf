# This is a dummy config file for a GCP bucket to demonstrate a security flaw.
# Checkov will scan this file and flag it as insecure.

provider "google" {
  project = "dummy-project"
  region  = "us-central1"
}

resource "google_storage_bucket" "vulnerable_bucket" {
  name     = "my-project-vulnerable-bucket-unique-name"
  location = "US"
}

# This is the deliberate misconfiguration that Checkov will find
resource "google_storage_bucket_iam_member" "public_access" {
  bucket = google_storage_bucket.vulnerable_bucket.name
  role   = "roles/storage.objectViewer"
  member = "allUsers"
}
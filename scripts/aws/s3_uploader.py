
import logging
import os
from pathlib import Path, PurePosixPath

import boto3
import hashlib


# --------------------------------------------------
# Configuration
# --------------------------------------------------

AWS_REGION = os.getenv("AWS_REGION", "eu-north-1")

S3_BUCKET_NAME = os.getenv(
    "AWS_S3_BUCKET",
    "retail-sales-analytics-bucket"
)

SUPPORTED_FILE_TYPES = {
    ".json": "application/json",
    ".csv": "text/csv",
    ".parquet": "application/vnd.apache.parquet",
}

logger = logging.getLogger(__name__)


# --------------------------------------------------
# Create S3 Client
# --------------------------------------------------

def create_s3_client():
    """
    Create an S3 client using AWS's default credential
    provider chain.

    Credentials are obtained from the AWS CLI configuration
    or another supported AWS credential provider.
    """

    return boto3.client(
        "s3",
        region_name=AWS_REGION
    )

# -----------------------------------

def calculate_sha256(file_path: Path) -> str:
    """Calculate SHA-256 checksum using chunked reading."""

    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()
# -----------------------------------------
def verify_s3_object(
    s3_client,
    bucket_name: str,
    s3_key: str,
    expected_size: int,
    expected_sha256: str
) -> bool:
    """Verify uploaded S3 object size and SHA-256 metadata."""

    response = s3_client.head_object(
        Bucket=bucket_name,
        Key=s3_key
    )

    actual_size = response["ContentLength"]

    actual_sha256 = response.get(
        "Metadata", {}
    ).get("sha256")

    if actual_size != expected_size:
        raise ValueError(
            f"S3 size mismatch for {s3_key}. "
            f"Expected={expected_size}, Actual={actual_size}"
        )

    if actual_sha256 != expected_sha256:
        raise ValueError(
            f"S3 SHA-256 metadata mismatch for {s3_key}"
        )

    logger.info("S3 object verification passed: %s", s3_key)

    return True

# --------------------------------------------------
# Upload Individual File
# --------------------------------------------------

def upload_file_to_s3(
    local_file_path: str,
    s3_key: str,
    bucket_name: str = S3_BUCKET_NAME,
    s3_client=None
) -> str:
    """
    Upload a supported file to S3 and verify its size
    and SHA-256 metadata.
    """

    file_path = Path(local_file_path)

    if not file_path.is_file():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    file_extension = file_path.suffix.lower()

    if file_extension not in SUPPORTED_FILE_TYPES:
        raise ValueError(
            f"Unsupported file format: {file_extension}"
        )

    s3_key = str(PurePosixPath(s3_key))

    if (
        not s3_key
        or s3_key.startswith("/")
        or "\\" in s3_key
        or ".." in PurePosixPath(s3_key).parts
    ):
        raise ValueError(f"Invalid S3 key: {s3_key}")

    content_type = SUPPORTED_FILE_TYPES[file_extension]

    if s3_client is None:
        s3_client = create_s3_client()

    file_size = file_path.stat().st_size
    file_sha256 = calculate_sha256(file_path)

    s3_client.upload_file(
        Filename=str(file_path.resolve()),
        Bucket=bucket_name,
        Key=s3_key,
        ExtraArgs={
            "ContentType": content_type,
            "Metadata": {
                "sha256": file_sha256
            }
        }
    )

    verify_s3_object(
        s3_client=s3_client,
        bucket_name=bucket_name,
        s3_key=s3_key,
        expected_size=file_size,
        expected_sha256=file_sha256
    )

    s3_uri = f"s3://{bucket_name}/{s3_key}"

    logger.info("File uploaded and verified: %s", s3_uri)

    return s3_uri

# --------------------------------------------------
# Upload Directory
# --------------------------------------------------

def upload_directory_to_s3(
    local_directory: str,
    s3_prefix: str,
    bucket_name: str = S3_BUCKET_NAME
) -> list[str]:
    """
    Upload all supported files from a directory
    recursively, preserving the directory structure.

    Unsupported file formats are skipped.

    Args:
        local_directory: Local directory path.
        s3_prefix: Destination folder prefix in S3.
        bucket_name: S3 bucket name.

    Returns:
        List of uploaded S3 URIs.
    """
    s3_client = create_s3_client()

    directory_path = Path(local_directory)

    if not directory_path.is_dir():
        raise NotADirectoryError(
            f"Directory not found: {directory_path}"
        )

    uploaded_files = []

    for file_path in directory_path.rglob("*"):

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in SUPPORTED_FILE_TYPES:
            logger.warning(
                "Skipping unsupported file: %s",
                file_path.name
            )
            continue

        relative_path = file_path.relative_to(directory_path)

        s3_key = str(
            PurePosixPath(s3_prefix) / PurePosixPath(relative_path.as_posix())
        )

        uploaded_uri = upload_file_to_s3(
            local_file_path= str(file_path),
            s3_key= s3_key,
            bucket_name= bucket_name,
            s3_client = s3_client
        )

        uploaded_files.append(uploaded_uri)

    logger.info(
        "Directory upload completed. Files uploaded: %d",
        len(uploaded_files)
    )

    return uploaded_files

import boto3
aws_config_console = boto3.session.Session(profile_name = "default")
s3_client = aws_config_console.client('s3' , region_name = "us-east-1")
my_bucket = 'sakrbuckets333'
# Bucket_name  = "stagingsakr"
# Bucket_name2 = "datawarehousesakr"

s3_client.create_bucket(
    Bucket="athenaprojectspotifyyyyyy"
)
print("sucessfully craeted")
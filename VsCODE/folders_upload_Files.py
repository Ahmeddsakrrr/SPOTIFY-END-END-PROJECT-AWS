import boto3
s3 = boto3.client("s3")
##s3.put_object(Bucket='sakrbuckets3' , Key = "staging")
#s3.upload_file(album_path, "sakrbuckets3", Key ="staging/album" , ExtraArgs=None, Callback=None, Config=None)
# print("file uploaded successfully")

album_path = r"C:\Users\ahmsakr\Downloads\AWS-HANDS-ON\Youtube-SPOTIFY END-END PROJECT\Datasrcs\albums.csv"
track_path = r"C:\Users\ahmsakr\Downloads\AWS-HANDS-ON\Youtube-SPOTIFY END-END PROJECT\Datasrcs\track.csv"
artists_path = r"C:\Users\ahmsakr\Downloads\AWS-HANDS-ON\Youtube-SPOTIFY END-END PROJECT\Datasrcs\artists.csv"

def upload(file_path,Bucket_name,key_name):
    s3.upload_file(file_path , Bucket_name , key_name,ExtraArgs={"ContentType": "text/csv"}, Callback=None, Config=None)
    print(f"{key_name} uploaded in {Bucket_name} sucessfully!!! ")

upload(album_path,"sakrbuckets333","staging/albums.csv")

upload(track_path,"sakrbuckets333","staging/track.csv")
upload(artists_path,"sakrbuckets333","staging/artists.csv")
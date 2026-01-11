from pytube import YouTube
import os

def download_youtube_video_pytube(video_url, save_path="downloads"):
    try:
        # Create a YouTube object
        yt = YouTube(video_url)


    # Get the highest resolution video stream (video and audio merged)
        video = yt.streams.get_highest_resolution()

    # Create the download directory if it doesn't exist
        if not os.path.exists(save_path):
         os.makedirs(save_path)

    # Download the video
         print(f"Downloading: {yt.title}...")
         video.download(output_path=save_path)
         print("Download complete!")
         
    except Exception as e:
         print(f"An error occured: {e}")
         print("Please check the URL or your network connection.")

if_name_ == "_main_"
      # Input YouTube video URL
video_url = input("Enter the YouTube video URL: ").strip()

      # Input save directory (or press Enter for default 'downloads')
save_path = input("Enter the save path (or press Enter for default 'downloads'):")

      # Call the function to download the video
download_youtube_video_pytube(video_url, save_path)


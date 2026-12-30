Use this project to control music and lighting during a Dungeons and Dragons session. I use a raspberry pi zero enclosed in a 3D printed box with physical buttons.

- Generate a username for Hue API, and generate a client id, client secret key for Spotify.

- Set redirect url according to Spotify directions.

- Requires qhue and spotipy

- Set Hue and Spotify credentials in `config.py` to your credentials. Set scenes and track/playlist urls here as well

- Add more buttons by copying the existing functions and changing the GPIO pin number and hue/spotify commands. 

- May need to adjust Spotify scopes for different commands. Read Spotify API docs for more information.

- The first run and Spotify button press should open a webpage for you to sign into your Spotify account. If a "cache" file exists, everything should work now. 

    -Make sure that you specify the correct cache path. I typically use "/home/pi/cache". NOT including the leading "/" will give an error "Couldn't write token to cache at: home/pi/cache" and the code will not work effectively. 

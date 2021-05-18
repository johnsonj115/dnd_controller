Generate a username for Hue API, and generate a client id, client secret key for Spotify.

Set redirect url according to Spotify directions.

Requires qhue and spotipy

Set environment variables as follows
```
export SPOTIPY_CLIENT_ID='your-spotify-client-id'
export SPOTIPY_CLIENT_SECRET='your-spotify-client-secret'
export SPOTIPY_REDIRECT_URI='your-app-redirect-url'
export HUE_API_KEY='your-hue-api-key'
export BRIDGE_IP='your-bridge-ip'
export CACHE_PATH='your-cache-path'
```

Add more buttons by copying the existing functions and changing the GPIO pin number and hue/spotify commands. 

May need to adjust Spotify scopes for different commands.

The first run and Spotify button press should open a webpage for you to sign into your Spotify account. If a "cache" file exists, everything should work now. 
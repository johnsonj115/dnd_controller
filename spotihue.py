import RPi.GPIO as GPIO
import time
from qhue import Bridge

import spotipy
from spotipy.oauth2 import SpotifyOAuth

import threading
import os

client_id = os.environ.get("SPOTIFY_CLIENT_ID")
client_secret = os.environ.get("SPOTIFY_CLIENT_SECRET")
redirect_url = os.environ.get("SPOTIFY_REDIRECT_URI")
api_user = os.environ.get("HUE_API_KEY")
cache_path = os.environ.get("CACHE_PATH")
bridge_ip = os.environ.get("BRIDGE_IP")

#Spotify Authentication
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=client_id,
                                               client_secret=client_secret,
                                               redirect_uri=redirect_url,
                                               scope="user-read-playback-state,user-modify-playback-state",
                                               cache_path=cache_path))

#Connect to Hue Bridge
b = Bridge(bridge_ip, api_user)
lights = b.lights
groups = b.groups

#Uncomment for debugging
def sys_run():
    threading.Timer(5.0, sys_run).start()
    print ("App Running")

sys_run()

#Suppress pin 3 and 5 warnings
GPIO.setwarnings(False)

#Setup Light Control
GPIO.setmode(GPIO.BOARD)
GPIO.setup(3, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(5, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(8, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(10, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(11, GPIO.IN, pull_up_down=GPIO.PUD_UP)

#Setup Music Control
GPIO.setup(15, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(16, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(18, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(19, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(21, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(22, GPIO.IN, pull_up_down=GPIO.PUD_UP)

#Future Development
#GPIO.setup(23, GPIO.IN, pull_up_down=GPIO.PUD_UP)
#GPIO.setup(24, GPIO.IN, pull_up_down=GPIO.PUD_UP)
#GPIO.setup(26, GPIO.IN, pull_up_down=GPIO.PUD_UP)

#Power Control
#GPIO.setup(<PIN>, GPIO.IN, pull_up_down=GPIO.PUD_UP)

#Control Lights
def button_normal_reset(channel):
    print ("GPIO 3 Pressed")
    groups(6, 'action', on=True, scene="XTxhM7VPbJTllFi", transitiontime=25)

def button_off(channel):
    print ("GPIO 5 Pressed")
    groups(6, 'action', on=False)

def button_dim_75(channel):
    print ("GPIO 7 Pressed")
    groups(6, 'action', on=True, scene="XTxhM7VPbJTllFi", transitiontime=25)
    time.sleep(2)
    groups(6, 'action', bri=190, transitiontime=25)

def button_dim_50(channel):
    print ("GPIO 8 Pressed")
    groups(6, 'action', on=True, scene="XTxhM7VPbJTllFi", transitiontime=25)
    time.sleep(1)
    groups(6, 'action', bri=127, transitiontime=25)

def button_blue(channel):
    print ("GPIO 10 Pressed")
    groups(6, 'action', on=True, scene="02n9oSzXAzrkERr", transitiontime=25)

def button_red(channel):
    print ("GPIO 11 Pressed")
    groups(6, 'action', on=True, scene="-AQrgsqNK8XYFFO", transitiontime=25)

#Control Music
def button_combat(channel):
    print("15 Pressed")
    #Combat Playlist
    sp.start_playback(device_id='1bb67ad3549984dab43fc37398e0107dcc64ee9a', context_uri="spotify:playlist:7oSgyTQSblSA0K5l9sXsDP")
    time.sleep(0.2)

def button_background(channel):
    print("16 Pressed")
    #General Background
    sp.start_playback(device_id='1bb67ad3549984dab43fc37398e0107dcc64ee9a', context_uri="spotify:playlist:0cunNjgONCVLqn2utcygml")
    time.sleep(0.2)

def button_tavern(channel):
    print("18 Pressed")
    #Tavern Playlist
    sp.start_playback(device_id='1bb67ad3549984dab43fc37398e0107dcc64ee9a', context_uri="spotify:playlist:6kN4WBNUyO2jKCnwQfSgpL")
    time.sleep(0.2)

def button_winter_travel(channel):
    print("19 Pressed")
    # Winter Travel Playlist
    sp.start_playback(device_id='1bb67ad3549984dab43fc37398e0107dcc64ee9a', context_uri="spotify:playlist:19fblWorZq3CdvSTHL0xfU")
    time.sleep(0.2)

def button_elfey(channel):
    print("21 Pressed")
    # Elven/Fey Forest Playlist
    sp.start_playback(device_id='1bb67ad3549984dab43fc37398e0107dcc64ee9a', context_uri="spotify:playlist:3BExVHC239QUifHdXwPeNu")

def button_skip(channel):
    # Skip Track
    print("GPIO 22 Pressed")
    sp.next_track(device_id='1bb67ad3549984dab43fc37398e0107dcc64ee9a')
    time.sleep(0.2)

# Future Develpment
# def button_play(channel):
#     #Play
#     print ("GPIO 23 Pressed")
#     sp.start_playback(device_id='1bb67ad3549984dab43fc37398e0107dcc64ee9a')
#     time.sleep(0.2)
#
# def button_pause(channel):
#     # Pause
#     print ("GPIO 24 Pressed")
#     sp.pause_playback(device_id='1bb67ad3549984dab43fc37398e0107dcc64ee9a')
#     time.sleep(0.2)
#
# def button_prev(channel):
#     # Previous Track
#     print ("GPIO 26 Pressed")
#     sp.previous_track(device_id='1bb67ad3549984dab43fc37398e0107dcc64ee9a')
#     time.sleep(0.2)

# def button_power_off():
#     print ("Shut Down")
#     time.sleep(2)
#     os.system("sudo shutdown now")

#Light Control Events
GPIO.add_event_detect(3, GPIO.RISING, callback=button_normal_reset, bouncetime=200)
GPIO.add_event_detect(5, GPIO.RISING, callback=button_off, bouncetime=200)
GPIO.add_event_detect(7, GPIO.RISING, callback=button_dim_75, bouncetime=200)
GPIO.add_event_detect(8, GPIO.RISING, callback=button_dim_50, bouncetime=200)
GPIO.add_event_detect(10, GPIO.RISING, callback=button_blue, bouncetime=200)
GPIO.add_event_detect(11, GPIO.RISING, callback=button_red, bouncetime=200)

#Music Control Events
GPIO.add_event_detect(15, GPIO.RISING, callback=button_combat, bouncetime=200)
GPIO.add_event_detect(16, GPIO.RISING, callback=button_background, bouncetime=200)
GPIO.add_event_detect(18, GPIO.RISING, callback=button_tavern, bouncetime=200)
GPIO.add_event_detect(19, GPIO.RISING, callback=button_winter_travel, bouncetime=200)
GPIO.add_event_detect(21, GPIO.RISING, callback=button_elfey, bouncetime=200)
GPIO.add_event_detect(22, GPIO.RISING, callback=button_skip, bouncetime=200)

#Future Development
# GPIO.add_event_detect(23, GPIO.RISING, callback=button_pause, bouncetime=200)
# GPIO.add_event_detect(24, GPIO.RISING, callback=button_play, bouncetime=200)
# GPIO.add_event_detect(26, GPIO.RISING, callback=button_prev, bouncetime=200)

#Power Control
# GPIO.add_event_detect(<PIN>, GPIO.RISING, callback=button_prev, bouncetime=200)

#Loop to keep program running and clean GPIO
try:
    while True:
        time.sleep(.5)
except KeyboardInterrupt:
    GPIO.cleanup()
import RPi.GPIO as GPIO
import time
import threading
import os
import random
import schedule

from qhue import Bridge

import spotipy
from spotipy.oauth2 import SpotifyOAuth

from config import *

# Spotify Authentication
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=client_id,
                                               client_secret=client_secret,
                                               redirect_uri=redirect_url,
                                               scope="user-read-playback-state,user-modify-playback-state",
                                               cache_path=cache_path))

# Connect to Hue Bridge
b = Bridge(bridge_ip, api_user)
groups = b.groups
lights = b.lights


# Uncomment for debugging
def sys_run():
    threading.Timer(5.0, sys_run).start()
    print("App Running")


sys_run()


# Flash lights at time for break reminder
def break_lights():
    i = 0
    while i < 2:
        groups(6, 'action', alert="select")
        time.sleep(1)


schedule.every().tuesday.at(break_time).do(break_lights)

# Suppress pin 3 and 5 warnings
GPIO.setwarnings(False)

# Setup Light Control
GPIO.setmode(GPIO.BOARD)
GPIO.setup(3, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(5, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(8, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(10, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(11, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# Setup Music Control
GPIO.setup(15, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(16, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(18, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(19, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(21, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(22, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(23, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(24, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# Power Off
GPIO.setup(26, GPIO.IN, pull_up_down=GPIO.PUD_UP)


# Future Development
# GPIO.setup(<PIN>, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# Control Lights
def button_normal_reset(channel):
    print("GPIO 3 Pressed")
    groups(6, 'action', on=True, scene=normal, transitiontime=25)


def button_off(channel):
    print("GPIO 5 Pressed")
    groups(6, 'action', on=False)


def button_dim_75(channel):
    print("GPIO 7 Pressed")
    groups(6, 'action', on=True, scene=normal)
    time.sleep(1)
    groups(6, 'action', bri=190, transitiontime=25)


def button_dim_50(channel):
    print("GPIO 8 Pressed")
    groups(6, 'action', on=True, scene=normal)
    time.sleep(1)
    groups(6, 'action', bri=127, transitiontime=25)


def button_blue(channel):
    print("GPIO 10 Pressed")
    groups(6, 'action', on=True, scene=blue, transitiontime=25)


def button_red(channel):
    print("GPIO 11 Pressed")
    groups(6, 'action', on=True, scene=red, transitiontime=25)


# #Make lights flicker like candle/fire
# def button_candle(channel):
#     print("Flicker")
#     # time.sleep(1)
#     # lights(5, 'state', bri=random.randint(50, 250))
#     # time.sleep(1)
#     # lights(6, 'state', bri=random.randint(50, 250))
#     # time.sleep(1)
#     # lights(7, 'state', bri=random.randint(50, 250))
#     # time.sleep(1)
#     # lights(8, 'state', bri=random.randint(50, 250))
#     lights(random.randint(5, 8), 'state', bri=random.randint(50, 250))
#     time.sleep(random.random())


# Control Music
# Combat Playlist
def button_combat(channel):
    print("GPIO 15 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=combat)
    time.sleep(1)


# General Background
def button_background(channel):
    print("GPIO 16 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=background)
    time.sleep(1)


# Tavern Playlist
def button_tavern(channel):
    print("GPIO 18 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=tavern)
    time.sleep(1)


# Winter Travel Playlist
def button_winter_travel(channel):
    print("GPIO 19 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=winter_travel)
    time.sleep(1)


# Elven/Fey Forest Playlist
def button_elfey(channel):
    print("GPIO 21 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=fey_forest)
    time.sleep(1)


# Church/Shrine
def button_new_playlist(channel):
    print("GPIO 21 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=church_shrine)
    time.sleep(1)


# Play
def button_play_pause(channel):
    print("GPIO 23 Pressed")
    if sp.currently_playing()['is_playing'] == False:
        sp.start_playback(device_id=device_id_code)
        time.sleep(1)
    else:
        sp.pause_playback(device_id=device_id_code)
        time.sleep(1)


# Skip Track
def button_skip(channel):
    print("GPIO 24 Pressed")
    sp.next_track(device_id=device_id_code)
    time.sleep(1)


# Shutdown RPI
def button_power_off(channel):
    print("GPIO 26 Pressed")
    time.sleep(1)
    # os.system("sudo shutdown now")


# Light Control Events
GPIO.add_event_detect(3, GPIO.FALLING, callback=button_normal_reset, bouncetime=200)
GPIO.add_event_detect(5, GPIO.FALLING, callback=button_off, bouncetime=200)
GPIO.add_event_detect(7, GPIO.FALLING, callback=button_dim_75, bouncetime=200)
GPIO.add_event_detect(8, GPIO.FALLING, callback=button_dim_50, bouncetime=200)
GPIO.add_event_detect(10, GPIO.FALLING, callback=button_blue, bouncetime=200)
GPIO.add_event_detect(11, GPIO.FALLING, callback=button_red, bouncetime=200)

# Music Control Events
GPIO.add_event_detect(15, GPIO.FALLING, callback=button_combat, bouncetime=200)
GPIO.add_event_detect(16, GPIO.FALLING, callback=button_background, bouncetime=200)
GPIO.add_event_detect(18, GPIO.FALLING, callback=button_tavern, bouncetime=200)
GPIO.add_event_detect(19, GPIO.FALLING, callback=button_winter_travel, bouncetime=200)
GPIO.add_event_detect(21, GPIO.FALLING, callback=button_elfey, bouncetime=200)
GPIO.add_event_detect(22, GPIO.FALLING, callback=button_new_playlist, bouncetime=200)

# Play/Pause & Skip
GPIO.add_event_detect(23, GPIO.FALLING, callback=button_play_pause, bouncetime=200)
GPIO.add_event_detect(24, GPIO.FALLING, callback=button_skip, bouncetime=200)

# Power Off
GPIO.add_event_detect(26, GPIO.FALLING, callback=button_power_off, bouncetime=200)

# Future Development
# GPIO.add_event_detect(<PIN>, GPIO.FALLING, callback=button_prev, bouncetime=200)

# Loop to keep program running and clean GPIO
try:
    while True:
        schedule.run_pending()
        time.sleep(1)
except KeyboardInterrupt:
    GPIO.cleanup()

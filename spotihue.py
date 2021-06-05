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


# # Uncomment for debugging
# def sys_run():
#     threading.Timer(5.0, sys_run).start()
#     print("App Running")
#
#
# sys_run()


# Flash lights at time for break reminder
def break_lights():
    groups(6, 'action', alert="select")


schedule.every().tuesday.at(break_time).do(break_lights)
schedule.every().wednesday.at(break_time).do(break_lights)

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

# Play/Pause & Skip
GPIO.setup(23, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(24, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# Power Off
GPIO.setup(26, GPIO.IN, pull_up_down=GPIO.PUD_UP)


# Control Lights
def button_3(channel):
    # print("GPIO 3 Pressed")
    groups(6, 'action', on=True, scene=normal, transitiontime=25)


def button_5(channel):
    # print("GPIO 5 Pressed")
    groups(6, 'action', on=False)


def button_7(channel):
    # print("GPIO 7 Pressed")
    groups(6, 'action', on=True, scene=normal)
    time.sleep(.5)
    groups(6, 'action', bri=190, transitiontime=25)


def button_8(channel):
    # print("GPIO 8 Pressed")
    groups(6, 'action', on=True, scene=normal)
    time.sleep(.5)
    groups(6, 'action', bri=127, transitiontime=25)


def button_10(channel):
    # print("GPIO 10 Pressed")
    groups(6, 'action', on=True, scene=blue, transitiontime=25)


def button_11(channel):
    # print("GPIO 11 Pressed")
    groups(6, 'action', on=True, scene=red, transitiontime=25)


# Control Music
# Combat Playlist
def button_15(channel):
    # print("GPIO 15 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=combat)


# General Background
def button_16(channel):
    # print("GPIO 16 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=background)


# Tavern Playlist
def button_18(channel):
    # print("GPIO 18 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=tavern)


# Winter Travel Playlist
def button_19(channel):
    # print("GPIO 19 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=winter_travel)


# Elven/Fey Forest Playlist
def button_21(channel):
    # print("GPIO 21 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=fey_forest)


# Church/Shrine Playlist
def button_22(channel):
    # print("GPIO 22 Pressed")
    sp.start_playback(device_id=device_id_code, context_uri=church_shrine)


# Play/Pause
def button_23(channel):
    # print("GPIO 23 Pressed")
    if not sp.currently_playing()['is_playing']:
        sp.start_playback(device_id=device_id_code)
    else:
        sp.pause_playback(device_id=device_id_code)


# Skip Track
def button_24(channel):
    # print("GPIO 24 Pressed")
    sp.next_track(device_id=device_id_code)


# Shutdown RPI
def button_26(channel):
    # print("GPIO 26 Pressed")
    time.sleep(1)
    os.system("sudo shutdown -h now")


# Light Control Events
GPIO.add_event_detect(3, GPIO.FALLING, callback=button_3, bouncetime=200)
GPIO.add_event_detect(5, GPIO.FALLING, callback=button_5, bouncetime=200)
GPIO.add_event_detect(7, GPIO.FALLING, callback=button_7, bouncetime=200)
GPIO.add_event_detect(8, GPIO.FALLING, callback=button_8, bouncetime=200)
GPIO.add_event_detect(10, GPIO.FALLING, callback=button_10, bouncetime=200)
GPIO.add_event_detect(11, GPIO.FALLING, callback=button_11, bouncetime=200)

# Music Control Events
GPIO.add_event_detect(15, GPIO.FALLING, callback=button_15, bouncetime=200)
GPIO.add_event_detect(16, GPIO.FALLING, callback=button_16, bouncetime=200)
GPIO.add_event_detect(18, GPIO.FALLING, callback=button_18, bouncetime=200)
GPIO.add_event_detect(19, GPIO.FALLING, callback=button_19, bouncetime=200)
GPIO.add_event_detect(21, GPIO.FALLING, callback=button_21, bouncetime=200)
GPIO.add_event_detect(22, GPIO.FALLING, callback=button_22, bouncetime=200)

# Play/Pause & Skip
GPIO.add_event_detect(23, GPIO.FALLING, callback=button_23, bouncetime=200)
GPIO.add_event_detect(24, GPIO.FALLING, callback=button_24, bouncetime=200)

# Power Off
GPIO.add_event_detect(26, GPIO.FALLING, callback=button_26, bouncetime=200)

# Loop to keep program running and clean GPIO
try:
    while True:
        schedule.run_pending()
        time.sleep(1)
except KeyboardInterrupt:
    GPIO.cleanup()

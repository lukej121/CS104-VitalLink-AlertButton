import time
import RPi.GPIO as GPIO
import requests
GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

button_pressed = False
while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        requests.post("https://api.telegram.org/bot8793290535:AAH37OoGx4hBFbmvktcWwVlrIdMCvjOQ0-8/sendMessage", json = {"chat_id": 6752093744, "text": "Someone pressed the alert button!"})
        button_pressed = True
    elif GPIO.input(7) == GPIO.LOW:
        button_pressed = False
    time.sleep(0.1)

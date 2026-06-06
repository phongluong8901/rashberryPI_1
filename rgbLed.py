import RPi.GPIO as GPIO
from time import sleep
rPin=16
gPin=20
bPin=21
GPIO.setmode(GPIO.BCM)
GPIO.setup(16,GPIO.OUT)
GPIO.setup(20,GPIO.OUT)
GPIO.setup(21,GPIO.OUT)
def setColor(x,y,z):
	GPIO.output(rPin,x)
	GPIO.output(gPin,y)
	GPIO.output(bPin,z)
while(True):
	setColor(0,1,1)
	sleep(2)
	setColor(1,0,1)
	sleep(2)
	setColor(0,0,1)
	sleep(2)

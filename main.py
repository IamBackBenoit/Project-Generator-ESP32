import math
import time
from Arduino import Arduino

"""
    Global variables to set/change depending of the experiment resources
"""
length_eolienne = 0.5 # (m)
k = 0.5 # v/rad/s constant of the generator
tsr = 5 # should be changed -> if we have an "anénomètre" to calculate the wind speed but normally for our eoliene it should be ~= 5
port = "COM3" # port of the computer used to connect to the arduino
pin_tension : int = 34 # the pin used to calculate the voltage


"""
    Arduino's settings
"""

board = Arduino(port) # connect the Arduino to our code


# Connect to get the tension(V) and rpm(rad.s-1) of the generator
adc_ref : float = 3.3 # the adc reference for esp32
adc_max : float = 4095.0 # the esp32 max resolution



def calcul_tension_produced(voltage : float,rpm : float) -> float:
    """
        This function will calculate the constant of the tension produced for a speed of 1rad/s of the generator
    
        the parameters of this function are :

            - the Tension
            - the RPM
        
        the functions used : 

            - w = 2pi.RPM / 60 -> angular speed of the generator
            - k = E / w -> the constant to return
    """
    omega = 2*math.pi*rpm / 60
    k = voltage / omega
    return k

"""
    In the next loop will be calculate :

        - the voltage (out) of the generator
        - the speed and the rpm of the rotor

"""


while True:

    # get the voltage
    adc_val = board.analogRead(pin_tension)
    voltage : float = (adc_val * adc_ref)/adc_max
    # print the result
    print('Generator')
    print(f' Voltage : {voltage:.3f} V ')

    # get the rpm
    omega = voltage / k
    rpm = omega * 60 / (2*math.pi)

    print('Rotor')
    print(f' Speed : {omega:.2f} rad/s , RPM : {rpm:.2f} RPM ')

    # calcul wind's speed
    v_pale = omega * length_eolienne
    v_wind = tsr/v_pale
    print('Wind')
    print(f' Winds Speed {v_wind} m/s ')
    
    # wait a certain time
    time.sleep(0.5)

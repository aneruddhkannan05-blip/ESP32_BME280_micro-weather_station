'''
have to import necessary libraries (inluding the BME280 library just created) in so the esp32 has enough data/code to work with
'''
from machine import Pin, I2C
from time import sleep
import BME280

def calculateHeatIndex(temp_f, humidity):
    '''
    uses the Rothfusz regression to calcuate the heat index (Farenheit)
    returns the ambient temperature if the heat index conditions are not met (T< 80°F)
    '''
    if temp_f < 80:
        return temp_f
    
    heatIndex = (-42.379 
          + (2.04901523 * temp_f) 
          + (10.14333127 * humidity) 
          - (0.22475541 * temp_f * humidity) 
          - (0.00683783 * temp_f * temp_f) 
          - (0.05481717 * humidity * humidity) 
          + (0.00122874 * temp_f * temp_f * humidity) 
          + (0.00085282 * temp_f * humidity * humidity) 
          - (0.00000199 * temp_f * temp_f * humidity * humidity))
    return heatIndex


# ESP32 - Pin assignment
i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=10000)
bme = BME280.BME280(i2c=i2c)
#sensor needs to be instantiated outside the while loop to work correctly
#the sensor was instantiated inside the while loop in the original code
while True:
    try:
      temp_raw = bme.temperature
      hum_raw = bme.humidity
      pres_raw = bme.pressure
      
      temp_c = float(str(temp_raw).replace('C', '').replace('°', ''))
      hum = float(str(hum_raw).replace('%', ''))
      temp_f = (temp_c * 9/5) +32
      
      heatIndex = calculateHeatIndex(temp_f, hum)

      # Thonny Plotter format added inside the try block
      print(f"Temp_F:{temp_f:.2f}", f"Humidity:{hum:.2f}", f"FeelsLike_F:{heatIndex:.2f}")
      #print(pres_raw)
      #pressure is commented out because it messes up the scaling on Thonny's built in visualizer; you can uncomment it if you want to see the pressure
      #additionally, the units for humidity are hPa (not printed b/c doing so would, again, mess up Thonny's built in visualizer
      
      sleep(2)
      
      '''
      the sleep time is measured in seconds, so you can decrease the sleep time to get a clearer picture of the weather change over a
      short period of time, or you can increase the sleep interval if you want to get a clear picture of weather change over a long period of time
      ie. short sleep time = frequent sampling (good for measuring/tracking trends in weather over a small interval of time)
      long sleep time = less frequent sampling (good if you want to measure/track trends in weather over a longer interval of time)
      '''
      
    except Exception as e:
      print("Something went wrong.", e)
      sleep(2)
      
'''
my main additions to the origignal open source code:
formatting changes
try except block for (basic) error catching
heatIndex to get a more accurate feels like temperature (useful where I live in Dallas)
making Temperature, humidity, and the feels like temperature visualizable in Thonny
'''
This repository contains a program that demonstrates how to develop a micro-weather station using an ESP32 and a BME280.<br> The micro-weather station can track changes in atmospheric weather conditions over time.<br>

Hardware and Wiring:

embedded system: ESP32\
sensor: BME280\ 
enclosure: 3D-printed Stevenson shield (see hardware/Stevenson shield folder)\ 
wiring: see hardware/wiring.md for exact wiring\

Setup:

1. Obtain an ESP32, a BME280, a small breadboard, jumper wires, and the 3D-printed Stevenson shield.\
2. Download Thonny: https://thonny.org/\
3. Flash MicroPython onto the ESP32.\
4. Copy the Python files (`BME280.py` and `boot.py`) inside the src folder to the ESP32.\
5. Follow instructions for wiring the ESP32 to the BME280.\
6. Connect the micro-weather station to your laptop and run boot.py.\

Current Status and Caveats:\

Working: temperature/humidity/feels-like temperature\
Gaps: pressure commented out due to scaling issues on graph\

Acknowledgements and License:\
See ACKNOWLEDGEMENTS.md and LICENSE 

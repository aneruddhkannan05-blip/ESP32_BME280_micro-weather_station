This repository contains a program that demonstrates how to develop a micro-weather station using an ESP32 and a BME280.<br> The micro-weather station can track changes in atmospheric weather conditions over time.<br>

Hardware and Wiring:

embedded system: ESP32<br>
sensor: BME280<br> 
enclosure: 3D-printed Stevenson shield (see hardware/Stevenson shield folder)<br> 
wiring: see hardware/wiring.md for exact wiring<br>

Setup:

1. Obtain an ESP32, a BME280, a small breadboard, jumper wires, and the 3D-printed Stevenson shield.<br>
2. Download Thonny: https://thonny.org/<br>
3. Flash MicroPython onto the ESP32.<br>
4. Copy the Python files (`BME280.py` and `boot.py`) inside the src folder to the ESP32.<br>
5. Follow instructions for wiring the ESP32 to the BME280.<br>
6. Connect the micro-weather station to your laptop and run boot.py.<br>

Current Status and Caveats:<br>

Working: temperature/humidity/feels-like temperature<br>
Gaps: pressure commented out due to scaling issues on graph<br>

Acknowledgements and License:<br>
See ACKNOWLEDGEMENTS.md and LICENSE 

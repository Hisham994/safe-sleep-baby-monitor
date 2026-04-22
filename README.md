Team Setup Checklist: Wio Terminal & VS Code

Phase 1: The Tools

Every member needs to install these three things:

1.	Arduino CLI: CLI installation guide: https://git.chalmers.se/peldszus/dit114-ci-workshop
2.	Note: Create a folder at C:\ArduinoCLI, move the .exe there, and copy the path.

Phase 2: VS Code Configuration(Adding Arduino Extension)

1.	Open VS Code and install the Arduino Community Edition (Identifier : vscode-arduino.vscode-arduino-community).
2.	Open Settings (Ctrl + ,) and search for arduino.path.
3.	Paste your path: C:\ArduinoCLI (check the file path locally, usually in Programfiles)
4.	Search for arduino.commandPath and type: arduino-cli.exe.
5.	Search for arduino.useArduinoCli and tick the box.
6.	Restart VS Code.

Phase 3: Teaching VS Code about Wio Terminal
Open the VS Code Terminal and run these two commands():

1.	arduino-cli core update-index

 Eg:"C:\Users\Harshani\Desktop\SEM\software_engineering\system_development\baby-room-monitor\safe-sleep-baby> arduino-cli core update-index"

2.	arduino-cli core install seeeduino:samd

Eg:"C:\Users\Harshani\Desktop\SEM\software_engineering\system_development\baby-room-monitor\safe-sleep-baby> arduino-cli core install seeeduino:samd"

Phase 4: The Project structure that you have cloned should look like this.

safe-sleep-baby/ (Root)
├── .gitignore              <-- The file we just created
├── README.md               <-- Instructions for the team
├── firmware/               <-- ALL Wio Terminal code goes here
│   └── baby_monitor_src/   <-- Folder name MUST match .ino name
│       └── baby_monitor_src.ino
├── backend/                <-- Python / Flask code
│   └── app.py
├── frontend/               <-- HTML / CSS / JS files
│   └── index.html
└── docs/                   <-- Diagrams, Circuit maps, or Requirements

Phase 5: The "First Connection" Test

1.	Connect the Wio Terminal via USB.
2.	In the bottom blue bar of VS Code:
3.	Click Select Board → Type and select "Seeduino Wio Terminal".
⦁	Click Select Port → Select your COM port(USB).
1.	Open a .ino file and click the Upload Arrow (top right).
2.	If the bottom terminal says [Done] Uploading, you are ready to code!Project Structure



----------------- To connect the sensors ----------------

1. In order to test on your laptop, make sure the Arduino libraries are installed by running the commands below in terminal:
arduino-cli lib update-index
arduino-cli lib install "PubSubClient"
arduino-cli lib install "DHT sensor library"
arduino-cli lib install "Adafruit Unified Sensor"
arduino-cli core update-index
arduino-cli core install Seeeduino:samd

2. Connect Wio Terminal as Phase 5 above.

3. Light Sensor: No wiring needed.
Loudness Sensor: Plug the cable into the right Grove port of Wio Terminal.
Temperature&Humidity Sensor (DHT11): Use the cable with 4 pin wires on one side!!
    Red Wire -> 3V3
    Black wire -> GND
    Yellow wire -> D0
    See the link below for reference:
    https://wiki.seeedstudio.com/Wio-Terminal-Getting-Started/

--------------------Threshold_Checker-------------------------

For this code to run, make sure you have installed the YAML library in your terminal:

Bash
pip install pyyaml

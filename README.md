<p align="center">
    <img src="assets/logo.png" height="128px" />
    <h1 align="center">ECAM A320 python</h1>
</p>

<p align="center">
    <img src="https://img.shields.io/badge/Python-%233670A0.svg?logo=python&logoColor=ffdd54" />
    <img src="https://img.shields.io/badge/Linux-FCC000?logo=linux&logoColor=black" />
    <img src="https://img.shields.io/badge/macOS-000000?logo=apple&logoColor=F0F0F0" />
    <img src="https://custom-icon-badges.demolab.com/badge/Windows-0078D6?logo=windows11&logoColor=white" />
    <img src="https://img.shields.io/badge/License-MIT-green.svg?style=flat&logo=open-source-initiative&logoColor=white" />
    <img src="https://hackatime.hackclub.com/api/v1/badge/U0BJM7Z8MRT/C3A5M7/A320-ECAM-Python" />
    <br />
    A A320 ECAM made in Python with Turtle 
</p>



>[!WARNING]
>For MacOs must be run as admin with Sudo and accessibility 
>Windows and Linux are also probably concerned


## Features

The ECAM simulate the plane fuel comsumption, Eng 1 & 2 and some simple phase of flight like landing, Go-around and take-off

Flicker-Free refresh screen with Turtle

Full control on the engine (Start,run and shutdown)

Engine Mode (CLB FLEX/MCT TOGA) near N1

Control on the Flaps & Spoiler 

## How to use


### Controls

ECAM stand for **Electronic Centralized Aircraft Monitor**

You can :
- Move the Left and Right Throttle      (I,K & O,L)
- Start Engine 1 and 2              (A & Z)
- Kill Engine 1 and 2   (Q & S)
- Deploy and retract Landing gear   (G) (you can't retract Landing gear on ground)
- Add Fuel  (H)
- Show tips (T)
- Deploy Flaps and Spoilers (F & V)

To start using the engine 1 or 2 by moving the throttle you first need to turn them on one at the time.


### Checklist
Pre-flight checks
- Throttle - - - - - - - - - - - - - - - - - - - - Idle
- Fuel Quantity - - - - - - - - - - - - - - Checked
- No warning - - - - - - - - - - - - - - - Checked
- Gear Down - - - - - - - - - - - - - - - Checked
- Flaps - - - - - - - - - - - - - - - - - - - - - - - 0
- Spoilers  - - - - - - - - - - - - - - - - Retracted

Engine Start
- Throttle - - - - - - - - - - - - - - - - - - - - Idle
- Start Engine 1 - - - - - - - - - - - - - - Started
- Engine 1 N2 > 55 % - - - - - - - - - - Checked
- Engine 1 Stabilized - - - - - - - - - - Checked
- Start Engine 2 - - - - - - - - - - - - - - Started
- Engine 2 N2 > 55 % - - - - - - - - - - Checked
- Engine 2 Stabilized - - - - - - - - - - Checked
- Both Engines Running - - - - - - - - -Checked

Taxi
- Throttle Not Above 40 % - - - - - - - Checked
- Flaps - - - - - - - - - - - - - - - - - - - - - - - 1
- Spoilers  - - - - - - - - - - - - - - - - - - - Armed

Takeoff
- Throttle Full Power - - - - - - - - - - - - - - Set
- Engine 1 & 2 N1 > 98 % - - - - - - - - - - - Set
  
Climb
- Spoilers  - - - - - - - - - - - - - - - - - - - - - 0
- Flaps - - - - - - - - - - - - - - - - - - - - - - - 0
- Landing gear - - - - - - - - - - - - - Retracted
- Throttle - - - - - - - - - - - - - - - - - Reduced

Landing
- Landing gear - - - - - - - - - - - - - - Extended
- Flaps - - - - - - - - - - - - - - - - - - - - - - - - 4
- Spoilers - - - - - - - - - - - - - - - - - - - Armed

At Gate
- Engine 1 Kill switch - - - - - - - - - - - - - Set
- Engine 1 N1 at 0 % - - - - - - - - - - Checked
- Engine 2 Kill switch - - - - - - - - - - - - - Set
- Engine 2 N1 at 0 % - - - - - - - - - - Checked
- Flaps - - - - - - - - - - - - - - - - - - - - - - - - 0
- Spoilers - - - - - - - - - - - - - - - - - - - - - - 0

If GO-AROUND
- Engine 1 & 2 N1 > 98 % - - - - - - - - - - - Set
- Landing Gear - - - - - - - - - - - - - Retracted
- Once Stable - - - - - - - - - - Reduce throttle


### Tips

You can Drag the Right side of the window to see some details about each parts of the display




## Quick Start / Install

### With pip

You can download the project with:

```bash
pip install picross-python
```

and then launch it with:

```bash
sudo picross-python
```

### From source

The first way to use my project is to clone the repo and launch it with :

```bash
git clone https://github.com/C3A5M7/Picross-py.git
cd Picross-py
```

then install turtle and keyboard:

```bash
pip install turtle keyboard
```

then you can just launch the program with:

```bash
sudo python3 Picross-game-in-py.py
```

## AI use

- No AI was used in the project

## License

This project use the [MIT License](./LICENSE), and deserve credit if used in any kind

THIS PROJECT IS NOT AFFILIATED WITH AIRBUS
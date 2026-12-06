<p align="center">
    <img src="assets/logo.jpg" height="128px" />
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


## Features

The ECAM simulate the plane fuel comsumption, Eng 1 & 2 and some simple phase of flight like landing, Go-around and take-off

## How to use


### Controls

ECAM stand for **Electronic Centralized Aircraft Monitor**

You can :
- Move the Left and Right Throttle      (IK & OL)
- Start Engine 1 and 2              (A & Z)
- Kill Engine 1 and 2   (Q & S)
- Deploy and retract Landing gear   (G)
- add Fuel  (H)

To start using the engine 1 or 2 by moving the throttle you first need to turn them on one at the time.


(1) - The Block is what you need to place on precise coordinate to make the shape of the Picross and finish the Picross

(2) - Technically, the diamond is optional but basically the diamond can helps you figuring out where to place the remainings blocks

### Checklist
Pre-flight checks
- Throttle - - - - - - - - - - - - - - - - - - - - Idle
- Fuel Quantity - - - - - - - - - - - - - - Checked
- No warning - - - - - - - - - - - - - - - Checked
- Gear Down - - - - - - - - - - - - - - - Checked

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
- Not Implemented

Takeoff
- Engine 1 & 2 N1 > 98 % - - - - - - - - - - - Set

Landing
- 

At Gate
- Engine 1 Kill switch - - - - - - - - - - - - - Set
- Engine 1 N1 at 0 % - - - - - - - - - - - - - Checked
- Engine 2 Kill switch - - - - - - - - - - - - - Set
- Engine 2 N1 at 0 % - - - - - - - - - - - - - Checked



### Tips

if your grid is for example 10 by 10 and you need just to place 6 blocks , what you can do is count the number of block from each side, and then place block at the overlapping coordinate

6 | # # # # # # _ _ _ _ | from left to right 

6 | _ _ _ _ # # # # # # | from right to left

6 | + + + + X X + + + + | only the two at center are overlapping

X= blocks (overlapping ones)  
+= non-overlapping blocks   
#= counting block from each side.  
_= No blocks


Take your time you are not limited by time


## Features

- Teleport cursor when on the side to get to the other side
- Blocks and Diamonds
- Various Picross from 5x5 to 15x15
- Main menu
- Selection Menu after finishing a Picross

## Included Picross

<ol>
    <li>Castle from Picross S (5X5)</li>
    <li>Game Boy from Mario's Picross (15X15)</li>
    <li>Snail from Mario's Picross (10x10)</li>
    <li>Glove from Mario's Picross (10x10)</li>
    <li>Star from Mario's Picross (10x10)</li>
    <li>Spike from Mario's Picross (10x10)</li>
    <li>Burger from Mario's Picross (15X15)</li>
    <li>Phone from Mario's Picross (15X15)</li>
    <li>P like Picross made by myself (5X5)</li>
</ol>

## Quick Start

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

- As mention above AI was used to help me port picross into list because it would take a lot of time (i still made the plan of list but the value are from the AI and tested after to see if everything was correct)

- No other part of the code was made by or assisted by AI

- only 2,3,4,5,6,7,8 are ported by AI 1 and 9 are by me

## License

This project use the [MIT License](./LICENSE), and deserve credit if used in any kind
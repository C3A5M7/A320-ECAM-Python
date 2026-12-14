from turtle import *
import keyboard
from time import *
from math import *

N1T=Turtle()        #Turtle for N1
N1AT=Turtle()       #Turtle for N1 Arrow
TROT=Turtle()       #Turtle for Throttle ring
N2T=Turtle()        #Turtle for N2
EGTT=Turtle()       #Turtle for EGT
EGTAT=Turtle()      #Turtle for EGT Arrow
FFT=Turtle()        #Turtle for FF
FOBT=Turtle()       #Turtle for FOB
MEMOT=Turtle()      #Turtle for MEMO and Post and Pre and Warn
ENGRAT=Turtle()
FLAPT=Turtle()

#Turtle Setup
N1T.speed(0)
N1AT.speed(0)
TROT.speed(0)
N2T.speed(0)
EGTT.speed(0)
EGTAT.speed(0)
FFT.speed(0)
FOBT.speed(0)
MEMOT.speed(0)
ENGRAT.speed(0)
FLAPT.speed(0)

N1T.hideturtle()
N1AT.hideturtle()
TROT.hideturtle()
N2T.hideturtle()
EGTT.hideturtle()
EGTAT.hideturtle()
FFT.hideturtle()
FOBT.hideturtle()
MEMOT.hideturtle()
ENGRAT.hideturtle()
FLAPT.hideturtle()

#Color Used    

#Green - 'chartreuse'
#Light Blue - 'CadetBlue1'
#Mid Blue - 'MediumBlue'
#Dark Blue - 'MidnightBlue'
#White - 'White'
#Orange - 'DarkOrange'
#Red - 'firebrick1'

def start():        #set background
    bgcolor('MidnightBlue')
    color('chartreuse')



def Title_screen():  #Show the Titlescreen
    penup()
    goto(-750,250)
    setheading(-45)
    color('MediumBlue')
    tracer(0,0)
    for i in range (250):
        penup()
        goto(250-i*4,250)
        pendown()
        forward(1000)
    tracer(1,0)
    penup()

    color('MidnightBlue')

    goto(-200,150)
    pendown()
    begin_fill()
    goto(200,150)
    goto(200,-150)
    goto(-200,-150)
    goto(-200,150)
    end_fill()

    color('White')
    goto(200,150)
    goto(200,-150)
    goto(-200,-150)
    goto(-200,150)

    penup()

    goto(0,50)
    pendown()
    color('CadetBlue1')
    write("A320", align="center", font=("Courier", 30, "normal"))
    penup()

    goto(0,0)
    pendown()
    color('CadetBlue1')
    write("ECAM", align="center", font=("Courier", 30, "normal"))
    penup()

    goto(0,-50)
    pendown()
    color('CadetBlue1')
    write("IN PYTHON", align="center", font=("Courier", 25, "normal"))
    penup()

    goto(0,-100)
    pendown()
    color('DarkOrange')
    write("Made By", align="center", font=("Courier", 12, "normal"))
    penup()
    
    goto(0,-115)
    pendown()
    color('chartreuse')
    write("C3A5M7", align="center", font=("Courier", 12, "normal"))
    penup()

    goto(0,-140)
    pendown()
    color('chartreuse')
    write("Press Space to continue ", align="center", font=("Courier", 20, "normal"))
    penup()

    keyboard.wait('space')
    clear()
    setheading(0)
    

def default_screen(): #show the Ecam but freezed for the title screen
    color('White')
    penup()
    goto(-250,250)
    pendown()
    goto(250,250)
    goto(250,-250)
    goto(-250,-250)
    goto(-250,250)
    penup()

    goto(500,400)
    write("Hello from France", align="center", font=("Courier", 16, "normal"))

    goto(300,170)
    write("- N1 is the engine fan speed (the front blades)", align="left", font=("Courier", 16, "normal"))

    goto(300,80)
    write("- EGT is the Exhaust Gas Temperature from the end of the engine", align="left", font=("Courier", 16, "normal"))

    goto(300,0)
    write("- N2 is the speed of rotation of the high pressure spool in the engine ", align="left", font=("Courier", 16, "normal"))

    goto(300,-50)
    write("- FF is the Fuel Flow of each engine in Kg per Hours", align="left", font=("Courier", 16, "normal"))

    goto(300,-100)
    write("- FOB is Fuel On Board, it's the totality of the fuel in the plane ", align="left", font=("Courier", 16, "normal"))

    goto(300,-150)
    write("- Down after the FOB is the MEMO ", align="left", font=("Courier", 16, "normal"))

    goto(300,-200)
    write("- The MEMO show most important informations like engine Starting, Fuel Low ", align="left", font=("Courier", 16, "normal"))

    goto(300,230)
    write("- The Engine Rating show the actual percent of the engine mode", align="left", font=("Courier", 16, "normal"))

    goto(300,-80)
    write("- The Flaps and Spoilers indicator show the spoiler and flaps state", align="left", font=("Courier", 16, "normal"))


    goto(-250,-100)
    pendown()
    forward(500)
    penup()
    setheading(-90)
    goto(75,-100)
    pendown()
    forward(150)
    setheading(0)

    color('White')
    penup()
    goto(0,180)
    pendown()
    write("N1", align="center", font=("Courier", 16, "normal"))
    color('CadetBlue1')
    penup()
    goto(0,160)
    pendown()
    write("%", align="center", font=("Courier", 16, "normal"))

    color('White')
    penup()
    goto(0,100)
    pendown()
    write("EGT", align="center", font=("Courier", 16, "normal"))
    color('CadetBlue1')
    penup()
    goto(0,80)
    pendown()
    write("°C", align="center", font=("Courier", 16, "normal"))

    color('White')
    penup()
    goto(0,20)
    pendown()
    write("N2", align="center", font=("Courier", 16, "normal"))
    color('White')
    penup()
    goto(-30,10)
    pendown()
    write("/", align="center", font=("Courier", 16, "normal"))
    color('White')
    penup()
    goto(30,10)
    pendown()
    write("\\", align="center", font=("Courier", 16, "normal"))
    color('CadetBlue1')
    penup()
    goto(0,0)
    pendown()
    write("%", align="center", font=("Courier", 16, "normal"))

    color('White')
    penup()
    goto(0,-30)
    pendown()
    write("FF", align="center", font=("Courier", 16, "normal"))
    color('White')
    penup()
    goto(-30,-40)
    pendown()
    write("/", align="center", font=("Courier", 16, "normal"))
    color('White')
    penup()
    goto(30,-40)
    pendown()
    write("\\", align="center", font=("Courier", 16, "normal"))
    color('CadetBlue1')
    penup()
    goto(0,-50)
    pendown()
    write("KG/H", align="center", font=("Courier", 16, "normal"))
    penup()

    goto(190,-240)
    pendown()
    color('MediumBlue')
    write("Made By C3A5M7", align="center", font=("Courier", 12, "normal"))
    penup()




def N2_Left(N): #show N2 for Left Engine

    N2T.color('chartreuse')
    N2T.penup()
    N2T.goto(-100,15)
    N2T.pendown()
    N2T.write(N, align="left", font=("Courier", 16, "normal"))
    N2T.penup()




def N2_Right(N): #show N2 for Right Engine

    N2T.color('chartreuse')
    N2T.penup()
    N2T.goto(100,15)
    N2T.pendown()
    N2T.write(N, align="left", font=("Courier", 16, "normal"))
    N2T.penup()

def FuelFlow_Left(N): #show Fuel Flow for Left Engine

    FFT.color('chartreuse')
    FFT.penup()
    FFT.goto(-100,-40)
    FFT.pendown()
    FFT.write(N, align="center", font=("Courier", 16, "normal"))
    FFT.penup()


def FuelFlow_Right(N): #show Fuel Flow for Right Engine

    FFT.color('chartreuse')
    FFT.penup()
    FFT.goto(100,-40)
    FFT.pendown()
    FFT.write(N, align="center", font=("Courier", 16, "normal"))
    FFT.penup()

def FOB(N): #show the Fuel On Board

    FOBT.color('chartreuse')
    FOBT.penup()
    FOBT.goto(-190,-100)
    FOBT.pendown()
    FOBT.write(N, align="left", font=("Courier", 16, "normal"))
    FOBT.penup()
    FOBT.goto(-245,-100)
    FOBT.pendown()
    FOBT.color('white')
    FOBT.write("FOB :", align="left", font=("Courier", 16, "normal"))
    FOBT.penup()
    FOBT.goto(-130,-100)
    FOBT.pendown()
    FOBT.color('CadetBlue1')
    FOBT.write("KG", align="left", font=("Courier", 16, "normal"))

def Circular_Gauge(X,Y,Size): #show a classic circular gauge 

    N1T.color('White')
    N1T.penup()
    N1T.goto(X,Y)
    N1T.pendown()
    N1T.circle(Size)

    N1T.color('MidnightBlue')
    N1T.goto(X-Size/2,Y+Size)
    N1T.pendown()
    N1T.begin_fill()
    N1T.goto(X-Size/2,Y+Size)
    N1T.goto(X+Size,Y+Size)
    N1T.goto(X+Size,Y-Size/2)
    N1T.goto(X-Size/2,Y-Size/2)
    N1T.goto(X-Size/2,Y+Size)
    N1T.end_fill()
    N1T.color('White')
    N1T.penup()

def Circular_Gauge_text (X,Y,Size,N): #show text at the right bottom corner of the classic circular gauge 

    N1T.color('White')
    N1T.penup()
    N1T.goto(X-Size/3,Y+Size/2)
    N1T.pendown()
    N1T.goto(X+Size,Y+Size/2)
    N1T.goto(X+Size,Y)
    N1T.goto(X-Size/3,Y)
    N1T.goto(X-Size/3,Y+Size/2)
    N1T.color('chartreuse')
    N1T.penup()
    N1T.goto(X,Y)
    N1T.write(N, align="left", font=("Courier", 16, "normal"))

def EGT_Gauge(X,Y,Size,N): #Use circular gauge with rectangle at the bottom to make an half circle

    EGTT.color('White')
    EGTT.penup()
    EGTT.goto(X,Y)
    EGTT.pendown()
    EGTT.circle(Size)
    EGTT.penup()
    
    EGTT.color('MidnightBlue')
    EGTT.goto(X-Size,Y+Size)
    EGTT.pendown()
    EGTT.begin_fill()
    EGTT.goto(X-Size,Y+Size)
    EGTT.goto(X+Size,Y+Size)
    EGTT.goto(X+Size,Y-Size)
    EGTT.goto(X-Size,Y-Size)
    EGTT.goto(X-Size,Y+Size)
    EGTT.end_fill()
    EGTT.color ('white')
    EGTT.penup()
    EGTT.goto(X+Size/2,Y+Size)
    EGTT.pendown()
    EGTT.goto(X+Size/2,Y+Size)
    EGTT.goto(X+Size/2,Y+Size/2)
    EGTT.goto(X-Size/2,Y+Size/2)
    EGTT.goto(X-Size/2,Y+Size)
    EGTT.goto(X+Size/2,Y+Size)

    EGTT.color('chartreuse')
    EGTT.penup()
    EGTT.goto(X+Size/2,Y+Size/2)
    EGTT.write(N, align="right", font=("Courier", 16, "normal"))

def Arrow(X,Y,Size,Angle): #Angle 0 = 210 Angle 100 = 0     1 = + 2.1 deg               #show an green arrow at given position 

    N1AT.penup()
    N1AT.goto(X,Y)
    N1AT.color('chartreuse')
    N1AT.setheading(210-(Angle*2.1))
    N1AT.pendown()
    N1AT.forward(Size)
    N1AT.setheading(0)

def EGT_Arrow(X,Y,Size,Angle): #Angle 0 = 210 Angle 100 = 0     1 = + 2.1 deg   #show an green arrow for Exaust Gas Temperature
    if Angle > 13:
        EGTAT.penup()
        EGTAT.goto(X,Y)
        EGTAT.color('chartreuse')
        EGTAT.setheading(210-(Angle*2.1))
        EGTAT.penup()
        EGTAT.forward(2*Size/3)
        EGTAT.pendown()
        EGTAT.forward(Size/2)
        EGTAT.setheading(0)

def Throttle_ring(X,Y,Size,Angle): #Angle 0 = 210 Angle 100 = 0     1 = + 2.1 deg #show a small blue circle that show the current throttle position
    TROT.penup()
    TROT.goto(X,Y)
    TROT.color('CadetBlue1')
    TROT.setheading(210-(Angle*2.1))
    TROT.forward(Size)
    TROT.right(90)
    TROT.pendown()
    TROT.circle(4)
    TROT.setheading(0)
    TROT.penup()

def Warn (N,Text,Color):        #show a text in Warn
    MEMOT.color(Color)
    MEMOT.penup()
    MEMOT.goto(100,-110+(-N*15))
    MEMOT.pendown()
    MEMOT.write(Text, align="left", font=("Courier", 16, "normal"))

def POST_MEMO(N,Text,Color):        #show a text just after MEMO
    MEMOT.color(Color)
    MEMOT.penup()
    MEMOT.goto(-80,-110+(-N*15))
    MEMOT.pendown()
    MEMOT.write(Text, align="left", font=("Courier", 16, "normal"))

def PRE_MEMO(N,Text,Color):         #show a text just before MEMO
    MEMOT.color(Color)
    MEMOT.penup()
    MEMOT.goto(-240,-110+(-N*15))
    MEMOT.pendown()
    MEMOT.write(Text, align="left", font=("Courier", 16, "underline"))

def MEMO(N,Text,Color):         #show a text in MEMO
    MEMOT.color(Color)
    MEMOT.penup()
    MEMOT.goto(-200,-110+(-N*15))
    MEMOT.pendown()
    MEMOT.write(Text, align="left", font=("Courier", 16, "normal"))

def ENGINE_RATING(N,Text,Color,Color2):
    ENGRAT.color(Color)
    ENGRAT.penup()
    ENGRAT.goto(240,230)
    ENGRAT.pendown()
    ENGRAT.write(Text, align="right", font=("Courier", 16, "normal"))
    ENGRAT.penup()
    ENGRAT.goto(230,200)
    ENGRAT.color(Color2)
    ENGRAT.pendown()
    ENGRAT.write(N, align="right", font=("Courier", 16, "normal"))
    ENGRAT.color(Color)
    ENGRAT.penup()
    ENGRAT.goto(240,200)
    ENGRAT.pendown()
    ENGRAT.write('%', align="right", font=("Courier", 16, "normal"))
    ENGRAT.penup()


def Flaps_position(N,n):
    FLAPT.penup()   #Grey block at the center
    FLAPT.color('grey')
    FLAPT.goto(100,-60)
    FLAPT.setheading(0)
    FLAPT.pendown()
    FLAPT.forward(5)
    FLAPT.right(60)
    FLAPT.forward(7)
    FLAPT.right(120)
    FLAPT.forward(15)
    FLAPT.right(120)
    FLAPT.forward(7)
    FLAPT.right(60)
    FLAPT.forward(5)

    FLAPT.penup()   #Flaps Position number
    FLAPT.goto(114,-90)
    FLAPT.color('chartreuse')
    FLAPT.write(N, align="center", font=("Courier", 16, "normal"))

    if n ==1:
        FLAPT.penup()   #Spoilers Position number
        FLAPT.goto(72,-90)
        FLAPT.color('chartreuse')
        FLAPT.write('Armed', align="center", font=("Courier", 16, "normal"))
    else:
        FLAPT.penup()   
        FLAPT.goto(92,-90)
        FLAPT.color('chartreuse')
        FLAPT.write(n, align="center", font=("Courier", 16, "normal"))

    FLAPT.penup()  
    FLAPT.goto(103,-90)
    FLAPT.color('chartreuse')
    FLAPT.write("&", align="center", font=("Courier", 16, "normal"))


    FLAPT.penup()
    FLAPT.goto(100,-60)
    FLAPT.setheading(0)
    FLAPT.pendown()
    FLAPT.forward(5)
    FLAPT.right(10)
    FLAPT.color('chartreuse')
    FLAPT.pendown()
    if N == 0:
         FLAPT.forward(10)
    else:
        FLAPT.forward((N*20)+30)
    FLAPT.forward(10)
    FLAPT.right(70)
    FLAPT.forward(8)
    FLAPT.right(110)
    FLAPT.forward(10)
    FLAPT.right(30)
    FLAPT.forward(14)
    FLAPT.right(150)
    FLAPT.forward(10)

    for i in range (5):
        FLAPT.penup()
        FLAPT.goto(100,-60)
        FLAPT.setheading(0)
        FLAPT.forward(5)
        FLAPT.right(10)
        FLAPT.color('white')
        if i == 0:
            pass
        else:
            FLAPT.forward((i*20)+30)
            FLAPT.right(90)
            FLAPT.forward(2)
            FLAPT.right(-90)
            FLAPT.pendown()
            FLAPT.begin_fill()
            FLAPT.forward(8)
            FLAPT.right(70)
            FLAPT.forward(4)
            FLAPT.right(110)
            FLAPT.forward(6)
            FLAPT.right(30)
            FLAPT.forward(10)
            FLAPT.right(150)
            FLAPT.forward(8)
            FLAPT.end_fill()

    FLAPT.penup()
    FLAPT.goto(100,-60)
    FLAPT.setheading(180)
    FLAPT.pendown()
    FLAPT.forward(5)
    FLAPT.right(-10)
    FLAPT.color('chartreuse')
    FLAPT.pendown()
    if n == 0:
            FLAPT.forward(10)
    else:
        FLAPT.forward((n*20)+30)
    FLAPT.forward(10)
    FLAPT.right(-70)
    FLAPT.forward(8)
    FLAPT.right(-110)
    FLAPT.forward(10)
    FLAPT.right(-30)
    FLAPT.forward(14)
    FLAPT.right(-150)
    FLAPT.forward(10)

    for i in range (5):
        FLAPT.penup()
        FLAPT.goto(100,-60)
        FLAPT.setheading(180)
        FLAPT.forward(5)
        FLAPT.right(-10)
        FLAPT.color('white')
        if i == 0:
            pass
        else:
            FLAPT.forward((i*20)+30)
            FLAPT.right(-90)
            FLAPT.forward(2)
            FLAPT.right(90)
            FLAPT.pendown()
            FLAPT.begin_fill()
            FLAPT.forward(8)
            FLAPT.right(-70)
            FLAPT.forward(4)
            FLAPT.right(-110)
            FLAPT.forward(6)
            FLAPT.right(-30)
            FLAPT.forward(10)
            FLAPT.right(-150)
            FLAPT.forward(8)
            FLAPT.end_fill()



def Control():      #Main loop Stop by pressing ' m '
    exit = 0    #Start variables
    EL_State=0  #Engine Left state
    ER_State=0  #Engine Right state

    N1_L=0  #N1 left 
    N1_R=0  #N1 right 

    Throttle_L=20   #Throrrle left 
    Throttle_R=20   #Throttle right 

    EGT_L=15    #Egt Left
    EGT_R=15    #Egt Left

    N2_L=0  #N2 left 
    N2_R=0  #N2 right 

    FF_L=0  #Fuel flow Left
    FF_R=0  #Fuel flow Right

    FLAPS=0 #Flaps position from 0 to 4
    SPOILERS=0 #IRL the Spoilers go from 0% to 100ù but it's from position 0 to 4

    FOB_N=15000 #Fob Total
    MEMO_List=[]
    for i in range (20):
        MEMO_List.append([1,"a","chartreuse",-1])


    Tooltips = 1    #Tooltips switch 1=On 0=Off

    Take_off=0  #T.O. switch 1=On 0=Off
    landing=0   #Landing switch 1=On 0=Off
    GO_Around=0 #GO-Around switch 1=On 0=Off

    Gear_lever=1    #Gear switch 1=On 0=Off

    while exit == 0 :


   
        if keyboard.is_pressed('m'):
            exit = 1

        if keyboard.is_pressed('t') or Tooltips == 1:       #show the tooltips page at MEMO position
            MEMO_List[0]=[1,"Tool tips","chartreuse",1]
            MEMO_List[1]=[2,"ENG 1 START","chartreuse",2]
            MEMO_List[2]=[3,"ENG 2 START","chartreuse",2]
            MEMO_List[3]=[4,"ADD FUEL","chartreuse",2]
            MEMO_List[4]=[2,"   - A","CadetBlue1",3]
            MEMO_List[5]=[3,"   - Z","CadetBlue1",3]
            MEMO_List[6]=[4,"   - H","CadetBlue1",3]
            MEMO_List[7]=[5,"Thr left ","chartreuse",2]
            MEMO_List[8]=[6,"Thr right ","chartreuse",2]
            MEMO_List[9]=[5,"   - I & K","CadetBlue1",3]
            MEMO_List[10]=[6,"   - O & L","CadetBlue1",3]
            MEMO_List[11]=[8,"EXIT","chartreuse",2]
            MEMO_List[12]=[8,"   - M","CadetBlue1",3]
            MEMO_List[13]=[9,"CONTINUE","chartreuse",2]
            MEMO_List[14]=[9,"   - SPACE","CadetBlue1",3]
            MEMO_List[15]=[1,"   - T","CadetBlue1",3]
            MEMO_List[16]=[7,"   - F & V","CadetBlue1",3]
            MEMO_List[17]=[7,"Flaps & Splr","chartreuse",2]



            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])

            keyboard.wait('space')
            MEMO_List[0]=[1,"Tool tips","chartreuse",-1]
            MEMO_List[1]=[2,"ENG 1 START","chartreuse",-1]
            MEMO_List[2]=[3,"ENG 2 START","chartreuse",-1]
            MEMO_List[3]=[4,"ADD FUEL","chartreuse",-1]
            MEMO_List[4]=[2,"   - A","CadetBlue1",-1]
            MEMO_List[5]=[3,"   - Z","CadetBlue1",-1]
            MEMO_List[6]=[4,"   - H","CadetBlue1",-1]
            MEMO_List[7]=[5,"Thr left ","chartreuse",-1]
            MEMO_List[8]=[6,"Thr right ","chartreuse",-1]
            MEMO_List[9]=[5,"   - I","CadetBlue1",-1]
            MEMO_List[10]=[6,"   - O","CadetBlue1",-1]
            MEMO_List[11]=[8,"EXIT","chartreuse",-1]
            MEMO_List[12]=[8,"   - M","CadetBlue1",-1]
            MEMO_List[13]=[9,"CONTINUE","chartreuse",-1]
            MEMO_List[14]=[9,"   - SPACE","CadetBlue1",-1]
            MEMO_List[15]=[1,"   - Q","CadetBlue1",-1]
            MEMO_List[16]=[7,"   - F & V","CadetBlue1",-1]
            MEMO_List[17]=[7,"Flaps & Splr","chartreuse",-1]

            Tooltips = 0



        if keyboard.is_pressed('a'):        #Start Engine 1 and update EGT FF FOB N1 and N2
            if EL_State == 0 and FOB_N > 41 :
                for i in range (200):
                    tracer(0,0)
                    sleep(0.25-i/800)
                    N1_L+=0.1
                    N2_L+=0.3
                    EGT_L+=2
                    FF_L+=2
                    N1_L=round(N1_L,1)
                    N2_L=round(N2_L,1)
                    EGT_L=round(EGT_L,0)
                    FF_L=round(FF_L,0)
                    FOB_N-=(FF_L+FF_R)/216000
                    MEMO_List[1]=[2,"ENG 1 START","chartreuse",2]

                    MEMOT.clear()
                    for i in range (len(MEMO_List)):
                        update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])

                    update_FOB(trunc(FOB_N))
                    update_N1_Text(N1_L,N1_R)
                    update_N1_Arrow(N1_L,N1_R)
                    update_EGT(EGT_L,EGT_R)
                    update_EGT_Arrow(EGT_L,EGT_R)
                    update_N2(N2_L,N2_R)
                    update_FF(FF_L,FF_R)
                    tracer(1,0)
    
                EL_State = 1


        if keyboard.is_pressed('z'):    #Start Engine 2 and update EGT FF FOB N1 and N2
            if ER_State == 0 and FOB_N > 41 :
                for i in range (200):
                    tracer(0,0)
                    sleep(0.25-i/800)
                    N1_R+=0.1
                    N2_R+=0.3
                    EGT_R+=2
                    FF_R+=2
                    N1_R=round(N1_R,1)
                    N2_R=round(N2_R,1)
                    EGT_R=round(EGT_R,0)
                    FF_R=round(FF_R,0)
                    FOB_N-=(FF_L+FF_R)/216000
                    MEMO_List[2]=[3,"ENG 2 START","chartreuse",2]

                    MEMOT.clear()
                    for i in range (len(MEMO_List)):
                        update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
        
                    update_FOB(trunc(FOB_N))
                    update_N1_Text(N1_L,N1_R)
                    update_N1_Arrow(N1_L,N1_R)
                    update_EGT(EGT_L,EGT_R)
                    update_EGT_Arrow(EGT_L,EGT_R)
                    update_N2(N2_L,N2_R)
                    update_FF(FF_L,FF_R)
                    tracer(1,0)
    
                ER_State = 1

        if keyboard.is_pressed('i'):    #Add Left Throttle
            Throttle_L+=1
            tracer(0,0)
            update_Throttle(Throttle_L,Throttle_R)
            tracer(1,0)

        if keyboard.is_pressed('h'):  #Add FUEL
            FOB_N+=100
            tracer(0,0)
            update_FOB(trunc(FOB_N))
            tracer(1,0)

        if keyboard.is_pressed('k'): #Remove Left Throttle
            Throttle_L-=1
            tracer(0,0)
            update_Throttle(Throttle_L,Throttle_R)
            tracer(1,0)

        if keyboard.is_pressed('o'): #Add Right Throttle
            Throttle_R+=1
            tracer(0,0)
            update_Throttle(Throttle_L,Throttle_R)
            tracer(1,0)

        if keyboard.is_pressed('l'): #Remove Right Throttle
            Throttle_R-=1
            tracer(0,0)
            update_Throttle(Throttle_L,Throttle_R)
            tracer(1,0)
            
        if Throttle_L>N1_L:         #Update of N1 EGT N2 FF when the throttle is higher
            if EL_State == 1 :
                tracer(0,0)
                N1_L+=0.1
                EGT_L+=1
                N2_L+=0.05
                FF_L+=3
                N1_L=round(N1_L,1)
                N2_L=round(N2_L,2)
                EGT_L=round(EGT_L,0)
                FF_L=round(FF_L,0)
                update_N1_Text(N1_L,N1_R)
                update_N1_Arrow(N1_L,N1_R)
                update_EGT(EGT_L,EGT_R)
                update_EGT_Arrow(EGT_L,EGT_R)
                update_N2(N2_L,N2_R)
                update_FF(FF_L,FF_R)
                tracer(1,0)


        if Throttle_L<N1_L: #Update of N1 EGT N2 FF when the throttle is Lower
            if EL_State == 1 :
                tracer(0,0)
                N1_L-=0.1
                EGT_L-=1
                N2_L-=0.05
                FF_L-=3
                N1_L=round(N1_L,1)
                N2_L=round(N2_L,2)
                EGT_L=round(EGT_L,0)
                FF_L=round(FF_L,0)
                update_N1_Text(N1_L,N1_R)
                update_N1_Arrow(N1_L,N1_R)
                update_EGT(EGT_L,EGT_R)
                update_EGT_Arrow(EGT_L,EGT_R)
                update_N2(N2_L,N2_R)
                update_FF(FF_L,FF_R)
                tracer(1,0)


        if Throttle_R>N1_R: #Update of N1 EGT N2 FF when the throttle is higher
            if ER_State == 1 :
                tracer(0,0)
                N1_R+=0.1
                EGT_R+=1
                N2_R+=0.05
                FF_R+=3
                N1_R=round(N1_R,1)
                N2_R=round(N2_R,2)
                EGT_R=round(EGT_R,0)
                FF_R=round(FF_R,0)
                update_N1_Text(N1_L,N1_R)
                update_N1_Arrow(N1_L,N1_R)
                update_EGT(EGT_L,EGT_R)
                update_EGT_Arrow(EGT_L,EGT_R)
                update_N2(N2_L,N2_R)
                update_FF(FF_L,FF_R)
                tracer(1,0)


        if Throttle_R<N1_R: #Update of N1 EGT N2 FF when the throttle is Lower
            if ER_State == 1 :
                tracer(0,0)
                N1_R-=0.1
                EGT_R-=1
                N2_R-=0.05
                FF_R-=3
                N1_R=round(N1_R,1)
                N2_R=round(N2_R,2)
                EGT_R=round(EGT_R,0)
                FF_R=round(FF_R,0)
                update_N1_Text(N1_L,N1_R)
                update_N1_Arrow(N1_L,N1_R)
                update_EGT(EGT_L,EGT_R)
                update_EGT_Arrow(EGT_L,EGT_R)
                update_N2(N2_L,N2_R)
                update_FF(FF_L,FF_R)
                tracer(1,0)
        
        if Throttle_L<20:   #Lock throttle above 20 %
            tracer(0,0)
            Throttle_L=20
            update_Throttle(Throttle_L,Throttle_R)
            tracer(1,0)

        elif Throttle_L>99: #Lock throttle Below 99 %
            tracer(0,0)
            Throttle_L=99
            update_Throttle(Throttle_L,Throttle_R)
            tracer(1,0)

        if Throttle_R<20:   #Lock throttle above 20 %
            tracer(0,0)
            Throttle_R=20
            update_Throttle(Throttle_L,Throttle_R)
            tracer(1,0)

        elif Throttle_R>99: #Lock throttle Below 99 %
            tracer(0,0)
            Throttle_R=99
            update_Throttle(Throttle_L,Throttle_R)
            tracer(1,0)

        if FF_L > 1 or FF_R > 1:        #Update Fuel Flow
            tracer(0,0)
            FOB_N-=(FF_L+FF_R)/216000
            update_FOB(trunc(FOB_N))
            tracer(1,0)


        if Throttle_R == 99 and Throttle_L == 99 and EL_State == 1 and ER_State == 1 and landing == 0 and Gear_lever == 1 : 
            Take_off = 1
            GO_Around = 0
            landing = 0

        if Throttle_R == 99 and Throttle_L == 99 and EL_State == 1 and ER_State == 1 and landing == 0 and Gear_lever == 1 :
            GO_Around = 1
            Take_off = 1
            landing = 0

        if GO_Around == 1:
            MEMO_List[1]=[2,"GO AROUND","firebrick1",1]
            tracer(0,0)
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)

            
            

        if Take_off == 1:
            MEMO_List[1]=[2,"T.O Inhibit","CadetBlue1",1]
            tracer(0,0)
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)


        if landing == 1:
            MEMO_List[1]=[2,"Land Inhibit","CadetBlue1",1]
            tracer(0,0)
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)


        if keyboard.is_pressed('g') and ( EL_State==1 or ER_State==1 ) and Gear_lever == 0:   
            Gear_lever = 1

            landing = 1
            Take_off = 0
            GO_Around = 0

        if keyboard.is_pressed('g') and ( EL_State==1 or ER_State==1 ) and Gear_lever == 1:
            Gear_lever = 0

            landing = 0
            Take_off = 0
            GO_Around = 0

        if Gear_lever == 1 :
            tracer(0,0)
            MEMO_List[8]=[6,"Gear DOWN","chartreuse",2]
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)
        else:
            tracer(0,0)
            MEMO_List[8]=[6,"Gear DOWN","chartreuse",2]
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)

        

        if EL_State==1:         #Shutdown Engine 1
            if keyboard.is_pressed('q'):
                    
                tracer(0,0)
                Throttle_L=20
                update_Throttle(Throttle_L,Throttle_R)
                MEMO_List[1]=[2,"ENG 1 Shutdown","firebrick1",2]
                MEMOT.clear()
                for i in range (len(MEMO_List)):
                    update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
                tracer(1,0)
    
                while Throttle_L<N1_L :
                    tracer(0,0)
                    N1_L-=0.1
                    EGT_L-=1
                    N2_L-=0.05
                    FF_L-=3
                    N1_L=round(N1_L,1)
                    N2_L=round(N2_L,2)
                    EGT_L=round(EGT_L,0)
                    FF_L=round(FF_L,0)
                    update_N1_Text(N1_L,N1_R)
                    update_N1_Arrow(N1_L,N1_R)
                    update_EGT(EGT_L,EGT_R)
                    update_EGT_Arrow(EGT_L,EGT_R)
                    update_N2(N2_L,N2_R)
                    update_FF(FF_L,FF_R)
                    tracer(1,0)
    
    
    
                for i in range (200):
                    tracer(0,0)
                    sleep(0.01+i/32000)
                    N1_L-=0.1
                    N2_L-=0.3
                    EGT_L-=2
                    FF_L-=2
                    N1_L=round(N1_L,1)
                    N2_L=round(N2_L,1)
                    EGT_L=round(EGT_L,0)
                    FF_L=round(FF_L,0)
    
                    update_N1_Text(N1_L,N1_R)
                    update_N1_Arrow(N1_L,N1_R)
                    update_EGT(EGT_L,EGT_R)
                    update_EGT_Arrow(EGT_L,EGT_R)
                    update_N2(N2_L,N2_R)
                    update_FF(FF_L,FF_R)
                    tracer(1,0)
                EL_State=0
                tracer(1,0)




        if FOB_N < 40 and EL_State==1:  #Engine 1 fail if ON and Fob is below 40
            tracer(0,0)
            Throttle_L=20
            update_Throttle(Throttle_L,Throttle_R)
            MEMO_List[1]=[2,"ENG 1 FAIL","firebrick1",2]
            tracer(1,0)

            while Throttle_L<N1_L :
                tracer(0,0)
                N1_L-=0.1
                EGT_L-=1
                N2_L-=0.05
                FF_L-=3
                N1_L=round(N1_L,1)
                N2_L=round(N2_L,2)
                EGT_L=round(EGT_L,0)
                FF_L=round(FF_L,0)
                update_N1_Text(N1_L,N1_R)
                update_N1_Arrow(N1_L,N1_R)
                update_EGT(EGT_L,EGT_R)
                update_EGT_Arrow(EGT_L,EGT_R)
                update_N2(N2_L,N2_R)
                update_FF(FF_L,FF_R)
                tracer(1,0)



            for i in range (200):
                tracer(0,0)
                sleep(0.01+i/32000)
                N1_L-=0.1
                N2_L-=0.3
                EGT_L-=2
                FF_L-=2
                N1_L=round(N1_L,1)
                N2_L=round(N2_L,1)
                EGT_L=round(EGT_L,0)
                FF_L=round(FF_L,0)

                update_N1_Text(N1_L,N1_R)
                update_N1_Arrow(N1_L,N1_R)
                update_EGT(EGT_L,EGT_R)
                update_EGT_Arrow(EGT_L,EGT_R)
                update_N2(N2_L,N2_R)
                update_FF(FF_L,FF_R)
                tracer(1,0)
            EL_State=0
            tracer(1,0)

        if FOB_N < 40 and EL_State==0 and ER_State==0 : # If both engine are Off and FOB is below 40 show Land ASAP message on MEMO
            tracer(0,0)
            MEMO_List[3]=[1,"LAND ASAP","firebrick1",3]
            tracer(1,0)

        else :
            tracer(0,0)
            MEMO_List[1]=[1,"LAND ASAP","firebrick1",-1]
            MEMO_List[2]=[1,"LAND ASAP","firebrick1",-1]
            MEMO_List[3]=[1,"LAND ASAP","firebrick1",-1]
            tracer(1,0)

        if FOB_N < 1500 :
            tracer(0,0)
            MEMO_List[0]=[1,"FUEL LOW","DarkOrange",2]
            tracer(1,0)
        else :
            tracer(0,0)
            MEMO_List[0]=[1,"FUEL LOW","DarkOrange",-1]
            tracer(1,0)


        if len(MEMO_List) != 0:
            tracer(0,0)
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)


        if (Throttle_R < 60 and Throttle_L < 60):
            tracer(0,0)
            update_ENG_RATING('CLB',60)
            tracer(1,0)
        elif (Throttle_R > 61 and Throttle_R < 80 and Throttle_L > 61 and Throttle_L < 80):
            tracer(0,0)
            update_ENG_RATING('FLEX/MCT',80)
            tracer(1,0)
        elif (Throttle_R > 81 and Throttle_L > 81):
            tracer(0,0)
            update_ENG_RATING('TOGA',99)
            tracer(1,0)
        else:
            tracer(0,0)
            update_ENG_RATING('Asym Thrust','N/A')
            tracer(1,0)








        if (Throttle_R == 60 and Throttle_L == 60):
            tracer(0,0)
            MEMO_List[10]=[3,"CLB","chartreuse",2]
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)
        elif (Throttle_R == 80 and Throttle_L == 80):
            tracer(0,0)
            MEMO_List[10]=[3,"FLEX/MCT","chartreuse",2]
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)
        elif  (Throttle_R >95 and Throttle_L > 95):
            tracer(0,0)
            MEMO_List[10]=[3,"TOGA","chartreuse",2]
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)
        else :
            tracer(0,0)
            MEMO_List[10]=[3,"TOGA","chartreuse",-1]
            MEMOT.clear()
            for i in range (len(MEMO_List)):
                update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
            tracer(1,0)


        if ER_State==1:         #Shutdown Engine 2
            if keyboard.is_pressed('s'):
                    tracer(0,0)
                    Throttle_R=20
                    update_Throttle(Throttle_L,Throttle_R)
                    MEMO_List[2]=[3,"ENG 2 Shutdown","firebrick1",2]
                    MEMOT.clear()
                    for i in range (len(MEMO_List)):
                        update_MEMO(MEMO_List[i][0],MEMO_List[i][1],MEMO_List[i][2],MEMO_List[i][3])
                    tracer(1,0)
        
                    while Throttle_R<N1_R :
                        tracer(0,0)
                        N1_R-=0.1
                        EGT_R-=1
                        N2_R-=0.05
                        FF_R-=3
                        N1_R=round(N1_R,1)
                        N2_R=round(N2_R,2)
                        EGT_R=round(EGT_R,0)
                        FF_R=round(FF_R,0)
                        update_N1_Text(N1_L,N1_R)
                        update_N1_Arrow(N1_L,N1_R)
                        update_EGT(EGT_L,EGT_R)
                        update_EGT_Arrow(EGT_L,EGT_R)
                        update_N2(N2_L,N2_R)
                        update_FF(FF_L,FF_R)
                        tracer(1,0)
        
        
        
                    for i in range (200):
                        tracer(0,0)
                        sleep(0.01+i/32000)
                        N1_R-=0.1
                        N2_R-=0.3
                        EGT_R-=2
                        FF_R-=2
                        N1_R=round(N1_R,1)
                        N2_R=round(N2_R,1)
                        EGT_R=round(EGT_R,0)
                        FF_R=round(FF_R,0)
        
                        update_N1_Text(N1_L,N1_R)
                        update_N1_Arrow(N1_L,N1_R)
                        update_EGT(EGT_L,EGT_R)
                        update_EGT_Arrow(EGT_L,EGT_R)
                        update_N2(N2_L,N2_R)
                        update_FF(FF_L,FF_R)
                        tracer(1,0)
                    ER_State=0
                    tracer(1,0)




        if FOB_N < 40 and ER_State==1:  #Engine 2 fail if ON and Fob is below 40
            tracer(0,0)
            Throttle_R=20
            update_Throttle(Throttle_L,Throttle_R)
            MEMO_List[2]=[3,"ENG 2 FAIL","firebrick1",2]
            tracer(1,0)

            while Throttle_R<N1_R :
                tracer(0,0)
                N1_R-=0.1
                EGT_R-=1
                N2_R-=0.05
                FF_R-=3
                N1_R=round(N1_R,1)
                N2_R=round(N2_R,2)
                EGT_R=round(EGT_R,0)
                FF_R=round(FF_R,0)
                update_N1_Text(N1_L,N1_R)
                update_N1_Arrow(N1_L,N1_R)
                update_EGT(EGT_L,EGT_R)
                update_EGT_Arrow(EGT_L,EGT_R)
                update_N2(N2_L,N2_R)
                update_FF(FF_L,FF_R)
                tracer(1,0)



            for i in range (200):
                tracer(0,0)
                sleep(0.01+i/32000)
                N1_R-=0.1
                N2_R-=0.3
                EGT_R-=2
                FF_R-=2
                N1_R=round(N1_R,1)
                N2_R=round(N2_R,1)
                EGT_R=round(EGT_R,0)
                FF_R=round(FF_R,0)

                update_N1_Text(N1_L,N1_R)
                update_N1_Arrow(N1_L,N1_R)
                update_EGT(EGT_L,EGT_R)
                update_EGT_Arrow(EGT_L,EGT_R)
                update_N2(N2_L,N2_R)
                update_FF(FF_L,FF_R)
                tracer(1,0)
            ER_State=0
            tracer(1,0)



        if keyboard.is_pressed('f'):
            tracer(0,0)
            FLAPS += 1
            if FLAPS >4:
                FLAPS = 0
            update_FLAPS(FLAPS,SPOILERS)
            tracer(1,0)

        if keyboard.is_pressed('v'):
            tracer(0,0)
            SPOILERS += 1
            if SPOILERS >4:
                SPOILERS = 0
            update_FLAPS(FLAPS,SPOILERS)
            tracer(1,0)


            

def update_N1_Text(N1_L,N1_R,): #Update the N1 text
    N1T.clear()

    Circular_Gauge(-100,140,40)
    Circular_Gauge_text(-100,140,40,N1_L)

    Circular_Gauge(100,140,40)
    Circular_Gauge_text(100,140,40,N1_R)


def update_N1_Arrow(N1_L,N1_R): #Update the N1 arrow
    N1AT.clear()
    Arrow(-100,180,40,N1_L) 
    Arrow(100,180,40,N1_R)
                    

def update_Throttle(Throttle_L,Throttle_R): #Update the throttle ring
    TROT.clear()
    Throttle_ring(-100,180,40,Throttle_L)
    Throttle_ring(100,180,40,Throttle_R)  


def update_EGT(EGT_L,EGT_R):    #Update the EGT text
    EGTT.clear()
    EGT_Gauge(-100,40,40,EGT_L)     # size to fit size from gauge and y= y_gauge + size_gauge
    EGT_Gauge(100,40,40,EGT_R)

def update_ENG_RATING(ENG_MODE,N):
    ENGRAT.clear()
    ENGINE_RATING(N,ENG_MODE,'CadetBlue1','chartreuse')



def update_EGT_Arrow(EGT_L,EGT_R):  #Update the EGT arrow
    EGTAT.clear()
    EGT_Arrow(-100,80,40,EGT_L/15)           #max EGT is 1500 so /15 = 100
    EGT_Arrow(100,80,40,EGT_R/15)


def update_FOB(FOB_N):  #Update the FOB text
    FOBT.clear()
    FOB(FOB_N)          

def update_FF(FF_L,FF_R): #Update the FF text
    FFT.clear()
    FuelFlow_Left(FF_L)
    FuelFlow_Right(FF_R)          

def update_N2(N2_L,N2_R):   #Update the N2 text
    N2T.clear()
    N2_Left(N2_L)
    N2_Right(N2_R)         

def update_MEMO(Indx,Text,Color,choice):       #Update the Memo
    if choice == -1:
        pass
    elif choice == 1:
        PRE_MEMO(Indx,Text,Color)
    elif choice == 2:
        MEMO(Indx,Text,Color)
    elif choice == 3:
        POST_MEMO(Indx,Text,Color)     

def update_FLAPS(N,n):
    FLAPT.clear()
    Flaps_position(N,n)


def main():
    screen = Screen()
    screen.setup(width=500, height=500)
    speed(0)
    tracer(0,0)
    start()

    Circular_Gauge(-100,140,40)
    Arrow(-100,180,40,0)                # size to fit size from gauge and y= y_gauge + size_gauge
    Throttle_ring(-100,180,40,20)  

    Circular_Gauge(100,140,40)
    Arrow(100,180,40,0)
    Throttle_ring(100,180,40,20)

    EGT_Gauge(100,40,40,15)
    EGT_Arrow(100,80,40,15)
    EGT_Gauge(-100,40,40,15)
    EGT_Arrow(-100,80,40,15)

    default_screen()
    FOB(15000)
    FuelFlow_Left(0)
    FuelFlow_Right(0)

    N2_Left(0)
    N2_Right(0)
    hideturtle()

    tracer(1,0)
    Title_screen()

    clear()

    tracer(0,0)
    start()

    Circular_Gauge(-100,140,40)
    Arrow(-100,180,40,0)                # size to fit size from gauge and y= y_gauge + size_gauge
    Throttle_ring(-100,180,40,20)  

    Circular_Gauge(100,140,40)
    Arrow(100,180,40,0)
    Throttle_ring(100,180,40,20)

    EGT_Gauge(100,40,40,0)
    EGT_Arrow(100,80,40,0)
    EGT_Gauge(-100,40,40,0)
    EGT_Arrow(-100,80,40,0)

    default_screen()
    FOB(15000)
    FuelFlow_Left(0)
    FuelFlow_Right(0)

    ENGINE_RATING(60,'CLB','CadetBlue1','chartreuse')
    Flaps_position(0,0)
    N2_Left(0)
    N2_Right(0)
    hideturtle()
    tracer(1,0)
    Control()


if __name__ == "__main__":
    main()
from turtle import *
import keyboard
from time import *


#Color Used    
#Green - 'chartreuse'
#Light Blue - 'CadetBlue1'
#Dark Blue - 'MidnightBlue'
#White - 'White'
#Orange - 'DarkOrange'

def start():
    bgcolor('MidnightBlue')
    color('chartreuse')
    

def default_screen():
    color('White')
    penup()
    goto(-300,-100)
    pendown()
    forward(600)
    penup()
    setheading(-90)
    goto(75,-100)
    pendown()
    forward(200)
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
    write("%", align="center", font=("Courier", 16, "normal"))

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



def N2_Left(N):
    color('chartreuse')
    penup()
    goto(-100,15)
    pendown()
    write(N, align="center", font=("Courier", 16, "normal"))
    penup()



def N2_Right(N):
    color('chartreuse')
    penup()
    goto(100,15)
    pendown()
    write(N, align="center", font=("Courier", 16, "normal"))
    penup()








def FuelFlow_Left(N):
    color('chartreuse')
    penup()
    goto(-100,-40)
    pendown()
    write(N, align="center", font=("Courier", 16, "normal"))
    penup()

def FuelFlow_Right(N):
    color('chartreuse')
    penup()
    goto(100,-40)
    pendown()
    write(N, align="center", font=("Courier", 16, "normal"))
    penup()






def FOB(N):
    color('chartreuse')
    penup()
    goto(-190,-100)
    pendown()
    write(N, align="left", font=("Courier", 16, "normal"))
    penup()
    goto(-245,-100)
    pendown()
    color('white')
    write("FOB :", align="left", font=("Courier", 16, "normal"))
    penup()
    goto(-130,-100)
    pendown()
    color('CadetBlue1')
    write("KG", align="left", font=("Courier", 16, "normal"))





def Circular_Gauge(X,Y,Size,N):
    color('White')
    penup()
    goto(X,Y)
    pendown()
    circle(Size)

    color('MidnightBlue')
    goto(X-Size/2,Y+Size)
    pendown()
    begin_fill()
    goto(X-Size/2,Y+Size)
    goto(X+Size,Y+Size)
    goto(X+Size,Y-Size/2)
    goto(X-Size/2,Y-Size/2)
    goto(X-Size/2,Y+Size)
    end_fill()
    color('White')
    penup()
    goto(X-Size/3,Y+Size/2)
    pendown()
    goto(X+Size,Y+Size/2)
    goto(X+Size,Y)
    goto(X-Size/3,Y)
    goto(X-Size/3,Y+Size/2)
    color('chartreuse')
    penup()
    goto(X,Y)
    write(N, align="left", font=("Courier", 16, "normal"))



def EGT_Gauge(X,Y,Size,N):
    color('White')
    penup()
    goto(X,Y)
    pendown()
    circle(Size)
    penup()
    
    color('MidnightBlue')
    goto(X-Size,Y+Size)
    pendown()
    begin_fill()
    goto(X-Size,Y+Size)
    goto(X+Size,Y+Size)
    goto(X+Size,Y-Size)
    goto(X-Size,Y-Size)
    goto(X-Size,Y+Size)
    end_fill()
    color ('white')
    penup()
    goto(X+Size/2,Y+Size)
    pendown()
    goto(X+Size/2,Y+Size)
    goto(X+Size/2,Y+Size/2)
    goto(X-Size/2,Y+Size/2)
    goto(X-Size/2,Y+Size)
    goto(X+Size/2,Y+Size)

    color('chartreuse')
    penup()
    goto(X+Size/2,Y+Size/2)
    write(N, align="right", font=("Courier", 16, "normal"))






def Arrow(X,Y,Size,Angle): #Angle 0 = 210 Angle 100 = 0     1 = + 2.1 deg
    penup()
    goto(X,Y)
    color('chartreuse')
    setheading(210-(Angle*2.1))
    pendown()
    forward(Size)
    setheading(0)

def EGT_Arrow(X,Y,Size,Angle): #Angle 0 = 210 Angle 100 = 0     1 = + 2.1 deg
    penup()
    goto(X,Y)
    color('chartreuse')
    setheading(210-(Angle*2.1))
    penup()
    forward(2*Size/3)
    pendown()
    forward(Size/2)
    setheading(0)



def Throttle_ring(X,Y,Size,Angle): #Angle 0 = 210 Angle 100 = 0     1 = + 2.1 deg
    penup()
    goto(X,Y)
    color('CadetBlue1')
    setheading(210-(Angle*2.1))
    forward(Size)
    right(90)
    pendown()
    circle(4)
    setheading(0)
    penup()



def Warn (N,Text,Color):
    color(Color)
    penup()
    goto(100,-110+(-N*15))
    pendown()
    write(Text, align="left", font=("Courier", 16, "normal"))


def POST_MEMO(N,Text,Color):
    color(Color)
    penup()
    goto(-80,-110+(-N*15))
    pendown()
    write(Text, align="left", font=("Courier", 16, "normal"))


def PRE_MEMO(N,Text,Color):
    color(Color)
    penup()
    goto(-240,-110+(-N*15))
    pendown()
    write(Text, align="left", font=("Courier", 16, "underline"))

def MEMO(N,Text,Color):
    color(Color)
    penup()
    goto(-200,-110+(-N*15))
    pendown()
    write(Text, align="left", font=("Courier", 16, "normal"))


def Start_Engine(N1,N2,EGT,E_State):
    

    return N1,N2,EGT,E_State





def Control():
    exit = 0
    EL_State=0
    ER_State=0

    N1_L=0
    N1_R=0

    Throttle_L=20
    Throttle_R=20

    EGT_L=0
    EGT_R=0

    N2_L=0
    N2_R=0

    FF_L=0
    FF_R=0

    FOB_N=0

    Pre_memo_text=''
    Pre_memo_Index=1

    Memo_text=''
    Memo_Index=1

    Post_memo_text=''
    Post_memo_Index=1


    Warn_text=''
    Warn_Index=1

    while exit == 0 :
        if keyboard.is_pressed('m'):
            exit = 1



        if keyboard.is_pressed('a'):
            if EL_State == 0 :
                for i in range (200):
                    sleep(0.5-i/400)
                    N1_L+=0.1
                    N2_L+=0.3
                    EGT_L+=2
                    N1_L=round(N1_L,1)
                    N2_L=round(N2_L,1)
                    EGT_L=round(EGT_L,0)

                    ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)
                    
                EL_State = 1


        if keyboard.is_pressed('z'):
                    if ER_State == 0 :
                        for i in range (200):
                            sleep(0.5-i/400)
                            N1_R+=0.1
                            N2_R+=0.3
                            EGT_R+=2
                            N1_R=round(N1_R,1)
                            N2_R=round(N2_R,1)
                            EGT_R=round(EGT_R,0)
        
                            ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)
                            
                        ER_State = 1

        if keyboard.is_pressed('i'):
            Throttle_L+=1
            ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)

        if keyboard.is_pressed('k'):
                    Throttle_L-=1
                    ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)

        if keyboard.is_pressed('o'):
            Throttle_R+=1
            ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)

        if keyboard.is_pressed('l'):
                    Throttle_R-=1
                    ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)
            
        if Throttle_L>N1_L:
            if EL_State == 1 :
                N1_L+=0.1
                EGT_L+=2
                N2_L+=0.3
                N1_L=round(N1_L,1)
                N2_L=round(N2_L,1)
                EGT_L=round(EGT_L,0)
                ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)

        if Throttle_L<N1_L:
            if EL_State == 1 :
                N1_L-=0.1
                EGT_L-=2
                N2_L-=0.3
                N1_L=round(N1_L,1)
                N2_L=round(N2_L,1)
                EGT_L=round(EGT_L,0)
                ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)

        if Throttle_R>N1_R:
            if ER_State == 1 :
                N1_R+=0.1
                EGT_R+=2
                N2_R+=0.3
                N1_R=round(N1_R,1)
                N2_R=round(N2_R,1)
                EGT_R=round(EGT_R,0)
                ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)

        if Throttle_R<N1_R:
            if ER_State == 1 :
                N1_R-=0.1
                EGT_R-=2
                N2_R-=0.3
                N1_R=round(N1_R,1)
                N2_R=round(N2_R,1)
                EGT_R=round(EGT_R,0)
                ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R)




             
             
            
            
                

        






def ECAM(N1_L,Throttle_L,N1_R,Throttle_R,EGT_L,EGT_R,FOB_N,FF_L,FF_R,N2_L,N2_R):

    clear()
    speed(0)
    tracer(0,0)
    start()

    Circular_Gauge(-100,140,40,N1_L)
    Arrow(-100,180,40,N1_L)                # size to fit size from gauge and y= y_gauge + size_gauge
    Throttle_ring(-100,180,40,Throttle_L)  

    Circular_Gauge(100,140,40,N1_R)
    Arrow(100,180,40,N1_R)
    Throttle_ring(100,180,40,Throttle_R)

    EGT_Gauge(-100,40,40,EGT_L)
    EGT_Arrow(-100,80,40,EGT_L/15)       #max EGT is 1500 so /15 = 100

    EGT_Gauge(100,40,40,EGT_R)
    EGT_Arrow(100,80,40,EGT_R/15)




    default_screen()

    FOB(FOB_N)

    FuelFlow_Left(FF_L)
    FuelFlow_Right(FF_R)

    PRE_MEMO(1,"T.O",'chartreuse')
    MEMO(1,"FLAPS",'chartreuse')
    MEMO(2,"T.O CONFIG",'chartreuse')
    POST_MEMO(2,"CHECK",'CadetBlue1')

    N2_Left(N2_L)
    N2_Right(N2_R)

    hideturtle()
    tracer(1,0)
















screen = Screen()
screen.setup(width=500, height=500)
speed(0)
tracer(0,0)
start()

Circular_Gauge(-100,140,40,50.0)
Arrow(-100,180,40,50)                # size to fit size from gauge and y= y_gauge + size_gauge
Throttle_ring(-100,180,40,50)  

Circular_Gauge(100,140,40,12.6)
Arrow(100,180,40,10)
Throttle_ring(100,180,40,10)

EGT_Gauge(100,40,40,450)
EGT_Arrow(100,80,40,33)
EGT_Gauge(-100,40,40,590)
EGT_Arrow(-100,80,40,45)




default_screen()
FOB(35000)
FuelFlow_Left(1200)
FuelFlow_Right(1260)
PRE_MEMO(1,"T.O",'chartreuse')
MEMO(1,"FLAPS",'chartreuse')
MEMO(2,"T.O CONFIG",'chartreuse')
POST_MEMO(2,"CHECK",'CadetBlue1')

Warn(1,"PARK BRK",'DarkOrange')

N2_Left(85.6)
N2_Right(89.2)
hideturtle()
Control()
tracer(1,0)
sleep(10)





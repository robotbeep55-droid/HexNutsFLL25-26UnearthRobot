from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
#defines the variables




#defining motor ports
hub = PrimeHub()
#print(hub.system.info['name'])
left_motor = Motor(Port.C, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.B)
right_top = Motor(Port.D)
left_top = Motor(Port.A)
dB = DriveBase(left_motor,right_motor, wheel_diameter=54, axle_track=80)
dB.use_gyro(False)
hub.imu.reset_heading(0)
dB.settings(200,550,50,150)
#      maxspeed, stspeed, accel, turn rate  




def calibrate_arm_left():
    left_top.run_until_stalled(-700,then=Stop.COAST,duty_limit=35)
    # turn arm back up N degrees
    left_top.run_angle(700,360)
    return




def calibrate_arm_right():
    right_top.run_until_stalled(700,then=Stop.COAST,duty_limit=35)
    return




def arm_top_left():
  left_top.run_until_stalled(700,then=Stop.COAST,duty_limit=35)




















#mission 12 10




#move to #12 Bens
#red base
#mission 12 and it is 30 points
#arm needs to be high
#line up atdistance sensor at small black line between big black line
#use ship arm
#face west
#booger
# line up second black line closest to the out side
def m3():
  #arm_top_left() # calibrate arm
  dB.straight(767)#line 26,27 and 28 alignment
  dB.turn(45) # ^ ^ ^
  dB.straight(90)# ^ ^ ^
  dB.turn(90)#The robot turned 90° and then lowered the arm then turned -45° because if it just turned 45° it would hit the support structure and we wouldn't get 10 points
  left_top.run_angle(-700,360)#lower arm
  dB.turn(-20)#turns to face mission 3
  dB.straight(140)#goes to mission
  dB.turn(-23)
  left_top.run_angle(700,240)#raises red thing
  wait(1000)#waits for minecart to go down
  left_top.run_angle(-700,140)
  left_top.run_angle(700,260,wait=False)
  dB.straight(-115)
  dB.turn(-90)
  dB.straight(-862)
 
def m13(): #function thinking
  left_top.run_angle(700,-190)#lowers red thing
  dB.straight(-55)#moves back
  dB.turn(90)#turns to face home
  dB.straight(40)#moves towards home, but not in home
  dB.turn(-45)#turns to face mission 13
  dB.straight(201)#moves to mission 13
  left_top.run_angle(700,180)#raises statue thingy
  print(dB.settings())# V V V V V V
  dB.settings([3,5,5,5])# V V V V V V
  dB.straight(-10)# robot speed




def m11():
  #   Booger
  # Andrews
  #Move robot
  #from Red home to mission 11
  #20 Points
  dB.use_gyro(True)
  right_top.run_until_stalled(700,then=Stop.COAST,duty_limit=35)
  dB.straight(270)
  dB.turn(90)
  dB.straight(725)
  dB.turn(90)
  dB.straight(80)
  left_top.run_time(-400, 850)
  dB.turn(-30)
  dB.turn(30)
  dB.turn(-30)
  dB.turn(30)
  dB.turn(-30)
  dB.turn(30)
  dB.turn(-30)
  dB.turn(30)
  left_top.run_angle(700,360)
  dB.straight(-80)
  dB.turn(-90)
  dB.straight(-725)
  dB.turn(-90)
  dB.straight(-270)




# right_top.run_time(-300, 1000)
# right_top.run_time(300, 1000)
# right_top.run_time(-300, 1000)
#right_top.run_time(300, 1000)
#right_top.run_time(-300, 1000)
#right_top.run_time(300, 1000)












def run2():
    #move to #12
    #red base
    #mission 12 and it is 30 points
    #arm needs to be high
    #line up atdistance sensor at small black line between big black line
    #use ship arm
    #face west
    #booger
    # line up second black line closest to the out side a little up
    dB.straight(390)# goes to mission 12
    left_top.run_time(-400, 1000) # arm goes down
    dB.straight(-200) # going back from mission 12
    left_top.run_time(400, 1000) # arm goes up
    #does mission 19 :3
    dB.turn(-45)#turns to go to mission 10
    dB.straight(350)#goes to mission 10
    dB.turn(45)#turns again
    dB.straight(325)#goes to mission 10
    dB.turn(-90)# turns again
    dB.straight(470)#goes to mission 10
    dB.turn(115)#lines up for mission 10
    dB.straight(30.4)#goes forward so it hits mission 10
    left_top.run_time(-500, 1000) #arm goes down
    left_top.run_time(500, 1000) #arm goes up
    dB.straight(-100)# goes back from mission 10
    dB.turn(60)#turns to head home
    dB.straight(45)
    #dB.straight(25)
    dB.straight(450)#goes to home
    dB.turn(-90)# turns to line up for home
    dB.straight(750)# goes half in home
    dB.turn(90)# turns to line up to go home
    dB.straight(175)#makes sure it is in home


#Calvins
def m_one():
    dB.straight(670)
    dB.straight(-170)
    #dB.straight(220)
    dB.turn(45)
    dB.straight(240)
    #dB.straight(175)
    dB.turn(-90)
    #movesod
    left_top.run_angle(-700, 250)#drop arm
    dB.straight(95)
    left_top.run_angle(700, 250) #raise arm
    dB.turn(185)
    dB.straight(130)#drive circle
    left_top.run_angle(-700, 290)#drop artifact
    dB.straight(-50)#drive back
    left_top.run_angle(700, 200)#raise arm
    dB.turn(-90)
    dB.straight(-80)
    dB.turn(-87)
    dB.straight(117)
    left_top.run_angle(700, -200)
    dB.straight(45)
    left_top.run_angle(700, 220)
    dB.straight(-190)
    dB.turn(90)
    dB.straight(-40)
    dB.turn(-90)
    left_top.run_angle(-700, 220)
    dB.straight(183)#move sod forwerd
    left_top.run_angle(700, 200)
    dB.straight(-140)
    dB.turn(55)
    dB.straight(-700)
    #need to get home


   


def sixfive():    
    #Ran on taco
    #'launches from blue
    #left part of distance sensor is 8 square inches from start of the mat
    # Mission 6 Code, make sure that the studs on the boulders are facing up
    dB.turn(-45)
    dB.straight(205.9)
    dB.turn(45)
    dB.straight(522.6)
    #pause()
    right_top.run_angle(700,-160)
    #moving the right arm out of the way
    #pause()
    right_top.run_angle(700,45)
    #pause("clear it")
    dB.straight(90)
    #pause("push it")
    dB.turn(-20)
    #pause("final")
    dB.straight(25)
    #pause("retreat")
    dB.straight(-100)
    #pause('1')
    dB.turn(25)
    #pause('2')
    dB.straight(-500)
    dB.turn(-60)
    dB.straight(-350)
    #dB.use_gyro(True)
    #right_top.run_angle(700,160)
    return
    



def pause(message=''):
    # Wait for any button to be pressed, and save the result.
    hub.system.set_stop_button(None)
    hub.system.set_stop_button(Button.BLUETOOTH)
    hub.speaker.beep()
    print(message)
    pressed = []
    while not any(pressed):
        pressed = hub.buttons.pressed()
        wait(10)

    hub.system.set_stop_button(Button.CENTER)
    hub.speaker.beep()
    wait(500)

def select_number(active, options):
    """
    Interactive number selector using the Spike Prime hub buttons.
    - Left / Right buttons scroll through 'options'.
    - Center button confirms selection.
    - Selected number is shown on the hub display.
    - Returns the newly selected number.
    """

    # Disable the default stop behavior for the center button
    #hub.system.set_stop_button(None)
    hub.system.set_stop_button(Button.BLUETOOTH)
    
    index = options.index(active) if active in options else 0
    total = len(options)

    def show():
        hub.display.number(options[index])

    show()
    hub.speaker.beep()

    while True:
        pressed = hub.buttons.pressed()

        if Button.LEFT in pressed:
            index = (index - 1) % total
            show()
            hub.speaker.beep()
            wait(300)  # debounce

        elif Button.RIGHT in pressed:
            index = (index + 1) % total
            show()
            hub.speaker.beep()
            wait(300)  # debounce

        elif Button.CENTER in pressed:
            # confirm selection
            hub.speaker.beep()
            wait(300)
            hub.display.number(options[index])
            # Re-enable stop button before returning
            hub.system.set_stop_button(Button.CENTER)
            return options[index]

        wait(50)


hub.speaker.beep()
active = 1
options = [ 1, 2, 3, 4, 5, 6 ]

while True:
  wait(100)
  hub.imu.reset_heading(0)
  active = select_number(active, options)
  print (active)

  if active == 1:
      print ('calibrate')
      calibrate_arm_left()
      calibrate_arm_right()
  
  elif active == 2:
      m3()
      #m13()  
      dB.stop()

  elif active == 3:
      m_one()  
      dB.stop()
      
  elif active == 4:
      m11()
      dB.stop()
  
  elif active == 5:
      run2()
      dB.stop()
  
  elif active == 6:
      sixfive()
      dB.stop()
  
  #active = max(active + 1 , max(options))

#turn_left() is already defined for you in the Reeborg's World environment
#move() is already defined for you in the Reeborg's World environment
#at goal() is already defined for you in the Reeborg's World environment

def turn_right():
    turn_left()
    turn_left()
    turn_left()

def jump():
    move()
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()
    
while not at_goal():
    jump()
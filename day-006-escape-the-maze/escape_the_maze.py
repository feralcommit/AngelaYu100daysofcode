#turn_left() is already defined for you in the Reeborg's World environment
#move() is already defined for you in the Reeborg's World environment
#at_goal() is already defined for you in the Reeborg's World environment
#wall_in_front() is already defined for you in the Reeborg's World environment
#front_is_clear() is already defined for you in the Reeborg's World environment
#right_is_clear() is already defined for you in the Reeborg's World environment

def turn_right():
    turn_left()
    turn_left()
    turn_left()
    
while front_is_clear():
    move()
turn_left()

    
while not at_goal():
    if right_is_clear():
       turn_right()
       move()
    elif front_is_clear():
        move()
    else:
        turn_left()
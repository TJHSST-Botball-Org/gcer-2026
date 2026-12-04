robot_name = "ExampleBot"
print(f"{robot_name} is ready!")

# The f before the quotes lets Python plug values into the braces.
length_cm = 20
width_cm = 20
turn_degrees = 90


#functions
def drive_forward(cm):
    print(f"Drive forward {cm} cm")

def turn_right(degrees):
    print(f"Turn right {degrees} degrees")

def cm_to_m(cm):
    return cm / 100


#Python starts counting positions at 0.
# Try changing width_cm to 40 above to turn the square into a rectangle.
side_lengths_cm = [length_cm, width_cm, length_cm, width_cm]
print(f"The route has {len(side_lengths_cm)} sides.")
print(f"First side: {side_lengths_cm[0]} cm")

#for loops
for distance in side_lengths_cm:
    drive_forward(cm=distance)
    turn_right(degrees=turn_degrees)

# sum() adds the list values.
total_distance_cm = sum(side_lengths_cm)
total_distance_m = cm_to_m(total_distance_cm)
print(f"Total distance: {total_distance_cm} cm ({total_distance_m} m)")

a boolean (True or False).
budget_cm = 100
within_budget = total_distance_cm <= budget_cm
print(f"Within the {budget_cm} cm driving budget? {within_budget}")

# Pretend the two front sensors are checking for a black line. Try all
# four True/False combinations. Python runs the first matching branch.
left_on_black = True
right_on_black = True

if left_on_black and right_on_black:
    print("Black line detected. Stop at the pickup zone.")
elif left_on_black or right_on_black:
    print("Only one sensor sees black. Keep looking.")
else:
    print("Neither sensor sees black. Keep looking.")


# RaccoonOS mission example for the robot
# Start with the real navigation mission in
# src/missions/m001_navigate_to_object_mission.py. The example below
# uses the same hardware names and simplifies its route for the lecture.
#
# A mission is one robot task. RaccoonOS calls its sequence() method to
# get the steps, then runs them. drive_forward() and turn_right() build
# steps. The list inside seq([...]) gives their execution order.
#
# from raccoon import Mission, Sequential, after_cm, drive_forward, on_black
# from raccoon import parallel, seq, turn_right, wait_until_distance
# from src.hardware.defs import Defs
#
#
# class M010PracticeMission(Mission):
#     def sequence(self) -> Sequential:
#         # & joins two RaccoonOS conditions that must both be true.
#         both_sensors = (
#             on_black(Defs.front_left_ir_sensor)
#             & on_black(Defs.front_right_ir_sensor)
#         )
#         # | lets either condition end the drive. Limit the search to 30 cm.
#         search_for_line = drive_forward(speed=0.5).until(
#             both_sensors | after_cm(30)
#         )
#
#         return seq([
#             parallel(
#                 drive_forward(cm=20),
#                 seq([
#                     wait_until_distance(cm=7),
#                     Defs.arm_servo.hold(),
#                 ]),
#             ),
#             turn_right(degrees=90),
#             search_for_line,
#         ])

# Trace the mission out loud. The drive and the wait start together.
# After 7 cm, the arm starts moving to its hold position. The robot turns
# once both branches finish, then searches for the line. The framework
# checks the .until() condition while the robot is driving.
#
# Follow the real project from config/hardware.yml and config/servos.yml
# to the generated Defs hardware names in src/hardware/defs.py. Then look
# at config/missions.yml to see the order in which the robot runs missions.
#
# RaccoonOS Basics guide
# https://raccoon-docs.pages.dev/01-programming-guide/01-basics/

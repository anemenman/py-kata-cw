"""
The Freeway Game

Back-Story
Every day I travel on the freeway.

When I am more bored than usual I sometimes like to play the following counting game I made up:

As I join the freeway my count is 0
Add 1 for every car that I overtake
Subtract 1 for every car that overtakes me
Stop counting when I reach my exit
What an easy game! What fun!

Kata Task
You will be given

The distance to my exit (km)
How fast I am going (kph)
Information about a lot of other cars
Their time (relative to me) as I join the freeway. For example,
-1.5 means they already passed my starting point 1.5 minutes ago
2.2 means they will pass my starting point 2.2 minutes from now
How fast they are going (kph)
Find what is my "score" as I exit the freeway!

Notes
Assume all cars travel at a constant speeds
 Safety Warning

If you plan to play this "game" remember that it is not really a game. You are in a real car.

There may be a temptation to try to beat your previous best score.

Please don't do that...
"""


def freeway_game(distance, my_speed, cars):
    """
    distance: float, km to exit
    my_speed: float, kph
    cars: list of tuples (time_minutes, speed_kph)
          time_minutes is relative to me joining the freeway.
          negative means passed before me, positive means will pass after me.
    """
    if my_speed == 0:
        return 0

    # Time it takes for us to reach exit in hours
    time_to_exit_hours = distance / my_speed

    score = 0

    # Epsilon for floating point comparisons
    eps = 1e-9

    for time_min, other_speed in cars:
        # Convert time to hours
        t_start_hr = time_min / 60.0

        # If speeds are equal, no overtaking occurs (relative position constant)
        if abs(other_speed - my_speed) < eps:
            continue

        # Calculate time of meeting relative to our start time
        # Formula derived from: My Pos = Other Pos
        # my_speed * T = other_speed * (T - t_start_hr)
        # T * (my_speed - other_speed) = -other_speed * t_start_hr
        # T = (other_speed * t_start_hr) / (other_speed - my_speed)

        denominator = other_speed - my_speed
        numerator = other_speed * t_start_hr

        t_meet = numerator / denominator

        # Check if the meeting happened during our trip (strictly between start and exit)
        # We use > 0 and < time_to_exit_hours
        # Note: Depending on strictness of kata, sometimes boundaries matter.
        # Usually "overtake" implies passing while driving.
        if eps < t_meet < time_to_exit_hours - eps:
            if other_speed > my_speed:
                score -= 1
            else:
                score += 1

    return score


assert freeway_game(50.0, 130.0, [[-1.0, 120.0], [-1.5, 120.0]]) == 2
assert freeway_game(50.0, 110.0, [[1.0, 120.0], [1.5, 125.0]]) == -2
assert freeway_game(50.0, 120.0, [[-1.0, 115.0], [-1.5, 110.0], [1.0, 130.0], [1.5, 130.0]]) == 0
assert freeway_game(30.0, 100.0, [[-1.0, 110.0], [-0.7, 102.0], [-1.5, 108.0]]) == 0
assert freeway_game(30.0, 130.0, [[1.0, 120.0], [0.7, 125.0], [1.5, 110.0]]) == 0

import turtle
import math

# Astronomical Units. Distance from the earth to the sun in meters
AU = 149597870700
# Newton's gravitational constant
G = 6.67430e-11
# 1 AU = 250 pixels, zooms the camera out a bit
SCALE = 250 / AU
# 1 day in seconds = 24 hrs * 3600 seconds
# Every time I run the loop, 1 day will pass in the simulation
TIMESTEP = 3600

class Body(turtle.Turtle):
    def __init__(self, name, mass, color, x, y, vy):
        super().__init__()
        self.name = name
        self.mass = mass
        self.color(color)
        self.shape("circle")
        self.penup()

        # Position (x, y) in meters
        self.px = x
        self.py = y

        # Velocity (vx, vy) in meters per second. To simplify things, im only starting with vertical momentum,
        # so vx is locked at 0
        self.vx = 0
        self.vy = vy

        # Draw the actual starting point
        self.goto(self.px * SCALE, self.py * SCALE)

        self.pendown()

    def move(self):
        # This will update the screen position based on the physics position
        self.goto(self.px * SCALE, self.py * SCALE)

# The euler physics engine
def calculate_gravity(bodies):
    # Loop that calculates all the forces and updates velocities
    for body in bodies:
        total_fx = 0
        total_fy = 0

        for other_body in bodies:

            if body == other_body:
                continue

            # Distance (dx, dy) and straight line distance (r)
            dx = other_body.px - body.px
            dy = other_body.py - body.py
            distance = math.sqrt(dx**2 + dy**2)

            # Calculate Force = G * m1 * m2 / r^2
            force = G * body.mass * other_body.mass / (distance**2)

            # Calculate angle
            theta = math.atan2(dy, dx)

            # Split the force into x and y
            total_fx += math.cos(theta) * force
            total_fy += math.sin(theta) * force


        # Update the new velocity
        # Acceleration * time = speed to add to current velocity
        body.vx += (total_fx / body.mass) * TIMESTEP
        body.vy += (total_fy / body.mass) * TIMESTEP

        # 2nd Loop, Update positions based on the new velocities
    for body in bodies:
         # distance = velocity * time
        body.px += body.vx * TIMESTEP
        body.py += body.vy * TIMESTEP

# Running the simulation
def main():
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.bgcolor("black")
    screen.title("Solar System")
    screen.tracer(0)

    # CREATING THE PLANETS

    # Sun
    sun = Body("Sun", 1.9891e30, "yellow",0,0,0)
    sun.shapesize(2)

    earth = Body("Earth", 5.972e24, "blue", -1 * AU, 0, 29780)
    earth.shapesize(0.8)

    moon = Body("Moon", 7.34767309e22, "grey",-1 * AU - 3.84e8,0, 29780 + 1022)
    moon.shapesize(0.4)

    bodies = [sun, earth, moon]

    while True:
        for _ in range(24):
            calculate_gravity(bodies)

        for body in bodies:
            body.move()
        screen.update()

if __name__ == "__main__":
    main()



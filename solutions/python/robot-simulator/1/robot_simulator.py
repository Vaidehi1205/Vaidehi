# Globals for the directions
# Change the values as you see fit
EAST = "east"
NORTH = "north"
WEST = "west"
SOUTH = "south"


class Robot:

    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self.direction = direction
        self.coordinates = (x_pos, y_pos)

    def move(self, instructions):
        for instruction in instructions:

            if instruction == "R":
                self.turn_right()

            elif instruction == "L":
                self.turn_left()

            elif instruction == "A":
                self.advance()

    def turn_right(self):
        directions = [NORTH, EAST, SOUTH, WEST]
        index = directions.index(self.direction)
        self.direction = directions[(index + 1) % 4]

    def turn_left(self):
        directions = [NORTH, EAST, SOUTH, WEST]
        index = directions.index(self.direction)
        self.direction = directions[(index - 1) % 4]

    def advance(self):
        x, y = self.coordinates

        if self.direction == NORTH:
            y += 1
        elif self.direction == SOUTH:
            y -= 1
        elif self.direction == EAST:
            x += 1
        elif self.direction == WEST:
            x -= 1

        self.coordinates = (x, y)
'''
Tuple_Geometry.py
Finds the two points in a list with the greatest distance between them,
 then reports those points and their distance as a tuple.
'''
import math

points = [(2,3), (5,7), (1,8), (2,3), (9,1), (5,7)]
points = set(points)
max_distance = 0

for p in points:
    for q in points:
        distance = math.dist(p, q)
        if distance > max_distance:
            max_distance = distance
            result = (p, q, distance)

print("Result: ",result)
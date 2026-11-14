x = float(input('x = '))
y = float(input('y = '))

if x == 0 and y == 0:
    print('Point P(0,0) is located at the origin of the coordinate system')
elif x == 0:
    print(f'Point P({x},{y}) is located on the Y axis')
elif y == 0:
    print(f'Point P({x},{y}) is located on the X axis')
elif x > 0 and y > 0:
    print(f'Point P({x},{y}) is in the first quadrant of the coordinate system')
elif x < 0 and y > 0:
    print(f'Point P({x},{y}) is in the second quadrant of the coordinate system')
elif x < 0 and y < 0:
    print(f'Point P({x},{y}) is in the third quadrant of the coordinate system')
else:
    print(f'Point P({x},{y}) is in the fourth quadrant of the coordinate system')

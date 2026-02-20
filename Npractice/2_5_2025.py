angle1=int(input("please enter the first angle: "))
angle2=int(input("please enter the second angle: "))
angle3=int(input("plese enter the third angle: "))
if angle1+angle2+angle3==180:
    print("valid")
    if angle1<90 and angle2<90 and angle3<90:
        print("This is an acute")
    elif angle1==90 or angle2==90 or angle3==90:
        print("This is a right")
    elif angle1>90 or angle2>90 or angle3>90:
        print("This is an obtuse")
else:
    print("invalid")

#Function to calculate the volume of a cylinder

 

def volumeofcylinder(radius,height):
    volume = 3.1415*radius*radius*height
    print("The volume of a cylinder of radius", radius, "and height", height, "is",volume, "cubic cm")

 

#Function to calculate the surface area of a cylinder

 

def sufaceareaofcylinder(radius,height):
    surfacearea = 2*3.1415*radius*height + 2*3.1415*radius*radius
    print("The surface area of a cylinder of radius", radius, "and height", height, "is",surfacearea, "squared cm")

 

#This is the main program

 

userselection = int(input("Press 1 to find the surface area and 2 to find the volume "))
r = float(input("Please enter the radius of the cylinder in cm "))
h = float(input("Please enter the height of the cylinder in cm "))
if userselection == 1:
    answer=sufaceareaofcylinder(r,h)

else:
    if userselection == 2:
        answer=volumeofcylinder(r,h)

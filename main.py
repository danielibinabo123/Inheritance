class FamilyMember:
    def __init__(self, eye_color, height_cm):
        self.eye_color = eye_color
        self.height_cm = height_cm

    def show_traits(self):  
         print(f"Eye Color: {self.eye_color}, Height: {self.height_cm} cm")

class Kid(FamilyMember):
    def __init__(self,name,age,eye_color,height_cm):
        super().__init__(eye_color,height_cm)
        self.name=name
        self.age=age
    def show_traits(self):
        super().show_traits()
        print(f"Name: {self.name}\nAge: {self.age}")

kid1=Kid("Maya",12,"blue",150.43)
kid1.show_traits()
"""
Core Concept DefinitionsPublic: 
Accessible from anywhere inside or outside the class.

Protected (_): Prefixed with a single underscore. It signals a convention that
the attribute or method is internal and should only be accessed within the class
or its subclasses.

Private (__): Prefixed with a double underscore. It triggers Name Mangling, which 
physically alters the internal variable name to prevent direct external access or 
accidental overriding.

Encapsulation: Bundling data (attributes) and methods together while restricting 
direct access. Safe modification is achieved using public getter and setter methods.

Inheritance: The mechanism by which a subclass automatically acquires the attributes
 and behaviors of a parent class (as demonstrated by Car inheriting from Vehicle).

"""

class Vehicle:
    def __init__(self, brand, speed, vin):
        # 1. Public Attribute: Accessible anywhere
        self.brand = brand      
        
        # 2. Protected Attribute: Intended for this class and subclasses only
        self._speed = speed     
        
        # 3. Private Attribute: Encapsulated strictly inside Vehicle
        # Python mangles this internally to: _Vehicle__vin
        self.__vin = vin        

    # Public method: Part of the interface
    def move(self):
        return f"The {self.brand} moves at {self._speed} km/h."

    # 4. Encapsulation: Getter method to read private data safely
    def get_vin(self):
        return self.__vin

    # 4. Encapsulation: Setter method to validate data before updating
    def set_vin(self, new_vin):
        if len(str(new_vin)) == 5:  # Simple validation rule
            self.__vin = new_vin
        else:
            print("Error: Invalid VIN length.")


# 5. Inheritance: Car inherits from Vehicle
class Car(Vehicle):
    def __init__(self, brand, speed, vin, fuel_type):
        # Initialize parent attributes (public, protected, and private)
        super().__init__(brand, speed, vin)
        self.fuel_type = fuel_type  

    # Overriding the parent's move method
    def move(self):
        # Subclasses can safely access public and protected parent attributes
        return f"The {self.brand} car runs on {self.fuel_type} at {self._speed} km/h."
        
    def show_private_error(self):
        try:
            # This will fail! Subclasses cannot directly access parent private attributes.
            return f"VIN is {self.__vin}"
        except AttributeError:
            return "Cannot access __vin directly in a subclass!"


# --- Demonstration of How It Works ---

my_car = Car("Toyota", 120, "A1234", "Petrol")

# A. Public Access
print(my_car.brand)          # Outputs: Toyota

# B. Protected Access (Works, but breaks convention warning)
print(my_car._speed)         # Outputs: 120

# C. Private Access Isolation
print(my_car.show_private_error())  # Outputs: Cannot access __vin directly in a subclass!

# D. Proper Encapsulation via Getter/Setter
print(my_car.get_vin())      # Outputs: A1234
my_car.set_vin("B5678")      # Updates successfully
print(my_car.get_vin())      # Outputs: B5678

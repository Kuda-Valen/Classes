import datetime

class Gym: 
    def __init__(self, gymName: str, location: str):
        self._gymName = gymName
        self._location = location
        # Aggregation/Composition: Gym holds collections of these components
        self.equipment_inventory = []
        self.registered_numbers = {}
        self.class_schedule = []

class Equipment:
    def __init__(self, equipmentId: str, type: str, status: str):
        self._equipmentId = equipmentId
        self._type = type
        self._status = status # e.g., "Available", "In Use", "Maintenance"

class Member:
    def __init__(self, memberId: str, name: str, email: str, paymentInfo: str):
        self._memberId = memberId
        self._name = name
        self._email = email
        self._paymentInfo = paymentInfo
        self.membership = None
    
    def getMembershipStatus() -> str:
        # This is to get MembershipStatus
        if self.membership and self.membership.check_validity():
            return "Active"
        return "Expired/No Membership"

class FitnessClass:
    def __init__(self, classId: str, className: str, capacity: int, startTime: datetime.datetime):
        self._classId = classId
        self._className = className
        self._capacity = capacity
        self._startTime = startTime
        self.booked_members = []
    
    def isFull(self):
        # This returns a boolean if class is full or not
        return len(self.booked_members) >= self._capacity
    
class Booking:
    def __init__(self, bookingId: str, member: Member, fitness_class: FitnessClass):
        self._bookingId = bookingId
        self.member = member
        self.fitness_class = fitness_class
        self._bookingDate = datetime.datetime.now()
        self._status = "Confirmed"

class GymSytemManager:
    # Classic Python Singleton implementation
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(GymSystemManager, cls).__new__(cls)
            # Then we will put the initialization code here
            print("System Configuration Engine started (Singleton Instance Created).")
        return cls._instance
    
    def verify_access(self, member: Member, scanner_location: str) -> bool:
        # Step 1: Check if member even has a membership linked
        if not member.membership:
            print(f"Access Denied: Member{member._name} has no membership profile.")
            return False
        
        # Step 2: Validate membership expiration dates
        if not member.membership.check_validity():
            print(f"Access Denied: Membership profile has expired.")
            return False
        
        # Step 3: Polymorphism in action! Evaluates different tier rules dynamically
        has_clearance = member.membership.has_access(scanner_location)

        # Log the attempt
        log_status = "Granted" if has_clearance else "Denied"
        print(f"[SECURITY LOG] Member: {member._name} | Location: {scanner_location} | Status: {log_status}")
        return has_clearance

class AccessLog:
    def __init__(self, log_id: str, member_id: str, location: str, access_granted: bool):
        self._log_id = log_id
        self.member_id = member_id
        self.location = location
        self.timestamp = datetime.datetime.now()
        self._access_granted = access_granted

class Membership:
    def __init__(self, membershipId: str, start_date: datetime.date, expiry_date: datetime.date, base_price: float):
        self._membershipId = membershipId
        self._start_date = start_date 
        self._expirty_date = expiry_date
        self.__base_price = base_price
    
    def checkValidity(self) -> bool:
        # Compares today's date against the profile's expiry date
        return datetime.date.today() <= self._expirty_date
       
    def has_access(self, area: str) -> bool:
        # Base class fallback rule
        return False

class BasicMembership(Membership):
    def has_access(self, area: str) -> bool:
        # Basic membership only has access to gym floor
        return area.lower() == "gym floor"
    
class PremuimMembership(Membership):
    def has_access(self, area: str) -> bool:
        return area.lower() in ["gym floor", "studio classes"]

class VIPMembership(Membership):
    def __init__(self, membership_id: str, start_date: datetime.date, expiry_date: datetime.date, base_price: float, pt_session_tokens: int):
        super().__init__(membership_id, start_date, expiry_date, base_price)
        self._pt_session_tokens = pt_session_tokens

    def has_access(self, area: str) -> bool:
        # VIP opens every door in the building
        return True
    
    def book_pt_session(self):
        if self.pt_session_tokens > 0:
            self.pt_session_token -= 1
            print("Personal Training Session booked successfully!")
        else: 
            print("Error: No PT tokens remaining on account.")




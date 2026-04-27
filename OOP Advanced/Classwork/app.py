from abc import ABC, abstractmethod

class HospitalStaff(ABC):
    def __init__(self, name, staff_id, salary):
        self.name = name
        self._staff_id = staff_id
        self._salary = salary
        self._email = None

    def set_email(self, email):
        if "@" in email and "." in email:
            self._email = email
        else:
            raise ValueError("Invalid email address!")

    def get_email(self):
        return self._email

    def set_salary(self, value):
        if value < 20000:
            self._salary = 20000
        else:
            self._salary = value

    def get_salary(self):
        return self._salary

    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def calculate_pay(self):
        pass


class Doctor(HospitalStaff):
    def __init__(self, name, staff_id, salary, specialisation, consultation_fee):
        super().__init__(name, staff_id, salary)
        self.specialisation = specialisation
        self.consultation_fee = consultation_fee
        self.consultations = 0

    def get_role(self):
        return "Doctor"

    def calculate_pay(self):
        return self.get_salary() + (self.consultations * self.consultation_fee)


class Nurse(HospitalStaff):
    def __init__(self, name, staff_id, salary, ward, shift_hours):
        super().__init__(name, staff_id, salary)
        self.ward = ward
        self.shift_hours = shift_hours

    def get_role(self):
        return "Nurse"

    def calculate_pay(self):
        extra_hours = self.shift_hours - 40
        return self.get_salary() + (extra_hours * 200) if extra_hours > 0 else self.get_salary()


class SeniorDoctor(Doctor):
    def __init__(self, name, staff_id, salary, specialisation, consultation_fee):
        super().__init__(name, staff_id, salary, specialisation, consultation_fee)

    def calculate_pay(self):
        base_pay = super().calculate_pay()
        return base_pay + (base_pay * 0.25)


def run_payroll(staff_list):
    for staff in staff_list:
        print(f"{staff.name} ({staff.get_role()}): {staff.calculate_pay()} BDT")


doctor1 = Doctor("Dr. Ahmed", "D101", 50000, "Cardiology", 1000)
doctor2 = Doctor("Dr. Fatima", "D102", 55000, "Neurology", 1200)
senior_doctor = SeniorDoctor("Dr. Rahim", "D103", 60000, "Surgery", 1500)
nurse1 = Nurse("Nurse Amina", "N201", 25000, "Ward 1", 45)
nurse2 = Nurse("Nurse Sara", "N202", 28000, "Ward 2", 38)

doctor1.consultations = 50
doctor2.consultations = 60

staff_list = [doctor1, doctor2, senior_doctor, nurse1, nurse2]
run_payroll(staff_list)
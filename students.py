# List of available courses offered by the school
ALL_COURSES = [
    "Data Science",
    "Software Engineering",
    "DevOPS",
    "Cyber Security",
    "AI Engineering",
    "High School Bootcamp",
    "Product Design",
    "Data Analytics",
    "Data Analytics for HR Professionals",
]

# List of valid gender options
ALL_GENDER = [
    "Male",
    "Female",
]


class Student:
    """
    A class to represent a student with personal details, course enrollment, and utility methods.
    """
    # Class variables to track total students and list of all instances
    student_count = 0
    all_students = []

    def __init__(
        self, first_name, last_name, age, gender, student_id, course, instructor
    ):
        # Initialize private attributes for encapsulation
        self._first_name = first_name
        self._last_name = last_name
        self._age = age
        self._gender = gender
        self.student_id = student_id  # Public attribute for student ID
        self._course = course
        self.instructor = instructor  # Public attribute for instructor

        # Increment class count and add to list
        Student.student_count += 1
        Student.all_students.append(self)

    # Property for first_name with getter and setter
    @property
    def first_name(self):
        """Retrieve the student's first name."""
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        """Set the first name, ensuring it's a non-empty string."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("First name must be a valid, non-empty string.")
        self._first_name = value.strip()

    # Property for last_name with getter and setter
    @property
    def last_name(self):
        """Retrieve the student's last name."""
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        """Set the last name, ensuring it's a non-empty string."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Last name must be a valid, non-empty string.")
        self._last_name = value.strip()

    # Property for age with validation
    @property
    def age(self):
        """Retrieve the student's age."""
        return self._age

    @age.setter
    def age(self, value):
        """Set the age, must be between 10 and 120 inclusive."""
        if 10 <= value <= 120:
            self._age = value
        else:
            raise ValueError("Age must be between 10 and 120 years.")

    # Property for gender with validation against allowed list
    @property
    def gender(self):
        """Retrieve the student's gender."""
        return self._gender

    @gender.setter
    def gender(self, value):
        """Set the gender, must be one of the predefined options."""
        if value in ALL_GENDER:
            self._gender = value
        else:
            raise ValueError(f"Gender must be one of: {', '.join(ALL_GENDER)}")

    # Property for course with validation
    @property
    def course(self):
        """Retrieve the student's enrolled course."""
        return self._course

    @course.setter
    def course(self, course):
        """Set the course, must be from the list of available courses."""
        if course in ALL_COURSES:
            self._course = course
        else:
            raise ValueError(f"Invalid course selected. Available courses: {', '.join(ALL_COURSES)}")

    # Computed property for full name
    @property
    def fullname(self):
        """Generate the full name from first and last names."""
        return f"{self.first_name} {self.last_name}"

    # Computed property for email
    @property
    def email(self):
        """Generate the student's email based on name."""
        return f"{self.first_name.lower()}.{self.last_name.lower()}@student.moringaschool.com"

    # Class method to get total student count
    @classmethod
    def total_students(cls):
        """Return a string with the total number of students."""
        return f"The total number of students is: {cls.student_count}"

    # Class method to list students by full name
    @classmethod
    def student_list(cls):
        """Return a list of student full names."""
        return [f"{s.first_name} {s.last_name}" for s in cls.all_students]

    # Class method to list students using fullname property
    @classmethod
    def student_list_2(cls):
        """Return a list of student full names using the fullname property."""
        return [s.fullname for s in cls.all_students]

    # Static method to reverse name order
    @staticmethod
    def reverse_name(first_name, last_name):
        """Return the name in reversed order (last, first)."""
        return f"{last_name} {first_name}"


# Instantiate student objects with sample data
student1 = Student(
    "Bradley", "Murimi", 40, "Male", "MSS-1234", "Software Engineering", "Fainus Mudahe"
)
student2 = Student(
    "Mariam",
    "Rashid",
    20,
    "Female",
    "MSS-1428",
    "Software Engineering",
    "Julius Mutindwa",
)
student3 = Student(
    "Fredrick",
    "Rangara",
    50,
    "Male",
    "MSS-1480",
    "Software Engineering",
    "Julius Mutindwa",
)
student4 = Student(
    "Adonis",
    "Pierre",
    30,
    "Male",
    "MSS-3445",
    "Data Science",
    "Julius Mutindwa",
)


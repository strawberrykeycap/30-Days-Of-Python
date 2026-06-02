def generate_full_name(firstname, lastname):
      space = ' '
      fullname = firstname + space + lastname
      return fullname

def sum_two_nums (num1, num2):
    return num1 + num2
gravity = 9.81
person = {
    "firstname": "Asabeneh",
    "age": 250,
    "country": "Finland",
    "city":'Helsinki'
}


def print_person_info(person):
     print("First Name", person["firstname"])
     print("Age:", person["age"])
     print("Country:",person["country"])
     print("City:", person["city"])
     
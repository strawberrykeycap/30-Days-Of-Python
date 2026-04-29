
# Variables in Python

first_name = 'Asabeneh'
last_name = 'Yetayeh'
country = 'Finland'
city = 'Helsinki'
age = 250
is_married = True
skills = ['HTML', 'CSS', 'JS', 'React', 'Python']
person_info = {
    'firstname': 'Asabeneh',
    'lastname': 'Yetayeh',
    'country': 'Finland',
    'city': 'Helsinki'
}

#my additions

first_name_two = "Evelyn"
last_name_two = "Lewis"
country_two = "Transylvania"
city_two = "A city"
age_two = "Unknown"
is_married_two = False
skills_two = ['HTMl', 'CSS', 'Design', 'Python']
person_info_two = {
    'firstname': 'Evelyn', 
    'lastname': 'Lewis', 
    'country': 'Transylvania',
    'city': 'A city',
    'age': 'Unknown',
    'is_married': False,
    'skills': ['HTMl', 'CSS', 'Design', 'Python']
}

# Printing the values stored in the variables

print('First name:', first_name)
print('First name length:', len(first_name))
print('Last name: ', last_name)
print('Last name length: ', len(last_name))
print('Country: ', country)
print('City: ', city)
print('Age: ', age)
print('Married: ', is_married)
print('Skills: ', skills)
print('Person information: ', person_info)

#my printing additions

print('First name: ', first_name_two)
print('First name length: ', len(first_name))
print('Last name:', last_name_two)
print('Last name length', last_name_two )
print('Country', country_two)
print('City: ', city_two)
print('Age', age_two)
print('Married: ', is_married_two)
print('Skills: ', skills_two)
print('Persn information: ', person_info_two)


# Declaring multiple variables in one line

first_name, last_name, country, age, is_married = 'Asabeneh', 'Yetayeh', 'Helsink', 250, True

print(first_name, last_name, country, age, is_married)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Married: ', is_married)

#My addition to declaring multiple versions in one line WITH HOMEWORK

first_name_two, last_name_two, country_two, age_two , is_married_two = 'Evelyn', 'Lewis', 'Helsinkni', 220, False
print('First name:', len(first_name))
print('Last name:', last_name_two) 
print('Country:', country_two)
print('Age: ', age_two)
print('Married: ', is_married_two)


num_one = 5
num_two = 4

diff = num_one - num_two

product = num_one * num_two 

division = num_one / num_two 

remainder = num_one % num_two

exp  = num_one * num_two 

floor_division =  num_one // num_two 

radius = 30
area_of_circle = 3.14 * radius * 2
circum_of_circle = 3.14 * radius

radius = input("Enter the radius of circle") 


first_name = input("Enter your first name")
last_name = input("Enter your last name")
country = input("Enter your country")
age = input("Enter your age")

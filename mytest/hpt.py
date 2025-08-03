import requests



def getd():
    # Example API endpoint
    url = "http://127.0.0.1:5000/"

    # Send GET request
    response = requests.get(url)

    # Check if the request was successful
    if response.status_code == 200:
        data = response.json()  # Convert JSON response to Python dict/list
        print(data)  # Display the data
    else:
        print("Failed to fetch data:", response.status_code)


def sendd() : 
    url = "http://127.0.0.1:5000/send"

    payload = {
    "name": "Musa",
    "age": 26,
    "skills": ["Python", "React", "Flutter" , "react-nativ"]
}
# إرسال POST
    response = requests.post(url, json=payload )
    
    # عرض الرد من السيرفر
    if response.status_code == 200:
        print("Response:", response.json())
    else:
        print("Error:", response.status_code)

def add():
   
   url = "http://127.0.0.1:5000/add"
   num1 = int(input ('Enter num1 : '))
   num2 = int(input ('Enter num2 : '))
   data = {'num1' : num1 , 'num2' : num2} 
   
   rs =  requests.post(url , json=data)

   if rs.status_code == 200:
       d = rs.json()
       print(f' the anwsor is :' , d)
   else:
       print("Error:", rs.status_code, rs.text)

getd()
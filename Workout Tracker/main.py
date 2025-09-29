import requests
from datetime import datetime
API_KEY = '6cf2758291ae7fa387ae9e4fdecb0e06'
API_ID='6ff9b98e'
url='https://trackapi.nutritionix.com/v2/natural/exercise'
sheets_url='https://api.sheety.co/7e27a832597509a4ae329ae851e6c107/workoutTracker/workouts'
headers={

    'x-app-id':API_ID,
    'x-app-key':API_KEY,
  'x-remote-user-id':'0',
}

query=input('Tell me which exercise you did: ')

parameters={
  'query':query,
  'gender':'female',
  'weight_kg':64.5,
  'height_cm':159,
  'age':25,
}

response=requests.post(url=url,json=parameters,headers=headers)
result=response.json()
print(result)
date=datetime.now().strftime('%d/%m/%Y')
print(date)
for exercise in result["exercises"]:
  sheets_parms={
  'workout':{
    'date':date,
    'time':datetime.now().strftime('%X'),
    'exercise':exercise['name'].title(),
    'duration':exercise['duration_min'],
    'calories':exercise['nf_calories'],
   }
  }
  post_response=requests.post(url=sheets_url,json=sheets_parms)
  print(post_response.text)

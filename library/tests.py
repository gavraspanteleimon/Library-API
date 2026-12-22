from django.contrib.auth.models import User #the user table
from rest_framework import status #nice names for codes , like 201 and 400
from rest_framework.test import APITestCase  #test class with a robot client inside 
from .models import Member # our member table 

class MemberRegistrationTests(APITestCase):
    #Runs before every test , so each test starts fresh
    def setUp(self):
        self.url = 'api/register/' # the address we test
        self.data = { #the form the robot fills in 
            'username' : 'maria',
            'password' : 'maria',
            'phone' : 6948905640465,
            'address' : 'thessaloniki'
            }

     #The name must start with test_ or Django will not run it
    def test_register_creates_user_and_member(self):
        response = self.client.post(self.url, self.data, format='json')  # DO: send the form
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)  # CHECK: we got 201
        self.assertNotIn('password', response.data)  # CHECK: password is not shown
        self.assertEqual(User.objects.count(), 1)  # CHECK: one user was made
        self.assertEqual(Member.objects.count(), 1)  # CHECK: one member was made
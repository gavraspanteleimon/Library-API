from django.contrib.auth.models import User #the user table
from rest_framework import status #nice names for codes , like 201 and 400
from rest_framework.test import APITestCase  #test class with a robot client inside 
from .models import Member # our member table 
from django.urls import reverse # finds the address from the url name

class MemberRegistrationTests(APITestCase):
    #Runs before every test , so each test starts fresh
    def setUp(self):
        self.url = reverse('member-register') # django finds the real address for us
        self.data = { #the form the robot fills in 
            'username' : 'maria',
            'password' : 'maria',
            'phone' : 6948905640465,
            'address' : 'thessaloniki'
            }

    def test_duplicate_username_fails(self):
        self.client.post(self.url,self.data,format='json')  # PREPARE: maria registers the first time
        response = self.client.post(self.url, self.data, format='json')  # DO: send the same form again and keep the answer
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST) 
        self.assertIn('username',response.data)  # CHECK: the error is about the username
        self.assertEqual(User.objects.count(),1)  # CHECK: still only one maria, the second was refused
        

     #The name must start with test_ or Django will not run it
    def test_register_creates_user_and_member(self):
        response = self.client.post(self.url, self.data, format='json')  # DO: send the form
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)  # CHECK: we got 201
        self.assertNotIn('password', response.data)  # CHECK: password is not shown
        self.assertEqual(User.objects.count(), 1)  # CHECK: one user was made
        self.assertEqual(Member.objects.count(), 1)  # CHECK: one member was made

        # A new member must be able to log in with the password they chose
      
    def test_new_member_can_login(self):
        self.client.post(self.url, self.data, format='json')  # PREPARE: visit 1, maria registers

        token_url = reverse('token_obtain_pair')  # the login address
        login_data = {  # what maria shows at the login desk
            'username': self.data['username'],  # 'maria'
            'password': self.data['password'],  # 'Test12345!'
        }
        response = self.client.post(token_url, login_data, format='json')  # DO: visit 2, maria logs in

        self.assertEqual(response.status_code, status.HTTP_200_OK)  # CHECK: login was accepted
        self.assertIn('access', response.data)  # CHECK: she got her card (the token)
from django.contrib.auth.models import User  # The user table
from django.urls import reverse  # Finds the address from the url name
from rest_framework import status  # Nice names for codes, like 201 and 400
from rest_framework.test import APITestCase  # Test class with a robot client inside

from .models import Author, Book, Loan, Member  # The tables we need in the tests


class MemberRegistrationTests(APITestCase):  # Tests about the registration
    def setUp(self):  # Runs before every test, so each test starts fresh
        self.url = reverse('member-register')  # The address of the registration
        self.data = {  # The form the robot fills in
            'username': 'maria',  # The name she logs in with
            'password': 'Test12345!',  # Her password
            'phone': '6900000000',  # Her phone, as text
            'address': 'thessaloniki',  # Her address
        }  # The form is ready

    def test_register_creates_user_and_member(self):  # A good form makes a user and a member
        response = self.client.post(self.url, self.data, format='json')  # DO: send the form
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)  # CHECK: we got 201
        self.assertNotIn('password', response.data)  # CHECK: the password is not shown
        self.assertEqual(User.objects.count(), 1)  # CHECK: one user was made
        self.assertEqual(Member.objects.count(), 1)  # CHECK: one member was made

    def test_duplicate_username_fails(self):  # The same username cannot be used twice
        self.client.post(self.url, self.data, format='json')  # PREPARE: maria registers the first time
        response = self.client.post(self.url, self.data, format='json')  # DO: send the same form again
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)  # CHECK: it was refused
        self.assertIn('username', response.data)  # CHECK: the error is about the username
        self.assertEqual(User.objects.count(), 1)  # CHECK: still only one maria

    def test_new_member_can_login(self):  # A new member can log in with the chosen password
        self.client.post(self.url, self.data, format='json')  # PREPARE: maria registers
        token_url = reverse('token_obtain_pair')  # The address of the login
        login_data = {'username': 'maria', 'password': 'Test12345!'}  # What maria shows at the desk
        response = self.client.post(token_url, login_data, format='json')  # DO: maria logs in
        self.assertEqual(response.status_code, status.HTTP_200_OK)  # CHECK: the login was accepted
        self.assertIn('access', response.data)  # CHECK: she got her card (the token)


class LoanPermissionTests(APITestCase):  # Tests about who can see and make loans
    def setUp(self):  # Build the stage before every test
        self.url = reverse('loan-list')  # The address of the loans
        self.giorgos = User.objects.create_user('giorgos', password='Test12345!')  # First user
        self.dimitris = User.objects.create_user('dimitris', password='Test12345!')  # Second user
        self.librarian = User.objects.create_user('anna', password='Test12345!', is_staff=True)  # The librarian
        member_g = Member.objects.create(user=self.giorgos, phone='690', address='Athens')  # Card of giorgos
        member_d = Member.objects.create(user=self.dimitris, phone='691', address='Volos')  # Card of dimitris
        author = Author.objects.create(name='Tolkien', birth_date='1892-01-03')  # A book needs an author
        book = Book.objects.create(title='The Hobbit', author=author)  # A loan needs a book
        self.loan_g = Loan.objects.create(book=book, member=member_g)  # Loan of giorgos
        self.loan_d = Loan.objects.create(book=book, member=member_d)  # Loan of dimitris

    def test_member_sees_only_own_loans(self):  # Giorgos must not see the loan of dimitris
        self.client.force_authenticate(user=self.giorgos)  # PREPARE: the robot is now giorgos
        response = self.client.get(self.url)  # DO: ask for the loans
        self.assertEqual(response.status_code, status.HTTP_200_OK)  # CHECK: he is allowed to ask
        self.assertEqual(response.data['count'], 1)  # CHECK: he sees only one loan
        self.assertEqual(response.data['results'][0]['loan_id'], self.loan_g.id)  # CHECK: it is his own

    def test_librarian_sees_all_loans(self):  # The librarian must see everything
        self.client.force_authenticate(user=self.librarian)  # PREPARE: the robot is now the librarian
        response = self.client.get(self.url)  # DO: ask for the loans
        self.assertEqual(response.data['count'], 2)  # CHECK: both loans are there

    def test_member_cannot_create_loan(self):  # Only the librarian gives books
        self.client.force_authenticate(user=self.giorgos)  # PREPARE: the robot is now giorgos
        response = self.client.post(self.url, {}, format='json')  # DO: try to make a loan
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)  # CHECK: he is not allowed
        self.assertEqual(Loan.objects.count(), 2)  # CHECK: no new loan was made
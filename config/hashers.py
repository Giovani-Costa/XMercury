from django.contrib.auth.hashers import BCryptPasswordHasher

class Blowfish8PasswordHasher(BCryptPasswordHasher):
    algorithm = "bcrypt"
    rounds = 8

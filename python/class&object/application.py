class Application:
    def _init_(self,application_name,category,company,app_size,no_of_users,rating):
        self.application_name=application_name
        self.category=category
        self.company=company
        self.app_size=app_size
        self.no_of_users=no_of_users
        self.rating = rating

    def logout(self):
        print("Thank you for using")

    def signup(self):
        print(f"Signup done , {self.application_name}")

    def login(self):
        print(f"Login Successfully , {self.application_name}")

    def info(self):
        print(f"Name : {self.application_name}\n"
              f"Category : {self.category}\n"
              f"Compnay : {self.company}\n"
              f"App Size : {self.app_size}\n"
              f"Total users : {self.no_of_users}\n"
              f"Rating : {self.rating}\n"
              f"------------------------")


app1 = Application("Instagram","social media","meta",60.66,1000000,4.4)
app2 = Application("Bgmi","Gaming","Tencent Games",1200,100000,5)
app1.info()
app2.info()
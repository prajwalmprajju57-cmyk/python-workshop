class aadhar:
    def __init__(self, name, aadhar_number, dob, finger_print,__retina):
        self.name = name
        self.aadhar_number = aadhar_number
        self.dob = dob
        self.finger_print = finger_print
        self.__retina = __retina

    def display_userData(self):
        print(self.name)
        print(self.aadhar_number)
        print(self.dob)
        print(self.finger_print)
        print(self.__retina)

    def getretina(self):
        return self.__retina


var = aadhar("prajju", "123456789", "1-12-2003", "jfskjdbjk", "brown")
var.display_userData()
retina_var=var.getretina()
print(retina_var)
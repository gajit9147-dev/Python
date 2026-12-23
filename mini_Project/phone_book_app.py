class Contact:

    phone_directory=[]

    def __init__(self, name, phone_number):
        self.name=name
        self.phone=phone_number
        Contact.phone_directory.append(self)

    def show_contact(self):
        return f"Name: {self.name}, Contacts {self.phone}"  

    @classmethod
    def show_all_contacts(cls):
        if len(cls.phone_directory) == 0:
            print("Detail are not found inside directory!")
        else:
            for contact in cls.phone_directory:
                print(contact.show_contact())

    @classmethod
    def search_contact(cls, search_name):

        for contact in cls.phone_directory:
            if contact.name.lower() == search_name.lower():
                return contact.show_contact()

        return f"No contact details found for {search_name}"


cont1=Contact("Ajeet", 9876543210)
cont2=Contact("Mohit",7878654321)
count3=Contact("Nihal",65789448497)
#print(Contact.phone_directory)
#Contact.show_all_contacts()
#print(cont2.show_contact)

print(Contact.search_contact("Ajeet"))
        
    


class MyName:
    """Опис класу / Документація
    """
    total_names = 0 #Class Variable
    
    def __init__(self, name=None) -> None:
         """Ініціалізація класу """
         self.name = name if name is not None else self.anonymous_user().name
         
         if not self.name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")
         
         self.name = self.name.capitalize()
         MyName.total_names += 1 #modify class variable
         self.my_id = self.total_names

    @property
    def whoami(self) -> str: 
        """Class property
        return: повертаємо імя 
        """
        return f"My name is {self.name}"
    
    @property
    def my_email(self) -> str:
        """Class property
        return: повертаємо емейл
        """
        return self.create_email()
    
    def create_email(self) -> str:
        """Instance method
        """
        return f"{self.name}@itcollege.lviv.ua"

    def count_letters(self):
        return len(self.name)
    
    @classmethod
    def anonymous_user(cls):
        """Classs method
        """
        return cls("Anonymous")
    
    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Static method
        """
        return f"You say: {message}"


print("Розпочинаємо створювати обєкти!")

names = ("Bohdan", "Marta", None, "Olha")
all_names = {name: MyName(name) for name in names}

for name, me in all_names.items():
    print(f"""{">*<"*20}
This is object: {me} 
This is object attribute: {me.name} / {me.my_id}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is {type(me.create_email)} call: {me.create_email()}
This is static {type(MyName.say_hello)} with defaults: {me.say_hello()} 
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>"*20}""")

print(f"We are done. We create {me.total_names} names! ??? Why {MyName.total_names}?")
print(MyName.say_hello("Hello, my name is Olha!"))
print("Кількість букв імені:", all_names["Olha"].count_letters())
print("Кількість імен у names:", len(names))
print("Кількість створених об'єктів:", MyName.total_names)
print("Велика літера:", MyName("olha").name)

try:
    MyName("Olha123")
except ValueError as e:
    print(e)
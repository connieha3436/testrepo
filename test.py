def greet(name):
    return f"Hello, {name}!"

def main():
    name = input("Enter your name: ")
    print(greet(name))

if __name__ == "__main__":
    main()

name = input("Enter your name: ")
print("Hello, " + name + "!")

age = int(input("How old are you? "))
color = input("What is your favorite color? ")

print("\n--- Your Info ---")
print("Name:", name)
print("Age:", age)
print("Favorite color:", color)

if age >= 18:
    print("You are an adult!")
else:
    print("You are under 18!")
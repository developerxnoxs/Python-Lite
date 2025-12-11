# PyLite Example: Classes

# Simple class
class Animal {
    fn init(self, name, sound) {
        self.name = name
        self.sound = sound
    }
    
    fn speak(self) {
        print(self.name, "says", self.sound)
    }
}

# Class with inheritance
class Dog : Animal {
    fn init(self, name) {
        self.name = name
        self.sound = "Woof!"
    }
    
    fn fetch(self) {
        print(self.name, "fetches the ball!")
    }
}

# Create instances
let cat = new Animal("Cat", "Meow!")
let dog = new Dog("Buddy")

# Use methods
cat.speak()
dog.speak()
dog.fetch()

# Calculator class example
class Calculator {
    fn init(self) {
        self.result = 0
    }
    
    fn add(self, x) {
        self.result += x
        return self.result
    }
    
    fn subtract(self, x) {
        self.result -= x
        return self.result
    }
    
    fn reset(self) {
        self.result = 0
    }
}

let calc = new Calculator()
print("\nCalculator:")
print("Add 10:", calc.add(10))
print("Add 5:", calc.add(5))
print("Subtract 3:", calc.subtract(3))

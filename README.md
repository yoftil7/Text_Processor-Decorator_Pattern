## Text Processor – Decorator Pattern

This project demonstrates the Decorator Design Pattern in Python using a simple text processing system.

The Decorator pattern lets us dynamically add behavior to objects without modifying their core implementation.

## Project Structure

text_processor/
│── text_processor.py # Base component + decorators
│── app.py # Example client code using decorators
│── README.md # Project documentation

# How It Works

TextProcessor (interface) → Defines a common .process(text) method.

PlainText (concrete component) → Returns the text unchanged.

TextDecorator (base decorator) → Wraps a TextProcessor and delegates processing.

UppercaseDecorator, ExclamationDecorator, ReverseDecorator (concrete decorators) →
Each adds extra behavior (uppercase, add "!", reverse) while still calling the wrapped component.

This makes it possible to compose behaviors at runtime:
from text_processor import PlainText, UppercaseDecorator, ReverseDecorator, ExclamationDecorator

base = PlainText()
processor = ExclamationDecorator(
ReverseDecorator(
UppercaseDecorator(base)
),
count=3
)

print(processor.process("hello")) # "OLLEH!!!"

# Running the Project

Clone the repo and enter the folder:
git clone https://github.com/<your-username>/text-processor-decorator.git
cd text-processor-decorator

Run the demo:
python3 app.py

# Example Output

HELLO, ALICE
Goodbye, BOB
OLLEH!!!
NICE!!

# Key Learning

The Decorator Pattern allows stacking multiple behaviors on top of an object.
You avoid subclass explosion (e.g., UppercaseReverseExclaimText).
Behaviors are modular and reusable.

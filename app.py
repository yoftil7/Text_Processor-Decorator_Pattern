from text_processor import TextProcessor, PlainText
from text_processor import UppercaseDecorator, ExclamationDecorator, ReverseDecorator


if __name__ == "__main__":
    base = PlainText()

    # Single decorator
    loud = UppercaseDecorator(base)
    print(loud.process("Hello, Alice"))  # -> "HELLO, ALICE"

    # Chain multiple decorators (inside-out application)
    fancy = ExclamationDecorator(ReverseDecorator(UppercaseDecorator(base)), count=3)
    print(fancy.process("hello"))  # base: "hello"
    # uppercase: "HELLO"
    # reverse: "OLLEH"
    # exclaim x3: "OLLEH!!!"

    # Another way: incremental wrapping
    processor = PlainText()
    processor = UppercaseDecorator(processor)
    processor = ExclamationDecorator(processor, 2)
    print(processor.process("nice"))  # "NICE!!"

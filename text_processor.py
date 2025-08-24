from abc import ABC, abstractmethod


# 1) Component interface
class TextProcessor(ABC):
    @abstractmethod
    def process(self, text: str) -> str:
        """Transform and return text."""
        raise NotImplementedError


# 2) Concrete component
class PlainText(TextProcessor):
    def process(self, text: str) -> str:
        return text


# 3) Base decorator (wraps a component)
class TextDecorator(TextProcessor):
    def __init__(self, component: TextProcessor):
        self._component = component

    def process(self, text: str) -> str:
        # Default: just delegate to the wrapped component
        return self._component.process(text)


# 4) Concrete decorators (add behavior before/after delegating)
class UppercaseDecorator(TextDecorator):
    def process(self, text: str) -> str:
        result = super().process(text)  # ask inner component to process first
        return result.upper()


class ExclamationDecorator(TextDecorator):
    def __init__(self, component: TextProcessor, count: int = 1):
        super().__init__(component)
        self._count = max(0, count)

    def process(self, text: str) -> str:
        result = super().process(text)
        return result + "!" * self._count


class ReverseDecorator(TextDecorator):
    def process(self, text: str) -> str:
        result = super().process(text)
        return result[::-1]

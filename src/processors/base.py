from abc import ABC, abstractmethod

class FileProcessor(ABC):
    """Base interface for all file processors."""
    
    @abstractmethod
    def validate(self, content: str) -> None:
        pass
        
    @abstractmethod
    def parse(self, content: str) -> int:
        pass

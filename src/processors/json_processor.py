import json
from .base import FileProcessor
from ..exceptions import EmptyContentError, InvalidFileContentError

class JsonProcessor(FileProcessor):
    
    def validate(self, content: str) -> None:
        if not content or not content.strip():
            raise EmptyContentError()
            
        try:
            parsed = json.loads(content)
            if not isinstance(parsed, list):
                raise InvalidFileContentError("Invalid JSON")
        except json.JSONDecodeError:
            raise InvalidFileContentError("Invalid JSON")
            
    def parse(self, content: str) -> int:
        # validate handles all exceptions, parse can safely load
        parsed = json.loads(content)
        return len(parsed)

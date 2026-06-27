import xml.etree.ElementTree as ET
from .base import FileProcessor
from ..exceptions import EmptyContentError, InvalidFileContentError

class XmlProcessor(FileProcessor):
    
    def validate(self, content: str) -> None:
        if not content or not content.strip():
            raise EmptyContentError()
            
        try:
            ET.fromstring(content)
        except ET.ParseError:
            raise InvalidFileContentError("Invalid XML")
            
    def parse(self, content: str) -> int:
        root = ET.fromstring(content)
        # Each direct child of the root element is counted as one record
        return len(root)

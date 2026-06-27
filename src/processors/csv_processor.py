import csv
from io import StringIO
from .base import FileProcessor
from ..exceptions import EmptyContentError, InvalidFileContentError

class CsvProcessor(FileProcessor):
    
    def validate(self, content: str) -> None:
        if not content or not content.strip():
            raise EmptyContentError()
            
    def parse(self, content: str) -> int:
        # Strip leading/trailing whitespaces, but don't clear completely empty lines if they were inside.
        content = content.strip()
        
        if not content:
            return 0
            
        reader = csv.reader(StringIO(content))
        rows = list(reader)
        
        if not rows:
            return 0
            
        # Total rows minus 1 for header
        count = len(rows) - 1
        return max(0, count)

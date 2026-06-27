from typing import Dict, Type
from ..processors.base import FileProcessor
from ..processors.csv_processor import CsvProcessor
from ..processors.json_processor import JsonProcessor
from ..processors.xml_processor import XmlProcessor
from ..exceptions import UnsupportedFileTypeError

class ProcessorFactory:
    """Instantiates the correct processor based on file type."""
    
    def __init__(self):
        self._processors: Dict[str, Type[FileProcessor]] = {}
        
        # Pre-register default supported types
        self.register("csv", CsvProcessor)
        self.register("json", JsonProcessor)
        self.register("xml", XmlProcessor)
        
    def register(self, file_type: str, processor_class: Type[FileProcessor]) -> None:
        self._processors[file_type.lower()] = processor_class
        
    def get_processor(self, file_type: str) -> FileProcessor:
        file_type = file_type.lower()
        processor_class = self._processors.get(file_type)
        
        if not processor_class:
            raise UnsupportedFileTypeError(file_type)
            
        return processor_class()

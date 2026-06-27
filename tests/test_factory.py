import pytest
from src.factory.processor_factory import ProcessorFactory
from src.processors.base import FileProcessor
from src.processors.csv_processor import CsvProcessor
from src.processors.json_processor import JsonProcessor
from src.processors.xml_processor import XmlProcessor
from src.exceptions import UnsupportedFileTypeError

def test_factory_get_existing_processors():
    factory = ProcessorFactory()
    
    assert isinstance(factory.get_processor("csv"), CsvProcessor)
    assert isinstance(factory.get_processor("json"), JsonProcessor)
    assert isinstance(factory.get_processor("xml"), XmlProcessor)

def test_factory_case_insensitivity():
    factory = ProcessorFactory()
    
    assert isinstance(factory.get_processor("CSV"), CsvProcessor)
    assert isinstance(factory.get_processor("JsOn"), JsonProcessor)

def test_factory_unsupported_type():
    factory = ProcessorFactory()
    
    with pytest.raises(UnsupportedFileTypeError, match="Unsupported file type: yaml"):
        factory.get_processor("yaml")

def test_factory_extensibility():
    factory = ProcessorFactory()
    
    # Create a dummy YAML processor
    class YamlProcessor(FileProcessor):
        def validate(self, content): pass
        def parse(self, content): return 42
        
    # Register the new processor
    factory.register("yaml", YamlProcessor)
    
    # Verify it can be retrieved
    processor = factory.get_processor("yaml")
    assert isinstance(processor, YamlProcessor)
    assert processor.parse("") == 42

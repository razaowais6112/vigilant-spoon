import pytest
from src.processors.xml_processor import XmlProcessor
from src.exceptions import EmptyContentError, InvalidFileContentError

@pytest.fixture
def processor():
    return XmlProcessor()

def test_xml_valid_parsing(processor):
    content = "<records><record><id>1</id></record><record><id>2</id></record></records>"
    assert processor.parse(content) == 2

def test_xml_empty_content_validation(processor):
    with pytest.raises(EmptyContentError, match="File content cannot be empty"):
        processor.validate("")

def test_xml_malformed_validation(processor):
    content = "<broken><xml"
    with pytest.raises(InvalidFileContentError, match="Invalid XML"):
        processor.validate(content)

def test_xml_no_children(processor):
    content = "<records></records>"
    processor.validate(content)
    assert processor.parse(content) == 0

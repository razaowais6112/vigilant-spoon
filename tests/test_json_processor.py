import pytest
from src.processors.json_processor import JsonProcessor
from src.exceptions import EmptyContentError, InvalidFileContentError

@pytest.fixture
def processor():
    return JsonProcessor()

def test_json_valid_parsing(processor):
    content = '[{"id":1}, {"id":2}]'
    assert processor.parse(content) == 2

def test_json_empty_content_validation(processor):
    with pytest.raises(EmptyContentError, match="File content cannot be empty"):
        processor.validate("")

def test_json_malformed_validation(processor):
    content = '{bad json}'
    with pytest.raises(InvalidFileContentError, match="Invalid JSON"):
        processor.validate(content)

def test_json_not_a_list_validation(processor):
    content = '{"id": 1}'
    with pytest.raises(InvalidFileContentError, match="Invalid JSON"):
        processor.validate(content)

def test_json_empty_array(processor):
    content = '[]'
    processor.validate(content)
    assert processor.parse(content) == 0

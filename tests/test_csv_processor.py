import pytest
from src.processors.csv_processor import CsvProcessor
from src.exceptions import EmptyContentError

@pytest.fixture
def processor():
    return CsvProcessor()

def test_csv_valid_parsing(processor):
    content = "id,name\n1,John\n2,Mary"
    assert processor.parse(content) == 2

def test_csv_empty_content_validation(processor):
    with pytest.raises(EmptyContentError, match="File content cannot be empty"):
        processor.validate("")
        
def test_csv_whitespace_content_validation(processor):
    with pytest.raises(EmptyContentError, match="File content cannot be empty"):
        processor.validate("   \n  ")

def test_csv_header_only_parsing(processor):
    content = "id,name"
    assert processor.parse(content) == 0

def test_csv_extra_whitespace_handling(processor):
    content = "\n\nid,name\n1,John\n2,Mary\n\n"
    # The splitlines inside csv reader and our strip will handle this gracefully
    # We should have 2 records.
    assert processor.parse(content) == 2

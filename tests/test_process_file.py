import pytest
from src.main import process_file
from src.exceptions import UnsupportedFileTypeError, EmptyContentError, InvalidFileContentError

def test_process_file_csv():
    assert process_file("csv", "id,name\n1,John") == {"record_count": 1}

def test_process_file_json():
    assert process_file("json", '[{"id":1}]') == {"record_count": 1}

def test_process_file_xml():
    assert process_file("xml", "<records><record></record></records>") == {"record_count": 1}

def test_process_file_unsupported_type():
    with pytest.raises(UnsupportedFileTypeError, match="Unsupported file type: yaml"):
        process_file("yaml", "something")

def test_process_file_empty_content():
    with pytest.raises(EmptyContentError, match="File content cannot be empty"):
        process_file("csv", "")

def test_process_file_invalid_content():
    with pytest.raises(InvalidFileContentError, match="Invalid JSON"):
        process_file("json", "{bad}")

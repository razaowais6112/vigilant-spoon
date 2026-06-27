class FileProcessingError(Exception):
    """Base exception for all file processing errors."""
    pass

class UnsupportedFileTypeError(FileProcessingError):
    """Raised when the requested file type is not supported."""
    def __init__(self, file_type: str):
        super().__init__(f"Unsupported file type: {file_type}")
        self.file_type = file_type

class EmptyContentError(FileProcessingError):
    """Raised when the file content is empty or contains only whitespace."""
    def __init__(self):
        super().__init__("File content cannot be empty")

class InvalidFileContentError(FileProcessingError):
    """Raised when the file content is malformed (e.g., invalid JSON/XML)."""
    def __init__(self, message: str):
        super().__init__(message)

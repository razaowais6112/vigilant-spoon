from typing import Dict
from .factory.processor_factory import ProcessorFactory
from .exceptions import FileProcessingError

# Global factory instance
_factory = ProcessorFactory()

def process_file(file_type: str, file_content: str) -> Dict[str, int]:
    """
    Process a file and return the record count.
    Raises exceptions for empty/invalid content or unsupported types.
    """
    processor = _factory.get_processor(file_type)
    processor.validate(file_content)
    
    count = processor.parse(file_content)
    return {"record_count": count}

if __name__ == "__main__":
    import argparse
    import sys
    from pathlib import Path

    parser = argparse.ArgumentParser(description="Process a file and return the record count.")
    parser.add_argument("file_path", nargs="?", help="Path to the file to process")
    parser.add_argument("--type", help="Override file type (e.g. csv, json, xml)")

    args = parser.parse_args()

    if args.file_path:
        path = Path(args.file_path)
        if not path.is_file():
            print(f"Error: File not found - {path}")
            sys.exit(1)
        
        file_type = args.type or path.suffix.lstrip('.').lower()
        if not file_type:
            print("Error: Could not infer file type from extension. Please specify --type.")
            sys.exit(1)
            
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            result = process_file(file_type, content)
            print(f"Result for {path.name}:")
            print(result)
        except Exception as e:
            print(f"Error processing file: {e}")
            sys.exit(1)
    else:
        # Example usage fallback
        print("No file specified. Running examples...\n")
        csv_input = "id,name\n1,John\n2,Mary"
        print("CSV Example:")
        print(process_file("csv", csv_input))
        
        json_input = '[{"id":1}, {"id":2}]'
        print("\nJSON Example:")
        print(process_file("json", json_input))
        
        xml_input = "<records><record><id>1</id></record><record><id>2</id></record></records>"
        print("\nXML Example:")
        print(process_file("xml", xml_input))

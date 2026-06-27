# File Processing Platform

A flexible and extensible file processing platform that receives files of different formats, validates, parses, and returns the record count.

## Setup Instructions

1. Clone or download the repository.
2. Ensure you have Python 3.8+ installed.
3. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Application

You can test the core functionality by running the `main.py` script directly.

### Running with custom files
You can pass the path to your own file via the command line:

```bash
# The system infers the file type from the extension
python -m src.main path/to/your/data.csv

# If your file has no extension, you can specify the type explicitly:
python -m src.main path/to/your/data --type json
```

### Running the examples
If you don't provide any arguments, the script will run hardcoded examples:
```bash
python -m src.main
```

Or you can import the `process_file` function in your own code:

```python
from src.main import process_file

result = process_file("csv", "id,name\n1,John\n2,Mary")
print(result)  # Output: {'record_count': 2}
```

## How to Execute Tests

To run the automated test suite covering valid cases, invalid cases, and edge cases:

```bash
# Run all tests
pytest -v

# Run with test coverage report
pytest --cov=src -v
```

## Design Patterns

This system uses the **Strategy Pattern** combined with the **Factory Pattern** to achieve high extensibility (following the Open/Closed Principle).

1. **Strategy Pattern**: The `FileProcessor` abstract base class defines a standard interface (`validate` and `parse`). Each file format (CSV, JSON, XML) is implemented as a concrete Strategy (`CsvProcessor`, `JsonProcessor`, `XmlProcessor`).
2. **Factory Pattern**: The `ProcessorFactory` instantiates the appropriate strategy based on the file type string.

### Adding New File Types

Adding a new format (e.g., YAML) is extremely simple and requires **zero modification to existing code**:
1. Create a `YamlProcessor` inheriting from `FileProcessor`.
2. Register it with the factory: `_factory.register("yaml", YamlProcessor)`.

## Application Workflow

```mermaid
sequenceDiagram
    participant User
    participant Main
    participant Factory as ProcessorFactory
    participant Processor as FileProcessor (Strategy)

    User->>Main: process_file(type, content)
    Main->>Factory: get_processor(type)
    
    alt Unsupported type
        Factory-->>Main: raise UnsupportedFileTypeError
        Main-->>User: throw error
    else Supported type
        Factory-->>Main: return Processor
        Main->>Processor: validate(content)
        
        alt Empty or Invalid
            Processor-->>Main: raise EmptyContentError / InvalidFileContentError
            Main-->>User: throw error
        else Valid content
            Processor-->>Main: valid
            Main->>Processor: parse(content)
            Processor-->>Main: return count
            Main-->>User: return {"record_count": count}
        end
    end
```

*(You can also view the static image version: `docs/application_workflow.png`)*
![Application Workflow](docs/application_workflow.png)

### Flowchart Representation

```mermaid
flowchart TD
    Start([Start: process_file]) --> CheckEmpty{Content Empty?}
    CheckEmpty -- Yes --> RaiseEmpty[Raise EmptyContentError]
    CheckEmpty -- No --> GetProcessor[Factory: get_processor]
    
    GetProcessor --> CheckType{Type Supported?}
    CheckType -- No --> RaiseUnsupported[Raise UnsupportedFileTypeError]
    CheckType -- Yes --> Validate[Processor: validate content]
    
    Validate --> CheckValid{Is Valid?}
    CheckValid -- No --> RaiseInvalid[Raise InvalidFileContentError]
    CheckValid -- Yes --> Parse[Processor: parse content]
    
    Parse --> Return[Return record count]
```

*(You can also view the static image version: `docs/flow_char_representation.png`)*
![Flowchart Representation](docs/flow_char_representation.png)

# vigilant-spoon

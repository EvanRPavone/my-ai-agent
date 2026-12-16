# Calculator Application

This is a command-line calculator application that evaluates mathematical expressions and returns results in a JSON format.

## Features
- Evaluates arithmetic expressions provided via command-line arguments
- Returns results in structured JSON format
- Handles errors such as invalid expressions or empty inputs
- Uses a modular structure with separate modules for calculation and output formatting

## Installation
The application requires Python 3.x and the `pkg` package. Clone the repository and ensure the `pkg` directory is present.

## Usage
Run the main script with an expression as an argument:

```bash
python main.py "<expression>"
```

Example:
```bash
python main.py "3 + 5 * 2"
```

Output:
```json
{"expression": "3 + 5 * 2", "result": 13}
```

## Examples
- **Addition**:
  ```bash
  python main.py "10 + 20"
  ```
  Output:
  ```json
  {"expression": "10 + 20", "result": 30}
  ```

- **Subtraction**:
  ```bash
  python main.py "15 - 7"
  ```
  Output:
  ```json
  {"expression": "15 - 7", "result": 8}
  ```

- **Division**:
  ```bash
  python main.py "20 / 4"
  ```
  Output:
  ```json
  {"expression": "20 / 4", "result": 5}
  ```

## Error Handling
- If no expression is provided, the app displays usage instructions.
- Invalid expressions (e.g., syntax errors) will result in an error message.

## Notes
- Ensure the `pkg` directory is properly set up for the application to function.
- The application assumes that the `Calculator` class and `format_json_output` function are correctly implemented in their respective modules.
# pattern-remover
A Python program that removes a specified pattern from a file.

## Usage
Follow the steps below to set up and run the program:

### 1. Clone the Repository
Clone the repository and navigate to the project directory:
```bash
git clone https://github.com/woodsj1206/pattern-remover.git
cd pattern-remover
```

### 2. Run the Script
Execute the main script:

#### Usage Example
```bash
python main.py --file_path "C:/Users/User/Desktop/test.txt" --pattern "[aeiouAEIOU]"
```

> [!NOTE]
> The program accepts the following command-line arguments:
> ```
> REQUIRED:
> --file_path FILE_PATH
>     Path to the input file that will be modified.
> 
> --pattern PATTERN
>     Regular expression used to identify text to remove from the file.
> ```

## Project Structure
The following shows the main file structure of the project with brief descriptions:
```
├── main.py                    # Run the project
```

## Development Environment
Tools and technologies used in the development of the project:
- Microsoft Visual Studio Code
- Python 3.13.7

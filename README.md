# Password Generator

This project is a flexible and extensible password generation tool built in Python. It provides a variety of password generation strategies to suit different security needs, from simple random strings to memorable passphrases.

## Features

* **Multiple Generator Types**:
    * **RandomGenerator**: Creates a random password of a specified length. You can customize it to include digits and symbols.
    * **MemorableGenerator**: Generates a memorable password by joining random words from the NLTK corpus with a separator.
    * **PinGenerator**: Creates a numeric PIN of a given length.
* **Abstract Base Class**: The `PasswordGenerator` ABC allows for easy extension with new password generation algorithms.
* **Customizable**: Each generator class has options to tailor the generated passwords to your specific requirements.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd password-generator
    ```

2.  **Install dependencies:**
    This project uses `nltk`. You can install it via pip:
    ```bash
    pip install nltk
    ```

## Usage

To use the password generators, you can import them from `src/main.py`. Here are some examples:

### Random Password

To generate a 12-character random password with digits and symbols:
```python
from src.main import RandomGenerator

r1 = RandomGenerator(12, digits=True, symbols=True)
password = r1.generate()
print(password)
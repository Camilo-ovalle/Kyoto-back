# Kyoto Back

Kyoto Back is a backend project designed to process PDF documents, extract their content, store the data in a database, and use it to train large language models (LLMs). This project leverages Python libraries such as `pdfplumber`, `FastAPI`, and `langchain` to provide a robust and scalable solution for document processing and AI model training.

## Features

- Extract text from PDF files.
- Store extracted data in a database for further processing.
- Retrieve stored data to train large language models (LLMs).
- Built with modern Python libraries and frameworks.

## Requirements

- **Python Version**: Python 3.9 or higher
- **Dependencies**: Listed in `requirements.txt`

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd kyoto_back
```

### 2. Create a Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python libraries listed in `requirements.txt`.

```bash
pip install -r requirements.txt
```

### 4. Run the Application

Start the FastAPI server to process PDF files and interact with the backend.

```bash
uvicorn app:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

## Usage

### Extracting Text from a PDF

1. Place your PDF file in the `uploads` directory.
2. The application will process the file and store its content in the database.

### Training the LLM

1. Use the `get_training_data()` function in `app.py` to retrieve stored data.
2. Feed the retrieved data into your LLM training pipeline.

### Example Workflow

```python
from app import get_training_data

# Retrieve data from the database
training_data = get_training_data()

# Use the data to train your LLM
# Example: Pass the data to a LangChain or Hugging Face model
```

## Project Structure

```
kyoto_back/
├── app.py               # Main application file
├── requirements.txt     # List of dependencies
├── uploads/             # Directory for PDF files
├── data.db              # SQLite database (auto-created)
└── README.md            # Project documentation
```

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request with your changes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Contact

For questions or support, please contact [your-email@example.com].

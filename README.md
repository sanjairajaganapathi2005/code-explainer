# Code Explainer & Converter 💡

An intelligent code analysis and conversion tool powered by Google's Gemini AI. This application helps developers understand code by providing line-by-line explanations and convert code between different programming languages.

## Features

- **Code Explanation**: Get detailed, line-by-line explanations of your code with focus on main logic and purpose
- **Code Conversion**: Convert code from one programming language to another with comments
- **Optimization Tips**: Receive practical suggestions for improving code clarity, efficiency, and robustness
- **Multiple Actions**: Choose to explain, convert, or do both simultaneously
- **User-Friendly Interface**: Clean Streamlit web interface for easy interaction

## Architecture

The project consists of two main components:

1. **FastAPI Backend** (`app.py`): RESTful API that handles code processing requests
2. **Streamlit Frontend** (`ui.py`, `stre_app.py`): Web interface for user interaction

## Prerequisites

- Python 3.9+
- Google Gemini API key
- Internet connection for API calls

## Installation

1. Clone the repository:
```bash
git clone https://github.com/sanjairajaganapathi2005/code-explainer.git
cd code-explainer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root and add your Gemini API key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

## Usage

### Option 1: Using the FastAPI Backend + Streamlit Frontend

1. **Start the FastAPI server:**
```bash
uvicorn app:app --reload --port 8000
```

2. **In a new terminal, start the Streamlit frontend:**
```bash
streamlit run ui.py
```

3. Open your browser and navigate to the Streamlit URL (usually `http://localhost:8501`)

### Option 2: Using the Standalone Streamlit App

```bash
streamlit run stre_app.py
```

## API Endpoints

### POST `/v1/process`

Process code with explanation, conversion, and optimization tips.

**Request Body:**
```json
{
  "action": "explain|convert|both",
  "code": "your_code_here",
  "lang": "source_language",
  "target_lang": "target_language" // required for convert action
}
```

**Response:**
```json
{
  "explanation": "Line-by-line code explanation",
  "converted_code": "Code converted to target language",
  "optimization_tips": "Practical improvement suggestions"
}
```

## Supported Languages

The application supports most popular programming languages including:
- Python
- JavaScript
- Java
- C++
- C#
- Go
- Rust
- TypeScript
- And many more...

## Configuration

### Environment Variables

- `GEMINI_API_KEY`: Your Google Gemini API key (required)

### Streamlit Configuration

The app uses a wide layout configuration for better code display and includes custom CSS styling for improved appearance.

## Project Structure

```
code-explainer/
├── app.py              # FastAPI backend server
├── ui.py               # Streamlit frontend (API client)
├── stre_app.py         # Standalone Streamlit app
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
└── .env               # Environment variables (create this)
```

## Dependencies

- **FastAPI**: Modern web framework for building APIs
- **Streamlit**: Framework for building data applications
- **google-generativeai**: Google's Gemini AI SDK
- **uvicorn**: ASGI server for FastAPI
- **requests**: HTTP library for API calls
- **python-dotenv**: Environment variable management

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Powered by Google's Gemini AI
- Built with Streamlit and FastAPI
- Created by [sanjairajaganapathi2005](https://github.com/sanjairajaganapathi2005)

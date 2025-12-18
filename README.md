# Blog Generation App

A Streamlit-powered web application that generates blog articles using AI. This app leverages LangChain and Ollama to create engaging, informative blog posts tailored to specific audiences.

## Features

- **AI-Powered Content Generation**: Uses the Phi-3 Mini language model via Ollama to generate high-quality blog content
- **Customizable Word Count**: Specify the desired length of your blog post
- **Target Audience Selection**: Choose from multiple audience types:
  - Common Audience
  - Researchers
  - Children
  - Professionals
- **User-Friendly Interface**: Clean and intuitive Streamlit UI
- **Quality Output**: Generated content is engaging, informative, and easy to read

## Requirements

- Python 3.8 or higher
- Ollama (with Phi-3 Mini model installed)
- Virtual environment (optional but recommended)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Blog Generation"
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv benv
   # On Windows:
   benv\Scripts\activate
   # On macOS/Linux:
   source benv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure Ollama is running**
   - Download and install [Ollama](https://ollama.ai)
   - Pull the Phi-3 Mini model:
     ```bash
     ollama pull phi3:mini
     ```
   - Start the Ollama service (it typically runs on `localhost:11434`)

## Usage

1. **Run the application**
   ```bash
   streamlit run app.py
   ```

2. **Access the web interface**
   - The app will open in your default browser at `http://localhost:8501`
   - Or navigate to that URL manually

3. **Generate a blog post**
   - Enter a topic for the blog post
   - Specify the desired number of words
   - Select your target audience
   - Click "Generate" to create your blog article

## Project Structure

```
Blog Generation/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── .gitignore         # Git ignore rules
└── benv/              # Python virtual environment (created on setup)
```

## Dependencies

- **streamlit**: Web app framework for creating interactive dashboards
- **langchain**: Framework for building applications with language models
- **langchain-core**: Core components of LangChain
- **langchain-community**: Community integrations for LangChain
- **langchain-ollama**: LangChain integration for Ollama

## Configuration

The application uses the following default settings:

- **Model**: Phi-3 Mini (via Ollama)
- **Temperature**: 0.7 (balanced between creativity and consistency)
- **Max Tokens**: 256 (controls maximum response length)

You can modify these settings in `app.py` if needed.

## Troubleshooting

### Issue: "Connection refused" error
- **Solution**: Ensure Ollama is running. Start it with the appropriate command for your OS.

### Issue: Model not found
- **Solution**: Pull the required model with `ollama pull phi3:mini`

### Issue: Application runs slowly
- **Solution**: This is normal for the first request. The model may take time to generate content. Subsequent requests should be faster.

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests to improve this project.

## Support

For issues, questions, or suggestions, please create an issue in the repository.

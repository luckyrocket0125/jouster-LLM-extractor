# LLM Knowledge Extractor

A Python application that uses OpenAI to analyze text and extract structured knowledge including summaries, topics, sentiment, and keywords.

## Features

- **Text Analysis**: Uses OpenAI GPT to generate summaries and extract metadata
- **Keyword Extraction**: Custom noun frequency analysis (not via LLM)
- **Structured Data**: Extracts title, topics, sentiment, and keywords
- **Database Storage**: SQLite database for persistence
- **Dual Interface**: Both REST API and web UI
- **Error Handling**: Robust handling of edge cases and API failures

## Quick Start

### Option 1: Docker (Recommended)

1. **Clone and Setup**:
   ```bash
   git clone <repository-url>
   cd jouster-LLM-extractor
   ```

2. **Set Environment Variables**:
   ```bash
   cp env.example .env
   # Edit .env and add your OpenAI API key
   ```

3. **Run with Docker Compose**:
   ```bash
   docker-compose up --build
   ```

4. **Access the Application**:
   - Web UI: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Option 2: Local Development

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Download spaCy Model** (for better keyword extraction):
   ```bash
   python -m spacy download en_core_web_sm
   ```

3. **Set Environment Variables**:
   ```bash
   export OPENAI_API_KEY="your_openai_api_key_here"
   ```

4. **Run the Application**:
   ```bash
   python main.py
   ```

5. **Access the Application**:
   - Web UI: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## API Endpoints

- `POST /analyze` - Analyze text and store results
- `GET /search?topic=xyz` - Search analyses by topic
- `GET /search?keyword=xyz` - Search analyses by keyword
- `GET /analyses` - Get all stored analyses
- `GET /` - Web interface

## Docker Commands

```bash
# Build and run with Docker Compose
docker-compose up --build

# Run in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Run with production nginx proxy
docker-compose --profile production up

# Build Docker image only
docker build -t llm-extractor .
```

## Project Structure

```
├── main.py              # Application entry point
├── api.py               # FastAPI application with endpoints
├── models.py            # Pydantic models
├── database.py          # SQLAlchemy database setup
├── llm_service.py       # OpenAI integration
├── keyword_extractor.py # Custom keyword extraction
├── config.py            # Configuration management
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker container definition
├── docker-compose.yml   # Docker Compose configuration
├── nginx.conf           # Nginx reverse proxy config
├── .dockerignore        # Docker ignore patterns
├── env.example          # Environment variables template
└── README.md           # This file
```

## Core Requirements Met

✅ **Input & Processing**: Accepts text, uses OpenAI for analysis  
✅ **Structured Data**: Extracts summary, title, topics, sentiment, keywords  
✅ **Keyword Extraction**: Custom noun frequency implementation  
✅ **Persistence**: SQLite database storage  
✅ **Dual Interface**: Both API and web UI  
✅ **Error Handling**: Empty input and API failure handling  

## Bonus Features

- **Docker Support**: Complete containerization with Docker Compose
- **Production Ready**: Nginx reverse proxy for production deployments
- **Modern Web UI**: Responsive design with real-time search
- **Comprehensive Error Handling**: Robust edge case management
- **Clean Architecture**: Modular code with type hints and documentation
- **Health Checks**: Built-in health monitoring
- **Security**: Non-root user in containers
# FlockWise

Smarter Records. Better Flocks. Stronger Farms.

FlockWise is an AI-powered poultry farm companion that helps poultry farmers manage farm records, monitor flock performance, and make better-informed decisions using their actual farm data.

## Features

- Farm and flock management
- Daily production record tracking
- Production analytics and insights
- AI-powered assistant for decision support
- Voice input capabilities (planned)

## Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and configure your API keys
4. Run the application: `streamlit run app.py`

## Development

This project follows a modular architecture:
- `config/`: Configuration and settings
- `src/`: Core application logic
- `ui/`: User interface components and pages
- `tests/`: Unit and integration tests
- `data/`: Sample data and database files

## Security

API keys should be stored in environment variables, never committed to version control.
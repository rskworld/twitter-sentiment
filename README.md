# Twitter Sentiment Analysis

A web application that analyzes the sentiment of tweets in real-time using Python, Flask, and the Twitter API.

## Features

- Real-time sentiment analysis of tweets
- Beautiful and responsive web interface
- Sentiment distribution visualization
- Word clouds for each sentiment category
- Export results to CSV
- Error handling and user feedback

## Prerequisites

- Python 3.8 or higher
- Twitter Developer Account (for API access)
- pip (Python package manager)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/rskworld/twitter-sentiment.git
   cd twitter-sentiment
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # On Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Copy `.env.example` to `.env`
   - Update the Twitter API credentials in the `.env` file
   ```bash
   cp .env.example .env
   ```

5. **Download NLTK data**
   ```bash
   python -c "import nltk; nltk.download(['punkt', 'stopwords', 'wordnet', 'omw-1.4'])"
   ```

## Configuration

Edit the `.env` file with your Twitter API credentials and other settings:

```
# Twitter API Credentials
TWITTER_API_KEY=your_api_key_here
TWITTER_API_SECRET=your_api_secret_here
TWITTER_ACCESS_TOKEN=your_access_token_here
TWITTER_ACCESS_TOKEN_SECRET=your_access_token_secret_here

# Flask Configuration
FLASK_ENV=development
FLASK_APP=app.py
SECRET_KEY=your-secret-key-here

# Application Settings
RESULTS_FOLDER=static/results
MAX_CONTENT_LENGTH=16777216  # 16MB in bytes
```

## Running the Application

1. **Start the development server**
   ```bash
   python run.py
   ```

2. **Access the application**
   Open your web browser and navigate to:
   ```
   http://localhost:5000
   ```

## Project Structure

```
twitter-sentiment/
├── app.py                 # Main application file
├── run.py                 # Application runner
├── twitter_sentiment.py   # Core sentiment analysis logic
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables
├── .gitignore            # Git ignore file
├── README.md             # This file
├── static/               # Static files (CSS, JS, images)
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── results/          # Generated analysis results
└── templates/            # HTML templates
    ├── base.html         # Base template
    ├── index.html        # Main page
    ├── 404.html          # 404 error page
    └── 500.html          # 500 error page
```

## How It Works

1. The application fetches tweets using the Twitter API based on the user's search query.
2. The text of each tweet is preprocessed (cleaned, tokenized, etc.).
3. Sentiment analysis is performed on the preprocessed text.
4. Results are visualized using charts and word clouds.
5. Users can download the full analysis as a CSV file.

## Troubleshooting

- **Twitter API Rate Limits**: The free tier of the Twitter API has rate limits. If you exceed these limits, you may need to wait before making additional requests.
- **Authentication Errors**: Ensure your Twitter API credentials in the `.env` file are correct.
- **Missing Dependencies**: Run `pip install -r requirements.txt` to ensure all dependencies are installed.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Molla Samser**  
Email: help@rskworld.in  
Website: [rskworld.in](https://rskworld.in)  
Phone: +91 9330539277

---

*This project is for educational purposes only. Please use it responsibly and in compliance with Twitter's Terms of Service.*

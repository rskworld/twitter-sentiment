import os
from flask import Flask, render_template, request, jsonify, send_from_directory
from twitter_sentiment import TwitterSentimentAnalyzer
from datetime import datetime
import os
from dotenv import load_dotenv

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/results'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create upload folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Load environment variables
load_dotenv()

# Initialize analyzer
analyzer = TwitterSentimentAnalyzer()

# Author information
AUTHOR_INFO = {
    'name': 'Molla Samser',
    'email': 'help@rskworld.in',
    'website': 'https://rskworld.in',
    'phone': '+91 9330539277',
    'project_name': 'Twitter Sentiment Analysis'
}

@app.route('/')
def home():
    return render_template('index.html', author=AUTHOR_INFO)

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        query = request.form.get('query', '').strip()
        if not query:
            return jsonify({'error': 'Search query cannot be empty'}), 400
            
        # Generate a unique filename for results
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        result_prefix = f"{query.lower().replace(' ', '_')}_{timestamp}"
        
        # Fetch and analyze tweets
        tweets_df = analyzer.fetch_tweets(query, count=100)
        if tweets_df.empty:
            return jsonify({'error': 'No tweets found. Please try a different search term.'}), 404
            
        analyzed_df = analyzer.analyze_sentiment(tweets_df)
        
        # Save results
        csv_filename = f"{result_prefix}_results.csv"
        csv_path = os.path.join(app.config['UPLOAD_FOLDER'], csv_filename)
        analyzed_df.to_csv(csv_path, index=False)
        
        # Generate visualizations
        img_paths = analyzer.visualize_sentiment(analyzed_df, result_prefix)
        
        # Prepare response
        response = {
            'status': 'success',
            'query': query,
            'tweet_count': len(analyzed_df),
            'results_file': f'/results/{csv_filename}',
            'visualizations': [f'/results/{os.path.basename(img)}' for img in img_paths]
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/results/<filename>')
def results(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html', author=AUTHOR_INFO), 404

@app.errorhandler(500)
def server_error(e):
    return render_template('500.html', author=AUTHOR_INFO), 500

if __name__ == '__main__':
    app.run(debug=True)

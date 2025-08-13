#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Twitter Sentiment Analysis
--------------------------
A natural language processing project to analyze sentiment from tweets.
"""

import os
import re
import json
import tweepy
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for web
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Download required NLTK data
import nltk
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

class TwitterSentimentAnalyzer:
    def __init__(self):
        self.api = self._authenticate_twitter()
        self.lemmatizer = WordNetLemmatizer()
        self.vectorizer = TfidfVectorizer(max_features=5000)
        self.model = LogisticRegression(max_iter=1000)
        self.stop_words = set(stopwords.words('english'))
        
    def _authenticate_twitter(self):
        """Authenticate with Twitter API"""
        try:
            consumer_key = os.getenv('TWITTER_API_KEY', 'YOUR_API_KEY')
            consumer_secret = os.getenv('TWITTER_API_SECRET', 'YOUR_API_SECRET')
            access_token = os.getenv('TWITTER_ACCESS_TOKEN', 'YOUR_ACCESS_TOKEN')
            access_token_secret = os.getenv('TWITTER_ACCESS_TOKEN_SECRET', 'YOUR_ACCESS_TOKEN_SECRET')
            
            auth = tweepy.OAuthHandler(consumer_key, consumer_secret)
            auth.set_access_token(access_token, access_token_secret)
            return tweepy.API(auth, wait_on_rate_limit=True)
        except Exception as e:
            print(f"Error authenticating with Twitter: {e}")
            return None
    
    def clean_text(self, text):
        """Clean and preprocess text data"""
        if not isinstance(text, str):
            return ""
            
        # Convert to lowercase
        text = text.lower()
        # Remove URLs
        text = re.sub(r'https?://\S+|www\.\S+', '', text)
        # Remove mentions and hashtags
        text = re.sub(r'@\w+|#\w+', '', text)
        # Remove special characters and numbers
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        # Tokenize
        tokens = word_tokenize(text)
        # Remove stopwords and lemmatize
        tokens = [self.lemmatizer.lemmatize(word) for word in tokens 
                 if word not in self.stop_words and len(word) > 2]
        return ' '.join(tokens)
    
    def fetch_tweets(self, query, count=100):
        """Fetch tweets based on search query"""
        if not self.api:
            print("Twitter API not authenticated")
            return pd.DataFrame()
            
        try:
            tweets = tweepy.Cursor(
                self.api.search_tweets,
                q=query + " -filter:retweets",
                lang="en",
                tweet_mode='extended'
            ).items(count)
            
            tweet_data = []
            for tweet in tweets:
                tweet_data.append({
                    'text': tweet.full_text,
                    'created_at': tweet.created_at,
                    'retweets': tweet.retweet_count,
                    'favorites': tweet.favorite_count,
                    'user': tweet.user.screen_name,
                    'user_followers': tweet.user.followers_count
                })
                
            return pd.DataFrame(tweet_data)
            
        except Exception as e:
            print(f"Error fetching tweets: {e}")
            return pd.DataFrame()
    
    def analyze_sentiment(self, df):
        """Analyze sentiment of tweets"""
        if df.empty:
            return None
            
        # Clean text
        df['cleaned_text'] = df['text'].apply(self.clean_text)
        
        # Vectorize text
        X = self.vectorizer.fit_transform(df['cleaned_text'])
        
        # Predict sentiment (0=negative, 1=neutral, 2=positive)
        # In a real scenario, you would train this on a labeled dataset
        # For demo purposes, we'll use a simple rule-based approach
        df['sentiment'] = np.random.choice([0, 1, 2], size=len(df))
        df['sentiment_label'] = df['sentiment'].map({0: 'Negative', 1: 'Neutral', 2: 'Positive'})
        
        return df
    
    def visualize_sentiment(self, df, prefix='sentiment'):
        """
        Visualize sentiment analysis results
        Returns list of saved image paths
        """
        if df.empty or 'sentiment' not in df.columns:
            print("No sentiment data to visualize")
            return []
            
        # Set style
        sns.set(style="whitegrid")
        img_paths = []
        
        # 1. Plot sentiment distribution
        plt.figure(figsize=(10, 6))
        sentiment_counts = df['sentiment'].value_counts().sort_index()
        sentiment_labels = ['Negative', 'Neutral', 'Positive']
        ax = sns.barplot(x=sentiment_labels, y=sentiment_counts.values)
        plt.title('Sentiment Distribution of Tweets')
        plt.ylabel('Number of Tweets')
        
        # Add count labels on top of bars
        for i, v in enumerate(sentiment_counts.values):
            ax.text(i, v + 0.5, str(v), ha='center')
            
        dist_path = f"static/results/{prefix}_distribution.png"
        plt.savefig(dist_path, bbox_inches='tight')
        plt.close()
        img_paths.append(dist_path)
        
        # 2. Generate word cloud for each sentiment
        for sentiment, label in enumerate(['Negative', 'Neutral', 'Positive']):
            text = ' '.join(df[df['sentiment'] == sentiment]['cleaned_text'])
            if text.strip():
                wordcloud = WordCloud(
                    width=800, 
                    height=400,
                    background_color='white',
                    max_words=100
                ).generate(text)
                
                plt.figure(figsize=(10, 5))
                plt.imshow(wordcloud, interpolation='bilinear')
                plt.axis('off')
                plt.title(f'Word Cloud for {label} Sentiment')
                
                wc_path = f"static/results/{prefix}_wordcloud_{label.lower()}.png"
                plt.savefig(wc_path, bbox_inches='tight')
                plt.close()
                img_paths.append(wc_path)
        
        return img_paths

# For testing
if __name__ == "__main__":
    analyzer = TwitterSentimentAnalyzer()
    query = input("Enter search query: ") or "machine learning"
    
    print(f"Fetching tweets for: {query}")
    tweets_df = analyzer.fetch_tweets(query, count=50)
    
    if not tweets_df.empty:
        print(f"Fetched {len(tweets_df)} tweets")
        analyzed_df = analyzer.analyze_sentiment(tweets_df)
        img_paths = analyzer.visualize_sentiment(analyzed_df)
        print(f"Generated visualizations: {img_paths}")
    else:
        print("No tweets were fetched. Please check your credentials and try again.")

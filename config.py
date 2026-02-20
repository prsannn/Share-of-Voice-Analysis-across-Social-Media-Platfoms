import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for the SoV analysis project."""
    
    # YouTube API
    YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')
    
    # Twitter API
    TWITTER_BEARER_TOKEN = os.getenv('TWITTER_BEARER_TOKEN')
    TWITTER_API_KEY = os.getenv('TWITTER_API_KEY')
    TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET')
    TWITTER_ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN')
    TWITTER_ACCESS_TOKEN_SECRET = os.getenv('TWITTER_ACCESS_TOKEN_SECRET')
    
    # Instagram API
    INSTAGRAM_ACCESS_TOKEN = os.getenv('INSTAGRAM_ACCESS_TOKEN')
    INSTAGRAM_APP_ID = os.getenv('INSTAGRAM_APP_ID')
    INSTAGRAM_APP_SECRET = os.getenv('INSTAGRAM_APP_SECRET')
    INSTAGRAM_BUSINESS_USER_ID = os.getenv('INSTAGRAM_BUSINESS_USER_ID')
    INSTAGRAM_REQUESTS_PER_MINUTE = int(os.getenv('INSTAGRAM_REQUESTS_PER_MINUTE', 30))
    INSTAGRAM_MAX_RETRIES = int(os.getenv('INSTAGRAM_MAX_RETRIES', 3))
    
    # Reddit API
    REDDIT_CLIENT_ID = os.getenv('REDDIT_CLIENT_ID')
    REDDIT_CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET')
    REDDIT_USER_AGENT = os.getenv('REDDIT_USER_AGENT', 'SoV-Analysis-Bot/1.0')
    
    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///sov_analysis.db')
    
    # Analysis thresholds
    MIN_VIEW_THRESHOLD = int(os.getenv('MIN_VIEW_THRESHOLD', 10000))
    MIN_ENGAGEMENT_THRESHOLD = int(os.getenv('MIN_ENGAGEMENT_THRESHOLD', 100))
    ANALYSIS_DAYS_BACK = int(os.getenv('ANALYSIS_DAYS_BACK', 30))
    
    # Brand keywords for Atomberg and competitors
    BRAND_KEYWORDS = {
        'atomberg': ['atomberg', 'atomberg fans', 'atomberg appliances', 'atomberg smart fan'],
        'competitors': [
            'havells', 'bajaj', 'orient', 'usha', 'crompton', 'philips', 'panasonic',
            'havells fans', 'bajaj fans', 'orient fans', 'usha fans', 'crompton fans'
        ]
    }

    # Fuzzy brand match threshold (0-100)
    BRAND_MATCH_THRESHOLD = int(os.getenv('BRAND_MATCH_THRESHOLD', 80))
    
    # Platform weights for SoV calculation
    PLATFORM_WEIGHTS = {
        'youtube': 0.6,
        'reddit': 0.4
    }
    
    # Engagement metrics weights
    ENGAGEMENT_WEIGHTS = {
        'views': 0.4,
        'likes': 0.25,
        'comments': 0.2,
        'shares': 0.15
    }

    # SoV component weights for composite score (mention, engagement, positive voice)
    SOV_COMPONENT_WEIGHTS = {
        'mention': float(os.getenv('SOV_WEIGHT_MENTION', 0.33)),
        'engagement': float(os.getenv('SOV_WEIGHT_ENGAGEMENT', 0.34)),
        'positive': float(os.getenv('SOV_WEIGHT_POSITIVE', 0.33)),
    }

    # Scheduling
    DAILY_PULL_HOUR = os.getenv('DAILY_PULL_HOUR', '02:30')  # HH:MM in 24h
    ENABLE_WEEKLY_PULL = os.getenv('ENABLE_WEEKLY_PULL', 'true').lower() in {'1', 'true', 'yes'}
    WEEKLY_PULL_DAY = os.getenv('WEEKLY_PULL_DAY', 'sunday').lower()  # monday..sunday
    WEEKLY_PULL_HOUR = os.getenv('WEEKLY_PULL_HOUR', '03:00')

    # Logging
    LOG_JSON = os.getenv('LOG_JSON', 'false').lower() in {'1', 'true', 'yes'}

    # Alerts
    PRIMARY_BRAND = os.getenv('PRIMARY_BRAND', 'atomberg')
    ALERT_SENTIMENT_DROP_PCT = float(os.getenv('ALERT_SENTIMENT_DROP_PCT', 10.0))  # percent points
    ALERT_SOV_DROP_PCT = float(os.getenv('ALERT_SOV_DROP_PCT', 10.0))              # percent points
    ALERT_NEGATIVE_SPIKE_PCT = float(os.getenv('ALERT_NEGATIVE_SPIKE_PCT', 10.0))  # percent points
    ALERT_TEST_MODE = os.getenv('ALERT_TEST_MODE', 'true').lower() in {'1', 'true', 'yes'}
    SMTP_HOST = os.getenv('SMTP_HOST')
    SMTP_PORT = int(os.getenv('SMTP_PORT', '587'))
    SMTP_USER = os.getenv('SMTP_USER')
    SMTP_PASS = os.getenv('SMTP_PASS')
    ALERT_EMAIL_TO = os.getenv('ALERT_EMAIL_TO')
    SLACK_WEBHOOK_URL = os.getenv('SLACK_WEBHOOK_URL')

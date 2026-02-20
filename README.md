# Atomberg Share of Voice (SoV) Analysis Project

## 🎯 Project Overview

The Atomberg SoV Analysis Project is a comprehensive social media monitoring and analysis system designed to track and calculate the Share of Voice (SoV) for Atomberg and its competitors across multiple social media platforms. The system automatically collects social media posts, analyzes sentiment, calculates engagement metrics, and provides real-time SoV insights to help understand brand positioning in the market.

## 🧠 Project Logic & Architecture

### Core Workflow
1. **Data Collection**: Automated scraping from YouTube and Reddit APIs
2. **Content Processing**: Brand detection, sentiment analysis, and engagement calculation
3. **SoV Computation**: Multi-dimensional scoring using mentions, engagement, and sentiment
4. **Real-time Reporting**: Terminal-based output with current snapshot analysis
5. **Keyword Insights**: Multi-dimensional analysis across keyword categories and competitors

### System Architecture
```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   API Sources   │───▶│  Data Pipeline   │───▶│  SoV Engine    │
│ (YouTube/Reddit)│    │ (Collection &    │    │ (Calculation &  │
└─────────────────┘    │  Processing)     │    │  Analysis)      │
                       └──────────────────┘    └─────────────────┘
                                │                       │
                                ▼                       ▼
                       ┌──────────────────┐    ┌─────────────────┐
                       │   Database       │    │   Terminal      │
                       │ (SQLite Storage) │    │   Output        │
                       └──────────────────┘    └─────────────────┘
```

## 📊 Mathematical Formulas & SoV Calculation

### Share of Voice (SoV) Formula
The SoV is calculated using a weighted composite score combining three key components:

```
Composite SoV = (w₁ × Mention Share) + (w₂ × Engagement Share) + (w₃ × Positive Sentiment Share)
```

Where:
- **w₁ = 0.33** (Mention weight)
- **w₂ = 0.34** (Engagement weight) 
- **w₃ = 0.33** (Positive sentiment weight)

### Individual Component Calculations

#### 1. Mention Share
```
Mention Share = Brand Mentions / Total Mentions in Category
```

#### 2. Engagement Share
```
Engagement Score = (Views × 0.4) + (Likes × 0.25) + (Comments × 0.2) + (Shares × 0.15)
Engagement Share = Brand Engagement Score / Total Engagement Score
```

#### 3. Positive Sentiment Share
```
Positive Share = Positive Mentions / Total Mentions
```

### Platform Weighted Overall SoV
```
Overall SoV = Σ(Platform Weight × Platform SoV)
```

Current platform weights:
- YouTube: 0.6 (60%)
- Reddit: 0.4 (40%)

## 🚀 Tech Stack

### Core Technologies
- **Python 3.13+**: Main programming language
- **SQLAlchemy 2.0**: Database ORM and management
- **SQLite**: Lightweight database for local storage

### API Integrations
- **YouTube Data API v3**: Video content and engagement metrics
- **Reddit PRAW**: Reddit posts and community data
- **Google Cloud Platform**: YouTube API authentication

### Data Processing & Analysis
- **NLTK/TextBlob**: Natural language processing and sentiment analysis
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations

### Development & Testing
- **Pytest**: Unit testing framework
- **Black**: Code formatting
- **Flake8**: Linting and code quality

## ✨ Unique & Appealing Features

### 🔍 **Intelligent Brand Detection**
- Fuzzy string matching for brand identification
- Configurable brand keywords and aliases
- Automatic competitor mapping

### 🔑 **Multi-Keyword Market Insights**
- **Comprehensive Keyword Analysis**: Covers "Atomberg fan", "BLDC ceiling fan", "energy efficient fan", "silent ceiling fan", "Orient Aeroquiet"
- **Category-Based Insights**: Organized analysis across technology, efficiency, noise control, and competitor segments
- **Trending Topic Detection**: Identifies emerging and declining keyword trends
- **Strategic Recommendations**: Actionable insights for brand positioning and content strategy
- **Competitive Intelligence**: Detailed analysis of competitor presence across keyword categories

### 📈 **Real-time SoV Calculation**
- Live computation without historical persistence
- Multi-dimensional scoring (mentions, engagement, sentiment)
- Platform-weighted aggregation

### 🎯 **Smart Content Filtering**
- Configurable view thresholds
- Engagement-based relevance scoring
- Duplicate content detection

### 📱 **Multi-Platform Support**
- YouTube: Video content and engagement metrics
- Reddit: Community discussions and sentiment
- Extensible architecture for additional platforms

### 🚫 **No Time-Series Complexity**
- Current snapshot analysis only
- No historical data aggregation
- Simplified and focused insights

## 🧪 Testing & Code Examples

### Running the Project

#### 1. **Basic SoV Analysis (YouTube + Reddit)**
```bash
# Activate virtual environment
source my_venv/bin/activate

# Run orchestrator with current data
python3 -m scripts.orchestrator --run-once --since-days=30 --platforms=youtube,reddit --print-sov --no-report -v
```

#### 2. **YouTube Only Analysis**
```bash
python3 -m scripts.orchestrator --run-once --since-days=30 --platforms=youtube --print-sov --no-report -v
```

#### 3. **Reddit Only Analysis**
```bash
python3 -m scripts.orchestrator --run-once --since-days=30 --platforms=reddit --print-sov --no-report -v
```

### Environment Setup
```bash
# Copy environment template
cp env_example.txt .env

# Edit .env with your API keys
YOUTUBE_API_KEY="your_youtube_api_key"
REDDIT_CLIENT_ID="your_reddit_client_id"
REDDIT_CLIENT_SECRET="your_reddit_client_secret"
MIN_VIEW_THRESHOLD=0
DATABASE_URL="sqlite:///sov_analysis.db"
```

### Key Code Snippets

#### SoV Calculation Core Logic
```python
# From modules/sov_calculator.py
def calculate_and_store(session, since: Optional[datetime] = None, persist: bool = False) -> Dict:
    """Compute per-platform, per-brand SoV components."""
    
    # Only process YouTube and Reddit platforms
    if r.platform.lower() not in ['youtube', 'reddit']:
        continue
        
    # Calculate engagement score
    engagement_sum = (
        (r.sum_views or 0) * engagement_w.get("views", 0.4)
        + (r.sum_likes or 0) * engagement_w.get("likes", 0.25)
        + (r.sum_comments or 0) * engagement_w.get("comments", 0.2)
        + (r.sum_shares or 0) * engagement_w.get("shares", 0.15)
    )
    
    # Composite SoV calculation
    composite = (
        mention_weight * mention_share
        + engagement_weight * engagement_share
        + positive_weight * positive_share
    )
```

#### Brand Detection Logic
```python
# From config.py
BRAND_KEYWORDS = {
    'atomberg': ['atomberg', 'atomberg fans', 'atomberg appliances', 'atomberg smart fan'],
    'competitors': [
        'havells', 'bajaj', 'orient', 'usha', 'crompton', 'philips', 'panasonic',
        'havells fans', 'bajaj fans', 'orient fans', 'usha fans', 'crompton fans'
    ]
}
```

#### Platform Configuration
```python
# From config.py
PLATFORM_WEIGHTS = {
    'youtube': 0.6,  # 60% weight
    'reddit': 0.4    # 40% weight
}

SOV_COMPONENT_WEIGHTS = {
    'mention': 0.33,      # 33% weight
    'engagement': 0.34,   # 34% weight
    'positive': 0.33      # 33% weight
}
```

## 🔮 Future Improvements & Roadmap

### Phase 1: Enhanced Analytics
- **Sentiment Trend Analysis**: Track sentiment changes over time
- **Competitor Benchmarking**: Compare performance against industry standards
- **Alert System**: Real-time notifications for significant SoV changes
- **Multi-Keyword Insights**: Comprehensive analysis across keyword categories

### Phase 2: Platform Expansion
- **Instagram Integration**: Stories and post analysis
- **Twitter/X Support**: Tweet sentiment and engagement
- **LinkedIn Business**: Professional content analysis

### Phase 3: Advanced Features
- **AI-Powered Insights**: Machine learning for trend prediction
- **Custom Dashboards**: Web-based visualization interface
- **API Endpoints**: RESTful API for external integrations
- **Real-time Streaming**: Live data processing and updates

### Phase 4: Enterprise Features
- **Multi-tenant Support**: Multiple brand management
- **Advanced Reporting**: Custom report generation
- **Data Export**: CSV, JSON, and API integrations
- **Performance Optimization**: Caching and query optimization

## 📁 Project Structure

```
Atomberg_project/
├── config.py                 # Configuration and API keys
├── requirements.txt          # Python dependencies
├── modules/                  # Core analysis modules
│   ├── sov_calculator.py    # SoV calculation engine
│   ├── youtube_analyzer.py  # YouTube API integration
│   ├── reddit_analyzer.py   # Reddit API integration
│   ├── sentiment_analyzer.py # Sentiment analysis
│   └── keyword_insights_analyzer.py # Multi-keyword market insights
├── scripts/                  # Execution scripts
│   ├── orchestrator.py      # Main orchestration logic
│   ├── scheduler.py         # Automated scheduling
│   └── run_keyword_insights.py # Keyword insights analysis script
├── database/                 # Database models and management
│   └── models.py            # SQLAlchemy models
├── tests/                    # Unit tests
└── logs/                     # Application logs
```

## 🎉 Getting Started

1. **Clone and Setup**: Install dependencies and configure environment
2. **API Keys**: Obtain YouTube and Reddit API credentials
3. **Configuration**: Update `.env` file with your settings
4. **Run Analysis**: Execute orchestrator for immediate insights
5. **Schedule**: Set up automated daily/weekly analysis

## 🔑 Using the Keyword Insights Analyzer

The new Keyword Insights Analyzer provides comprehensive analysis across multiple keyword categories:

### **Quick Start**
```bash
# Run the keyword insights analysis script
python scripts/run_keyword_insights.py

# Or use the module directly in your code
from modules.keyword_insights_analyzer import KeywordInsightsAnalyzer

analyzer = KeywordInsightsAnalyzer()
report = analyzer.generate_keyword_report(days_back=30)
print(report)
```

### **Key Features**
- **Multi-Keyword Analysis**: Analyzes "Atomberg fan", "BLDC ceiling fan", "energy efficient fan", "silent ceiling fan", "Orient Aeroquiet"
- **Category-Based Insights**: Technology, efficiency, noise control, and competitor segments
- **Trending Detection**: Identifies emerging and declining topics
- **Strategic Recommendations**: Actionable insights for brand strategy
- **Competitive Intelligence**: Detailed competitor analysis across categories

### **Generated Reports**
- Comprehensive keyword category analysis
- Competitive positioning insights
- Trending topic identification
- Strategic recommendations
- Platform performance analysis

## 📞 Support & Contribution

This project is designed for brand monitoring and competitive analysis. For questions, improvements, or contributions, please refer to the project documentation or create an issue in the repository.

## 📊 Current SoV Results for Atomberg

### Latest Analysis Results (30-day period)

#### 🎯 **Overall Performance**
- **Atomberg**: 0.039 (3.9% overall SoV)
- **Atomberg Smart Fan**: 0.076 (7.6% overall SoV)
- **Atomberg Appliances**: 0.023 (2.3% overall SoV)
- **Atomberg Fans**: 0.008 (0.8% overall SoV)

#### 📺 **YouTube Platform Performance**
- **Atomberg**: mention=0.073, engagement=0.005, positive=0.097, composite=0.058
- **Atomberg Smart Fan**: mention=0.037, engagement=0.000, positive=0.050, composite=0.029
- **Atomberg Appliances**: mention=0.043, engagement=0.009, positive=0.061, composite=0.037
- **Atomberg Fans**: mention=0.016, engagement=0.000, positive=0.023, composite=0.013

#### 💬 **Reddit Platform Performance**
- **Atomberg**: mention=0.014, engagement=0.004, positive=0.013, composite=0.010
- **Atomberg Smart Fan**: mention=0.120, engagement=0.161, positive=0.157, composite=0.146
- **Atomberg Appliances**: mention=0.001, engagement=0.002, positive=0.000, composite=0.001
- **Atomberg Fans**: mention=0.001, engagement=0.002, positive=0.000, composite=0.001

### 🏆 **Key Insights**
- **Best Performing Brand Variant**: Atomberg Smart Fan leads with 7.6% overall SoV
- **Platform Strength**: Reddit shows stronger engagement for Atomberg Smart Fan (0.146 composite)
- **YouTube Opportunity**: Atomberg has good mention share (0.073) but low engagement (0.005)
- **Competitive Position**: Atomberg Smart Fan ranks 7th overall, ahead of major competitors like Havells and Usha

### 📈 **Competitive Landscape**
**Top 5 Overall SoV:**
1. Bajaj: 19.2%
2. Orient: 10.8%
3. Orient Fans: 8.9%
4. Philips: 8.7%
5. Havells: 7.7%

**Atomberg's Position**: 7th place with Atomberg Smart Fan (7.6%)

## 🔍 **Keyword Insights Analysis Results**

### **Latest Analysis Results (30-day period)**

#### 📊 **Overall Performance Summary**
- **Total Mentions**: 139 across all platforms
- **Analysis Period**: Last 30 days
- **Platforms Analyzed**: YouTube, Reddit, Instagram, Twitter

#### 🎯 **Top Performing Keyword Categories**

**1. Atomberg Brand*
- **Total Mentions**: 46 (YouTube: 45, Reddit: 1)
- **Total Engagement**: 208,129
- **Sentiment Distribution**: 90% positive (9 positive, 0 neutral, 1 negative)
- **Average Sentiment Score**: 0.607

**2. BLDC Technology**
- **Total Mentions**: 40 (YouTube: 40)
- **Total Engagement**: 337,801
- **Sentiment Distribution**: 100% positive (6 positive, 0 neutral, 0 negative)
- **Average Sentiment Score**: 0.997

**3. General Ceiling Fans**
- **Total Mentions**: 27 (YouTube: 24, Reddit: 3)
- **Total Engagement**: 5,776,208
- **Sentiment Distribution**: 100% positive (10 positive, 0 neutral, 0 negative)

#### 🏆 **Competitive Analysis by Category**

**Market Share Distribution:**
- **Orient**: 24.7% - 44.0% (strongest in competitor-specific category)
- **Havells**: 16.0% - 33.3% (strong in noise control)
- **Bajaj**: 10.1% - 14.4%
- **Crompton**: 16.0% - 24.1%
- **Usha**: 10.3% - 12.0%

#### 📈 **Trending Insights**

**Emerging Topics:**
- **BLDC ceiling fan**: +5,600% growth
- **Ceiling fan**: +2,571% growth

**Platform Performance:**
- **YouTube**: 680 mentions, Average Views: 74,238
- **Reddit**: 1,383 mentions, Average Score: 595
- **Instagram**: 16 mentions
- **Twitter**: 16 mentions

#### ⚠️ **Strategic Recommendations**

1. **Monitor Orient Aeroquiet** - Strong market presence (44% in competitor category)
2. **Leverage BLDC Technology** - High engagement and positive sentiment
3. **Focus on YouTube** - Highest engagement platform for Atomberg content
4. **Energy Efficiency Messaging** - Opportunity to expand in this category

#### 📋 **Generated Reports**
The analysis creates comprehensive reports for different time periods:
- `keyword_insights_7days_[user].txt` - 7-day analysis
- `keyword_insights_30days_[user].txt` - 30-day analysis  
- `keyword_insights_90days_[user].txt` - 90-day analysis

---

**Built with ❤️ for comprehensive brand intelligence and market analysis**



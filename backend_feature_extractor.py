"""
Feature Extractor Module
Extracts cybersecurity-focused features from email text, URLs, and patterns.
"""

import re
import string
import tldextract
from collections import Counter
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from bs4 import BeautifulSoup
import enchant
import numpy as np

# Download NLTK resources
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('omw-1.4', quiet=True)

class EmailFeatureExtractor:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
        self.urgent_keywords = [
            'urgent', 'immediately', 'asap', 'expire', 'expiring', 'suspended',
            'blocked', 'restricted', 'verify', 'confirm', 'update', 'action required',
            'respond', 'click here', 'click this', 'account', 'password', 'login',
            'security', 'unauthorized', 'violation', 'fraud', 'alert', 'warning',
            'invoice', 'payment', 'refund', 'prize', 'winner', 'congratulations',
            'claim', 'free', 'offer', 'discount', 'limited time', 'act now'
        ]
        self.phishing_phrases = [
            'verify your account', 'update your password', 'confirm your identity',
            'your account has been', 'click the link below', 'urgent notice',
            'final warning', 'immediate action', 'reset your password',
            'restore access', 'unusual activity', 'suspicious activity',
            'enable macros', 'download this file', 'open the attachment',
            'tax refund', 'lottery winner', 'you have won', 'congratulations you',
            'irs compliance', 'security team', 'fraud prevention'
        ]
        self.spell_checker = enchant.Dict("en_US")
        
    def clean_html(self, text):
        """Remove HTML tags and decode entities."""
        if text is None:
            return ""
        soup = BeautifulSoup(str(text), 'html.parser')
        text = soup.get_text()
        text = re.sub(r'\n+', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def extract_urls(self, text):
        """Extract all URLs from text."""
        url_pattern = r'https?://[^\s<>"]+|www\.[^\s<>"]+'
        urls = re.findall(url_pattern, text)
        return urls
    
    def extract_email_addresses(self, text):
        """Extract email addresses from text."""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        return emails
    
    def get_url_features(self, text):
        """Extract features from URLs found in email."""
        urls = self.extract_urls(text)
        features = {
            'num_links': len(urls),
            'num_unique_domains': 0,
            'ip_url_count': 0,
            'shortener_count': 0,
            'suspicious_tld_count': 0,
            'avg_url_length': 0,
            'has_ip_url': 0,
            'has_shortener': 0,
            'has_suspicious_tld': 0,
            'max_subdomains': 0
        }
        
        if not urls:
            return features
            
        shorteners = ['bit.ly', 'tinyurl', 'goo.gl', 't.co', 'ow.ly', 'buff.ly', 'lnkd.in']
        suspicious_tlds = ['xyz', 'top', 'club', 'gq', 'ml', 'cf', 'ga', 'tk', 'live', 'click', 'loan']
        
        domains = set()
        max_subdomains = 0
        
        for url in urls:
            try:
                extracted = tldextract.extract(url)
                domain = f"{extracted.domain}.{extracted.suffix}"
                domains.add(domain)
                
                # Check for IP address URL
                if re.match(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', extracted.domain):
                    features['ip_url_count'] += 1
                    features['has_ip_url'] = 1
                
                # Check for URL shortener
                for short in shorteners:
                    if short in url.lower():
                        features['shortener_count'] += 1
                        features['has_shortener'] = 1
                        break
                
                #
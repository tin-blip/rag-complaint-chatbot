"""
Simple Data Loader for CFPB complaints
"""

import pandas as pd
import os
import re

class CFPBDataLoader:
    def init(self, raw_dir="data/raw", processed_dir="data/processed"):
        self.raw_dir = raw_dir
        self.processed_dir = processed_dir
        
        # Create directories
        os.makedirs(raw_dir, exist_ok=True)
        os.makedirs(processed_dir, exist_ok=True)
        
        # File paths
        self.csv_path = os.path.join(raw_dir, 'complaints.csv')
        
        print("✅ DataLoader initialized")
        print(f"   Looking for: {self.csv_path}")
        
        if os.path.exists(self.csv_path):
            size = os.path.getsize(self.csv_path) / (1024**3)
            print(f"   ✅ Found complaints.csv ({size:.2f} GB)")
        else:
            print(f"   ❌ complaints.csv not found!")
    
    def load_csv(self, nrows=None):
        """Load CSV data"""
        if not os.path.exists(self.csv_path):
            raise FileNotFoundError(f"CSV not found at: {self.csv_path}")
        
        print(f"📂 Loading CSV...")
        df = pd.read_csv(self.csv_path, nrows=nrows)
        print(f"✅ Loaded {len(df):,} rows")
        return df


def clean_text(text):
    """Clean text"""
    if pd.isna(text) or not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s\.]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def preprocess_dataframe(df, product_col='Product', narrative_col='Consumer complaint narrative'):
    """Simple preprocessing"""
    print("\n🔄 Preprocessing...")
    print(f"   Start: {len(df):,} rows")
    
    # Filter for target products
    targets = ['Credit Card', 'Personal Loan', 'Savings Account', 'Money Transfer']
    pattern = '|'.join(targets)
    mask = df[product_col].str.contains(pattern, na=False, case=False)
    df = df[mask].copy()
    print(f"   After product filter: {len(df):,}")
    
    # Remove empty narratives
    df = df[df[narrative_col].notna()]
    print(f"   After removing empty: {len(df):,}")
    
    # Clean
    df['cleaned_narrative'] = df[narrative_col].apply(clean_text)
    df['narrative_length'] = df['cleaned_narrative'].str.len()
    df = df[df['narrative_length'] > 20]
    print(f"   Final: {len(df):,}")
    
    return df
"""API Quota Manager for handling rate limits"""

import time
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Optional

class QuotaManager:
    """Manage API quotas and rate limiting"""
    
    def __init__(self, quota_file: str = "data/quota_status.json"):
        self.quota_file = Path(quota_file)
        self.quota_file.parent.mkdir(parents=True, exist_ok=True)
        self.quota_data = self.load_quota_data()
    
    def load_quota_data(self) -> Dict:
        """Load quota data from file"""
        if self.quota_file.exists():
            try:
                with open(self.quota_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        
        return {
            "requests_today": 0,
            "tokens_today": 0,
            "last_reset": datetime.now().isoformat(),
            "quota_exceeded": False,
            "retry_after": None
        }
    
    def save_quota_data(self):
        """Save quota data to file"""
        with open(self.quota_file, 'w') as f:
            json.dump(self.quota_data, f, indent=2)
    
    def is_quota_available(self) -> bool:
        """Check if API quota is available"""
        # Reset daily counters if needed
        last_reset = datetime.fromisoformat(self.quota_data["last_reset"])
        if datetime.now() - last_reset > timedelta(days=1):
            self.quota_data["requests_today"] = 0
            self.quota_data["tokens_today"] = 0
            self.quota_data["last_reset"] = datetime.now().isoformat()
            self.quota_data["quota_exceeded"] = False
            self.quota_data["retry_after"] = None
            self.save_quota_data()
        
        # Check if we're in a retry period
        if self.quota_data["retry_after"]:
            retry_time = datetime.fromisoformat(self.quota_data["retry_after"])
            if datetime.now() < retry_time:
                return False
            else:
                self.quota_data["retry_after"] = None
                self.quota_data["quota_exceeded"] = False
                self.save_quota_data()
        
        return not self.quota_data["quota_exceeded"]
    
    def record_quota_exceeded(self, retry_seconds: int = 60):
        """Record that quota was exceeded"""
        self.quota_data["quota_exceeded"] = True
        self.quota_data["retry_after"] = (datetime.now() + timedelta(seconds=retry_seconds)).isoformat()
        self.save_quota_data()
    
    def record_successful_request(self, tokens_used: int = 0):
        """Record a successful API request"""
        self.quota_data["requests_today"] += 1
        self.quota_data["tokens_today"] += tokens_used
        self.save_quota_data()
    
    def get_status(self) -> Dict:
        """Get current quota status"""
        return {
            "quota_available": self.is_quota_available(),
            "requests_today": self.quota_data["requests_today"],
            "tokens_today": self.quota_data["tokens_today"],
            "quota_exceeded": self.quota_data["quota_exceeded"],
            "retry_after": self.quota_data["retry_after"]
        }

def check_api_status():
    """Check current API status"""
    manager = QuotaManager()
    status = manager.get_status()
    
    print("🔍 API Quota Status")
    print("=" * 30)
    print(f"Quota Available: {'✅ Yes' if status['quota_available'] else '❌ No'}")
    print(f"Requests Today: {status['requests_today']}")
    print(f"Tokens Today: {status['tokens_today']}")
    
    if status['quota_exceeded']:
        print(f"⏳ Retry After: {status['retry_after']}")
    
    return status

if __name__ == "__main__":
    check_api_status()
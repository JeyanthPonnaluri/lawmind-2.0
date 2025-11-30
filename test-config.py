"""Test configuration loading"""

try:
    from configs import settings, agent_config
    print("✅ Configuration loaded successfully!")
    print(f"Google API Key: {'*' * 20 if settings.google_api_key else 'Not set'}")
    print(f"Gemini Model: {settings.gemini_model}")
    print(f"Streamlit Port: {settings.streamlit_port}")
    print(f"Agent Config Keys: {list(agent_config.keys())}")
except Exception as e:
    print(f"❌ Configuration error: {e}")
    print("\nTry fixing your .env file or run:")
    print("  copy .env.example .env")
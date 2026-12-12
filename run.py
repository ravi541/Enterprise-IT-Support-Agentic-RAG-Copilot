from app.core.config import get_settings

settings = get_settings()

print(f"App Name: {settings.app_name}")
print(f"Top K: {settings.top_k}")
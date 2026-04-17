"""Rate Limiting — Sliding window per API key"""
import time
from collections import defaultdict, deque
from fastapi import HTTPException

# Store request timestamps per key
_rate_windows: dict[str, deque] = defaultdict(deque)

def check_rate_limit(key: str, limit: int = 20, window_seconds: int = 60):
    """
    Check if request is within rate limit.
    
    Args:
        key: User/API key identifier
        limit: Max requests per window
        window_seconds: Time window in seconds
    
    Raises:
        HTTPException(429) if limit exceeded
    """
    now = time.time()
    window = _rate_windows[key]
    
    # Remove old timestamps outside window
    while window and window[0] < now - window_seconds:
        window.popleft()
    
    # Check limit
    if len(window) >= limit:
        raise HTTPException(
            status_code=429,
            detail=f"Rate limit exceeded: {limit} req/{window_seconds}s",
            headers={"Retry-After": str(window_seconds)},
        )
    
    # Add current request
    window.append(now)

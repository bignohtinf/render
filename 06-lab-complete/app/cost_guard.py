"""Cost Guard — Track and limit spending"""
import time
from datetime import datetime
from fastapi import HTTPException

# Track daily spending
_daily_cost = 0.0
_cost_reset_day = datetime.now().strftime("%Y-%m-%d")

def check_and_record_cost(
    input_tokens: int,
    output_tokens: int,
    daily_budget_usd: float = 5.0
) -> float:
    """
    Check budget and record cost.
    
    Args:
        input_tokens: Number of input tokens
        output_tokens: Number of output tokens
        daily_budget_usd: Daily budget limit
    
    Returns:
        Cost in USD
    
    Raises:
        HTTPException(503) if budget exceeded
    """
    global _daily_cost, _cost_reset_day
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Reset if new day
    if today != _cost_reset_day:
        _daily_cost = 0.0
        _cost_reset_day = today
    
    # Check budget
    if _daily_cost >= daily_budget_usd:
        raise HTTPException(
            status_code=503,
            detail=f"Daily budget exhausted (${daily_budget_usd}). Try tomorrow.",
        )
    
    # Calculate cost (OpenAI pricing)
    # Input: $0.00015 per 1K tokens
    # Output: $0.0006 per 1K tokens
    cost = (input_tokens / 1000) * 0.00015 + (output_tokens / 1000) * 0.0006
    
    _daily_cost += cost
    return cost

def get_daily_cost() -> float:
    """Get current daily cost"""
    return _daily_cost

def reset_daily_cost():
    """Reset daily cost (for testing)"""
    global _daily_cost, _cost_reset_day
    _daily_cost = 0.0
    _cost_reset_day = datetime.now().strftime("%Y-%m-%d")

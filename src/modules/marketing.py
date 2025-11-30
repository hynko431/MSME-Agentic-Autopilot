from typing import List, Dict, Any

def generate_marketing_campaign(business_profile: str, goal: str, audience: str) -> List[Dict[str, str]]:
    """
    Generates marketing campaign variants.
    MVP: Uses templates. In real version, would call LLM.
    
    Args:
        business_profile: Description of the business.
        goal: Campaign goal (e.g., "clear stock", "new arrival").
        audience: Target audience.
        
    Returns:
        List of campaign variants.
    """
    variants = []
    
    # Template 1: Urgent/Sale
    variants.append({
        "type": "Urgent",
        "headline": f"Flash Sale! {goal} - Limited Time Only!",
        "body": f"Hey {audience}, we are having a special event to {goal}. Don't miss out on our best deals of the season.",
        "cta": "Shop Now"
    })
    
    # Template 2: Value/Benefit
    variants.append({
        "type": "Value",
        "headline": f"Discover the Best for {audience}",
        "body": f"We know you love quality. That's why we're excited to help you {goal} with our latest collection.",
        "cta": "Learn More"
    })
    
    # Template 3: Exclusive
    variants.append({
        "type": "Exclusive",
        "headline": f"Exclusive Offer for our VIPs",
        "body": f"As a valued customer, we want you to be the first to {goal}. Check out what we have in store just for you.",
        "cta": "Claim Offer"
    })
    
    return variants

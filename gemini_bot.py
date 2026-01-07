def get_response(user_query, system_prompt):
    """
    Fallback bot that returns default sample answers for waste management queries.
    """

    # Convert to lowercase for easier matching
    q = user_query.lower()

    if "hazardous" in q:
        return "Hazardous wastes are substances that can harm human health or the environment."
    elif "compost" in q:
        return "Composting is the process of turning organic waste like food scraps and garden waste into nutrient-rich soil."
    elif "recycl" in q:
        return "Recyclable waste includes materials like paper, cardboard, plastics, and metals, which can be collected and processed to make new products."
    elif "segreg" in q:
        return "Waste segregation is separating waste into categories like wet waste, dry waste, recyclables, and hazardous waste for proper disposal and recycling."
    else:
        # Default response if query is unknown
        return "Sorry, I don’t have an answer for that. Please ask about waste segregation, recycling, composting, or hazardous waste."

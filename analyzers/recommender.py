def evaluate_card(card_data_list):
    recommendations = []

    for card in card_data_list:
        drop_percent = round(((card["avg_price"] - card["price"]) / card["avg_price"]) * 100, 2)

        if drop_percent >= 20:
            recommendation = "BUY"
            hold_type = "Short-term"
            timeframe = "1–3 months"
            reason = "Deep discount detected. Strong buy opportunity."
        elif drop_percent >= 10:
            recommendation = "WATCHLIST"
            hold_type = "Mid-term"
            timeframe = "3–6 months"
            reason = "Moderate discount. Potential upside."
        else:
            recommendation = "IGNORE"
            hold_type = "Long-term"
            timeframe = "6–12+ months"
            reason = "No undervaluation. Wait for a better entry point."

        recommendations.append({
            "name": card["name"],
            "price": card["price"],
            "avg_price": card["avg_price"],
            "source": card["source"],
            "deal_score": drop_percent,
            "recommendation": recommendation,
            "hold_type": hold_type,
            "timeframe": timeframe,
            "reason": reason
        })

    return recommendations

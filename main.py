from marketplaces import tcgplayer, ebay, amazon
from analyzers import recommender

def main():
    print("📈 Welcome to Poke-Invest-Bot!")
    card_name = input("🔍 Enter the name of the Pokémon card: ").strip()

    # Fetch mock data from each marketplace
    tcg_data = tcgplayer.get_card_price(card_name)
    ebay_data = ebay.get_card_price(card_name)
    amazon_data = amazon.get_card_price(card_name)

    all_data = [tcg_data, ebay_data, amazon_data]

    # Get investment analysis
    recommendations = recommender.evaluate_card(all_data)

    # Print results
    print(f"\n📊 Price comparison for '{card_name}':\n")
    for rec in recommendations:
        print(f"🛒 {rec['source']}: ${rec['price']:.2f} (Avg: ${rec['avg_price']:.2f})")
        print(f"📉 Undervaluation: {rec['deal_score']}%")
        print(f"📌 Recommendation: {rec['recommendation']}")
        print(f"⏳ Hold Type: {rec['hold_type']} | Timeframe: {rec['timeframe']}")
        print(f"🧠 Reason: {rec['reason']}\n")

if __name__ == "__main__":
    main()

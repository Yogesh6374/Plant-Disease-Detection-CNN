"""
========================================================
ASAP AI - Agricultural Smart Advisory Platform
Rule-Based Advisory System for Plant Diseases
========================================================
Provides recommendations for:
- Fertilizer usage
- Water management
- Soil condition
- Climate precautions
- Pollution control
========================================================
"""

# ===================== ADVISORY DATABASE =====================

ADVISORY_RULES = {

    # ==================== APPLE DISEASES ====================

    "Apple Scab": {
        "fertilizer": "Apply balanced NPK fertilizer (10-10-10). Add calcium-based foliar spray to strengthen cell walls. Avoid excess nitrogen which promotes succulent growth susceptible to infection.",
        "water": "Water at the base of trees, avoid overhead irrigation. Ensure proper drainage. Water early morning to allow foliage to dry during the day.",
        "soil": "Maintain soil pH between 6.0-7.0. Add organic compost to improve soil structure. Ensure good drainage to prevent waterlogging.",
        "climate": "Apple scab thrives in cool, wet spring weather (15-20°C). Monitor humidity levels closely. Remove fallen leaves in autumn to reduce spore sources.",
        "pollution": "Use fungicides like Captan or Myclobutanil only when necessary. Consider organic alternatives like sulfur-based sprays. Practice Integrated Pest Management (IPM)."
    },

    "Apple Black Rot": {
        "fertilizer": "Use potassium-rich fertilizer to strengthen plant immunity. Avoid excessive nitrogen. Apply foliar micronutrient sprays containing zinc and boron.",
        "water": "Maintain consistent watering schedule. Avoid water stress which weakens the tree. Do not wet the canopy during irrigation.",
        "soil": "Keep soil well-drained. Remove mummified fruits from the ground. Apply mulch around tree base to prevent soil splash.",
        "climate": "Disease develops in warm, humid conditions. Prune trees for good air circulation. Remove dead wood and cankers promptly.",
        "pollution": "Apply fungicide sprays during early season. Use copper-based organic fungicides. Remove and destroy infected plant material."
    },

    "Apple Cedar Rust": {
        "fertilizer": "Apply balanced fertilizer in early spring. Use phosphorus-rich formulas to promote root health. Supplement with iron if leaves show chlorosis.",
        "water": "Water deeply but infrequently. Avoid overhead watering. Maintain consistent soil moisture during growing season.",
        "soil": "Ensure slightly acidic soil (pH 6.0-6.5). Improve drainage with organic matter. Avoid planting near cedar or juniper trees.",
        "climate": "Rust spores spread during warm, wet spring weather. Remove nearby juniper hosts if possible. Monitor weather forecasts for infection periods.",
        "pollution": "Apply protective fungicides before infection periods. Use myclobutanil or propiconazole. Minimize chemical use through resistant variety selection."
    },

    # ==================== CORN DISEASES ====================

    "Corn Cercospora Leaf Spot": {
        "fertilizer": "Apply nitrogen at recommended rates - avoid excess. Use split nitrogen applications. Ensure adequate potassium levels for disease resistance.",
        "water": "Maintain adequate irrigation during grain fill. Avoid water stress. Use drip irrigation where possible to reduce leaf wetness.",
        "soil": "Practice crop rotation (2-3 year cycle). Incorporate crop residue thoroughly. Maintain good soil organic matter levels.",
        "climate": "Disease favors warm, humid conditions (25-30°C). Monitor fields during prolonged wet periods. Plant early to avoid peak disease pressure.",
        "pollution": "Apply foliar fungicides (strobilurin-based) at first sign. Use resistant hybrids to reduce chemical dependency. Scout fields regularly for early detection."
    },

    "Corn Common Rust": {
        "fertilizer": "Ensure balanced nutrition with adequate potassium. Apply foliar zinc spray if deficient. Maintain proper nitrogen levels without excess.",
        "water": "Irrigate based on crop needs. Avoid excessive overhead irrigation. Morning irrigation is preferred to allow leaf drying.",
        "soil": "Rotate crops to break disease cycle. Maintain soil fertility through organic amendments. Good soil drainage is essential.",
        "climate": "Rust develops in cool to moderate temperatures (15-25°C) with high humidity. Plant resistant hybrids. Monitor weather patterns for rust-favorable conditions.",
        "pollution": "Apply fungicides (triazoles or strobilurins) if disease threshold is reached. Use resistant varieties as primary defense. Follow IPM guidelines."
    },

    "Corn Northern Leaf Blight": {
        "fertilizer": "Apply balanced NPK fertilizer. Ensure adequate potassium for natural disease resistance. Avoid late-season nitrogen that extends green tissue susceptibility.",
        "water": "Maintain consistent moisture without overwatering. Avoid prolonged leaf wetness. Use furrow or drip irrigation when possible.",
        "soil": "Rotate with non-host crops (soybeans, wheat). Till crop residue to reduce inoculum. Maintain soil organic matter above 3%.",
        "climate": "Favored by moderate temperatures (18-27°C) and heavy dew. Plant resistant hybrids. Ensure proper plant spacing for air circulation.",
        "pollution": "Apply foliar fungicides at early tassel stage if needed. Use azoxystrobin or propiconazole. Prioritize resistant hybrids over chemical control."
    },

    # ==================== GRAPE DISEASES ====================

    "Grape Black Rot": {
        "fertilizer": "Apply balanced vineyard fertilizer in early spring. Use calcium sprays to strengthen berry skin. Avoid excessive vigor from over-fertilization.",
        "water": "Use drip irrigation to keep foliage dry. Water deeply but less frequently. Ensure good drainage in vineyard rows.",
        "soil": "Maintain soil pH 5.5-6.5. Add organic matter for improved structure. Ensure excellent drainage - avoid low-lying wet areas.",
        "climate": "Disease thrives in warm, humid weather (21-27°C). Prune for open canopy and air circulation. Remove mummified berries and infected canes during dormant season.",
        "pollution": "Apply protectant fungicides (mancozeb, captan) before bloom. Use systemic fungicides (myclobutanil) during critical periods. Practice canopy management to reduce chemical needs."
    },

    "Grape Esca (Black Measles)": {
        "fertilizer": "Maintain balanced nutrition. Avoid stress from nutrient deficiency. Apply micronutrient foliar sprays (Mn, Zn, B) if needed.",
        "water": "Avoid water stress - maintain consistent moisture. Do not overwater. Regulate irrigation carefully during ripening.",
        "soil": "Ensure well-drained soil. Avoid wounding roots during cultivation. Maintain healthy soil microbiome with compost additions.",
        "climate": "Symptoms often appear during hot, dry periods following rain. Protect pruning wounds during wet weather. Delayed pruning can reduce infection risk.",
        "pollution": "No effective chemical cure exists. Focus on prevention through wound protection. Use biological control agents like Trichoderma species. Remove severely infected vines."
    },

    "Grape Leaf Blight": {
        "fertilizer": "Apply potassium-rich fertilizer for leaf health. Ensure adequate magnesium levels. Use foliar feeding during active growth.",
        "water": "Avoid overhead irrigation. Water in the morning. Maintain proper vine spacing for air movement.",
        "soil": "Improve drainage. Maintain proper pH (6.0-6.5). Apply mulch to prevent soil splash onto lower leaves.",
        "climate": "Monitor humidity levels closely. Ensure good air circulation through proper training systems. Remove infected leaves promptly.",
        "pollution": "Apply copper-based fungicides preventatively. Use organic sulfur sprays. Minimize chemical use through cultural practices."
    },

    # ==================== POTATO DISEASES ====================

    "Potato Early Blight": {
        "fertilizer": "Apply balanced NPK with emphasis on potassium. Ensure adequate calcium and magnesium. Avoid nitrogen deficiency which increases susceptibility.",
        "water": "Use drip irrigation to minimize leaf wetness. Avoid overhead watering. Maintain consistent soil moisture - avoid drought stress.",
        "soil": "Rotate potatoes with non-solanaceous crops for 3+ years. Maintain soil pH 5.5-6.5. Incorporate organic matter for healthy soil biology.",
        "climate": "Disease favors warm temperatures (24-29°C) with alternating wet and dry periods. Monitor older leaves first as they are most susceptible. Ensure adequate plant spacing.",
        "pollution": "Apply protectant fungicides (chlorothalonil, mancozeb) preventatively. Use resistant varieties when available. Remove volunteer potato plants and crop debris."
    },

    "Potato Late Blight": {
        "fertilizer": "Reduce nitrogen fertilizer to prevent excessive foliage growth. Use phosphorus and potassium-rich formulations. Apply calcium to strengthen cell walls.",
        "water": "Avoid excess irrigation - do not overwater. Use drip irrigation systems. Water early morning so foliage dries quickly. Ensure fields have proper drainage.",
        "soil": "Ensure well-drained soil - waterlogged conditions increase risk dramatically. Hill potatoes properly to protect tubers. Rotate with non-host crops for minimum 3 years.",
        "climate": "High humidity (>90%) and cool temperatures (10-20°C) dramatically increase risk. Monitor weather forecasts for blight-favorable conditions. Destroy volunteer plants and cull piles.",
        "pollution": "Reduce chemical pesticide usage - use targeted applications only. Apply fungicides (metalaxyl, mancozeb) preventatively during high-risk periods. Consider copper-based organic alternatives."
    },

    # ==================== TOMATO DISEASES ====================

    "Tomato Bacterial Spot": {
        "fertilizer": "Apply balanced fertilizer. Avoid excess nitrogen. Use calcium supplements to strengthen plant tissues.",
        "water": "Avoid overhead watering. Use drip irrigation. Water at base of plants early in the morning.",
        "soil": "Rotate crops - avoid planting tomatoes after peppers. Use pathogen-free transplants. Maintain proper soil drainage.",
        "climate": "Disease favors warm, wet conditions. Ensure good air circulation between plants. Avoid working in fields when plants are wet.",
        "pollution": "Copper-based bactericides can provide some control. Use disease-free certified seed. Practice strict sanitation - remove infected plants immediately."
    },

    "Tomato Early Blight": {
        "fertilizer": "Use potassium-rich fertilizer to boost immunity. Apply calcium supplements. Maintain balanced nutrition - avoid nitrogen excess.",
        "water": "Avoid overwatering - maintain consistent moisture. Use mulch to prevent soil splash. Water at plant base, not overhead.",
        "soil": "Maintain good drainage and soil structure. Rotate tomatoes with non-solanaceous crops for 2-3 years. Remove crop debris after harvest.",
        "climate": "Monitor humidity levels - disease thrives in humid conditions (24-29°C). Ensure adequate plant spacing. Stake or cage plants for air circulation.",
        "pollution": "Avoid excessive pesticide use - apply only when needed. Use chlorothalonil or mancozeb preventatively. Consider organic options like copper sprays and neem oil."
    },

    "Tomato Late Blight": {
        "fertilizer": "Apply phosphorus-rich fertilizer for root strength. Use potassium to enhance natural defenses. Avoid heavy nitrogen which promotes dense canopy.",
        "water": "Minimize leaf wetness period. Use drip irrigation exclusively. Never water in evening. Ensure rapid drainage after rain.",
        "soil": "Rotate away from all solanaceous crops for 3+ years. Destroy all crop residue. Maintain well-drained soil. Avoid low spots in fields.",
        "climate": "Extremely dangerous in cool (15-22°C), wet conditions. Monitor late blight forecasting systems. Act immediately at first sign - disease spreads rapidly.",
        "pollution": "Apply preventive fungicides during high-risk periods. Use mefenoxam or chlorothalonil. Remove and destroy ALL infected plants immediately - do not compost."
    },

    "Tomato Leaf Mold": {
        "fertilizer": "Maintain balanced nutrition. Apply calcium foliar sprays. Ensure adequate potassium for leaf health.",
        "water": "Reduce humidity inside greenhouses. Increase ventilation. Avoid wetting foliage. Water early in the day.",
        "soil": "Use sterilized growing media in greenhouses. Maintain good soil drainage. Practice crop rotation.",
        "climate": "Thrives in high humidity (>85%) and moderate temperatures. Increase greenhouse ventilation. Reduce plant density for air flow.",
        "pollution": "Apply fungicides only when necessary. Use resistant varieties as primary defense. Maintain proper greenhouse sanitation."
    },

    "Tomato Septoria Leaf Spot": {
        "fertilizer": "Apply balanced fertilizer with emphasis on potassium. Avoid nitrogen excess. Use slow-release formulations.",
        "water": "Avoid overhead irrigation. Use mulch to prevent soil splash. Maintain consistent soil moisture without waterlogging.",
        "soil": "Rotate crops for minimum 2 years. Remove and destroy infected plant debris. Maintain proper soil organic matter.",
        "climate": "Disease favors warm, wet weather with temperatures 20-25°C. Space plants adequately. Stake plants to keep foliage off ground.",
        "pollution": "Apply fungicides (chlorothalonil, mancozeb) at first sign. Remove lower infected leaves. Use resistant varieties when available."
    },

    "Tomato Spider Mites": {
        "fertilizer": "Avoid excessive nitrogen which promotes mite-favorable succulent growth. Maintain balanced nutrition. Use silicon supplements to toughen leaf surfaces.",
        "water": "Increase humidity around plants - mites prefer dry conditions. Spray water on undersides of leaves. Maintain adequate irrigation to prevent drought stress.",
        "soil": "Maintain healthy soil biology to support beneficial organisms. Add organic matter. Avoid dusty conditions near fields.",
        "climate": "Mites thrive in hot, dry conditions (>27°C). Monitor closely during drought periods. Increase humidity where possible.",
        "pollution": "Avoid broad-spectrum pesticides that kill natural predators. Introduce predatory mites (Phytoseiulus persimilis). Use miticides only as last resort. Try neem oil or insecticidal soap first."
    },

    "Tomato Target Spot": {
        "fertilizer": "Apply balanced NPK fertilizer. Ensure adequate potassium. Supplement with micronutrients if deficient.",
        "water": "Use drip irrigation. Avoid wetting foliage. Water in morning hours only.",
        "soil": "Practice 2-3 year crop rotation. Remove crop residue. Maintain proper drainage and soil health.",
        "climate": "Disease favors warm, humid conditions. Ensure good air circulation. Prune lower branches to improve airflow.",
        "pollution": "Apply chlorothalonil-based fungicides preventatively. Remove infected leaves promptly. Use IPM approach."
    },

    "Tomato Yellow Leaf Curl Virus": {
        "fertilizer": "Maintain balanced nutrition to keep plants vigorous. Apply micronutrients. Do not over-fertilize - it won't cure viral infection.",
        "water": "Maintain consistent irrigation. Avoid water stress which worsens symptoms. Normal watering practices apply.",
        "soil": "Remove infected plants immediately. Control weeds that harbor whiteflies. Use reflective mulch to repel whiteflies.",
        "climate": "Virus is transmitted by whiteflies (Bemisia tabaci). Use insect-proof netting in nurseries. Plant resistant varieties. Monitor whitefly populations.",
        "pollution": "Control whitefly vectors with targeted insecticides (imidacloprid). Use yellow sticky traps for monitoring. Biological control with Encarsia formosa. Remove infected plants - no cure exists."
    },

    "Tomato Mosaic Virus": {
        "fertilizer": "Maintain balanced nutrition. Apply normal fertilizer regime. Nutrition management cannot cure viral infections.",
        "water": "Normal watering practices. Avoid handling wet plants. Maintain consistent moisture.",
        "soil": "Virus persists in soil and plant debris. Steam sterilize greenhouse soil. Rotate crops. Remove all crop residue.",
        "climate": "Virus spreads through mechanical contact and contaminated tools. Disinfect tools between plants. Wash hands before handling plants. Do not use tobacco products near tomato plants.",
        "pollution": "No chemical control exists. Prevention is key. Use certified virus-free seed. Dip tools in 10% bleach or milk solution. Remove and destroy infected plants immediately."
    },

    # ==================== OTHER DISEASES ====================

    "Strawberry Leaf Scorch": {
        "fertilizer": "Apply balanced fertilizer in early spring. Use potassium-rich formula. Avoid excess nitrogen late in season.",
        "water": "Use drip irrigation. Avoid overhead watering. Maintain adequate but not excessive soil moisture.",
        "soil": "Rotate strawberry plantings every 3-4 years. Remove infected leaves. Maintain proper soil drainage and pH 6.0-6.5.",
        "climate": "Disease increases during warm, wet periods. Ensure good air circulation in beds. Renovate beds after harvest.",
        "pollution": "Apply fungicides (captan, myclobutanil) preventatively. Use resistant cultivars. Practice good sanitation - remove old leaves."
    },

    "Pepper Bell Bacterial Spot": {
        "fertilizer": "Use balanced NPK fertilizer. Apply calcium to strengthen cell walls. Avoid excess nitrogen.",
        "water": "Avoid overhead irrigation at all costs. Use drip systems. Water early morning. Keep foliage as dry as possible.",
        "soil": "Rotate with non-solanaceous crops for 2-3 years. Use raised beds for drainage. Avoid working in wet fields.",
        "climate": "Thrives in warm (24-30°C), wet conditions. Space plants adequately. Avoid injuries to plants during cultivation.",
        "pollution": "Apply copper-based bactericides preventatively. Use pathogen-free transplants and seed. Practice strict field hygiene."
    },

    "Peach Bacterial Spot": {
        "fertilizer": "Maintain adequate nutrition with balanced NPK. Apply zinc foliar spray. Avoid nitrogen excess in late season.",
        "water": "Use drip irrigation. Avoid overhead watering. Maintain consistent soil moisture during fruit development.",
        "soil": "Plant in well-drained soils. Maintain proper soil pH (6.0-7.0). Add organic matter to improve soil structure.",
        "climate": "Disease favors warm, rainy weather. Select planting sites with good air drainage. Avoid low-lying, humid locations.",
        "pollution": "Apply oxytetracycline or copper sprays during bloom. Use resistant varieties. Minimize spray applications through variety selection."
    },

    "Cherry Powdery Mildew": {
        "fertilizer": "Apply balanced fertilizer. Avoid excess nitrogen which promotes susceptible new growth. Ensure adequate potassium.",
        "water": "Overhead watering can actually reduce powdery mildew (unlike most diseases). Maintain consistent soil moisture. Avoid drought stress.",
        "soil": "Maintain proper soil nutrition. Add compost for soil health. Ensure adequate spacing between trees.",
        "climate": "Thrives in warm, dry conditions with cool nights. Common in late summer. Ensure good air circulation through proper pruning.",
        "pollution": "Apply sulfur-based fungicides preventatively. Use potassium bicarbonate as organic option. Apply neem oil for minor infections. Prune for air circulation."
    },

    "Squash Powdery Mildew": {
        "fertilizer": "Apply balanced fertilizer. Use potassium-rich formula. Avoid excess nitrogen which increases susceptibility.",
        "water": "Maintain consistent irrigation. Morning overhead watering can help wash off spores. Avoid drought stress.",
        "soil": "Rotate with non-cucurbit crops. Remove crop debris. Maintain healthy soil biology.",
        "climate": "Common in warm (20-27°C), dry conditions with moderate humidity. Ensure adequate plant spacing. Grow resistant varieties.",
        "pollution": "Apply sulfur or potassium bicarbonate at first sign. Use neem oil as organic option. Choose resistant varieties to minimize chemical use."
    }
}


# ===================== ADVISORY FUNCTIONS =====================

def get_advisory(disease_name):
    """
    Get advisory recommendations for a specific disease.
    
    Args:
        disease_name (str): Name of the detected disease
        
    Returns:
        dict: Advisory recommendations or None if disease not found
    """
    # Try exact match first
    if disease_name in ADVISORY_RULES:
        return ADVISORY_RULES[disease_name]
    
    # Try case-insensitive match
    for key in ADVISORY_RULES:
        if key.lower() == disease_name.lower():
            return ADVISORY_RULES[key]
    
    # Try partial match
    for key in ADVISORY_RULES:
        if disease_name.lower() in key.lower() or key.lower() in disease_name.lower():
            return ADVISORY_RULES[key]
    
    # Default advisory if disease not found
    return {
        "fertilizer": "Apply balanced NPK fertilizer appropriate for the crop. Conduct soil testing for specific recommendations.",
        "water": "Maintain consistent irrigation schedule. Avoid overhead watering. Use drip irrigation when possible.",
        "soil": "Ensure proper drainage. Rotate crops regularly. Maintain soil organic matter above 3%.",
        "climate": "Monitor weather conditions. Ensure proper air circulation. Follow local agricultural extension recommendations.",
        "pollution": "Follow Integrated Pest Management (IPM) principles. Minimize chemical pesticide usage. Consult local agricultural authority for approved treatments."
    }


def get_all_diseases():
    """
    Get list of all diseases with advisory available.
    
    Returns:
        list: List of disease names
    """
    return sorted(list(ADVISORY_RULES.keys()))


def get_advisory_categories():
    """
    Get the advisory categories.
    
    Returns:
        list: List of advisory category names
    """
    return ['fertilizer', 'water', 'soil', 'climate', 'pollution']


# ===================== MAIN (for testing) =====================

if __name__ == '__main__':
    print("ASAP AI Advisory System - Test Mode")
    print("=" * 50)
    
    # Test with a sample disease
    test_disease = "Potato Late Blight"
    advisory = get_advisory(test_disease)
    
    print(f"\nDisease: {test_disease}")
    print("-" * 40)
    for category, advice in advisory.items():
        print(f"\n🔹 {category.upper()}:")
        print(f"   {advice}")
    
    print(f"\n\nTotal diseases covered: {len(get_all_diseases())}")

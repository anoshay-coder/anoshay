from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import io
import base64
import json

app = Flask(__name__)
CORS(app)

# Waste classification database
WASTE_DATABASE = {
    'plastic': {
        'category': 'Recycling',
        'emoji': '🍾',
        'description': 'Plastic items should go to recycling bin',
        'tips': ['Rinse before recycling', 'Remove caps if possible', 'Avoid plastic bags in recycling'],
        'fun_fact': 'It takes 450+ years for a plastic bottle to decompose!'
    },
    'paper': {
        'category': 'Recycling',
        'emoji': '📄',
        'description': 'Paper and cardboard can be recycled',
        'tips': ['Keep dry', 'Remove plastic coatings', 'Flatten boxes to save space'],
        'fun_fact': 'Recycling one ton of paper saves 17 trees!'
    },
    'metal': {
        'category': 'Recycling',
        'emoji': '🥫',
        'description': 'Metal cans and aluminum are highly recyclable',
        'tips': ['Rinse cans', 'Remove labels', 'Crush to save space'],
        'fun_fact': 'Recycling one aluminum can saves energy for 3 hours of laptop use!'
    },
    'glass': {
        'category': 'Recycling',
        'emoji': '🥤',
        'description': 'Glass bottles and jars can be recycled endlessly',
        'tips': ['Rinse thoroughly', 'Remove metal caps', 'Check local rules'],
        'fun_fact': 'Glass recycling saves 40% of energy needed to make new glass!'
    },
    'food': {
        'category': 'Compost',
        'emoji': '🍎',
        'description': 'Food scraps can be composted',
        'tips': ['Include fruit and vegetable scraps', 'Avoid meat and dairy in home composting', 'Chop into smaller pieces'],
        'fun_fact': 'Composting creates nutrient-rich soil for gardens!'
    },
    'battery': {
        'category': 'Hazardous',
        'emoji': '🔋',
        'description': 'Batteries contain toxic materials and need special handling',
        'tips': ['Never put in regular trash', 'Find a battery recycling center', 'Store safely away from children'],
        'fun_fact': 'One battery can contaminate 600,000 liters of water!'
    },
    'oil': {
        'category': 'Hazardous',
        'emoji': '🛢️',
        'description': 'Used oil must go to hazardous waste facility',
        'tips': ['Never pour down drain', 'Store in sealed container', 'Take to recycling center'],
        'fun_fact': 'One quart of oil can contaminate 250,000 gallons of water!'
    }
}

@app.route('/')
def home():
    return 'AI Waste Sorting Advisor API is running! 🌍♻️'

@app.route('/api/analyze', methods=['POST'])
def analyze_waste():
    """Analyze uploaded image and classify waste"""
    try:
        data = request.json
        
        if 'image' not in data:
            return jsonify({'error': 'No image provided'}), 400
        
        # Get image data (base64 encoded)
        image_data = data['image']
        
        # For now, randomly classify as a proof of concept
        # In production, you'd use Google Vision API, TensorFlow, etc.
        import random
        waste_type = random.choice(list(WASTE_DATABASE.keys()))
        waste_info = WASTE_DATABASE[waste_type]
        
        return jsonify({
            'success': True,
            'waste_type': waste_type,
            'category': waste_info['category'],
            'emoji': waste_info['emoji'],
            'description': waste_info['description'],
            'tips': waste_info['tips'],
            'fun_fact': waste_info['fun_fact'],
            'points': 10
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/waste-types', methods=['GET'])
def get_waste_types():
    """Get all waste types in database"""
    result = {}
    for waste_type, info in WASTE_DATABASE.items():
        result[waste_type] = {
            'category': info['category'],
            'emoji': info['emoji']
        }
    return jsonify(result)

@app.route('/api/facts', methods=['GET'])
def get_facts():
    """Get random fun facts about recycling"""
    import random
    facts = [info['fun_fact'] for info in WASTE_DATABASE.values()]
    return jsonify({
        'fact': random.choice(facts)
    })

@app.route('/api/tips', methods=['GET'])
def get_tips():
    """Get recycling tips"""
    waste_type = request.args.get('type', 'plastic')
    if waste_type in WASTE_DATABASE:
        return jsonify({
            'waste_type': waste_type,
            'tips': WASTE_DATABASE[waste_type]['tips']
        })
    return jsonify({'error': 'Unknown waste type'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)

# app.py
from flask import Flask, render_template, request, jsonify, session
import json
from datetime import datetime  
from travel_planner import IndianTravelPlanner

app = Flask(__name__)
app.secret_key = 'indian_travel_secret_key'

planner = IndianTravelPlanner()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_cities')
def get_cities():
    cities = list(planner.indian_cities.keys())
    return jsonify({'cities': cities})

@app.route('/get_activity_categories')
def get_activity_categories():
    categories = list(planner.activity_categories.keys())
    return jsonify({'categories': categories})

@app.route('/plan', methods=['POST'])
def plan_trip():
    data = request.json
    
    # Store preferences in session
    session['preferences'] = {
        'budget': float(data['budget']),
        'days': int(data['days']),
        'city': data['city'],
        'activity_categories': data['activity_categories'],
        'travel_style': data['travel_style'],
        'group_size': int(data['group_size'])
    }
    
    # Generate itinerary
    itinerary = planner.plan_itinerary(session['preferences'])
    
    # Check budget
    within_budget, amount = planner.check_budget_constraints(itinerary)
    
    if not within_budget:
        itinerary = planner.replan_itinerary(itinerary, amount)
    
    # Convert to JSON serializable format
    def convert_to_dict(obj):
        if hasattr(obj, '__dict__'):
            return obj.__dict__
        return obj
    
    itinerary_json = json.loads(json.dumps(itinerary, default=convert_to_dict))
    
    return jsonify({
        'success': True,
        'itinerary': itinerary_json
    })

@app.route('/save_itinerary', methods=['POST'])
def save_itinerary():
    data = request.json
    filename = f"itinerary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    with open(f"static/{filename}", 'w') as f:
        json.dump(data, f, indent=2)
    
    return jsonify({'success': True, 'filename': filename})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
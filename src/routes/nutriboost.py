from flask import Blueprint, jsonify, request
from datetime import datetime

nutriboost_bp = Blueprint('nutriboost', __name__)

# Sample data for demonstration
sample_patients = [
    {
        "id": 1,
        "name": "John Smith",
        "age": 45,
        "weight": 70,
        "conditions": ["Diabetes Type 2", "Hypertension"],
        "allergies": [],
        "prescriptions": [
            {"supplement": "Vitamin D3 Complex", "dosage": "1 daily", "remaining_days": 30},
            {"supplement": "Omega-3 EPA/DHA", "dosage": "2 daily", "remaining_days": 15}
        ]
    },
    {
        "id": 2,
        "name": "Sarah Johnson",
        "age": 32,
        "weight": 58,
        "conditions": ["Iron Deficiency"],
        "allergies": ["Shellfish"],
        "prescriptions": [
            {"supplement": "Iron Complex", "dosage": "1 daily", "remaining_days": 45}
        ]
    }
]

sample_dietitians = [
    {
        "id": 1,
        "name": "Dr. Sarah Johnson",
        "specialization": "Diabetes Specialist",
        "credentials": "RDN, CDE",
        "rating": 4.8,
        "availability": "Today 2PM, Tomorrow 10AM",
        "rate": "$75/session"
    },
    {
        "id": 2,
        "name": "Dr. Mike Chen",
        "specialization": "Cardiac Nutrition",
        "credentials": "RDN, MS",
        "rating": 4.9,
        "availability": "Tomorrow 10AM, Friday 3PM",
        "rate": "$80/session"
    },
    {
        "id": 3,
        "name": "Dr. Lisa Brown",
        "specialization": "Weight Management",
        "credentials": "RDN, PhD",
        "rating": 4.7,
        "availability": "Friday 3PM, Monday 9AM",
        "rate": "$70/session"
    }
]

sample_supplements = [
    {
        "id": 1,
        "name": "Vitamin D3 + K2 Complex",
        "description": "Supports bone health and immune function",
        "price": 24.99,
        "ingredients": ["Vitamin D3 2000 IU", "Vitamin K2 100mcg"],
        "category": "Vitamins"
    },
    {
        "id": 2,
        "name": "Omega-3 EPA/DHA",
        "description": "Heart and brain health support",
        "price": 32.99,
        "ingredients": ["EPA 500mg", "DHA 300mg"],
        "category": "Essential Fatty Acids"
    },
    {
        "id": 3,
        "name": "Diabetic Support Formula",
        "description": "Blood sugar management support",
        "price": 39.99,
        "ingredients": ["Chromium 200mcg", "Alpha Lipoic Acid 300mg", "Cinnamon Extract 500mg"],
        "category": "Specialty Formulas"
    }
]

sample_orders = [
    {
        "id": "NB-2024-001",
        "patient_id": 1,
        "supplement": "Vitamin D3 Complex",
        "quantity": 1,
        "status": "In Production",
        "estimated_delivery": "3 days",
        "total": 24.99
    },
    {
        "id": "NB-2024-002",
        "patient_id": 2,
        "supplement": "Custom Blend",
        "quantity": 1,
        "status": "Quality Check",
        "estimated_delivery": "5 days",
        "total": 45.99
    }
]

@nutriboost_bp.route('/patients', methods=['GET'])
def get_patients():
    """Get all patients"""
    return jsonify(sample_patients)

@nutriboost_bp.route('/patients/<int:patient_id>', methods=['GET'])
def get_patient(patient_id):
    """Get specific patient"""
    patient = next((p for p in sample_patients if p['id'] == patient_id), None)
    if patient:
        return jsonify(patient)
    return jsonify({"error": "Patient not found"}), 404

@nutriboost_bp.route('/dietitians', methods=['GET'])
def get_dietitians():
    """Get all dietitians"""
    return jsonify(sample_dietitians)

@nutriboost_bp.route('/supplements', methods=['GET'])
def get_supplements():
    """Get all supplements"""
    return jsonify(sample_supplements)

@nutriboost_bp.route('/orders', methods=['GET'])
def get_orders():
    """Get all orders"""
    return jsonify(sample_orders)

@nutriboost_bp.route('/prescribe', methods=['POST'])
def prescribe_supplement():
    """Prescribe supplement to patient"""
    data = request.get_json()
    
    # Simulate prescription creation
    prescription = {
        "id": len(sample_orders) + 1,
        "patient_id": data.get('patient_id'),
        "supplement": data.get('supplement'),
        "dosage": data.get('dosage'),
        "doctor_notes": data.get('notes', ''),
        "created_at": datetime.now().isoformat(),
        "status": "Prescribed"
    }
    
    return jsonify({
        "message": "Prescription created successfully",
        "prescription": prescription
    })

@nutriboost_bp.route('/book-consultation', methods=['POST'])
def book_consultation():
    """Book consultation with dietitian"""
    data = request.get_json()
    
    consultation = {
        "id": f"CONS-{len(sample_orders) + 100}",
        "patient_id": data.get('patient_id'),
        "dietitian_id": data.get('dietitian_id'),
        "date_time": data.get('date_time'),
        "type": data.get('type', 'video'),
        "status": "Scheduled",
        "created_at": datetime.now().isoformat()
    }
    
    return jsonify({
        "message": "Consultation booked successfully",
        "consultation": consultation
    })

@nutriboost_bp.route('/custom-supplement', methods=['POST'])
def create_custom_supplement():
    """Create custom supplement based on user preferences"""
    data = request.get_json()
    
    # Simulate AI recommendation based on input
    goals = data.get('goals', [])
    age = data.get('age', 30)
    activity_level = data.get('activity_level', 'moderate')
    
    # Simple recommendation logic
    recommended_ingredients = []
    base_price = 20.00
    
    if 'weight_loss' in goals:
        recommended_ingredients.extend(['Green Tea Extract 300mg', 'L-Carnitine 500mg'])
        base_price += 15.00
    
    if 'energy_boost' in goals:
        recommended_ingredients.extend(['B-Complex 100mg', 'CoQ10 100mg'])
        base_price += 12.00
    
    if 'immune_support' in goals:
        recommended_ingredients.extend(['Vitamin C 1000mg', 'Zinc 15mg'])
        base_price += 8.00
    
    # Default essentials
    if not recommended_ingredients:
        recommended_ingredients = ['Vitamin D3 2000 IU', 'Omega-3 1000mg', 'Magnesium 400mg']
        base_price = 29.99
    
    custom_supplement = {
        "id": f"CUSTOM-{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "name": "Custom Blend",
        "ingredients": recommended_ingredients,
        "price": round(base_price, 2),
        "flavor": data.get('flavor', 'Natural'),
        "form": data.get('form', 'Capsule'),
        "created_for": data.get('user_id', 'guest')
    }
    
    return jsonify({
        "message": "Custom supplement created successfully",
        "supplement": custom_supplement
    })

@nutriboost_bp.route('/production-status', methods=['GET'])
def get_production_status():
    """Get production dashboard data"""
    production_data = {
        "queue": [
            {"order_id": "NB-2024-001", "product": "Vitamin D3 Complex", "quantity": 50, "status": "In Progress"},
            {"order_id": "NB-2024-002", "product": "Custom Blend", "quantity": 25, "status": "Quality Check"},
            {"order_id": "NB-2024-003", "product": "Omega-3 Formula", "quantity": 100, "status": "Ready to Ship"}
        ],
        "inventory": {
            "Vitamin D3": {"level": 85, "status": "Good"},
            "Omega-3": {"level": 92, "status": "Good"},
            "Magnesium": {"level": 67, "status": "Low"},
            "B-Complex": {"level": 78, "status": "Good"}
        },
        "daily_stats": {
            "orders_processed": 23,
            "quality_checks_passed": 21,
            "shipments_sent": 18
        }
    }
    
    return jsonify(production_data)

@nutriboost_bp.route('/hospital-stats', methods=['GET'])
def get_hospital_stats():
    """Get hospital dashboard statistics"""
    hospital_data = {
        "partnerships": {
            "dietitians": 12,
            "doctors": 45,
            "patients": 230
        },
        "monthly_orders": {
            "total": 156,
            "pending": 8,
            "completed": 148,
            "total_value": 12450.00
        },
        "recent_activity": [
            {"type": "New Doctor Registration", "name": "Dr. James Wilson", "time": "2 hours ago"},
            {"type": "Bulk Order", "details": "50 units Vitamin D3", "time": "4 hours ago"},
            {"type": "Consultation Completed", "details": "Patient #1234 with Dr. Sarah", "time": "6 hours ago"}
        ]
    }
    
    return jsonify(hospital_data)


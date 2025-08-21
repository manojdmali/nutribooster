from flask import Blueprint, jsonify, request
from datetime import datetime, timedelta
import uuid
import random

food_delivery_bp = Blueprint('food_delivery', __name__)

# Sample data for demonstration
sample_restaurants = [
    {
        "id": 1,
        "name": "Healthy Bites",
        "description": "Fresh, organic meals for health-conscious customers",
        "cuisine_type": "Healthy/Organic",
        "address": "123 Green Street, Health District",
        "phone": "+1-555-0101",
        "email": "orders@healthybites.com",
        "rating": 4.8,
        "delivery_fee": 2.99,
        "min_order_amount": 15.00,
        "delivery_time": "25-35 mins",
        "image_url": "/images/healthy-bites.jpg",
        "is_active": True
    },
    {
        "id": 2,
        "name": "NutriMeals Express",
        "description": "Nutritionist-approved meals delivered fast",
        "cuisine_type": "Nutritional",
        "address": "456 Wellness Ave, Nutrition Plaza",
        "phone": "+1-555-0102",
        "email": "hello@nutrimeals.com",
        "rating": 4.6,
        "delivery_fee": 3.49,
        "min_order_amount": 20.00,
        "delivery_time": "30-40 mins",
        "image_url": "/images/nutrimeals.jpg",
        "is_active": True
    },
    {
        "id": 3,
        "name": "Supplement Café",
        "description": "Protein-rich meals and supplement-infused foods",
        "cuisine_type": "Fitness/Protein",
        "address": "789 Fitness Blvd, Gym District",
        "phone": "+1-555-0103",
        "email": "orders@supplementcafe.com",
        "rating": 4.7,
        "delivery_fee": 2.49,
        "min_order_amount": 18.00,
        "delivery_time": "20-30 mins",
        "image_url": "/images/supplement-cafe.jpg",
        "is_active": True
    }
]

sample_menu_items = [
    # Healthy Bites Menu
    {
        "id": 1,
        "restaurant_id": 1,
        "name": "Quinoa Power Bowl",
        "description": "Organic quinoa with roasted vegetables, avocado, and tahini dressing",
        "price": 14.99,
        "category": "main",
        "dietary_info": "vegan, gluten-free",
        "calories": 420,
        "ingredients": "quinoa, bell peppers, zucchini, avocado, tahini, lemon",
        "image_url": "/images/quinoa-bowl.jpg",
        "preparation_time": "15 mins",
        "spice_level": "mild",
        "detailed_ingredients": [
            {"name": "Organic Quinoa", "amount": "150g", "benefits": "Complete protein, high fiber"},
            {"name": "Bell Peppers", "amount": "80g", "benefits": "Vitamin C, antioxidants"},
            {"name": "Zucchini", "amount": "100g", "benefits": "Low calorie, potassium"},
            {"name": "Avocado", "amount": "50g", "benefits": "Healthy fats, folate"},
            {"name": "Tahini", "amount": "30g", "benefits": "Calcium, magnesium"},
            {"name": "Lemon", "amount": "15ml", "benefits": "Vitamin C, citric acid"}
        ],
        "nutritional_facts": {
            "protein": "15g",
            "carbs": "45g",
            "fat": "18g",
            "fiber": "8g",
            "sodium": "320mg",
            "sugar": "6g"
        },
        "health_benefits": [
            "Supports muscle building and repair",
            "Helps maintain healthy blood sugar levels",
            "Rich in antioxidants for immune support",
            "Promotes digestive health"
        ],
        "good_for_conditions": [
            "Diabetes management",
            "Weight management",
            "Heart health",
            "Digestive issues"
        ],
        "deficiency_treatment": [
            "Protein deficiency",
            "Fiber deficiency",
            "Magnesium deficiency",
            "Folate deficiency"
        ],
        "preparation_video": "https://example.com/videos/quinoa-bowl-prep.mp4",
        "cooking_instructions": [
            "Rinse quinoa thoroughly and cook in vegetable broth",
            "Roast bell peppers and zucchini with olive oil",
            "Prepare tahini dressing with lemon juice",
            "Assemble bowl with quinoa base, vegetables, and avocado",
            "Drizzle with tahini dressing and serve"
        ],
        "rating": 4.8,
        "review_count": 127,
        "allergens": ["sesame"],
        "shelf_life": "Best consumed within 2 hours",
        "storage_instructions": "Keep refrigerated if not consumed immediately"
    },
    {
        "id": 2,
        "restaurant_id": 1,
        "name": "Green Goddess Smoothie",
        "description": "Spinach, kale, banana, mango, and coconut water blend",
        "price": 8.99,
        "category": "beverage",
        "dietary_info": "vegan, raw",
        "calories": 180,
        "ingredients": "spinach, kale, banana, mango, coconut water, chia seeds",
        "image_url": "/images/green-smoothie.jpg",
        "preparation_time": "5 mins",
        "spice_level": "none",
        "detailed_ingredients": [
            {"name": "Fresh Spinach", "amount": "60g", "benefits": "Iron, folate, vitamin K"},
            {"name": "Kale", "amount": "40g", "benefits": "Vitamin A, C, K, calcium"},
            {"name": "Banana", "amount": "100g", "benefits": "Potassium, vitamin B6"},
            {"name": "Mango", "amount": "80g", "benefits": "Vitamin C, beta-carotene"},
            {"name": "Coconut Water", "amount": "200ml", "benefits": "Electrolytes, hydration"},
            {"name": "Chia Seeds", "amount": "10g", "benefits": "Omega-3, fiber, protein"}
        ],
        "nutritional_facts": {
            "protein": "6g",
            "carbs": "35g",
            "fat": "4g",
            "fiber": "9g",
            "sodium": "95mg",
            "sugar": "28g"
        },
        "health_benefits": [
            "Boosts energy levels naturally",
            "Supports immune system function",
            "Promotes healthy skin and hair",
            "Aids in detoxification"
        ],
        "good_for_conditions": [
            "Anemia (iron deficiency)",
            "Low energy/fatigue",
            "Skin problems",
            "Digestive issues"
        ],
        "deficiency_treatment": [
            "Iron deficiency",
            "Vitamin C deficiency",
            "Folate deficiency",
            "Potassium deficiency"
        ],
        "preparation_video": "https://example.com/videos/green-smoothie-prep.mp4",
        "cooking_instructions": [
            "Wash spinach and kale thoroughly",
            "Peel and chop banana and mango",
            "Add all ingredients to high-speed blender",
            "Blend until smooth and creamy",
            "Serve immediately over ice"
        ],
        "rating": 4.6,
        "review_count": 89,
        "allergens": [],
        "shelf_life": "Best consumed immediately",
        "storage_instructions": "Can be refrigerated for up to 24 hours"
    },
    {
        "id": 3,
        "restaurant_id": 1,
        "name": "Acai Energy Bowl",
        "description": "Acai base topped with granola, berries, and honey",
        "price": 12.99,
        "category": "main",
        "dietary_info": "vegetarian, antioxidant-rich",
        "calories": 350,
        "ingredients": "acai, granola, blueberries, strawberries, honey, coconut flakes",
        "image_url": "/images/acai-bowl.jpg",
        "preparation_time": "10 mins",
        "spice_level": "none",
        "detailed_ingredients": [
            {"name": "Acai Puree", "amount": "100g", "benefits": "Antioxidants, anthocyanins"},
            {"name": "Homemade Granola", "amount": "50g", "benefits": "Fiber, healthy fats"},
            {"name": "Fresh Blueberries", "amount": "60g", "benefits": "Antioxidants, vitamin C"},
            {"name": "Strawberries", "amount": "60g", "benefits": "Vitamin C, folate"},
            {"name": "Raw Honey", "amount": "15g", "benefits": "Natural enzymes, antibacterial"},
            {"name": "Coconut Flakes", "amount": "10g", "benefits": "MCT oils, fiber"}
        ],
        "nutritional_facts": {
            "protein": "8g",
            "carbs": "52g",
            "fat": "12g",
            "fiber": "11g",
            "sodium": "45mg",
            "sugar": "35g"
        },
        "health_benefits": [
            "Powerful antioxidant protection",
            "Supports brain health and memory",
            "Boosts immune system",
            "Promotes heart health"
        ],
        "good_for_conditions": [
            "Oxidative stress",
            "Memory issues",
            "Low immunity",
            "Cardiovascular health"
        ],
        "deficiency_treatment": [
            "Antioxidant deficiency",
            "Vitamin C deficiency",
            "Fiber deficiency"
        ],
        "preparation_video": "https://example.com/videos/acai-bowl-prep.mp4",
        "cooking_instructions": [
            "Thaw frozen acai puree slightly",
            "Blend acai until smooth and thick",
            "Pour into bowl and smooth surface",
            "Arrange toppings in colorful patterns",
            "Drizzle with honey and serve immediately"
        ],
        "rating": 4.9,
        "review_count": 203,
        "allergens": ["tree nuts (coconut)"],
        "shelf_life": "Best consumed within 30 minutes",
        "storage_instructions": "Keep frozen until ready to prepare"
    },
    # NutriMeals Express Menu
    {
        "id": 4,
        "restaurant_id": 2,
        "name": "Lean Protein Plate",
        "description": "Grilled chicken breast with steamed broccoli and sweet potato",
        "price": 16.99,
        "category": "main",
        "dietary_info": "high-protein, low-carb",
        "calories": 480,
        "ingredients": "chicken breast, broccoli, sweet potato, olive oil, herbs",
        "image_url": "/images/protein-plate.jpg",
        "preparation_time": "20 mins",
        "spice_level": "mild",
        "detailed_ingredients": [
            {"name": "Organic Chicken Breast", "amount": "150g", "benefits": "Complete protein, B vitamins"},
            {"name": "Fresh Broccoli", "amount": "120g", "benefits": "Vitamin C, K, folate, fiber"},
            {"name": "Sweet Potato", "amount": "100g", "benefits": "Beta-carotene, potassium, fiber"},
            {"name": "Extra Virgin Olive Oil", "amount": "10ml", "benefits": "Monounsaturated fats, vitamin E"},
            {"name": "Mixed Herbs", "amount": "5g", "benefits": "Antioxidants, flavor enhancement"}
        ],
        "nutritional_facts": {
            "protein": "35g",
            "carbs": "28g",
            "fat": "14g",
            "fiber": "6g",
            "sodium": "280mg",
            "sugar": "8g"
        },
        "health_benefits": [
            "Supports muscle growth and repair",
            "Helps maintain healthy weight",
            "Provides sustained energy",
            "Supports immune function"
        ],
        "good_for_conditions": [
            "Muscle building",
            "Weight management",
            "Post-workout recovery",
            "Diabetes management"
        ],
        "deficiency_treatment": [
            "Protein deficiency",
            "Vitamin A deficiency",
            "B vitamin deficiency"
        ],
        "preparation_video": "https://example.com/videos/protein-plate-prep.mp4",
        "cooking_instructions": [
            "Season chicken breast with herbs and spices",
            "Grill chicken for 6-8 minutes per side",
            "Steam broccoli until tender-crisp",
            "Roast sweet potato until caramelized",
            "Plate with olive oil drizzle"
        ],
        "rating": 4.7,
        "review_count": 156,
        "allergens": [],
        "shelf_life": "Best consumed within 3 hours",
        "storage_instructions": "Keep warm until serving, refrigerate leftovers"
    },
    {
        "id": 5,
        "restaurant_id": 2,
        "name": "Omega-3 Salmon Bowl",
        "description": "Wild-caught salmon with quinoa and roasted vegetables",
        "price": 19.99,
        "category": "main",
        "dietary_info": "high-omega-3, gluten-free",
        "calories": 520,
        "ingredients": "salmon, quinoa, asparagus, carrots, lemon, dill",
        "image_url": "/images/salmon-bowl.jpg",
        "preparation_time": "25 mins",
        "spice_level": "mild",
        "detailed_ingredients": [
            {"name": "Wild Salmon Fillet", "amount": "150g", "benefits": "Omega-3 fatty acids, protein, vitamin D"},
            {"name": "Organic Quinoa", "amount": "80g", "benefits": "Complete protein, fiber, minerals"},
            {"name": "Fresh Asparagus", "amount": "100g", "benefits": "Folate, vitamin K, antioxidants"},
            {"name": "Baby Carrots", "amount": "80g", "benefits": "Beta-carotene, fiber, potassium"},
            {"name": "Fresh Lemon", "amount": "20ml", "benefits": "Vitamin C, citrus flavonoids"},
            {"name": "Fresh Dill", "amount": "5g", "benefits": "Antioxidants, digestive support"}
        ],
        "nutritional_facts": {
            "protein": "32g",
            "carbs": "35g",
            "fat": "22g",
            "fiber": "7g",
            "sodium": "320mg",
            "sugar": "9g"
        },
        "health_benefits": [
            "Supports heart and brain health",
            "Reduces inflammation",
            "Promotes healthy skin",
            "Supports eye health"
        ],
        "good_for_conditions": [
            "Cardiovascular disease",
            "Inflammatory conditions",
            "Depression/mood disorders",
            "Cognitive decline"
        ],
        "deficiency_treatment": [
            "Omega-3 deficiency",
            "Vitamin D deficiency",
            "Protein deficiency"
        ],
        "preparation_video": "https://example.com/videos/salmon-bowl-prep.mp4",
        "cooking_instructions": [
            "Season salmon with lemon and dill",
            "Pan-sear salmon skin-side down first",
            "Cook quinoa in vegetable broth",
            "Roast vegetables with olive oil",
            "Assemble bowl and garnish with fresh herbs"
        ],
        "rating": 4.8,
        "review_count": 234,
        "allergens": ["fish"],
        "shelf_life": "Best consumed within 2 hours",
        "storage_instructions": "Keep refrigerated, consume within 24 hours"
    }
]

sample_coupons = [
    {
        "id": 1,
        "code": "HEALTHY20",
        "description": "20% off on orders above $25",
        "discount_type": "percentage",
        "discount_value": 20.0,
        "min_order_amount": 25.0,
        "max_discount_amount": 10.0,
        "is_active": True
    },
    {
        "id": 2,
        "code": "NEWUSER",
        "description": "$5 off for new customers",
        "discount_type": "fixed_amount",
        "discount_value": 5.0,
        "min_order_amount": 15.0,
        "is_active": True
    },
    {
        "id": 3,
        "code": "FREEDELIV",
        "description": "Free delivery on orders above $30",
        "discount_type": "delivery_free",
        "discount_value": 0.0,
        "min_order_amount": 30.0,
        "is_active": True
    }
]

# In-memory cart storage (in production, use database or session storage)
carts = {}

@food_delivery_bp.route('/restaurants', methods=['GET'])
def get_restaurants():
    """Get all restaurants"""
    cuisine_filter = request.args.get('cuisine')
    min_rating = request.args.get('min_rating', type=float)
    
    restaurants = sample_restaurants.copy()
    
    if cuisine_filter:
        restaurants = [r for r in restaurants if cuisine_filter.lower() in r['cuisine_type'].lower()]
    
    if min_rating:
        restaurants = [r for r in restaurants if r['rating'] >= min_rating]
    
    return jsonify(restaurants)

@food_delivery_bp.route('/restaurants/<int:restaurant_id>', methods=['GET'])
def get_restaurant(restaurant_id):
    """Get specific restaurant details"""
    restaurant = next((r for r in sample_restaurants if r['id'] == restaurant_id), None)
    if not restaurant:
        return jsonify({"error": "Restaurant not found"}), 404
    
    return jsonify(restaurant)

@food_delivery_bp.route('/restaurants/<int:restaurant_id>/menu', methods=['GET'])
def get_restaurant_menu(restaurant_id):
    """Get menu items for a specific restaurant"""
    category_filter = request.args.get('category')
    dietary_filter = request.args.get('dietary')
    
    menu_items = [item for item in sample_menu_items if item['restaurant_id'] == restaurant_id]
    
    if category_filter:
        menu_items = [item for item in menu_items if item['category'] == category_filter]
    
    if dietary_filter:
        menu_items = [item for item in menu_items if dietary_filter.lower() in item['dietary_info'].lower()]
    
    return jsonify(menu_items)

@food_delivery_bp.route('/menu-item/<int:item_id>', methods=['GET'])
def get_menu_item(item_id):
    """Get specific menu item details"""
    item = next((item for item in sample_menu_items if item['id'] == item_id), None)
    if not item:
        return jsonify({"error": "Menu item not found"}), 404
    
    return jsonify(item)

@food_delivery_bp.route('/cart', methods=['POST'])
def add_to_cart():
    """Add item to cart"""
    data = request.get_json()
    session_id = data.get('session_id', str(uuid.uuid4()))
    menu_item_id = data.get('menu_item_id')
    quantity = data.get('quantity', 1)
    special_requests = data.get('special_requests', '')
    
    # Find menu item
    menu_item = next((item for item in sample_menu_items if item['id'] == menu_item_id), None)
    if not menu_item:
        return jsonify({"error": "Menu item not found"}), 404
    
    # Initialize cart if not exists
    if session_id not in carts:
        carts[session_id] = {
            "session_id": session_id,
            "restaurant_id": menu_item['restaurant_id'],
            "items": [],
            "created_at": datetime.now().isoformat()
        }
    
    # Check if adding from different restaurant
    if carts[session_id]['restaurant_id'] != menu_item['restaurant_id']:
        return jsonify({
            "error": "Cannot add items from different restaurants. Clear cart first.",
            "current_restaurant_id": carts[session_id]['restaurant_id'],
            "new_restaurant_id": menu_item['restaurant_id']
        }), 400
    
    # Check if item already in cart
    existing_item = next((item for item in carts[session_id]['items'] if item['menu_item_id'] == menu_item_id), None)
    
    if existing_item:
        existing_item['quantity'] += quantity
        existing_item['total_price'] = existing_item['quantity'] * existing_item['unit_price']
    else:
        cart_item = {
            "menu_item_id": menu_item_id,
            "name": menu_item['name'],
            "unit_price": menu_item['price'],
            "quantity": quantity,
            "total_price": menu_item['price'] * quantity,
            "special_requests": special_requests,
            "image_url": menu_item.get('image_url', '')
        }
        carts[session_id]['items'].append(cart_item)
    
    return jsonify({
        "message": "Item added to cart successfully",
        "cart": carts[session_id]
    })

@food_delivery_bp.route('/cart/<session_id>', methods=['GET'])
def get_cart(session_id):
    """Get cart contents"""
    if session_id not in carts:
        return jsonify({
            "session_id": session_id,
            "restaurant_id": None,
            "items": [],
            "subtotal": 0.0,
            "item_count": 0
        })
    
    cart = carts[session_id]
    subtotal = sum(item['total_price'] for item in cart['items'])
    item_count = sum(item['quantity'] for item in cart['items'])
    
    cart_response = cart.copy()
    cart_response['subtotal'] = subtotal
    cart_response['item_count'] = item_count
    
    return jsonify(cart_response)

@food_delivery_bp.route('/cart/<session_id>/update', methods=['PUT'])
def update_cart_item():
    """Update cart item quantity"""
    session_id = request.view_args['session_id']
    data = request.get_json()
    menu_item_id = data.get('menu_item_id')
    quantity = data.get('quantity', 1)
    
    if session_id not in carts:
        return jsonify({"error": "Cart not found"}), 404
    
    cart_item = next((item for item in carts[session_id]['items'] if item['menu_item_id'] == menu_item_id), None)
    if not cart_item:
        return jsonify({"error": "Item not found in cart"}), 404
    
    if quantity <= 0:
        carts[session_id]['items'].remove(cart_item)
    else:
        cart_item['quantity'] = quantity
        cart_item['total_price'] = cart_item['unit_price'] * quantity
    
    return jsonify({
        "message": "Cart updated successfully",
        "cart": carts[session_id]
    })

@food_delivery_bp.route('/cart/<session_id>/clear', methods=['DELETE'])
def clear_cart(session_id):
    """Clear cart contents"""
    if session_id in carts:
        del carts[session_id]
    
    return jsonify({"message": "Cart cleared successfully"})

@food_delivery_bp.route('/coupons/validate', methods=['POST'])
def validate_coupon():
    """Validate coupon code"""
    data = request.get_json()
    coupon_code = data.get('coupon_code', '').upper()
    order_amount = data.get('order_amount', 0.0)
    
    coupon = next((c for c in sample_coupons if c['code'] == coupon_code and c['is_active']), None)
    
    if not coupon:
        return jsonify({"error": "Invalid coupon code"}), 400
    
    if order_amount < coupon['min_order_amount']:
        return jsonify({
            "error": f"Minimum order amount of ${coupon['min_order_amount']:.2f} required"
        }), 400
    
    # Calculate discount
    if coupon['discount_type'] == 'percentage':
        discount_amount = (order_amount * coupon['discount_value']) / 100
        if coupon.get('max_discount_amount'):
            discount_amount = min(discount_amount, coupon['max_discount_amount'])
    elif coupon['discount_type'] == 'fixed_amount':
        discount_amount = coupon['discount_value']
    elif coupon['discount_type'] == 'delivery_free':
        discount_amount = 0.0  # Will be handled separately for delivery fee
    else:
        discount_amount = 0.0
    
    return jsonify({
        "valid": True,
        "coupon": coupon,
        "discount_amount": discount_amount,
        "message": f"Coupon applied successfully! You saved ${discount_amount:.2f}"
    })

@food_delivery_bp.route('/orders', methods=['POST'])
def create_order():
    """Create a new food order"""
    data = request.get_json()
    
    # Generate order number
    order_number = f"FD{datetime.now().strftime('%Y%m%d')}{random.randint(1000, 9999)}"
    
    # Calculate delivery time
    estimated_delivery = datetime.now() + timedelta(minutes=random.randint(25, 45))
    
    order = {
        "id": len(sample_restaurants) * 100 + random.randint(1, 99),
        "order_number": order_number,
        "customer_name": data.get('customer_name'),
        "customer_email": data.get('customer_email'),
        "customer_phone": data.get('customer_phone'),
        "restaurant_id": data.get('restaurant_id'),
        "delivery_address": data.get('delivery_address'),
        "delivery_instructions": data.get('delivery_instructions', ''),
        "subtotal": data.get('subtotal'),
        "delivery_fee": data.get('delivery_fee', 0.0),
        "tax_amount": data.get('tax_amount', 0.0),
        "discount_amount": data.get('discount_amount', 0.0),
        "total_amount": data.get('total_amount'),
        "payment_method": data.get('payment_method'),
        "payment_status": "paid",
        "status": "confirmed",
        "estimated_delivery_time": estimated_delivery.isoformat(),
        "special_instructions": data.get('special_instructions', ''),
        "items": data.get('items', []),
        "created_at": datetime.now().isoformat()
    }
    
    # Clear cart after order
    session_id = data.get('session_id')
    if session_id and session_id in carts:
        del carts[session_id]
    
    return jsonify({
        "message": "Order placed successfully!",
        "order": order
    })

@food_delivery_bp.route('/orders/<order_number>', methods=['GET'])
def get_order(order_number):
    """Get order details by order number"""
    # In a real app, this would query the database
    # For demo, return a sample order
    sample_order = {
        "order_number": order_number,
        "customer_name": "John Doe",
        "restaurant_name": "Healthy Bites",
        "status": "out_for_delivery",
        "estimated_delivery_time": (datetime.now() + timedelta(minutes=15)).isoformat(),
        "delivery_address": "123 Main St, City, State 12345",
        "total_amount": 24.99,
        "items": [
            {"name": "Quinoa Power Bowl", "quantity": 1, "price": 14.99},
            {"name": "Green Goddess Smoothie", "quantity": 1, "price": 8.99}
        ],
        "tracking_updates": [
            {"status": "Order Placed", "time": (datetime.now() - timedelta(minutes=30)).isoformat()},
            {"status": "Order Confirmed", "time": (datetime.now() - timedelta(minutes=25)).isoformat()},
            {"status": "Preparing", "time": (datetime.now() - timedelta(minutes=20)).isoformat()},
            {"status": "Ready for Pickup", "time": (datetime.now() - timedelta(minutes=10)).isoformat()},
            {"status": "Out for Delivery", "time": (datetime.now() - timedelta(minutes=5)).isoformat()}
        ]
    }
    
    return jsonify(sample_order)

@food_delivery_bp.route('/search', methods=['GET'])
def search_food():
    """Search for restaurants and menu items"""
    query = request.args.get('q', '').lower()
    category = request.args.get('category')
    
    results = {
        "restaurants": [],
        "menu_items": []
    }
    
    # Search restaurants
    for restaurant in sample_restaurants:
        if (query in restaurant['name'].lower() or 
            query in restaurant['description'].lower() or 
            query in restaurant['cuisine_type'].lower()):
            results["restaurants"].append(restaurant)
    
    # Search menu items
    for item in sample_menu_items:
        if (query in item['name'].lower() or 
            query in item['description'].lower() or 
            query in item.get('ingredients', '').lower()):
            if not category or item['category'] == category:
                # Add restaurant info to menu item
                restaurant = next((r for r in sample_restaurants if r['id'] == item['restaurant_id']), None)
                item_with_restaurant = item.copy()
                item_with_restaurant['restaurant_name'] = restaurant['name'] if restaurant else 'Unknown'
                results["menu_items"].append(item_with_restaurant)
    
    return jsonify(results)

@food_delivery_bp.route('/delivery-areas', methods=['GET'])
def get_delivery_areas():
    """Get available delivery areas"""
    delivery_areas = [
        {
            "id": 1,
            "name": "Downtown",
            "delivery_fee": 2.99,
            "estimated_time": "25-35 mins"
        },
        {
            "id": 2,
            "name": "Uptown",
            "delivery_fee": 3.49,
            "estimated_time": "30-40 mins"
        },
        {
            "id": 3,
            "name": "Suburbs",
            "delivery_fee": 4.99,
            "estimated_time": "35-50 mins"
        }
    ]
    
    return jsonify(delivery_areas)


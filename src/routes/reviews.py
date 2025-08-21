from flask import Blueprint, jsonify, request
from datetime import datetime
import random

reviews_bp = Blueprint('reviews', __name__)

# Sample reviews data
sample_reviews = [
    # Reviews for Quinoa Power Bowl (item_id: 1)
    {
        "id": 1,
        "menu_item_id": 1,
        "customer_name": "Sarah M.",
        "rating": 5,
        "review_text": "Absolutely delicious! The quinoa was perfectly cooked and the tahini dressing was amazing. Really helped with my energy levels throughout the day.",
        "helpful_count": 23,
        "verified_purchase": True,
        "created_at": "2024-01-15T14:30:00Z",
        "health_impact": "Great for sustained energy and digestive health"
    },
    {
        "id": 2,
        "menu_item_id": 1,
        "customer_name": "Mike R.",
        "rating": 4,
        "review_text": "Really good bowl, fresh ingredients. The portion size is perfect for lunch. My nutritionist recommended this for my diabetes management.",
        "helpful_count": 18,
        "verified_purchase": True,
        "created_at": "2024-01-12T11:45:00Z",
        "health_impact": "Helped stabilize blood sugar levels"
    },
    {
        "id": 3,
        "menu_item_id": 1,
        "customer_name": "Jennifer L.",
        "rating": 5,
        "review_text": "Perfect post-workout meal! The protein content is excellent and I love that it's vegan. Been ordering this weekly.",
        "helpful_count": 31,
        "verified_purchase": True,
        "created_at": "2024-01-10T16:20:00Z",
        "health_impact": "Excellent for muscle recovery"
    },
    
    # Reviews for Green Goddess Smoothie (item_id: 2)
    {
        "id": 4,
        "menu_item_id": 2,
        "customer_name": "David K.",
        "rating": 5,
        "review_text": "This smoothie is a game-changer! I have it every morning and my energy levels have improved dramatically. The taste is surprisingly good for something so healthy.",
        "helpful_count": 42,
        "verified_purchase": True,
        "created_at": "2024-01-14T08:15:00Z",
        "health_impact": "Boosted morning energy and improved iron levels"
    },
    {
        "id": 5,
        "menu_item_id": 2,
        "customer_name": "Lisa P.",
        "rating": 4,
        "review_text": "Great for my anemia treatment. My doctor recommended increasing iron intake and this smoothie has been perfect. Tastes much better than iron supplements!",
        "helpful_count": 28,
        "verified_purchase": True,
        "created_at": "2024-01-11T09:30:00Z",
        "health_impact": "Significant improvement in iron deficiency"
    },
    
    # Reviews for Acai Energy Bowl (item_id: 3)
    {
        "id": 6,
        "menu_item_id": 3,
        "customer_name": "Amanda T.",
        "rating": 5,
        "review_text": "The antioxidant power in this bowl is incredible! I've been having it 3 times a week and my skin has never looked better. The taste is like dessert but healthy!",
        "helpful_count": 35,
        "verified_purchase": True,
        "created_at": "2024-01-13T12:00:00Z",
        "health_impact": "Improved skin health and overall vitality"
    },
    {
        "id": 7,
        "menu_item_id": 3,
        "customer_name": "Robert H.",
        "rating": 5,
        "review_text": "My cardiologist recommended antioxidant-rich foods and this bowl has been perfect. Delicious and I can feel the difference in my energy levels.",
        "helpful_count": 22,
        "verified_purchase": True,
        "created_at": "2024-01-09T15:45:00Z",
        "health_impact": "Supporting heart health recovery"
    },
    
    # Reviews for Lean Protein Plate (item_id: 4)
    {
        "id": 8,
        "menu_item_id": 4,
        "customer_name": "Carlos M.",
        "rating": 5,
        "review_text": "Perfect for my fitness goals! High protein, clean ingredients, and tastes great. This has become my go-to post-gym meal.",
        "helpful_count": 19,
        "verified_purchase": True,
        "created_at": "2024-01-16T18:30:00Z",
        "health_impact": "Excellent for muscle building and recovery"
    },
    {
        "id": 9,
        "menu_item_id": 4,
        "customer_name": "Maria S.",
        "rating": 4,
        "review_text": "Great for weight management. The portion is satisfying and the protein keeps me full for hours. My trainer recommended this meal.",
        "helpful_count": 26,
        "verified_purchase": True,
        "created_at": "2024-01-08T13:15:00Z",
        "health_impact": "Helping with healthy weight loss"
    },
    
    # Reviews for Omega-3 Salmon Bowl (item_id: 5)
    {
        "id": 10,
        "menu_item_id": 5,
        "customer_name": "Dr. Patricia W.",
        "rating": 5,
        "review_text": "As a physician, I appreciate the high-quality omega-3 content. The salmon is perfectly cooked and this meal supports my patients' cardiovascular health goals.",
        "helpful_count": 45,
        "verified_purchase": True,
        "created_at": "2024-01-17T12:45:00Z",
        "health_impact": "Supporting cardiovascular and brain health"
    },
    {
        "id": 11,
        "menu_item_id": 5,
        "customer_name": "Thomas B.",
        "rating": 5,
        "review_text": "My psychiatrist recommended omega-3 rich foods for mood support. This bowl is delicious and I've noticed improvements in my mental clarity and mood.",
        "helpful_count": 33,
        "verified_purchase": True,
        "created_at": "2024-01-06T14:20:00Z",
        "health_impact": "Improved mood and cognitive function"
    }
]

@reviews_bp.route('/menu-item/<int:item_id>/reviews', methods=['GET'])
def get_item_reviews(item_id):
    """Get reviews for a specific menu item"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    sort_by = request.args.get('sort_by', 'newest')  # newest, oldest, highest_rated, lowest_rated, most_helpful
    
    # Filter reviews for the specific item
    item_reviews = [review for review in sample_reviews if review['menu_item_id'] == item_id]
    
    # Sort reviews
    if sort_by == 'newest':
        item_reviews.sort(key=lambda x: x['created_at'], reverse=True)
    elif sort_by == 'oldest':
        item_reviews.sort(key=lambda x: x['created_at'])
    elif sort_by == 'highest_rated':
        item_reviews.sort(key=lambda x: x['rating'], reverse=True)
    elif sort_by == 'lowest_rated':
        item_reviews.sort(key=lambda x: x['rating'])
    elif sort_by == 'most_helpful':
        item_reviews.sort(key=lambda x: x['helpful_count'], reverse=True)
    
    # Pagination
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    paginated_reviews = item_reviews[start_idx:end_idx]
    
    # Calculate statistics
    total_reviews = len(item_reviews)
    if total_reviews > 0:
        avg_rating = sum(review['rating'] for review in item_reviews) / total_reviews
        rating_distribution = {i: 0 for i in range(1, 6)}
        for review in item_reviews:
            rating_distribution[review['rating']] += 1
    else:
        avg_rating = 0
        rating_distribution = {i: 0 for i in range(1, 6)}
    
    return jsonify({
        "reviews": paginated_reviews,
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total_reviews,
            "pages": (total_reviews + per_page - 1) // per_page
        },
        "statistics": {
            "average_rating": round(avg_rating, 1),
            "total_reviews": total_reviews,
            "rating_distribution": rating_distribution
        }
    })

@reviews_bp.route('/menu-item/<int:item_id>/reviews', methods=['POST'])
def add_review(item_id):
    """Add a new review for a menu item"""
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['customer_name', 'rating', 'review_text']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing required field: {field}"}), 400
    
    # Validate rating
    if not isinstance(data['rating'], int) or data['rating'] < 1 or data['rating'] > 5:
        return jsonify({"error": "Rating must be an integer between 1 and 5"}), 400
    
    # Create new review
    new_review = {
        "id": len(sample_reviews) + 1,
        "menu_item_id": item_id,
        "customer_name": data['customer_name'],
        "rating": data['rating'],
        "review_text": data['review_text'],
        "health_impact": data.get('health_impact', ''),
        "helpful_count": 0,
        "verified_purchase": data.get('verified_purchase', False),
        "created_at": datetime.now().isoformat() + 'Z'
    }
    
    # Add to sample reviews (in production, this would be saved to database)
    sample_reviews.append(new_review)
    
    return jsonify({
        "message": "Review added successfully",
        "review": new_review
    }), 201

@reviews_bp.route('/reviews/<int:review_id>/helpful', methods=['POST'])
def mark_review_helpful(review_id):
    """Mark a review as helpful"""
    review = next((r for r in sample_reviews if r['id'] == review_id), None)
    
    if not review:
        return jsonify({"error": "Review not found"}), 404
    
    review['helpful_count'] += 1
    
    return jsonify({
        "message": "Review marked as helpful",
        "helpful_count": review['helpful_count']
    })

@reviews_bp.route('/reviews/summary', methods=['GET'])
def get_reviews_summary():
    """Get overall reviews summary across all items"""
    if not sample_reviews:
        return jsonify({
            "total_reviews": 0,
            "average_rating": 0,
            "rating_distribution": {i: 0 for i in range(1, 6)}
        })
    
    total_reviews = len(sample_reviews)
    avg_rating = sum(review['rating'] for review in sample_reviews) / total_reviews
    
    rating_distribution = {i: 0 for i in range(1, 6)}
    for review in sample_reviews:
        rating_distribution[review['rating']] += 1
    
    # Convert counts to percentages
    rating_percentages = {
        rating: round((count / total_reviews) * 100, 1) 
        for rating, count in rating_distribution.items()
    }
    
    return jsonify({
        "total_reviews": total_reviews,
        "average_rating": round(avg_rating, 1),
        "rating_distribution": rating_distribution,
        "rating_percentages": rating_percentages,
        "recent_reviews": sample_reviews[-5:]  # Last 5 reviews
    })

@reviews_bp.route('/menu-item/<int:item_id>/rating-summary', methods=['GET'])
def get_item_rating_summary(item_id):
    """Get rating summary for a specific menu item"""
    item_reviews = [review for review in sample_reviews if review['menu_item_id'] == item_id]
    
    if not item_reviews:
        return jsonify({
            "average_rating": 0,
            "total_reviews": 0,
            "rating_distribution": {i: 0 for i in range(1, 6)}
        })
    
    total_reviews = len(item_reviews)
    avg_rating = sum(review['rating'] for review in item_reviews) / total_reviews
    
    rating_distribution = {i: 0 for i in range(1, 6)}
    for review in item_reviews:
        rating_distribution[review['rating']] += 1
    
    return jsonify({
        "average_rating": round(avg_rating, 1),
        "total_reviews": total_reviews,
        "rating_distribution": rating_distribution
    })


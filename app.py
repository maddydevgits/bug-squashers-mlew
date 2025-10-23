import os
from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
from pymongo import MongoClient
from openai import OpenAI
from dotenv import load_dotenv
import requests
import json
import base64
from PIL import Image
import io
import cv2
import numpy as np
import tensorflow as tf
from datetime import datetime

# Load environment variables
load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
openai_client=OpenAI(api_key=OPENAI_API_KEY)
system_prompt="You are a helpful assistant that can answer questions and help with tasks."

app = Flask(__name__)
CORS(app)

# Configure MongoDB
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
client = MongoClient(MONGO_URI)
db = client.hair_analysis

# Teachable Machine model URL
TEACHABLE_MACHINE_URL = "https://teachablemachine.withgoogle.com/models/NOURZwMyi/"

class HairAnalyzer:
    def __init__(self):
        self.model_url = TEACHABLE_MACHINE_URL
        self.classes = [
            "Severe Dnadruff",
            "Medium Dnadruff", 
            "without dandruff",
            "thin hair",
            "medium hair",
            "thick hair"
        ]
    
    def analyze_image(self, image_data):
        """Analyze hair image using Teachable Machine model"""
        try:
            # Convert base64 image to PIL Image
            if isinstance(image_data, str):
                image_data = base64.b64decode(image_data.split(',')[1])
            
            image = Image.open(io.BytesIO(image_data))
            image = image.convert('RGB')
            image = image.resize((224, 224))
            
            # Convert to numpy array
            img_array = np.array(image)
            img_array = np.expand_dims(img_array, axis=0)
            img_array = img_array.astype('float32') / 255.0
            
            # For now, we'll simulate the prediction since we need to load the actual model
            # In a real implementation, you would load the TensorFlow.js model
            prediction = self.simulate_prediction()
            
            return prediction
            
        except Exception as e:
            print(f"Error analyzing image: {str(e)}")
            return None
    
    def simulate_prediction(self):
        """Simulate prediction results for demo purposes"""
        import random
        
        # Create more realistic predictions
        predictions = []
        
        # Generate probabilities that sum to 1
        probs = np.random.dirichlet(np.ones(len(self.classes)))
        
        for i, class_name in enumerate(self.classes):
            predictions.append({
                'className': class_name,
                'probability': float(probs[i])
            })
        
        # Sort by probability
        predictions.sort(key=lambda x: x['probability'], reverse=True)
        return predictions

analyzer = HairAnalyzer()

def generate_recommendations(analysis_result, category="daily"):
    """Generate hair care recommendations using OpenAI based on category"""
    try:
        if not analysis_result:
            return "Unable to analyze the image. Please try again."
        
        # Get the top prediction
        top_prediction = analysis_result[0]
        hair_type = top_prediction['className']
        confidence = top_prediction['probability']
        
        # Define category-specific prompts
        category_prompts = {
            "daily": f"""
            Based on the hair analysis showing "{hair_type}" with {confidence:.2%} confidence, 
            provide a comprehensive daily hair care routine. Include:
            1. Morning and evening routines
            2. Washing frequency and techniques
            3. Conditioning and moisturizing steps
            4. Styling and protection tips
            5. Weekly deep care routine
            
            Make it practical and easy to follow daily. Give Summary or concise recommendations under 300 words.
            """,
            
            "natural": f"""
            Based on the hair analysis showing "{hair_type}" with {confidence:.2%} confidence, 
            provide natural and organic hair care recommendations. Include:
            1. Natural ingredients and DIY treatments
            2. Essential oils for hair health
            3. Homemade hair masks and conditioners
            4. Natural styling products
            5. Lifestyle changes for better hair health
            
            Focus on chemical-free, natural solutions. Give Summary or concise recommendations under 300 words.
            """,
            
            "serum": f"""
            Based on the hair analysis showing "{hair_type}" with {confidence:.2%} confidence, 
            provide serum and treatment-focused recommendations. Include:
            1. Recommended hair serums and treatments
            2. Application techniques and timing
            3. Professional treatments to consider
            4. Hair growth and strengthening serums
            5. Scalp treatment options
            
            Focus on targeted treatments and serums. Give Summary or concise recommendations under 300 words.
            """,
            
            "shampoo": f"""
            Based on the hair analysis showing "{hair_type}" with {confidence:.2%} confidence, 
            provide shampoo and cleansing-focused recommendations. Include:
            1. Best shampoo types for your hair condition
            2. Washing techniques and frequency
            3. Clarifying and deep cleansing routines
            4. Sulfate-free vs regular shampoo options
            5. Scalp cleansing and exfoliation
            
            Focus on proper cleansing and shampoo selection. Give Summary or concise recommendations under 300 words.
            """,
            
            "medical": f"""
            Based on the hair analysis showing "{hair_type}" with {confidence:.2%} confidence, 
            provide medical-grade hair care recommendations. Include:
            1. Medical shampoos and treatments
            2. Prescription options to consider
            3. When to consult a dermatologist
            4. Clinical treatments available
            5. Medical-grade products and ingredients
            
            Focus on professional medical solutions. Give Summary or concise recommendations under 300 words.
            """
        }
        
        prompt = category_prompts.get(category, category_prompts["daily"])
        
        response=openai_client.chat.completions.create(model="gpt-4o-mini",messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}],max_tokens=800,temperature=0.3)
        print(response.choices[0].message.content)
        return response.choices[0].message.content
        
    except Exception as e:
        print(f"Error generating recommendations: {str(e)}")
        return "Unable to generate recommendations at this time. Please try again later."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/tips')
def tips():
    return render_template('tips.html')

@app.route('/faq')
def faq():
    return render_template('faq.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/products')
def products():
    return render_template('products.html')

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

@app.route('/goals')
def goals():
    return render_template('goals.html')

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')

@app.route('/hairstyles')
def hairstyles():
    return render_template('hairstyles.html')

@app.route('/static/images/hairstyles/<filename>')
def hairstyle_image(filename):
    return send_from_directory('static/images/hairstyles', filename)

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chatbot messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'success': False, 'error': 'No message provided'}), 400
        
        # Create a specialized prompt for hair care chatbot
        system_prompt = """You are a professional hair care and scalp health expert AI assistant. You provide helpful, accurate, and personalized advice about:

- Hair care routines and best practices
- Scalp health and dandruff management
- Hair growth and thickness concerns
- Product recommendations and ingredients
- Common hair problems and solutions
- Professional vs. home treatments
- Hair types (thin, medium, thick) and specific care
- Seasonal hair care adjustments

Guidelines:
- Always provide evidence-based advice
- Be encouraging and supportive
- Suggest consulting professionals for serious conditions
- Keep responses concise but informative (2-4 paragraphs max)
- Use a friendly, professional tone
- Include practical, actionable tips
- Mention when professional consultation is recommended

Remember: You're helping users with their hair care journey, so be encouraging and provide hope while being realistic about expectations."""

        # Generate response using OpenAI
        response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        ai_response = response.choices[0].message.content
        
        # Store chat in MongoDB for analytics (optional)
        chat_record = {
            'timestamp': datetime.now().isoformat(),
            'user_message': user_message,
            'ai_response': ai_response,
            'user_agent': request.headers.get('User-Agent', ''),
            'created_at': datetime.now()
        }
        
        # Only store if MongoDB is available
        try:
            db.chats.insert_one(chat_record)
        except Exception as e:
            print(f"Could not store chat record: {str(e)}")
        
        return jsonify({
            'success': True,
            'response': ai_response
        })
        
    except Exception as e:
        print(f"Error in chat route: {str(e)}")
        return jsonify({'success': False, 'error': 'Internal server error'}), 500

@app.route('/hairstyle-recommendations', methods=['POST'])
def hairstyle_recommendations():
    """Generate hair style recommendations based on uploaded photo and preferences"""
    try:
        data = request.get_json()
        image_data = data.get('image')
        preferences = data.get('preferences', {})
        
        if not image_data:
            return jsonify({'success': False, 'error': 'No image provided'}), 400
        
        # Create a comprehensive prompt for hair style recommendations
        face_shape = preferences.get('faceShape', '')
        hair_length = preferences.get('hairLength', '')
        hair_type = preferences.get('hairType', '')
        style_preference = preferences.get('stylePreference', '')
        custom_prompt = preferences.get('customPrompt', '')
        
        # Build the prompt
        prompt_parts = [
            "You are a professional hair stylist and image consultant. Analyze the uploaded photo and provide 3 personalized hair style recommendations.",
            "",
            "Consider the following factors:",
            f"- Face shape: {face_shape if face_shape else 'Not specified'}" if face_shape else "",
            f"- Current hair length: {hair_length if hair_length else 'Not specified'}" if hair_length else "",
            f"- Hair type: {hair_type if hair_type else 'Not specified'}" if hair_type else "",
            f"- Style preference: {style_preference if style_preference else 'Not specified'}" if style_preference else "",
            f"- Additional preferences: {custom_prompt if custom_prompt else 'None specified'}" if custom_prompt else "",
            "",
            "For each recommendation, provide:",
            "1. Style name (creative and descriptive)",
            "2. Detailed description of the style",
            "3. Why this style works for their face shape and features (3-4 specific reasons)",
            "4. Styling tips and maintenance advice",
            "5. Confidence percentage (how well it matches their preferences)",
            "6. Style tags (e.g., Professional, Casual, Elegant, Low Maintenance, Bold)",
            "",
            "Guidelines:",
            "- Be specific about how each style complements their face shape",
            "- Consider their lifestyle and maintenance preferences",
            "- Provide practical styling advice",
            "- Make recommendations diverse (different lengths/styles)",
            "- Be encouraging and positive",
            "- Focus on enhancing their natural features",
            "",
            "Format your response as a JSON array with 3 objects, each containing:",
            "- name: Style name",
            "- description: Detailed description",
            "- reasons: Array of 3-4 reasons why it works",
            "- stylingTips: Practical styling advice",
            "- confidence: Confidence percentage (70-95)",
            "- tags: Array of style tags",
            "- imageUrl: URL path to style image (use /static/images/hairstyles/[style-name].jpg)",
            "",
            "Example format:",
            '[{"name": "Layered Bob with Side Bangs", "description": "A modern bob with subtle layers and side-swept bangs...", "reasons": ["Adds volume to fine hair", "Softens angular features", "Easy to style"], "stylingTips": "Use a round brush when blow-drying...", "confidence": 85, "tags": ["Professional", "Low Maintenance", "Modern"], "imageUrl": "/static/images/hairstyles/layered-bob.jpg"}]'
        ]
        
        prompt = '\n'.join([part for part in prompt_parts if part])
        
        # Generate recommendations using OpenAI
        response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a professional hair stylist and image consultant with expertise in face shapes, hair types, and style recommendations."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1500,
            temperature=0.7
        )
        
        ai_response = response.choices[0].message.content
        
        # Try to parse JSON response
        try:
            recommendations = json.loads(ai_response)
        except json.JSONDecodeError:
            # If JSON parsing fails, create a fallback response
            recommendations = [
                {
                    "name": "Layered Bob with Side Bangs",
                    "description": "A modern bob with subtle layers and side-swept bangs. This style adds volume and movement while framing the face beautifully.",
                    "reasons": [
                        "Complements most face shapes",
                        "Adds natural volume and movement",
                        "Easy to style and maintain",
                        "Bangs frame the face perfectly"
                    ],
                    "stylingTips": "Use a volumizing mousse and blow-dry with a round brush for best results. Regular trims every 6-8 weeks will maintain the shape.",
                    "confidence": 80,
                    "tags": ["Versatile", "Low Maintenance", "Professional"],
                    "imageUrl": "/static/images/hairstyles/layered-bob.jpg"
                },
                {
                    "name": "Wavy Bob with Texture",
                    "description": "A contemporary bob cut with natural waves and added texture. This style is perfect for those wanting a fresh, modern look with movement.",
                    "reasons": [
                        "Creates a youthful, modern appearance",
                        "Adds texture and dimension",
                        "Low maintenance styling",
                        "Works well for professional settings"
                    ],
                    "stylingTips": "Apply a texturizing spray and use your fingers to create natural waves. Air-dry for a more relaxed look.",
                    "confidence": 75,
                    "tags": ["Modern", "Professional", "Textured"],
                    "imageUrl": "/static/images/hairstyles/wavy-bob.jpg"
                },
                {
                    "name": "Long Layers with Face-Framing",
                    "description": "Beautiful long layers that frame the face and add softness. This style is perfect for those who want to keep length while adding movement.",
                    "reasons": [
                        "Frames the face beautifully",
                        "Adds softness and movement",
                        "Versatile styling options",
                        "Maintains length while adding interest"
                    ],
                    "stylingTips": "Use a curling wand to create soft waves or straighten for a sleek look. Regular deep conditioning is recommended.",
                    "confidence": 85,
                    "tags": ["Elegant", "Versatile", "Face-Framing"],
                    "imageUrl": "/static/images/hairstyles/long-layers.jpg"
                }
            ]
        
        # Store recommendation in MongoDB (optional)
        recommendation_record = {
            'timestamp': datetime.now().isoformat(),
            'preferences': preferences,
            'recommendations': recommendations,
            'user_agent': request.headers.get('User-Agent', ''),
            'created_at': datetime.now()
        }
        
        try:
            db.hairstyle_recommendations.insert_one(recommendation_record)
        except Exception as e:
            print(f"Could not store recommendation record: {str(e)}")
        
        return jsonify({
            'success': True,
            'recommendations': recommendations
        })
        
    except Exception as e:
        print(f"Error in hairstyle recommendations route: {str(e)}")
        return jsonify({'success': False, 'error': 'Internal server error'}), 500

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'No image data provided'}), 400
        
        # Analyze the image
        analysis_result = analyzer.analyze_image(image_data)
        
        if not analysis_result:
            return jsonify({'error': 'Failed to analyze image'}), 500
        
        # Store analysis in MongoDB (without recommendations initially)
        analysis_record = {
            'timestamp': datetime.now().isoformat(),
            'analysis_result': analysis_result,
            'user_agent': request.headers.get('User-Agent', ''),
            'created_at': datetime.now()
        }
        
        db.analyses.insert_one(analysis_record)
        
        return jsonify({
            'success': True,
            'analysis': analysis_result
        })
        
    except Exception as e:
        print(f"Error in analyze route: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/recommendations', methods=['POST'])
def get_recommendations():
    """Get recommendations for a specific category"""
    try:
        data = request.get_json()
        analysis_result = data.get('analysis')
        category = data.get('category', 'daily')
        
        print(f"Received request for category: {category}")
        print(f"Analysis result: {analysis_result}")
        
        if not analysis_result:
            print("No analysis data provided")
            return jsonify({'error': 'No analysis data provided'}), 400
        
        # Generate recommendations for the specific category
        print(f"Generating recommendations for category: {category}")
        recommendations = generate_recommendations(analysis_result, category)
        print(f"Generated recommendations: {recommendations[:100]}...")
        
        return jsonify({
            'success': True,
            'recommendations': recommendations,
            'category': category
        })
        
    except Exception as e:
        print(f"Error in recommendations route: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/history')
def get_history():
    """Get analysis history"""
    try:
        analyses = list(db.analyses.find().sort('_id', -1).limit(10))
        
        # Convert ObjectId to string for JSON serialization
        for analysis in analyses:
            analysis['_id'] = str(analysis['_id'])
        
        return jsonify({'analyses': analyses})
        
    except Exception as e:
        print(f"Error getting history: {str(e)}")
        return jsonify({'error': 'Failed to retrieve history'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)

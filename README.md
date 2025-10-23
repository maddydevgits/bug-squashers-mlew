# Smart Hair Comb - AI Hair Analysis

A Flask web application that uses AI to analyze hair and scalp conditions, providing personalized recommendations based on Teachable Machine model predictions.

## Features

- **AI-Powered Analysis**: Uses Teachable Machine model to classify hair and scalp conditions
- **Live Camera Analysis**: Real-time analysis using device camera
- **Image Upload**: Upload images for analysis
- **Personalized Recommendations**: AI-generated hair care recommendations using OpenAI
- **Analysis History**: View past analysis results
- **Modern UI**: Beautiful interface built with Tailwind CSS

## Hair & Scalp Classes

The AI model can identify:
- **Severe Dandruff**
- **Medium Dandruff** 
- **Without Dandruff**
- **Thin Hair**
- **Medium Hair**
- **Thick Hair**

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Configuration

Create a `.env` file in the project root with the following variables:

```env
# OpenAI API Key (required for recommendations)
OPENAI_API_KEY=your_openai_api_key_here

# MongoDB Connection String
MONGO_URI=mongodb://localhost:27017/

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
```

### 3. MongoDB Setup

Make sure MongoDB is running on your system:

```bash
# Install MongoDB (if not already installed)
# macOS with Homebrew:
brew install mongodb-community

# Start MongoDB service
brew services start mongodb-community

# Or start manually:
mongod
```

### 4. OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Create an account and get your API key
3. Add the key to your `.env` file

### 5. Run the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Usage

1. **Start Camera Analysis**:
   - Click "Start Camera" to activate your device camera
   - Position your hair/scalp in the camera view
   - Click "Analyze Current Frame" to get results

2. **Upload Image Analysis**:
   - Click the upload area to select an image
   - Click "Analyze Uploaded Image" to get results

3. **View Results**:
   - Analysis results show confidence percentages for each class
   - AI recommendations provide personalized hair care advice
   - View analysis history by clicking "View History"

## Teachable Machine Integration

The application integrates with your trained Teachable Machine model:
- Model URL: `https://teachablemachine.withgoogle.com/models/NOURZwMyi/`
- The model is loaded in the browser using TensorFlow.js
- Predictions are made client-side for better performance

## Project Structure

```
bug-squashers/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── css/              # CSS files (if any)
│   └── js/
│       └── app.js        # Frontend JavaScript
├── .env                  # Environment variables (create this)
└── README.md            # This file
```

## API Endpoints

- `GET /` - Main application page
- `POST /analyze` - Analyze uploaded image or camera frame
- `GET /history` - Get analysis history

## Technologies Used

- **Backend**: Flask, Python
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **AI/ML**: Teachable Machine, TensorFlow.js, OpenAI GPT
- **Database**: MongoDB
- **Image Processing**: PIL, OpenCV, NumPy

## Troubleshooting

1. **Camera not working**: Ensure browser permissions are granted for camera access
2. **Model loading issues**: Check internet connection and Teachable Machine URL
3. **MongoDB connection**: Ensure MongoDB is running and accessible
4. **OpenAI API errors**: Verify your API key is correct and has sufficient credits

## Future Enhancements

- Real-time model integration with TensorFlow.js
- User authentication and profiles
- Advanced image preprocessing
- Export analysis reports
- Mobile app development

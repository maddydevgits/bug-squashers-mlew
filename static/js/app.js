// Teachable Machine Integration
const TEACHABLE_MACHINE_URL = "https://teachablemachine.withgoogle.com/models/NOURZwMyi/";

let model, webcam, labelContainer, maxPredictions;
let isModelLoaded = false;
let isCameraActive = false;

// DOM Elements
const startCameraBtn = document.getElementById('startCameraBtn');
const analyzeCameraBtn = document.getElementById('analyzeCameraBtn');
const imageInput = document.getElementById('imageInput');
const uploadArea = document.getElementById('uploadArea');
const imagePreview = document.getElementById('imagePreview');
const previewImg = document.getElementById('previewImg');
const analyzeImageBtn = document.getElementById('analyzeImageBtn');
const loadingIndicator = document.getElementById('loadingIndicator');
const resultsSection = document.getElementById('resultsSection');
const analysisResults = document.getElementById('analysisResults');
const recommendations = document.getElementById('recommendations');
const historyBtn = document.getElementById('historyBtn');
const historyModal = document.getElementById('historyModal');
const closeHistoryBtn = document.getElementById('closeHistoryBtn');
const historyContent = document.getElementById('historyContent');

// Initialize the Teachable Machine model
async function initModel() {
    try {
        const modelURL = TEACHABLE_MACHINE_URL + "model.json";
        const metadataURL = TEACHABLE_MACHINE_URL + "metadata.json";

        model = await tmImage.load(modelURL, metadataURL);
        maxPredictions = model.getTotalClasses();
        isModelLoaded = true;
        
        console.log('Model loaded successfully');
        return true;
    } catch (error) {
        console.error('Error loading model:', error);
        showNotification('Failed to load AI model. Using fallback analysis.', 'error');
        return false;
    }
}

// Setup webcam
async function initWebcam() {
    try {
        // Check if getUserMedia is supported
        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
            throw new Error('WebRTC not supported in this browser');
        }

        const flip = true;
        webcam = new tmImage.Webcam(400, 400, flip);
        await webcam.setup();
        await webcam.play();
        
        const webcamContainer = document.getElementById('webcam-container');
        webcamContainer.innerHTML = '';
        webcamContainer.appendChild(webcam.canvas);
        
        isCameraActive = true;
        startCameraBtn.textContent = 'Stop Camera';
        analyzeCameraBtn.classList.remove('hidden');
        
        // Start prediction loop
        if (isModelLoaded) {
            loop();
        }
        
        showNotification('Camera started successfully!', 'info');
    } catch (error) {
        console.error('Error setting up webcam:', error);
        
        // Show more specific error messages
        let errorMessage = 'Failed to access camera. ';
        if (error.message.includes('WebRTC')) {
            errorMessage += 'Your browser does not support WebRTC. Please try Chrome, Firefox, or Safari.';
        } else if (error.message.includes('Permission')) {
            errorMessage += 'Please allow camera permissions and refresh the page.';
        } else if (error.message.includes('NotFoundError')) {
            errorMessage += 'No camera found. Please connect a camera device.';
        } else {
            errorMessage += 'Please check your camera permissions and try again.';
        }
        
        showNotification(errorMessage, 'error');
        
        // Show fallback message in camera container
        const webcamContainer = document.getElementById('webcam-container');
        webcamContainer.innerHTML = `
            <div class="text-white text-center p-4">
                <svg class="w-16 h-16 mx-auto mb-2 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L3.732 16.5c-.77.833.192 2.5 1.732 2.5z"></path>
                </svg>
                <p class="text-sm">Camera not available</p>
                <p class="text-xs opacity-70 mt-1">Please use image upload instead</p>
            </div>
        `;
    }
}

// Stop webcam
function stopWebcam() {
    if (webcam) {
        webcam.stop();
        isCameraActive = false;
        startCameraBtn.textContent = 'Start Camera';
        analyzeCameraBtn.classList.add('hidden');
        
        const webcamContainer = document.getElementById('webcam-container');
        webcamContainer.innerHTML = `
            <div class="text-white text-center">
                <svg class="w-16 h-16 mx-auto mb-2 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z"></path>
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 13a3 3 0 11-6 0 3 3 0 016 0z"></path>
                </svg>
                <p>Camera not started</p>
            </div>
        `;
    }
}

// Prediction loop for live camera
async function loop() {
    if (isCameraActive && isModelLoaded) {
        webcam.update();
        await predict();
        window.requestAnimationFrame(loop);
    }
}

// Predict function for live camera
async function predict() {
    if (!isModelLoaded || !webcam) return;
    
    try {
        const prediction = await model.predict(webcam.canvas);
        // You can display live predictions here if needed
    } catch (error) {
        console.error('Prediction error:', error);
    }
}

// Analyze current camera frame
async function analyzeCameraFrame() {
    if (!isCameraActive || !webcam) {
        showNotification('Please start the camera first', 'error');
        return;
    }

    try {
        showLoading(true);
        
        // Capture current frame
        const canvas = webcam.canvas;
        const imageData = canvas.toDataURL('image/jpeg');
        
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ image: imageData })
        });

        const result = await response.json();
        
        if (result.success) {
            displayAnalysisResults(result.analysis);
        } else {
            showNotification(result.error || 'Analysis failed', 'error');
        }
    } catch (error) {
        console.error('Error analyzing camera frame:', error);
        showNotification('Failed to analyze camera frame', 'error');
    } finally {
        showLoading(false);
    }
}

// Handle image upload
function handleImageUpload(event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            previewImg.src = e.target.result;
            imagePreview.classList.remove('hidden');
            uploadArea.classList.add('hidden');
            analyzeImageBtn.disabled = false;
        };
        reader.readAsDataURL(file);
    }
}

// Analyze uploaded image
async function analyzeUploadedImage() {
    if (!imageInput.files[0]) {
        showNotification('Please upload an image first', 'error');
        return;
    }

    try {
        showLoading(true);
        
        const file = imageInput.files[0];
        const reader = new FileReader();
        
        reader.onload = async function(e) {
            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ image: e.target.result })
                });

                const result = await response.json();
                
                if (result.success) {
                    displayAnalysisResults(result.analysis);
                } else {
                    showNotification(result.error || 'Analysis failed', 'error');
                }
            } catch (error) {
                console.error('Error analyzing image:', error);
                showNotification('Failed to analyze image', 'error');
            } finally {
                showLoading(false);
            }
        };
        
        reader.readAsDataURL(file);
    } catch (error) {
        console.error('Error reading file:', error);
        showNotification('Failed to read image file', 'error');
        showLoading(false);
    }
}

// Store current analysis for category recommendations
let currentAnalysis = null;

// Display only analysis results and buttons (no recommendations yet)
function displayAnalysisResults(analysis) {
    console.log('Displaying analysis results:', { analysis });
    resultsSection.classList.remove('hidden');
    
    // Store analysis for category recommendations
    currentAnalysis = analysis;
    
    // Display analysis results
    analysisResults.innerHTML = '';
    analysis.forEach((result, index) => {
        const percentage = (result.probability * 100).toFixed(1);
        const isTopResult = index === 0;
        
        const resultDiv = document.createElement('div');
        resultDiv.className = `flex items-center justify-between p-3 rounded-lg ${isTopResult ? 'bg-green-500/20 border border-green-500/30' : 'bg-white/5'}`;
        
        resultDiv.innerHTML = `
            <span class="text-white font-medium">${result.className}</span>
            <div class="flex items-center space-x-2">
                <div class="w-24 bg-white/20 rounded-full h-2">
                    <div class="bg-blue-400 h-2 rounded-full" style="width: ${percentage}%"></div>
                </div>
                <span class="text-white text-sm font-semibold">${percentage}%</span>
            </div>
        `;
        
        analysisResults.appendChild(resultDiv);
    });
    
    // Show recommendation buttons
    document.getElementById('recommendationButtons').classList.remove('hidden');
    
    // Clear recommendations section and show placeholder
    const recommendationsElement = document.getElementById('recommendations');
    recommendationsElement.innerHTML = `
        <div class="text-center py-8">
            <svg class="w-12 h-12 mx-auto mb-3 text-white/50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"></path>
            </svg>
            <p class="text-white/70 text-sm">Click any category button above to get personalized recommendations</p>
        </div>
    `;
    
    showNotification('Analysis complete! Choose a category for personalized recommendations.', 'info');
}

// Display analysis results
function displayResults(analysis, recommendations) {
    console.log('Displaying results:', { analysis, recommendations });
    resultsSection.classList.remove('hidden');
    
    // Store analysis for category recommendations
    currentAnalysis = analysis;
    
    // Display analysis results
    analysisResults.innerHTML = '';
    analysis.forEach((result, index) => {
        const percentage = (result.probability * 100).toFixed(1);
        const isTopResult = index === 0;
        
        const resultDiv = document.createElement('div');
        resultDiv.className = `flex items-center justify-between p-3 rounded-lg ${isTopResult ? 'bg-green-500/20 border border-green-500/30' : 'bg-white/5'}`;
        
        resultDiv.innerHTML = `
            <span class="text-white font-medium">${result.className}</span>
            <div class="flex items-center space-x-2">
                <div class="w-24 bg-white/20 rounded-full h-2">
                    <div class="bg-blue-400 h-2 rounded-full" style="width: ${percentage}%"></div>
                </div>
                <span class="text-white text-sm font-semibold">${percentage}%</span>
            </div>
        `;
        
        analysisResults.appendChild(resultDiv);
    });
    
    // Show recommendation buttons
    document.getElementById('recommendationButtons').classList.remove('hidden');
    
    // Display initial recommendations
    displayRecommendations(recommendations);
}

// Display recommendations with formatting
function displayRecommendations(recommendations) {
    console.log('=== Displaying recommendations ===');
    console.log('Recommendations text:', recommendations);
    
    const recommendationsElement = document.getElementById('recommendations');
    
    if (!recommendationsElement) {
        console.error('❌ Recommendations element not found!');
        return;
    }
    
    console.log('✅ Recommendations element found:', recommendationsElement);
    
    if (!recommendations || recommendations.trim() === '') {
        console.log('⚠️ No recommendations provided, showing placeholder');
        recommendationsElement.innerHTML = '<p class="text-white/70 italic">No recommendations available at this time.</p>';
        return;
    }
    
    console.log('✅ Formatting recommendations...');
    
    // Format recommendations with better styling and HIGHER CONTRAST
    let formattedRecommendations = recommendations
        .replace(/\n\n/g, '</p><p class="mb-3 text-white">') // Double newlines for paragraphs
        .replace(/\n/g, '<br>') // Single newlines for line breaks
        .replace(/### (\d+\.\s*[^<]+)/g, '<h4 class="text-lg font-semibold text-white mb-2 mt-4">$1</h4>') // Headers
        .replace(/- \*\*([^:]+):\*\*/g, '<div class="mb-2"><strong class="text-yellow-300">$1:</strong></div>') // Bold labels
        .replace(/- ([^-<]+)/g, '<div class="ml-4 mb-1 text-white">• $1</div>'); // Bullet points
    
    // Wrap in paragraph tags with HIGH CONTRAST
    formattedRecommendations = `<p class="mb-3 text-white">${formattedRecommendations}</p>`;
    
    console.log('✅ Setting innerHTML...');
    console.log('Formatted HTML:', formattedRecommendations);
    
    recommendationsElement.innerHTML = formattedRecommendations;
    
    // Make sure the element is visible with HIGH CONTRAST
    recommendationsElement.style.display = 'block';
    recommendationsElement.style.visibility = 'visible';
    recommendationsElement.style.opacity = '1';
    recommendationsElement.style.color = 'white';
    recommendationsElement.style.backgroundColor = 'rgba(0, 0, 0, 0.3)';
    recommendationsElement.style.padding = '20px';
    recommendationsElement.style.borderRadius = '10px';
    recommendationsElement.style.border = '1px solid rgba(255, 255, 255, 0.2)';
    
    console.log('✅ Recommendations displayed successfully!');
    console.log('Element after setting HTML:', recommendationsElement);
    console.log('Element innerHTML:', recommendationsElement.innerHTML);
}

// Get recommendations for specific category
async function getCategoryRecommendations(category) {
    console.log('=== Getting recommendations for category:', category, '===');
    
    if (!currentAnalysis) {
        console.error('❌ No analysis data available');
        showNotification('No analysis data available', 'error');
        return;
    }
    
    console.log('✅ Analysis data available:', currentAnalysis);
    
    // Show loading but keep buttons visible
    showLoading(true);
    
    // Add loading text to recommendations area
    const recommendationsElement = document.getElementById('recommendations');
    recommendationsElement.innerHTML = `
        <div class="text-center py-8">
            <div class="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-white mb-3"></div>
            <p class="text-white text-sm">Generating ${getCategoryName(category)} recommendations...</p>
        </div>
    `;
    
    try {
        console.log('📤 Sending request to /recommendations...');
        
        const requestData = { 
            analysis: currentAnalysis,
            category: category 
        };
        console.log('Request data:', requestData);
        
        const response = await fetch('/recommendations', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(requestData)
        });

        console.log('📥 Response status:', response.status);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const result = await response.json();
        console.log('📥 Response result:', result);
        
        if (result.success) {
            console.log('✅ Success! Displaying recommendations...');
            displayRecommendations(result.recommendations);
            showNotification(`${getCategoryName(category)} recommendations loaded!`, 'info');
        } else {
            console.error('❌ Error in response:', result.error);
            showNotification(result.error || 'Failed to load recommendations', 'error');
        }
    } catch (error) {
        console.error('❌ Error getting category recommendations:', error);
        showNotification('Failed to load recommendations: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// Get category display name
function getCategoryName(category) {
    const categoryNames = {
        'daily': 'Daily Hair Care Routine',
        'natural': 'Natural Care',
        'serum': 'Serum Care',
        'shampoo': 'Shampoo Care',
        'medical': 'Medical Shampoo Care'
    };
    return categoryNames[category] || category;
}

// Show/hide loading indicator
function showLoading(show) {
    if (show) {
        loadingIndicator.classList.remove('hidden');
        // Don't hide the results section, just show loading
    } else {
        loadingIndicator.classList.add('hidden');
        // Make sure results section is visible
        resultsSection.classList.remove('hidden');
    }
}

// Show notification
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `fixed top-4 right-4 z-50 p-4 rounded-lg shadow-lg max-w-sm ${
        type === 'error' ? 'bg-red-500' : 'bg-blue-500'
    } text-white`;
    
    notification.innerHTML = `
        <div class="flex items-center space-x-2">
            <span>${message}</span>
            <button onclick="this.parentElement.parentElement.remove()" class="text-white/70 hover:text-white">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
            </button>
        </div>
    `;
    
    document.body.appendChild(notification);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        if (notification.parentElement) {
            notification.remove();
        }
    }, 5000);
}

// Load analysis history
async function loadHistory() {
    try {
        const response = await fetch('/history');
        const data = await response.json();
        
        if (data.analyses) {
            displayHistory(data.analyses);
        }
    } catch (error) {
        console.error('Error loading history:', error);
        showNotification('Failed to load history', 'error');
    }
}

// Display history
function displayHistory(analyses) {
    historyContent.innerHTML = '';
    
    if (analyses.length === 0) {
        historyContent.innerHTML = '<p class="text-gray-500 text-center py-8">No analysis history found</p>';
        return;
    }
    
    analyses.forEach(analysis => {
        const historyItem = document.createElement('div');
        historyItem.className = 'border-b border-gray-200 py-4 last:border-b-0';
        
        const topResult = analysis.analysis_result[0];
        const timestamp = new Date(analysis.timestamp).toLocaleString();
        
        historyItem.innerHTML = `
            <div class="flex items-center justify-between mb-2">
                <h4 class="font-semibold text-gray-800">${topResult.className}</h4>
                <span class="text-sm text-gray-500">${timestamp}</span>
            </div>
            <div class="text-sm text-gray-600 mb-2">
                Confidence: ${(topResult.probability * 100).toFixed(1)}%
            </div>
            <div class="text-sm text-gray-700 line-clamp-2">
                ${analysis.recommendations.substring(0, 100)}...
            </div>
        `;
        
        historyContent.appendChild(historyItem);
    });
}

// Event Listeners
startCameraBtn.addEventListener('click', async () => {
    if (isCameraActive) {
        stopWebcam();
    } else {
        await initWebcam();
    }
});

analyzeCameraBtn.addEventListener('click', analyzeCameraFrame);

uploadArea.addEventListener('click', () => {
    imageInput.click();
});

imageInput.addEventListener('change', handleImageUpload);

analyzeImageBtn.addEventListener('click', analyzeUploadedImage);

historyBtn.addEventListener('click', () => {
    historyModal.classList.remove('hidden');
    loadHistory();
});

closeHistoryBtn.addEventListener('click', () => {
    historyModal.classList.add('hidden');
});

// Close modal when clicking outside
historyModal.addEventListener('click', (e) => {
    if (e.target === historyModal) {
        historyModal.classList.add('hidden');
    }
});

// Add event listeners for recommendation category buttons
document.addEventListener('click', (e) => {
    if (e.target.classList.contains('recommendation-btn')) {
        e.preventDefault(); // Prevent any default behavior
        e.stopPropagation(); // Stop event bubbling
        
        console.log('Button clicked! Category:', e.target.getAttribute('data-category'));
        
        const category = e.target.getAttribute('data-category');
        
        // Remove active state from all buttons
        document.querySelectorAll('.recommendation-btn').forEach(btn => {
            btn.classList.remove('ring-2', 'ring-white/50');
        });
        
        // Add active state to clicked button
        e.target.classList.add('ring-2', 'ring-white/50');
        
        // Get recommendations for this category
        getCategoryRecommendations(category);
    }
});

// Test function to verify recommendations are working
function testRecommendations() {
    console.log('🧪 Testing recommendations display...');
    
    const testRecommendations = `
    1. Daily Hair Care Routine
    - Wash your hair 2-3 times a week
    - Use sulfate-free shampoo
    - Apply conditioner after every wash
    - Use wide-tooth comb for detangling
    
    2. Recommended Products
    - Shampoo: Pureology Hydrate Shampoo
    - Conditioner: Aussie 3 Minute Miracle
    - Leave-in: It's a 10 Miracle Leave-In
    
    3. Lifestyle Tips
    - Avoid heat styling daily
    - Use silk pillowcases
    - Stay hydrated
    - Eat protein-rich foods
    `;
    
    displayRecommendations(testRecommendations);
}

// Test function to check element visibility
function checkElementVisibility() {
    const element = document.getElementById('recommendations');
    if (element) {
        console.log('Element found:', element);
        console.log('Element display:', window.getComputedStyle(element).display);
        console.log('Element visibility:', window.getComputedStyle(element).visibility);
        console.log('Element opacity:', window.getComputedStyle(element).opacity);
        console.log('Element height:', element.offsetHeight);
        console.log('Element width:', element.offsetWidth);
        console.log('Element innerHTML length:', element.innerHTML.length);
        console.log('Element innerHTML:', element.innerHTML);
    } else {
        console.log('Element not found!');
    }
}

// Make test functions available globally
window.testRecommendations = testRecommendations;
window.checkElementVisibility = checkElementVisibility;

// Initialize the application
document.addEventListener('DOMContentLoaded', async () => {
    console.log('Initializing Smart Hair Comb...');
    
    // Check browser compatibility
    const isCompatible = checkBrowserCompatibility();
    if (!isCompatible) {
        showNotification('Your browser may not be fully compatible. Please try Chrome, Firefox, or Safari for the best experience.', 'error');
        document.getElementById('browserNotice').classList.remove('hidden');
    }
    
    // Check if running on HTTPS or localhost
    const isSecure = location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1';
    if (!isSecure) {
        document.getElementById('browserNotice').classList.remove('hidden');
        showNotification('Camera features require HTTPS or localhost. Please use image upload instead.', 'error');
    }
    
    // Initialize the model
    await initModel();
    
    showNotification('Smart Hair Comb ready! Upload an image or start the camera to begin analysis.', 'info');
});

// Check browser compatibility
function checkBrowserCompatibility() {
    const isChrome = /Chrome/.test(navigator.userAgent) && /Google Inc/.test(navigator.vendor);
    const isFirefox = /Firefox/.test(navigator.userAgent);
    const isSafari = /Safari/.test(navigator.userAgent) && /Apple Computer/.test(navigator.vendor);
    const isEdge = /Edg/.test(navigator.userAgent);
    
    const hasWebRTC = !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia);
    const hasCanvas = !!document.createElement('canvas').getContext;
    const hasFileAPI = !!(window.File && window.FileReader && window.FileList && window.Blob);
    
    return (isChrome || isFirefox || isSafari || isEdge) && hasWebRTC && hasCanvas && hasFileAPI;
}

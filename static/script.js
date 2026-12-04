/**
 * ========================================================
 * PlantGuard AI - Frontend JavaScript
 * Plant Disease Detection & Advisory System
 * With SQLite History Support
 * ========================================================
 */

// ===================== NAVIGATION TOGGLE =====================
document.addEventListener('DOMContentLoaded', function() {
    const navToggle = document.getElementById('navToggle');
    const navLinks = document.querySelector('.nav-links');

    if (navToggle) {
        navToggle.addEventListener('click', function() {
            navLinks.classList.toggle('active');
        });
    }

    document.addEventListener('click', function(e) {
        if (navLinks && !e.target.closest('.nav-container')) {
            navLinks.classList.remove('active');
        }
    });
});

// ===================== SCAN PAGE LOGIC =====================

// ===================== FILE UPLOAD HANDLING =====================

const fileInput = document.getElementById('fileInput');
const uploadArea = document.getElementById('uploadArea');
const uploadContent = document.getElementById('uploadContent');
const imagePreview = document.getElementById('imagePreview');
const detectBtn = document.getElementById('detectBtn');
const clearBtn = document.getElementById('clearBtn');
const resultsPanel = document.getElementById('resultsPanel');

let selectedFile = null;

if (uploadArea) {
    uploadArea.addEventListener('click', function() {
        if (!selectedFile) fileInput.click();
    });

    uploadArea.addEventListener('dragover', function(e) {
        e.preventDefault();
        uploadArea.classList.add('dragover');
    });

    uploadArea.addEventListener('dragleave', function() {
        uploadArea.classList.remove('dragover');
    });

    uploadArea.addEventListener('drop', function(e) {
        e.preventDefault();
        uploadArea.classList.remove('dragover');
        if (e.dataTransfer.files.length > 0) handleFileSelect(e.dataTransfer.files[0]);
    });

    fileInput.addEventListener('change', function() {
        if (this.files.length > 0) handleFileSelect(this.files[0]);
    });
}

function handleFileSelect(file) {
    const allowedTypes = ['image/jpeg', 'image/png', 'image/gif', 'image/bmp', 'image/webp'];
    if (!allowedTypes.includes(file.type)) {
        alert('Invalid file type. Please upload JPG, PNG, GIF, BMP, or WebP.');
        return;
    }
    if (file.size > 16 * 1024 * 1024) {
        alert('File too large. Maximum 16MB.');
        return;
    }

    selectedFile = file;
    const reader = new FileReader();
    reader.onload = function(e) {
        imagePreview.src = e.target.result;
        imagePreview.style.display = 'block';
        uploadContent.style.display = 'none';
        detectBtn.disabled = false;
        clearBtn.style.display = 'inline-flex';
    };
    reader.readAsDataURL(file);
}

if (clearBtn) {
    clearBtn.addEventListener('click', function(e) {
        e.stopPropagation();
        clearUpload();
    });
}

function clearUpload() {
    selectedFile = null;
    fileInput.value = '';
    imagePreview.style.display = 'none';
    imagePreview.src = '';
    uploadContent.style.display = 'flex';
    detectBtn.disabled = true;
    clearBtn.style.display = 'none';
    if (resultsPanel) resultsPanel.style.display = 'none';
}

// ===================== DETECTION LOGIC =====================

if (detectBtn) {
    detectBtn.addEventListener('click', function() {
        if (!selectedFile) return;
        runBackendDetection();
    });
}

function runBackendDetection() {
    showLoading();
    const formData = new FormData();
    formData.append('image', selectedFile);

    fetch('/predict', { method: 'POST', body: formData })
        .then(async response => {
            const data = await response.json().catch(() => ({}));
            if (!response.ok) {
                throw new Error(data.error || `Server error (${response.status})`);
            }
            return data;
        })
        .then(data => {
            if (data.error) {
                alert('Error: ' + data.error);
                hideLoading();
                return;
            }
            displayResults(data);
        })
        .catch(error => {
            console.error('Error:', error);
            const isNetworkError = error instanceof TypeError || /Failed to fetch|NetworkError/i.test(error.message);
            alert(isNetworkError
                ? 'Could not connect to backend. Please ensure Flask server is running.'
                : 'Detection failed: ' + error.message);
            hideLoading();
        });
}

function showLoading() {
    resultsPanel.style.display = 'block';
    document.getElementById('loadingSpinner').style.display = 'block';
    document.getElementById('resultsContent').style.display = 'none';
    document.querySelectorAll('.loading-step').forEach(step => {
        step.classList.remove('active', 'done');
    });

    // Animate loading steps
    const steps = ['step1', 'step2', 'step3', 'step4'];
    let stepIndex = 0;

    const stepInterval = setInterval(function() {
        if (stepIndex > 0) {
            document.getElementById(steps[stepIndex - 1]).classList.remove('active');
            document.getElementById(steps[stepIndex - 1]).classList.add('done');
        }
        if (stepIndex < steps.length) {
            document.getElementById(steps[stepIndex]).classList.add('active');
            stepIndex++;
        } else {
            clearInterval(stepInterval);
        }
    }, 600);
}

function hideLoading() {
    document.getElementById('loadingSpinner').style.display = 'none';
}

function displayResults(data) {
    hideLoading();
    document.getElementById('resultsContent').style.display = 'block';

    const statusCard = document.getElementById('statusCard');
    const statusIcon = document.getElementById('statusIcon');
    const statusValue = document.getElementById('statusValue');
    const confidenceValue = document.getElementById('confidenceValue');

    statusCard.className = 'result-card status-card ' + data.status.toLowerCase();
    statusValue.textContent = data.status;
    confidenceValue.textContent = data.confidence + '%';

    if (data.status === 'Healthy') {
        statusIcon.innerHTML = '<i class="fas fa-check-circle"></i>';
    } else {
        statusIcon.innerHTML = '<i class="fas fa-exclamation-triangle"></i>';
    }

    // Disease info
    const diseaseCard = document.getElementById('diseaseCard');
    const advisorySection = document.getElementById('advisorySection');

    if (data.disease && data.status === 'Diseased') {
        diseaseCard.style.display = 'block';
        document.getElementById('diseaseName').textContent = data.disease;
        document.getElementById('diseaseConfidence').textContent = (data.disease_confidence || data.confidence) + '%';
        document.getElementById('confidenceFill').style.width = (data.disease_confidence || data.confidence) + '%';

        if (data.advisory) {
            advisorySection.style.display = 'block';
            document.getElementById('advFertilizer').textContent = data.advisory.fertilizer;
            document.getElementById('advWater').textContent = data.advisory.water;
            document.getElementById('advSoil').textContent = data.advisory.soil;
            document.getElementById('advClimate').textContent = data.advisory.climate;
            document.getElementById('advPollution').textContent = data.advisory.pollution;
        }
    } else {
        diseaseCard.style.display = 'none';
        advisorySection.style.display = 'none';
    }

    // Show plant name for healthy
    if (data.disease && data.status === 'Healthy') {
        diseaseCard.style.display = 'block';
        document.getElementById('diseaseName').textContent = data.disease;
        document.getElementById('diseaseConfidence').textContent = data.confidence + '%';
        document.getElementById('confidenceFill').style.width = data.confidence + '%';
        diseaseCard.querySelector('h4').innerHTML = '<i class="fas fa-leaf" style="color:var(--healthy)"></i> Identified Plant';
    }

    // Show "saved to history" notice
    const historySaved = document.getElementById('historySaved');
    if (historySaved) {
        historySaved.style.display = 'flex';
    }

    resultsPanel.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// ===================== HERO PARTICLES =====================
const particlesContainer = document.getElementById('particles');
if (particlesContainer) {
    for (let i = 0; i < 20; i++) {
        const particle = document.createElement('div');
        particle.style.cssText = `
            position: absolute;
            width: ${Math.random() * 8 + 3}px;
            height: ${Math.random() * 8 + 3}px;
            background: rgba(76, 175, 80, ${Math.random() * 0.3 + 0.1});
            border-radius: 50%;
            top: ${Math.random() * 100}%;
            left: ${Math.random() * 100}%;
            animation: float ${Math.random() * 4 + 3}s ease-in-out infinite;
            animation-delay: ${Math.random() * 2}s;
        `;
        particlesContainer.appendChild(particle);
    }
}

/**
 * Twitter Sentiment Analysis - Main JavaScript
 * Handles form submission, API calls, and dynamic UI updates
 */

document.addEventListener('DOMContentLoaded', function() {
    // DOM Elements
    const sentimentForm = document.getElementById('sentimentForm');
    const searchInput = document.getElementById('searchQuery');
    const loadingIndicator = document.getElementById('loading');
    const resultsSection = document.getElementById('results');
    const newSearchBtn = document.getElementById('newSearchBtn');
    const downloadBtn = document.getElementById('downloadBtn');
    
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Event Listeners
    if (sentimentForm) {
        sentimentForm.addEventListener('submit', handleFormSubmit);
    }
    
    if (newSearchBtn) {
        newSearchBtn.addEventListener('click', resetForm);
    }
    
    // Functions
    async function handleFormSubmit(e) {
        e.preventDefault();
        
        const query = searchInput.value.trim();
        
        if (!query) {
            showAlert('Please enter a search term', 'warning');
            return;
        }
        
        try {
            // Show loading state
            toggleLoading(true);
            
            // Analyze sentiment
            const result = await analyzeSentiment(query);
            
            if (result.error) {
                throw new Error(result.error);
            }
            
            // Display results
            displayResults(result);
            
            // Scroll to results
            resultsSection.scrollIntoView({ behavior: 'smooth' });
            
        } catch (error) {
            console.error('Error:', error);
            showAlert(error.message || 'An error occurred. Please try again.', 'danger');
        } finally {
            toggleLoading(false);
        }
    }
    
    async function analyzeSentiment(query) {
        const formData = new FormData();
        formData.append('query', query);
        
        const response = await fetch('/analyze', {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            const error = await response.json().catch(() => ({}));
            throw new Error(error.message || 'Failed to analyze tweets');
        }
        
        return await response.json();
    }
    
    function displayResults(data) {
        if (!data.visualizations || data.visualizations.length === 0) {
            throw new Error('No visualization data available');
        }
        
        // Update sentiment distribution chart
        const sentimentChart = document.getElementById('sentimentChart');
        if (sentimentChart) {
            sentimentChart.src = data.visualizations[0];
            sentimentChart.onload = () => {
                // Add animation when image loads
                sentimentChart.classList.add('animate-fade-in');
            };
        }
        
        // Update word clouds
        data.visualizations.forEach(imgPath => {
            if (imgPath.includes('negative')) {
                updateWordCloud('wordcloudNegative', imgPath);
            } else if (imgPath.includes('neutral')) {
                updateWordCloud('wordcloudNeutral', imgPath);
            } else if (imgPath.includes('positive')) {
                updateWordCloud('wordcloudPositive', imgPath);
            }
        });
        
        // Update download link
        if (downloadBtn) {
            downloadBtn.href = data.results_file;
        }
        
        // Show results section
        resultsSection.classList.remove('d-none');
        resultsSection.classList.add('show');
    }
    
    function updateWordCloud(elementId, imgPath) {
        const element = document.getElementById(elementId);
        if (element) {
            // Create a new image to preload
            const img = new Image();
            img.src = imgPath;
            img.onload = function() {
                // Once loaded, update the source and add animation
                element.src = imgPath;
                element.classList.add('animate-fade-in');
            };
        }
    }
    
    function toggleLoading(isLoading) {
        if (isLoading) {
            loadingIndicator.classList.remove('d-none');
            if (resultsSection) {
                resultsSection.classList.add('d-none');
            }
        } else {
            loadingIndicator.classList.add('d-none');
        }
    }
    
    function resetForm() {
        if (sentimentForm) {
            sentimentForm.reset();
        }
        if (resultsSection) {
            resultsSection.classList.add('d-none');
            resultsSection.classList.remove('show');
        }
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });
        
        // Focus on search input
        if (searchInput) {
            searchInput.focus();
        }
    }
    
    function showAlert(message, type = 'info') {
        // Remove any existing alerts
        const existingAlert = document.querySelector('.alert');
        if (existingAlert) {
            existingAlert.remove();
        }
        
        // Create alert element
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
        alertDiv.role = 'alert';
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        `;
        
        // Add alert to the page
        const mainContent = document.querySelector('main');
        if (mainContent) {
            mainContent.insertBefore(alertDiv, mainContent.firstChild);
            
            // Auto-dismiss after 5 seconds
            setTimeout(() => {
                const alert = bootstrap.Alert.getOrCreateInstance(alertDiv);
                alert.close();
            }, 5000);
        }
    }
    
    // Initialize any charts or additional UI components
    function initializeUI() {
        // Add any additional UI initialization code here
    }
    
    // Initialize the application
    initializeUI();
});

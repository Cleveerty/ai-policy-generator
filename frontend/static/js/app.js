// ========================================
// AI Policy Generator - Frontend JavaScript
// ========================================

// API Base URL
const API_BASE_URL = 'http://localhost:8000/api';

// State Management
let currentState = {
    selectedDocumentType: null,
    currentDocument: null,
    formData: null,
    documents: []
};

// Document Type Icons & Labels
const documentTypes = {
    privacy_policy: { label: 'Privacy Policy', icon: '🔒' },
    terms_of_service: { label: 'Terms of Service', icon: '📝' },
    return_policy: { label: 'Return Policy', icon: '↩️' },
    cookie_policy: { label: 'Cookie Policy', icon: '🍪' },
    disclaimer: { label: 'Disclaimer', icon: '⚠️' },
    service_agreement: { label: 'Service Agreement', icon: '✍️' }
};

// ========================================
// Initialization
// ========================================

document.addEventListener('DOMContentLoaded', function() {
    initializeEventListeners();
    loadRecentDocuments();
});

// ========================================
// Event Listeners
// ========================================

function initializeEventListeners() {
    // Document type selection
    document.querySelectorAll('.doc-type-btn').forEach(btn => {
        btn.addEventListener('click', selectDocumentType);
    });
    
    // Form submission
    const form = document.getElementById('document-form');
    if (form) {
        form.addEventListener('submit', generateDocument);
    }
    
    // Back button
    const backBtn = document.getElementById('back-btn');
    if (backBtn) {
        backBtn.addEventListener('click', goBack);
    }
    
    // Export & Action buttons
    document.getElementById('export-pdf-btn')?.addEventListener('click', () => exportDocument('pdf'));
    document.getElementById('export-docx-btn')?.addEventListener('click', () => exportDocument('docx'));
    document.getElementById('copy-text-btn')?.addEventListener('click', copyToClipboard);
    document.getElementById('new-document-btn')?.addEventListener('click', resetForm);
    
    // Modal close
    document.querySelector('.close-btn')?.addEventListener('click', closeErrorModal);
}

// ========================================
// Document Type Selection
// ========================================

function selectDocumentType(event) {
    const btn = event.currentTarget;
    const docType = btn.dataset.type;
    
    // Update active state
    document.querySelectorAll('.doc-type-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    
    // Update state
    currentState.selectedDocumentType = docType;
    
    // Move to next step
    showStep(2);
}

// ========================================
// Form Generation
// ========================================

async function generateDocument(event) {
    event.preventDefault();
    
    // Collect form data
    const formData = new FormData(document.getElementById('document-form'));
    const inputs = {
        title: formData.get('title'),
        company_name: formData.get('company_name'),
        service_name: formData.get('service_name'),
        language: formData.get('language'),
        additional_info: formData.get('additional_info')
    };
    
    // Show loading state
    showStep(3);
    
    try {
        // Call API
        const response = await fetch(`${API_BASE_URL}/documents/generate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                title: inputs.title,
                document_type: currentState.selectedDocumentType,
                user_inputs: inputs,
                language: inputs.language
            })
        });
        
        if (!response.ok) {
            throw new Error(`API Error: ${response.statusText}`);
        }
        
        const document = await response.json();
        currentState.currentDocument = document;
        currentState.formData = inputs;
        
        // Display generated document
        displayGeneratedDocument(document);
        showStep(4);
        
        // Add to recent documents
        addRecentDocument(document);
        
    } catch (error) {
        console.error('Error generating document:', error);
        showError(`Failed to generate document: ${error.message}`);
        showStep(2);
    }
}

// ========================================
// Display Generated Document
// ========================================

function displayGeneratedDocument(document) {
    const previewContent = document.getElementById('preview-content');
    previewContent.innerHTML = `<h3>${document.title}</h3><p>${document.content}</p>`;
}

// ========================================
// Export Document
// ========================================

async function exportDocument(format) {
    if (!currentState.currentDocument) {
        showError('No document to export');
        return;
    }
    
    try {
        const response = await fetch(
            `${API_BASE_URL}/documents/${currentState.currentDocument.id}/export?format=${format}`,
            { method: 'POST' }
        );
        
        if (!response.ok) {
            throw new Error('Export failed');
        }
        
        // Download file
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `${currentState.currentDocument.title}.${format}`;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
        
    } catch (error) {
        console.error('Export error:', error);
        showError(`Failed to export document: ${error.message}`);
    }
}

// ========================================
// Utilities
// ========================================

function showStep(stepNumber) {
    document.querySelectorAll('.step').forEach(step => {
        step.classList.add('hidden');
    });
    document.getElementById(`step-${stepNumber}`).classList.remove('hidden');
}

function goBack() {
    showStep(1);
    resetFormInputs();
}

function resetForm() {
    currentState.selectedDocumentType = null;
    currentState.currentDocument = null;
    document.querySelectorAll('.doc-type-btn').forEach(b => b.classList.remove('active'));
    resetFormInputs();
    showStep(1);
}

function resetFormInputs() {
    document.getElementById('document-form')?.reset();
}

function copyToClipboard() {
    if (!currentState.currentDocument) {
        showError('No document to copy');
        return;
    }
    
    const text = currentState.currentDocument.content;
    navigator.clipboard.writeText(text).then(() => {
        alert('Document copied to clipboard!');
    }).catch(err => {
        showError('Failed to copy to clipboard: ' + err.message);
    });
}

// ========================================
// Recent Documents
// ========================================

async function loadRecentDocuments() {
    try {
        const response = await fetch(`${API_BASE_URL}/documents?limit=5`);
        if (response.ok) {
            const documents = await response.json();
            displayRecentDocuments(documents);
        }
    } catch (error) {
        console.error('Error loading recent documents:', error);
    }
}

function addRecentDocument(document) {
    currentState.documents.unshift(document);
    displayRecentDocuments(currentState.documents.slice(0, 5));
}

function displayRecentDocuments(documents) {
    const container = document.getElementById('recent-documents');
    
    if (!documents || documents.length === 0) {
        container.innerHTML = '<p class="empty-state">No documents generated yet</p>';
        return;
    }
    
    container.innerHTML = documents.map(doc => `
        <div class="document-item" onclick="viewDocument(${doc.id})">
            <div class="document-item-title">${doc.title}</div>
            <div class="document-item-date">${formatDate(doc.created_at)}</div>
        </div>
    `).join('');
}

function viewDocument(documentId) {
    const doc = currentState.documents.find(d => d.id === documentId);
    if (doc) {
        currentState.currentDocument = doc;
        displayGeneratedDocument(doc);
        showStep(4);
    }
}

// ========================================
// Error Handling
// ========================================

function showError(message) {
    const errorModal = document.getElementById('error-modal');
    const errorMessage = document.getElementById('error-message');
    errorMessage.textContent = message;
    errorModal.classList.remove('hidden');
}

function closeErrorModal() {
    document.getElementById('error-modal').classList.add('hidden');
}

// ========================================
// Helpers
// ========================================

function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

// Log initialization
console.log('✨ AI Policy Generator - Frontend Initialized');

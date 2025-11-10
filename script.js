// Mobile Navigation Toggle
const hamburger = document.querySelector('.hamburger');
const navMenu = document.querySelector('.nav-menu');

hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('active');
    navMenu.classList.toggle('active');
});

// Close mobile menu when clicking on a link
document.querySelectorAll('.nav-link').forEach(n => n.addEventListener('click', () => {
    hamburger.classList.remove('active');
    navMenu.classList.remove('active');
}));

// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Scroll to section function
function scrollToSection(sectionId) {
    document.getElementById(sectionId).scrollIntoView({
        behavior: 'smooth'
    });
}

// Tracking system
const trackingData = {
    'TJ123456': { status: 'In Transit', location: 'Shanghai Port', estimated: '2024-12-28' },
    'TJ789012': { status: 'Delivered', location: 'New York Warehouse', delivered: '2024-12-20' },
    'TJ345678': { status: 'Processing', location: 'Warehouse', estimated: '2024-12-30' }
};

function trackShipment() {
    const trackingNumber = document.getElementById('trackingNumber').value.trim();
    const resultDiv = document.getElementById('trackingResult');
    
    if (!trackingNumber) {
        resultDiv.innerHTML = '<p style="color: #e74c3c;">Please enter a tracking number</p>';
        return;
    }
    
    const shipment = trackingData[trackingNumber];
    
    if (shipment) {
        let html = `
            <h3>Tracking: ${trackingNumber}</h3>
            <p><strong>Status:</strong> ${shipment.status}</p>
            <p><strong>Current Location:</strong> ${shipment.location}</p>
        `;
        
        if (shipment.status === 'Delivered') {
            html += `<p><strong>Delivered on:</strong> ${shipment.delivered}</p>`;
        } else {
            html += `<p><strong>Estimated Delivery:</strong> ${shipment.estimated}</p>`;
        }
        
        resultDiv.innerHTML = html;
    } else {
        resultDiv.innerHTML = '<p style="color: #e74c3c;">Tracking number not found. Please check and try again.</p>';
    }
}

// Contact form handling
document.getElementById('contactForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const formData = new FormData(this);
    const data = Object.fromEntries(formData);
    
    // Here you would typically send the data to your Python backend
    console.log('Form submitted:', data);
    
    alert('Thank you for your message! We will get back to you soon.');
    this.reset();
});

// Add scroll effect to navbar
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 100) {
        navbar.style.background = 'rgba(44, 62, 80, 0.95)';
        navbar.style.backdropFilter = 'blur(10px)';
    } else {
        navbar.style.background = '#2c3e50';
        navbar.style.backdropFilter = 'none';
    }
});
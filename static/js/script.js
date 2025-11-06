// JavaScript for SmartPhone Finder

// Update weight displays and total
function updateWeights() {
    // Get all weight values
    const weights = {
        harga: parseFloat(document.getElementById('weight_harga').value),
        kamera: parseFloat(document.getElementById('weight_kamera').value),
        ram: parseFloat(document.getElementById('weight_ram').value),
        baterai: parseFloat(document.getElementById('weight_baterai').value),
        storage: parseFloat(document.getElementById('weight_storage').value)
    };
    
    // Calculate total
    const total = weights.harga + weights.kamera + weights.ram + weights.baterai + weights.storage;
    
    // Update displays
    document.getElementById('weight_harga_display').textContent = Math.round(weights.harga * 100) + '%';
    document.getElementById('weight_kamera_display').textContent = Math.round(weights.kamera * 100) + '%';
    document.getElementById('weight_ram_display').textContent = Math.round(weights.ram * 100) + '%';
    document.getElementById('weight_baterai_display').textContent = Math.round(weights.baterai * 100) + '%';
    document.getElementById('weight_storage_display').textContent = Math.round(weights.storage * 100) + '%';
    document.getElementById('total_weight_display').textContent = Math.round(total * 100) + '%';
    
    // Change color based on total
    const totalDisplay = document.getElementById('total_weight_display');
    const alertBox = totalDisplay.closest('.alert');
    
    if (Math.abs(total - 1.0) < 0.01) {
        alertBox.className = 'alert alert-success d-flex justify-content-between align-items-center';
    } else {
        alertBox.className = 'alert alert-warning d-flex justify-content-between align-items-center';
    }
}

// Smooth scroll to sections
document.addEventListener('DOMContentLoaded', function() {
    // Smooth scroll for anchor links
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
    
    // Initialize tooltips if Bootstrap tooltips are used
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Form validation
    const form = document.getElementById('criteriaForm');
    if (form) {
        form.addEventListener('submit', function(e) {
            // Get total weight
            const weights = {
                harga: parseFloat(document.getElementById('weight_harga').value),
                kamera: parseFloat(document.getElementById('weight_kamera').value),
                ram: parseFloat(document.getElementById('weight_ram').value),
                baterai: parseFloat(document.getElementById('weight_baterai').value),
                storage: parseFloat(document.getElementById('weight_storage').value)
            };
            
            const total = weights.harga + weights.kamera + weights.ram + weights.baterai + weights.storage;
            
            // Check if at least one weight is non-zero
            if (total === 0) {
                e.preventDefault();
                alert('Mohon atur minimal satu kriteria dengan bobot lebih dari 0!');
                return false;
            }
            
            // Show loading state
            const submitBtn = form.querySelector('button[type="submit"]');
            submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Menghitung...';
            submitBtn.disabled = true;
        });
    }
});

// Add animation on scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe all cards
document.addEventListener('DOMContentLoaded', function() {
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        observer.observe(card);
    });
});

// Preset weight configurations
function setPreset(preset) {
    const presets = {
        'balanced': {
            harga: 0.2,
            kamera: 0.2,
            ram: 0.2,
            baterai: 0.2,
            storage: 0.2
        },
        'budget': {
            harga: 0.5,
            kamera: 0.15,
            ram: 0.15,
            baterai: 0.1,
            storage: 0.1
        },
        'camera': {
            harga: 0.1,
            kamera: 0.5,
            ram: 0.15,
            baterai: 0.15,
            storage: 0.1
        },
        'performance': {
            harga: 0.1,
            kamera: 0.1,
            ram: 0.4,
            baterai: 0.2,
            storage: 0.2
        },
        'battery': {
            harga: 0.15,
            kamera: 0.15,
            ram: 0.15,
            baterai: 0.4,
            storage: 0.15
        }
    };
    
    if (presets[preset]) {
        const config = presets[preset];
        document.getElementById('weight_harga').value = config.harga;
        document.getElementById('weight_kamera').value = config.kamera;
        document.getElementById('weight_ram').value = config.ram;
        document.getElementById('weight_baterai').value = config.baterai;
        document.getElementById('weight_storage').value = config.storage;
        updateWeights();
    }
}

// Format number to Indonesian Rupiah
function formatRupiah(number) {
    return new Intl.NumberFormat('id-ID', {
        style: 'currency',
        currency: 'IDR',
        minimumFractionDigits: 0
    }).format(number);
}

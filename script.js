// Navbar scroll
const navbar = document.getElementById('navbar');
if (navbar) {
  window.addEventListener('scroll', () => {
    navbar.classList.toggle('scrolled', window.scrollY > 60);
  });
}

// Mobile hamburger
const hamburger = document.getElementById('hamburger');
const navMenu   = document.getElementById('navMenu');
if (hamburger && navMenu) {
  hamburger.addEventListener('click', () => navMenu.classList.toggle('open'));
  document.addEventListener('click', e => {
    if (!hamburger.contains(e.target) && !navMenu.contains(e.target)) navMenu.classList.remove('open');
  });
}

// Scroll reveal
const io = new IntersectionObserver((entries) => {
  entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); io.unobserve(e.target); } });
}, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

document.querySelectorAll('.reveal, .reveal-left, .reveal-right').forEach(el => io.observe(el));

// Form handler
function handleForm(e) {
  e.preventDefault();
  const btn = e.target.querySelector('button[type="submit"]');
  btn.innerHTML = '<i class="fa-solid fa-circle-check"></i> Request Sent!';
  btn.style.background = '#22c55e';
  setTimeout(() => {
    btn.innerHTML = 'Request Appointment <i class="fa-solid fa-paper-plane"></i>';
    btn.style.background = '';
    e.target.reset();
  }, 3000);
}

// WhatsApp Widget Logic
document.addEventListener('DOMContentLoaded', () => {
  const waPopup = document.getElementById('waPopup');
  
  window.toggleWaPopup = function() {
    if(waPopup) waPopup.classList.toggle('active');
  }
  
  window.closeWaPopup = function() {
    if(waPopup) waPopup.classList.remove('active');
  }

  // Open after 8 seconds
  setTimeout(() => {
    if(waPopup && !waPopup.classList.contains('active')) {
      waPopup.classList.add('active');
    }
  }, 8000);
});


// Nav scroll effect
(function() {
  var nav = document.getElementById('navbar');
  if (!nav) return;
  window.addEventListener('scroll', function() {
    nav.classList.toggle('scrolled', window.scrollY > 20);
  });
  // Mobile toggle
  var toggle = document.getElementById('navToggle');
  var links = document.getElementById('navLinks');
  if (toggle && links) {
    toggle.addEventListener('click', function() { links.classList.toggle('open'); });
    links.querySelectorAll('a').forEach(function(a) {
      a.addEventListener('click', function() { links.classList.remove('open'); });
    });
  }
})();

// AOS scroll animation
(function() {
  var observer = new IntersectionObserver(function(entries) {
    entries.forEach(function(entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('aos-animate');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.08 });
  document.querySelectorAll('[data-aos]').forEach(function(el) { observer.observe(el); });
})();

// Active nav link
(function() {
  var current = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(function(a) {
    var href = a.getAttribute('href');
    if (href === current || (current === '/' && href === '/website/')) {
      a.classList.add('active');
    }
  });
})();

// Nav + Footer loader
(function() {
  var navHTML =
  '<nav id="navbar">' +
    '<div class="container nav-inner">' +
      '<a href="/website/" class="nav-logo">Jiushu<span>.</span></a>' +
      '<button class="nav-toggle" id="navToggle" aria-label="Menu">' +
        '<span></span><span></span><span></span>' +
      '</button>' +
      '<ul class="nav-links" id="navLinks">' +
        '<li><a href="/website/" class="nav-link">Home</a></li>' +
        '<li><a href="/website/pages/products.html" class="nav-link">Products</a></li>' +
        '<li><a href="/website/index.html#industries" class="nav-link">Industries</a></li>' +
        '<li><a href="/website/index.html#why-us" class="nav-link">Why Us</a></li>' +
        '<li><a href="/website/pages/contact.html" class="nav-link">Contact</a></li>' +
        '<li><a href="/website/pages/inquiry.html" class="nav-cta nav-link">Request Quote</a></li>' +
      '</ul>' +
    '</div>' +
  '</nav>';

  var footerHTML =
  '<footer>' +
    '<div class="container">' +
      '<div class="footer-grid">' +
        '<div class="footer-col footer-brand">' +
          '<a href="/website/" class="logo nav-logo">Jiushu<span>.</span></a>' +
          '<p>Dongguan Jiushu Electronic Technology Co., Ltd. ISO 9001 certified custom cable manufacturer serving global clients since 2016.</p>' +
        '</div>' +
        '<div class="footer-col">' +
          '<h4>Products</h4>' +
          '<a href="/website/pages/products.html#medical">Medical Cables</a>' +
          '<a href="/website/pages/products.html#ev">EV Charging Cables</a>' +
          '<a href="/website/pages/products.html#industrial">Industrial Cables</a>' +
          '<a href="/website/pages/products.html#digital">3C Digital Cables</a>' +
        '</div>' +
        '<div class="footer-col">' +
          '<h4>Company</h4>' +
          '<a href="/website/index.html#why-us">Why Jiushu</a>' +
          '<a href="/website/index.html#industries">Industries</a>' +
          '<a href="/website/pages/contact.html">Contact</a>' +
          '<a href="/website/pages/inquiry.html">Request Quote</a>' +
        '</div>' +
        '<div class="footer-col">' +
          '<h4>Contact</h4>' +
          '<p>3F, No.15 Jiyuan St, Shijie</p>' +
          '<p>Dongguan, Guangdong, China</p>' +
          '<p>+86 13652636811</p>' +
          '<p>zzhtdxed@163.com</p>' +
        '</div>' +
      '</div>' +
      '<div class="footer-bottom">&copy; 2026 Jiushu Electronics. All rights reserved.</div>' +
    '</div>' +
  '</footer>';

  document.getElementById('nav-placeholder') && (document.getElementById('nav-placeholder').outerHTML = navHTML);
  document.getElementById('footer-placeholder') && (document.getElementById('footer-placeholder').outerHTML = footerHTML);
})();

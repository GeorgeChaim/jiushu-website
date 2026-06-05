// Admin auth guard
(function() {
  if (!sessionStorage.getItem('jiushu_admin')) {
    window.location.href = 'login.html';
    return;
  }
})();

// Default content data
var defaultData = {
  hero: {
    title: 'Precision Cable Solutions',
    subtitle: 'for Mission-Critical Industries',
    description: 'ISO 9001 certified manufacturer delivering custom wire harness and cable assemblies for medical, EV, industrial automation, and 3C electronics since 2016.'
  },
  products: [
    { id: 1, name: 'Medical Cables', tag: 'Medical Grade', tagClass: 'tag', features: 'ECG, EEG, patient monitor, MRI, oximetry cables', specs: 'ISO 13485, RoHS, REACH', active: true },
    { id: 2, name: 'EV Charging Cables', tag: 'EV Certified', tagClass: 'tag', features: 'High-voltage, liquid-cooled, charging pile cables', specs: 'TUV, UL, IEC 62893', active: true },
    { id: 3, name: 'Industrial Cables', tag: 'Industrial Grade', tagClass: 'tag', features: 'Drag chain, robot control, sensor, PV cables', specs: '5M+ flex cycles, oil/UV resistant', active: true },
    { id: 4, name: '3C Digital Cables', tag: 'Consumer', tagClass: 'tag', features: 'USB-C 240W, Lightning, braided, VR/AR cables', specs: 'USB 3.2, MFi certified', active: true }
  ],
  inquiries: JSON.parse(localStorage.getItem('jiushu_inquiries') || '[]'),
  siteSettings: {
    companyName: 'Dongguan Jiushu Electronic Technology Co., Ltd',
    email: 'zzhtdxed@163.com',
    phone: '+86 13652636811',
    phone2: '+86 13556771118',
    address: '3F, No.15 Jiyuan Street, Shijie Town, Dongguan, China',
    aboutText: 'Founded in 2016, ISO 9001 certified custom cable manufacturer with 2,000 sqm facility.'
  }
};

function loadData() {
  var saved = localStorage.getItem('jiushu_cms');
  if (saved) {
    var data = JSON.parse(saved);
    // Merge inquiries live
    data.inquiries = JSON.parse(localStorage.getItem('jiushu_inquiries') || '[]');
    return data;
  }
  return JSON.parse(JSON.stringify(defaultData));
}

function saveData(data) {
  localStorage.setItem('jiushu_cms', JSON.stringify(data));
}

function showToast(msg) {
  var t = document.createElement('div');
  t.className = 'toast show';
  t.textContent = msg;
  document.body.appendChild(t);
  setTimeout(function() { t.classList.remove('show'); setTimeout(function() { t.remove(); }, 300); }, 2500);
}

function renderDashboard(data) {
  var inquiries = data.inquiries || [];
  var newInq = inquiries.filter(function(i) { return !i._read; }).length;
  var recentInq = inquiries.slice(-5).reverse();
  return '<div class="pg-hdr"><div><h2>Dashboard</h2><div class="sub" style="color:#64748B;font-size:14px;margin-top:4px;">Welcome back, Admin</div></div></div>' +
    '<div class="cg">' +
    '<div class="sc"><div class="n">' + data.products.length + '</div><div class="l">Product Lines</div></div>' +
    '<div class="sc"><div class="n">' + inquiries.length + '</div><div class="l">Total Inquiries</div></div>' +
    '<div class="sc"><div class="n">' + newInq + '</div><div class="l">New (Unread)</div></div>' +
    '<div class="sc"><div class="n">' + (data.products.filter(function(p){return p.active;}).length) + '</div><div class="l">Active Products</div></div>' +
    '</div>' +
    '<div class="card"><h3 style="margin-bottom:16px;">Recent Inquiries</h3>' +
    (recentInq.length ? '<div class="tw"><table><tr><th>Name</th><th>Company</th><th>Product</th><th>Date</th><th>Status</th></tr>' +
    recentInq.map(function(i) {
      return '<tr><td>' + (i.name||'-') + '</td><td>' + (i.company||'-') + '</td><td>' + (i.product||'-') + '</td><td>' + new Date(i.timestamp).toLocaleDateString() + '</td><td><span class="' + (i._read ? 'tag tag-r' : 'tag tag-n') + '">' + (i._read ? 'Read' : 'New') + '</span></td></tr>';
    }).join('') + '</table></div>' : '<div class="es"><div class="ic">&#9993;</div><p>No inquiries yet</p></div>') +
    '</div>';
}

function renderProducts(data) {
  return '<div class="pg-hdr"><div><h2>Products</h2><div class="sub" style="color:#64748B;font-size:14px;margin-top:4px;">Manage your product catalog</div></div><button class="btn btn-p" onclick="addProduct()">+ Add Product</button></div>' +
    '<div class="card"><div class="tw"><table><tr><th>Name</th><th>Tag</th><th>Features</th><th>Specifications</th><th>Status</th><th>Actions</th></tr>' +
    data.products.map(function(p, i) {
      return '<tr><td><strong>' + p.name + '</strong></td><td><span class="' + (p.tagClass||'tag') + '">' + p.tag + '</span></td><td style="max-width:200px;font-size:13px;color:#64748B;">' + p.features + '</td><td style="font-size:13px;color:#64748B;">' + p.specs + '</td><td><span class="tag ' + (p.active ? 'tag-r' : '') + '">' + (p.active ? 'Active' : 'Inactive') + '</span></td><td><button class="btn btn-sm btn-p" onclick="editProduct(' + i + ')">Edit</button> <button class="btn btn-sm btn-d" onclick="deleteProduct(' + i + ')">Del</button></td></tr>';
    }).join('') + '</table></div></div>';
}

function renderInquiries(data) {
  var inquiries = data.inquiries || [];
  return '<div class="pg-hdr"><div><h2>Inquiries (' + inquiries.length + ')</h2><div class="sub" style="color:#64748B;font-size:14px;margin-top:4px;">Customer inquiries from the website</div></div><button class="btn btn-sm btn-s" onclick="exportInquiries()">Export CSV</button></div>' +
    (inquiries.length ? '<div class="card"><div class="tw"><table><tr><th>Date</th><th>Name</th><th>Email</th><th>Company</th><th>Product</th><th>Qty</th><th>Status</th><th>Action</th></tr>' +
    inquiries.slice().reverse().map(function(i, idx) {
      return '<tr>' +
        '<td style="font-size:13px;color:#64748B;">' + new Date(i.timestamp).toLocaleDateString() + '</td>' +
        '<td><strong>' + (i.name||'-') + '</strong></td>' +
        '<td><a href="mailto:' + i.email + '" style="color:#2563EB;text-decoration:none;">' + (i.email||'-') + '</a></td>' +
        '<td>' + (i.company||'-') + '</td>' +
        '<td>' + (i.product||'-') + '</td>' +
        '<td style="font-size:13px;">' + (i.quantity||'-') + '</td>' +
        '<td><span class="' + (i._read ? 'tag tag-r' : 'tag tag-n') + '">' + (i._read ? 'Read' : 'New') + '</span></td>' +
        '<td><button class="btn btn-sm ' + (i._read ? 'btn-p' : 'btn-s') + '" onclick="toggleInquiryRead(' + (inquiries.length - 1 - idx) + ')">' + (i._read ? 'Unread' : 'Mark Read') + '</button></td>' +
        '</tr>';
    }).join('') + '</table></div>' : '<div class="card"><div class="es"><div class="ic">&#9993;</div><p>No inquiries received yet</p></div></div>');
}

function renderHero(data) {
  var h = data.hero;
  return '<div class="pg-hdr"><div><h2>Hero Section</h2><div class="sub" style="color:#64748B;font-size:14px;margin-top:4px;">Edit the main banner content</div></div></div>' +
    '<div class="card"><div class="fg"><label>Headline</label><input type="text" id="hTitle" value="' + h.title.replace(/"/g,'&quot;') + '"></div>' +
    '<div class="fg"><label>Subheadline (Gradient Text)</label><input type="text" id="hSub" value="' + h.subtitle.replace(/"/g,'&quot;') + '"></div>' +
    '<div class="fg"><label>Description</label><textarea id="hDesc" rows="3">' + h.description.replace(/"/g,'&quot;') + '</textarea></div>' +
    '<button class="btn btn-p" onclick="saveHero()">Save Changes</button></div>';
}

function renderSettings(data) {
  var s = data.siteSettings;
  return '<div class="pg-hdr"><div><h2>Site Settings</h2><div class="sub" style="color:#64748B;font-size:14px;margin-top:4px;">Manage your company information</div></div></div>' +
    '<div class="card"><div class="fr"><div class="fg"><label>Company Name</label><input type="text" id="sCompany" value="' + (s.companyName||'').replace(/"/g,'&quot;') + '"></div>' +
    '<div class="fg"><label>Email</label><input type="email" id="sEmail" value="' + (s.email||'').replace(/"/g,'&quot;') + '"></div></div>' +
    '<div class="fr"><div class="fg"><label>Phone 1</label><input type="text" id="sPhone" value="' + (s.phone||'').replace(/"/g,'&quot;') + '"></div>' +
    '<div class="fg"><label>Phone 2</label><input type="text" id="sPhone2" value="' + (s.phone2||'').replace(/"/g,'&quot;') + '"></div></div>' +
    '<div class="fg"><label>Address</label><textarea id="sAddress" rows="2">' + (s.address||'').replace(/"/g,'&quot;') + '</textarea></div>' +
    '<div class="fg"><label>About Text</label><textarea id="sAbout" rows="3">' + (s.aboutText||'').replace(/"/g,'&quot;') + '</textarea></div>' +
    '<button class="btn btn-p" onclick="saveSettings()">Save Changes</button></div>';
}

// Navigation
var currentPage = 'dashboard';

function navigate(page) {
  currentPage = page;
  var data = loadData();
  var content = '';
  switch(page) {
    case 'dashboard': content = renderDashboard(data); break;
    case 'products': content = renderProducts(data); break;
    case 'inquiries': content = renderInquiries(data); break;
    case 'hero': content = renderHero(data); break;
    case 'settings': content = renderSettings(data); break;
  }
  document.getElementById('mainContent').innerHTML = content;
  document.querySelectorAll('.sidebar-nav a').forEach(function(a) {
    a.classList.toggle('active', a.dataset.page === page);
  });
}

document.addEventListener('DOMContentLoaded', function() {
  navigate('dashboard');
  document.querySelectorAll('.sidebar-nav a').forEach(function(a) {
    a.addEventListener('click', function(e) {
      e.preventDefault();
      navigate(this.dataset.page);
    });
  });
  document.getElementById('logoutBtn').addEventListener('click', function(e) {
    e.preventDefault();
    sessionStorage.removeItem('jiushu_admin');
    window.location.href = 'login.html';
  });
});

// CRUD
function addProduct() {
  var name = prompt('Product name:');
  if (!name) return;
  var data = loadData();
  data.products.push({
    id: Date.now(),
    name: name,
    tag: 'New',
    tagClass: 'tag',
    features: 'Edit to add features',
    specs: 'Edit to add specs',
    active: true
  });
  saveData(data);
  navigate('products');
  showToast('Product added');
}

function editProduct(idx) {
  var data = loadData();
  var p = data.products[idx];
  var name = prompt('Product name:', p.name);
  if (!name) return;
  p.name = name;
  p.tag = prompt('Tag:', p.tag) || p.tag;
  p.features = prompt('Features:', p.features) || p.features;
  p.specs = prompt('Specs:', p.specs) || p.specs;
  saveData(data);
  navigate('products');
  showToast('Product updated');
}

function deleteProduct(idx) {
  if (!confirm('Delete this product?')) return;
  var data = loadData();
  data.products.splice(idx, 1);
  saveData(data);
  navigate('products');
  showToast('Product deleted');
}

function toggleInquiryRead(idx) {
  var data = loadData();
  var i = data.inquiries[idx];
  if (i) {
    i._read = !i._read;
    var all = JSON.parse(localStorage.getItem('jiushu_inquiries') || '[]');
    if (all[idx]) all[idx]._read = i._read;
    localStorage.setItem('jiushu_inquiries', JSON.stringify(all));
    saveData(data);
    navigate('inquiries');
    showToast(i._read ? 'Marked as read' : 'Marked as unread');
  }
}

function exportInquiries() {
  var data = loadData();
  var inquiries = data.inquiries || [];
  if (!inquiries.length) { showToast('No inquiries to export'); return; }
  var csv = 'Date,Name,Email,Company,Phone,Product,Quantity,Timeline,Specs,Reference,Status\n';
  inquiries.forEach(function(i) {
    csv += (i.timestamp||'') + ',"' + (i.name||'') + '","' + (i.email||'') + '","' + (i.company||'') + '","' + (i.phone||'') + '","' + (i.product||'') + '","' + (i.quantity||'') + '","' + (i.timeline||'') + '","' + (i.specs||'').replace(/"/g,'""') + '","' + (i.reference||'') + '","' + (i._read ? 'Read' : 'New') + '"\n';
  });
  var blob = new Blob([csv], {type:'text/csv;charset=utf-8;'});
  var a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'inquiries_' + new Date().toISOString().slice(0,10) + '.csv';
  a.click();
  showToast('Exported!');
}

function saveHero() {
  var data = loadData();
  data.hero.title = document.getElementById('hTitle').value;
  data.hero.subtitle = document.getElementById('hSub').value;
  data.hero.description = document.getElementById('hDesc').value;
  saveData(data);
  showToast('Hero section updated!');
}

function saveSettings() {
  var data = loadData();
  data.siteSettings.companyName = document.getElementById('sCompany').value;
  data.siteSettings.email = document.getElementById('sEmail').value;
  data.siteSettings.phone = document.getElementById('sPhone').value;
  data.siteSettings.phone2 = document.getElementById('sPhone2').value;
  data.siteSettings.address = document.getElementById('sAddress').value;
  data.siteSettings.aboutText = document.getElementById('sAbout').value;
  saveData(data);
  showToast('Settings saved!');
}

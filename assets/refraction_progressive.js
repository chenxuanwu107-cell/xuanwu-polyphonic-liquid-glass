// SPDX-License-Identifier: LicenseRef-XCSOA-Individual-Independent-Professional-Use-0.1.0
/*!
 * Xuanwu Optional Rim-Refraction Progressive Enhancer (V2.0)
 * Zero dependencies. Safe to omit when dashboard runs under CSP script-src 'none'.
 * Applies SVG sRGB edge displacement ONLY on non-Edge Chromium functional chrome elements.
 * Safari (blank-panel bug) and Windows WebView2 / Edge ('Edg/' software feDisplacementMap stall)
 * automatically fall back to pure CSS saturate(180%) blur(20px) + 1px bevel rim highlight.
 */
(function () {
  if (typeof window === 'undefined' || typeof document === 'undefined') return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-transparency: reduce)').matches) return;
  var ua = navigator.userAgent || '';
  var isPureChromium = /Chrome\/|Chromium\//.test(ua) && !/Edg\/|OPR\/|Firefox\//.test(ua);
  if (!isPureChromium) return;

  function clampByte(val) {
    return Math.max(0, Math.min(255, Math.round(val)));
  }

  function buildDisplacementDataURI(w, h, rim) {
    var canvas = document.createElement('canvas');
    canvas.width = w;
    canvas.height = h;
    var ctx = canvas.getContext('2d');
    if (!ctx) return '';
    var img = ctx.createImageData(w, h);
    var d = img.data;
    for (var y = 0; y < h; y++) {
      for (var x = 0; x < w; x++) {
        var edge = Math.min(Math.min(x, w - 1 - x), Math.min(y, h - 1 - y));
        var active = edge < rim ? 1 : 0;
        var t = active * (1 - edge / rim);
        var curve = t * t;
        var nx = x < w / 2 ? 1 : -1;
        var ny = y < h / 2 ? 1 : -1;
        var idx = (y * w + x) * 4;
        d[idx] = clampByte(128 + nx * curve * 54);
        d[idx + 1] = clampByte(128 + ny * curve * 54);
        d[idx + 2] = 128;
        d[idx + 3] = 255;
      }
    }
    ctx.putImageData(img, 0, 0);
    return canvas.toDataURL('image/png');
  }

  function ensureDefsHost(svgNS) {
    var existing = document.getElementById('xw-refract-defs');
    if (existing) return existing;
    var svg = document.createElementNS(svgNS, 'svg');
    svg.setAttribute('width', '0');
    svg.setAttribute('height', '0');
    svg.style.position = 'absolute';
    var host = document.createElementNS(svgNS, 'defs');
    host.setAttribute('id', 'xw-refract-defs');
    svg.appendChild(host);
    document.body.appendChild(svg);
    return host;
  }

  function enhanceChrome() {
    var svgNS = 'http://www.w3.org/2000/svg';
    var host = ensureDefsHost(svgNS);
    var targets = document.querySelectorAll('.xw-glass-chrome[data-xw-refract]');
    targets.forEach(function (el, idx) {
      var rect = el.getBoundingClientRect();
      var w = Math.round(rect.width);
      var h = Math.round(rect.height);
      if (w < 40 || h < 28 || w > 1600 || h > 800) return;
      var uri = buildDisplacementDataURI(w, h, 14);
      if (!uri) return;
      var fid = 'xw-rf-' + idx;
      var filter = document.createElementNS(svgNS, 'filter');
      filter.setAttribute('id', fid);
      filter.setAttribute('color-interpolation-filters', 'sRGB');
      filter.innerHTML =
        '<feImage result="map" href="' + uri + '" x="0" y="0" width="' + w + '" height="' + h + '"/>' +
        '<feDisplacementMap in="SourceGraphic" in2="map" scale="18" xChannelSelector="R" yChannelSelector="G"/>';
      host.appendChild(filter);
      el.style.backdropFilter = 'url(#' + fid + ') saturate(180%) blur(20px)';
    });
  }

  var boot = document.readyState === 'complete'
    ? enhanceChrome
    : function () { window.addEventListener('load', enhanceChrome, { once: true }); };
  boot();
})();

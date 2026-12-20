/* Password screen for oakforest.juliangiordano.com (added 6 Dec 2026).
   Loaded first in every page's <head>. If this browser hasn't entered the
   password yet, it writes a password box into the page and turns the rest of
   the page's HTML into hidden, inert text (a <plaintext> element), so the
   maps, tiles and 3D never start. The correct password is remembered in this
   browser (localStorage), so every page opens after that.
   This keeps casual visitors out; it is not encryption (the repository is
   public by Julian's choice). Only a SHA-256 hash of the password is stored.
   20 Dec 2026, version 2: a slow hash (PBKDF2-SHA-256, 600,000 rounds, salt SALT2), so a
   guessed password takes far longer to test than with one plain SHA-256. To set or change the
   password: on the Mac double-click "3 For Julian/Make Site Password Hash.command" (or run
   tools/make_gate_hash.py), type the new password there, and put the hash it prints in HASH2.
   While HASH2 is empty the old SHA-256 check (HASH) still works, so nobody is locked out. Once
   HASH2 is set, delete HASH; everyone is asked once for the new password. */
(function () {
  var SALT = 'oak-forest-gate-v1';
  var HASH = '4fd16596fed3bc3045652e772990ad58d5edf31b488b2f61bc4916cbe9d293ef';
  var SALT2 = 'oak-forest-gate-v2';
  var HASH2 = '';           // PBKDF2 hash from make_gate_hash.py; when set, HASH is no longer used
  var ROUNDS = 600000;
  var KEY = 'oakforest-gate';
  var GOOD = HASH2 || HASH; // what an unlocked browser stores

  function has(store) { try { return window[store].getItem(KEY) === GOOD; } catch (e) { return false; } }
  if (has('localStorage') || has('sessionStorage')) {
    // Unlocked: start the offline cache (sw.js at the site's root; 20 Dec 2026). Never before unlocking.
    try {
      var me = document.currentScript && document.currentScript.src;
      if (me && 'serviceWorker' in navigator) {
        navigator.serviceWorker.register(new URL('../sw.js', me).href, { scope: new URL('../', me).href }).catch(function () {});
      }
    } catch (e) {}
    return;
  }

  document.title = 'Oak Forest';
  document.write(
    '<meta name="viewport" content="width=device-width, initial-scale=1">' +
    '<style>' +
    'html,body{margin:0;height:100%}' +
    'body{display:flex;align-items:center;justify-content:center;background:#2c5d73;' +
    'font-family:Georgia,"Times New Roman",serif;color:#1d2a30}' +
    '#of-gate{box-sizing:border-box;background:#f6f1e7;padding:32px 28px;border-radius:6px;width:min(340px,86vw);' +
    'box-shadow:0 10px 30px rgba(0,0,0,.25);text-align:center}' +
    '#of-gate h1{margin:0 0 6px;font-size:26px;font-weight:normal}' +
    '#of-gate p{margin:0 0 18px;font-size:15px;line-height:1.4;color:#4a5a60}' +
    '#of-gate input{box-sizing:border-box;width:100%;padding:10px 12px;font-size:16px;' +
    'border:1px solid #b9b2a3;border-radius:4px;background:#fff}' +
    '#of-gate button{margin-top:12px;width:100%;padding:10px;font-size:16px;border:0;border-radius:4px;' +
    'background:#2c5d73;color:#fff;cursor:pointer;font-family:inherit}' +
    '#of-gate-msg{margin:12px 0 0 !important;min-height:1.2em;font-size:14px !important;color:#a33 !important}' +
    '</style>' +
    '<form id="of-gate" autocomplete="off">' +
    '<h1>Oak Forest</h1>' +
    '<p>This site is private. Please enter the password.</p>' +
    '<input id="of-gate-pw" type="password" placeholder="Password" aria-label="Password" autofocus>' +
    '<button type="submit">Enter</button>' +
    '<p id="of-gate-msg" role="alert"></p>' +
    '</form>' +
    '<plaintext style="display:none">'
  );

  function sha256hex(text) {
    return crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)).then(function (buf) {
      return Array.prototype.map.call(new Uint8Array(buf), function (b) {
        return ('0' + b.toString(16)).slice(-2);
      }).join('');
    });
  }

  function pbkdf2hex(text) {
    var enc = new TextEncoder();
    return crypto.subtle.importKey('raw', enc.encode(text), 'PBKDF2', false, ['deriveBits']).then(function (k) {
      return crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: enc.encode(SALT2), iterations: ROUNDS }, k, 256);
    }).then(function (buf) {
      return Array.prototype.map.call(new Uint8Array(buf), function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
    });
  }

  function check(pw) { return HASH2 ? pbkdf2hex(pw) : sha256hex(SALT + ':' + pw); }

  function wire() {
    var form = document.getElementById('of-gate');
    var input = document.getElementById('of-gate-pw');
    var msg = document.getElementById('of-gate-msg');
    if (!form || form.dataset.wired) return;
    form.dataset.wired = '1';
    input.focus();
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (!(window.crypto && crypto.subtle && window.TextEncoder)) {
        msg.textContent = 'This browser cannot open the site. Please try another browser.';
        return;
      }
      msg.textContent = '';
      check(input.value).then(function (hex) {
        if (hex !== GOOD) {
          msg.textContent = 'That password is not right.';
          input.value = ''; input.focus();
          return;
        }
        try { localStorage.setItem(KEY, GOOD); } catch (e) {
          try { sessionStorage.setItem(KEY, GOOD); } catch (e2) {}
        }
        location.reload();
      });
    });
  }
  document.addEventListener('DOMContentLoaded', wire);
})();

// One place for the portfolio's small, everyday interactions.
const themeButton = document.querySelector('#theme-toggle');
const backToTopButton = document.querySelector('#back-to-top');
const contactForm = document.querySelector('#contact-form');
const emailInput = document.querySelector('#email');
const emailError = document.querySelector('#email-error');
const formStatus = document.querySelector('#form-status');

// A saved choice wins. Otherwise, keep the portfolio's original dark theme.
function setTheme(theme) {
  const isLight = theme === 'light';
  document.documentElement.dataset.theme = isLight ? 'light' : 'dark';
  themeButton.setAttribute('aria-pressed', String(isLight));
  themeButton.replaceChildren(document.createTextNode(isLight ? 'Dark mode ☾' : 'Light mode ☀'));
  themeButton.setAttribute('aria-label', isLight ? 'Switch to dark mode' : 'Switch to light mode');
}

let savedTheme = 'dark';
try {
  savedTheme = localStorage.getItem('portfolio-theme') || 'dark';
} catch {
  // The switch still works when browser storage is unavailable.
}
setTheme(savedTheme);
themeButton.hidden = false;

themeButton.addEventListener('click', function () {
  const nextTheme = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
  setTheme(nextTheme);
  try {
    localStorage.setItem('portfolio-theme', nextTheme);
  } catch {
    // No need to stop the interaction if the preference cannot be saved.
  }
});

// Use the browser's email-format rules, but show a helpful inline message.
function checkEmail() {
  emailInput.value = emailInput.value.trim();
  let message = '';
  if (!emailInput.value) {
    message = 'Please enter your email address.';
  } else if (emailInput.validity.typeMismatch) {
    message = 'Please enter a valid email address, such as you@example.com.';
  }
  emailError.textContent = message;
  emailError.hidden = !message;
  emailInput.setAttribute('aria-invalid', String(Boolean(message)));
  return !message;
}

// Only disable automatic validation once our custom handler is available.
// Other required fields still use native validation through reportValidity().
contactForm.noValidate = true;
contactForm.addEventListener('submit', function (event) {
  event.preventDefault();
  formStatus.textContent = '';
  if (!checkEmail()) {
    emailInput.focus();
    return;
  }
  if (!contactForm.reportValidity()) return;
  formStatus.textContent = 'Everything looks good! This is a demo, so your message has not been sent or saved. Please use my email link to get in touch.';
});

emailInput.addEventListener('blur', checkEmail);
emailInput.addEventListener('input', function () {
  formStatus.textContent = '';
  if (emailInput.getAttribute('aria-invalid') === 'true') checkEmail();
});
contactForm.addEventListener('input', function () {
  formStatus.textContent = '';
});

// Keep the floating shortcut out of sight until it is useful.
function updateBackToTop() {
  backToTopButton.hidden = window.scrollY <= 400;
}
window.addEventListener('scroll', updateBackToTop, { passive: true });
updateBackToTop();
backToTopButton.addEventListener('click', function () {
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  window.scrollTo({ top: 0, behavior: reduceMotion ? 'instant' : 'smooth' });
  // Leave keyboard users at a useful, visible place after returning to the top.
  document.querySelector('.brand').focus({ preventScroll: true });
});

const nav = document.querySelector('.nav');
const toggle = document.querySelector('.nav__toggle');
const modals = document.querySelectorAll('.modal');

function openModal(id) {
  modals.forEach(m => m.classList.remove('active'));
  const modal = document.getElementById(`modal-${id}`);
  if (modal) {
    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
  }
}

function closeModals() {
  modals.forEach(m => m.classList.remove('active'));
  document.body.style.overflow = '';
}

document.querySelectorAll('[data-modal]').forEach(el => {
  el.addEventListener('click', e => {
    e.preventDefault();
    openModal(el.dataset.modal);
  });
});

document.querySelectorAll('.modal__close, .modal__backdrop').forEach(el => {
  el.addEventListener('click', closeModals);
});

document.querySelectorAll('.modal__switch-btn').forEach(btn => {
  btn.addEventListener('click', () => openModal(btn.dataset.switch));
});

document.addEventListener('keydown', e => {
  if (e.key === 'Escape') closeModals();
});

document.querySelectorAll('.modal__form').forEach(form => {
  form.addEventListener('submit', e => {
    e.preventDefault();
    closeModals();
  });
});

if (toggle) {
  toggle.addEventListener('click', () => nav.classList.toggle('open'));
}

document.querySelectorAll('.nav__links a').forEach(link => {
  link.addEventListener('click', () => nav.classList.remove('open'));
});

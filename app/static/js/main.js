// Excursion Admin — основной JS

document.addEventListener('DOMContentLoaded', function () {
    // Закрытие flash-сообщений
    document.querySelectorAll('.alert .close').forEach(function (btn) {
        btn.addEventListener('click', function () {
            this.closest('.alert').remove();
        });
    });

    // Автоскрытие flash через 5 секунд
    setTimeout(function () {
        document.querySelectorAll('.alert').forEach(function (el) {
            el.style.transition = 'opacity 0.4s';
            el.style.opacity = '0';
            setTimeout(function () { el.remove(); }, 400);
        });
    }, 5000);

    // Подтверждение удаления
    document.querySelectorAll('[data-confirm]').forEach(function (el) {
        el.addEventListener('click', function (e) {
            if (!confirm(this.getAttribute('data-confirm'))) {
                e.preventDefault();
            }
        });
    });

    // Мобильное меню (если понадобится)
    var toggle = document.getElementById('nav-toggle');
    var nav = document.getElementById('navbar-nav');
    if (toggle && nav) {
        toggle.addEventListener('click', function () {
            nav.classList.toggle('open');
        });
    }
});
document.addEventListener('DOMContentLoaded', function() {
    // Confirmer suppression
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            if (form.querySelector('button[type="submit"]') && form.action.includes('supprimer')) {
                const confirmDelete = confirm('Voulez-vous vraiment supprimer cet élément ?');
                if (!confirmDelete) e.preventDefault();
            }
        });
    });

    // Effet focus inputs
    const inputs = document.querySelectorAll('input, textarea, select');
    inputs.forEach(input => {
        input.addEventListener('focus', () => input.style.borderColor = '#2980b9');
        input.addEventListener('blur', () => input.style.borderColor = '#ccc');
    });
});

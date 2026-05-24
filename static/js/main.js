// Auto-dismiss toasts after 4 seconds
document.addEventListener('DOMContentLoaded', function() {
    const toastElList = document.querySelectorAll('.toast');
    const toastList = [...toastElList].map(toastEl => {
        const toast = new bootstrap.Toast(toastEl, { delay: 4000 });
        toast.show();
        return toast;
    });
});
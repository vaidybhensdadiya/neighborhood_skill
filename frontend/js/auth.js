async function login(email, password) {
    const data = await apiCall('/api/auth/login/', 'POST',
        { email, password });
    if (data && data.access) {
        localStorage.setItem('access_token', data.access);
        localStorage.setItem('refresh_token', data.refresh);
        localStorage.setItem('user', JSON.stringify(data.user));
        window.location.href = 'dashboard.html';
    } else {
        showError('Invalid email or password');
    }
}

async function register(formData) {
    const data = await apiCall('/api/auth/register/', 'POST', formData);
    if (data && data.success) {
        alert('Registration successful! Please login.');
        window.location.href = 'login.html';
    } else {
        const errors = data ? (data.errors || data.message || JSON.stringify(data)) : 'Registration failed';
        showError(typeof errors === 'object' ? JSON.stringify(errors) : errors);
    }
}

function showError(message) {
    const el = document.getElementById('error-msg');
    if (el) {
        el.textContent = message;
        el.style.display = 'block';
    }
}

const API_BASE = 'http://127.0.0.1:8000';

async function apiCall(endpoint, method = 'GET', data = null) {
    const token = localStorage.getItem('access_token');
    const headers = { 'Content-Type': 'application/json' };
    if (token) headers['Authorization'] = `Bearer ${token}`;
    const config = { method, headers };
    if (data) config.body = JSON.stringify(data);
    try {
        const response = await fetch(API_BASE + endpoint, config);
        if (response.status === 401) {
            const refreshed = await refreshToken();
            if (refreshed) return apiCall(endpoint, method, data);
            return null;
        }
        const text = await response.text();
        try {
            return JSON.parse(text);
        } catch (e) {
            console.error('Invalid JSON response:', text);
            return { success: false, message: 'Server error' };
        }
    } catch (e) {
        console.error('API call failed:', e);
        return { success: false, message: e.message };
    }
}

async function refreshToken() {
    const refresh = localStorage.getItem('refresh_token');
    if (!refresh) {
        window.location.href = 'login.html';
        return false;
    }
    try {
        const res = await fetch(API_BASE + '/api/auth/refresh/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ refresh })
        });
        const data = await res.json();
        if (data.access) {
            localStorage.setItem('access_token', data.access);
            return true;
        }
    } catch (e) { }
    localStorage.clear();
    window.location.href = 'login.html';
    return false;
}

function requireAuth() {
    if (!localStorage.getItem('access_token')) {
        window.location.href = 'login.html';
    }
}

function getUser() {
    try {
        return JSON.parse(localStorage.getItem('user')) || {};
    } catch (e) {
        return {};
    }
}

function logout() {
    localStorage.clear();
    window.location.href = 'index.html';
}

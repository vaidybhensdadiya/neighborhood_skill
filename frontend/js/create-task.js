document.addEventListener('DOMContentLoaded', async () => {
    requireAuth();
    await loadSkillsDropdown();
    loadUserCredits();
    const form = document.getElementById('create-task-form');
    if (form) form.addEventListener('submit', submitTask);
});

async function loadSkillsDropdown() {
    const response = await apiCall('/api/skills/');
    const skills = response.data || [];
    const select = document.getElementById('skill');
    if (!select) return;
    select.innerHTML = '<option value="">Select a skill</option>';
    skills.forEach(skill => {
        const option = document.createElement('option');
        option.value = skill.id;
        option.textContent = (skill.icon || '') + ' ' + skill.name;
        select.appendChild(option);
    });
}

async function loadUserCredits() {
    const response = await apiCall('/api/auth/profile/');
    const user = response.data || response || {};
    const el = document.getElementById('credit-balance');
    if (el) el.textContent = (user.credits_balance || 0) + ' Credits';
}

async function submitTask(e) {
    e.preventDefault();
    const errorEl = document.getElementById('error-msg');
    if (errorEl) errorEl.style.display = 'none';
    try {
        const scheduledVal = document.getElementById('scheduled_time').value;
        const taskData = {
            title: document.getElementById('title').value.trim(),
            description: document.getElementById('description').value.trim(),
            skill_required: document.getElementById('skill').value || null,
            credits_offered: parseInt(document.getElementById('credits').value) || 10,
            scheduled_time: scheduledVal ? new Date(scheduledVal).toISOString() : null,
            location_text: document.getElementById('location').value.trim() || '',
        };
        const response = await apiCall('/api/tasks/', 'POST', taskData);
        if (response && response.success) {
            alert('Task posted successfully!');
            window.location.href = 'tasks.html';
        } else {
            const msg = response ?
                (response.errors ? JSON.stringify(response.errors) :
                    response.message || 'Failed') : 'Failed';
            if (errorEl) {
                errorEl.textContent = msg;
                errorEl.style.display = 'block';
            }
        }
    } catch (e) {
        if (errorEl) {
            errorEl.textContent = 'Error: ' + e.message;
            errorEl.style.display = 'block';
        }
    }
}

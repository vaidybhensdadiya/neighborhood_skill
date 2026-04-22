document.addEventListener('DOMContentLoaded', async () => {
    requireAuth();
    await loadProfile();

    const profileForm = document.getElementById('profile-form');
    if (profileForm) {
        profileForm.addEventListener('submit', updateProfile);
    }
});

async function loadProfile() {
    const response = await apiCall('/api/auth/profile/');
    const user = response.data || response || {};

    const fields = ['name', 'email', 'city', 'area', 'bio', 'phone'];
    fields.forEach(field => {
        const el = document.getElementById(field);
        if (el) el.value = user[field] || '';
    });

    const nameDisplay = document.getElementById('display-name');
    const creditsDisplay = document.getElementById('display-credits');
    const initialsDisplay = document.getElementById('initials');
    if (nameDisplay) nameDisplay.textContent = user.name || 'User';
    if (creditsDisplay) creditsDisplay.textContent = user.credits_balance || 0;
    if (initialsDisplay) {
        const name = user.name || 'U';
        initialsDisplay.textContent = name.split(' ')
            .map(n => n[0]).join('').toUpperCase().slice(0, 2);
    }

    const skillsRes = await apiCall('/api/auth/my-skills/');
    const skills = skillsRes.data || skillsRes || [];
    const skillsContainer = document.getElementById('my-skills');
    if (skillsContainer) {
        skillsContainer.innerHTML = skills.length
            ? skills.map(s => `
                <span class="bg-indigo-100 text-indigo-700 px-3 py-1 
                             rounded-full text-sm font-medium m-1 inline-block">
                    ${s.skill_name || s.name}
                </span>`).join('')
            : '<p class="text-gray-500 text-sm">No skills added yet</p>';
    }
}

async function updateProfile(e) {
    e.preventDefault();
    const data = {
        name: document.getElementById('name').value,
        city: document.getElementById('city').value,
        area: document.getElementById('area').value,
        bio: document.getElementById('bio').value,
        phone: document.getElementById('phone').value,
    };
    const response = await apiCall('/api/auth/profile/', 'PUT', data);
    if (response && response.success) {
        alert('Profile updated!');
        location.reload();
    } else {
        alert('Error updating profile');
    }
}

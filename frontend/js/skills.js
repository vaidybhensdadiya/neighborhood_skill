document.addEventListener('DOMContentLoaded', async () => {
    requireAuth();
    await loadAllSkills();
});

async function loadAllSkills() {
    const container = document.getElementById('skills-container');
    try {
        const skillsRes = await apiCall('/api/skills/');
        const skills = skillsRes.data || [];

        const myRes = await apiCall('/api/auth/my-skills/');
        let mySkills = [];
        if (myRes && Array.isArray(myRes.data)) {
            mySkills = myRes.data;
        } else if (Array.isArray(myRes)) {
            mySkills = myRes;
        }
        const mySkillIds = mySkills.map(s => s.skill_id || s.skill || s.id);

        if (!skills.length) {
            container.innerHTML = '<p>No skills available.</p>';
            return;
        }

        const categories = {};
        skills.forEach(skill => {
            if (!categories[skill.category]) categories[skill.category] = [];
            categories[skill.category].push(skill);
        });

        let html = '';
        for (const [cat, catSkills] of Object.entries(categories)) {
            html += `<div class="mb-8">
                <h3 class="text-lg font-semibold mb-3">${cat}</h3>
                <div class="grid grid-cols-2 md:grid-cols-4 gap-4">`;
            catSkills.forEach(skill => {
                const added = mySkillIds.includes(skill.id);
                html += `
                <div class="bg-white rounded-xl p-4 shadow-sm 
                            text-center border border-gray-100">
                    <div class="text-3xl mb-2">${skill.icon || '🔧'}</div>
                    <p class="font-medium text-sm mb-1">${skill.name}</p>
                    <p class="text-xs text-gray-400 mb-3">${skill.category}</p>
                    ${added
                        ? `<span class="text-xs bg-green-100 text-green-700 
                                       px-3 py-1 rounded-full">✓ Added</span>`
                        : `<button onclick="addSkill(${skill.id})"
                                   class="text-xs bg-indigo-600 text-white 
                                          px-3 py-1 rounded-full 
                                          hover:bg-indigo-700">
                               + Add
                           </button>`}
                </div>`;
            });
            html += '</div></div>';
        }
        container.innerHTML = html;

    } catch (e) {
        container.innerHTML = `<p class="text-red-500">Error: ${e.message}</p>`;
    }
}

async function addSkill(skillId) {
    const res = await apiCall('/api/auth/add-skill/', 'POST', {
        skill: skillId,
        experience_level: 'BEGINNER',
        years_experience: 1
    });
    if (res && (res.success || res.id)) {
        alert('Skill added!');
        location.reload();
    } else {
        alert('Error: ' + JSON.stringify(res));
    }
}

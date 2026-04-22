document.addEventListener('DOMContentLoaded', async () => {
    requireAuth();
    const params = new URLSearchParams(window.location.search);
    const taskId = params.get('id');
    if (!taskId) {
        window.location.href = 'tasks.html';
        return;
    }
    await loadTaskDetail(taskId);
});

async function loadTaskDetail(taskId) {
    const response = await apiCall('/api/tasks/' + taskId + '/');
    const task = response.data || response;
    const user = getUser();
    const container = document.getElementById('task-container');
    if (!container) return;

    if (!task || !task.id) {
        container.innerHTML = `<p class="text-red-500">Error: Task not found.</p>`;
        return;
    }

    const isRequester = task.requester == user.id;
    const isHelper = task.helper == user.id;

    container.innerHTML = `
        <div class="bg-white rounded-xl p-6 shadow-sm">
            <div class="flex justify-between items-start mb-4">
                <h1 class="text-2xl font-bold text-gray-800">${task.title}</h1>
                <span class="bg-indigo-100 text-indigo-700 px-3 py-1 
                             rounded-full text-sm font-medium">${task.status}</span>
            </div>
            <p class="text-gray-600 mb-4">${task.description || ''}</p>
            <div class="grid grid-cols-2 gap-4 mb-6">
                <div class="bg-gray-50 rounded-lg p-3">
                    <p class="text-xs text-gray-500">Skill Required</p>
                    <p class="font-semibold">${task.skill_name || 'Any'}</p>
                </div>
                <div class="bg-gray-50 rounded-lg p-3">
                    <p class="text-xs text-gray-500">Credits Offered</p>
                    <p class="font-semibold text-indigo-600">
                        ${task.credits_offered}
                    </p>
                </div>
                <div class="bg-gray-50 rounded-lg p-3">
                    <p class="text-xs text-gray-500">Location</p>
                    <p class="font-semibold">${task.location_text || 'Not specified'}</p>
                </div>
                <div class="bg-gray-50 rounded-lg p-3">
                    <p class="text-xs text-gray-500">Posted By</p>
                    <p class="font-semibold">${task.requester_name || 'Unknown'}</p>
                </div>
            </div>
            <div class="flex gap-3 flex-wrap">
                ${task.status === 'OPEN' && !isRequester ? `
                    <button onclick="applyTask('${task.id}')"
                            class="bg-indigo-600 text-white px-6 py-2 rounded-lg 
                                   hover:bg-indigo-700">
                        Apply for Task
                    </button>` : ''}
                ${isRequester && task.status === 'OPEN' ? `
                    <button onclick="cancelTask('${task.id}')"
                            class="bg-red-500 text-white px-6 py-2 rounded-lg 
                                   hover:bg-red-600">
                        Cancel Task
                    </button>` : ''}
                ${isHelper && task.status === 'ACCEPTED' ? `
                    <button onclick="completeTask('${task.id}')"
                            class="bg-green-600 text-white px-6 py-2 rounded-lg 
                                   hover:bg-green-700">
                        Mark Complete
                    </button>` : ''}
            </div>
        </div>
        
        ${isRequester && task.status === 'OPEN' ? `
            <div class="mt-8">
                <h3 class="text-xl font-bold text-gray-800 mb-4">Applicants</h3>
                <div id="applicants-container" class="space-y-3">Loading...</div>
            </div>
        ` : ''}
        `;

    if (isRequester && task.status === 'OPEN') {
        loadApplicants(taskId);
    }
}

async function loadApplicants(taskId) {
    const res = await apiCall('/api/tasks/' + taskId + '/applicants/');
    const applicants = res.data || [];
    const container = document.getElementById('applicants-container');
    if (!container) return;

    if (!applicants.length) {
        container.innerHTML = '<p class="text-gray-500 p-4 bg-gray-50 rounded-lg">No applicants yet.</p>';
        return;
    }

    container.innerHTML = applicants.map(user => `
        <div class="bg-white p-4 rounded-lg shadow-sm border border-gray-100 flex justify-between items-center">
            <div>
                <p class="font-bold text-gray-800">${user.name}</p>
                <p class="text-sm text-gray-500">${user.email}</p>
            </div>
            <button onclick="acceptHelper('${taskId}', '${user.id}')" 
                class="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 text-sm">
                Accept
            </button>
        </div>
    `).join('');
}

async function acceptHelper(taskId, userId) {
    if (!confirm('Accept this helper?')) return;
    const res = await apiCall('/api/tasks/' + taskId + '/accept/' + userId + '/', 'POST');
    if (res && res.success) {
        alert('Helper accepted!');
        location.reload();
    } else {
        alert('Error: ' + JSON.stringify(res));
    }
}

async function applyTask(taskId) {
    const res = await apiCall('/api/tasks/' + taskId + '/apply/', 'POST');
    if (res && res.success) {
        alert('Applied successfully!');
        location.reload();
    } else {
        alert('Error: ' + JSON.stringify(res));
    }
}

async function cancelTask(taskId) {
    if (!confirm('Cancel this task?')) return;
    const res = await apiCall('/api/tasks/' + taskId + '/cancel/', 'POST');
    if (res && res.success) {
        alert('Task cancelled');
        window.location.href = 'tasks.html';
    }
}

async function completeTask(taskId) {
    if (!confirm('Mark as complete?')) return;
    const res = await apiCall('/api/tasks/' + taskId + '/complete/', 'POST');
    if (res && res.success) {
        alert('Task completed! Credits transferred.');
        location.reload();
    }
}

document.addEventListener('DOMContentLoaded', async () => {
    requireAuth();
    await loadTasks();
});

async function loadTasks() {
    const response = await apiCall('/api/tasks/?status=OPEN');
    const tasks = response.data || response.results || response || [];
    const container = document.getElementById('tasks-container');
    if (!container) return;
    if (!tasks.length) {
        container.innerHTML =
            '<p class="text-gray-500 text-center py-8">No open tasks found</p>';
        return;
    }
    container.innerHTML = tasks.map(task => `
        <div class="bg-white rounded-xl p-5 shadow-sm border border-gray-100">
            <div class="flex justify-between items-start mb-3">
                <h3 class="font-semibold text-gray-800 text-lg">${task.title}</h3>
                <span class="bg-green-100 text-green-700 text-xs px-2 py-1 
                             rounded-full font-medium">${task.status}</span>
            </div>
            <p class="text-gray-500 text-sm mb-3">${task.description || ''}</p>
            <div class="flex justify-between items-center">
                <div>
                    <span class="text-indigo-600 font-semibold">
                        ${task.credits_offered} credits
                    </span>
                    <span class="text-gray-400 text-sm ml-2">
                        by ${task.requester_name || 'Unknown'}
                    </span>
                </div>
                <a href="task-detail.html?id=${task.id}"
                   class="bg-indigo-600 text-white text-sm px-4 py-2 
                          rounded-lg hover:bg-indigo-700 transition-colors">
                    View Details
                </a>
            </div>
        </div>`).join('');
}

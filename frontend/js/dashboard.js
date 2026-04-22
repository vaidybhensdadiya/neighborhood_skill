document.addEventListener('DOMContentLoaded', async () => {
    requireAuth();
    await loadDashboard();
});

async function loadDashboard() {
    try {
        // Load user profile
        const profileRes = await apiCall('/api/auth/profile/');
        const user = profileRes.data || profileRes || {};

        const nameEl = document.getElementById('user-name');
        const creditsEl = document.getElementById('user-credits');
        if (nameEl) nameEl.textContent = user.name || 'User';
        if (creditsEl) creditsEl.textContent = user.credits_balance || 0;

        // Load my tasks
        const myTasksRes = await apiCall('/api/tasks/my-tasks/');
        let myTasks = [];
        if (myTasksRes && Array.isArray(myTasksRes.data)) {
            myTasks = myTasksRes.data;
        } else if (Array.isArray(myTasksRes)) {
            myTasks = myTasksRes;
        }

        // Load open tasks
        const openTasksRes = await apiCall('/api/tasks/?status=OPEN');
        let openTasks = [];
        if (openTasksRes && Array.isArray(openTasksRes.data)) {
            openTasks = openTasksRes.data;
        } else if (Array.isArray(openTasksRes)) {
            openTasks = openTasksRes;
        }

        // Update stats
        const postedEl = document.getElementById('tasks-posted');
        const completedEl = document.getElementById('tasks-completed');
        if (postedEl) postedEl.textContent = myTasks.length || 0;
        if (completedEl) completedEl.textContent =
            myTasks.filter(t => t.status === 'COMPLETED').length || 0;

        // Recent activity
        const recentContainer = document.getElementById('recent-tasks');
        if (recentContainer) {
            if (!myTasks.length) {
                recentContainer.innerHTML = `
                    <div class="text-center py-8">
                        <p class="text-gray-400 text-sm">No recent activity yet</p>
                        <a href="create-task.html" 
                           class="text-indigo-600 text-sm font-medium 
                                  hover:underline mt-2 inline-block">
                            Post your first task →
                        </a>
                    </div>`;
            } else {
                recentContainer.innerHTML = myTasks.slice(0, 5).map(task => `
                    <div class="flex items-center justify-between p-3 
                                bg-gray-50 rounded-lg mb-2">
                        <div>
                            <p class="font-medium text-gray-800 text-sm">
                                ${task.title}
                            </p>
                            <p class="text-xs text-gray-500">
                                ${task.skill_name || 'General'}
                            </p>
                        </div>
                        <div class="flex items-center gap-2">
                            <span class="text-sm font-medium text-indigo-600">
                                ${task.credits_offered} credits
                            </span>
                            <span class="text-xs px-2 py-1 rounded-full font-medium
                                ${task.status === 'OPEN' ?
                        'bg-green-100 text-green-700' :
                        task.status === 'COMPLETED' ?
                            'bg-blue-100 text-blue-700' :
                            'bg-yellow-100 text-yellow-700'}">
                                ${task.status}
                            </span>
                        </div>
                    </div>`).join('');
            }
        }

        // Open tasks nearby
        const openContainer = document.getElementById('open-tasks');
        if (openContainer) {
            if (!openTasks.length) {
                openContainer.innerHTML = `
                    <div class="text-center py-8">
                        <p class="text-gray-400 text-sm">
                            No open tasks nearby yet
                        </p>
                        <a href="tasks.html" 
                           class="text-indigo-600 text-sm font-medium 
                                  hover:underline mt-2 inline-block">
                            Browse all tasks →
                        </a>
                    </div>`;
            } else {
                openContainer.innerHTML = openTasks.slice(0, 4).map(task => `
                    <div class="bg-gray-50 rounded-xl p-4 border 
                                border-gray-100 mb-3">
                        <div class="flex justify-between items-start mb-2">
                            <h4 class="font-semibold text-gray-800 text-sm">
                                ${task.title}
                            </h4>
                            <span class="text-indigo-600 font-semibold text-sm">
                                ${task.credits_offered} cr
                            </span>
                        </div>
                        <p class="text-xs text-gray-500 mb-3">
                            ${task.description
                        ? task.description.substring(0, 60) + '...'
                        : ''}
                        </p>
                        <div class="flex justify-between items-center">
                            <span class="text-xs text-gray-400">
                                by ${task.requester_name || 'Unknown'}
                            </span>
                            <a href="task-detail.html?id=${task.id}"
                               class="text-xs bg-indigo-600 text-white 
                                      px-3 py-1 rounded-full 
                                      hover:bg-indigo-700">
                                View
                            </a>
                        </div>
                    </div>`).join('');
            }
        }

    } catch (e) {
        console.error('Dashboard error:', e);
    }
}

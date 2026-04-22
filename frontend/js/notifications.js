document.addEventListener('DOMContentLoaded', async () => {
    requireAuth();
    await loadNotifications();
});

async function loadNotifications() {
    const response = await apiCall('/api/notifications/');
    const notifications = response.data || response.results || response || [];
    const container = document.getElementById('notifications-list');
    if (!container) return;
    if (!notifications.length) {
        container.innerHTML =
            '<p class="text-gray-500 text-center py-8">No notifications</p>';
        return;
    }
    container.innerHTML = notifications.map(n => `
        <div class="p-4 rounded-xl mb-3 border 
                    ${n.is_read ? 'bg-white border-gray-100' :
            'bg-indigo-50 border-indigo-200'}">
            <div class="flex justify-between items-start">
                <div>
                    <p class="font-semibold text-gray-800">${n.title}</p>
                    <p class="text-sm text-gray-600 mt-1">${n.message}</p>
                    <p class="text-xs text-gray-400 mt-2">
                        ${new Date(n.created_at).toLocaleDateString()}
                    </p>
                </div>
                ${!n.is_read ? `
                    <button onclick="markRead(${n.id})"
                            class="text-xs bg-indigo-600 text-white px-3 py-1 
                                   rounded-full hover:bg-indigo-700 ml-3 shrink-0">
                        Mark Read
                    </button>` : ''}
            </div>
        </div>`).join('');
}

async function markRead(id) {
    await apiCall('/api/notifications/' + id + '/read/', 'POST');
    location.reload();
}

async function markAllRead() {
    await apiCall('/api/notifications/read-all/', 'POST');
    location.reload();
}

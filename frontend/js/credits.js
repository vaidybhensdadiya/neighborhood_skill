document.addEventListener('DOMContentLoaded', async () => {
    requireAuth();
    await loadCredits();
});

async function loadCredits() {
    const balanceRes = await apiCall('/api/credits/balance/');
    const balance = balanceRes.data?.balance || balanceRes.balance || 0;
    const el = document.getElementById('credit-balance');
    if (el) el.textContent = balance;

    const historyRes = await apiCall('/api/credits/history/');
    const transactions = historyRes.data || historyRes.results || historyRes || [];
    const container = document.getElementById('transactions-list');
    if (container) {
        if (!transactions.length) {
            container.innerHTML =
                '<p class="text-gray-500 text-center py-4">No transactions yet</p>';
        } else {
            container.innerHTML = transactions.map(t => `
                <div class="flex justify-between items-center p-3 
                            border-b border-gray-100">
                    <div>
                        <p class="font-medium text-gray-800">
                            ${t.description || t.transaction_type}
                        </p>
                        <p class="text-xs text-gray-500">
                            ${new Date(t.timestamp).toLocaleDateString()}
                        </p>
                    </div>
                    <span class="font-semibold 
                        ${t.transaction_type === 'EARN' ? 'text-green-600' : 'text-red-500'}">
                        ${t.transaction_type === 'EARN' ? '+' : '-'}${t.amount}
                    </span>
                </div>`).join('');
        }
    }
}

import './styles.css';
async function renderStatus() {
    const status = document.querySelector('#status');
    if (!status) {
        return;
    }
    if (!window.peAi) {
        status.textContent = 'Desktop shell loaded (browser preview).';
        return;
    }
    const health = await window.peAi.health();
    status.textContent = health.runtimeStarted
        ? `${health.platform} v${health.version} — runtime ready`
        : 'Runtime not initialized';
}
void renderStatus();
//# sourceMappingURL=main.js.map
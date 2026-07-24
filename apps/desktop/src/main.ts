import './styles.css';

declare global {
    interface Window {
        peAi?: {
            health: () => Promise<{
                ok: boolean;
                platform: string;
                version: string;
                runtimeStarted: boolean;
            }>;
        };
    }
}

async function renderStatus(): Promise<void> {
    const status = document.querySelector<HTMLParagraphElement>('#status');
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

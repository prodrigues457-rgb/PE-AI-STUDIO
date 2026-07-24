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
//# sourceMappingURL=main.d.ts.map
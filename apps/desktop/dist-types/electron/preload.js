import { contextBridge, ipcRenderer } from 'electron';
contextBridge.exposeInMainWorld('peAi', {
    health: () => ipcRenderer.invoke('pe-ai:health'),
});
//# sourceMappingURL=preload.js.map
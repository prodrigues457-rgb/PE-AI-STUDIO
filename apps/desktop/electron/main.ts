import { app, BrowserWindow, ipcMain, Menu, shell } from 'electron';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRuntimeBootstrap } from '@pe-ai/kernel';
import { PLATFORM_NAME, PLATFORM_VERSION } from '@pe-ai/core';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const runtime = createRuntimeBootstrap();

process.env.DIST = path.join(__dirname, '../dist');
process.env.VITE_PUBLIC = app.isPackaged
    ? process.env.DIST
    : path.join(process.env.DIST, '../public');

let mainWindow: BrowserWindow | null = null;
const VITE_DEV_SERVER_URL = process.env.VITE_DEV_SERVER_URL;

async function bootstrapRuntime(): Promise<void> {
    await runtime.start();
}

function createWindow(): void {
    mainWindow = new BrowserWindow({
        width: 1280,
        height: 800,
        show: false,
        webPreferences: {
            preload: path.join(__dirname, 'preload.mjs'),
            contextIsolation: true,
            nodeIntegration: false,
        },
    });

    mainWindow.once('ready-to-show', () => {
        mainWindow?.show();
    });

    if (VITE_DEV_SERVER_URL) {
        mainWindow.loadURL(VITE_DEV_SERVER_URL);
        mainWindow.webContents.openDevTools({ mode: 'detach' });
    } else {
        const distPath = process.env.DIST;
        if (distPath === undefined) {
            throw new Error('PE AI Studio: DIST environment variable is not defined');
        }
        mainWindow.loadFile(path.join(distPath, 'index.html'));
    }

    mainWindow.webContents.setWindowOpenHandler(({ url }) => {
        if (url.startsWith('https:')) {
            shell.openExternal(url);
        }
        return { action: 'deny' };
    });
}

function createMenu(): void {
    const template: Electron.MenuItemConstructorOptions[] = [
        {
            label: PLATFORM_NAME,
            submenu: [{ role: 'about' }, { type: 'separator' }, { role: 'quit' }],
        },
        {
            label: 'View',
            submenu: [
                { role: 'reload' },
                { role: 'toggleDevTools' },
                { type: 'separator' },
                { role: 'resetZoom' },
            ],
        },
    ];
    Menu.setApplicationMenu(Menu.buildFromTemplate(template));
}

app.whenReady().then(async () => {
    await bootstrapRuntime();
    createMenu();
    createWindow();

    app.on('activate', () => {
        if (BrowserWindow.getAllWindows().length === 0) {
            createWindow();
        }
    });
});

app.on('window-all-closed', async () => {
    await runtime.stop();
    if (process.platform !== 'darwin') {
        app.quit();
    }
});

ipcMain.handle('pe-ai:health', () => ({
    ok: true,
    platform: PLATFORM_NAME,
    version: PLATFORM_VERSION,
    runtimeStarted: runtime.state.started,
}));

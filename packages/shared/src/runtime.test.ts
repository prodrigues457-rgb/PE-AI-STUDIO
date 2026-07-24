import { describe, expect, it } from 'vitest';
import { createEventBus } from './events/event-bus.js';
import { loadConfig } from './config/load-config.js';
import { Container, createToken } from './di/container.js';

describe('shared runtime', () => {
    it('loads default configuration', () => {
        const config = loadConfig({});
        expect(config.env).toBe('development');
        expect(config.telemetryEnabled).toBe(false);
    });

    it('registers and resolves services', () => {
        const container = new Container();
        const token = createToken<string>('test');
        container.register(token, 'ok');
        expect(container.resolve(token)).toBe('ok');
    });

    it('emits events to subscribers', () => {
        const bus = createEventBus();
        const seen: string[] = [];
        bus.on('runtime.ready', (payload) => {
            seen.push(String(payload));
        });
        bus.emit('runtime.ready', 'boot');
        expect(seen).toEqual(['boot']);
    });
});

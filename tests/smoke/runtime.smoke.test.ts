import { describe, expect, it } from 'vitest';
import { PLATFORM_NAME, PLATFORM_VERSION } from '@pe-ai/core';
import { createRuntimeBootstrap } from '@pe-ai/kernel';
import { loadConfig } from '@pe-ai/shared';

describe('BOOT-10 smoke', () => {
    it('loads configuration without fatal errors', () => {
        const config = loadConfig({ PEAI_ENV: 'test', PEAI_LOG_LEVEL: 'error' });
        expect(config.env).toBe('test');
    });

    it('initializes runtime foundation', async () => {
        const runtime = createRuntimeBootstrap();
        await runtime.start();
        expect(runtime.state.started).toBe(true);
        await runtime.stop();
    });

    it('exposes platform identity', () => {
        expect(PLATFORM_NAME).toBe('PE AI Studio');
        expect(PLATFORM_VERSION).toBe('0.0.1');
    });
});

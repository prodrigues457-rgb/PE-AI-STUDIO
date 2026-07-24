import { describe, expect, it } from 'vitest';
import { createRuntimeBootstrap } from './runtime-bootstrap.js';

describe('RuntimeBootstrap', () => {
    it('initializes runtime services once', async () => {
        const runtime = createRuntimeBootstrap();
        await runtime.start();
        expect(runtime.state.started).toBe(true);
        await runtime.stop();
        expect(runtime.state.started).toBe(false);
    });
});

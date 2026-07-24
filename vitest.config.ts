import path from 'node:path';
import { defineConfig } from 'vitest/config';

export default defineConfig({
    resolve: {
        alias: {
            '@pe-ai/contracts': path.resolve('packages/contracts/src/index.ts'),
            '@pe-ai/core': path.resolve('packages/core/src/index.ts'),
            '@pe-ai/decision': path.resolve('packages/decision/src/index.ts'),
            '@pe-ai/grasshopper': path.resolve('packages/grasshopper/src/index.ts'),
            '@pe-ai/kernel': path.resolve('packages/kernel/src/index.ts'),
            '@pe-ai/memory': path.resolve('packages/memory/src/index.ts'),
            '@pe-ai/rhino': path.resolve('packages/rhino/src/index.ts'),
            '@pe-ai/shared': path.resolve('packages/shared/src/index.ts'),
            '@pe-ai/workflow': path.resolve('packages/workflow/src/index.ts'),
        },
    },
    test: {
        globals: true,
        environment: 'node',
        include: ['packages/**/*.test.ts', 'tests/**/*.test.ts'],
        coverage: {
            provider: 'v8',
            reporter: ['text', 'lcov'],
            include: ['packages/**/src/**/*.ts'],
        },
    },
});

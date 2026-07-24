import { describe, expect, it } from 'vitest';
import { createAgentOrchestrator } from '@pe-ai/agent-orchestrator';
import { createCapabilityRegistry } from '@pe-ai/capability-registry';
import { createContextEngine } from '@pe-ai/context';
import { createEventBus } from '@pe-ai/event-bus';
import { createMemoryEngine } from '@pe-ai/memory-engine';
import { createKernel, createKernelBuilder } from './kernel.js';

describe('Runtime Kernel', () => {
    it('composes injected modules via createKernel()', () => {
        const modules = {
            contextEngine: createContextEngine(),
            memoryEngine: createMemoryEngine(),
            capabilityRegistry: createCapabilityRegistry(),
            eventBus: createEventBus(),
            agentOrchestrator: createAgentOrchestrator(),
        };

        const kernel = createKernel({ modules });

        expect(kernel.isInitialized()).toBe(false);
        kernel.initialize();

        expect(kernel.isInitialized()).toBe(true);
        expect(kernel.state().lifecycle).toBe('ready');
        expect(kernel.modules().contextEngine).toBe(modules.contextEngine);
        expect(kernel.resolveModule('eventBus')).toBe(modules.eventBus);
    });

    it('builds through KernelBuilder with required modules', () => {
        const contextEngine = createContextEngine();
        const memoryEngine = createMemoryEngine();
        const capabilityRegistry = createCapabilityRegistry();
        const eventBus = createEventBus();
        const agentOrchestrator = createAgentOrchestrator();

        const kernel = createKernelBuilder()
            .withContextEngine(contextEngine)
            .withMemoryEngine(memoryEngine)
            .withCapabilityRegistry(capabilityRegistry)
            .withEventBus(eventBus)
            .withAgentOrchestrator(agentOrchestrator)
            .build();

        kernel.initialize();
        expect(kernel.resolveModule('agentOrchestrator')).toBe(agentOrchestrator);
    });

    it('rejects builder build when modules are missing', () => {
        expect(() =>
            createKernelBuilder().withContextEngine(createContextEngine()).build(),
        ).toThrow(/Kernel module missing/);
    });

    it('supports initialize and shutdown lifecycle transitions', () => {
        const kernel = createKernel({
            modules: {
                contextEngine: createContextEngine(),
                memoryEngine: createMemoryEngine(),
                capabilityRegistry: createCapabilityRegistry(),
                eventBus: createEventBus(),
                agentOrchestrator: createAgentOrchestrator(),
            },
        });

        kernel.initialize();
        expect(kernel.state()).toEqual({ lifecycle: 'ready', initialized: true });

        kernel.shutdown();
        expect(kernel.state()).toEqual({ lifecycle: 'stopped', initialized: false });
        expect(kernel.isInitialized()).toBe(false);
    });

    it('is idempotent on repeated initialize and shutdown', () => {
        const kernel = createKernel({
            modules: {
                contextEngine: createContextEngine(),
                memoryEngine: createMemoryEngine(),
                capabilityRegistry: createCapabilityRegistry(),
                eventBus: createEventBus(),
                agentOrchestrator: createAgentOrchestrator(),
            },
        });

        kernel.initialize();
        kernel.initialize();
        expect(kernel.state().lifecycle).toBe('ready');

        kernel.shutdown();
        kernel.shutdown();
        expect(kernel.state().lifecycle).toBe('stopped');
    });

    it('requires initialization before module resolution', () => {
        const kernel = createKernel({
            modules: {
                contextEngine: createContextEngine(),
                memoryEngine: createMemoryEngine(),
                capabilityRegistry: createCapabilityRegistry(),
                eventBus: createEventBus(),
                agentOrchestrator: createAgentOrchestrator(),
            },
        });

        expect(() => kernel.resolveModule('contextEngine')).toThrow(/not initialized/);
    });
});

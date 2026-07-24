import { Container, createToken } from '@pe-ai/shared';
import type { AgentOrchestrator } from '@pe-ai/agent-orchestrator';
import type { CapabilityRegistry } from '@pe-ai/capability-registry';
import type { ContextEngine } from '@pe-ai/context';
import type { EventBus } from '@pe-ai/event-bus';
import type { MemoryEngine } from '@pe-ai/memory-engine';
import type {
    Kernel,
    KernelBuilder,
    KernelConfiguration,
    KernelLifecycleState,
    KernelModuleKey,
    KernelModuleTokens,
    KernelModules,
    KernelState,
} from './types.js';

export const KERNEL_MODULE_TOKENS: KernelModuleTokens = Object.freeze({
    contextEngine: createToken<ContextEngine>('kernel.module.context-engine'),
    memoryEngine: createToken<MemoryEngine>('kernel.module.memory-engine'),
    capabilityRegistry: createToken<CapabilityRegistry>('kernel.module.capability-registry'),
    eventBus: createToken<EventBus>('kernel.module.event-bus'),
    agentOrchestrator: createToken<AgentOrchestrator>('kernel.module.agent-orchestrator'),
});

const MODULE_KEYS: readonly KernelModuleKey[] = [
    'contextEngine',
    'memoryEngine',
    'capabilityRegistry',
    'eventBus',
    'agentOrchestrator',
] as const;

function freezeModules(modules: KernelModules): Readonly<KernelModules> {
    return Object.freeze({ ...modules });
}

function buildState(lifecycle: KernelLifecycleState): Readonly<KernelState> {
    return Object.freeze({
        lifecycle,
        initialized: lifecycle === 'ready',
    });
}

class RuntimeKernel implements Kernel {
    private lifecycle: KernelLifecycleState = 'created';
    private readonly container = new Container();
    private readonly composedModules: Readonly<KernelModules>;

    constructor(configuration: KernelConfiguration) {
        this.composedModules = freezeModules(configuration.modules);
    }

    initialize(): void {
        if (this.isInitialized()) {
            return;
        }

        this.lifecycle = 'initializing';
        this.registerModules();
        this.lifecycle = 'ready';
    }

    shutdown(): void {
        if (this.lifecycle === 'stopped' || this.lifecycle === 'created') {
            return;
        }

        this.lifecycle = 'shutting_down';
        this.lifecycle = 'stopped';
    }

    state(): Readonly<KernelState> {
        return buildState(this.lifecycle);
    }

    isInitialized(): boolean {
        return this.lifecycle === 'ready';
    }

    modules(): Readonly<KernelModules> {
        return this.composedModules;
    }

    resolveModule<K extends KernelModuleKey>(key: K): KernelModules[K] {
        if (!this.isInitialized()) {
            throw new Error(`Kernel is not initialized: ${this.lifecycle}`);
        }

        const tokenMap: Record<KernelModuleKey, (typeof KERNEL_MODULE_TOKENS)[KernelModuleKey]> = {
            contextEngine: KERNEL_MODULE_TOKENS.contextEngine,
            memoryEngine: KERNEL_MODULE_TOKENS.memoryEngine,
            capabilityRegistry: KERNEL_MODULE_TOKENS.capabilityRegistry,
            eventBus: KERNEL_MODULE_TOKENS.eventBus,
            agentOrchestrator: KERNEL_MODULE_TOKENS.agentOrchestrator,
        };

        return this.container.resolve(tokenMap[key]) as KernelModules[K];
    }

    private registerModules(): void {
        this.container.register(
            KERNEL_MODULE_TOKENS.contextEngine,
            this.composedModules.contextEngine,
        );
        this.container.register(
            KERNEL_MODULE_TOKENS.memoryEngine,
            this.composedModules.memoryEngine,
        );
        this.container.register(
            KERNEL_MODULE_TOKENS.capabilityRegistry,
            this.composedModules.capabilityRegistry,
        );
        this.container.register(KERNEL_MODULE_TOKENS.eventBus, this.composedModules.eventBus);
        this.container.register(
            KERNEL_MODULE_TOKENS.agentOrchestrator,
            this.composedModules.agentOrchestrator,
        );
    }
}

class RuntimeKernelBuilder implements KernelBuilder {
    private contextEngine: ContextEngine | undefined;
    private memoryEngine: MemoryEngine | undefined;
    private capabilityRegistry: CapabilityRegistry | undefined;
    private eventBus: EventBus | undefined;
    private agentOrchestrator: AgentOrchestrator | undefined;

    withContextEngine(contextEngine: ContextEngine): KernelBuilder {
        this.contextEngine = contextEngine;
        return this;
    }

    withMemoryEngine(memoryEngine: MemoryEngine): KernelBuilder {
        this.memoryEngine = memoryEngine;
        return this;
    }

    withCapabilityRegistry(capabilityRegistry: CapabilityRegistry): KernelBuilder {
        this.capabilityRegistry = capabilityRegistry;
        return this;
    }

    withEventBus(eventBus: EventBus): KernelBuilder {
        this.eventBus = eventBus;
        return this;
    }

    withAgentOrchestrator(agentOrchestrator: AgentOrchestrator): KernelBuilder {
        this.agentOrchestrator = agentOrchestrator;
        return this;
    }

    build(): Kernel {
        const modules: Record<KernelModuleKey, KernelModules[KernelModuleKey] | undefined> = {
            contextEngine: this.contextEngine,
            memoryEngine: this.memoryEngine,
            capabilityRegistry: this.capabilityRegistry,
            eventBus: this.eventBus,
            agentOrchestrator: this.agentOrchestrator,
        };

        for (const key of MODULE_KEYS) {
            if (modules[key] === undefined) {
                throw new Error(`Kernel module missing: ${key}`);
            }
        }

        return createKernel({
            modules: modules as KernelModules,
        });
    }
}

/** Creates a {@link Kernel} from an injected module configuration. */
export function createKernel(configuration: KernelConfiguration): Kernel {
    return new RuntimeKernel(configuration);
}

/** Creates a fluent {@link KernelBuilder} for composition-time wiring. */
export function createKernelBuilder(): KernelBuilder {
    return new RuntimeKernelBuilder();
}

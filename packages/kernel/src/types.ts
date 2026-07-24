import type { AgentOrchestrator } from '@pe-ai/agent-orchestrator';
import type { CapabilityRegistry } from '@pe-ai/capability-registry';
import type { ContextEngine } from '@pe-ai/context';
import type { EventBus } from '@pe-ai/event-bus';
import type { MemoryEngine } from '@pe-ai/memory-engine';

/**
 * Kernel lifecycle states — KRN01 boot · IMP02 lifecycle (foundation subset).
 */
export type KernelLifecycleState =
    'created' | 'initializing' | 'ready' | 'shutting_down' | 'stopped';

/** Observable kernel state — IMP02 state management foundation. */
export interface KernelState {
    readonly lifecycle: KernelLifecycleState;
    readonly initialized: boolean;
}

/** Composed platform modules — injected abstractions only (SPR01 Task 006). */
export interface KernelModules {
    readonly contextEngine: ContextEngine;
    readonly memoryEngine: MemoryEngine;
    readonly capabilityRegistry: CapabilityRegistry;
    readonly eventBus: EventBus;
    readonly agentOrchestrator: AgentOrchestrator;
}

/** Kernel composition configuration — all modules required. */
export interface KernelConfiguration {
    readonly modules: KernelModules;
}

/**
 * Runtime Kernel — KRN01 composition root (IMP01 · IMP02 foundation).
 * Composes modules only; no routing, execution, or cognitive behavior.
 */
export interface Kernel {
    initialize(): void;
    shutdown(): void;
    state(): Readonly<KernelState>;
    isInitialized(): boolean;
    modules(): Readonly<KernelModules>;
    resolveModule<K extends keyof KernelModules>(key: K): KernelModules[K];
}

/** Fluent builder for {@link KernelConfiguration}. */
export interface KernelBuilder {
    withContextEngine(contextEngine: ContextEngine): KernelBuilder;
    withMemoryEngine(memoryEngine: MemoryEngine): KernelBuilder;
    withCapabilityRegistry(capabilityRegistry: CapabilityRegistry): KernelBuilder;
    withEventBus(eventBus: EventBus): KernelBuilder;
    withAgentOrchestrator(agentOrchestrator: AgentOrchestrator): KernelBuilder;
    build(): Kernel;
}

/** DI registration tokens for kernel-resolved modules. */
export type KernelModuleKey = keyof KernelModules;

export interface KernelModuleTokens {
    readonly contextEngine: symbol;
    readonly memoryEngine: symbol;
    readonly capabilityRegistry: symbol;
    readonly eventBus: symbol;
    readonly agentOrchestrator: symbol;
}

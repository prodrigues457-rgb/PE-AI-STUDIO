/**
 * Agent lifecycle status — KRN02 lifecycle + IMP09 §4.1 Agent Model.
 * Registry administration only; dispatch/execution deferred.
 */
export type AgentStatus =
    'registered' | 'idle' | 'busy' | 'active' | 'suspended' | 'retired' | 'terminated';

/** Stable agent identifier — IMP09 §4.1 `AGT-{namespace}-{uuid}`. */
export interface AgentId {
    readonly value: string;
}

/** Agent metadata — KRN02 Agent Registry discovery facets. */
export interface AgentMetadata {
    readonly namespace: string;
    readonly displayName: string;
    readonly tags: readonly string[];
    readonly description?: string;
}

/** Future Context Engine binding — KRN08 (contract only, no import). */
export interface AgentContextBindingRef {
    readonly contextSessionId?: string;
    readonly projectId?: string;
}

/** Future Memory Engine binding — IMP03 (contract only, no import). */
export interface AgentMemoryBindingRef {
    readonly memoryScopeRef?: string;
}

/** Future Capability Registry binding — KRN09 (contract only, no import). */
export interface AgentCapabilityRef {
    readonly capabilityId: string;
}

/** Future Runtime Event Bus channel — KRN01 (contract only, no import). */
export interface AgentEventChannelRef {
    readonly channelId?: string;
}

/** Optional integration refs for later kernel wiring without package coupling. */
export interface AgentIntegrationRefs {
    readonly context?: AgentContextBindingRef;
    readonly memory?: AgentMemoryBindingRef;
    readonly capabilities?: readonly AgentCapabilityRef[];
    readonly events?: AgentEventChannelRef;
}

/**
 * Registered agent record — KRN02 Agent Registry / IMP09 §4.1.
 * Orchestrator administers registry and lifecycle only — no execution.
 */
export interface AgentDefinition {
    readonly id: AgentId;
    readonly type: string;
    readonly capabilities: readonly string[];
    readonly metadata: AgentMetadata;
    readonly status: AgentStatus;
    readonly integration?: AgentIntegrationRefs;
    readonly registeredAt: string;
    readonly updatedAt: string;
}

/** Input for agent registration. Status defaults to `registered`. */
export interface AgentRegistrationInput {
    readonly id: AgentId;
    readonly type: string;
    readonly capabilities: readonly string[];
    readonly metadata: AgentMetadata;
    readonly integration?: AgentIntegrationRefs;
    readonly status?: AgentStatus;
}

/**
 * Agent Orchestrator — KRN02 registry + lifecycle infrastructure (SPR01).
 * Does not route, execute, plan, or select capabilities automatically.
 */
export interface AgentOrchestrator {
    register(input: AgentRegistrationInput): AgentDefinition;
    unregister(id: AgentId): boolean;
    getById(id: AgentId): AgentDefinition | null;
    has(id: AgentId): boolean;
    list(): readonly AgentDefinition[];
    findByCapability(capabilityId: string): readonly AgentDefinition[];
    findByStatus(status: AgentStatus): readonly AgentDefinition[];
    findByTag(tag: string): readonly AgentDefinition[];
    updateStatus(id: AgentId, status: AgentStatus): AgentDefinition;
    count(): number;
}

const AGENT_ID_PATTERN =
    /^AGT-[a-z0-9-]+-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** Creates a validated {@link AgentId}. */
export function createAgentId(namespace: string, uuid: string): AgentId {
    const value = `AGT-${namespace}-${uuid}`;
    if (!AGENT_ID_PATTERN.test(value)) {
        throw new Error(`Invalid agent id format: ${value}`);
    }
    return Object.freeze({ value });
}

/** Parses and validates an existing agent id string. */
export function parseAgentId(value: string): AgentId {
    return assertAgentId(value);
}

/** Validates an existing agent id string. */
export function assertAgentId(value: string): AgentId {
    if (!AGENT_ID_PATTERN.test(value)) {
        throw new Error(`Invalid agent id format: ${value}`);
    }
    return Object.freeze({ value });
}

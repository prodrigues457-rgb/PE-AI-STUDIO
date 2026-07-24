/**
 * Typed event shape — {@link EventDefinition} materialized for transport.
 * Aligns with KRN01 `KRN_EVT_*` in-process domain events (IMP01 §10.3).
 */
export interface RuntimeEvent<TType extends string = string, TPayload = unknown> {
    readonly eventId: string;
    readonly type: TType;
    readonly payload: TPayload;
    readonly occurredAt: string;
}

/**
 * Declarative event envelope before bus materialization.
 * Consumers publish via {@link EventBus.publish} or {@link createRuntimeEvent}.
 */
export interface EventDefinition<TType extends string = string, TPayload = unknown> {
    readonly type: TType;
    readonly payload: TPayload;
}

/** Synchronous in-process handler — IMP01R6 decoupled delivery. */
export type EventHandler<TPayload = unknown> = (event: RuntimeEvent<string, TPayload>) => void;

/**
 * Runtime Event Bus — KRN01 Event Bus infrastructure (in-process pub/sub).
 * Transport only — no domain, persistence, or orchestration logic.
 */
export interface EventBus {
    /** Registers a handler and returns an unsubscribe function. */
    subscribe<TPayload>(eventType: string, handler: EventHandler<TPayload>): () => void;

    /** Removes a previously registered handler. */
    unsubscribe(eventType: string, handler: EventHandler<unknown>): boolean;

    /** Publishes an event synchronously to all subscribers of its type. */
    publish<TType extends string, TPayload>(event: RuntimeEvent<TType, TPayload>): void;

    /** Materializes an {@link EventDefinition} and publishes it synchronously. */
    publishDefinition<TType extends string, TPayload>(
        definition: EventDefinition<TType, TPayload>,
        occurredAt?: string,
    ): RuntimeEvent<TType, TPayload>;

    /** Removes handlers for one event type, or all types when omitted. */
    clear(eventType?: string): void;

    /** Returns the number of handlers registered for inspection/testing. */
    handlerCount(eventType?: string): number;
}

const EVENT_ID_PREFIX = 'KRN-EVT';

/** Creates a transport-ready runtime event from a definition. */
export function createRuntimeEvent<TType extends string, TPayload>(
    definition: EventDefinition<TType, TPayload>,
    occurredAt: string = new Date().toISOString(),
): RuntimeEvent<TType, TPayload> {
    return Object.freeze({
        eventId: `${EVENT_ID_PREFIX}-${crypto.randomUUID()}`,
        type: definition.type,
        payload: definition.payload,
        occurredAt,
    });
}

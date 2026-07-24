import {
    createRuntimeEvent,
    type EventBus,
    type EventDefinition,
    type EventHandler,
    type RuntimeEvent,
} from './types.js';

/**
 * Creates an in-memory {@link EventBus} — KRN01 `KRN_EVT_*` foundation (SPR01).
 */
export function createEventBus(): EventBus {
    const handlers = new Map<string, Set<EventHandler>>();

    const getBucket = (eventType: string): Set<EventHandler> => {
        const existing = handlers.get(eventType);
        if (existing !== undefined) {
            return existing;
        }
        const bucket = new Set<EventHandler>();
        handlers.set(eventType, bucket);
        return bucket;
    };

    return {
        subscribe<TPayload>(eventType: string, handler: EventHandler<TPayload>): () => void {
            const bucket = getBucket(eventType);
            const wrapped = handler as EventHandler;
            bucket.add(wrapped);

            return () => {
                bucket.delete(wrapped);
                if (bucket.size === 0) {
                    handlers.delete(eventType);
                }
            };
        },

        unsubscribe(eventType: string, handler: EventHandler<unknown>): boolean {
            const bucket = handlers.get(eventType);
            if (bucket === undefined) {
                return false;
            }

            const removed = bucket.delete(handler as EventHandler);
            if (bucket.size === 0) {
                handlers.delete(eventType);
            }
            return removed;
        },

        publish<TType extends string, TPayload>(event: RuntimeEvent<TType, TPayload>): void {
            const bucket = handlers.get(event.type);
            if (bucket === undefined) {
                return;
            }

            for (const handler of [...bucket]) {
                handler(event);
            }
        },

        publishDefinition<TType extends string, TPayload>(
            definition: EventDefinition<TType, TPayload>,
            occurredAt?: string,
        ): RuntimeEvent<TType, TPayload> {
            const event = createRuntimeEvent(definition, occurredAt ?? new Date().toISOString());
            this.publish(event);
            return event;
        },

        clear(eventType?: string): void {
            if (eventType === undefined) {
                handlers.clear();
                return;
            }
            handlers.delete(eventType);
        },

        handlerCount(eventType?: string): number {
            if (eventType === undefined) {
                let total = 0;
                for (const bucket of handlers.values()) {
                    total += bucket.size;
                }
                return total;
            }

            return handlers.get(eventType)?.size ?? 0;
        },
    };
}

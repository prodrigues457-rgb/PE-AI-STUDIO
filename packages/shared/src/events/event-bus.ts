export type EventHandler<T = unknown> = (payload: T) => void;

export interface EventBus {
    on<T>(event: string, handler: EventHandler<T>): () => void;
    emit<T>(event: string, payload?: T): void;
    clear(event?: string): void;
}

export function createEventBus(): EventBus {
    const handlers = new Map<string, Set<EventHandler>>();

    return {
        on<T>(event: string, handler: EventHandler<T>): () => void {
            const bucket = handlers.get(event) ?? new Set<EventHandler>();
            bucket.add(handler as EventHandler);
            handlers.set(event, bucket);
            return () => {
                bucket.delete(handler as EventHandler);
            };
        },
        emit<T>(event: string, payload?: T): void {
            const bucket = handlers.get(event);
            if (!bucket) {
                return;
            }
            for (const handler of bucket) {
                handler(payload);
            }
        },
        clear(event?: string): void {
            if (event) {
                handlers.delete(event);
                return;
            }
            handlers.clear();
        },
    };
}

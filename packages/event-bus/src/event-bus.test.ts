import { describe, expect, it, vi } from 'vitest';
import { createEventBus } from './event-bus.js';
import { createRuntimeEvent, type EventDefinition } from './types.js';

describe('createRuntimeEvent', () => {
    it('materializes typed events with KRN-EVT identifiers', () => {
        const event = createRuntimeEvent({
            type: 'RuntimeReady',
            payload: { version: '0.0.1' },
        });

        expect(event.type).toBe('RuntimeReady');
        expect(event.payload).toEqual({ version: '0.0.1' });
        expect(event.eventId.startsWith('KRN-EVT-')).toBe(true);
        expect(event.occurredAt).toMatch(/^\d{4}-\d{2}-\d{2}T/);
        expect(Object.isFrozen(event)).toBe(true);
    });
});

describe('EventBus', () => {
    it('delivers published events synchronously to subscribers', () => {
        const bus = createEventBus();
        const handler = vi.fn();
        bus.subscribe('RuntimeReady', handler);

        const event = createRuntimeEvent({ type: 'RuntimeReady', payload: { ok: true } });
        bus.publish(event);

        expect(handler).toHaveBeenCalledOnce();
        expect(handler).toHaveBeenCalledWith(event);
    });

    it('supports typed event definitions via publishDefinition', () => {
        const bus = createEventBus();
        const handler = vi.fn();
        bus.subscribe('SessionStarted', handler);

        const definition: EventDefinition<'SessionStarted', { sessionId: string }> = {
            type: 'SessionStarted',
            payload: { sessionId: 'sess-001' },
        };

        const published = bus.publishDefinition(definition, '2026-07-23T00:00:00.000Z');

        expect(published.type).toBe('SessionStarted');
        expect(published.occurredAt).toBe('2026-07-23T00:00:00.000Z');
        expect(handler).toHaveBeenCalledWith(published);
    });

    it('unsubscribes via returned dispose function', () => {
        const bus = createEventBus();
        const handler = vi.fn();
        const dispose = bus.subscribe('MemoryUpdated', handler);

        dispose();
        bus.publish(createRuntimeEvent({ type: 'MemoryUpdated', payload: {} }));

        expect(handler).not.toHaveBeenCalled();
        expect(bus.handlerCount('MemoryUpdated')).toBe(0);
    });

    it('unsubscribes via unsubscribe()', () => {
        const bus = createEventBus();
        const handler = vi.fn();
        bus.subscribe('AgentActivated', handler);

        expect(bus.unsubscribe('AgentActivated', handler)).toBe(true);
        bus.publish(createRuntimeEvent({ type: 'AgentActivated', payload: { agentId: 'a1' } }));

        expect(handler).not.toHaveBeenCalled();
        expect(bus.unsubscribe('AgentActivated', handler)).toBe(false);
    });

    it('supports multiple handlers for the same event type', () => {
        const bus = createEventBus();
        const first = vi.fn();
        const second = vi.fn();

        bus.subscribe('WorkflowStarted', first);
        bus.subscribe('WorkflowStarted', second);

        bus.publish(createRuntimeEvent({ type: 'WorkflowStarted', payload: { id: 'wf-1' } }));

        expect(first).toHaveBeenCalledOnce();
        expect(second).toHaveBeenCalledOnce();
        expect(bus.handlerCount('WorkflowStarted')).toBe(2);
    });

    it('does not invoke handlers for other event types', () => {
        const bus = createEventBus();
        const handler = vi.fn();
        bus.subscribe('PlanningStarted', handler);

        bus.publish(createRuntimeEvent({ type: 'PlanningFinished', payload: {} }));

        expect(handler).not.toHaveBeenCalled();
    });

    it('clears handlers by event type or entirely', () => {
        const bus = createEventBus();
        const runtimeHandler = vi.fn();
        const sessionHandler = vi.fn();

        bus.subscribe('RuntimeReady', runtimeHandler);
        bus.subscribe('SessionEnded', sessionHandler);

        bus.clear('RuntimeReady');
        bus.publish(createRuntimeEvent({ type: 'RuntimeReady', payload: {} }));
        bus.publish(createRuntimeEvent({ type: 'SessionEnded', payload: {} }));

        expect(runtimeHandler).not.toHaveBeenCalled();
        expect(sessionHandler).toHaveBeenCalledOnce();

        bus.clear();
        expect(bus.handlerCount()).toBe(0);
    });

    it('is a no-op when publishing with no subscribers', () => {
        const bus = createEventBus();

        expect(() => {
            bus.publish(createRuntimeEvent({ type: 'RuntimeStopped', payload: null }));
        }).not.toThrow();
    });
});

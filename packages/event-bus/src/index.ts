/**
 * @pe-ai/event-bus — Runtime Event Bus infrastructure (SPR01 Task 004).
 *
 * KRN01 in-process pub/sub. Transport-only — no persistence, queues, or domain coupling.
 */
export * from './types.js';
export { createEventBus } from './event-bus.js';

/**
 * @pe-ai/context — operational runtime context (SPR01 foundation).
 *
 * Working-context holder for session · project · user · host software · execution slice.
 * Not a replacement for cognitive PCM or durable memory tiers.
 */
export * from './types.js';
export { createContextEngine } from './context-engine.js';

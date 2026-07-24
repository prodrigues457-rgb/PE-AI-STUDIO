import { describe, expect, it } from 'vitest';
import { createContextEngine } from './context-engine.js';

describe('ContextEngine', () => {
    it('starts with empty session context and idle execution', () => {
        const engine = createContextEngine();
        const state = engine.getState();

        expect(state.session).toBeNull();
        expect(state.project).toBeNull();
        expect(state.activeSoftware).toBeNull();
        expect(state.user).toBeNull();
        expect(state.execution.status).toBe('idle');
    });

    it('stores active session context', () => {
        const engine = createContextEngine();
        engine.update({
            session: {
                sessionId: 'sess-001',
                startedAt: '2026-07-23T00:00:00.000Z',
            },
        });

        expect(engine.getState().session).toEqual({
            sessionId: 'sess-001',
            startedAt: '2026-07-23T00:00:00.000Z',
        });
    });

    it('stores active project context', () => {
        const engine = createContextEngine();
        engine.update({
            project: {
                projectId: 'proj-001',
                name: 'Tower A',
                phase: 'concept',
            },
        });

        expect(engine.getState().project).toEqual({
            projectId: 'proj-001',
            name: 'Tower A',
            phase: 'concept',
        });
    });

    it('stores active software context', () => {
        const engine = createContextEngine();
        engine.update({ activeSoftware: 'rhino' });

        expect(engine.getState().activeSoftware).toBe('rhino');
    });

    it('stores current user context', () => {
        const engine = createContextEngine();
        engine.update({
            user: {
                userId: 'user-001',
                displayName: 'Paulo',
            },
        });

        expect(engine.getState().user).toEqual({
            userId: 'user-001',
            displayName: 'Paulo',
        });
    });

    it('updates execution state incrementally', () => {
        const engine = createContextEngine();
        engine.update({
            execution: {
                status: 'running',
                taskId: 'task-001',
                updatedAt: '2026-07-23T01:00:00.000Z',
            },
        });

        expect(engine.getState().execution).toEqual({
            status: 'running',
            taskId: 'task-001',
            updatedAt: '2026-07-23T01:00:00.000Z',
        });
    });

    it('applies partial updates without clearing unrelated fields', () => {
        const engine = createContextEngine({
            session: { sessionId: 'sess-001', startedAt: '2026-07-23T00:00:00.000Z' },
            project: { projectId: 'proj-001', name: 'Tower A' },
            activeSoftware: 'grasshopper',
            user: { userId: 'user-001' },
        });

        engine.update({ activeSoftware: 'revit' });

        const state = engine.getState();
        expect(state.session?.sessionId).toBe('sess-001');
        expect(state.project?.projectId).toBe('proj-001');
        expect(state.activeSoftware).toBe('revit');
        expect(state.user?.userId).toBe('user-001');
    });

    it('clears context fields when updated with null', () => {
        const engine = createContextEngine({
            project: { projectId: 'proj-001', name: 'Tower A' },
            user: { userId: 'user-001' },
        });

        engine.update({ project: null, user: null });

        const state = engine.getState();
        expect(state.project).toBeNull();
        expect(state.user).toBeNull();
    });

    it('returns immutable state snapshots', () => {
        const engine = createContextEngine({
            project: { projectId: 'proj-001', name: 'Tower A' },
        });

        const first = engine.getState();
        engine.update({ activeSoftware: 'autocad' });
        const second = engine.getState();

        expect(first).not.toBe(second);
        expect(first.activeSoftware).toBeNull();
        expect(second.activeSoftware).toBe('autocad');
        expect(Object.isFrozen(first)).toBe(true);
        expect(Object.isFrozen(second)).toBe(true);
        expect(Object.isFrozen(first.project)).toBe(true);
    });

    it('exposes deeply frozen nested context values', () => {
        const engine = createContextEngine({
            user: { userId: 'user-001', displayName: 'Paulo' },
        });

        const snapshot = engine.getState();
        expect(Object.isFrozen(snapshot)).toBe(true);
        expect(Object.isFrozen(snapshot.user)).toBe(true);
        expect(() => {
            (snapshot.user as { userId: string }).userId = 'hacked';
        }).toThrow();
    });

    it('supports multiple supported software targets', () => {
        const engine = createContextEngine();
        const targets = ['rhino', 'grasshopper', 'revit', 'autocad', 'qgis', '3ds-max'] as const;

        for (const software of targets) {
            engine.update({ activeSoftware: software });
            expect(engine.getState().activeSoftware).toBe(software);
        }
    });
});

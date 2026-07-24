export interface TelemetryClient {
    track(event: string, properties?: Record<string, unknown>): void;
}

export function createTelemetryClient(enabled: boolean): TelemetryClient {
    return {
        track(event, properties) {
            if (!enabled) {
                return;
            }
            console.debug('[telemetry]', event, properties ?? {});
        },
    };
}

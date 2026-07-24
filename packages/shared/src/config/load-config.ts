export interface AppConfig {
    readonly env: string;
    readonly logLevel: 'debug' | 'info' | 'warn' | 'error';
    readonly telemetryEnabled: boolean;
}

const DEFAULT_CONFIG: AppConfig = {
    env: 'development',
    logLevel: 'info',
    telemetryEnabled: false,
};

function parseBoolean(value: string | undefined, fallback: boolean): boolean {
    if (value === undefined) {
        return fallback;
    }
    return value === 'true' || value === '1';
}

function parseLogLevel(value: string | undefined): AppConfig['logLevel'] {
    if (value === 'debug' || value === 'info' || value === 'warn' || value === 'error') {
        return value;
    }
    return DEFAULT_CONFIG.logLevel;
}

export function loadConfig(env: NodeJS.ProcessEnv = process.env): AppConfig {
    return {
        env: env.PEAI_ENV ?? DEFAULT_CONFIG.env,
        logLevel: parseLogLevel(env.PEAI_LOG_LEVEL),
        telemetryEnabled: parseBoolean(env.PEAI_TELEMETRY_ENABLED, DEFAULT_CONFIG.telemetryEnabled),
    };
}

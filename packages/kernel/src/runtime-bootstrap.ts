import {
    ROOT_CONTAINER,
    createEventBus,
    createLogger,
    createTelemetryClient,
    createToken,
    loadConfig,
    type AppConfig,
    type EventBus,
    type Logger,
    type TelemetryClient,
} from '@pe-ai/shared';
import { PLATFORM_NAME, PLATFORM_VERSION } from '@pe-ai/core';

export const CONFIG_TOKEN = createToken<AppConfig>('config');
export const LOGGER_TOKEN = createToken<Logger>('logger');
export const EVENT_BUS_TOKEN = createToken<EventBus>('event-bus');
export const TELEMETRY_TOKEN = createToken<TelemetryClient>('telemetry');

export interface RuntimeState {
    readonly started: boolean;
}

export class RuntimeBootstrap {
    private started = false;

    get state(): RuntimeState {
        return { started: this.started };
    }

    async start(): Promise<void> {
        if (this.started) {
            return;
        }

        const config = loadConfig();
        const logger = createLogger({ level: config.logLevel, json: true });
        const eventBus = createEventBus();
        const telemetry = createTelemetryClient(config.telemetryEnabled);

        ROOT_CONTAINER.register(CONFIG_TOKEN, config);
        ROOT_CONTAINER.register(LOGGER_TOKEN, logger);
        ROOT_CONTAINER.register(EVENT_BUS_TOKEN, eventBus);
        ROOT_CONTAINER.register(TELEMETRY_TOKEN, telemetry);

        logger.info('runtime.bootstrap.start', {
            platform: PLATFORM_NAME,
            version: PLATFORM_VERSION,
            env: config.env,
        });

        eventBus.emit('runtime.ready', { platform: PLATFORM_NAME, version: PLATFORM_VERSION });
        telemetry.track('runtime.started', { env: config.env });

        this.started = true;
    }

    async stop(): Promise<void> {
        if (!this.started) {
            return;
        }

        const logger = ROOT_CONTAINER.resolve(LOGGER_TOKEN);
        logger.info('runtime.bootstrap.stop');
        this.started = false;
    }
}

export function createRuntimeBootstrap(): RuntimeBootstrap {
    return new RuntimeBootstrap();
}

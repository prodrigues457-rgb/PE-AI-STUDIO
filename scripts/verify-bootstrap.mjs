#!/usr/bin/env node
/**
 * BOOT00 validation helper — verifies workspace packages are present.
 */
import fs from 'node:fs';
import path from 'node:path';

const requiredPaths = [
  'apps/desktop',
  'packages/core',
  'packages/kernel',
  'packages/shared',
  'packages/contracts',
  'packages/memory',
  'packages/decision',
  'packages/rhino',
  'packages/grasshopper',
  'packages/workflow',
];

const missing = requiredPaths.filter((entry) => !fs.existsSync(path.resolve(entry)));

if (missing.length > 0) {
  console.error('BOOT00 validation failed. Missing paths:', missing.join(', '));
  process.exit(1);
}

console.log('BOOT00 workspace structure validated.');

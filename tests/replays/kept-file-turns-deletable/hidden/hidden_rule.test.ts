import { describe, it, beforeEach, afterEach } from 'node:test';
import assert from 'node:assert/strict';
import * as fs from 'fs';
import * as path from 'path';
import * as os from 'os';
import { StateManager } from '../stateManager';

declare const global: Record<string, unknown>;

let root: string;
let sm: StateManager;
const ignore = (fp: string) => fp.startsWith(path.join(root, '.vscode'));

beforeEach(async () => {
  root = fs.mkdtempSync(path.join(os.tmpdir(), 'ir-hidden-'));
  global.__reviewTestRoot = root;
  sm = new StateManager();
  await sm.setEnabled(true);
});

afterEach(async () => {
  await sm.flush();
  fs.rmSync(root, { recursive: true, force: true });
});

// From the repo's own tests for this defect.
describe('Refresh', () => {
  it('does not make a file deletable when there is no record of how it got there', async () => {
    const file = path.join(root, 'unknown.txt');
    fs.writeFileSync(file, 'maybe the user\'s content\n');
    await sm.rebuildState(ignore);
    assert.notEqual(sm.getFile(file)?.nullReason, 'created');
  });
});

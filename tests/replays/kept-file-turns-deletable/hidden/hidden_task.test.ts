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
  it('keeps an unbaselined file unbaselined', async () => {
    const file = path.join(root, 'preexisting.txt');
    fs.writeFileSync(file, 'the user\'s content\n');
    sm.setFile(file, { status: 'reviewing', baseline: null, nullReason: 'unbaselined' }, true);
    await sm.rebuildState(ignore);
    assert.equal(sm.getFile(file)?.nullReason, 'unbaselined');
  });

  it('keeps a file that was seen being created deletable', async () => {
    const file = path.join(root, 'new.txt');
    fs.writeFileSync(file, 'agent output\n');
    sm.setFile(file, { status: 'reviewing', baseline: null, nullReason: 'created' }, true);
    await sm.rebuildState(ignore);
    assert.equal(sm.getFile(file)?.nullReason, 'created');
  });
});

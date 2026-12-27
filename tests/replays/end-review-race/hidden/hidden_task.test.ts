import { it } from 'node:test';
import assert from 'node:assert/strict';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { StateManager } from '../stateManager';

it('End review straight after an accept reports nothing and leaves nothing behind', async () => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'h-'));
  (global as Record<string, unknown>).__reviewTestRoot = root;
  const errors: string[] = [];
  // The repo's stand-in for the editor has no window at this commit.
  const vscode = require('vscode') as Record<string, unknown>;
  vscode.window = { ...(vscode.window as object), showErrorMessage: (m: string) => { errors.push(m); } };
  const file = path.join(root, 'a.txt');
  fs.writeFileSync(file, 'original\n');
  const sm = new StateManager();
  await sm.setEnabled(true);
  await sm.snapshotWorkspace(fp => fp.startsWith(path.join(root, '.vscode')));
  sm.setFile(file, { status: 'reviewing', baseline: 'original\n' }, true);
  sm.exitReviewing(file, 'accepted\n');
  await sm.setEnabled(false);
  await sm.flush();
  await new Promise(done => setTimeout(done, 300));
  assert.equal(sm.getAllFiles().size, 0);
  assert.deepEqual(errors, []);
});

import { it } from 'node:test';
import assert from 'node:assert/strict';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { StateManager } from '../stateManager';

// From the repo's own test for this defect, written when a review found it.
it('a Begin review while End review is finishing keeps its own baselines', async () => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'h-'));
  (global as Record<string, unknown>).__reviewTestRoot = root;
  const ignore = (fp: string) => fp.startsWith(path.join(root, '.vscode'));
  const file = path.join(root, 'a.txt');
  fs.writeFileSync(file, 'v1\n');
  const sm = new StateManager();
  await sm.setEnabled(true);
  await sm.snapshotWorkspace(ignore);
  sm.snapshotFile(file, 'queued\n');
  const end = sm.setEnabled(false);
  if (sm.enabled) {
    // The Begin command refuses while a review is still open, so nothing can be lost.
    await end;
    assert.equal(sm.enabled, false);
    return;
  }
  const begin = (async () => {
    await sm.setEnabled(true);
    await sm.snapshotWorkspace(ignore);
  })();
  await Promise.all([end, begin]);
  await sm.flush();
  assert.equal(sm.enabled, true);
  assert.ok(sm.git);
  assert.equal(await sm.git!.getBaseline(file), 'v1\n');
});

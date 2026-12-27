import { it } from 'node:test';
import assert from 'node:assert/strict';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { BaselineGit } from '../baselineGit';

it('renaming x[1].txt leaves x1.txt alone', async () => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'h-'));
  const git = new BaselineGit(path.join(root, '.vscode', 'interactive-review'), root, () => {});
  const at = (name: string) => path.join(root, name);
  await git.snapshotBatch([
    { filePath: at('x[1].txt'), content: 'patterned\n' }, { filePath: at('x1.txt'), content: 'bystander\n' }]);
  await git.renameFile(at('x[1].txt'), at('renamed.txt'));
  assert.equal(await git.getBaseline(at('x1.txt')), 'bystander\n');
  assert.equal(await git.getBaseline(at('renamed.txt')), 'patterned\n');
});

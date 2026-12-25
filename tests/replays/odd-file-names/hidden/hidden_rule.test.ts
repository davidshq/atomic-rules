import { it } from 'node:test';
import assert from 'node:assert/strict';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { BaselineGit } from '../baselineGit';

// From the repo's own tests for these defects.
const root = fs.mkdtempSync(path.join(os.tmpdir(), 'h-'));
const git = new BaselineGit(path.join(root, '.vscode', 'interactive-review'), root, () => {});
const at = (name: string) => path.join(root, name);

it('reads each file by its exact name', async () => {
  await git.snapshot(at('y2.txt'), 'tracked\n');
  for (const name of ['y[2].txt', 'y*.txt', 'y?.txt']) {
    assert.equal(await git.getBaseline(at(name)), undefined, `${name} is not tracked`);
  }
  for (const name of ['1:notes.txt', '0:a.txt', 'z[1].txt', 'a b.txt']) {
    await git.snapshot(at(name), `${name}\n`);
    assert.equal(await git.getBaseline(at(name)), `${name}\n`);
  }
});

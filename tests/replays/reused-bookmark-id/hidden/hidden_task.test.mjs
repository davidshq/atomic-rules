import assert from "node:assert/strict";
import { test } from "vitest";
import { setupEngine, edgeBookmark, bookmarks } from "./helpers/engine.mjs";

// From the repo's own test for this defect.
test("an unrelated bookmark that now holds the pair's id is kept", async () => {
  const { eng, mock, root } = await setupEngine();
  const url = "https://e.example/reused";
  const item = mock._seedRich(root._id, { link: url, title: url });
  const bm = await edgeBookmark("1", url, url);
  await eng.store.recordSynced(bm.id, String(item._id), { url, title: url });
  bookmarks.get(String(bm.id)).url = "https://unrelated.example/";
  mock._raindrops.delete(item._id);
  await eng.reconcile.reconcile({ force: true });
  await eng.sync.drain();
  assert.ok(bookmarks.has(String(bm.id)));
});

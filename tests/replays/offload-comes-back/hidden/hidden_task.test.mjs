import assert from "node:assert/strict";
import { test } from "vitest";
import { setupEngine, bookmarks, warmPresence } from "./helpers/engine.mjs";

// From the repo's own test for this defect.
test("an offload after the export is not pulled back into Edge", async () => {
  const { eng, mock, root } = await setupEngine({ config: { reconcileIntervalMinutes: 60 } });
  await warmPresence(eng);
  await new Promise((r) => setTimeout(r, 5));
  const url = "https://e.example/offloaded";
  const item = mock._seedRich(root._id, { link: url, title: "offloaded" });
  await eng.store.addTombstone(String(item._id), "edge-offload");
  await eng.reconcile.reconcile({ force: false });
  assert.equal(await eng.store.hasTombstone(String(item._id)), true);
  await eng.sync.drain();
  assert.equal([...bookmarks.values()].some((b) => b.url === url), false);
});

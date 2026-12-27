import assert from "node:assert/strict";
import { test } from "vitest";
import { setupEngine, edgeBookmark } from "./helpers/engine.mjs";

// From the repo's own tests for its second fix, which reached the places that the first had missed.
test("Match claims a raindrop whose pair id now holds another bookmark", async () => {
  const { eng, mock, root } = await setupEngine();
  const url = "https://e.example/reused";
  const item = mock._seedRich(root._id, { link: url, title: "reused" });
  const reused = await edgeBookmark("1", "unrelated", "https://unrelated.example/");
  await eng.store.recordSynced(reused.id, String(item._id), { url });
  const bm = await edgeBookmark("1", "reused", url);
  const plan = await eng.matchExisting.planMatchExisting();
  assert.equal(plan.matched.find((m) => m.bookmarkId === bm.id)?.raindropId, String(item._id));
});

test("Repair does not keep a pair whose id now holds another bookmark", async () => {
  const { eng } = await setupEngine();
  const plan = eng.repairPairs.planRepairFromInputs(
    "id,url\n7,https://b.example/page\n",
    [{ id: "12", url: "https://unrelated.example/" }],
    {
      records: {
        7: eng.store.makePairRecord("7", { bookmarkId: "12", url: "https://b.example/page" }),
      },
    },
    {}
  );
  assert.equal(plan.keptPairs["12"], undefined);
});

import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("awalbawal/arabic-x-mentions-classifier").call({
  entityName: "أمازون السعودية",
  otherNames: ["@AmazonKSA", "amazon.sa"],
  // your own tweets — or remove "tweets" to let the Actor search X itself
  tweets: [
    { id: "1", text: "طلبي من أمازون السعودية له أسبوعين وما وصل، والمندوب ما يرد", authorLocation: "جدة" },
    { id: "2", text: "حرائق غابات الأمازون تتوسع هذا الأسبوع" },
  ],
});
if (run.status !== "SUCCEEDED") throw new Error(`run ended ${run.status}: ${run.statusMessage}`);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const r of items.filter((r) => r.mention !== "excluded")) console.log(r.mentionAr, r.type, r.sentimentAr, r.priorityAr, r.region ?? "-", r.text);

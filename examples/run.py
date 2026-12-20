import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])


def field(obj, camel, snake):
    """apify-client 1.x/2.x returns a dict, 3.x returns an object."""
    return obj[camel] if isinstance(obj, dict) else getattr(obj, snake)

run = client.actor("awalbawal/arabic-x-mentions-classifier").call(run_input={
    "entityName": "أمازون السعودية",
    "otherNames": ["@AmazonKSA", "amazon.sa"],
    # Label your own tweets (from any source) — or remove "tweets" to let the Actor search X itself
    "tweets": [
        {"id": "1", "text": "طلبي من أمازون السعودية له أسبوعين وما وصل، والمندوب ما يرد", "author": "user1", "authorLocation": "جدة"},
        {"id": "2", "text": "شكرًا @AmazonKSA التوصيل نفس اليوم في الرياض 👏", "author": "user2"},
        {"id": "3", "text": "حرائق غابات الأمازون تتوسع هذا الأسبوع", "author": "user3"},
        {"id": "4", "text": "كيف أرجّع منتج لأمازون؟ أول مرة أطلب", "author": "user4", "authorLocation": "الدمام"},
    ],
})

status = field(run, "status", "status")
if str(status).split(".")[-1].upper() != "SUCCEEDED":
    raise SystemExit(f"run ended {status}: {field(run, 'statusMessage', 'status_message')}")

rows = list(client.dataset(field(run, "defaultDatasetId", "default_dataset_id")).iterate_items())
order = {"high": 0, "medium": 1, "low": 2}
about_us = [r for r in rows if r.get("mention") != "excluded"]
about_us.sort(key=lambda r: order.get(r.get("priority"), 3))

for r in about_us:
    print(f'{r.get("priorityAr")} · {r.get("type")} · {r.get("sentimentAr")} · {r.get("region") or "-"}')
    print("  ", (r.get("text") or "").replace("\n", " ")[:120])
    if r.get("url"):
        print("  ", r["url"])
print(len(rows) - len(about_us), "tweets excluded (same name, something else)")

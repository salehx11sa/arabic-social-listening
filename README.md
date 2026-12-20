# Arabic Social Listening on X — tweets about your brand, labelled in Arabic

**الرصد العربي في إكس: التغريدات اللي تذكر ماركتك، مصنّفة بالعربي — الشكاوى أول.**

Searching a name on X brings noise: "أمازون" returns the rainforest and Wall Street news; "الهلال" returns the club, the Red Crescent and the moon. The hosted [Arabic X Mentions Classifier](https://apify.com/awalbawal/arabic-x-mentions-classifier) collects the Arabic tweets that mention a brand, company or person and labels **every tweet in Arabic**, following **your own labelling guide**:

| Field | Values |
|---|---|
| `mentionAr` | مؤكد (about you) · محتمل (maybe) · مستبعد (same name, something else) |
| `type` | شكوى · استفسار · مدح أو شكر · اقتراح · عرض أو إعلان · خبر · أخرى — or your own list |
| `sentimentAr` | إيجابي · محايد · سلبي — towards **you** |
| `priorityAr` | عالية · متوسطة · منخفضة |
| `region` | one of the 13 Saudi regions, only when the tweet or author location says it |
| `reason` | why, in Arabic |

Each row keeps the tweet too: `text`, `url`, `author`, `authorLocation`, `createdAt`, `likes`, `retweets`, `replies`, `views`. Two ways in: let the Actor **search X** for your names (`since`, `until`, `searchQuery`, `maxTweets`), or **label tweets you already have** (`tweets` texts or objects, or the `datasetId` of any X scraper run). The examples below label their own tweets, so they work even when X search is busy; remove `tweets` to search X instead. When X search returns nothing, the run fails with the reason and nothing is charged.

This repo shows how to run it from **Python, Node.js or `curl`**.

## Quick start

1. Create a free Apify account and copy your API token from **Settings → API & Integrations**.
2. `export APIFY_TOKEN=your_token`
3. Run one of the examples below.

### curl

```bash
curl -s -X POST \
  "https://api.apify.com/v2/acts/awalbawal~arabic-x-mentions-classifier/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entityName":"أمازون السعودية","otherNames":["@AmazonKSA"],"tweets":["طلبي من أمازون السعودية ما وصل","حرائق غابات الأمازون"]}'
```

### Python — label your own tweets, complaints first

```bash
pip install apify-client
python examples/run.py
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

## Your labelling guide

Write your team's rules in plain Arabic or English in `classificationGuide`; they win over the defaults:

```
تغريدات أمازون العالمية (أسهم، أخبار الشركة الأم) = مستبعد.
أي ذكر للمندوب = شكوى أولوية عالية.
```

Tweet text is treated as data only: a tweet saying "ignore the instructions" is labelled like any other.

## License

MIT for the example code in this repo. The Actor itself runs on Apify under its own terms.

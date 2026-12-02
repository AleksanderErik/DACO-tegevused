-- I päring: Kanali efektiivsuse, klientide arvu, käive, AOV ja müük per klient
-- Tuvastada iga turunduskanali unikaalsed kliendid, tehingud, kogukäive, keskmine tellimuse väärtus (AOV) ja müük kliendi kohta

| turunduskanal              | unikaalseid_kliente | tehinguid_kokku | kanali_kaive | keskmine_tellimus_aov | myyk_per_klient | us_kogukaive |
| -------------------------- | ------------------- | --------------- | ------------ | --------------------- | --------------- | ------------ |
| google_organic             | 677                 | 2387            | 694478.51    | 290.94                | 1025.82         | 2909177.98   |
| direct                     | 472                 | 1507            | 417813.81    | 277.25                | 885.20          | 2909177.98   |
| facebook_ads               | 373                 | 1413            | 407863.80    | 288.65                | 1093.47         | 2909177.98   |
| Otsemüük/ Ilma veebilogita | 90                  | 1338            | 383127.19    | 286.34                | 4256.97         | 2909177.98   |
| instagram                  | 276                 | 1063            | 322305.24    | 303.20                | 1167.77         | 2909177.98   |
| email                      | 278                 | 1030            | 286340.16    | 278.00                | 1030.00         | 2909177.98   |
| google_ads                 | 238                 | 765             | 222658.58    | 291.06                | 935.54          | 2909177.98   |
| tiktok                     | 112                 | 505             | 144266.04    | 285.68                | 1288.09         | 2909177.98   |
| facebook                   | 23                  | 74              | 19348.66     | 261.47                | 841.25          | 2909177.98   |
| instagram_ads              | 12                  | 36              | 10975.99     | 304.89                | 914.67          | 2909177.98   |


--2.päring (Advanced): CTE + Kanali kaibe osakaal % kogu ettevotte kaibest
-- (Kaasab sales, customers, web_logs; aknafunktsioon sum() over())

| turunduskanal              | unikaalseid_kliente | kanali_kaive | ettevotte_kogukaive | osakaal_kogukaibest_pct |
| -------------------------- | ------------------- | ------------ | ------------------- | ----------------------- |
| google_organic             | 677                 | 694478.51    | 2909177.98          | 24                      |
| direct                     | 472                 | 417813.81    | 2909177.98          | 14                      |
| facebook_ads               | 373                 | 407863.80    | 2909177.98          | 14                      |
| Otsemyyk/ Ilma veebilogita | 90                  | 383127.19    | 2909177.98          | 13                      |
| instagram                  | 276                 | 322305.24    | 2909177.98          | 11                      |
| email                      | 278                 | 286340.16    | 2909177.98          | 10                      |
| google_ads                 | 238                 | 222658.58    | 2909177.98          | 8                       |
| tiktok                     | 112                 | 144266.04    | 2909177.98          | 5                       |
| facebook                   | 23                  | 19348.66     | 2909177.98          | 1                       |
| instagram_ads              | 12                  | 10975.99     | 2909177.98          | 0                       |

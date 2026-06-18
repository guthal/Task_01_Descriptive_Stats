# Findings: Dataset Analysis in Q&A Format

**Q: Which organizations appeared to spend the most?**

A: The dataset does not contain exact spend amounts, only spending ranges (buckets).
Therefore, exact dollars cannot be calculated without additional processing.

A: The organizations with the most ads are:

Organization | Number of Ads
--- | ---
Kamala Harris | 55,503
Donald J. Trump | 23,988
Joe Biden | 14,822
The Daily Scroll | 10,461
Kamala HQ | 7,564

A: The most common campaign bylines are:

- HARRIS FOR PRESIDENT
- HARRIS VICTORY FUND
- BIDEN VICTORY FUND
- DONALD J. TRUMP FOR PRESIDENT 2024, INC.
- Trump National Committee JFC

A: This suggests that Democratic campaign organizations, especially Harris-affiliated groups, were responsible for a large share of advertising activity.

---

**Q: Is spending concentrated among a few organizations?**

A: Yes. The dataset is heavily concentrated.

- 4,546 unique page names
- 3,790 unique bylines

A: The top three entities account for:

- Kamala Harris: 55,503 ads
- Donald J. Trump: 23,988 ads
- Joe Biden: 14,822 ads

A: Combined, these three represent approximately 94,313 ads out of 246,745 total ads, or about 38.2% of the dataset.

A: This means nearly 40% of all ads came from just three major political entities, indicating a concentrated advertising landscape.

---

**Q: Which candidates were mentioned most?**

A: The most frequent candidate mentions are:

Mention | Count
--- | ---
Donald Trump | 53,182
Kamala Harris | 31,019
President Trump | 14,580
Joe Biden | 14,059

A: If "Donald Trump" and "President Trump" are combined, they total 67,762 mentions, which exceeds the mention counts for Kamala Harris and Joe Biden by a large margin.

A: This indicates that Trump was the central focus of much of the political advertising content.

---

**Q: Were there time-based advertising spikes?**

A: Yes. The strongest activity happened immediately before Election Day.

Most common ad creation dates:

Date | Ads Created
--- | ---
2024-10-27 | 8,619
2024-10-28 | 7,356
2024-10-26 | 6,414

Most common delivery start dates:

Date | Count
--- | ---
2024-10-28 | 10,089
2024-10-27 | 7,290
2024-10-26 | 6,793

Most common stop date:

- 2024-11-05 (Election Day)

A: The data shows a typical political advertising surge: heavy late-October creation, strong final-week deployment, and many campaigns ending on Election Day.

---

**Q: Are there any geographic patterns?**

A: Geographic information is limited.

There are no explicit dataset columns for:

- State
- City
- ZIP code
- Region

A: As a result, strong geographic conclusions cannot be drawn directly.

A: However, audience size patterns suggest broad targeting.

Audience Bucket | Number of Ads
--- | ---
1,000,001+ | 100,146

A: This indicates many campaigns targeted national-scale audiences rather than narrow local regions.

---

**Q: What surprised you in the findings?**

A: Several observations stood out.

1. Trump dominated mentions despite Harris dominating ad volume.

- Kamala-affiliated organizations produced the largest number of ads.
- Trump was mentioned far more frequently than any other candidate.
- This suggests many ads focused on Trump-related messaging.

2. Political advertising was highly concentrated.

- Although there were 4,546 unique pages, a small number of organizations generated a disproportionately large volume of ads.
- This resembles a winner-takes-most distribution.

3. Most ads used Calls-To-Action.

Type | Percentage
--- | ---
CTA (Call To Action) | 57.3%
Advocacy | 54.9%

A: This means campaigns were primarily trying to raise money, encourage voting, or drive engagement rather than only inform voters.

4. Some policy topics were surprisingly rare.

Topic | Percentage
--- | ---
Economy | 12.2%
Health | 10.9%
Women’s Issues | 8.1%
Foreign Policy | 0.5%
LGBTQ Issues | 0.3%
Technology & Privacy | 0.1%

A: These low percentages suggest the dataset emphasized broad political messaging over policy-specific discussion.

I expected topics like foreign policy and technology to appear more often during a presidential election. Instead, campaigns focused overwhelmingly on voter mobilization, fundraising, and broad political messaging.
# What to change when a number is low

Change one thing at a time, and wait at least one to two weeks (or enough downloads) before judging it.

| Low number | Likely cause | Change first | Step to rerun |
|---|---|---|---|
| Search impressions | keywords too competitive or irrelevant | swap low-relevance keywords; add a second English localization keyword field | ios-aso, then ios-store-listing |
| Product page conversion | first screenshot or subtitle unclear | rewrite the first screenshot caption in the user's words; test with Product Page Optimization (App Store Connect) | ios-assets |
| Day-1 retention | slow first win; login or paywall before value | shorten onboarding; delay the paywall until after the first win | ios-extend (flows + build) |
| Paywall → trial | value unclear; price shock | sharper benefit list; show the yearly option as default with the monthly equivalent (smaller) | ios-extend (paywall) |
| Trial → paid | users don't reach the core loop during the trial | a reminder before the trial ends (opt-in notification); in-trial onboarding | ios-extend |
| Churn | no ongoing value | regular content or features; check reviews for the reason | ios-research (new round) |
| Refunds | misleading expectations | make the paywall and description more precise | ios-flows / ios-store-listing via ios-extend |
| Crash rate | a specific crash | Xcode Organizer > Crashes, fix the top one first | ios-extend |
| Ratings | bugs, paywall frustration | answer reviews; fix the top complaint; requestReview only after success moments | ios-extend |

## Never
- Buy or trade reviews, ratings or downloads.
- Reward a rating or gate content behind it.
- Ask only happy users to rate through a custom filter.
- Use incentivized-install or "keyword install" services.
Apple treats these as fraud (5.6.1, 5.6.3) and may close the account.

## Fine
- Apple Search Ads, honest social posts, a website, press, Product Page Optimization tests, custom product pages, in-app events (2.3.13), promotional text updates (no review needed).

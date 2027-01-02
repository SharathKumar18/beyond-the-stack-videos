# SF71 real test with Claude (2 Jan 2027, run by the scheduled producer; a fresh Claude subagent with no tools and no other context)

## Prompt (example budget, invented for the test)
"Here is my monthly budget. I'm a 23-year-old in Bengaluru, I share a flat, and I have ₹10,000 a month left for everything after rent. Where could I find savings? Be specific.
Food delivery (Swiggy/Zomato): ₹3,200
Groceries: ₹1,800
OTT subscriptions (Netflix, Hotstar, Prime, Spotify): ₹1,150
Auto and cab rides: ₹1,600
Mobile recharge: ₹350
Gym membership: ₹1,200
Eating out with friends: ₹700"

## Claude's answer (verbatim, key numbers)
- Opened: "your list adds up to exactly ₹10,000. You save nothing"
- 1. Food delivery ₹3,200 -> about ₹1,200 (saves about ₹2,000) "This is your biggest leak." ... "Your grocery spend may go up by ₹200 to ₹300"
- 2. OTT ₹1,150 -> about ₹300-400 (saves about ₹750)
- 3. Autos and cabs ₹1,600 -> about ₹900-1,000 (saves about ₹600-700)
- 4. Groceries ₹1,800 (saves ₹200-300 while buying more)
- 5. Gym ₹1,200 (saves ₹0-1,200, "depending on how often you go")
- 6. Keep mobile ₹350 and eating out ₹700 as they are
- Revised: delivery 1,200; groceries 2,000; OTT 400; transport 1,000; mobile 350; gym 1,000; eating out 700 = "about ₹6,650, which frees up about ₹3,350 a month"
- Closing: "If you only make one change, make it food delivery. That single change gets you about two-thirds of the way."
- (It also suggested saving/investing the money; not used in the video: explain, never advise.)

## Full answer (verbatim)
The first thing to notice is that your list adds up to exactly ₹10,000. You save nothing, and nothing is set aside for costs that come up without warning: a doctor's visit, a phone repair, clothes, a trip home. Here's where I'd cut, biggest savings first.

1. Food delivery: ₹3,200, could be about ₹1,200 (saves about ₹2,000)
This is your biggest leak. ₹3,200 is roughly 10 to 12 orders a month, and on each one you pay extra in delivery fees, platform fees, packaging, and menu prices that are often higher than in the restaurant.
- Set a limit of one order a week. Make it a planned treat, not something you fall back on at 10 pm.
- Cook two or three simple things in bulk on Sunday (dal, rice, a sabzi, egg curry) so a meal is always ready.
- Think about a local tiffin or mess service for weekday lunches or dinners. Bengaluru has plenty near offices and PGs, and they usually cost much less per meal than delivery.
- When you do order, pick it up yourself if the place is close. Only pay for Swiggy One or Zomato Gold if you're still ordering often enough to earn it back.
- Your grocery spend may go up by ₹200 to ₹300 because of this. That's fine, and the net saving is still large.

2. OTT subscriptions: ₹1,150, could be about ₹300–400 (saves about ₹750)
Four services is more than most people actually watch.
- Keep one video service at a time and switch every month or two: Hotstar during cricket season, Netflix when there's a show you want.
- Split plans with your flatmates. A Netflix plan shared by three or four people, or a Spotify Duo or Family plan, costs each person a fraction of a solo plan.
- If you keep Prime, pay once a year or look at Prime Lite. It works out much cheaper per month.
- Check whether a Jio or Airtel recharge plan bundles Hotstar, Prime or Netflix for slightly more than your current ₹350.

3. Autos and cabs: ₹1,600, could be about ₹900–1,000 (saves about ₹600–700)
- Use Namma Metro or BMTC buses wherever the route works. A metro smart card gives a small discount, and if you travel every day, a BMTC monthly pass can pay for itself.
- For short trips, Rapido bike taxis or Namma Yatri are usually much cheaper than Uber or Ola cabs.
- Share rides with flatmates or colleagues going the same way, and avoid booking at peak surge times when you can.

4. Groceries: ₹1,800 (saves about ₹200–300 while buying more)
- Cut down on 10-minute apps (Blinkit, Zepto, Instamart) for small top-ups. Their prices and small-order fees add up quickly.
- Buy staples once a month (rice, atta, dal, oil) from a local kirana, a wholesale store or a scheduled BigBasket order. Buy vegetables from a local market or pushcart.
- Split shared staples with your flatmates. Buying larger packs is cheaper.

5. Gym: ₹1,200 (saves ₹0–1,200, depending on how often you go)
- If you go three or more times a week, keep it. It's worth the money. Paying quarterly or yearly usually brings the monthly cost down.
- If you go less than twice a week, cancel it. Run or walk in Cubbon Park, Lalbagh or a local ground, and do free bodyweight workouts at home. Rejoin when you're ready to be consistent.

6. Keep these as they are
- Mobile recharge at ₹350 is reasonable. The only change I'd make is a plan that bundles OTT.
- Eating out with friends at ₹700 is modest, and time with friends matters at 23. Don't cut it.

What the revised budget could look like
- Food delivery: ₹1,200 / Groceries: ₹2,000 / OTT: ₹400 / Transport: ₹1,000 / Mobile: ₹350 / Gym: ₹1,000 (paid yearly or quarterly) / Eating out: ₹700
- Total: about ₹6,650, which frees up about ₹3,350 a month

What to do with the freed-up ₹3,000+
1. Set up an automatic transfer on payday. If the money leaves your account first, you won't spend it.
2. Build an emergency fund first, aiming for ₹30,000 to ₹50,000, in a recurring deposit or a liquid mutual fund.
3. Once that's done, start a monthly SIP in an index fund, even ₹1,000 to ₹2,000. Starting at 23 gives compounding many years to work.

If you only make one change, make it food delivery. That single change gets you about two-thirds of the way.

## Check (calc.py)
Its own revised budget frees ₹3,350 (33.5% of ₹10,000). Food delivery cut = ₹2,000 = 59.7% of the ₹3,350; minus the ₹200 grocery rise it built in, ₹1,800 = 53.7%. "About two-thirds" (66.7%) overstates it. It also said it could not know how often the gym is used.

import json
g=[1366.1,1363.7,1356.2,1368.4,1339.8,1331.0,1334.1,1308.1,1279.3,1269.3,1281.3,1232.8,1178.1]
weeks=[str(w) for w in range(36,49)]
INFO="0158CB"
WC=[3.2,1.5,1.5,1.9,1.4,1.59]; HC=["Campaign","Spend Week 48","Leads 47 To 48","CPL Week 48","MOAS To 1 Nov","Our View"]
WK=[3.4,1.6,1.0,3.4,1.69]; AK=["l","r","r","l","l"]
LL=["l","l","l","l","l"]
S=[]
S.append({"type":"cover","label":"Google Ads","title":"Guldbrev","title2":"Week 48 Report",
 "scope":"23 to 29 November 2026 against the week before: what happened, why, and what we do next."})
S.append({"type":"summary","kicker":"Summary","h1":"Leads cost less in Sweden and Norway,","h2":"but gold fell 4% and fewer came in.",
 "wins":[
  {"value":"−7%","label":"Sweden Cost Per Lead","title":"Sweden got cheaper","detail":"1,477 to 1,371 SEK. Leads down 11%."},
  {"value":"−13%","label":"Norway Cost Per Lead","title":"Norway got cheaper","detail":"1,582 to 1,380 NOK. Leads down 24%."},
  {"value":"36","label":"Silver Leads, Was 26","title":"Silver up, AI Max off","detail":"Cost per lead 1,039 to 832 SEK."},
  {"value":"28","label":"Changes Made On 2 December","title":"Work done this week","detail":"Two of Robert's proposals, plus keyword work."}],
 "issues":[{"title":"Konkurrenter cost 1,742 SEK per lead, up from 1,089","detail":"AI Max spent 45,577 SEK there in 30 days."}],
 "happened":[
  {"t":"Gold fell 4.4% in the week","d":"Brand leads fell with it: Sweden −4%, Norway −18%."},
  {"t":"Impression share slipped in all three markets","d":"Sweden 44.5%, Norway 49.7%, Finland 25.9%. Tavex is rising."},
  {"t":"The Netherlands and Kultainfo are still paused","d":"The previous agency paused them, with no note on why."}],
 "next":[
  {"t":"7 Dec","d":"AI Max off test in Konkurrenter; seller ad groups in Germany."},
  {"t":"16 Dec","d":"Bid steps up in Norway and Sweden Sälja; Germany down 20%."},
  {"t":"21 Dec","d":"No bid target changes until 1 January, as Robert proposed."}]})
# ---------------- Sweden
S.append({"type":"results","kicker":"Sweden · Non-Brand Result","h1":"Sweden spent 17% less for 11% fewer leads,","h2":"so each lead cost 7% less.",
 "tiles":[{"label":"CRM Leads","value":"185","tone":"bad"},{"label":"Cost Per CRM Lead","value":"1,371 SEK","tone":"good"},{"label":"Spend","value":"253,686 SEK","tone":"accent"}],
 "table":{"periods":["Week 46","Week 47","Week 48"],"rows":[
  {"metric":"Spend (SEK)","values":["289,906","307,271","253,686"],"meaning":"Down 17%","tone":"neutral"},
  {"metric":"CRM leads","values":["245","208","185"],"meaning":"Down 11%","tone":"bad"},
  {"metric":"Cost per lead (SEK)","values":["1,183","1,477","1,371"],"meaning":"Down 7%","tone":"good"},
  {"metric":"Brand CRM leads","values":["103","90","86"],"meaning":"Down 4%","tone":"bad"},
  {"metric":"Gold (SEK per g)","values":["1,281","1,233","1,178"],"meaning":"Down 4.4%","tone":"bad"}]},
 "insight":{"chip":"Mixed","tone":"info","apa":"Cheaper leads, fewer of them.",
  "kenapa":"AI Max went off in five campaigns. Clicks fell from 16,866 to 13,088.",
  "langkah":"Hold Sälja and Silver. Fix Konkurrenter."}})
S.append({"type":"why","kicker":"Sweden · Why Leads Fell","h1":"We removed the broad clicks; the rest","h2":"of the drop follows the gold price.",
 "problem":"Leads fell from 208 to 185",
 "rows":[
  {"cause":"AI Max off removed weak clicks","evidence":"Clicks down 22%, leads down 11%.","status":"Proven","next":"Keep off; read leads on 8 Dec"},
  {"cause":"Fewer people sell when gold falls","evidence":"Gold down 4.4%. Brand leads down 4%.","status":"Likely","next":"No bid change for gold; watch it daily"},
  {"cause":"AI Max widened Konkurrenter","evidence":"One generic search: 2,397 SEK, no lead.","status":"Likely","next":"50/50 test, AI Max off, 7 Dec"}],
 "conclusion":"the AI Max change worked. Konkurrenter still runs AI Max and is the open problem."})
S.append({"type":"campaign","kicker":"Sweden · Per Campaign","h1":"Four campaigns got cheaper, two got dearer:","h2":"Konkurrenter rose 60% per lead.",
 "headers":HC,"widths":WC,
 "rows":[
  {"name":"Guld Sälja","sub":"AI Max off 24 Nov","cells":["58,814","62 to 45","1,307 (−12%)","1.98"],"decision":"Hold","tone":"good"},
  {"name":"Sälja KW Exact","sub":"On 95% of its searches","cells":["31,159","21 to 27","1,154 (−26%)","2.30"],"decision":"Keywords added","tone":"good"},
  {"name":"Silver","sub":"AI Max off 25 Nov","cells":["29,957","26 to 36","832 (−20%)","1.22"],"decision":"Clean keywords","tone":INFO},
  {"name":"Guldpris","sub":"AI Max test ended","cells":["56,262","39 to 33","1,705 (−22%)","1.97"],"decision":"Lower bids","tone":"bad"},
  {"name":"Konkurrenter","sub":"AI Max still on","cells":["66,196","48 to 38","1,742 (+60%)","1.79"],"decision":"Test AI Max off","tone":"bad"},
  {"name":"Guldpris I KW","sub":"Too few leads to judge","cells":["8,058","8 to 2","4,029","2.33"],"decision":"Watch","tone":"muted"}],
 "artinya":"spend and cost per CRM lead (CPL) are in SEK.",
 "langkah":"test AI Max off in Konkurrenter from 7 December."})
S.append({"type":"why","kicker":"Sweden · Why MOAS Is Below 2.0","h1":"Three places pull Sweden's MOAS down;","h2":"together they spent 1.1 million SEK.",
 "problem":"MOAS 1.89, target 2.0",
 "rows":[
  {"cause":"Price lookups in Guldpris","evidence":"Aktuellt ad group: MOAS 1.46 on 706,252 SEK.","status":"Proven","next":"Own bid target, 935 SEK, on Robert's yes"},
  {"cause":"Silver price and pawn keywords","evidence":"Five keywords: MOAS 0.77 on 336,592 SEK.","status":"Proven","next":"Pause the five, on Robert's yes"},
  {"cause":"AI Max in Konkurrenter","evidence":"October MOAS 1.11. 45,577 SEK in 30 days.","status":"Likely","next":"50/50 test, AI Max off, 7 Dec"}],
 "conclusion":"the best campaign, Sälja KW Exact, runs at 2.30. The fix is in these three places, not across the account."})
S.append({"type":"campaign","kicker":"Sweden · Keywords","h1":"66 keywords under MOAS 1.0 cost 763,275 SEK;","h2":"half of it sits in Silver.",
 "headers":["Keyword Group","Spend May To Oct","MOAS","What We Would Do","Our View"],"widths":WK,"aligns":AK,
 "rows":[
  {"name":"Silver price and pawn terms","sub":"silverpris, pantbank, silverskrot","cells":["336,592 SEK","0.77","Lower the bid, pause the worst two"],"decision":"Clean up","tone":"bad"},
  {"name":"guld pris","sub":"Guldpris I KW","cells":["55,966 SEK","0.70","Lower its bid"],"decision":"Clean up","tone":"bad"},
  {"name":"156 keywords, no won case","sub":"54 leads, none won","cells":["125,587 SEK","0.00","Pause those over 4,000 SEK"],"decision":"Clean up","tone":"bad"},
  {"name":"sälja guld bästa pris","sub":"Guldpris","cells":["112,936 SEK","3.02","Add exact variants"],"decision":"Grow","tone":"good"},
  {"name":"skicka in guld, byta in guld","sub":"Guld Sälja","cells":["150,059 SEK","2.51","Add as exact keywords"],"decision":"Grow","tone":"good"}],
 "artinya":"the 66 keywords returned 490,733 SEK margin.",
 "langkah":"the clean-up list is ready for Robert's yes."})
# ---------------- Norway
S.append({"type":"results","kicker":"Norway · Non-Brand Result","h1":"Norway spent 34% less for 24% fewer leads;","h2":"most of it came from Performance Max.",
 "tiles":[{"label":"CRM Leads","value":"63","tone":"bad"},{"label":"Cost Per CRM Lead","value":"1,380 NOK","tone":"good"},{"label":"Spend","value":"86,941 NOK","tone":"accent"}],
 "table":{"periods":["Week 46","Week 47","Week 48"],"rows":[
  {"metric":"Spend (NOK)","values":["131,644","131,338","86,941"],"meaning":"Down 34%","tone":"neutral"},
  {"metric":"CRM leads","values":["89","83","63"],"meaning":"Down 24%","tone":"bad"},
  {"metric":"Cost per lead (NOK)","values":["1,479","1,582","1,380"],"meaning":"Down 13%","tone":"good"},
  {"metric":"Brand CRM leads","values":["39","38","31"],"meaning":"Down 18%","tone":"bad"},
  {"metric":"Gold (NOK per g)","values":["1,225","1,176","1,125"],"meaning":"Down 4.3%","tone":"bad"}]},
 "insight":{"chip":"Mixed","tone":"info","apa":"The spend that left had the lowest MOAS.",
  "kenapa":"Performance Max fell from 34,215 to 6,930 NOK. Google limits it by policy.",
  "langkah":"Keep search bids. Clean and extend the keywords."}})
S.append({"type":"why","kicker":"Norway · Why Leads Fell","h1":"Search held its leads; the drop came from","h2":"Performance Max and Demand Gen.",
 "problem":"Leads fell from 83 to 63",
 "rows":[
  {"cause":"Performance Max limited by policy","evidence":"Spend 34,215 to 6,930 NOK. Leads 29 to 14.","status":"Likely","next":"Capped at 2,400 NOK; assets on Robert's yes"},
  {"cause":"We halved Demand Gen","evidence":"Leads 11 to 5, at 3,729 NOK each.","status":"Proven","next":"Hold at 2,500 NOK a day; read 8 Dec"},
  {"cause":"Fewer people sell when gold falls","evidence":"Gold down 4.3%. Brand leads down 18%.","status":"Likely","next":"Grow search: bid up 15% on 16 Dec"}],
 "conclusion":"search held: Sälja 28 to 27 leads, Sälja I KW 10 to 10."})
S.append({"type":"campaign","kicker":"Norway · Per Campaign","h1":"Search held its leads on less spend;","h2":"Demand Gen cost 3,729 NOK per lead.",
 "headers":HC,"widths":WC,
 "rows":[
  {"name":"Sälja","sub":"On 58% of its searches","cells":["36,052","28 to 27","1,335 (−13%)","2.89"],"decision":"Room to scale","tone":"good"},
  {"name":"Sälja I KW","sub":"On 99% of its searches","cells":["10,256","10 to 10","1,026 (−22%)","4.57"],"decision":"Keywords added","tone":"good"},
  {"name":"Guldpris","sub":"Bid target up 25 Nov","cells":["13,550","15 to 9","1,506 (+37%)","2.74"],"decision":"Watch","tone":"muted"},
  {"name":"Performance Max","sub":"Limited by policy","cells":["6,930","29 to 14","495 (−58%)","0.90"],"decision":"Capped 2 Dec","tone":"good"},
  {"name":"Demand Gen","sub":"Budget halved 24 Nov","cells":["18,647","11 to 5","3,729 (+77%)","1.50"],"decision":"Lower again","tone":"bad"},
  {"name":"Brand","sub":"Top spot on 71% of searches","cells":["11,651","38 to 31","376 (+8%)","12.06"],"decision":"Test CPC cap","tone":"muted"}],
 "artinya":"spend and cost per CRM lead (CPL) are in NOK.",
 "langkah":"Sälja is the first campaign for a step up."})
S.append({"type":"campaign","kicker":"Norway, Finland, Germany · Keywords","h1":"Norway runs on three strong keywords;","h2":"Finland and Germany on weak ones.",
 "headers":["Keyword Group","Spend To 1 Nov","MOAS","What We Would Do","Our View"],"widths":WK,"aligns":AK,
 "rows":[
  {"name":"NO: salg av gull, selge gull","sub":"66% of Norway's keyword spend","cells":["802,962 NOK","3.30","Add exact variants"],"decision":"Grow","tone":"good"},
  {"name":"NO: five weak terms","sub":"selg gull, gullpriser, pris gull","cells":["51,150 NOK","0.21","Two paused; three to follow"],"decision":"Started","tone":"good"},
  {"name":"FI: kultaa netistä","sub":"51% of Finland's keyword spend","cells":["8,687 EUR","0.79","Lower its bid"],"decision":"Clean up","tone":"bad"},
  {"name":"DE: goldpreis","sub":"Price lookups","cells":["11,398 EUR","0.23","Paused on 2 December"],"decision":"Done","tone":"good"},
  {"name":"DE: goldverkauf","sub":"54 leads, 4 won","cells":["9,134 EUR","0.07","Pause next"],"decision":"Robert's view","tone":INFO}],
 "artinya":"keywords tied to cases by Google's click record, 27 July to 1 November.",
 "langkah":"we would like Robert's view before pausing goldverkauf."})
# ---------------- Finland and Germany
S.append({"type":"campaign","kicker":"Finland And Germany · Per Campaign","h1":"Finland Performance Max fell to 1 lead;","h2":"Germany generic costs 129 EUR a lead.",
 "headers":HC,"widths":WC,
 "rows":[
  {"name":"FI Sälja Guld","sub":"Margin per won case 205 EUR","cells":["1,087","8 to 8","136 (−33%)","0.81"],"decision":"Lower bids","tone":"bad"},
  {"name":"FI Performance Max","sub":"Bid target cut 25 Nov","cells":["641","9 to 1","641","0.31"],"decision":"Paused 2 Dec","tone":"good"},
  {"name":"FI Brand","sub":"Few cases","cells":["90","3 to 0","n/a","2.14"],"decision":"Keep","tone":"muted"},
  {"name":"DE Generic Prio","sub":"Buy-intent negatives 26 Nov","cells":["1,553","13 to 12","129 (−17%)","0.24"],"decision":"Read 10 Dec","tone":"muted"},
  {"name":"DE Brand","sub":"","cells":["521","15 to 12","43 (+8%)","5.78"],"decision":"Keep","tone":"good"}],
 "artinya":"spend and CPL are in EUR. Our earlier 65 EUR for Germany counted Brand leads as generic.",
 "langkah":"Germany gets its read on 10 December."})
S.append({"type":"why","kicker":"Finland And Germany · Why MOAS Is Below 1.0","h1":"The margin per case is too small for the","h2":"cost per lead in both markets.",
 "problem":"Finland 0.70, Germany 0.36",
 "rows":[
  {"cause":"Small margin per won case","evidence":"Finland 205 EUR, Germany 385 EUR. Sweden 5,472 SEK.","status":"Proven","next":"Bid targets down 20%: FI 7 Dec, DE 16 Dec"},
  {"cause":"Few leads are won in Germany","evidence":"Generic Prio: 199 leads, 20 won.","status":"Proven","next":"Seller ad groups from 7 Dec (P11)"},
  {"cause":"Spend sat on the wrong intent","evidence":"Buy and price terms took 83% of German spend.","status":"Proven","next":"Done: buy terms 26 Nov, price terms 2 Dec"}],
 "conclusion":"both markets need cheaper leads from sell-intent keywords before they can grow."})
# ---------------- context
S.append({"type":"campaign","kicker":"Other Accounts · Last 30 Days","h1":"Five accounts spend; three do not.","h2":"The UK runs at 10 GBP a day until tracking works.",
 "headers":["Account","Spend 30 Days","Conversions","Status","Our View"],"widths":[3.2,1.7,1.4,3.1,1.69],"aligns":["l","r","r","l","l"],
 "rows":[
  {"name":"United Kingdom · Goldletter","sub":"Generic and Brand, 5 GBP a day each","cells":["1,497 GBP","18","Lead tracking broken since 26 October"],"decision":"Hold","tone":"muted"},
  {"name":"Netherlands · Goudbrief","sub":"","cells":["0 EUR","0","No campaign running"],"decision":"Not active","tone":"muted"},
  {"name":"Finland · Kultainfo","sub":"","cells":["0 EUR","0","No campaign running"],"decision":"Not active","tone":"muted"},
  {"name":"Holding","sub":"","cells":["0 SEK","0","No campaign running"],"decision":"Not active","tone":"muted"}],
 "artinya":"read in the manager account for 2 November to 1 December.",
 "langkah":"UK Brand spent 277 GBP for 62 clicks and no conversion; we judge it once tracking works."})
S.append({"type":"campaign","kicker":"Impression Share · November","h1":"The best campaigns are already at 95% to 99%;","h2":"the room is in broad sell and price terms.",
 "headers":["Campaign Type","Sweden","Norway","What It Means","Our View"],"widths":[2.6,1.7,1.5,3.6,1.69],"aligns":["l","r","r","l","l"],
 "rows":[
  {"name":"Brand","sub":"","cells":["95%","98%","We show on nearly every brand search"],"decision":"Maxed","tone":"muted"},
  {"name":"Exact sell","sub":"Sälja KW Exact, Sälja I KW","cells":["95%","99%","More volume needs new keywords"],"decision":"Add keywords","tone":"good"},
  {"name":"Broad sell","sub":"Guld Sälja, Sälja","cells":["44%","58%","Room, but half the spend has no conversion"],"decision":"Clean first","tone":INFO},
  {"name":"Price","sub":"Guldpris","cells":["61%","79%","Room at MOAS 1.97 and 2.74"],"decision":"Selective","tone":INFO},
  {"name":"Competitor","sub":"Konkurrenter","cells":["39%","None","MOAS 1.79: do not buy more"],"decision":"Hold","tone":"muted"},
  {"name":"Silver","sub":"","cells":["44%","None","MOAS 1.22: do not buy more"],"decision":"Hold","tone":"muted"}],
 "artinya":"share of eligible searches we showed on. Finland 24% for the account; Germany not read yet.",
 "langkah":"the next two slides compare week 47 with week 48."})
S.append({"type":"campaign","kicker":"Impression Share · Week 47 To 48","h1":"We showed on slightly fewer searches","h2":"in all three markets last week.",
 "headers":["Market","Our Share","Change","Top Spot","What It Means","Our View"],"widths":[2.2,1.8,1.3,1.8,2.4,1.59],"aligns":["l","r","r","r","l","l"],
 "rows":[
  {"name":"Sweden","sub":"All search campaigns","cells":["46.6% to 44.5%","−2.2 points","33% to 31%","AI Max off removed broad reach"],"decision":"Expected","tone":"muted"},
  {"name":"Norway","sub":"All search campaigns","cells":["50.7% to 49.7%","−1.0 point","56% to 52%","Steady; tavex.no is pushing"],"decision":"Watch","tone":INFO},
  {"name":"Finland","sub":"All search campaigns","cells":["26.7% to 25.9%","−0.7 points","10% to 14%","Fourth by share in the market"],"decision":"Small","tone":"muted"},
  {"name":"Germany","sub":"","cells":["No data","n/a","n/a","Google shows no auction data"],"decision":"Not read","tone":"muted"}],
 "artinya":"share of eligible searches we showed on; top spot is the share of our ads in first position.",
 "langkah":"we track both weekly in the dashboard from now on."})
S.append({"type":"campaign","kicker":"Impression Share · Per Campaign","h1":"Six campaigns moved enough to act on;","h2":"Finland Brand lost the most.",
 "headers":["Campaign","Market","Week 47 To 48","Lost To Rank","What We See","Our View"],"widths":[2.4,1.0,1.8,1.3,2.9,1.69],"aligns":["l","l","r","r","l","l"],
 "rows":[
  {"name":"Brand","sub":"","cells":["Finland","84.6% to 75.9%","24%","Rivals bid on our name"],"decision":"Check","tone":"bad"},
  {"name":"Sälja KW Exact","sub":"Share steady at 95%","cells":["Sweden","Top spot 57% to 44%","5%","Rivals took the first spot"],"decision":"Watch","tone":INFO},
  {"name":"Konkurrenter","sub":"Spend up 27%","cells":["Sweden","42.9% to 40.2%","60%","Paying more for less reach"],"decision":"Test AI Max off","tone":"bad"},
  {"name":"Sälja","sub":"MOAS 2.89","cells":["Norway","59.2% to 56.8%","43%","Room at a good MOAS"],"decision":"Bid up 9 Dec","tone":"good"},
  {"name":"Generic Prio","sub":"Bid target 123 EUR","cells":["Germany","Under 10%","Over 90%","Too low to win most auctions"],"decision":"Robert's view","tone":INFO},
  {"name":"Generic","sub":"5 GBP a day","cells":["UK","Under 10%","62%","Also loses 36% to budget"],"decision":"Hold","tone":"muted"}],
 "artinya":"lost to rank means bid or ad quality, not budget. Only the UK loses share to budget.",
 "langkah":"every search campaign, both weeks, is in the dashboard's Impression Share tab."})
S.append({"type":"campaign","kicker":"Competitors · Week 47 To 48","h1":"Tavex is rising in Sweden and Norway;","h2":"nettikulta passed us in Finland.",
 "headers":["Competitor","Market","Their Share","Change","What We See","Our View"],"widths":[2.4,1.2,1.9,1.3,2.7,1.59],"aligns":["l","l","r","r","l","l"],
 "rows":[
  {"name":"tavex.se","sub":"","cells":["Sweden","Under 10% to 11.9%","Up","Overlap with us doubled to 13%"],"decision":"Rising","tone":"bad"},
  {"name":"tavex.no","sub":"","cells":["Norway","24.9% to 27.5%","+2.7 points","Top spot on 34% of its searches"],"decision":"Rising","tone":"bad"},
  {"name":"nettikulta.fi","sub":"","cells":["Finland","20.2% to 26.3%","+6.1 points","Now ahead of us"],"decision":"Rising","tone":"bad"},
  {"name":"diamantbrev.se","sub":"Our largest rival in Sweden","cells":["Sweden","17.4% to 17.2%","−0.2 points","Steady"],"decision":"Steady","tone":"muted"},
  {"name":"gullbanken.no","sub":"Our largest rival in Norway","cells":["Norway","32.4% to 30.3%","−2.1 points","Still on 47% of our searches"],"decision":"Falling","tone":"good"},
  {"name":"kultakiertue.fi","sub":"Largest in Finland","cells":["Finland","38.3% to 33.1%","−5.1 points","Top spot on 67% of its searches"],"decision":"Falling","tone":"good"}],
 "artinya":"two trading sites, plus500.com and cmcmarkets.com, also appeared on Norwegian price searches.",
 "langkah":"watch Tavex weekly; it bids for the top spot in both markets."})
S.append({"type":"chart","kicker":"Pattern · Same Week In Earlier Months","h1":"This week grew in four of seven months,","h2":"so a late-month dip is not the rule.",
 "chart":{"title":"Sweden Non-Brand Leads In The Week With The 25th, As % Of The Week Before","categories":["May","Jun","Jul","Aug","Sep","Oct","Nov"],"values":[97,143,103,121,104,80,89],"format":"0\"%\"","skip":1},
 "artinya":"May was flat at 97%; only October and November fell clearly, and gold fell in both.",
 "catatan":"Norway also grew in four of seven months."})
S.append({"type":"chart","kicker":"Gold Price · Last 13 Weeks","h1":"Gold fell 4.4% last week and 8% in two weeks;","h2":"it is up 2.9% so far this week.",
 "chart":{"title":"How Far Gold Is Below Its Week 39 High Of 1,368 SEK Per Gram · Weeks 36 To 48","categories":weeks,"values":[round((1-x/max(g))*100,1) for x in g],"format":"0\"%\"","skip":1},
 "artinya":"week 48 averaged 1,178 SEK per gram, against 1,233 the week before.",
 "catatan":"gold also fell in late October, the other month where leads dropped."})
S.append({"type":"results","kicker":"MOAS · Non-Brand, Closed Weeks","h1":"MOAS can be read to week 44 only:","h2":"Sweden 1.34, Norway 2.45, target 2.0.",
 "tiles":[{"label":"Sweden, Week 44","value":"1.34","tone":"bad"},{"label":"Norway, Week 44","value":"2.45","tone":"good"},{"label":"Week 48 Closes","value":"29 Dec","tone":"accent"}],
 "table":{"periods":["Week 42","Week 43","Week 44"],"rows":[
  {"metric":"Sweden MOAS","values":["1.30","1.17","1.34"],"meaning":"Below 2.0","tone":"bad"},
  {"metric":"Norway MOAS","values":["2.03","2.51","2.45"],"meaning":"At target","tone":"good"},
  {"metric":"Finland MOAS","values":["0.41","0.63","0.09"],"meaning":"Below 1.0","tone":"bad"},
  {"metric":"Germany MOAS","values":["0.14","0.06","0.17"],"meaning":"Below 1.0","tone":"bad"}]},
 "insight":{"chip":"Needs work","tone":"bad","apa":"Weeks 45 to 48 cannot be judged on margin yet.",
  "kenapa":"A case counts when it is won within 30 days of the lead.",
  "langkah":"Read week 45 on 8 December."}})
S.append({"type":"campaign","kicker":"MOAS Detail · What Would Make It Sharper","h1":"The Guldbrev MOAS file is deep for Sweden; four gaps limit","h2":"the other markets, and we can help close them.",
 "headers":["Gap In The File","Where","What It Costs Us","What We Can Do","Owner"],"widths":[2.9,1.1,3.0,2.7,1.39],"aligns":LL,
 "rows":[
  {"name":"Leads with no campaign","sub":"Google click, campaign unknown","cells":["DE 64%, NO 14%","Campaign MOAS is only a floor","Tag every link with campaign ID"],"decision":"elkiya","tone":"good"},
  {"name":"Campaign matched by link name","sub":"Copies keep the parent's name","cells":["NO, FI, DE","Leads land on the wrong campaign","Use IDs, not names, in the link"],"decision":"elkiya","tone":"good"},
  {"name":"No ad group or keyword","sub":"Performance Max, Demand Gen","cells":["NO, FI, DE","We cannot see what works inside","Tag asset group where Google allows"],"decision":"elkiya","tone":"good"},
  {"name":"No device, age or match type","sub":"","cells":["All four","Older sellers are worth more; unseen","Pass device and match type in the link"],"decision":"Both","tone":INFO},
  {"name":"Four open weeks","sub":"30-day cohorts","cells":["All four","Changes are judged a month late","A 14-day early read of the same file"],"decision":"Guldbrev","tone":"muted"}],
 "artinya":"we have not read the current link templates yet; that is the first step.",
 "langkah":"with Robert's yes we set one tracking template in all four accounts."})
S.append({"type":"campaign","kicker":"All Markets · Budget Check","h1":"Budgets allow three to five times our spend,","h2":"so bid targets do the limiting.",
 "headers":["Campaigns","Budget A Day","Spend A Day","What It Means","Our View"],"widths":[3.2,1.6,1.6,3.0,1.69],"aligns":["l","r","r","l","l"],
 "rows":[
  {"name":"Sweden: six search campaigns","sub":"","cells":["96,000 SEK","35,047 SEK","A spike day could cost 2.7 times normal"],"decision":"Tighten","tone":INFO},
  {"name":"Sweden: Silver","sub":"The only one near its budget","cells":["5,000 SEK","4,280 SEK","MOAS 1.22: do not raise it"],"decision":"Hold","tone":"muted"},
  {"name":"Norway: five campaigns","sub":"After the cap of 2 December","cells":["56,900 NOK","12,205 NOK","A spike day could cost 4.7 times normal"],"decision":"Tighten","tone":INFO},
  {"name":"Norway: Demand Gen","sub":"Spends its full budget","cells":["2,500 NOK","2,664 NOK","The budget is its only brake"],"decision":"Lower again","tone":"bad"},
  {"name":"Germany: Generic Prio","sub":"","cells":["1,019 EUR","222 EUR","Budget five times the spend"],"decision":"Tighten","tone":INFO}],
 "artinya":"spend a day is week 48 divided by seven.",
 "langkah":"budgets at 1.3 times spend, on Robert's yes."})
# ---------------- actions
S.append({"type":"campaign","kicker":"Last Week · What We Changed","h1":"Six changes in week 48, all logged;","h2":"each gets its read on 7 to 10 December.",
 "headers":["Change","Date","Market","Week 48 Read","Status"],"widths":[4.2,1.3,1.3,2.6,1.69],"aligns":LL,
 "rows":[
  {"name":"AI Max off in five campaigns","sub":"Sälja, Silver, Panta, Tandguld, Guldpris I KW","cells":["24–25 Nov","Sweden","Sälja CPL down 12%"],"decision":"Working","tone":"good"},
  {"name":"Guldpris AI Max test ended","sub":"33,218 to 5,115 SEK a week","cells":["23 Nov","Sweden","CPL down 22%"],"decision":"Working","tone":"good"},
  {"name":"Bid targets up one step","sub":"Sälja and Guldpris, 850 to 950 NOK","cells":["25 Nov","Norway","Sälja CPL down 13%"],"decision":"Working","tone":"good"},
  {"name":"Buy-intent negatives","sub":"kaufen, einkaufen, bestellen","cells":["26 Nov","Germany","129 EUR per lead"],"decision":"Read 10 Dec","tone":"muted"},
  {"name":"Demand Gen budget halved","sub":"5,000 to 2,500 NOK a day","cells":["24 Nov","Norway","5 leads"],"decision":"Not enough","tone":"bad"},
  {"name":"Performance Max bid target","sub":"91.53 to 74 EUR","cells":["25 Nov","Finland","1 lead for 641 EUR"],"decision":"Now paused","tone":"muted"}],
 "artinya":"each change has one week of data so far.",
 "langkah":"the changes of 2 December are on the next slide."})
S.append({"type":"campaign","kicker":"This Week · Done On 2 December","h1":"Five things are done in four markets;","h2":"two are Robert's proposals, three are ours.",
 "headers":["Change","Market","What It Does","Why","Source"],"widths":[3.0,1.1,3.1,2.2,1.69],"aligns":LL,
 "rows":[
  {"name":"Performance Max capped","sub":"9,500 to 2,400 NOK a day","cells":["Norway","Spend cannot return to 34,000 NOK a week","MOAS 0.90"],"decision":"Robert's proposal 3","tone":"good"},
  {"name":"Performance Max paused","sub":"","cells":["Finland","About 640 EUR a week not spent","MOAS 0.31"],"decision":"Robert's proposal 5","tone":"good"},
  {"name":"9 negative keywords","sub":"Buyers and other firms' names","cells":["SE, NO","About 4,000 SEK and 4,900 NOK a month","No conversion in 30 days"],"decision":"Ours","tone":INFO},
  {"name":"13 new exact keywords","sub":"Terms that already convert","cells":["SE, NO","More searches for the best campaigns","They are at 95% and 99%"],"decision":"Ours","tone":INFO},
  {"name":"4 keywords paused","sub":"Two in Norway, two in Germany","cells":["NO, DE","About 5,250 NOK and 660 EUR a month","MOAS 0.03 to 0.56"],"decision":"Ours","tone":INFO}],
 "artinya":"each can be undone in a minute. The last three go beyond Robert's email.",
 "langkah":"Robert can ask us to reverse any of them."})
S.append({"type":"campaign","kicker":"Next Steps · Inside Guldbrev's Mandate","h1":"Six steps follow, all inside Guldbrev's mandate;","h2":"three now and three from 7 December.",
 "headers":["Step","Market","Expected","Covered By","When"],"widths":[3.4,1.1,3.0,2.2,1.39],"aligns":LL,
 "rows":[
  {"name":"Sälja Guld bid target down 20%","sub":"105 to 84 EUR; MOAS 0.81","cells":["Finland","Spend down 15 to 25%","Down 20% under 1.0"],"decision":"On Robert's yes","tone":INFO},
  {"name":"New ads beside the old ones","sub":"","cells":["All four","More clicks per impression","New ads"],"decision":"On Robert's yes","tone":INFO},
  {"name":"Exact sell-intent test","sub":"30 EUR a day for 30 days","cells":["Finland","Shows if exact reaches MOAS 1.0","Market test"],"decision":"On Robert's yes","tone":INFO},
  {"name":"Three 50/50 tests","sub":"Guldpris, Konkurrenter 7 Dec; Silver 16 Dec","cells":["Sweden","Test half about 10% cheaper per lead","50/50 tests"],"decision":"7 and 16 Dec","tone":"muted"},
  {"name":"Sälja and Guldpris bid up 15%","sub":"950 to 1,092 NOK; MOAS 2.89, 2.74","cells":["Norway","About 4 more leads a week","Up 15% at 2.0 or more"],"decision":"16 Dec","tone":"muted"},
  {"name":"Generic bid down 20%, seller test","sub":"123 to 98 EUR; MOAS 0.24","cells":["Germany","CPL from 129 toward 105 EUR","Down 20%; P11"],"decision":"16 Dec","tone":"muted"}],
 "artinya":"each date is 14 days after the last change in that campaign, 2 December included.",
 "langkah":"expected effects are our estimates."})
S.append({"type":"campaign","kicker":"Robert's Proposals · Where We See It Differently","h1":"We agree with the direction on all eight;","h2":"on five points we would do it differently.",
 "headers":["Robert's Proposal","Market","What We Would Do","Why","Our View"],"widths":[2.9,1.1,3.2,2.5,1.39],"aligns":LL,
 "rows":[
  {"name":"One bid target of about 700","sub":"Proposal 2","cells":["Sweden","A target per campaign","Margin per case differs threefold"],"decision":"Adjust","tone":INFO},
  {"name":"Silver: less budget","sub":"Proposal 2","cells":["Sweden","Clean five keywords instead","They run at 0.77; one at 4.49"],"decision":"Adjust","tone":INFO},
  {"name":"Norway search untouched","sub":"Proposal 3","cells":["Norway","Keep bids, work on keywords","55% of Sälja spend had no conversion"],"decision":"Differ","tone":"bad"},
  {"name":"Brand max CPC cap","sub":"Proposal 3","cells":["Norway","A 50/50 test first","Brand has our highest margin"],"decision":"Adjust","tone":INFO},
  {"name":"Exclude existing customers","sub":"Proposal 7","cells":["All four","Observe two weeks first","Their share is not known yet"],"decision":"Adjust","tone":INFO}],
 "artinya":"targets for MOAS 2.0: Konkurrenter 806, Guldpris 935, Silver 459 SEK per Google conversion.",
 "langkah":"Robert can mark any point of disagreement."})
S.append({"type":"campaign","kicker":"Beyond Robert's Proposals · Robert's Opinion","h1":"Six ideas that are not in Robert's email;","h2":"we would like Robert's opinion on each.",
 "headers":["Idea","Market","What The Data Shows","What We Would Do","Status"],"widths":[2.9,1.1,3.3,2.4,1.39],"aligns":LL,
 "rows":[
  {"name":"Steer keywords on MOAS","sub":"Weekly, from the MOAS file","cells":["All four","66 keywords under 1.0: 763,275 SEK","Pause weak, grow strong"],"decision":"Robert's view","tone":INFO},
  {"name":"AI Max off in Konkurrenter","sub":"","cells":["Sweden","45,577 SEK in 30 days","50/50 test from 7 Dec"],"decision":"Robert's view","tone":INFO},
  {"name":"Broad to phrase in Sälja","sub":"","cells":["SE, NO","Over half the spend, no conversion","50/50 test"],"decision":"Robert's view","tone":INFO},
  {"name":"Competitor campaign","sub":"","cells":["Norway","gullbanken: 7 conversions","Build paused, start small"],"decision":"Robert's view","tone":INFO},
  {"name":"Seller ad groups","sub":"Inside test P11","cells":["Germany","About seven keywords in all","Add three ad groups"],"decision":"Robert's view","tone":INFO},
  {"name":"Performance Max policy limit","sub":"","cells":["Norway","It explains the 80% fall","Fix assets, or leave it?"],"decision":"Robert's view","tone":INFO}],
 "artinya":"conversions are Google's count for 2 November to 1 December.",
 "langkah":"a yes, no or later per line is enough."})
S.append({"type":"decisions","kicker":"Decisions Needed","h1":"Three decisions we need from Guldbrev:","h2":"the next steps, our ideas, the data.",
 "cards":[
  {"title":"Can The Next Steps Start?","do":"Three steps now and three from 7 December, all inside Guldbrev's mandate.","watch":"Cost per CRM lead per campaign, weekly.","by":"Fri 4 Dec"},
  {"title":"What Is Robert's View On Our Ideas?","do":"A yes, no or later per idea, and any point of disagreement.","watch":"MOAS when each week closes.","by":"Fri 4 Dec"},
  {"title":"Who Sends The Won-Case Data?","do":"Click ID, won date and margin per case, each day.","watch":"Share of won cases with a click ID.","by":"Fri 11 Dec"}],
 "note":"Since 1 December: two of Robert's proposals applied, plus 9 negatives, 13 keywords and 4 pauses. All can be undone."})

# ---- impression share: by market, then per market (competitors + campaign type)
drop={"Impression Share · November","Impression Share · Week 47 To 48","Impression Share · Per Campaign","Competitors · Week 47 To 48"}
pos=[i for i,d in enumerate(S) if d.get("kicker") in drop][0]
S=[d for d in S if d.get("kicker") not in drop]
def ch(a,b,ours=True):
    if a is None or b is None: return ("n/a","muted")
    d=b-a; t=("good" if d>0 else "bad") if ours else ("bad" if d>0 else "good")
    if abs(d)<0.5: t="muted"
    return (f"{d:+.1f} points".replace("+1.0 points","+1.0 point").replace("-1.0 points","−1.0 point").replace("-","−"),t)
def pct(v): return "Under 10%" if v is not None and v<10 else ("n/a" if v is None else f"{v:.1f}%")
def rows_types(L):
    out=[]
    for name,sub,a,b in L:
        c,t=ch(a,b)
        if a is not None and b is not None and a<10 and b<10: c,t=("No change","muted")
        out.append({"cells":[name,pct(a),pct(b),c],"sub":sub,"tone":t})
    return out
def rows_comp(L):
    out=[]
    for name,a,b in L:
        c,t=ch(a,b,ours=False)
        if a is not None and a<10 and b>=10: c,t=("Now above 10%","bad")
        if b is not None and b<10 and a>=10: c,t=("Now under 10%","good")
        out.append({"cells":[name,pct(a),pct(b),c],"tone":t})
    return out
TT={"headers":["Campaign Type","Week 47","Week 48","Change"],"aligns":["l","r","r","r"]}
CT={"headers":["Competitor","Week 47","Week 48","Change"],"aligns":["l","r","r","r"]}
NEW=[]
NEW.append({"type":"campaign","kicker":"Impression Share · By Market","h1":"We show on about half the searches in Sweden and Norway;","h2":"in Finland on a quarter, behind three rivals.",
 "headers":["Market","Week 47","Week 48","Change","Top Spot, Week 48","Biggest Rival"],"widths":[2.4,1.4,1.4,1.6,1.9,2.39],"aligns":["l","r","r","r","r","l"],
 "rows":[
  {"name":"Sweden","sub":"All search campaigns","cells":["46.6%","44.5%","−2.2 points","30.9%"],"decision":"diamantbrev.se 17%","tone":"muted"},
  {"name":"Norway","sub":"All search campaigns","cells":["50.7%","49.7%","−1.0 point","51.8%"],"decision":"gullbanken.no 30%","tone":"muted"},
  {"name":"Finland","sub":"All search campaigns","cells":["26.7%","25.9%","−0.7 points","13.5%"],"decision":"kultakiertue.fi 33%","tone":"bad"},
  {"name":"Germany","sub":"No auction data from Google","cells":["n/a","n/a","n/a","n/a"],"decision":"Brand 97%, generic <10%","tone":"muted"},
  {"name":"United Kingdom","sub":"No auction data from Google","cells":["n/a","n/a","n/a","n/a"],"decision":"Brand 64%, generic <10%","tone":"muted"}],
 "artinya":"impression share is the share of searches we could show on where our ad appeared. Top spot is first position.",
 "langkah":"the next slides break each market down by competitor and by campaign type."})
NEW.append({"type":"region","kicker":"Impression Share · Sweden","h1":"Sweden: we showed on 44.5% of searches;","h2":"Tavex is rising, and Konkurrenter lost the most.",
 "tiles":[{"label":"Our Share, Week 48","value":"44.5%","sub":"46.6% in week 47","tone":"bad"},{"label":"Top Spot, Week 48","value":"30.9%","sub":"33.2% in week 47","tone":"bad"},{"label":"Biggest Rival","value":"diamantbrev.se","sub":"17.2% of searches, steady","tone":"ink"}],
 "left":dict(CT,title="Competitors",rows=rows_comp([("diamantbrev.se",17.4,17.2),("guldturne.se",16.0,15.6),("pantit.se",13.9,12.7),("tavex.se",9,11.9),("webbguld.se",11.0,9)])),
 "right":dict(TT,title="Our Share By Campaign Type",rows=rows_types([("Brand","Brand Core",96.5,94.0),("Exact sell","Sälja KW Exact",94.2,95.0),("Broad sell","Guld Sälja",44.8,45.3),("Price","Guldpris",57.1,57.5),("Competitor","Konkurrenter",42.9,40.2),("Silver","",45.3,47.2),("Performance Max","No search share",None,None)])),
 "artinya":"Konkurrenter loses 60% of its auctions to rank. Tavex's overlap with us doubled from 6% to 13%.",
 "langkah":"test AI Max off in Konkurrenter from 7 December; watch Tavex weekly."})
NEW.append({"type":"region","kicker":"Impression Share · Norway","h1":"Norway: we showed on 49.7% of searches;","h2":"Tavex gained 2.7 points, broad Sälja lost 2.4.",
 "tiles":[{"label":"Our Share, Week 48","value":"49.7%","sub":"50.7% in week 47","tone":"bad"},{"label":"Top Spot, Week 48","value":"51.8%","sub":"55.5% in week 47","tone":"bad"},{"label":"Biggest Rival","value":"gullbanken.no","sub":"30.3% of searches, down 2.1","tone":"ink"}],
 "left":dict(CT,title="Competitors",rows=rows_comp([("gullbanken.no",32.4,30.3),("karasmussen.com",28.3,29.2),("tavex.no",24.9,27.5),("gullborsen.no",24.8,25.1),("gullverdi.no",15.3,16.2),("verdihuset.no",13.0,12.4)])),
 "right":dict(TT,title="Our Share By Campaign Type",rows=rows_types([("Brand","Brand Core",98.1,98.8),("Exact sell","Sälja I KW",99.1,99.2),("Broad sell","Sälja",59.2,56.8),("Price","Guldpris",79.9,78.8),("Jewellery","Guldsmycken + Övriga",57.3,51.1),("PMax, Dem Gen","No search share",None,None)])),
 "artinya":"Brand and exact Sälja are at 99%; the room is in broad Sälja, which loses 43% of auctions to rank at MOAS 2.89.",
 "langkah":"the Sälja bid step of 16 December is aimed at that gap."})
NEW.append({"type":"region","kicker":"Impression Share · Finland","h1":"Finland: we showed on 25.9% of searches;","h2":"Brand lost 8.6 points, nettikulta passed us.",
 "tiles":[{"label":"Our Share, Week 48","value":"25.9%","sub":"26.7% in week 47","tone":"bad"},{"label":"Top Spot, Week 48","value":"13.5%","sub":"10.3% in week 47","tone":"good"},{"label":"Biggest Rival","value":"kultakiertue.fi","sub":"33.1% of searches, down 5.1","tone":"ink"}],
 "left":dict(CT,title="Competitors",rows=rows_comp([("kultakiertue.fi",38.3,33.1),("verkkokulta.fi",35.8,29.9),("nettikulta.fi",20.2,26.3),("kultavertailu.fi",22.1,15.6),("karasmussen.fi",16.1,16.8),("pantti.fi",10.6,12.1)])),
 "right":dict(TT,title="Our Share By Campaign Type",rows=rows_types([("Brand","Kultapiste Brand",84.6,75.9),("Broad sell","Sälja Guld",37.9,36.8),("Price","Guldpris",28.8,32.8),("Performance Max","Paused 2 December",None,None)])),
 "artinya":"a brand campaign usually shows on 95% or more; at 76% rivals are likely bidding on the Kultapiste name.",
 "langkah":"read the brand search terms and auction this week."})
NEW.append({"type":"region","kicker":"Impression Share · Germany And UK","h1":"Germany and the UK: Brand holds,","h2":"but generic barely shows in either.",
 "left":dict(TT,title="Germany · Our Share By Campaign Type",rows=rows_types([("Brand","Goldbrief Brand",97.8,96.8),("Generic","Generic Prio, bid target 123 EUR",9,9),("Performance Max","Paused",None,None)])),
 "right":dict(TT,title="United Kingdom · Our Share By Campaign Type",rows=rows_types([("Brand","Goldletter Brand, 5 GBP a day",68.3,63.6),("Generic","Goldletter Generic, 5 GBP a day",9,9)])),
 "artinya":"Germany's generic campaign loses over 90% of auctions to rank; the UK's loses 62% to rank and 36% to budget.",
 "langkah":"Germany needs a decision on its bid target; the UK waits for working tracking."})
S=S[:pos]+NEW+S[pos:]
# ---- December plan, NL and Kultainfo
for d in S:
    if d.get("kicker")=="Other Accounts · Last 30 Days":
        for r in d["rows"]:
            if r["name"].startswith("Netherlands"): r["cells"][2]="Paused by the previous agency, 25 Jun"; r["decision"]="Restart test"; r["tone"]=INFO
            if r["name"].startswith("Finland · Kultainfo"): r["cells"][2]="Paused by the previous agency, 22 Jan"; r["decision"]="Check first"; r["tone"]=INFO
        d["h1"]="Five accounts spend; three do not."; d["h2"]="The previous agency paused the Netherlands and Kultainfo."
DEC=[]
DEC.append({"type":"campaign","kicker":"December · Direction By Market","h1":"In December we grow Norway, clean Sweden,","h2":"shrink Finland and Germany, and test the Netherlands.",
 "headers":["Market","Where It Stands","December Direction","Main Lever","Mode"],"widths":[2.3,2.9,2.6,2.0,1.29],"aligns":LL,
 "rows":[
  {"name":"Norway","sub":"Gullbrev","cells":["Non-brand MOAS 2.45, above 2.0","Grow: more searches and bids","Bid up 15%, exact keywords"],"decision":"Scale","tone":"good"},
  {"name":"Sweden","sub":"Guldbrev","cells":["Non-brand MOAS 1.34, under 2.0","Clean spend, then grow Sälja","Negatives, 50/50 tests"],"decision":"Clean","tone":INFO},
  {"name":"Finland","sub":"Kultapiste","cells":["MOAS 0.70; share 25.9%","Shrink to Brand and exact sell","Bid down 20%, exact test"],"decision":"Shrink","tone":"bad"},
  {"name":"Germany","sub":"Goldbrief","cells":["Generic MOAS 0.24","Shrink generic, test sellers","Bid down 20%, seller groups"],"decision":"Shrink","tone":"bad"},
  {"name":"United Kingdom","sub":"Goldletter","cells":["No lead tracking since 26 Oct","Hold at 10 GBP a day","Tracking fix (Maxwell)"],"decision":"Hold","tone":"muted"},
  {"name":"Netherlands","sub":"Goudbrief","cells":["Paused since 25 Jun; 22.95 EUR a conv.","Restart as a market test","30 EUR a day, 30 days"],"decision":"Test","tone":INFO},
  {"name":"Finland","sub":"Kultainfo","cells":["Paused since 22 Jan; 7.76 EUR a conv.","Find what a conversion was","Conversion check"],"decision":"Check","tone":"muted"}],
 "artinya":"MOAS is from the Guldbrev MOAS file of 1 December.",
 "langkah":"no bid target changes from 21 December to 1 January (Robert's proposal 8)."})
DEC.append({"type":"campaign","kicker":"December · Clean And Scale","h1":"Seven steps clean waste and grow what pays;","h2":"each waits 14 days after the last change.",
 "headers":["Action","Market","Expected","Covered By","When"],"widths":[3.4,1.1,3.0,2.2,1.39],"aligns":LL,
 "rows":[
  {"name":"Negatives every Thursday","sub":"Under 5% of spend; each campaign every 14 days","cells":["SE, NO, FI, DE","About 4% of spend off 0-conversion terms","Negatives (inform)"],"decision":"3, 10, 17 Dec","tone":INFO},
  {"name":"Second batch of exact keywords","sub":"Into the exact campaigns; no bid step there","cells":["SE, NO, FI, DE","More searches for exact campaigns","New keywords"],"decision":"16 Dec","tone":INFO},
  {"name":"Sälja and Guldpris bid up 15%","sub":"MOAS 2.89 and 2.74","cells":["Norway","About 4 more leads a week","Up 15% at 2.0 or more"],"decision":"16 Dec","tone":"good"},
  {"name":"Guld Sälja bid up 15%","sub":"MOAS 2.01; only if the 8 Dec read holds","cells":["Sweden","Up to 10 more leads a week","Up 15% at 2.0 or more"],"decision":"16 Dec","tone":"good"},
  {"name":"Silver: five weak keywords out","sub":"Price and pawn terms at MOAS 0.77","cells":["Sweden","Less spend, same silver leads","Robert's yes"],"decision":"On Robert's yes","tone":"muted"},
  {"name":"Brand share back above 80%","sub":"Fell from 84.6% to 75.9%","cells":["Finland","Fewer brand leads lost to rivals","Robert's yes"],"decision":"On Robert's yes","tone":"muted"},
  {"name":"Bid targets down 20%","sub":"Sälja Guld 105 to 84; Generic 123 to 98 EUR","cells":["FI, DE","Spend down 20% to 30%","Down 20% under 1.0"],"decision":"7 and 16 Dec","tone":INFO}],
 "artinya":"expected effects are our estimates; each step is read at day 14 and day 30.",
 "langkah":"steps marked 'Robert's yes' wait for Robert's reply."})
DEC.append({"type":"campaign","kicker":"December · New Campaigns And Restarts","h1":"Five new builds and two restarts,","h2":"each small, capped and built paused first.",
 "headers":["Build","Market","Seeds From The Data","Covered By","When"],"widths":[3.0,1.2,3.4,2.1,1.39],"aligns":LL,
 "rows":[
  {"name":"Exact sell-intent campaign","sub":"30 EUR a day for 30 days","cells":["Finland","kullan myynti: 3 conv. at 56 EUR","Market test"],"decision":"On Robert's yes","tone":INFO},
  {"name":"Three seller ad groups","sub":"Inside the seller test","cells":["Germany","schmuck verkaufen, goldankauf online","P11, approved"],"decision":"7 Dec","tone":"good"},
  {"name":"Competitor campaign","sub":"Start small","cells":["Norway","gullbanken: 7 conv.; k a rasmussen: 3","Robert's yes"],"decision":"On Robert's yes","tone":"muted"},
  {"name":"City ad groups in Sälja KW Exact","sub":"Stockholm, Umeå, Kalmar, Malmö","cells":["Sweden","sälj guld stockholm: 2 conv. at 260 SEK","New keywords"],"decision":"16 Dec","tone":INFO},
  {"name":"New ads beside the old ones","sub":"One per main ad group","cells":["All four","Ads rated Poor or Average","New ads"],"decision":"On Robert's yes","tone":INFO},
  {"name":"Restart Generic Prio I","sub":"30 EUR a day for 30 days","cells":["Netherlands","163 conv. at 22.85 EUR, Jan to Jun","Market test"],"decision":"On Robert's yes","tone":INFO},
  {"name":"Kultainfo Guldpris","sub":"Check the conversion first","cells":["Finland","244 conv. at 7.76 EUR in January","Robert's yes"],"decision":"After the check","tone":"muted"}],
 "artinya":"conversions are Google's count; the Guldbrev MOAS file has no Netherlands or Kultainfo rows.",
 "langkah":"every build starts paused."})
DEC.append({"type":"campaign","kicker":"Netherlands And Kultainfo · Why They Stopped","h1":"The previous agency paused both accounts;","h2":"we found no note on why, and both had conversions.",
 "headers":["Campaign","Paused","Before The Pause","Cost Per Conv.","Our View"],"widths":[3.3,1.9,2.6,1.7,1.59],"aligns":["l","l","l","r","l"],
 "rows":[
  {"name":"Generic | Prio I 2026","sub":"Netherlands · Maximise conversions","cells":["25 Jun 2026","3,724 EUR, 163 conv.","22.85 EUR"],"decision":"Restart test","tone":INFO},
  {"name":"Brand | Core 2026","sub":"Netherlands · 50 EUR a day","cells":["25 Jun 2026","131 EUR, 5 conv.","26.20 EUR"],"decision":"With Generic","tone":INFO},
  {"name":"Guldpris","sub":"Kultainfo · 110 EUR a day","cells":["22 Jan 2026","1,891 EUR, 244 conv.","7.76 EUR"],"decision":"Check first","tone":"muted"},
  {"name":"Competitors","sub":"Kultainfo · 25 EUR a day","cells":["Not live in 2026","No spend in 2026","n/a"],"decision":"Leave","tone":"muted"}],
 "artinya":"change history shows the previous agency's login pausing each campaign; Netherlands figures are 1 Jan to 25 Jun 2026, Kultainfo 1 to 22 Jan.",
 "langkah":"before a restart we need two answers from Guldbrev: does Guldbrev still buy gold in the Netherlands, and what is Kultainfo for today?"})
pos=[i for i,d in enumerate(S) if d.get("kicker")=="Next Steps · Inside Guldbrev's Mandate"][0]+1
S=S[:pos]+DEC+S[pos:]
for d in S:
    if d.get("type")=="decisions":
        d["cards"][1]["do"]="A yes, no or later per idea, including the Netherlands restart test."
for d in S:
    if d.get("widths"): assert abs(sum(d["widths"])-11.09)<0.02, (d["kicker"],sum(d["widths"]))
json.dump({"slides":S},open("deck_weekly3.json","w"),ensure_ascii=False,indent=1)

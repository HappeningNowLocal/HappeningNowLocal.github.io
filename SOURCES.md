# Happening Now Local: Source List

Checked 2026-11-18. **Reachable** means the page loaded from this box. **Search-only** means I read the page text through the search index and did not load it directly. **Blocked** means 403 or a block page.

## Cross-region (all cities)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| NPS Fee-Free Days | https://www.nps.gov/planyourvisit/fee-free-parks.htm | 2026 NPS free days (Nov 11 Veterans Day; U.S. residents only) | Search-only |
| Recreation.gov fee-free days | https://www.recreation.gov/articles/location-spotlight/visit-your-public-lands-on-these-fee-free-days/1166 | NPS/BLM/USFS/FWS/USACE free days for 2026 | Search-only |
| NPS Events API | https://developer.nps.gov/api/v1/events?parkCode=XXXX&api_key=DEMO_KEY | Ranger programs for every park (lake, zion, brca, cebr, jotr, sagu, cabr, samo, deva, grba…) | Reachable. Park calendar.htm pages are JS-only, so use the API |
| NPS event detail page | https://www.nps.gov/planyourvisit/event-details.htm?id=EVENT_ID | Per-event link used as the source | Built from API ids |

## Henderson, NV
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/nv--henderson/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| City/gov | https://www.cityofhenderson.com/ (events, farmers market, garage sales, Water Street Plaza page) | City events, Water Street District | **Blocked (403) from this box** for some pages; earlier pass used whatever loaded |
| Water Street District | https://www.cityofhenderson.com/government/departments/parks-and-recreation/facilities/other-venues/water-street-plaza/-toggle-all-1287 | Water Street Plaza events | **Blocked** |
| Workarounds that work (Henderson) | Web search snippets of cityofhenderson.com event pages (e.g. /residents/special-interest/winterfest, /f1-watch-party/, /indigenous-american-heritage-celebration); FOX5 (fox5vegas.com) Henderson stories; create.vegas; Eventeny (eventeny.com, City of Henderson host); Vegas Events and More (vegaseventsandmore.ourhoasite.com, Shop Small Henderson); Discover Henderson LinkedIn posts; City Parks & Rec WebTrac catalog (nvhendersonweb.myvscloud.com) for classes | Use these to confirm Water Street Plaza & city events when the city site 403s. waterstreetdistrict.com loads but has no dated calendar | Reachable |
| Henderson Libraries (LibNet) | https://henderson.libnet.info/events (JSON: https://henderson.libnet.info/eeventcaldata?event_type=0&req={"private":false,"date":"YYYY-MM-DD","days":60}) | Library events; use https://henderson.libnet.info/event/ID as the source | Reachable (hendersonlibraries.com itself is blocked) |
| Lake Mead NRA | https://www.nps.gov/lake/planyourvisit/calendar.htm | Ranger and volunteer events | Page empty (JS); API works |

## Las Vegas, NV (incl. North Las Vegas)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/nv--las-vegas/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Tivoli Village | https://tivolivillagelv.com/events/ (event pages are JS-rendered; dates need a headless browser) | Night Market, Nutcracker Night Market (Thursdays in Dec), craft festivals, tree lighting | Reachable |
| LVCC calendar (LVCVA) | https://www.lvcva.com/ (convention calendar; site often blocks bots, cross-check with show sites + https://vegasconventioncalendar.com/venues/las-vegas-convention-center/) | Conventions, trade & consumer shows at LVCC | Partial |
| Clark County news | https://www.clarkcountynv.gov/news/102126-day-of-the-dead | County parks events | Search-only |
| Red Rock Canyon NCA (BLM) | https://www.redrockcanyonlv.org/events/ | Free BLM ranger hikes, Junior Rangers (TimeTap registration) | Search-only |
| Spring Mountains NRA / Mt Charleston (USFS) | https://www.gomtcharleston.com/programs/ | Night hikes, Junior Ranger, snowshoe hikes | Search-only; no Nov–Dec dates found |
| Nevada State Parks | https://parks.nv.gov/events | Valley of Fire, Spring Mountain Ranch, Cathedral Gorge, Big Bend | Reachable. List page shows only the next ~5 events; individual /events/... pages found via search |
| Las Vegas Sun | https://lasvegassun.com/news/2026/aug/21/neon-city-festival-announces-star-studded-lineup-f/ | Local news event stories | Search-only |
| LasVegasHowTo (aggregator) | https://www.lasvegashowto.com/las-vegas-events-november | Parades, conventions (lower confidence) | Search-only |
| FestivalNet | https://festivalnet.com/96995/Las-Vegas-Nevada/Festivals/Gingerbread-Craft-Boutique | Craft fairs | Search-only |
| LV Craft Shows | https://www.lvcraftfestival.com/ | Holiday Craft & Gift Festival | Search-only |
| Crossroads gun shows | https://www.crossroadsgunshows.com/ | Gun shows (LV, Phoenix, Utah) | Reachable |
| TV news: KTNV 13 | https://www.ktnv.com/ | Community calendar / event stories | No usable event calendar found in this pass |
| TV news: FOX5 KVVU | https://www.fox5vegas.com/ | Event stories | Same as KTNV |
| TV news: KSNV News 3 | https://news3lv.com/ | Event stories | Same as KTNV |
| TV news: KLAS 8NewsNow | https://www.8newsnow.com/ | Event stories | Same as KTNV |
| Las Vegas Astronomical Society (via NV State Parks, NPS Death Valley) | https://parks.nv.gov/events/star-gazing-with-the-las-vegas-astronomical-society-2 | Star parties | Search-only |

## Boulder City, NV (proposed)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/nv--boulder-city/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Lake Mead NRA via NPS API | see cross-region | Leave No Trace Spotlight (Oct 29–31), volunteer days, Christmas Bird Count | Reachable (API) |

## St. George, UT
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/ut--st-george/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Utah State Parks events API | https://stateparks.utah.gov/wp-json/tribe/events/v1/events?start_date=2026-11-04&end_date=2026-12-31&per_page=50 | Snow Canyon, Sand Hollow, Quail Creek, Antelope Island, Goblin Valley, Frontier Homestead, Camp Floyd | Reachable. The HTML calendar page shows little |
| Zion NP | https://www.nps.gov/zion/planyourvisit/calendar.htm | Ranger stargazing | JS-only; API works |
| St. George Chamber (Tabernacle) | https://stgeorgechamber.com/november-2026-tabernacle-events/ | Free Tabernacle programs | Search-only |
| SGWOM | https://sgwom.com/news/things-to-do-st-george-november-2026/ | Local event guide | Search-only |
| STG Newsletter | https://stgnewsletter.com/events/kickoff-to-christmas-st-george-2026 | City events | Search-only |
| NowPlayingUtah | https://nowplayingutah.com/ | Utah Cultural Alliance arts/events calendar | Search-only |
| Washington County Water (Red Hills Desert Garden) | https://www.wcwcd.gov/event/ | Holiday lights | Not fetched |
| St George News / KSL / KUTV | https://www.stgeorgeutah.com/ , https://www.ksl.com/events , https://kutv.com/ | News / community calendars | KSL event pages reachable; others not checked in depth |

## Cedar City, UT
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/ut--cedar-city/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Frontier Homestead State Park | https://stateparks.utah.gov/event/storytime-tuesday-17/ | Weekly storytime | Search-only + API |
| Bryce Canyon NP | NPS API (brca) | Full moon hikes, fee-free day | Reachable (API) |
| Cedar Breaks NM | NPS API (cebr) | No events listed Oct–Dec | Reachable (API) |

## Phoenix, AZ (proposed)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/az--phoenix/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| City of Phoenix calendar | https://www.phoenix.gov/calendar | City events, S'edav Va'aki Museum, library | Search-only |
| APS Electric Light Parade | https://www.phoenix.gov/administration/departments/parks/classes-programs/featured-events/aps-electric-light-parade.html | Parade | Reachable |
| Downtown Phoenix Inc. | https://dtphx.org/ | First Friday, markets, PJs in the Park | Reachable |
| The Square PHX | https://thesquarephx.org/ | Faire @ The Square | Search-only |
| Tempe Festival of the Arts | https://tempefestivalofthearts.com/ | Art fair | Reachable |
| Visit Arizona events | https://www.visitarizona.com/events/ | Glendale Glitters etc. | Reachable |
| Arizona State Parks | https://azstateparks.com/events , https://azstateparks.com/lost-dutchman/events | Star parties, guided hikes | Reachable |
| Maricopa County Parks | https://www.maricopacountyparks.net/events/ | Night hikes (McDowell Mtn "Stars and Spines" Nov 23) | Search-only; not added |
| Phoenix Public Library | https://calendar.phoenixpubliclibrary.org/ | Library programs | Search-only; not added |
| Saguaro NP (Tucson) | NPS API (sagu) | Star party Nov 27, night hikes, Sun Party Dec 20 | Reachable. Tucson isn't a covered city, so these weren't added |

## Salt Lake City, UT (proposed)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/ut--salt-lake-city/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Utah State Parks API | see above | Antelope Island, Camp Floyd | Reachable |
| Salt Lake County calendar (Clark Planetarium) | https://slco.trumba.com/ | Free planetarium programs | Reachable |
| Tracy Aviary | https://tracyaviary.org/liberty-park/events/ | Bird demos, plant walks | Reachable |
| SL JCC | https://www.slcjcc.org/pages/events-hanukkah-market/ | Hanukkah Market | Search-only |
| South Salt Lake Arts | https://sslarts.org/programs/events/holiday-market | City arts events | Search-only |
| KSL Events | https://www.ksl.com/events/ | TV station community calendar | Reachable |
| Haps (aggregator) | https://thehaps.app/ | Winter Farmers Market | Search-only (lower confidence; check the Downtown Alliance site) |
| Salt Lake County Library | https://slcls.libnet.info/ | Library events | Search-only; not added |

## San Diego, CA (proposed)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/ca--san-diego/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| City of San Diego | https://www.sandiego.gov/december-nights | December Nights | Search-only |
| San Diego Tourism Authority | https://www.sandiego.org/plan-your-trip/plan-by-season/holidays/free-holiday-activities | Free holiday events list | Search-only (start times not listed) |
| La Jolla Parade | https://www.ljparade.com/ | Parade | Search-only |
| SD Bay Parade of Lights | https://sdparadeoflights.org/ | Boat parade | Search-only |
| Cabrillo NM | NPS API (cabr) | Bunker tours, lighthouse open tower, bird walks | Reachable (API) |
| Balboa Park | https://balboapark.org/event/ | Tianguis, Art Mart | Search-only; not verified, not added |

## Los Angeles, CA (proposed)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/ca--los-angeles/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Griffith Observatory | https://griffithobservatory.lacity.gov/ | Star parties, Sunset Walk & Talk | Reachable |
| LA Public Library | https://www.lapl.org/events | Library programs | Search-only |
| LA County Beaches & Harbors | https://beaches.lacounty.gov/holidayboatparade/ | Marina del Rey boat parade | Search-only |
| Music Center press room | https://pressroom.musiccenter.org/ | LA County Holiday Celebration | Search-only |
| Hollywood Christmas Parade | https://thehollywoodchristmasparade.org/ | Parade | Reachable |
| Autry Museum | https://theautry.org/events/ | Pow Wow | Search-only |
| Fun With Kids in LA (aggregator) | https://www.funwithkidsinla.com/post/free-christmas-events-los-angeles-2026 | Free holiday parades and lightings | Reachable (says it's checked against organizer sites; secondary source) |
| Santa Monica Mountains NRA | NPS API (samo) | No events listed | Reachable (API) |
| California State Parks | https://www.parks.ca.gov/ | Events | Not checked this pass |

## Not started (Denver, Albuquerque, Reno, Mesquite)
Candidate official sources: Colorado Parks & Wildlife (https://cpw.state.co.us/events), New Mexico State Parks (https://www.emnrd.nm.gov/spd/), Nevada State Parks (above), City of Reno (https://www.reno.gov/), City of Mesquite (https://www.mesquitenv.gov/).

## Laughlin, NV (proposed)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/nv--laughlin/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Nevada State Parks: Big Bend of the Colorado | https://parks.nv.gov/events | Ranger hikes at Big Bend SRA | Reachable |
| Lake Mead NRA | NPS API (lake) | Willow Beach and volunteer events | Reachable (API) |
| Las Vegas-Clark County Library District (Laughlin Library) | https://events.thelibrarydistrict.org/ (JSON: /eeventcaldata, same format as Henderson LibNet) | Library crafts, kids' events, free concerts, book sales | Reachable via JSON; use https://events.thelibrarydistrict.org/event/ID as the source |
| Bullhead City events (Locable, city-run) | https://www.bullheadcity.com/ | Boat parade, Light the Belle, Boom Box Parade, river events | Reachable |
| Laughlin Chamber of Commerce | https://laughlinchamber.com/ | Annual events, Holly Jolly Bazaar | Reachable (event pages have inconsistent times) |

## Zion / Springdale, UT (proposed)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/ut--springdale/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Zion NP | NPS API (zion) | Ranger talks, stargazing | Reachable (API) |
| Town of Springdale | https://www.springdale.utah.gov/ | Butch Cassidy 10K/5K, Joy to the World | Reachable (Joy to the World page still shows 2025 dates on Nov 10; use the SGWOM 2026 event pages instead) |
| Zion Forever Project | https://www.zionpark.org/pages/artinvitational | Art Invitational | Search-only |
| Duck Creek Village Inn Zion events | https://www.duckcreekvillageinn.com/zion-area-events | Zion corridor roundup (La Verkin Winterfest etc.) | Search-only (secondary) |

## Hurricane, UT (proposed)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/ut--hurricane/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Utah State Parks events API | https://stateparks.utah.gov/wp-json/tribe/events/v1/events/ | Sand Hollow and Quail Creek ranger programs | Reachable |
| Hurricane Recreation | https://www.hurricanerecreation.com/ | Christmas Tree Festival, city events | Search-only |
| City of Hurricane | https://www.cityofhurricane.com/ | City events (Peach Days in Sept) | Search-only |
| Legacy Park | https://thelegacypark.com/events/ | Fairgrounds shows and markets | Search-only |
| SGWOM | https://sgwom.com/ | Regional roundup (tree lighting) | Search-only (secondary) |
| The Farm Zion | https://thefarmzion.com/ | Christmas on The Farm | Search-only |

## Kingman, AZ (proposed)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Eventbrite | https://www.eventbrite.com/d/az--kingman/events/ (also /free--events/, /community--events/, /family-and-education--events/, /holiday--events/, /food-and-drink--events/, /arts--events/) | Community events listed on Eventbrite. Open each event page and use its URL as the source. Skip concerts, club/bar crawls, seminars, church-ward internal events, online and generic promos | Reachable |
| Explore Kingman (city tourism) | https://www.explorekingman.com/events/ | Parades, tree lighting, Chillin' on Beale, Cookie Crawl | Reachable (JS-heavy; event pages load) |
| Visit Kingman | https://visitkingman.com/events | Signature events (Route 66 UltraRun) | Search-only |
| Kingman Downtown Merchants Association | https://www.kingmandowntownmerchantsassociation.com/ | Street of Lights, Mingle Jingle | Search-only |
| Kingman Area Chamber | https://www.kingmanchamber.com/ | First Fridays, Cookie Crawl | Search-only |
| Hualapai Mountain Park (Mohave County) | https://runsignup.com/Race/AZ/Kingman/HMPGobblewobble | Park races; check county parks for ranger hikes | Search-only |


## Added or reconfirmed 2026-11-04
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Phoestivus | https://www.phoestivus.com/ | Downtown Phoenix holiday market (Dec Fridays) | Reachable |
| Queer Holiday Market (GPECC) | https://www.equalitychamber.org/queer-holiday-market | Free LGBTQ+/allied makers market | Reachable |
| Jubilee of Trees (Intermountain) | https://intermountainhealthcare.org/give/fundraising-events/jubilee-of-trees | St. George Dixie Convention Center holiday trees | Reachable |
| Utah Tech Tree Lighting | https://utahtech.edu/treelighting/ | Free campus tree lighting | Reachable |
| La Verkin Winterfest | https://laverkinwinterfest.com/ | Holiday festival Dec 4–5 | Reachable (schedule pages sparse) |
| Mecum Las Vegas | https://www.mecum.com/auctions/las-vegas-2026/ | Collector car auction at LVCC | Reachable |
| SnowJam Las Vegas | https://snowjamshow.com/expo/las-vegas/ | Public ski/snowboard expo at LVCC | Reachable |

## Tagging convention / trade shows (`convention` and `industry` fields)
Every event held in a convention center or expo hall (Las Vegas Convention Center, Dixie Convention Center, World Market Center, Mandalay Bay / Venetian expo halls, Phoenix Convention Center, LA / San Diego / Salt Palace convention centers, etc.) must have `"convention": true`. This includes gun shows, craft fairs or home shows *when* held in a convention hall; do not tag them when held at fairgrounds, parks, speedways or hotels' regular ballrooms. Outdoor events in a convention center parking lot are not tagged.
Add `"industry": true` as well when the show is closed to the public (trade/registration only, e.g. CES, SEMA trade days). Industry-only shows never appear in the main list; they show only on the calendar.
The site hides `convention` events by default; visitors opt in with the "Show convention shows" switch.

## Map coordinates (`lat` / `lng` fields), required for every new event

Every event needs `lat` and `lng` (5 decimals) so it shows on the Map view. Each city file also has `center: [lat, lng]`.
1. Geocode the venue once with OpenStreetMap Nominatim (`https://nominatim.openstreetmap.org/search?q=<street address or venue>, <City, ST>&format=json&limit=1&countrycodes=us`). Send a User-Agent of `HappeningNowLocal/1.0 (happeningnowlocal@gmail.com)` and wait at least 1 second between requests.
2. Try the street address first, then the full `place` string, then just the venue name.
3. Accept the result only if it is within about 80 km of the city center. Reuse the coordinates of an existing event at the same venue when there is one.
4. If no exact venue is found (multiple sites, "various locations", TBA), **leave `lat`/`lng` off**. The app keeps those events in the list and calendar and notes "N without an exact location not shown" on the map. Never use the city center as a fake pin.
5. Helper script: `/workspace/hnl-geo/geo.py`, with lookups cached in `cache.json`. It **only fills in events that have no `lat`/`lng`**. It never changes or removes existing coordinates (including ones set by hand), and it only rewrites a city file when it added something. Run it after adding events, then check that any `ADDED` pins look right. Fix bad or missing ones by hand in the JSON; the script will leave them alone.

## Food & BBQ event sources (added 2026-11-07)
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Nevada BBQ Association calendar | https://www.nvbbq.org/ | NV BBQ festivals and cook-offs (Las Vegas BBQ Festival) | Reachable |
| BBQ Jackpot | https://bbqjackpot.com/ | Largest KCBS contest in the West, Silverton, Nov | Reachable |
| Saucy Rossy KCBS by state | https://saucyrossybbq.com/kcbs/regions/NV (also AZ, UT) | Upcoming KCBS contests per state | Reachable |
| Barbecue Championship Series | https://barbequechampionshipseries.org/events/list/ | AZ BBQ comps (Mesa etc.) | Reachable |
| Festival Guides & Reviews (NV) | https://festivalguidesandreviews.com/nevada-festivals/ | Week-by-week NV festival list, incl. food fests | Reachable |
| Vegas PBS community events | https://www.vegaspbs.org/blogs/community-events/ | LV community event posts | Reachable |
| Vegas Local weekend picks | https://vegaslocal.com/ | Weekly LV roundups | Reachable |
| Phoenix New Times food events | https://www.phoenixnewtimes.com/food-drink/ | Weekly Valley food events | Reachable |
| SGWOM monthly guide | https://sgwom.com/news/ | St. George monthly event roundups | Reachable |
| Facebook public events | via web search "site:facebook.com/events" | Organizer events; verify on an official page when possible | Search-only |
| Eventbrite / AllEvents | search by city | Night markets, food truck events | Search-only |

## Lake Havasu City, AZ (added 2026-11-07)
Routing: every Lake Havasu City event goes in `data/lake-havasu-city.json` (id prefix `lh-`, times America/Phoenix, MST with no DST). Do not put Havasu events in the Las Vegas list.
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Go Lake Havasu events | https://www.golakehavasu.com/events/ | Tourism calendar: parades, Winterfest, Balloon Festival | Reachable |
| Lake Havasu City events | https://www.lhcaz.gov/ | City events (Western Winter Blast, parks) | Reachable |
| Havasu News | https://www.havasunews.com/ | Local news event roundups | Search-only |

## Added 2026-11-10
| City | Name | URL | Covers | Reachable |
|---|---|---|---|---|
| Henderson | Cadence Community Association calendar | https://www.cadencecommunityassociation.com/ (calendar month pages) | Central Park bird walks, Paws in the Park, Winter Festival | Reachable |
| Henderson | Lake Las Vegas events | https://www.lakelasvegas.com/events | Chanukah celebration, holiday concert, NYE fireworks | Reachable |
| Henderson / Las Vegas | KNPR Desert Companion "The Guide" | https://knpr.org/desert-companion | Weekly arts/community picks | Reachable |
| Las Vegas | LVCCLD library JSON | https://events.thelibrarydistrict.org/eeventcaldata (see Laughlin row) | All branch events: book sales, kid markets, holiday concerts, free movies | Reachable |
| Las Vegas | Fergusons Downtown | https://www.fergusonsdowntown.com/events0 | Holoholo Market, Small Business Weekend, 702 Market | Reachable |
| Las Vegas | Cars & Coffee: LVC Diner, Das Erbe Gears & Grinds, Celebrity Cars & Coffee | https://carsandcoffeeevents.com/ , https://carcruisefinder.com/ | Recurring car meets | Reachable (secondary; confirm on organizer social pages) |
| Las Vegas | Opportunity Village Magical Forest | https://www.opportunityvillage.org/ovevents/magical-forest | Holiday lights | Reachable |
| Las Vegas | Glittering Lights (LVMS) | https://glitteringlightslasvegas.com/ | Drive-through holiday lights | Reachable |
| Las Vegas | Convention calendars | https://vegasconventioncalendar.com/ , https://www.conventionexpomagazine.com/ | Public vs industry shows (DesignerCon, Pokemon Regionals, IBJJF, Irrigation Show) | Reachable |
| Las Vegas | Review-Journal Neon free things | https://www.reviewjournal.com/entertainment/ | Weekly free-things lists | Search-only |
| Las Vegas | FOX5 holiday stories | https://www.fox5vegas.com/ | Ice rinks, tree lightings | Reachable |
| Boulder City | Boulder City Chamber events | https://events.bouldercity.com/ | Best Dam Wine Walk, chamber events | Reachable |
| Boulder City | Boulder City Cruisin Association / carevents.com | https://www.carevents.com/ | Weekly car meetups | Reachable (secondary) |
| St. George | Salt Lake Tribune Southern Utah weekly listings | https://www.sltrib.com/news/2026/11/09/southern-utah-listings-events-week/ (new post each week) | Markets, car shows, art shows, tours in St. George / Cedar / Hurricane | Reachable |
| St. George | Washington County Library (LibCal) | https://washco.libcal.com/ (JSON: /ajax/calendar/list?c=-1&date=YYYY-MM-DD&perpage=100&page=1, one day per call) | Library concerts, karaoke, kids' programs | Reachable |
| St. George | Staheli Family Farm | https://www.stahelifamilyfarm.com/events/ | Live Nativity, light show, Santa | Reachable |
| St. George | St. George Car Shows | https://stgeorgecarshows.com/ | Local car shows (event details in SL Trib/Facebook) | Reachable (homepage only) |
| St. George | Tuacahn Christmas in the Canyon | https://www.tuacahn.org/ | Lights, Live Nativity | Reachable |
| St. George | Be Healthy Utah | https://behealthyutah.com/ | Dixie Convention Center wellness expo | Reachable |
| Cedar City | Cedar City calendar (CivicEngage) | https://www.cedarcityut.gov/Calendar.aspx | City and Heritage Center events | Reachable |
| Cedar City | Iron County Fair / Storybook Parade | https://ironcountyfair.net/ | Storybook Parade, fair events | Reachable |
| Cedar City | SGWOM event pages (SUMA, Messiah) | https://sgwom.com/events/ (sitemap at https://sgwom.com/sitemap.xml lists every event URL) | SUMA First Friday, holiday sale | Reachable |
| Zion / Springdale | SGWOM Springdale event pages | https://sgwom.com/events/springdale-light-parade-and-sweets-social-2026/ | Light Parade, NYE celebration | Reachable |
| Laughlin / Bullhead | Saucy Rossy KCBS AZ | https://saucyrossybbq.com/kcbs/regions/AZ | Slab-O-Rama BBQ (Bullhead City) | Reachable |
| Lake Havasu | Lake Havasu Area Chamber calendar | https://business.havasuchamber.com/community-event-calendar/ | Chamber and community events | Search-only |
| Lake Havasu | RiverScene Magazine | https://riverscenemagazine.com/ | Local event news | Reachable |
| Lake Havasu | Downtown Lake Havasu | https://downtownlakehavasu.com/ | Cruising on Main and downtown events | Reachable (JS-rendered; dates need search) |
| Salt Lake City | Red Butte Garden free events | https://redbuttegarden.org/free-garden-events/ | Holiday Open House & Art Fair, free days | Reachable |
| Salt Lake City | UMFA calendar | https://umfa.utah.edu/ | Holiday Market (admission not stated; not added) | Reachable |
| Los Angeles | Downtown Culver City | https://downtownculvercity.com/ | Tree lighting Sled-tacular | Reachable |
| Los Angeles | Grand Performances | https://www.grandperformances.org/ | Grand Illuminations | Reachable |
| San Diego | sandiego.tips | https://sandiego.tips/ | Parade dates roundup | JS-rendered; not usable directly |

Notes from 2026-11-10: Utah State Parks event slugs change each year (e.g. art-of-adventure-8 -> -9); recheck old links. Brian Head Resort's events page had no upcoming events (opening postponed). Valley of Fire is closed Dec 1-14 for maintenance. redrockcanyonlv.org, cityofhenderson.com, myvscloud, yodel and nowplayingutah block this box (403/520), but their links still work in a browser.

## Added 2026-11-12
| City | Name | URL | Covers | Reachable |
|---|---|---|---|---|
| Las Vegas | City of Las Vegas events | https://www.lasvegasnevada.gov/Residents/Events | City parks/community center events (list is a JS app; use individual event detail pages as sources) | Reachable (details pages) |
| Las Vegas | Clark County Wetlands Park programs | https://www.clarkcountynv.gov/ (Wetlands Park interpretive programs page + monthly programs PDF) | Feeder Watch, Women's Walk, Birding 101, Holiday Lane, nature journaling | Reachable |
| Las Vegas | Clark County Parks on yodel | https://yodel.clarkcountynv.gov/ | County rec center holiday events (Snowfall Express) | Blocked from this box; links work in a browser |
| Las Vegas / Henderson | influence.vegas | https://influence.vegas/ | Local markets and pop-ups (Leather & Lei) | Reachable |
| Las Vegas | Events With Cars | https://eventswithcars.com/ | Recurring car meets (Octane Tuesdays, Mr. D's cruise-in) | Reachable (secondary) |
| Las Vegas (conventions) | Sports Licensing & Tailgate Show | https://www.sportstailgateshow.com/ | SLATS, Jan (industry only) | Reachable |
| Las Vegas (conventions) | MAGIC Las Vegas | https://www.magicfashionevents.com/ | MAGIC fashion trade show, Feb (industry only) | Reachable |
| Boulder City | Boulder City Community Club calendar | https://bccommunityclub.com/calendar | Doodlebug, Last Friday Before Christmas | Reachable |
| Boulder City | Boulder City's Best | https://bouldercitysbest.com/ | Local event roundups | Reachable (secondary) |
| Boulder City | happeningnext.com | https://happeningnext.com/ | Mirror of public Facebook events | Reachable (secondary; confirm on organizer page) |
| Laughlin / Bullhead | Bullhead City event detail pages | https://www.bullheadcity.com/ (dated pages like /2026/12/4/...) | City events (times are Arizona time) | Reachable |
| Laughlin / Bullhead | Laughlin Bullhead tourism blog | https://www.laughlinbullhead.com/ | Area events; explains the 1-hour NV/AZ time difference | Reachable |
| Kingman | Kingman Downtown Merchants Association | https://kingmandowntownmerchantsassociation.com/street-of-lights | Street of Lights, downtown events | Reachable |
| Kingman | RunSignup | https://runsignup.com/ (search by city) | Turkey trots and fun runs | Reachable |
| Cedar City | Brian Head Town | https://brianheadtown.utah.gov/ | Holiday lighting, town events | Reachable |
| Cedar City | KSL events calendar | https://www.ksl.com/events | Southern Utah community events (Parowan) | Reachable |
| Cedar City | Duck Creek Village Inn event list | https://duckcreekvillageinn.com/cedar-city-events | Cedar/Parowan/Brian Head roundup | Reachable (secondary) |
| Cedar City / St. George | 435locals | https://435locals.com/ | Southern Utah event listings | Reachable (secondary) |
| Cedar City | The Forge Arts | https://theforgearts.com/ | Paid shows (not added) | Reachable |
| Hurricane | Washington County Legacy Park events | https://thelegacypark.com/events | Rodeos, boutiques, home shows at Legacy Park | Reachable |
| Zion / Springdale | Springdale town calendar (list view) | https://www.springdale.utah.gov/calendar.aspx?view=list | Drum circle, Wreaths Across America, town events (use this over older event pages that still show last year's dates) | Reachable |
| St. George | Greater Zion events | https://events.greaterzion.com/ | Tourism calendar | Reachable |
| Lake Havasu | Havasu Chamber Desert Bash | https://www.havasuchamber.com/ | Desert Bash off-road poker run | Reachable |
| Phoenix | S'edav Va'aki Museum Foundation | https://www.svmfoundation.org/ | Indian Market | Reachable |
| Phoenix | Downtown Phoenix Inc. | https://dtphx.org/do/tamale-festival | Tamale Festival and downtown events | Reachable |
| Salt Lake City | Urban Indian Center of Salt Lake | https://www.uicsl.org/ | Wisdom Keepers Holiday Arts Market | Reachable |
| San Diego | City of San Diego special events | https://www.sandiego.gov/specialevents | Permitted special events (parades, street fairs) | Reachable |
| San Diego | Downtown El Cajon | https://downtownelcajon.com/ | Holiday Lights, downtown events | Reachable |
| Los Angeles | LA Opera press room | https://www.laopera.org/ | Free community performances | Reachable |

Removed 2026-11-12: none (no dead sources found).

Notes from 2026-11-12: sandiego.org, garagecherries and nowplayingutah block this box. cityofpasadena.net returned an empty page. The Wasatch Collective Eventbrite page did not load, so it was not added. Some Eventbrite "festival" listings look like generic resale promos (e.g. "Las Vegas Holiday Food & Drinks Festival", "SLC Christmas Shopping Festival", "Christmas Around the World SLC") and were skipped. Laughlin times: write Laughlin (Pacific) time first and Arizona time in parentheses, e.g. "5pm Laughlin time (6pm Arizona time)". The calendar reads the first time, so Arizona-first strings put events an hour late.

## Added 2026-11-14
| City | Name | URL | Covers | Reachable |
|---|---|---|---|---|
| Henderson | Galleria at Sunset events | https://www.galleriaatsunset.com/events | Mall holiday storytime, bingo, Breakfast with Santa | Reachable |
| Henderson | RTC Southern Nevada community events | https://forward.rtcsnv.com/ | Community event listings (Inspirada Winter Festival); confirm with organizer when possible | Reachable |
| Las Vegas | UnCommons event series | https://www.uncommons.com/ | Paddock Auto Oasis car meets, community events | Reachable |
| Las Vegas | VA Southern Nevada events | https://www.va.gov/southern-nevada-health-care/events/ | Veteran car shows, community events at VA campuses | Reachable |
| Las Vegas | Vegas Valley Mustang Club | https://www.vegasvalleymustangs.org/ | Wheels of Hope toy drive car show, club shows | Reachable |
| Las Vegas | Antique Arms Show | https://antiquearmsshow.com/attendee-information/ | Las Vegas Antique Arms Show at Westgate (Jan) | Reachable |
| Las Vegas | All The Gun Shows | https://allthegunshows.com/ | Gun show schedules (secondary; confirm with promoter) | Reachable |
| Boulder City / Las Vegas | SOS Radio community calendar | https://www.sosradio.net/lasvegas/calendar/ | Church and community holiday events | Reachable |
| Cedar City | SUU events (Localist API) | https://events.suu.edu/api/2/events?days=60&pp=100 | SUMA, SUU concerts, sales, 5Ks | Reachable (TLS cert error from this box; use the event pages as sources) |
| St. George | Stride Events / Utah Golf Expo | https://www.strideevents.com/ | Utah Golf Expo at Dixie Convention Center (Jan) | Reachable |
| Zion / Springdale | Nama-Stay Retreat Village | https://www.nama-stay.com/ | Winter Solstice celebration, community gatherings | Reachable |
| Salt Lake City | SLC Public Library events (LibNet) | https://slcpl.libnet.info/events | Main and branch library events (Diwali, Las Posadas, book sales) | Reachable |
| Salt Lake City | Eccles Organ Festival | https://ecclesorganfestival.weebly.com/ | Free organ concerts at Cathedral of the Madeleine | Reachable |
| Salt Lake City | Downtown Farmers Market | https://www.slcfarmersmarket.org/ | Winter farmers market (Saturdays, Civic Center) | Reachable |
| Salt Lake City | Christkindlmarkt SLC | https://www.christkindlmarkt-slc.com/ | German Christmas market dates, hours, parking | Reachable |
| San Diego | Spreckels Organ Society | https://spreckelsorgan.org/ | Free Sunday organ concerts in Balboa Park | Reachable |
| San Diego | Makers Arcade | https://www.makersarcade.com/ | Holiday maker fairs | Reachable |
| San Diego | Mission Trails Regional Park Foundation | https://mtrp.org/ | Trail Tykes and ranger programs (registration on Eventbrite) | Reachable |
| Phoenix | Local Car Arizona (lcarizona.com) | https://lcarizona.com/ | Car meet listings (Highline Autos Cars & Coffee) | Reachable |
| Phoenix | Downtown Chandler | https://downtownchandler.org/ | Cars & Coffee and downtown Chandler events | Reachable |

Removed 2026-11-14: Sand Hollow calendar (stateparks.utah.gov/parks/sand-hollow/events-calendar/ returns 404; the Utah State Parks events feed still covers Sand Hollow). Updated moved URLs: Opportunity Village Magical Forest (now /ovevents/magical-forest), Glittering Lights (now glitteringlightslasvegas.com), Springdale calendar (needs www.).

Notes from 2026-11-14: sandandwaterexpo.com now shows a spam site, so the Sand, Water & RV Expo was sourced from another page. cityofnorthlasvegas.com returned 403. north-las-vegas.com is a low-confidence directory and was not used. cityofhenderson.com, 8newsnow, sandiego.org, visitarizona and cpw returned 403; havasunews and stgnewsletter returned 429; redrockcanyonlv and gomtcharleston returned 520; downtownculvercity, eventswithcars and yodel did not respond from this box. Generic Eventbrite promos (e.g. "Los Angeles Holiday lights & Street Festival") were skipped.

## Added 2026-11-16
| City | Name | URL | Covers | Reachable |
|---|---|---|---|---|
| Cross-region | Cookoff List | https://www.cookofflist.com/ | BBQ and chili cook-off schedules (confirm with organizer) | Reachable |
| Cross-region | Goodguys Rod & Custom | https://www.good-guys.com/ | Goodguys car shows (Southwest Nationals in Scottsdale) | Reachable |
| Cross-region | MyCarCulture | https://www.mycarculture.com/ | Car show listings | Reachable (JS-only; read through search) |
| Boulder City | Boulder City Chamber calendar (PDF) | https://www.chamberorganizer.com/members/calendar/calendar_summary_pdf.php?org_id=BCCC | Chamber and community events (Last Friday market, Cookies & Cocoa, caroling) | Reachable |
| Henderson | The District at Green Valley Ranch events | https://shopthedistrictgvr.com/events/ | Giving Machines, Full Moon Yoga, vintage markets | Reachable |
| Las Vegas | Shop & Seek LV | https://shopandseeklv.com/events | Local maker markets (The First Find) | Reachable |
| Las Vegas | Las Vegas Convention Guide | https://www.lasvegasconventionguide.com/calendar | Convention and trade show calendar for LVCC and other venues | Reachable |
| Las Vegas | Nevada Bridal & Wedding Expo | https://bridalshowsnv-lv.com/ | Public bridal expo at LVCC | Reachable |
| Las Vegas | OFFPRICE | https://www.offpriceshow.com/ | Industry-only apparel trade show | Reachable |
| Las Vegas | ASD Market Week | https://www.asdonline.com/ | Industry-only retail trade show | Reachable |
| Las Vegas | Review-Journal Neon free events | https://neon.reviewjournal.com/free/ | Weekly free-things-to-do roundup | Reachable |
| Kingman | Everything Kingman | https://everythingkingman.com/ | Local news and event posts (car meets, markets) | Reachable |
| Laughlin | SNORE off-road racing | https://www.snoreracing.net/ | Rage at the River off-road race | Reachable |
| Lake Havasu | Hav-A-Sis | https://havasis.org/ | Craft show fundraisers (paid entry) | Reachable |
| Zion / Springdale | Bumbleberry Theater | https://www.bumbleberry.com/springdale-utah-theater/ | Free Christmas movies, theater events | Reachable |
| Zion / Springdale / Cedar City | SU Independent | https://www.suindependent.com/ | Southern Utah local news and events | Blocked (403); search-only |
| St. George | St. George Children's Museum events | https://sgchildrensmuseum.org/admission/events/ | Noon Day Drop on New Year's Eve, kids events | Reachable |
| St. George | Up and Away Balloon Festival | https://upandawayballoonfestival.com/ | Hot air balloon festival (Jan) | Reachable |
| Hurricane | Baker's Dozen Half Marathon (RunSignup) | https://runsignup.com/Race/UT/Hurricane/BakerSDozenHalfMarathonRelay5K | Dec half marathon, relay and 5K | Reachable (bakersdozenhalfmarathon.com did not respond) |
| Cedar City | Red Acre Farm events | https://www.redacrefarmcsa.org/events | Red Acre Christmas, farm events | Reachable |
| Phoenix | Phoenix Food Festivals | https://phoenixfoodfestivals.com/ | Night markets and food festivals (Peoria Asian Night Market) | Reachable |
| Phoenix | TCG Expos | https://tcgexpos.com/ | Card shows at State Farm Stadium | Reachable |
| Phoenix / Los Angeles | Driven Life | https://drivenlife.co/ | Car shows and cruises (Chandler, Marina del Rey) | Reachable |
| Salt Lake City | Utah Dept. of Veterans events (Mountain America Expo Center) | https://veterans.utah.gov/venue/mountain-america-expo-center/ | Veteran-Owned Business Holiday Market | Reachable |
| Salt Lake City | Salt Lake Home Show | https://saltlakehomeshow.com/ | Home show at Mountain America Expo Center (Jan) | Reachable |
| Salt Lake City | Utah Auto Expo | https://autoshowutah.com/ | Auto show at Mountain America Expo Center (Jan) | Reachable |
| Salt Lake City | Intermountain Festival of Trees | https://intermountainhealth.org/give/fundraising-events/festival-of-trees | Festival of Trees (Dec) | Reachable |
| San Diego | San Diego Convention Center calendar | https://www.visitsandiego.com/calendar | Public and trade shows at SDCC | Reachable |
| San Diego | San Diego International Auto Show | https://sdautoshow.com/ | Auto show at SDCC (Dec–Jan) | Reachable |
| San Diego | San Diego Home Show | https://homeshowsandiego.com/ | Home show at SDCC (Jan) | Reachable |
| San Diego | SoNo Fest & Chili Cook-Off | https://sonofestchilicookoff.com/ | South Park/North Park street fest and chili cook-off | Reachable |
| San Diego | Bates Nut Farm | https://batesnutfarm.biz/ | Valley Center farm events and holiday fairs | Reachable |
| Los Angeles | LA Auto Show | https://laautoshow.com/ | LA Auto Show at LA Convention Center | Reachable |
| Los Angeles | Visit Pasadena events | https://www.visitpasadena.com/ | Pasadena annual events (Holidayfest) | Reachable |
| Los Angeles | MotorEvents | https://www.motorevents.net/ | Southern California car show listings | Reachable |

Removed 2026-11-16: none (no dead sources found; every non-200 was a bot block or rate limit, not a dead page).

Notes from 2026-11-16: The Afterglow Market page on Shop & Seek LV now returns 404, so the event was removed; The First Find (Jan 24) is listed instead. The UMFA Holiday Market link moved to https://umfa.utah.edu/event/holiday-market-2026-2/. cityofhenderson.com, 8newsnow, sandiego.org, visitarizona, magicfashionevents, the Havasu Chamber business calendar and cpw returned 403; stgnewsletter returned 429; suindependent returned 403. events.suu.edu still needs TLS checks skipped from this box. The Mesa Night Market page says "Saturday, December 6th", but Dec 6, 2026 is a Sunday, so it was not added until the date is confirmed. The Springdale town page still shows an old "Friday Dec 12" date; the town calendar's Dec 11 was kept. Paid holiday concerts (Ryan Shupe, SUU, Joshua Creek, He Makana Kealoha) were skipped.

## Added 2026-11-18
| City | Name | URL | Covers | Reachable |
|---|---|---|---|---|
| Henderson | City of Henderson press releases (via Public) | https://pubt.io/view/047BCB434083E9CA8C40D1F742B0E858D2939934 | City holiday classes, 50+ events, swim nights, escape room | Reachable |
| Las Vegas | SHOT Show | https://shotshow.org/ | Industry-only trade show at Venetian Expo (Jan) | Reachable |
| Las Vegas | Las Vegas Market | https://www.lasvegasmarket.com/ | Industry-only furniture/gift market at World Market Center (Jan, Jul) | Reachable |
| Las Vegas | PPAI Expo | https://www.ppai.org/events/ppai-expo/ | Industry-only promo products expo at Mandalay Bay (Jan) | Reachable |
| Las Vegas | AWS re:Invent | https://reinvent.awsevents.com/ | Paid cloud conference across Strip venues (Nov–Dec) | Reachable |
| Las Vegas | Enchant Christmas Las Vegas | https://www.enchantchristmas.com/las-vegas/ | Christmas light maze at Las Vegas Ballpark | Reachable |
| Boulder City | Boulder City Library events (LibNet) | https://bclibrary.libnet.info/events | Library programs; JSON feed at /eeventcaldata | Reachable |
| Cedar City | Wreaths Across America location pages | https://www.wreathsacrossamerica.org/ | Local wreath-laying ceremonies (Dec) | Reachable |
| Hurricane | Winter 4x4 Jamboree | https://winter4x4jamboree.com/ | Sand Hollow off-road jamboree (Jan) | Reachable |
| St. George | St. George city races | https://sgcityutah.gov/activity/special_events/st._george_races/index.php | City-run races (Dragon's Tail Stair Climb, etc.) | Reachable |
| Zion / Springdale | Springdale Sun events | https://springdalesun.com/events | Springdale community events (cookbook club, etc.) | Reachable |
| Kingman | City of Kingman news | https://www.cityofkingman.gov/Home/Components/News/News/3938/255 | City announcements (75th anniversary) | Reachable |
| Kingman | Kingman Concert Band | https://www.kingmanconcertband.com/schedule | Free community band concerts | Reachable |
| Phoenix | Phoenix Zoo events | https://www.phoenixzoo.org/events/zoolights/ | ZooLights and zoo events | Reachable |
| Phoenix | Fiesta Sports Foundation | https://www.fiestasportsfoundation.org/ | Fiesta Bowl Parade and community events | Reachable |
| Phoenix | Arizona National Livestock Show | https://www.aznational.org/ | Livestock show at AZ State Fairgrounds (Dec–Jan) | Reachable |
| Phoenix | Barrett-Jackson | https://www.barrett-jackson.com/ | Scottsdale collector car auction (Jan) | Reachable |
| Salt Lake City | The Gateway calendar | https://atthegateway.com/calendars/ | Gateway events, Last Hurrah NYE | Reachable |
| Salt Lake City | Solitude Mountain events | https://www.solitudemountain.com/things-to-do/events-and-activities | Torchlight parades, resort events | Reachable |
| Salt Lake City | Salt Lake County Library events (LibNet) | https://events.slcolibrary.org/ | Library holiday programs countywide; JSON feed at /eeventcaldata | Reachable |
| San Diego | San Diego Reader events | https://www.sandiegoreader.com/events/ | Local events calendar (Fiesta of Lights) | Reachable |
| San Diego | KPBS events calendar | https://www.kpbs.org/events | Community events (Botanical Wonderland) | Reachable |
| San Diego | City of Poway Winter Festival | https://poway.org/893/Winter-Festival | Free Poway Winter Festival (Jan) | Reachable |
| San Diego | Coastal Christmas Del Mar | https://www.coastalchristmasdelmar.com/ | Holiday light park at Del Mar Fairgrounds | Reachable |
| Los Angeles | Los Angeles Convention Center calendar | https://www.laconventioncenter.com/events | Public and trade shows at LACC | Reachable (via fetch) |
| Los Angeles | Tournament of Roses | https://tournamentofroses.com/events/rose-parade/ | Rose Parade (Jan 1) | Reachable (via fetch; 202 to curl) |
| Los Angeles | The Fitness Expo | https://www.thefitexpo.com/cities/los-angeles/ | Fitness expo at LACC (Jan) | Reachable |
| Los Angeles | Asian American Expo | https://aaexpo.com/ | Lunar New Year expo at Fairplex, Pomona (Jan) | Reachable |

Removed 2026-11-18: none (no dead sources found; every non-200 was a bot block or rate limit, and https://theautry.org/events/ works over https).

Notes from 2026-11-18: Shop & Seek's Dec 20 listing (sincityspotlight) now 404s and isn't on shopandseeklv, so it was removed; the Winter Trail market moved to Dec 13. The Salt Lake Handmade Holiday Expo Eventbrite page 404s and was removed. Lake Mead Christmas Bird Count is now Dec 15; Bullhead City's Christmas on the City Hall Deck is now Dec 8. bestdamwinewalk.com needs https (http returns 500). kingmanarena.com is Kingman, KANSAS, not AZ. Coastal Christmas Del Mar's site shows Dec 11 opening and theme nights through Dec 23 but no clear closing date. laartshow.com returned 403 and tournamentofroses.com returned 202 to curl; both were read with the fetch tool. The Kingman 75th Anniversary venue is TBA, so it has no map pin. Laughlin NYE fireworks and an Eventbrite 'Laughlin Craft Fair' were skipped (no official 2026 listing / vendor-recruitment page).

## Added 2026-11-29
| Name | URL | Covers | Reachable |
|---|---|---|---|
| Desert Botanical Garden seasonal events | https://dbg.org/events/seasonal-events/ | Las Noches de las Luminarias dates, Desert Sol, community pay-what-you-can days (Phoenix) | Reachable |
| Experience Scottsdale events | https://www.experiencescottsdale.com/events/ | Scottsdazzle, Winter at the Waterfront, Old Town events (Phoenix) | Reachable |
| Heard Museum events | https://heard.org/events/ | Noon Year's Eve and family days (Phoenix) | Reachable |
| College Football Playoff events | https://collegefootballplayoff.com/ | Free fan events for the Jan 2027 championship in Las Vegas | Reachable |
| Galleria at Sunset events | https://www.galleriaatsunset.com/events | Mall family events, Noon Year's Eve (Henderson) | Reachable |
| OB Community Foundation | https://obcommunityfoundation.org/community-events/ob-holiday-parade/ | OB Holiday Parade and OB holiday events (San Diego) | Reachable |
| Coronado Public Library calendar | https://coronado.librarycalendar.com/ | Library family events (San Diego) | Reachable |
| Venice Canals Association | https://venicecanals.org/events/ | Holiday Boat Parade, toy drive, canal events (Los Angeles) | Reachable |
| Church newsroom (Temple Square) | https://newsroom.churchofjesuschrist.org/ | Temple Square Christmas lights and free concerts (Salt Lake City) | Reachable |
| What's Happening Southern Utah | https://whatshappeningsu.com/ | Aggregated St. George / Southern Utah events; confirm with organizer | Reachable |
| SGWOM events | https://sgwom.com/events/ | St. George area event pages (Children's Museum, balloon festival) | Reachable |
| StGeorge.us events | https://www.stgeorge.us/events/ | St. George annual events (Winter Bird Festival, Washington City NYE fireworks) | Reachable |
| Las Vegas-Clark County Library JSON | https://events.thelibrarydistrict.org/eeventcaldata?event_type=0&req={"private":false,"date":"YYYY-MM-DD","days":56,"locations":[],"ages":[],"types":[]} | Every LVCCLD branch event (incl. Laughlin Library); filter by keyword | Reachable |

## Added 2026-11-29 (round 2)
| City | Source | Notes |
|---|---|---|
| Kingman | https://www.explorekingman.com/ (event pages) | City visitor site; per-event pages |
| Boulder City / Laughlin | https://press.lvcva.com/ (Boulder City, Laughlin & Mesquite holiday release) | Parade of Lights, toy drive car show |
| Cedar City | https://cedarcitytimes.com/ | Local news; Christmas Lane |
| Cedar City | https://go-do.live/ | Event aggregator; verify against organizer when possible |
| Hurricane area | https://www.toquerville.utah.gov/ | Toquerville city news |
| Hurricane / Kingman | https://www.wreathsacrossamerica.org/ | Location pages for Dec 19 ceremonies |
| Lake Havasu City | https://riverscenemagazine.com/events/ | Local events calendar |
| Henderson | https://www.clarkcountynv.gov/newslist | County press releases (Clark County Museum); /news/ now 404s, use /newslist |
| Henderson / Las Vegas | https://lasvegassun.com/ (holiday calendar roundups) | Summarizes city calendars |
| Zion | https://www.nps.gov/planyourvisit/event-details.htm | NPS events API (DEMO_KEY) for ranger programs |

## Added 2026-11-29 (Nov 29 scheduled refresh)
| City | Source | Notes |
|---|---|---|
| Henderson | https://www.lvhomeshows.com/attendees | Las Vegas Home Show at M Pavilion (Jan) |
| Henderson | https://www.vegas24seven.com/ | Local news; The District at GVR December events, market closures |
| Las Vegas | https://www.lasvegasevents.com/ | Las Vegas Events (America's Party NYE: /signature-events/181/americas-party); the /signature-events/ index now 404s |
| Las Vegas | https://nlvnews.com/ | North Las Vegas city news; holiday event lineups |
| Boulder City | https://bouldercityreview.com/ | Local paper; "Mark your calendars" monthly roundups |
| Cedar City | https://www.upr.org/community-calendar | Utah Public Radio community calendar (Frontier Homestead exhibit) |
| Phoenix | https://www.eatgreatchili.com/ | Great American Chili Fest, WestWorld-area Jan festival |
| Phoenix | https://www.fhjewishfestival.com/ | Fountain Hills Jewish Heritage Food Festival |
| Phoenix | https://www.copperstatebeerfest.com/ | Copper State Beer Festival (Tempe, Jan) |
| Phoenix | https://gameonexpo.com/ | Game On Expo, Phoenix Convention Center |
| Phoenix | https://www.arizonaweddingshow.com/ | Arizona Wedding Show dates |
| Phoenix | https://travelshows.com/shows/phoenix/ | Phoenix Travel & Adventure Show |
| Salt Lake City | https://www.utahstemexpo.org/ | Utah STEM Expo (free, Jan) |
| San Diego | https://www.sandiegorestaurantweek.com/press/ | Restaurant Week dates |
| San Diego | https://www.viridianproductions.com/ | Vista night markets |
| San Diego / Kingman | https://allevents.in/ (city pages, e.g. /kingman/all) | Aggregator; verify details, skip church services and classes |
| Los Angeles | https://parks.lacounty.gov/fishing-derby/ | LA County Parks youth fishing derbies |
| Los Angeles | https://exploresouthbayla.com/events/ | South Bay / San Pedro events (night market) |
| Los Angeles | https://www.eventbrite.com/e/vegan-street-fair-los-angeles-monthly-the-free-vegan-event-for-everyone-tickets-1988593567893 | Monthly Vegan Street Fair (Westwood) |
| Hurricane | https://www.discgolfscene.com/ (search Hurricane, UT) | Disc golf tournaments at Grandpa's Pond (charity bowl) |

Notes from 2026-11-29 (scheduled refresh): No dead sources found. Re-checked all SOURCES.md links: 403/520/no-response ones are known bot blocks. clarkcountynv.gov/news/ now 404s, so the link points to /newslist. kingmanarena.com is Kingman, KANSAS, so don't use it. stateparks.utah.gov blocks curl (Cloudflare) but WebFetch works. Cattail Cove star party: the chamber calendar said Dec 29, but azstateparks.com says Jan 2, 2027, so use the park page. Farmers Market at The District is closed Dec 24 and Dec 31.

## Added 2026-12-02 (Dec 2 scheduled refresh)
| City | Source | Notes |
|---|---|---|
| Henderson | https://tvllvatthevillage.com/events | The Village at Lake Las Vegas (free Saturday night concerts, holiday events) |
| Henderson / Las Vegas | https://lasvegasweekly.com/ae/ (weekly Superguide) | Weekly roundup; confirm each item with the organizer |
| Las Vegas | https://nvmuseums.org/ (Nevada State Museum, Las Vegas events) | Holiday trunk show, Holidays Around the World |
| Las Vegas | https://alohaspecialties.com/pages/events | Holoholo and Makeke Hawaiian markets |
| Las Vegas | https://www.cactusjoeslv.com/ | Cactus Joe's Winter Market (southwest valley) |
| Las Vegas | https://nvbbq.org/ | Nevada BBQ Association monthly meetings |
| Las Vegas | https://www.8newsnow.com/news/local-news/ (NLV library holiday program lists) | North Las Vegas library holiday programs |
| Las Vegas | https://www.18b.org/ | 18b Arts District events (Downtown PARC car gathering) |
| Cedar City | https://ironcountynews.com/ | LOW CONFIDENCE: AI-generated news site; use only as a lead and verify elsewhere |
| St. George | https://catcountryutah.com/ (Southern Utah event guides) | Holiday roundups; confirm with organizer |
| St. George | https://www.stgeorgecarshows.com/ | Car show calendar (TLS fails from this box; WebFetch works) |
| Lake Havasu City | https://www.firstfridayhavasu.com/calendar | First Friday street events and tree lighting |
| Kingman | https://thebee.news/ | Local news; republishes City of Kingman press releases (Street of Lights updates) |
| Hurricane | https://hvchamber.com/ | Hurricane Valley Chamber events |
| Boulder City | https://runsignup.com/ (Boulder City races, e.g. DAM Ultra) | Trail and road races |
| Salt Lake City | https://www.hoglezoo.org/ | Hogle Holidays ZooLights |
| Salt Lake City | https://thanksgivingpoint.org/ | Luminaria and seasonal events (Lehi) |
| Los Angeles | https://olveraevents.com/ | Olvera Street Las Posadas and festivals |
| Los Angeles | https://www.descansogardens.org/ | Enchanted Forest of Light |
| San Diego | https://timesofsandiego.com/ | Community event roundups (Encinitas Holiday Parade) |
| San Diego | https://zoo.sandiegozoo.org/ | Jungle Bells |
| San Diego | https://libertystation.com/events/ | Liberty Station events (menorah lighting) |
| Henderson | https://festivalnet.com/ (Henderson craft shows) | Craft show listings (Tinsel & Treasures, M Resort) |
| Phoenix | https://celebrateart.com/ | Celebration of Fine Art (Scottsdale, Jan–Mar) |

Notes from 2026-12-02 (scheduled refresh): No dead sources removed. The lasvegasevents.com /signature-events/ index now 404s, so that row points to the homepage (the America's Party event page still works). TLS failures from this box (allthegunshows, poway.org, stgeorgecarshows, kingmanchamber, events.suu.edu) are proxy issues, not dead sites. Liberty Station menorah lighting moved to Dec 6 (5–8pm) per libertystation.com. havasunews article text is obfuscated in raw HTML; use firstfridayhavasu.com instead. ironcountynews.com is AI-generated; do not use it as an event source. The geocode cache returns the freeway for "100 W. Lake Mead Pkwy, Henderson" (Gibson Library); use 36.03976, -114.98903. Lake Havasu 4x4 Winter Jamboree stays Jan 20–23 per the official site (lake.com shows wrong dates).

## Added 2026-12-06 (Dec 6 scheduled refresh)

| City | Source | Notes |
|---|---|---|
| Henderson | https://news.csn.edu/ | CSN art gallery exhibits (Henderson campus) |
| Henderson | https://www.hendersonsymphonynv.com/ | Henderson Symphony free concerts |
| Las Vegas | https://vegas4locals.com/ | Local event roundups; confirm with organizer |
| Las Vegas | https://www.downtowncontainerpark.com/events | Container Park markets and events |
| Las Vegas | https://www.summerlin.com/ | Downtown Summerlin (Rock Rink, holiday events) |
| Las Vegas | https://www.fontainebleaulasvegas.com/experiences/oasis-ice-rink | Oasis Ice Rink |
| Las Vegas | https://lfca.wildapricot.org/ | Live Fire Cooking Association cook-offs |
| Las Vegas | https://www.vegasmarathon.com/ | Las Vegas Marathon (January) |
| Boulder City | https://www.nevadayachtclub.org/ | Winter Series regattas on Lake Mead |
| Cedar City | https://ironcountytoday.com/ (holiday guide PDF) | Cedar City holiday events guide |
| Cedar City | https://www.bard.org/ | Utah Shakespeare Festival off-season events |
| Zion / Springdale | https://springdalesun.com/events | Springdale community events |
| Hurricane | https://discoverhurricane.com/ | Hurricane events and Sand Hollow programs |
| Hurricane | https://events.greaterzion.com/ | Greater Zion event calendar (Christmas Tree Festival page) |
| St. George / Salt Lake City | https://morriscolumbus.com/utah-travel-expo/ | Utah Travel Expo shows (convention) |
| Salt Lake City | https://www.thegallivancenter.com/ice-rink | Gallivan Center ice rink |
| Salt Lake City | https://utahsymphony.org/ | Free Access to Music concerts |
| Salt Lake City | https://rockymountaingunshows.com/ | Gun shows at Mountain America Expo Center |
| Phoenix | https://www.abcfest.com/ | Arizona Balloon Classic (Goodyear/Chandler area) |
| Phoenix | https://exceptionalvibe.ticketsauce.com/ | Arizona Wine Festival, AZ Soup Festival tickets |
| Phoenix | https://dbg.org/ | Desert Botanical Garden events |
| Los Angeles | https://grandparkla.org/nyela/ (and pressroom.musiccenter.org) | Grand Park NYELA |
| Los Angeles | https://www.holidayicerinkdowntownla.com/ | Pershing Square ice rink |
| Los Angeles | https://www.skirball.org/ | Skirball free community days |
| San Diego | https://www.hoteldel.com/events/ | Skating by the Sea and Hotel del events |
| Lake Havasu City | https://www.golakehavasu.com/blog | Go Lake Havasu event roundups |
| Laughlin | https://www.visitlaughlin.com/ | Mostly shows; occasional community events |

Notes from 2026-12-06 (scheduled refresh): No dead sources removed. Eventbrite city search pages are mostly spam. The Utah State Parks events API returns 50 per page; page through. That API's coordinates for Sand Hollow events are wrong (they point near Ivins); use 37.10561, -113.39361. Fielding Garr Ranch bird walks have no December dates listed; they resume Jan 6. Removed Desert Artisan Exchange (Laughlin): its Eventbrite listing now 404s. Removed Jan 16 Story Time Trains (Boulder City): it is no longer on the museum calendar. hurricanerecreation.com/christmas-tree-festival now 404s, and the city site times out; use the Greater Zion page instead. Low-confidence leads, to be used only with organizer confirmation: eventbeast.net and templeviewcommons blog.

## Added 2026-12-09 (Dec 9 scheduled refresh)

| City | Source | Notes |
|---|---|---|
| Henderson | https://themakershivemarket.com/upcoming-markets | Makers Hive markets (The Village at Lake Las Vegas) |
| Las Vegas | https://lasvegascardshow.com/ | Las Vegas Card Show (collectibles, convention) |
| Las Vegas | https://lvchinatownplaza.com/events | Chinatown Plaza Lunar New Year events |
| Las Vegas | https://cnyinthedesert.com/ | Chinese New Year in the Desert |
| Las Vegas | https://neonmuseum.org/ | Neon Museum family days and programs |
| Las Vegas | https://parks.nv.gov/events | Nevada State Parks First Day Hikes and ranger events; curl hangs, use a browser fetch |
| Phoenix | https://ccaarizona.org/ | CCAArizona Chinese New Year Festival (Tempe) |
| Phoenix | https://scottsdaleparade.com/ | Parada del Sol parade and Trail's End Festival |
| Phoenix | https://arizona.renfestinfo.com/ | Arizona Renaissance Festival (Feb–Apr weekends) |
| Phoenix | https://thunderbirdartists.com/ | Carefree and Scottsdale fine art & wine festivals |
| Phoenix / Lake Havasu City | https://azstateparks.com/first-day-hikes | Arizona State Parks First Day Hikes |
| Los Angeles | https://www.huntington.org/winter | The Huntington Lunar New Year and winter events |
| Los Angeles | https://leimertvillage.lovable.app/ | First Saturdays at Leimert Park Village |
| Los Angeles | https://rgcshows.com/rose-bowl/ | Rose Bowl Flea Market (2nd Sundays) official page |
| Los Angeles | https://tournamentofroses.com/event/floatfest-a-rose-parade-showcase/ | Floatfest (post-parade float viewing) |
| San Diego | https://improvement.sandiegohomegardenshows.com/ | SD Home Improvement Expo, Del Mar (convention) |
| Laughlin | https://www.bullheadcity.com/ | Chamber event pages (Santa visits, community events) |
| St. George | https://www.ksl.com/events/ | KSL TV events calendar (St. George Opera and others) |
| Las Vegas | https://www.park-finder.com/ | Aggregator; confirm with organizer |

Notes from 2026-12-09 (scheduled refresh): No dead sources removed. The carsandcoffeeevents Celebrity Cars & Coffee URL is dead; switched to the carshowcollective.com page. Utah State Parks event slugs change between refreshes (the Sand Hollow cleanup moved from -10 to -14), so re-check the source URLs. The Story Time Trains museum URL now 404s; not re-added. The Cedar City Arts Council Winter Arts Social "Jan 12, 2027" listing copies the 2026 post and is not confirmed. San Diego Tết Festival: sdtet.com says Feb 12–14, sandiego.org says Feb 5–7; not added. lake.com lists Havasu Winterfest as Jan 30–31, which is wrong (official: Feb 6–7). parks.ca.gov First Day Hikes pages are JS-only. bouldercitysbest.com mirrors the chamber feed; confirm with organizer.

## Added 2026-12-13 (Dec 13, 2026 scheduled refresh)

| City | Source | Notes |
|---|---|---|
| Henderson | https://www.connecthenderson.com/event-list | Discover Henderson event list (Water Street bars, Chicken N Pickle, Lee's Family Forum); mostly bar nights, check each |
| Henderson | https://nvhendersonweb.myvscloud.com/webtrac/web/search.html?module=AR&type=CMEVT | City of Henderson Parks & Rec special events (craft sales, kids nights out) |
| Las Vegas | https://www.springspreserve.org/events/ | Springs Preserve signature festivals (Black History Month Festival, etc.) |
| Las Vegas | https://www.visitmesquite.com/ | Mesquite event calendar (Hot Air Balloon Festival) |
| Las Vegas | https://www.rvsupershows.com/ | Las Vegas RV & Overland Show (public consumer show) |
| Las Vegas | https://dicetowerwest.com/ | Dice Tower West board game convention (Westgate) |
| Las Vegas | https://www.barandrestaurantexpo.com/ | Bar & Restaurant Expo, LVCC (industry) |
| Las Vegas | https://www.amusementexpo.org/ | Amusement Expo International, LVCC (industry) |
| Las Vegas | https://eventing.ing/ | Eventbrite mirror; open the linked Eventbrite page and use that as source |
| Cedar City | https://www.rubysinn.com/winter-activities/ | Bryce Canyon Winter Festival dates |
| Cedar City / Salt Lake City | https://charity.pledgeit.org/POLARPLUNGEUT | Special Olympics Utah Polar Plunge series (all Utah stops) |
| Salt Lake City | https://nhmu.utah.edu/events | Natural History Museum of Utah (DinoFest) |
| Phoenix | https://www.phxfoodfair.com/ | Phoenix Food Fair (Lunar New Year edition, Tempe) |
| Phoenix | https://www.scottsdaleshow.com/ | Scottsdale Arabian Horse Show & Shopping Expo |
| Los Angeles | https://www.lachinesechamber.org/events | Golden Dragon Parade (Chinese Chamber of Commerce LA) |
| San Diego | https://www.sandiegoalphas.com/mlk-parade | Official San Diego MLK Parade organizer page (use over dosd.com) |
| Lake Havasu City | https://havasuhappens.com/coming-up/ | Local aggregator with dated listings (car meets, rodeo, swap meets); confirm with organizer when possible |
| Lake Havasu City | https://callingallcontestants.com/ | Q's & Brews Bighorn BBQ (KCBS state championship) details |
| Hurricane | https://southernutahhomeshow.com/ | Southern Utah Home Show (Legacy Park) |
| All | https://bbqdb.co/events | BBQ competition aggregator (KCBS, FBA, LFCA); confirm on organizer page |

Notes from 2026-12-13 (scheduled refresh): No dead sources removed. Southern Utah Home Show moved from Jan 22–24 to Feb 19–20, 2027 (fixed). San Diego MLK Parade: the organizer (sandiegoalphas.com) now lists Sat Jan 16, 10am on Sixth Ave in Balboa Park; dosd.com still shows Sun Jan 17 at Waterfront Park (fixed to the organizer's date). The Henderson YMCA "Rise Against Hunger MLK Day" page in search results is Henderson, NC, not NV; skip it. LA Golden Dragon Parade Feb 13 confirmed on lachinesechamber.org. Lee's Family Forum calendar is mostly pro/minor-league sports; skip.

## Added 2026-12-16 (Dec 16, 2026 scheduled refresh)

| City | Source | Notes |
|---|---|---|
| Henderson | https://www.meetup.com/henderson-libraries/events/ | Henderson Libraries Meetup group (Friends of Henderson Libraries craft markets); loads when the library site 403s |
| Henderson | https://www.eventeny.com/events/martin-luther-king-celebration-36996/ | City of Henderson MLK Celebration at Water Street (Eventeny host page lists the city's Water Street events) |
| Las Vegas | https://www.intlsurfaceevent.com/ | TISE, Mandalay Bay (industry) |
| Las Vegas | https://www.affiliatesummit.com/west | Affiliate Summit West, Caesars Forum (industry) |
| Las Vegas | https://manifestvegas.com/ | Manifest supply chain show, The Venetian (industry) |
| Las Vegas | https://www.wppiexpo.com/ | WPPI photography conference & expo, Rio (convention) |
| Las Vegas | https://lvcvaexpresscatering.ezplanit.com/ | LVCC show list from the LVCVA catering portal (dates for every LVCC show) |
| Las Vegas | https://southernnevadabeaglerescue.com/category/events/ | SNBRF Chili Cook-Off and rescue fundraisers |
| Las Vegas | https://www.cardshowtimes.com/nevada/las-vegas/ | Card show listings (Compass Card Show); confirm with organizer when possible |
| Las Vegas | https://imomalv.com/index.php/retail-tickets/ | International Market of Miniature Artisans public show, Gold Coast |
| Las Vegas | https://motorevents.net/ | Car meet aggregator (Espresso and Exotics, Boca Park); confirm with organizer when possible |
| Las Vegas | https://www.ccwetlandspark.com/ (monthly PDF program guide on clarkcountynv.gov) | Wetlands Park programs and gallery exhibits |
| Boulder City | https://www.bouldercity.com/ | Boulder City Review community news (Dam Short Film Festival venue/dates) |
| Boulder City | https://damshortfilm.org/ | Dam Short Film Festival (curl returns almost nothing; use search/news) |
| St. George | https://stgeorgedirect.com/events/ | Southern Utah community calendar with organizer links |
| St. George | https://kayentaarts.org/february-art-festival/ | Kayenta February Art Festival (Ivins) and Kayenta Arts series |
| St. George | https://washingtonutah.gov/recreation/dogtownraces | Dogtown Races (Washington City) |
| Cedar City | https://www.brianhead.com/events/ | Brian Head Resort events (NYE torchlight, Ski with Santa, passholder days). Official source for the NYE fireworks |
| Cedar City | https://cedarcitymusicarts.org/currentseason/ | Cedar City Music Arts concert season (Heritage Theater); paid concerts, usually skip |
| Kingman | https://parks.mohave.gov/fairgrounds/ | Mohave County Fairgrounds calendar (Treasure Market monthly, reptile expo, gun show) |
| Laughlin | https://www.bullheadcity.com/calendar/ | Chamber calendar; individual event pages load (Santa's Last Stops, farmers markets) |
| Phoenix | https://azmatsuri.org/ | Arizona Matsuri (Feb, Steele Indian School Park) |
| Phoenix | https://www.lostdutchmandays.org/events-2/ | Lost Dutchman Days rodeo & carnival (Apache Junction) |
| Los Angeles | https://www.alhambralunarnewyear.com/ | Alhambra Lunar New Year Festival |
| San Diego | https://sdstreetfairs.com/ | San Diego street fair listings (SD Chinese New Year Fair, CCBA); organizer sdcny.org |
| San Diego | https://www.gaslampevent.com/events/ | Gaslamp Mardi Gras (bar-crawl style; skipped) |
| Salt Lake City | https://www.utahboatshow.com/tickets-2/ | Utah Boat Show (Mountain America Expo Center) |
| Salt Lake City | https://www.utahrvshow.com/tickets-2/ | Utah Sportsman's, Vacation & RV Show |

Notes from 2026-12-16 (scheduled refresh): No dead sources removed. Real 404s this run: neonmuseum.org/whats-on/ (use neonmuseum.org), foreverandcompany.ticketspice.com root, vegaslatest.com/calendar/, sandiego.gov/event/, summerlin.com/event, and the eventbrite.com/o/little-saigon-san-diego organizer page; the events using them stay listed until their dates pass. Most other failures are known bot blocks (403/520/timeouts). kingmanarena.com is Kingman, KANSAS (again showed up in search results with a youth rodeo); don't use it. Boulder City chamber feed (bouldercitysbest.com) lists the Dam Short Film Festival on Feb 14 at the Elaine K. Smith Building, but the festival society and Boulder City Review say Feb 17–21 at the Historic Boulder Theatre (used those). Legacy Park's page still shows the Southern Utah Home Show on Jan 22–24; the organizer site says Feb 19–20 (kept). Kingman Treasure Market hours are 10am–4pm per the fairgrounds calendar (fixed from 9am) and it is monthly. Brian Head NYE source switched to brianhead.com (official, 6–7pm). Utah State Parks API is flooded with daily light-show entries; use per-park searches. Parade of Homes (St. George) has no single address, so it has no map pin.

## Added 2026-12-20 (Dec 20, 2026 scheduled refresh)

| City | Source | Notes |
|---|---|---|
| Henderson | https://www.cityofhenderson.com/?navid=1786 | City of Henderson official Special Events hub listing Water Street, park, pool, and senior facility events. |
| Henderson | https://www.cityofhenderson.com/?navid=1794 | City of Henderson Public Art and Galleries page listing free exhibitions at Henderson City Hall on Water Street. |
| Henderson | https://familyfun.vegas/ | Local family and community events calendar covering Henderson and Las Vegas parks, markets, and seasonal events. |
| Las Vegas | https://exhibitorly.com/blog/las-vegas-convention-calendar | Month-by-month 2027 Las Vegas trade show and convention calendar across LVCC, Venetian Expo, and Mandalay Bay. |
| Las Vegas | https://www.nabshow.com/ | Official NAB Show site (LVCC, April 2027). |
| Las Vegas | https://pizzaexpo.pizzatoday.com/about-the-show/ | Official International Pizza Expo site (LVCC, April 2027). |
| Las Vegas | https://www.discoverisc.com/west/en-us.html | Official ISC West site (Venetian Expo, April 2027). |
| Las Vegas | https://signexpo.org/ | Official ISA International Sign Expo site (Mandalay Bay, March–April 2027). |
| Las Vegas | https://iwceexpo.com/ | Official International Wireless Communications Expo site (LVCC North Hall, March 2027). |
| Las Vegas | https://www.aaos.org/annual/ | Official AAOS Annual Meeting site (Venetian Expo, March 2027). |
| Las Vegas | https://bellagio.mgmresorts.com/en/entertainment/conservatory-botanical-garden.html | Official Bellagio Conservatory & Botanical Gardens page with exact 2027 seasonal and Lunar New Year display dates. |
| Las Vegas | https://tickets.thefoat.com/ | The FOAT ticketing portal listing Las Vegas car, bike, truck, and lowrider shows. |
| Boulder City | https://www.boulderrailroadmuseum.org/events/ | Nevada State Railroad Museum Boulder City events calendar (Santa Train, North Pole Express, Story Time Trains). |
| Boulder City | https://sunrisemtb.com/ | Sunrise MTB / Bootleg Canyon Winter Gravity Series official home for Jan/Feb/Mar 2027 mountain bike races at Bootleg Canyon. |
| Boulder City | https://www.bouldercityartguild.com/ | Boulder City Art Guild gallery, workshops, and fine art exhibitions. |
| Boulder City | https://www.halfmarathons.net/races/lake-mead-marathon-half-marathon-10k-5k/ | Half Marathon Guide listing for Lake Mead Marathon, Half Marathon, 10K & 5K in Boulder City. |
| St. George | https://cms3.revize.com/revize/stgeorge/Spring%20Guide%202027.pdf | City of St. George Parks & Community Services official Spring 2027 program & special events guide PDF |
| St. George | https://roamwildmarket.com/ | Roam Wild Market monthly seasonal market & food fest series in Historic Downtown St. George (Oct–Mar) |
| St. George | https://stgeorgehomeexpo.com/ | St. George Home Expo at Dixie Convention Center (free admission) |
| St. George | https://pinnersconference.com/pages/st_george | Pinners Conference & Expo St. George at Dixie Convention Center |
| St. George | https://southernutahartguild.com/red-cliff-gallery/ | Red Cliff Gallery (Southern Utah Art Guild) rotating free art exhibitions |
| Cedar City | https://www.brianhead.com/wp-json/tribe/events/v1/events | Brian Head Resort Tribe Events JSON API — Ski with a Ranger, themed night skiing, holiday events, Every Kid Outdoors Snow Day |
| Cedar City | https://www.duckcreekvillageinn.com/cedar-city-events | Curated Cedar City & Iron County regional events calendar |
| Zion / Springdale | https://www.zionlodge.com/activities-amenities/events/ | Zion National Park Lodge seasonal holiday and special events |
| Zion / Springdale | https://www.vacationraces.com/zion-half | Vacation Races Zion Half Marathon & Springdale Town Park Pre-Race Expo |
| Zion / Springdale | https://www.visitsouthernutah.com/balloons-and-tunes-roundup/ | Visit Southern Utah / Kane County tourism events (East Zion corridor, Balloons and Tunes Roundup) |
| Zion / Springdale | https://www.doi.gov/pressreleases/interior-department-announces-2027-fee-free-days-national-parks-us-residents | U.S. Dept. of the Interior 2027 National Park Service Fee-Free Days official announcement |
| Hurricane | https://rockymountaingunshow.com/ | Rocky Mountain Gun Show official schedule (includes Legacy Park, Hurricane) |
| Hurricane | https://washco.libcal.com/rss.php?cid=9128&m=month | Washington County Library System (Utah) LibCal RSS feed for Hurricane Branch (also cid=9133 Springdale, cid=9127 St. George) |
| Laughlin | https://www.trumba.com/events-calendar/az/bullhead-city/mohave/county/library/events/bullheadcity | Mohave County Library Bullhead City Branch official Trumba calendar (free workshops, youth STEAM, community events) |
| Laughlin | https://www.2xmonstertrucks.com/upcoming-events/mohave-valley-az-2027 | 2X Monster Trucks Live at Mohave Valley Raceway (family motorsports events near Bullhead City/Laughlin) |
| Laughlin | https://gunshowtrader.com/gun-shows/bullhead-firearms-show/ | Bullhead Gun Show at Bullhead City Chamber of Commerce (Feb & Nov dates) |
| Laughlin | https://wonbassevents.com/pages/winter-open-at-clear-lake-details | WON BASS Mohave Open at Katherine Landing Marina (Lake Mohave tournament launch & public weigh-ins) |
| Kingman | https://www.trumba.com/events-calendar/az/kingman/mohave/county/library/events/kingman | Mohave County Library Kingman Branch official Trumba calendar (free crafts, kids clubs, community events) |
| Kingman | https://www.kingmanchamber.com/first-fridays | Kingman Area Chamber Downtown First Fridays (Apr–Nov) and community calendar |
| Lake Havasu City | https://business.havasuchamber.com/main-calendar | Lake Havasu Area Chamber of Commerce main calendar (Winterfest, Parade of Homes & Havasu Living Expo) |
| Lake Havasu City | https://www.trumba.com/events-calendar/az/lake-havasu-city/mohave/county/library/events/havasu | Mohave County Library Lake Havasu City Branch official Trumba calendar (LEGO League, FOL Book Nook Sales, seminars) |
| Lake Havasu City | https://www.havasuhotrodz.com/ | Havasu Hot Rodz annual classic car & hot rod show (Feb, Rotary Park & McCulloch Blvd) |
| Phoenix | https://www.phoenixmag.com/2026/12/10/festivals-events-in-2027/ | PHOENIX magazine annual 2027 Valley festivals & events roundup |
| Phoenix | https://maricopacountyhomeshows.com/attend/ | Maricopa County Home & Garden Show at Arizona State Fairgrounds |
| Phoenix | https://heard.org/event/hoop/ | Heard Museum World Championship Hoop Dance Contest (Feb) |
| Phoenix | https://concoursinthehills.org/ | Concours in the Hills charity collector car show at Fountain Park (Feb) |
| Phoenix | https://fhchamber.com/artfairs-faqs-copy/ | Fountain Hills Chamber Fountain Festival of Fine Arts & Crafts (Feb & Nov) |
| Phoenix | https://taiyoucon.com/ | Taiyou Con anime convention & Japanese festival at Mesa Convention Center (Feb) |
| Phoenix | https://www.azoutdoorexpo.com/ | Arizona Boat, RV, Off-Road & Outdoor Expo at Phoenix Convention Center (Feb) |
| Phoenix | https://devourphoenix.com/ | Devour Culinary Classic at Desert Botanical Garden (Feb) |
| Phoenix | https://arizonafineartexpo.com/ | Arizona Fine Art Expo in Scottsdale (Jan–Mar) |
| Phoenix | https://www.chandleraz.gov/connection-and-impact/lunar-new-year-festival | City of Chandler Lunar New Year Festival |
| Salt Lake City | https://www.visitsaltlake.com/salt-palace-convention-center/attend/facility-events-calendar/ | Official Salt Palace Convention Center facility events calendar (StoryCon, Western Hunting Expo, RootsTech, FanX) |
| Salt Lake City | https://www.fleamarketslc.com/ | Urban Flea Market at The Gateway (monthly indoor/outdoor vintage and craft market) |
| Salt Lake City | https://autorama.com/attend/salt-lake-city/ | Salt Lake City Autorama at Mountain America Expo Center (annual Feb custom car show) |
| Salt Lake City | https://huntexpo.com/daily-schedule/ | Western Hunting & Conservation Expo at Salt Palace Convention Center |
| Salt Lake City | https://hawkwatch.org/events/ | HawkWatch International raptor meet-and-greets and nature programs in Salt Lake City |
| San Diego | https://www.delmarfairgrounds.com/location/exhibit-hall | Del Mar Fairgrounds Exhibit Hall official event schedule (motorcycle, tattoo, cat/dog shows, Gem Faire, Bridal Bazaar) |
| San Diego | https://sandiegomuseumcouncil.org/specials/museum-month/ | San Diego Museum Month (annual February half-price museum pass across 70+ venues) |
| San Diego | https://www.sandiegobirdfestival.org/ | San Diego Bird Festival (annual February birding festival with free weekend community days) |
| San Diego | https://www.cnmf.org/events | Cabrillo National Monument Foundation events (Whale Watch Festival, bird walks) |
| San Diego | https://www.littleitalysd.com/events/mercato | Little Italy Mercato Farmers' Market (San Diego County's largest Saturday & Wednesday farmers market) |
| Los Angeles | https://www.laconventioncenter.com/events/all | Official Los Angeles Convention Center upcoming events calendar |
| Los Angeles | https://fairplex.com/upcoming-events/ | Pomona Fairplex official upcoming events (Grand National Roadster Show, expos, fairs) |
| Los Angeles | https://www.pomonaswapmeet.com/ | Pomona Swap Meet & Classic Car Show at Fairplex |
| Los Angeles | https://www.longbeachantiquemarket.com/ | Long Beach Antique Market (monthly 3rd-Sunday flea market at Veterans Stadium) |
| Los Angeles | https://la.smorgasburg.com/ | Smorgasburg LA weekly Sunday open-air food market at ROW DTLA |
| Los Angeles | https://expositionpark.ca.gov/events/ | Exposition Park official events calendar (SoCal Museums Free-for-All, NHM & park events) |
| Los Angeles | https://firecracker10k.org/ | Annual L.A. Chinatown Firecracker Lunar New Year run & festival |

Notes from 2026-12-20 (scheduled refresh): No dead sources removed. Added 2027 NPS Fee-Free Days (Presidents' Day Feb 15 free at Zion and Bryce Canyon). Fixed 2 exact duplicates (Henderson Winter Solstice at Bird Viewing Preserve; Las Vegas Rock Rink at Downtown Summerlin), Henderson Upscale Craft Sale date (Jan 2), St. George Dragon's Tail Stair Climb (Jan 15–16), Cedar City Frontier Homestead Storytime Tuesday (extended through Mar 9), Zion daily Ranger Program (extended through Feb 12), Hurricane Sand Hollow Trivia URL, Laughlin Showdown Super Show (2 days, Feb 27–28), and Kingman 75th Anniversary venue/time (Beale St, 5–8 PM).

## Added 2026-12-23 (Dec 23, 2026 scheduled refresh)

| City | Source | Notes |
| --- | --- | --- |
| Las Vegas | https://bbqunited.com/ | BBQ United / BBQ World Cup & Expo (Apr 8–11, 2027 behind The LINQ & High Roller) |
| Las Vegas | https://farmersmarket.vegas/ | Las Vegas, Henderson & Summerlin weekly farmers market directory |
| Las Vegas | https://files.lasvegasnevada.gov/cultural-affairs/Cultural-Brochure.pdf | City of Las Vegas Cultural Affairs brochure (free Lunchtime Concert Series at Civic Center) |
| Las Vegas | https://vegasconventioncalendar.com/venues/las-vegas-convention-center/ | Secondary LVCC trade-show lookup (always verify on official organizer/LVCC site) |
| Las Vegas | https://exhibitionschedule.net/en/lasvegasconventioncenter | Secondary LVCC schedule lead (confirm on official organizer site) |
| Boulder City | https://bcnv.org/calendar.aspx | Official City of Boulder City CivicEngage calendar |
| Boulder City | https://rungroop.com/event/the-bootleg-boogie | Bootleg Boogie trail race listing (links to UltraSignup) |
| Laughlin | https://www.bullheadcityaz.gov/recreation-culture/recreation-programs-and-sports/fun-fridays/ | Official City of Bullhead City Parks & Recreation Fun Fridays (free weekly family program) |
| Lake Havasu City | https://lakehavasugms.com/blogs | Lake Havasu Gem & Mineral Society events (meetings, lapidary & cabochon classes) |
| Kingman | https://portal.clubrunner.ca/1699/ | Kingman Route 66 Rotary Club events (annual Kingman Festival of the Arts & community events) |
| St. George | https://sgcity.org/bookclub | St. George Museum of Art monthly free book club |
| St. George | https://www.movingutah.com/local/southern-utah/washington/events-calendar/ | Washington / Southern Utah farmers market & monthly event guide (secondary lead) |
| Cedar City | https://visitcedarcity.com/ | Official Visit Cedar City (Iron County Tourism) events directory |
| Hurricane | https://www.movingutah.com/local/southern-utah/hurricane/events-calendar/ | Hurricane Utah monthly community calendar lead (confirm with organizer) |
| Phoenix | https://fabulousarizona.com/event/a-taste-of-az-food-drink-festival/ | Fabulous Arizona local food & drink event listings |
| Phoenix | https://azfandom.org/azcons2027.html | Arizona 2027 fan/comic/gaming convention directory |
| Phoenix | https://www.americanfenceassociation.com/fencetech/travel | FENCETECH 2027 official convention page (Phoenix Convention Center) |
| Phoenix | https://localfirstaz.com/upcoming-vendor-opportunities/ | Local First Arizona market & festival calendar |
| Salt Lake City | https://services.slcpl.org/ | Salt Lake City Public Library events calendar |
| Salt Lake City | https://www.utahgreen.org/conference-committee | Utah Nursery & Landscape Association (Utah Green Industry Conference & Trade Show) |
| Salt Lake City | https://www.sportsexpos.com/attend/saltlakecity/ | International Sportsmen's Exposition (Salt Lake City outdoor expo at Mountain America Expo Center) |
| San Diego | https://sandiego.librarymarket.com/ | San Diego Public Library events calendar (free family & community programs) |
| San Diego | https://www.artwalksandiego.org/missionfed/ | ArtWalk San Diego (Mission Fed ArtWalk & fine art festivals) |
| San Diego | https://www.westconference.org/West27/Public/Content.aspx?ID=123773 | WEST 2027 official naval/sea-services convention page (SDCC) |
| San Diego | https://thevendorcall.com/socal/san-diego/ | San Diego maker, craft fair & night market directory (verify with organizer) |
| Los Angeles | https://www.laac.com/hotel/los-angeles-convention-center-events/ | Secondary LACC upcoming events summary (verify on laconventioncenter.com) |
| Los Angeles | https://www.kokoquest.com/tradeshows/venue/los-angeles-convention-center | Secondary LACC trade-show calendar (verify on official site) |

Notes from 2026-12-23 (scheduled refresh): No dead sources removed from SOURCES.md (visitstgeorge.com/events/ returns 404 and is not in SOURCES.md; washcolibrary.org PDF is Washington County, Maryland, not Utah). Added 29 new verified events across Las Vegas, Henderson, Boulder City, Laughlin/Bullhead City, Lake Havasu City, St. George/Washington, Phoenix, Salt Lake City, San Diego and Los Angeles, including 75th Annual Laveen BBQ (free, Feb 20), BBQ World Cup & Expo (Apr 8–11), Westwood Village Lunar New Year (Feb 13), Henderson Water Street Army Street Farmers Market, Valley of Fire Volunteer-Led First Day Hikes, Old LV Mormon Fort year-end bird walk (Dec 31, not Jan 1), and 13 convention/expo shows. Promoted Gloria Molina Grand Park's NYELA (LA), 17th San Diego Lunar New Year Festival (SD, replacing past Bay Parade of Lights), The Bootleg Boogie (Boulder City, replacing past Santa Train), 11th Annual Utah Farm & Food Conference (Cedar City), and 75th Annual Laveen BBQ (Phoenix, temporarily rotating Matsuri Feb 27–28). Verified The Farm Zion Christmas closing date stays Dec 31 (SGWOM listed Dec 30), and Iron County Hobby Hop stays Jan 27 (Iron County Today confirms). Verified Springdale's "3rd Annual Groundhog 5K" in search results is Springdale, AR, not UT (skipped).

## Added 2026-12-27

| City | URL | Notes |
| --- | --- | --- |
| Henderson | https://www.hdplfriends.org/ | Friends of Henderson Libraries book sales and fundraising events |
| Henderson | https://www.nvartscouncil.org/events/ | Nevada Arts Council statewide arts and cultural events calendar, including Henderson |
| Henderson | https://www.mojavebrewing.com/ | Mojave Brewing Company on Water Street; hosts community workshops |
| Las Vegas | https://www.lasvegasnvmuseum.org/upcoming-events/ | Nevada State Museum Las Vegas events |
| Las Vegas | https://everyday.vegas/events/ | Everyday.Vegas local events calendar |
| Las Vegas | https://www.visitlasvegas.com/cfp2027/events/ | Visit Las Vegas 2027 College Football Playoff events |
| Las Vegas | https://kingweeklasvegas.com/ | King Week Las Vegas MLK parade and celebration |
| St. George | https://www.dupstgeorge.org/ | McQuarrie Memorial Pioneer Museum talks and events |
| St. George | https://www.stgeorgeopera.com/ | St. George Opera season |
| St. George | https://artstozion.org/utahevents/ | Arts to Zion Southern Utah events calendar |
| Cedar City | https://www.cedarcitychamber.org/events-calendarcc2fb477 | Cedar City Chamber of Commerce events calendar |
| Cedar City | http://www.festivalcityfarmersmarket.com/calendar.html | Festival City Farmers Market calendar |
| Cedar City | https://utfarmconference.org/farmers-market | Utah Farm & Food Conference farmers market |
| Boulder City | https://bclibrary.org/ | Boulder City Library programs |
| Boulder City | https://www.bouldercitychamber.com/ | Boulder City Chamber of Commerce events |
| Boulder City | https://harmonyhandbells.com/festival/ | Harmony Handbells festival in Boulder City |
| Laughlin | https://coloradoriverhistoricalsociety.org/events/ | Colorado River Museum lectures and workshops in Bullhead City |
| Laughlin | https://edgewater-casino.com/events | Edgewater Laughlin events calendar |
| Laughlin | https://iasca.com/event/3x-laughlin-nv-the-showdown-super-show-presented-by-kicker/ | IASCA Showdown Super Show in Laughlin |
| Zion / Springdale | https://www.zarts.org/ | Z-Arts (Zion Canyon Arts and Humanities Council) events |
| Zion / Springdale | https://www.kanabchamber.org/ | Kanab Area Chamber of Commerce |
| Zion / Springdale | https://www.torreyhouse.org/ | Torrey House Press writing workshops and literary events in Springdale |
| Hurricane | https://www.southernutahmarket.com/ | Southern Utah Market pop-up markets in Hurricane |
| Hurricane | https://hurricane.utah.gov/424/Events | Hurricane City official events page |
| Hurricane | https://digpaddlesports.com/ | DIG Paddlesports Hurricane outdoor events, including its polar plunge |
| Kingman | https://kingmanfarmersmarket.com/ | Kingman Farmers Market |
| Kingman | https://kingmanarts.org/ | Kingman Arts events |
| Kingman | https://www.soundsofkingman.com/ | Sounds of Kingman music and history programs |
| Lake Havasu City | https://havasutogether.com/nightmarket/ | Havasu Together monthly night market |
| Lake Havasu City | https://thedirtexpo.com/pages/dirt-expo-havasu | DIRT EXPO Havasu official event |
| Lake Havasu City | https://havasuballoonfestival.com/ | Havasu Balloon Festival & Fair official site |
| Phoenix | https://aznps.com/events/ | Arizona Native Plant Society hikes and events |
| Phoenix | https://www.nativehealthphoenix.org/event/indigenous-market-2-2027 | NATIVE HEALTH Phoenix Indigenous community markets |
| Phoenix | https://www.downtowntempe.com/events/ | Downtown Tempe events |
| Salt Lake City | https://www.maximumcardshow.com/ | Maximum Card Show trading card events |
| Salt Lake City | https://www.storycon.org/ | StoryCon Salt Lake City writers conference |
| Salt Lake City | https://www.jurassicquest.com/upcoming-events | Jurassic Quest touring family expo |
| San Diego | https://www.portofsandiego.org/events | Port of San Diego waterfront events |
| San Diego | https://mcasd.org/events | Museum of Contemporary Art San Diego events |
| San Diego | https://sandiegocat.org/ | San Diego cat show |
| Los Angeles | https://nhm.org/calendar | Natural History Museum of Los Angeles County calendar |
| Los Angeles | https://otbla.com/events/ | OTBLA Los Angeles events calendar |
| Los Angeles | https://pasadenacomiccon.com/ | Pasadena Comic Convention |

Notes from 2026-12-27 (scheduled refresh): Removed sources returning 404: https://www.mohavecountylibrary.us/2026-holiday-events/, https://vegaslatest.com/calendar/, https://www.sandiego.gov/event/, https://foreverandcompany.ticketspice.com/, https://www.eventbrite.com/o/little-saigon-san-diego. Replaced broken Neon Museum and Downtown Summerlin event pages with their working homepages. Other failures (403, 5xx, timeouts) were kept because they do not show that a source is dead.


## Added 2026-12-30


| City | URL | Notes |
| --- | --- | --- |
| Henderson | https://www.ccohenderson.com/calendar | Community Church of Henderson events calendar |
| Henderson | https://www.greenvalleygardeners.com/whatwedo.html | Green Valley Gardeners meetings and gardening activities |
| Henderson | https://heritageatcadence.com/connecting/ | Heritage at Cadence neighborhood activities |
| Henderson | https://www.getoutgarage.com/events/cars-and-coffee/nv | Cars & Coffee meetups in Nevada |
| Las Vegas | https://www.acclv.com/events.html | Asian Culture Center of Las Vegas events |
| Las Vegas | https://www.urbanchamber.org/community-calendar | Urban Chamber of Commerce community calendar |
| Las Vegas | https://www.desertlovelv.org/events | Desert Love Native Plants talks and events |
| Las Vegas | https://www.baclv.net/ | British Auto Club of Las Vegas drives and events |
| St. George | https://www.dixiequiltguild.com/our-guild/ | Dixie Quilt Guild meetings and shows |
| St. George | https://encircletogether.org/locations/st-george | Encircle St. George free community programs |
| Cedar City | https://cedarcitytrailblazers.com/ | Cedar City Trail Blazers guided trail rides and events calendar |
| Cedar City | https://www.cedarcityartscouncil.org/ | Cedar City Arts Council arts events and resources |
| Cedar City | https://www.ironcountyut.gov/parks | Iron County Parks & Recreation |
| Boulder City | https://bouldercitycruisin.com/ | Boulder City Cruisin Association car shows |
| Boulder City | https://bouldercityhistoryandartsfoundation.com/ | Boulder City History and Arts Foundation events |
| Boulder City | https://boulder-city-friends-of-the-library.square.site/ | Boulder City Friends of the Library events and book sales |
| Laughlin | https://www.bullheadareachamber.com/events | Bullhead Area Chamber of Commerce events calendar |
| Laughlin | https://laughlinchurch.com/ | Laughlin Community Church events |
| Laughlin | https://www.laughlinrotary.org/ | Rotary Club of Laughlin programs and community projects |
| Zion / Springdale | https://www.zionpark.com/events | Zion Canyon Visitors Bureau events in Springdale and Zion Canyon |
| Zion / Springdale | https://kanabcenter.com/upcoming-events/ | Kanab Center upcoming events and conventions |
| Zion / Springdale | https://littlehollywoodwildwestfest.com/ | Little Hollywood Wild West Fest in Kanab |
| Hurricane | https://sandhollowresort.com/upcoming-events/ | Sand Hollow Resort upcoming events |
| Hurricane | https://www.laverkin.gov/calendar | La Verkin City calendar, near Hurricane (403 to direct fetch; found via web search) |
| Kingman | https://historyisourthing.org/ | Mohave County Historical Society museum and history programs |
| Kingman | https://www.historic66az.com/events/ | Historic Route 66 Association of Arizona events, including Kingman |
| Kingman | https://66fest.com | Kingman Route 66 Fest official site |
| Lake Havasu City | https://havasuclassics.com/upcoming-events | Havasu Classics upcoming events |
| Lake Havasu City | https://www.lakehavasuastronomy.org/ | Lake Havasu Astronomy Club meetings and stargazing |
| Lake Havasu City | https://lakehavasuyachtclub.net/events | Lake Havasu Yacht Club events |
| Phoenix | https://www.royalpalmneighborhoodphx.com/events | Royal Palm Neighborhood events |
| Phoenix | https://www.arizonacenter.com/ | Arizona Center markets and community events |
| Phoenix | https://azclassicthunderbirds.org/events/ | AZ Classic Thunderbird Club meetings and events |
| Salt Lake City | https://avenuescouncil.org/news-events/ | Greater Avenues Community Council news and events |
| Salt Lake City | https://www.culturalcelebration.org/events | Utah Cultural Celebration Center event calendar |
| Salt Lake City | https://bmcutah.org/lucas-calendar/ | British Motor Club of Utah calendar |
| San Diego | https://www.jaclsandiego.org/events | San Diego JACL community events |
| San Diego | https://sandiegofloral.org/calendar | San Diego Floral Association event calendar |
| San Diego | https://www.worldbeatcenter.org/calendar/list/ | WorldBeat Center cultural events calendar in Balboa Park |
| Los Angeles | https://dlanc.com/calendar/ | Downtown Los Angeles Neighborhood Council calendar |
| Los Angeles | https://www.lacommons.org/events | LA Commons community events |
| Los Angeles | https://cal-rods.org/Calendar?EventViewMode=1&EventListViewMode=1 | CAL-RODS Car Club calendar |
| St. George | https://shopsouthernutah.com/events | Shop Southern Utah community events calendar |
| Hurricane | https://coa.washco.utah.gov/hurricane/ | Hurricane Senior Citizen Center activities |


Notes from 2026-12-30 (scheduled refresh): Added 22 verified events and removed 11 past or cancelled events. Corrected inaccurate Bullhead City coordinates and removed a cancelled Spring Mountain Ranch hike. No dead sources were removed from the active source list; blocked or temporarily failing sources were kept.

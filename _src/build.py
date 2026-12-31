#!/usr/bin/env python3
"""Builds the UTS Service site: plain static pages, one folder per URL.
Run from the repo root:  python3 _src/build.py
Two switches matter at launch:
  BASE      the address the site lives at (change to https://utsservice.ca when it moves there)
  INDEXABLE False while this is a preview, True the day it becomes the real site
"""
import os, json, html
from articles import ARTICLES, CALL_NOTES, GROUPED
from specialties import SPECIALTIES
from commercial import EXTRA, GROUPS, SUMMARY, RELATED, FIELD_GUIDES
from resources import MAINTENANCE, GUIDES, AREA_NOTES

BASE = 'https://www.utsservice.ca'
INDEXABLE = True
JOBBER = 'https://clienthub.getjobber.com/client_hubs/6c2a5043-8d20-4ca8-a7c5-82753914a5b7/public/work_request/new?source=social_media'  # no longer linked
# Web3Forms access key: get one at web3forms.com for the inbox that should receive requests
W3F_KEY = 'f8b0cff3-5d5b-40ea-9d48-481d79aeeeb8'
PHONE, PHONE_TEL = '+1 647-676-4408', '+16476764408'
EMAIL = 'Admin@utsservice.ca'
MAPS = 'https://maps.app.goo.gl/TbrvcE7bR3gVnLHUA'
SRC = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(SRC)
rd = lambda n: open(os.path.join(SRC, n), encoding='utf-8').read()
e = html.escape
KICK = '<svg viewBox="0 0 34 20" aria-hidden="true"><path d="M1 19V1h14v18M19 19V1h14v18"/></svg>'

# Each area highlights a different example of the work listed in its directory.
AREA_FOCUS = {
    'toronto': ('Commercial doors and access control in Toronto',
        'Book automatic door repair, apartment intercom service or commercial rekeying in Toronto, including North York, Scarborough and Etobicoke.',
        'access-control', 'Apartment intercom or buzzer service', 'If visitors can call upstairs but the lobby door stays locked, describe what happens after the resident presses release.'),
    'peel': ('Storefront and commercial door repair in Peel',
        'Arrange storefront glass repair, entrance door service and lock replacement for shops and commercial buildings in Mississauga, Brampton and Caledon.',
        'glass', 'Storefront glass repair', 'Identify the affected shop unit and whether the glass sits in the door or a fixed panel beside it.'),
    'york': ('Automatic doors and building access in York Region',
        'Request automatic door service and key fob access control for condos and offices in Vaughan, Markham, Richmond Hill and across York Region.',
        'automatic-doors', 'Automatic door opener repair', 'For a two-door lobby, tell us whether the street door or the inner door fails to open and which control visitors use.'),
    'durham': ('Commercial door repair and hardware in Durham',
        'Arrange door closer repair, exit hardware installation and commercial locksmith service in Pickering, Ajax, Whitby, Oshawa and across Durham Region.',
        'door-repair', 'Commercial door closer repair', 'If the entrance slams, tell us whether it happens on every use or only when another door opens nearby.'),
    'halton': ('Storefronts and automatic doors in Halton Region',
        'Plan storefront installation, commercial glass repairs or an automatic entrance upgrade in Burlington, Oakville, Milton or Halton Hills.',
        'storefront', 'Plan a storefront installation', 'For a retail renovation, identify which parts of the entrance will stay and how customers will enter during the work.'),
    'southern-ontario': ('Commercial doors and hardware beyond the GTA',
        'Request door hardware supply or installation for commercial sites in Hamilton, Barrie, Guelph and Kitchener-Waterloo. Confirm scheduling by site address.',
        'hardware-supply', 'Request a hardware supply quote', 'For a multi-site order, group parts by building and door number. Indicate which locations also need installation.'),
}

REGIONS = [
 ('toronto', 'Toronto', ['Toronto', 'North York', 'Scarborough', 'Etobicoke'],
  'Toronto is home base. Our shop is at 50 Alness St in North York, so buildings across the city are close by.'),
 ('peel', 'Peel Region', ['Brampton', 'Mississauga', 'Caledon'],
  'We work across Peel Region, from Mississauga and Brampton up to Caledon.'),
 ('york', 'York Region', ['Vaughan', 'Markham', 'Richmond Hill', 'Aurora', 'Newmarket', 'East Gwillimbury', 'Georgina', 'King', 'Whitchurch-Stouffville'],
  'York Region starts just north of our shop. We cover all nine of its municipalities, from Vaughan and Markham up to Georgina.'),
 ('durham', 'Durham Region', ['Pickering', 'Ajax', 'Whitby', 'Oshawa', 'Clarington', 'Uxbridge', 'Scugog', 'Brock'],
  'East of Toronto, we cover all eight Durham municipalities, from Pickering and Ajax through Oshawa to Clarington and north to Brock.'),
 ('halton', 'Halton Region', ['Burlington', 'Oakville', 'Milton', 'Halton Hills'],
  'West of the city, we cover Oakville, Burlington, Milton and Halton Hills.'),
 ('southern-ontario', 'Beyond the GTA', ['Hamilton', 'Barrie', 'Guelph', 'Cambridge', 'Kitchener', 'Waterloo', 'St. Catharines', 'Niagara Falls', 'Brantford'],
  'For building owners and brands with sites outside the GTA, we travel to Hamilton, Niagara, Kitchener-Waterloo, Guelph, Brantford and Barrie.'),
]
ALL_CITIES = [c for r in REGIONS for c in r[2]]

# Unique copy for each region page: the kinds of buildings found there and what usually goes wrong with their doors.
REGION_COPY = {
 'toronto': ("Toronto runs on towers, storefronts and lobbies. Rental and condo high-rises need fob systems that keep up with move-ins and move-outs. Downtown and midtown offices need card access by floor. Main-street shops and mall units need storefront locks and closers that survive thousands of openings a week.",
   [('High-rise apartments and condos', 'Fob and intercom systems, lobby doors, garage entrances and unit rekeys between tenants.'),
    ('Offices and towers', 'Card access by floor, master key systems for back-of-house rooms, and entry records.'),
    ('Storefronts and malls', 'Aluminum and glass storefront doors, panic bars and locks that close properly at night.'),
    ('Public and institutional buildings', 'Exit hardware and accessible entrances in buildings that stay open while we work.')]),
 'peel': ("Peel mixes dense condo towers in Mississauga with warehouses and industrial units around Pearson and plazas across Brampton and Caledon. Heavy doors, shipping areas and shared entrances take a beating, and multi-unit buildings need tight control over who has keys and fobs.",
   [('Warehouses and industrial units', 'Steel doors, closers and hinges rated for heavy use, plus locks on shipping and staff doors.'),
    ('Condos and rental buildings', 'Fob systems, lobby doors and move-out rekeys for property managers.'),
    ('Plazas and retail units', 'Storefront locks, panic bars and door repairs for tenants and landlords.'),
    ('Offices and business parks', 'Card and fob access, master keys and automatic doors at main entrances.')]),
 'york': ("York Region has some of the newest buildings in the GTA: condo towers and townhouse communities in Vaughan, Markham and Richmond Hill, business parks along Highway 7 and the 404, and plazas in every town up to Georgina. New buildings still need their access systems managed and their doors kept adjusted as they settle.",
   [('New condo and townhouse communities', 'Fob and intercom management, lobby and garage doors, and master key systems.'),
    ('Business parks and offices', 'Card access by suite or floor, entry records and master keys.'),
    ('Plazas and retail', 'Storefront doors, locks and closers, and rekeys after staff changes.'),
    ('Municipal and community buildings', 'Accessible entrances and exit hardware.')]),
 'durham': ("Durham covers lakeshore cities like Pickering, Ajax, Whitby and Oshawa and rural townships up to Brock. Rental apartment buildings, plazas, schools, offices and municipal buildings all depend on entrances that lock, open and close the way they should.",
   [('Rental apartment buildings', 'Unit rekeys, fob systems, lobby doors and master keys for landlords and managers.'),
    ('Plazas and storefronts', 'Storefront locks, closers and panic bars for tenants and property owners.'),
    ('Offices and industrial sites', 'Access control, steel door repair and high-security locks.'),
    ('Public buildings', 'Accessible push-button entrances and exit hardware service.')]),
 'halton': ("Halton runs from lakeside condos and offices in Oakville and Burlington to fast-growing Milton and the industrial parks of Halton Hills. Busy entrances, office suites and shared buildings all need locks, readers and doors that one team keeps track of.",
   [('Offices and corporate sites', 'Card and fob access, master key systems and entry records.'),
    ('Condos and apartment buildings', 'Fob management, intercoms, lobby doors and unit rekeys.'),
    ('Industrial and warehouse units', 'Heavy-duty doors, closers and locks on staff and shipping doors.'),
    ('Retail and plazas', 'Storefront doors, panic bars and automatic entrances.')]),
 'southern-ontario': ("Beyond the GTA we mostly work for property managers and brands with several sites, such as franchise locations, retail chains and buildings in a portfolio, who want one team and one standard across every location in Hamilton, Niagara, Kitchener-Waterloo, Guelph, Brantford and Barrie.",
   [('Franchise and retail chains', 'The same locks, hardware and standards at every location.'),
    ('Property portfolios', 'Access control and master keys planned across several buildings.'),
    ('Offices and commercial buildings', 'Card access, door repair and automatic doors.'),
    ('Planned visits', 'Work grouped into scheduled trips so every site gets covered.')]),
}

SERVICES = [
 dict(slug='locksmith', q='What does a commercial locksmith do?', name='Locksmith', img='svc-locksmith', alt='Brushed steel lock and lever on a dark commercial door',
  title='Commercial Locksmith in Toronto and the GTA | UTS Service',
  desc='Commercial rekeying, master key systems and lock replacement for GTA offices, retail spaces and apartment buildings. Call for 24/7 emergency service.',
  h1='Commercial locksmith for buildings and businesses',
  lede='Rekey a suite, replace a damaged lock or plan master key access for a whole building.',
  answer='UTS Service is a commercial locksmith based in North York. We rekey and replace locks, build master key systems, install high-security cylinders and handle lockouts for apartment buildings, condos, stores, offices and public buildings across the GTA.',
  do=[('Rekeying', 'New pins, new keys. The old keys stop working and the hardware stays.'),
      ('Master key systems', 'One key for the manager, separate keys for each unit or department.'),
      ('High-security locks', "Cylinders that resist picking and drilling, with keys that can't be copied at a kiosk."),
      ('Lock replacement', 'Worn or damaged locks swapped for commercial-grade hardware.'),
      ('Lockouts', 'Locked out of a unit, office or storefront? We get you back in.'),
      ('Key replacement', 'Lost keys replaced. When it makes sense, the lock is rekeyed so the lost key is useless.')],
  signs=['A tenant or employee left and never returned their keys', "You don't know how many copies of a key exist", 'A lock sticks, spins or has to be jiggled', 'You manage several buildings with a different key for each', 'There was a break-in or an attempted one'],
  faqs=[('What is a master key system?', 'A master key system lets one key open many locks while every other key opens only its own door. A property manager or superintendent carries the master. Tenants, staff or departments each get a key that works on their door and nothing else.'),
        ('Should I rekey a lock or replace it?', 'Rekey when the lock works fine but you no longer trust who has keys. The pins are changed so old keys stop working, and it costs less than new hardware. Replace the lock when it is worn, damaged, or you want a higher security grade.'),
        ('What makes a lock high-security?', "A high-security cylinder is built to resist picking, drilling and forced entry. Most also use restricted keys, which can only be copied with the owner's authorization, so you know how many keys exist."),
        ('Can you rekey a whole building?', 'Yes. We rekey single units at move-out and entire buildings after a change of management, a lost master key or a break-in.'),
        ('Can we rekey one suite and keep the building master key?', 'That depends on the cylinder and the existing key system. Tell us which staff roles still need access and whether the suite shares a key with another door. Keep key codes and photos of keys out of the request.')]),
 dict(slug='access-control', q='What is access control?', name='Access control', img='svc-access', alt='Wall-mounted access reader glowing blue in a lobby',
  title='Access Control and Intercom Service in Toronto | UTS Service',
  desc='Key fob access control, system takeovers and apartment intercom service for Toronto and GTA buildings. Report a reader, buzzer or door release problem.',
  h1='Access control and apartment intercom service',
  types=['Key fob access control', 'Access control system takeover', 'Apartment intercom and buzzer service'],
  lede='Manage resident and staff access, arrange a system takeover or report a visitor entry fault.',
  answer='Access control replaces keys with credentials you can switch on and off: fobs, cards, PIN codes or fingerprints. UTS Service designs, installs and manages these systems for apartment buildings and businesses across the GTA, and takes over systems another company installed.',
  do=[('Key fob access control', 'Assign a card or fob to the entrances each resident or employee needs.'),
      ('Keypads and PIN entry', 'Codes for staff doors, storerooms and shared spaces.'),
      ('Biometric readers', 'Fingerprint entry for rooms where a shared code is not enough.'),
      ('Fob management', 'We add and cancel credentials and review who still needs access.'),
      ('System takeovers', 'We check the installed equipment and available records before recommending what to keep.'),
      ('Entry records', 'See which credential opened which door, and when.')],
  signs=['Lost fobs that were never cancelled', 'Former tenants or staff who can still get in', 'No record of who entered or when', 'Rekeying locks after every move-out', 'Readers that fail, or only work some of the time'],
  faqs=[('What happens when a fob is lost?', 'Report the loss to management promptly. Ask the administrator to disable the credential and confirm the change at the affected doors.'),
        ('Fob, keypad or biometric: which is right for my building?', 'Fobs and cards suit most apartment buildings and offices because each one belongs to a person and can be cancelled alone. Keypads suit low-risk shared doors. Biometric readers suit rooms where you need to be sure of the person, not just the credential.'),
        ('Does access control keep a record of who came in?', 'Yes. Most systems log each entry with the credential used, the door and the time. That record helps after an incident and shows which fobs are still in use.'),
        ('Can you take over our existing fob system?', "Usually, yes. We'll look at what you have, tell you if it can be managed or should be replaced, and give you the price before any work starts."),
        ('What happens to the doors if the power goes out?', 'It depends on how each door is set up. Some locks release when power is lost so people can always get out, and others stay locked from the outside. Battery backup keeps readers working through short outages. We set this up door by door.'),
        ('What should we gather before changing access control providers?', 'List the entrances, the reader or panel brand if known and who currently manages credentials. Check whether your building has administrator access and a current service agreement. Never send passwords or fob numbers in the form.')]),
 dict(slug='door-repair', q='Why do commercial doors stop working?', name='Door repair', img='svc-repair', alt='Steel door closer and hinge on a glass entrance door',
  title='Commercial Door Repair in Toronto and the GTA | UTS Service',
  desc='Commercial door closer repair, hinge replacement and panic bar repair for GTA storefronts and buildings. Call for 24/7 emergency door service.',
  h1='Commercial door repair and installation',
  types=['Commercial door closer repair', 'Panic bar repair', 'Door replacement'],
  lede='Closers, hinges, strikes and frames that stop sticking, slamming and failing.',
  answer='A door that drags may have a worn pivot. A door that swings freely but will not latch may have a misaligned strike. UTS Service checks the full opening before recommending a repair or replacement for your commercial entrance.',
  do=[('Door closers', 'Adjusted or replaced so the door shuts firmly without slamming.'),
      ('Hinges and pivots', 'Sagging doors rehung on hardware rated for the traffic.'),
      ('Strikes and latches', 'Realigned so the door latches without a pull.'),
      ('Frames and alignment', 'Bent or shifted frames corrected so the door sits square.'),
      ('Panic bars and exit hardware', 'Report a bar that sticks, fails to release or leaves the door unlatched. Treat any blocked exit as urgent.'),
      ('Door replacement', 'When the door is beyond repair, we install a replacement and fit the hardware to the opening.')],
  signs=["The door slams or won't close without help", "It doesn't latch unless you pull it", 'It drags on the floor or rubs the frame', 'The lock no longer lines up', 'You can see daylight around a closed door'],
  faqs=[("Why won't my door latch?", 'A door that will not latch usually has a closer that needs adjusting, hinges that have sagged, or a strike plate that no longer lines up with the latch. All three can be fixed without replacing the door.'),
        ('Should a commercial door be repaired or replaced?', 'Repair it when the door itself is sound and the problem is hardware: closer, hinges, strike or lock. Replace it when the door or frame is bent, rusted through or cracked, because new hardware on a damaged door will fail again.'),
        ('What does a door closer do?', 'A door closer is the arm at the top of the door that pulls it shut at a controlled speed. Set properly, it closes and latches the door without slamming. A leaking or worn closer is the most common reason a door slams or stays open.'),
        ('Why does it matter if a fire door latches?', 'A door that fails to close or latch may compromise fire separation. Report it immediately under your building safety procedure and identify the opening for qualified review.'),
        ('Does a slamming door need a new closer?', 'A closer may need adjustment or replacement. Wind pressure, a binding hinge or a loose arm can also affect movement. Tell us whether the door slams throughout its swing or only in the last few inches.')]),
 dict(slug='automatic-doors', q='Who installs and repairs automatic doors in the GTA?', name='Automatic doors', img='svc-auto', alt='Automatic glass sliding doors opening onto a lit lobby',
  title='Automatic Door Repair and Installation in Toronto | UTS Service',
  desc='Automatic sliding door repair, swing door operators and push-button opener installation for accessible entrances in Toronto and the GTA.',
  h1='Automatic door repair and installation',
  types=['Automatic sliding door repair', 'Swing door operator service', 'Push-button opener installation'],
  lede='Sliding and swing operators, push-button openers and accessible entrances.',
  answer='UTS Service installs, repairs and maintains automatic doors for commercial properties and apartment buildings across the GTA. That covers sliding doors, swing door operators and push-button openers that make an entrance easier for everyone to use.',
  do=[('Sliding automatic doors', 'For lobbies and storefronts with steady foot traffic.'),
      ('Swing door operators', 'A motor added to a regular door so it opens by itself.'),
      ('Push-button openers', 'The accessible entrance button, installed and wired.'),
      ('Sensors and safety checks', 'We check sensor response and door movement. Report unexpected contact immediately and keep people clear.'),
      ('Repairs', "Doors that stick, shudder or stop are diagnosed and fixed."),
      ('Scheduled maintenance', 'Regular visits that catch wear before the door fails.')],
  signs=['The door opens on its own, but someone has to push or pull it closed.', 'The door stays open after everyone has gone through.',
         'Doors that open slowly, partly or not at all', "Doors that don't sense people", 'Doors that close too fast', "An entrance that isn't accessible", 'A door that is noisy or shudders'],
  visit_faqs=[('Our automatic door opens but we have to close it by hand. What could it be?',
         'The door isn’t finishing its normal cycle. The gearbox, drive, motor or controls may be involved, or the door may be meeting resistance. An on-site evaluation is needed. Please don’t make closing it by hand part of the routine. Keep people clear, follow building procedures and request service. Tell us whether the door swings or slides, how far it moves, whether you hear any new noise and whether it locks.')],
  faqs=[('Can an existing door be made automatic?', 'Often, yes. A swing door operator can be fitted to many existing doors, with a push button or sensor to trigger it. We check the door, frame and power supply first to confirm it will work.'),
        ('Sliding or swing: which automatic door do I need?', 'Sliding doors suit wide entrances with constant traffic, like lobbies and storefronts. A swing operator may suit an existing door if the frame, approach and swing clearance allow it.'),
        ('Do automatic doors need regular service?', 'Yes. Sensors, motors and safety features wear with use. Scheduled checks can identify wear and changes in door movement.'),
        ('Do push-button openers help with accessibility?', 'An operator can reduce the effort of opening the door. The route to the control, its position and the space available as the door swings also matter. Describe where visitors encounter difficulty.'),
        ('What if the outside push button works but the inside one does not?', 'Report which control failed and whether the same door still opens from the other side. This helps distinguish a local control fault from a shared operator problem. Keep people clear of an unsafe door.')]),
]

SERVICES.append(MAINTENANCE)
SERVICES.extend(EXTRA)
GUIDES.update(FIELD_GUIDES)

INDUSTRIES = [
 dict(slug='apartments-condos', name='Apartments and condos', title='Locks, Fobs and Doors for Apartments & Condos | UTS Service',
  desc='Fob systems, lobby doors, unit rekeys and master keys for apartment and condo buildings across the GTA. One team for property managers and condo boards.',
  h1='Locks, fobs and doors for apartments and condos',
  lede='Fobs, intercoms, lobby doors and move-out rekeys, handled for your whole portfolio.',
  answer='UTS Service looks after the entrances of apartment and condo buildings across the GTA: fob and intercom systems, lobby and automatic doors, garage entrances, unit rekeys at move-out, and master key systems for property managers and condo boards.',
  items=[('Lost fobs and move-outs', 'A lost fob is cancelled in the system. A unit is rekeyed between tenants.'),
         ('Lobby and entrance doors', 'Closers, operators and locks kept working so the front door actually secures the building.'),
         ('Garage and common areas', 'Access readers on garages, lockers, gyms and party rooms.'),
         ('Master keys', 'The superintendent carries one key. Residents get keys that open only their own unit.')],
  faqs=[('Do you work with condo boards and superintendents?', 'Yes. We work with property managers, condo boards and on-site superintendents, and keep one record of the locks, keys and fobs for each building.'),
        ('Can you rekey a unit between tenants?', 'Yes. Rekeying at move-out means the last tenant’s keys no longer work, and it costs less than replacing the lock.'),
        ('What happens when a resident loses a fob?', 'Management can request cancellation and a replacement. If physical keys went missing too, review the locks they open.')],
  svc=['access-control', 'locksmith', 'automatic-doors', 'door-repair']),
 dict(slug='retail-franchise', name='Retail and franchise', title='Storefront Locks and Doors for Retail Chains | UTS Service',
  desc='Storefront locks, panic bars, door repair and key control for stores and franchise locations across the GTA. The same standard at every site.',
  h1='Storefront locks and doors for retail and franchises',
  lede='Same standard at every location. Storefront locks, panic bars and doors that open on time.',
  answer='UTS Service keeps storefront doors and locks working for retailers and franchise operators across the GTA. We repair and replace storefront locks, closers and panic bars, rekey after staff changes, and apply the same hardware standard at every location.',
  items=[('Storefront doors and locks', 'Glass and aluminum storefront doors that close, latch and lock at the end of the night.'),
         ('Panic bars and exit hardware', 'Exit devices that let people out and keep the door secure from outside.'),
         ('Staff turnover', 'Rekeys and restricted keys so a former employee’s key stops working.'),
         ('Every location, one vendor', 'One account and one standard across all your stores.')],
  note="Retail and franchise names we've worked for include Tim Hortons, Domino's Pizza, Pizza Pizza, Louis Vuitton, CF Toronto Eaton Centre and SmartCentres.",
  faqs=[('Can you look after all of our locations?', 'Yes. One account covers every store, with the same team and the same hardware standard at each site.'),
        ('A manager left with keys. What should we do?', 'Rekey the locks they had keys for. It is quick, costs less than new locks, and with restricted keys you control who can make copies from then on.')],
  svc=['door-repair', 'locksmith', 'automatic-doors', 'access-control']),
 dict(slug='offices', name='Offices and corporate', title='Access Control and Locks for Offices | UTS Service',
  desc='Card and fob access by floor, master key systems and entry records for offices and corporate sites across the GTA.',
  h1='Access control and locks for offices',
  lede='Card and fob access by floor, master key systems, and a record of who came in.',
  answer='UTS Service sets up and manages access for offices across the GTA: card and fob entry by floor or department, master key systems for the rooms that still use keys, and entry records that show who came in and when.',
  items=[('Access by floor or department', 'Each person gets into the areas they need and nothing more.'),
         ('Staff changes', 'A card is switched off the day someone leaves. No locks to change.'),
         ('Master key systems', 'For server rooms, storage and offices that still use keys.'),
         ('Entry records', 'A log of which credential opened which door, and when.')],
  note="Corporate names we've worked for include RBC, Amazon, WeWork, Mercedes-Benz and UPS.",
  faqs=[('Can access be limited by floor or department?', 'Yes. Each card or fob is set to open only the doors that person needs, and that can be changed at any time without touching the hardware.'),
        ('What happens when an employee leaves?', 'Their card or fob is switched off in the system. If they also held keys, the affected locks are rekeyed.')],
  svc=['access-control', 'locksmith', 'door-repair', 'automatic-doors']),
 dict(slug='public-sector', name='Public sector', title='Door Hardware and Access for Public Buildings | UTS Service',
  desc='Commercial locks, accessible entrances and door repair for municipal, institutional and non-profit buildings across the GTA.',
  h1='Door hardware for public buildings',
  lede='Door hardware and entrance repairs planned around public hours.',
  answer='UTS Service installs and maintains locks, access control and automatic doors in public buildings across the GTA. If the usual entrance is unavailable, tell us which services are affected, whether another accessible route is available and who can coordinate access during public hours.',
  items=[('Locks and exit devices', 'Share the door number and any approved hardware schedule before requesting replacements.'),
         ('Accessible entrances', 'Power operators and activation controls for accessible routes.'),
         ('High-traffic doors', 'Hardware chosen for doors that open thousands of times a week.'),
         ('Occupied buildings', 'Work planned so the building stays open and secure while we are on site.')],
  note="Public and non-profit names we've worked for include the City of Toronto, the Ontario Provincial Police, Canada Post and Fred Victor.",
  faqs=[('Is your work code compliant?', "Requirements depend on the building and the work proposed. Share any approved specifications or inspection notes before requesting a quote. Confirm applicable fire and accessibility requirements with your building professional."),
        ('Can you work while the building is open?', 'Yes. We plan the work so entrances stay usable and secure while the building is occupied.')],
  svc=['automatic-doors', 'door-repair', 'access-control', 'locksmith']),
]

GENERAL_FAQS = [
 ('What does UTS Service do?', SUMMARY),
 ('Do you work with property management companies?', 'Yes. Most of our work is for managers with more than one building. One account, one team, every site.'),
 ('How fast can you get here?', "Emergency service is available 24/7. Call and we'll give you a real arrival time on the phone."),
 ('Do you quote before starting?', "Always. You'll know the price before work begins."),
 ('Is the work code compliant?', "Requirements depend on the building and the work proposed. Share any approved specifications or inspection notes before requesting a quote. Confirm applicable fire and accessibility requirements with your building professional."),
 ('Which areas do you cover?', 'Toronto, Peel, York, Durham and Halton regions, plus Hamilton, Niagara, Kitchener-Waterloo, Guelph, Brantford and Barrie.'),
 ('How do I request service?', 'Use the online request form, email ' + EMAIL + ', or call ' + PHONE + '.'),
]

NAV = [('Services', 'services/'), ('Buildings', 'building-program/'), ('Industries', 'industries/'), ('Areas', 'service-areas/'), ('About', 'about/'), ('Guides', 'knowledge-centre/'), ('FAQ', 'faq/')]

BUSINESS = {"@type": "LocalBusiness", "@id": BASE + "/#business", "name": "UTS Service", "url": BASE + "/", "telephone": PHONE_TEL, "email": EMAIL,
 "image": BASE + "/assets/hero-ending.jpg", "logo": BASE + "/assets/apple-touch-icon.png",
 "description": SUMMARY,
 "address": {"@type": "PostalAddress", "streetAddress": "50 Alness St, Unit 1", "addressLocality": "North York", "addressRegion": "ON", "postalCode": "M3J 2G9", "addressCountry": "CA"},
 "hasMap": MAPS, "areaServed": ALL_CITIES,
 "knowsAbout": ["Commercial locksmith", "Access control systems", "Door repair", "Automatic doors", "Master key systems"]}

BUSINESS.update(legalName="UTS Service Inc", contactPoint={
    "@type": "ContactPoint", "contactType": "24/7 emergency service",
    "telephone": PHONE_TEL, "url": BASE + "/emergency-service/",
    "hoursAvailable": {"@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "opens": "00:00", "closes": "23:59"}})
WEBSITE = {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/",
           "name": "UTS Service", "publisher": {"@id": BUSINESS["@id"]}, "inLanguage": "en-CA"}
BUSINESS['knowsAbout'].extend(s['name'] for s in EXTRA)
BUSINESS['hasOfferCatalog'] = {
    '@type': 'OfferCatalog', 'name': 'Commercial services',
    'url': BASE + '/services/',
    'itemListElement': [{'@type':'Offer', 'itemOffered':{
        '@type':'Service', 'name':s['name'],
        '@id':BASE+'/services/'+s['slug']+'/#service',
        'url':BASE+'/services/'+s['slug']+'/'}} for s in SERVICES]
}
pages = []

def faq_ld(qas):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}

def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + '/' + p} for i, (n, p) in enumerate(trail)]}

def shell(path, title, desc, body, ld, extra_head='', scripts=('assets/site.js',), home=False, og='assets/hero-ending.jpg', request_key=None):
    depth = path.count('/'); rel = '../' * depth
    req = '#request' if path in ('', 'contact/') else rel + 'contact/#request'
    url = BASE + '/' + path
    if path != '404':
        # Give each URL one page entity, including FAQ, contact and about pages.
        page = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en-CA", "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BUSINESS["@id"]}}
        entities = [BUSINESS, WEBSITE]
        for node in ld:
            if node["@type"].endswith("Page"):
                page.update(node)
            else:
                entities.append(node)
                if node["@type"] in ("Service", "TechArticle"):
                    node["@id"] = node.get("@id", url + "#service")
                    page["mainEntity"] = {"@id": node["@id"]}
        ld = entities + [page]
    graph = {"@context": "https://schema.org", "@graph": ld}
    if path.startswith('services/') and path.count('/') >= 2:
        key = request_key or path.split('/')[1]
        req = rel + 'contact/?service=' + key + '#request'
        body = body.replace(rel + 'contact/#request', req)
        if key == 'hardware-supply':
            body = body.replace('>Request service</a>', '>Request hardware quote</a>')
    menu = service_menu(rel)
    nav = '<li>'+menu+'</li>' + ''.join('<li><a href="%s%s"%s>%s</a></li>' % (rel,p,' aria-current="page"' if path.startswith(p) else '',n) for n,p in NAV if p != 'services/')
    mnav = menu + ''.join('<a href="%s%s">%s</a>' % (rel,p,n) for n,p in NAV if p != 'services/') + '<a href="%scontact/">Contact</a>' % rel
    svc_links = ''.join('<li><a href="%sservices/%s/">%s</a></li>' % (rel, s['slug'], e(s['name'])) for s in SERVICES)
    ind_links = '<li><a href="%sbuilding-program/">Building Program</a></li>' % rel + ''.join('<li><a href="%sindustries/%s/">%s</a></li>' % (rel, s['slug'], s['name']) for s in INDUSTRIES)
    area_links = ''.join('<li><a href="%sservice-areas/%s/">%s</a></li>' % (rel, r[0], r[1]) for r in REGIONS)
    out = f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
{rd("google-tag.html") if path != "404" else ""}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{'index, follow, max-image-preview:large' if INDEXABLE else 'noindex, nofollow'}">
<meta name="theme-color" content="#0F1626">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="UTS Service">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="{'article' if any(x['@type']=='TechArticle' for x in ld) else 'website'}">
<meta property="og:locale" content="en_CA">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="apple-touch-icon" href="{rel}assets/apple-touch-icon.png">
<link rel="icon" href="{rel}favicon.ico" sizes="48x48">
<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml">
<script>document.documentElement.classList.add('js')</script>
{extra_head}
<script type="application/ld+json">{json.dumps(graph, separators=(',', ':'), ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@125,300;125,600&family=Hanken+Grotesk:wght@400;500&family=IBM+Plex+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}assets/site.css">
</head>
<body{'' if home else ' class="inner"'}>
<a class="skip" href="#main">Skip to content</a>
<div class="env" aria-hidden="true"></div>
<nav class="nav{'' if home else ' solid'}" aria-label="Main">
  <div class="wrap">
    <a class="logo" href="{rel or './'}" aria-label="UTS Service home"><img src="{rel}assets/uts-logo.png" alt="UTS Service" width="444" height="160"></a>
    <ul>{nav}</ul>
    <div class="nav-r">
    <a class="btn btn-primary btn-sm cta-top" href="{req}">Request service</a>
    <a class="btn btn-glass btn-sm call" href="tel:{PHONE_TEL}">Call</a>
    <button class="menu-btn" id="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span></button>
    </div>
  </div>
</nav>
<div class="mnav" id="mnav">{mnav}</div>
{body}
<footer>
  <div class="wrap fwrap">
    <div class="fbrand">
      <img src="{rel}assets/uts-logo.png" alt="UTS Service" width="444" height="160" loading="lazy">
      <p>Commercial doors, glass, hardware, security and parking gates across the GTA.</p>
      <ul>
        <li><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{MAPS}" target="_blank" rel="noopener">50 Alness St, Unit 1, North York, ON M3J 2G9</a></li>
      </ul>
    </div>
    <div><h2>Services</h2><ul>{svc_links}<li><a href="{rel}emergency-service/">24/7 emergency service</a></li></ul></div>
    <div><h2>Who we serve</h2><ul>{ind_links}</ul></div>
    <div><h2>Service areas</h2><ul>{area_links}</ul></div>
    <div><h2>Company</h2><ul><li><a href="{rel}about/">About</a></li><li><a href="{rel}knowledge-centre/">Knowledge centre</a></li><li><a href="{rel}faq/">FAQ</a></li><li><a href="{rel}contact/">Contact</a></li><li><a href="{req}">Request service</a></li></ul></div>
    <p class="legal">© 2026 UTS Service. All rights reserved.</p>
{rd("privacy-footer.html") if path != "404" else ""}
  </div>
</footer>
<div class="sticky-call">
  <a class="btn btn-primary" href="tel:{PHONE_TEL}">Call now</a>
  <a class="btn btn-glass" href="{req}">Request service</a>
</div>
{''.join('<script src="%s%s" defer></script>' % (rel, s) for s in scripts)}
</body>
</html>
'''
    full = os.path.join(ROOT, path, 'index.html') if path != '404' else os.path.join(ROOT, '404.html')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(out)
    if path != '404': pages.append(path)

# ---------- inner page blocks ----------
def hero(rel, trail, kicker, h1, lede, img='hero-poster.jpg'):
    cr = ' <span aria-hidden="true">/</span> '.join(('<a href="%s%s">%s</a>' % (rel, p, e(n))) if i < len(trail) - 1 else '<span aria-current="page">%s</span>' % e(n) for i, (n, p) in enumerate(trail))
    return f'''<header class="phero" style="--bg:url({rel}assets/{img})">
  <div class="wrap">
    <nav class="crumbs mono" aria-label="Breadcrumb">{cr}</nav>
    <p class="kick mono in">{KICK}{e(kicker)}</p>
    <h1>{e(h1)}</h1>
    <p class="lede">{e(lede)}</p>
    <div class="row"><a class="btn btn-primary" href="{rel}contact/#request">Request service</a><a class="btn btn-glass" href="tel:{PHONE_TEL}">Call {PHONE}</a></div>
  </div>
</header>'''

def answer(text, label='The short answer', q=None):
    qh = '<h2 class="aq">%s</h2>' % e(q) if q else ''
    return f'<section class="psec"><div class="wrap"><div class="answer reveal"><p class="mono alabel">{label}</p>{qh}<p class="atext">{e(text)}</p></div></div></section>'

def cards(kicker, h2, items, cols=3, rel=''):
    c = ''.join('<article class="card reveal"><span class="ix mono">%02d</span><h3>%s</h3><p>%s</p></article>' % (i + 1, ('<a href="%s%s">%s</a>' % (rel, it[2], e(it[0]))) if len(it) > 2 else e(it[0]), e(it[1])) for i, it in enumerate(items))
    return f'<section class="psec"><div class="wrap"><p class="kick mono reveal">{KICK}{e(kicker)}</p><h2 class="h reveal">{e(h2)}</h2><div class="pgrid c{cols}">{c}</div></div></section>'

def checklist(kicker, h2, items, aside=''):
    li = ''.join('<li>%s</li>' % e(x) for x in items)
    return f'<section class="psec"><div class="wrap split2"><div><p class="kick mono reveal">{KICK}{e(kicker)}</p><h2 class="h reveal">{e(h2)}</h2><ul class="prog-list reveal">{li}</ul></div>{aside}</div></section>'

def steps(rel):
    S = [('Tell us what you have', 'Use the request form or call. Include the site address and the part, equipment or opening involved.'),
         ('We look at it', 'We review the parts list or arrange a site visit if the work needs an assessment.'),
         ('You get a price first', "You'll know the price before work begins."),
         ('We do the work', 'For installations and repairs, we review the completed work with you.')]
    c = ''.join('<li class="reveal"><span class="mono">%02d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(S))
    return f'<section class="psec"><div class="wrap"><p class="kick mono reveal">{KICK}How it works</p><h2 class="h reveal">How your request works.</h2><ol class="steps">{c}</ol></div></section>'

def faq(qas, h2='Questions people ask us', open_first=True):
    d = ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if (i == 0 and open_first) else '', e(q), e(a)) for i, (q, a) in enumerate(qas))
    return f'<section class="psec"><div class="wrap"><p class="kick mono reveal">{KICK}Questions</p><h2 class="h reveal">{e(h2)}</h2><div class="faq reveal">{d}</div></div></section>'

def linkrow(rel, kicker, h2, links):
    c = ''.join('<a class="lcard reveal" href="%s%s"><span>%s</span><small>%s</small></a>' % (rel, p, e(n), e(b)) for n, p, b in links)
    return f'<section class="psec"><div class="wrap"><p class="kick mono reveal">{KICK}{e(kicker)}</p><h2 class="h reveal">{e(h2)}</h2><div class="lgrid">{c}</div></div></section>'

def cta(rel, h2='Request professional service.', p="Describe the problem and the building location. For 24/7 emergency service, call us directly."):
    return f'''<section class="psec" id="request"><div class="wrap"><div class="em reveal"><p class="kick mono in">{KICK}Request service</p><h2>{e(h2)}</h2><p>{e(p)}</p><div class="row"><a class="btn btn-primary" href="{rel}contact/#request">Request service</a><a class="btn btn-glass" href="{rel}contact/">Contact details</a><a class="big-call" href="tel:{PHONE_TEL}">{PHONE}</a></div></div></div></section>'''

def pic(rel, s):
    return f'<figure class="pfig reveal"><picture><source type="image/webp" srcset="{rel}assets/{s["img"]}.webp"><img src="{rel}assets/{s["img"]}.jpg" alt="{e(s["alt"])}" loading="lazy" width="1600" height="1200"></picture></figure>'

def svc_ld(name, path, desc, area=None, types=None):
    return {"@type": "Service", "name": name, "serviceType": types or name,
            **({"hoursAvailable": BUSINESS["contactPoint"]["hoursAvailable"]} if path == 'emergency-service/' else {}), "description": desc, "url": BASE + '/' + path, "provider": {"@id": BASE + "/#business"}, "areaServed": area or ALL_CITIES}

def main(*blocks):
    return '<main id="main" tabindex="-1">' + ''.join(blocks) + '</main>'

SVC = {s['slug']: s for s in SERVICES}
svc_blurb = {'locksmith': 'Rekeys, master keys and high-security locks', 'access-control': 'Key fobs, cards, apartment intercoms and buzzers', 'door-repair': 'Closers, hinges, strikes and frames', 'automatic-doors': 'Sliding and swing operators'}

svc_blurb['maintenance'] = 'Scheduled checks for entrances and hardware'
CENTRE = 'knowledge-centre/'

svc_blurb.update({s['slug']:s['lede'] for s in EXTRA})

def service_link(key):
    if key == 'emergency-service':
        return '24/7 emergency service', 'emergency-service/'
    return SVC[key]['name'], 'services/' + key + '/'


def directory(rel, photos=False, menu=False):
    blocks = []
    for title, image, keys in GROUPS:
        links = ''.join(f'<a href="{rel}{path}">{e(name)}</a>'
                        for name, path in map(service_link, keys))
        if menu:
            blocks.append(f'<div><strong>{e(title)}</strong>{links}</div>')
        else:
            photo = pic(rel, SVC[image]) if photos else ''
            blocks.append(f'<article class="reveal">{photo}<div class="txt"><h3>{e(title)}</h3>{links}</div></article>')
    classes = 'service-list' if menu else 'svc service-list'
    return f'<div class="{classes}">{"".join(blocks)}</div>'


def service_menu(rel):
    return (f'<details class="service-menu"><summary>Services</summary>'
            f'<div class="service-panel"><a href="{rel}services/">All services</a>'
            f'{directory(rel, menu=True)}</div></details>')


def visitor_entry(rel):
    return linkrow(rel, 'Visitor entry', 'Trouble at the lobby panel?', [
        ('Intercom and buzzer faults', 'services/access-control/#intercom',
         'Describe a missed call, one-way audio or an entrance that stays locked.')])


def request_form():
    options = ''.join(f'<label><input type="checkbox" name="service" data-service="{key}" '
                      f'value="{e(s["name"])}">{e(s["name"])}</label>'
                      for key, s in SVC.items())
    return rd('form.html').replace('{{W3F_KEY}}', W3F_KEY).replace('{{OPTIONS}}', options)


def specialty_links(parent=None):
    return [(d['name'], d['path'], d['intro']) for d in SPECIALTIES
            if parent is None or d['parent'] == parent]


def build_specialties():
    rel = '../../../'
    for d in SPECIALTIES:
        key = d['parent']
        parent = SVC[key]
        path = d['path']
        parent_path = 'services/' + key + '/'
        trail = [('Home', ''), ('Services', 'services/'), (parent['name'], parent_path), (d['name'], path)]
        guide = 'storefront' if key == 'glass' else key
        links = [(parent['name'], parent_path, svc_blurb[key]), guide_link(guide)]
        links.extend(reading(path[len('services/'):-1]))
        links.extend(link for link in specialty_links(key) if link[1] != path)
        if key == 'glass':
            links.append(('Storefront repair', 'services/storefront/', 'For damage involving the frame or entrance.'))
        if d['slug'] == 'closers-panic-bars':
            links.extend([article_link('closer-selection'), (*service_link('maintenance'), svc_blurb['maintenance'])])
        body = hero(rel, trail, 'Toronto and the GTA', d['h1'], d['intro']) + main(
            answer(d['answer'], q=d['question']),
            cards('Site details', d['heading'], d['items']),
            answer(d['extra_answer'][1], 'Manual door closers', d['extra_answer'][0]) if 'extra_answer' in d else '',
            faq(d['faqs']),
            linkrow(rel, 'Related resources', 'More help for your building', links),
            cta(rel, 'Request service', 'Include your site address and the affected entrance. For 24/7 emergency service, call us.'))
        service = svc_ld(d['h1'], path, d['desc'])
        service['isRelatedTo'] = {'@id': BASE + '/' + parent_path + '#service'}
        shell(path, d['title'] + ' | UTS Service', d['desc'], body,
              [crumbs_ld(trail), service], request_key=d.get('request'))


def service_content(rel, s, trail):
    key = s['slug']
    guide = {'universal-washroom-automation':'automatic-doors', 'glass':'storefront', 'hardware-installation':'hardware-supply'}.get(key, key)
    related = [(SVC[k]['name'], 'services/'+k+'/', svc_blurb[k]) for k in RELATED[key]]
    if s in EXTRA:
        overview = cards('Project details', 'What to consider.', s['do'])
        if key == 'universal-washroom-automation':
            overview = cards('Service request', 'Where did the problem occur?', s['do'])
        title, path, intro = guide_link(guide)
        aside = (f'<aside class="reveal"><p class="kick mono">Knowledge centre</p>'
                 f'<a class="lcard" href="{rel}{path}"><span>{e(title)}</span>'
                 f'<small>{e(intro)}</small></a></aside>')
        preparation = checklist('Your request', 'Details to include.', s['signs'], aside)
        content = [overview, preparation, faq(s['faqs'])]
    else:
        heading = 'What a visit can look at' if key == 'maintenance' else 'What is included.'
        content = [cards('What we do', heading, s['do']),
                   checklist('When to call', 'Signs it is time to call us.', s['signs'], pic(rel, s)),
                   steps(rel), faq(s.get('visit_faqs', []) + s['faqs']),
                   linkrow(rel, 'Knowledge centre', 'Before a service visit.', [guide_link(key)])]
    if key == 'maintenance':
        content.insert(2, answer('Start with the building address. For each entrance, describe the problem and when it happens. Include an access contact and any limits on work hours.', 'Your request', 'Getting started'))
    if key == 'automatic-doors':
        content.insert(1, cards('Accessible entrances', 'Choosing controls for an existing entrance', [
            ('Push plate', 'A visitor presses a control to request opening. Can someone reach it from the approach without moving into the swing path?'),
            ('Wave switch', 'A nearby hand movement requests opening without contact. Describe where visitors wait and whether passing traffic triggers unwanted openings.'),
            ('Two doors in sequence', 'For a vestibule, name the street door and lobby door separately. Explain where visitors have to stop, turn or back up.')]))
        content.insert(2, linkrow(rel, 'Privacy controls', 'Is the door inside a washroom?', [
            ('Universal washroom automation', 'services/universal-washroom-automation/', 'Report a privacy or occupancy indicator fault.')]))
    if key == 'access-control':
        content.insert(1, '<div id="intercom" style="scroll-margin-top:7rem">' + linkrow(
            rel, 'Apartment intercom and buzzer service', 'Where does visitor entry fail?', [
                ('The call does not connect', 'industries/apartments-condos/',
                 'Tell the building manager if a listing is missing, a call goes unanswered by the system or audio works in only one direction. Note whether several units are affected.'),
                ('The fob also fails', 'knowledge-centre/fob-entry/',
                 'If residents have already reported trouble at the same entrance, include that detail. The reader and intercom may share door release hardware.'),
                ('Request intercom service', 'contact/?service=intercom#request',
                 'If both parties can talk but the door stays locked, identify the entrance and describe what happens when the resident presses release. Leave out names, codes and suite numbers.')]) + '</div>')
    guides = reading(key)
    if key == 'automatic-doors':
        guides.append(article_link('automatic-door-push-button'))
    related = guides + specialty_links('glass' if key == 'storefront' else key) + related
    return hero(rel, trail, s['name'], s['h1'], s.get('hero_lede', s['lede'])) + main(
        answer(s['answer'], q=s['q']), *content,
        linkrow(rel, 'Related services', 'You may also need.', related + [('All services','services/','Explore the full range')]),
        cta(rel, 'Request a hardware quote.' if key == 'hardware-supply' else 'Tell us what you need.'))


def guide_link(key):
    slug, title, intro, _ = GUIDES[key]
    return title, CENTRE + slug + '/', intro

def article_link(slug):
    _, _, title, intro, _ = ARTICLES[slug]
    return title, CENTRE + slug + '/', intro

def reading(service=None, group=None):
    return [(title, CENTRE + slug + '/', intro)
            for slug, (topic, target, title, intro, _) in ARTICLES.items()
            if service in (None, target) and group in (None, topic)]


def guide_directory():
    groups = {topic: reading(group=topic) for topic in GROUPED}
    groups['Field guides'] = [guide_link(k) for k in GUIDES]
    options = ''.join(f'<option>{e(topic)}</option>' for topic in groups)
    featured = [('Entrance checklist', 'entrance-checklist'), ('Door repair or replacement', 'repair-or-replace'),
                ('Urgent lock problems', 'unsecured-entrance')]
    picks = ''.join(f'<a href="{slug}/">{label}</a>' for label, slug in featured)
    html = [f"""<section class="wrap library">
        <h2 class="h">Find a guide</h2>
        <div class="guide-controls" hidden>
          <label>Search guides<input type="search" placeholder="Try glass, fob or CCTV"></label>
          <label>Topic<select><option value="">All topics</option>{options}</select></label>
          <button type="button" class="btn btn-glass">Reset</button>
        </div>
        <p role="status"></p>
        <div class="picks"><strong>Featured</strong>{picks}</div>"""]
    for topic, links in groups.items():
        cards = ''.join(f'<a class="lcard" href="../{path}"><span>{e(title)}</span><small>{e(desc)}</small></a>'
                        for title, path, desc in links)
        html.append(f'<details data-topic="{e(topic)}"><summary>{e(topic)}</summary><div class="lgrid">{cards}</div></details>')
    return ''.join(html) + '</section>'


def knowledge():
    trail = [('Home', ''), ('Knowledge centre', CENTRE)]
    shell(CENTRE, 'Commercial Building Service Guides | UTS Service',
          'Practical guides to storefront damage, glass, CCTV, gate faults, door hardware, locks and preventive maintenance for building managers.',
          hero('../', trail, 'Knowledge centre', 'Building service guides',
               'Observe a fault safely, record the details and decide when to call.') +
          main(guide_directory(), cta('../')), [crumbs_ld(trail)])
    entries = [(k, slug, title, intro, parts, []) for k,(slug,title,intro,parts) in GUIDES.items()]
    entries.extend((service, slug, title, intro, parts[:-1], parts[-1:])
                   for slug, (_,service,title,intro,parts) in ARTICLES.items())
    for target, slug, title, intro, sections, questions in entries:
        emergency = target == 'emergency'
        key = 'door-repair' if emergency else target.split('/')[0]
        destination = 'services/' + target + '/'
        name = next((d['name'] for d in SPECIALTIES if d['path'] == destination), SVC[key]['name'])
        if emergency:
            name, destination = 'Commercial door repair', 'services/door-repair/'

        path = CENTRE + slug + '/'
        crumbs = trail + [(title, path)]
        article = {"@type":"TechArticle", "@id":BASE+'/'+path+'#article',
                   "headline":title, "description":intro, "inLanguage":"en-CA",
                   "mainEntityOfPage":{"@id":BASE+'/'+path+'#webpage'},
                   "author":{"@id":BUSINESS["@id"]}, "publisher":{"@id":BUSINESS["@id"]},
                   "image":BASE+'/assets/'+SVC[key]['img']+'.jpg'}
        notes, more = '', []
        if slug in CALL_NOTES:
            heading, items, question = CALL_NOTES[slug]
            notes = cards('Service request', heading, items)
            if slug == 'automatic-door-wont-close':
                notes += answer('Observe from a clear spot during normal use. Never stand in the doorway to test a sensor or push a powered door through its travel.', 'Safe observation')
            questions = questions + [question]
            more.append(guide_link('automatic-doors'))
            if slug == 'automatic-door-wont-close':
                more.append((*service_link('maintenance'), svc_blurb['maintenance']))
        shell(path, title+' | UTS Service', intro,
              hero('../../', crumbs, 'Technical guide', title, intro) +
              main('<article>', *(answer(body, ('Part' if questions else 'Step') + ' %d' % n, heading)
                   for n,(heading,body) in enumerate(sections,1)), notes, '</article>', faq(questions, 'Common questions' if notes else 'Common question') if questions else '',
                   linkrow('../../', 'Next steps', 'Find the right service.', [
                       (name, destination, svc_blurb[key]),
                       ('24/7 emergency service','emergency-service/','For urgent door, lock or access problems'),
                       ('Knowledge centre',CENTRE,'Browse all guides')] + more), cta('../../', 'Need help at your building?', 'Request service in Toronto and the GTA. For 24/7 emergency service, call us directly.') if questions else ''),
              [crumbs_ld(crumbs), article], og='assets/'+SVC[key]['img']+'.jpg')

def build():
    pages.clear()
    knowledge()
    # shared assets
    open(os.path.join(ROOT, 'assets/site.css'), 'w', encoding='utf-8').write(rd('home.css') + '\n' + rd('inner.css'))
    for n in ('home.js', 'site.js'):
        open(os.path.join(ROOT, 'assets', n), 'w', encoding='utf-8').write(rd(n) + '\n' + rd('directory.js') + '\n' + rd('form.js') + '\n' + rd('visibility.js'))

    # ---- home ----
    shell('', 'Commercial Doors, Glass & Security in Toronto and the GTA | UTS Service',
          'UTS Service provides commercial doors, storefronts, glass, locksmith work, CCTV, access control, hardware and barrier arm gates in the GTA. 24/7 emergencies.',
          rd('home.body.html').replace('{{DIRECTORY}}', directory('', photos=True)).replace('{{REL}}', '').replace('{{FORM}}', request_form()),
          [],
          extra_head=rd('home.head.html'), scripts=('assets/home.js',), home=True)

    # ---- services hub ----
    rel = '../'
    T = [('Home', ''), ('Services', 'services/')]
    shell('services/', 'Commercial Door, Glass, CCTV & Gate Services | UTS Service',
          'Choose storefront or glass repair, CCTV, gates, access control, locksmith work, door maintenance, hardware supply or installation in Toronto and the GTA.',
          hero(rel, T, 'Services', 'Commercial building services', 'From a single replacement part to a new storefront. Choose a service or include several in one request.') + main(
              '<section class="psec"><div class="wrap"><h2 class="h">What do you need?</h2>'+directory(rel)+'</div></section>',
              linkrow(rel, 'Specialized services', 'Find help by equipment or problem', specialty_links()),
              answer(SUMMARY, q='What services does UTS Service offer?'),
              linkrow(rel, 'Who we serve', 'Who we work with.', [('Building Program', 'building-program/', 'One account for every door')] + [(i['name'], 'industries/%s/' % i['slug'], i['lede']) for i in INDUSTRIES]),
              faq(GENERAL_FAQS[:5]), cta(rel)),
          [crumbs_ld(T), {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s['name'], "url": BASE + '/services/%s/' % s['slug']} for i, s in enumerate(SERVICES)]}])

    # ---- service pages ----
    rel = '../../'
    for s in SERVICES:
        p = 'services/%s/' % s['slug']; T = [('Home', ''), ('Services', 'services/'), (s['name'], p)]
        shell(p, s['title'], s['desc'], service_content(rel, s, T),
              [crumbs_ld(T), svc_ld(s['name'], p, s['desc'], types=s.get('types'))], og='assets/%s.jpg' % s['img'])

    # ---- building program ----
    rel = '../'; p = 'building-program/'; T = [('Home', ''), ('Building Program', p)]
    bp_faqs = [GENERAL_FAQS[1], SVC['access-control']['faqs'][3], ('Can one account cover several buildings?', 'Yes. One account covers every site, with the same team and the same standards at each.'), ('What does a scheduled check cover?', 'The closers, strikes, hinges, locks and readers on your main doors, looked at on a regular visit so problems are caught before a door fails.')]
    shell(p, 'Building Program for Property Managers | UTS Service',
          'One account for every lock, fob reader and door in your buildings. Fob management, master keys, scheduled checks and a priority line.',
          hero(rel, T, 'The Building Program', 'One call. Every door.', 'Most buildings juggle a locksmith, an access company and a door guy. Then nobody owns the problem. We take all of it.') + main(
              answer('The Building Program is one account for every lock, reader and door in your buildings. Instead of calling a locksmith, an access control company and a door company, you call one team that already knows your properties.', q='What is the UTS Building Program?'),
              cards('What is included', 'Four things you stop chasing.', [
                  ('Fob management', 'We add, cancel and audit credentials.'),
                  ('Master key systems', 'Know who holds which key, and rekey when someone leaves.'),
                  ('Scheduled checks', 'Closers, strikes, hinges and readers inspected before they fail.'),
                  ('Priority line', 'Building emergencies go to the front of the queue.')], cols=2),
              checklist('Who it is for', 'A fit if this sounds familiar.', ['You manage more than one building', "You aren't sure who still has keys or fobs", 'The same door keeps getting patched', 'Three vendors each blame the other two', 'You want one invoice and one phone number']),
              linkrow(rel, 'By building type', 'See how it works for your kind of building.', [(i['name'], 'industries/%s/' % i['slug'], i['lede']) for i in INDUSTRIES]),
              visitor_entry(rel), steps(rel), faq(bp_faqs), cta(rel, 'Put every door on one account.')),
          [crumbs_ld(T), svc_ld('Building Program', p, 'One account for locksmith work, access control, door repair and automatic doors across a portfolio of buildings.')])

    # ---- industries ----
    rel = '../'; T = [('Home', ''), ('Industries', 'industries/')]
    ind_faqs = [('Do you work for homeowners?', 'No. UTS Service works for buildings and businesses: apartment and condo buildings, retail and franchise locations, offices and public buildings.'), GENERAL_FAQS[1], GENERAL_FAQS[4], GENERAL_FAQS[3]]
    shell('industries/', 'Who We Serve: Buildings and Businesses | UTS Service',
          'Locks, access control and doors for apartment and condo buildings, retail and franchise locations, offices and public buildings across the GTA.',
          hero(rel, T, 'Who we serve', 'Who we work with.', 'Property managers, retailers, offices and public buildings across the GTA.') + main(
              answer('UTS Service works for the people responsible for buildings: property managers and condo boards, retail and franchise operators, office and facility managers, and public sector teams. Every customer is a building or a business, and most have more than one site.', q='Who does UTS Service work for?'),
              cards('By building type', 'Find your kind of building.', [(i['name'], i['lede'], 'industries/%s/' % i['slug']) for i in INDUSTRIES], cols=2, rel=rel),
              linkrow(rel, 'For portfolios', 'More than one building?', [('Building Program', 'building-program/', 'One account for every door'), ('Services', 'services/', 'Browse all services'), ('Service areas', 'service-areas/', 'Where we work')]),
              steps(rel), faq(ind_faqs), cta(rel)),
          [crumbs_ld(T)])
    rel = '../../'
    additional = {
        'retail-franchise':['storefront','glass','cctv'],
        'apartments-condos':['barrier-arm-gates','cctv','maintenance'],
        'offices':['universal-washroom-automation','hardware-installation','cctv'],
        'public-sector':['universal-washroom-automation','hardware-supply','hardware-installation']
    }
    for i in INDUSTRIES:
        p = 'industries/%s/' % i['slug']; T = [('Home', ''), ('Industries', 'industries/'), (i['name'], p)]
        note = '<section class="psec"><div class="wrap"><p class="pnote2 reveal">%s</p></div></section>' % e(i['note']) if i.get('note') else ''
        shell(p, i['title'], i['desc'],
              hero(rel, T, i['name'], i['h1'], i['lede'], img='hero-ending.jpg') + main(
                  answer(i['answer'], q='What does UTS Service do for %s?' % i['name'].lower()),
                  cards('What we handle', 'The door problems this kind of building has.', i['items'], cols=2),
                  note, visitor_entry(rel) if i['slug'] == 'apartments-condos' else '',
                  linkrow(rel, 'Services', 'What we usually do here.', [(SVC[k]['name'], 'services/%s/' % k, svc_blurb[k]) for k in i['svc'] + additional[i['slug']]]),
                  steps(rel), faq(i['faqs']), cta(rel)),
              [crumbs_ld(T), svc_ld('Locksmith, access control and door services for ' + i['name'].lower(), p, i['desc'])])

    # ---- service areas ----
    rel = '../'; T = [('Home', ''), ('Service areas', 'service-areas/')]
    groups = ''.join('<div class="region reveal"><p class="mono rlabel"><a href="%s/">%s</a></p><ul class="cities">%s</ul></div>' % (r[0], e(r[1]), ''.join('<li>%s</li>' % e(c) for c in r[2])) for r in REGIONS)
    area_faqs = [GENERAL_FAQS[5], ('Where is UTS Service based?', 'Our shop is at 50 Alness St, Unit 1, in North York, Ontario.'), ('Do you travel outside the GTA?', 'Yes. We travel to Hamilton, Barrie, Guelph, Cambridge, Kitchener, Waterloo, St. Catharines, Niagara Falls and Brantford.')]
    shell('service-areas/', 'Commercial Door and Access Service Areas | UTS Service',
          'UTS Service covers Toronto, Peel, York, Durham and Halton regions, plus Hamilton, Niagara, Kitchener-Waterloo, Guelph, Brantford and Barrie.',
          hero(rel, T, 'Coverage', 'Across the GTA and well beyond it.', 'Based in North York. Serving %d locations across southern Ontario.' % len(ALL_CITIES)) + main(
              answer('UTS Service is based at 50 Alness St in North York and works across Toronto, Peel, York, Durham and Halton regions. We also travel to Hamilton, Niagara, Kitchener-Waterloo, Guelph, Brantford and Barrie.', q='Where does UTS Service work?'),
              '<section class="psec"><div class="wrap cov"><div><p class="kick mono reveal">%sBy region</p><h2 class="h reveal">Cities and towns by region.</h2><div class="regions">%s</div></div>%s</div></section>' % (KICK, groups, rd('map.svg')),
              cards('Regions', 'Pick your region for the details.', [(r[1], r[3], 'service-areas/%s/' % r[0]) for r in REGIONS], cols=3, rel=rel),
              steps(rel), faq(area_faqs), cta(rel)),
          [crumbs_ld(T)])
    rel = '../../'
    for slug, name, cities, blurb in REGIONS:
        p = 'service-areas/%s/' % slug; T = [('Home', ''), ('Service areas', 'service-areas/'), (name, p)]
        clist = ', '.join(cities[:-1]) + ' and ' + cities[-1]
        where = 'outside the GTA' if slug == 'southern-ontario' else 'in ' + name
        h1, desc, focus, label, example = AREA_FOCUS[slug]
        focus_path = 'services/' + focus + '/' + ('#intercom' if focus == 'access-control' else '')
        chips = '<section class="psec"><div class="wrap"><p class="kick mono reveal">%sCities and towns</p><h2 class="h reveal">Where we work %s.</h2><ul class="cities big reveal">%s</ul></div></section>' % (KICK, where, ''.join('<li>%s</li>' % e(c) for c in cities))
        others = [(r[1], 'service-areas/%s/' % r[0], ', '.join(r[2][:3]) + (' and more' if len(r[2]) > 3 else '')) for r in REGIONS if r[0] != slug]
        shell(p, h1 + ' | UTS Service', desc,
              hero(rel, T, name, h1, blurb) + main(
                  answer('Yes, UTS Service works %s. We cover %s, serving commercial properties and apartment buildings. Choose a service below or call for 24/7 emergency help.' % (where, clist), q='Does UTS Service work %s?' % where),
                  chips,
                  answer(AREA_NOTES[slug][1], 'Planning service', AREA_NOTES[slug][0]),
                  linkrow(rel, 'Service and guidance', 'Planning your request', [(label, focus_path, example), guide_link(AREA_NOTES[slug][2])]),
                  '<section class="psec"><div class="wrap"><p class="kick mono reveal">%sThe buildings</p><h2 class="h reveal">What we see %s.</h2><p class="lede reveal">%s</p></div></section>' % (KICK, where, e(REGION_COPY[slug][0])),
                  cards('What we handle', 'Common work %s.' % where, REGION_COPY[slug][1], cols=2),
                  '<section class="psec"><div class="wrap"><h2 class="h">Services for your property</h2>'+directory(rel)+'</div></section>',
                  linkrow(rel, 'Other areas', 'We also work in these regions.', others),
                  cta(rel)),
              [crumbs_ld(T), svc_ld(h1, p, desc, cities, [item['name'] for item in SERVICES])])

    # ---- emergency ----
    rel = '../'; p = 'emergency-service/'; T = [('Home', ''), ('Emergency service', p)]
    em_faqs = [GENERAL_FAQS[2], ('What counts as a building emergency?', 'An entrance that will not lock, a door that will not open, an automatic door stuck open or shut, an access system that is down, or a break-in that left a door unsecured.'), ('What should I do while I wait?', 'Keep someone at the unsecured door if you can, do not force a jammed automatic door, and note which door or reader has the problem so we arrive with the right parts.')]
    shell(p, '24/7 Emergency Locksmith and Door Service, GTA | UTS Service',
          "Front door won't lock? Reader down? Automatic door stuck? Call UTS Service at +1 647-676-4408 for building door emergencies across the GTA.",
          hero(rel, T, '24/7 building emergencies', "Front door won't lock at 2 a.m.?", "Garage door stuck. Lobby door wide open. Reader dead. Call and we're on the way.") + main(
              answer("If a door won't lock, won't open, or an access system is down, call %s for 24/7 service. Building emergencies go to the front of our queue, and we'll give you a real arrival time on the phone." % PHONE, 'What to do right now', q="What should I do if a building door won't lock?"),
              cards('What we come out for', 'The calls that cannot wait.', [
                  ('Entrance will not lock', 'A front or back door that will not secure the building.'),
                  ('Locked out', 'A unit, office or storefront nobody can get into.'),
                  ('Automatic door stuck', 'Stuck open, stuck shut, or closing on people.'),
                  ('Access system down', 'Readers dead, fobs rejected, doors not releasing.'),
                  ('After a break-in', 'Doors and locks secured, then repaired properly.'),
                  ('Lost master key', 'The affected locks rekeyed so the lost key is useless.')], cols=3),
              faq(em_faqs), linkrow(rel, 'Knowledge centre', 'After hours', reading('emergency')),
              linkrow(rel, 'Stop the next one', 'Most emergencies start as small problems.', [('Building Program', 'building-program/', 'Scheduled checks and a priority line'), ('Door repair', 'services/door-repair/', 'Fix it before it fails'), ('Automatic doors', 'services/automatic-doors/', 'Regular service')]),
              cta(rel, 'Call now: ' + PHONE, 'Or send the details through the request form and we will call you back.')),
          [crumbs_ld(T), svc_ld('Emergency locksmith and door service', p, 'Emergency door, lock and access control service for buildings across the GTA.')])

    # ---- about ----
    p = 'about/'; T = [('Home', ''), ('About', p)]
    shell(p, 'About UTS Service | Commercial Security in North York',
          'Based in North York, UTS Service handles commercial doors, storefronts, glass, door hardware, locksmith work, CCTV, access control and parking gates.',
          hero(rel, T, 'About us', 'The people who keep the doors working.', 'A commercial security company in North York, serving buildings and businesses across Ontario.', img='hero-ending.jpg') + main(
              answer(SUMMARY, 'Who we are', q='Who is UTS Service?'),
              cards('What we stand for', 'Four things we hold ourselves to.', [
                  ('Reliability', 'We do what we said we would, on time.'),
                  ('Commitment', 'Customer satisfaction and long relationships come first.'),
                  ('Quality', 'We use security products that meet industry standards.'),
                  ('Innovation', 'We keep improving how we work and what we install.')], cols=2),
              '<section class="psec"><div class="wrap"><p class="kick mono reveal">%sOur mission</p><h2 class="h reveal">Protect businesses. Give people peace of mind.</h2><p class="lede reveal">Our mission is to deliver reliable, high-quality security that protects businesses, with skilled people and proven hardware matched to what each customer needs.</p><p class="pnote2 reveal">%s</p></div></section>' % (KICK, e("Names we've worked for include Tim Hortons, Amazon, RBC, the City of Toronto, the Ontario Provincial Police, CF Toronto Eaton Centre, Louis Vuitton, Mercedes-Benz, Canada Post, UPS, WeWork, SmartCentres, Domino's Pizza, Pizza Pizza and Fred Victor.")),
              '<section class="psec"><div class="wrap"><p class="kick mono reveal">%sAt a glance</p><h2 class="h reveal">UTS Service in one minute.</h2><dl class="facts reveal">%s</dl></div></section>' % (KICK, ''.join('<div><dt class="mono">%s</dt><dd>%s</dd></div>' % (a, b) for a, b in [
                  ('Business', 'UTS Service, a commercial security company'),
                  ('Based in', '50 Alness St, Unit 1, North York, ON M3J 2G9'),
                  ('Services', 'Doors, glass, hardware, security systems and parking gates'),
                  ('Customers', 'Apartment and condo buildings, retail and franchise locations, offices and public buildings'),
                  ('Service area', 'Toronto, Peel, York, Durham and Halton regions, plus Hamilton, Niagara, Kitchener-Waterloo, Guelph, Brantford and Barrie'),
                  ('Phone', '<a href="tel:%s">%s</a>' % (PHONE_TEL, PHONE)),
                  ('Email', '<a href="mailto:%s">%s</a>' % (EMAIL, EMAIL)),
                  ('Request service', '<a href="%scontact/#request">Online request form</a>' % rel)])),
              cards('What we do', 'Services for commercial properties.', [(s['name'], s['lede'], 'services/%s/' % s['slug']) for s in SERVICES], cols=2, rel=rel),
              linkrow(rel, 'Who we work for', 'Commercial properties and apartment buildings.', [(i['name'], 'industries/%s/' % i['slug'], i['lede']) for i in INDUSTRIES]),
              linkrow(rel, 'Explore', 'What we do and where.', [('Building Program', 'building-program/', 'One account for every door'), ('Service areas', 'service-areas/', 'Where we work'), ('FAQ', 'faq/', 'Plain answers'), ('Contact', 'contact/', 'Phone, email and address')]),
              cta(rel)),
          [crumbs_ld(T), {"@type": "AboutPage", "url": BASE + '/' + p, "about": {"@id": BASE + "/#business"}}])

    # ---- faq ----
    p = 'faq/'; T = [('Home', ''), ('FAQ', p)]
    allq = list(GENERAL_FAQS)
    blocks = [faq(GENERAL_FAQS, 'About working with us')]
    for s in SERVICES:
        blocks.append(faq(s['faqs'], s['name'], open_first=False)); allq += [q for q in s['faqs'] if q not in allq]
    shell(p, 'Commercial Door, Glass and Access FAQs | UTS Service',
          'Answers about storefronts, glass, CCTV, gates, commercial hardware, locks, access control and door repairs from UTS Service in North York.',
          hero(rel, T, 'Questions', 'Commercial service questions.', 'What property managers and business owners ask us most.') + main(*blocks, cta(rel)),
          [crumbs_ld(T), faq_ld(allq)])

    # ---- contact ----
    p = 'contact/'; T = [('Home', ''), ('Contact', p)]
    planner = request_form()
    contact = f'''<section class="psec" id="request"><div class="wrap split2 top">
      <div class="reveal"><p class="kick mono in">{KICK}Reach us</p><h2 class="h">Call, email or send a request.</h2>
        <ul class="nap">
          <li><span class="mono">Phone</span><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li><span class="mono">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><span class="mono">Address</span><a href="{MAPS}" target="_blank" rel="noopener">50 Alness St, Unit 1<br>North York, ON M3J 2G9</a></li>
        </ul></div>
      {planner}
    </div></section>'''
    shell(p, 'Contact UTS Service | Request Service or a Hardware Quote',
          'Call +1 647-676-4408, email Admin@utsservice.ca or send a service request online. UTS Service, 50 Alness St, Unit 1, North York, ON.',
          hero(rel, T, 'Contact', 'Request service or a quote.', "For 24/7 emergency service, call +1 647-676-4408. For routine work, use the form below.", img='hero-ending.jpg') + main(contact, steps(rel), faq([GENERAL_FAQS[6], GENERAL_FAQS[2], GENERAL_FAQS[3], GENERAL_FAQS[5], ('What should I put in the request?', 'Tell us what you need, the property location and timing. For hardware supply, include quantities, part numbers and finishes if known. Leave passwords and access codes out of the form.')], 'Before you reach out')),
          [crumbs_ld(T), {"@type": "ContactPage", "url": BASE + '/' + p, "about": {"@id": BASE + "/#business"}}])

    build_specialties()

    # ---- 404 ----
    body404 = f'<main id="main" tabindex="-1"><section class="psec p404"><div class="wrap"><p class="kick mono in">{KICK}404</p><h1>This door is locked.</h1><p class="lede">The page you were looking for is not here.</p><div class="row"><a class="btn btn-primary" href="/">Back to the front entrance</a><a class="btn btn-glass" href="/services/">Services</a></div></div></section></main>'
    out_pages = list(pages)
    shell('404', 'Page not found | UTS Service', 'This page does not exist.', body404, [])
    s404 = open(os.path.join(ROOT, '404.html'), encoding='utf-8').read()
    # Resolve relative assets and navigation even on deep missing URLs.
    s404 = s404.replace('<head>', '<head><base href="/">')
    s404 = '\n'.join(line for line in s404.splitlines()
                      if 'rel="canonical"' not in line and 'property="og:url"' not in line)
    s404 = s404.replace('index, follow, max-image-preview:large', 'noindex')
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(s404)

    # ---- sitemap, robots, llms.txt ----
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('<url><loc>%s/%s</loc></url>\n' % (BASE, pth) for pth in out_pages) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
    bots = ['Googlebot', 'Bingbot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckAssistBot', 'Amazonbot', 'CCBot']
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('# Googlebot covers Search and AI Overviews. Bingbot supports Bing and Copilot.\n# Search, user retrieval and training agents retain their existing access.\n' + ''.join('User-agent: %s\nAllow: /\n\n' % b for b in bots) + 'User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % BASE)
    L = ['# UTS Service', '', '> ' + SUMMARY + ' Based at 50 Alness St, Unit 1, North York, ON M3J 2G9. Phone %s. Email %s.' % (PHONE, EMAIL), '',
         'UTS Service works for property managers, condo boards, retail and franchise operators, offices and public sector buildings. Customers are buildings and businesses, not individual homeowners.', '', '## Services']
    L += ['- [%s](%s/services/%s/): %s' % (s['name'], BASE, s['slug'], s['answer']) for s in SERVICES]
    L += ['- [Building Program](%s/building-program/): One account for every lock, reader and door across a portfolio of buildings.' % BASE, '- [Emergency service](%s/emergency-service/): 24/7 building door, lock and access emergencies. Call %s.' % (BASE, PHONE), '', '## Who we serve']
    L += ['- [%s](%s/industries/%s/): %s' % (i['name'], BASE, i['slug'], i['answer']) for i in INDUSTRIES]
    L += ['', '## Service areas'] + ['- [%s](%s/service-areas/%s/): %s' % (r[1], BASE, r[0], ', '.join(r[2])) for r in REGIONS]
    guides = ['', '## Knowledge centre', '- [All guides](%s/knowledge-centre/)' % BASE]
    guides += ['- [%s](%s/%s)' % (title, BASE, path) for title,path,_ in list(map(guide_link, GUIDES)) + reading()]
    specialties = ['', '## Specialized services'] + [
        '- [%s](%s/%s): %s' % (d['h1'], BASE, d['path'], d['desc']) for d in SPECIALTIES]
    L += specialties
    L += guides
    L += ['', '## Company', '- [Full reference with every question and answer](%s/llms-full.txt)' % BASE, '- [About](%s/about/)' % BASE, '- [FAQ](%s/faq/)' % BASE, '- [Contact](%s/contact/)' % BASE, '- [Request service](%s/contact/#request)' % BASE, '']
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(L))
    F = ['# UTS Service: full reference', '', SUMMARY, '',
         '## Contact', '- Business name: UTS Service Inc', '- Address: 50 Alness St, Unit 1, North York, ON M3J 2G9, Canada', '- Phone: %s' % PHONE, '- Email: %s' % EMAIL, '- Website: %s/' % BASE, '- Request service: %s/contact/#request' % BASE, '',
         '## Who we work for', 'Property managers, condo boards, landlords, retail and franchise operators, offices and public sector buildings. Not individual homeowners.', '',
         '## Services']
    for s in SERVICES:
        F += ['', '### %s' % s['name'], BASE + '/services/' + s['slug'] + '/', s['answer'], ''] + ['- %s: %s' % x for x in s['do']] + ['', 'Questions:'] + ['- Q: %s\n  A: %s' % qa for qa in s['faqs']]
    F += ['', '### Building Program', 'One account for every lock, reader and door across a portfolio of buildings: fob management, master key systems, scheduled checks and a priority line.', '', '## Building types']
    for i in INDUSTRIES:
        F += ['', '### %s' % i['name'], i['answer']] + ['- Q: %s\n  A: %s' % qa for qa in i['faqs']]
    F += ['', '## Service areas']
    for r in REGIONS:
        F += ['', '### %s' % r[1], 'Cities and towns: %s.' % ', '.join(r[2]), REGION_COPY[r[0]][0]]
    F += specialties
    for d in SPECIALTIES:
        F += ['', '### ' + d['name'], d['answer']]
        F += ['- Q: %s\n  A: %s' % qa for qa in d['faqs']]
    F += guides + ['', '24/7 emergency service: %s/emergency-service/' % BASE]
    F += ['', '## General questions'] + ['- Q: %s\n  A: %s' % qa for qa in GENERAL_FAQS] + ['']
    open(os.path.join(ROOT, 'llms-full.txt'), 'w', encoding='utf-8').write('\n'.join(F))
    print('built', len(out_pages), 'pages')

if __name__ == '__main__':
    build()

MAINTENANCE = dict(
    slug='maintenance', name='Door maintenance', img='svc-repair',
    alt='Closer and hinge on a glass entrance door',
    title='Commercial Door Maintenance in Toronto and the GTA | UTS Service',
    desc='Talk to UTS Service about routine maintenance for commercial and apartment building doors, including automatic doors, closers, locks and storefronts.',
    h1='Plan routine maintenance for your building’s doors',
    hero_lede='For property managers looking after commercial and multi-residential buildings in Toronto and the GTA.',
    lede='Plan checks around the entrances your tenants, staff and visitors rely on most.',
    q='Which doors should we schedule first?',
    answer='Start with the busiest entrance, the accessible route and any door with repeat service calls. The scope depends on your building. We discuss which doors and equipment to include before the visit. If a door is unsafe or will not secure, call for 24/7 emergency service instead of waiting for a scheduled visit.',
    do=[
        ('Closing and latching', 'Check whether the door returns to its frame and catches without an extra pull.'),
        ('Hinges and pivots', 'Look for wear and uneven gaps between the door and frame.'),
        ('Locks and strikes', 'Review binding keys and latches that scrape the strike.'),
        ('Automatic entrances', 'Check how the door moves and responds to the push button.'),
        ('Controlled entry', 'Compare reader responses with what the lock and door actually do.'),
        ('Recurring faults', 'Review past service calls for patterns, such as a lobby door that sticks each winter.')],
    signs=['The lobby door sticks in winter', 'Someone has to pull the automatic door closed',
           'The accessible door button works only in one spot', 'The same entrance keeps appearing in the repair log'],
    faqs=[
        ('How often should we schedule door maintenance?', 'Use the equipment instructions, traffic level and repair history to plan visits. A busy lobby and a seldom-used storage door may need different schedules.'),
        ('What should we prepare before a maintenance visit?', 'List each entrance by name, the symptoms and when they occur. Include the person who can authorize access and any restrictions on work hours.')],
    visit_faqs=[
        ('Should we send access codes?', 'No. Give us the name of the person who can arrange access. Leave out passwords, fob codes and key codes.'),
        ('Can we include several buildings?', 'Yes. Include each address and list the entrances you want us to look at there.'),
        ('Can maintenance prevent every breakdown?', 'No. A visit may reveal wear or a recurring fault, but equipment can still fail.'),
        ('Which problems should we report right away?', 'If the building cannot be secured, a door moves unpredictably or an exit is affected, don’t wait for a routine visit. Keep people clear, follow building procedures and call 647-676-4408 for service. Call 911 if there is immediate danger.')])

# Each guide links to the corresponding service and vice versa.
GUIDES = {
    'door-repair': ('door-wont-latch', 'Why a commercial door closes but fails to latch',
        'A closer moves the door back to the frame. The latch must still enter the strike. Where the door stops helps distinguish the two problems.',
        [('Watch the last few centimetres', 'From a safe position, observe a normal closing cycle. A door that stops before reaching the frame may be rubbing, meeting resistance from a seal or working against air pressure. Note whether the second vestibule door was open.'),
         ('Listen for contact', 'A metallic tap followed by a rebound can mean the latch is meeting the edge of the strike. A worn pivot can change the height of the latch. Increasing closer force alone can make the impact harder.'),
         ('Record the conditions', 'Log the entrance, time and weather. For example, “east lobby rebounds on windy mornings but closes normally in the afternoon” gives a technician a condition to reproduce.'),
         ('Escalate a security problem', 'If the entrance cannot be secured, call for emergency service. Leave adjustments to a technician, especially on fire doors and exit hardware.')]),
    'automatic-doors': ('automatic-door-faults', 'What to report when an automatic entrance stops working',
        'Describe the part of the opening cycle that failed. No movement, a partial swing and unexpected reopening point to different checks.',
        [('Start with safe access', 'Keep people clear of unpredictable movement and direct visitors to a safe accessible entrance where available. Follow the building emergency plan if an exit is affected.'),
         ('Identify the activation point', 'Note whether the original report involved an inside plate, an outside plate or approach detection. A failure reported at only one plate helps narrow the inspection to that input and its connection.'),
         ('Describe the motion', 'Did the door start to open while still latched, stop midway or reverse while closing? A technician may need to check release timing, mechanical resistance or the detection area. Never stand in the path to test a sensor.'),
         ('Include intermittent details', 'Record the time, weather and any recent power interruption. Report unexpected contact immediately. Do not bypass sensors or force the door through its travel.')]),
    'locksmith': ('rekey-or-replace', 'Rekey or replace a commercial lock after a tenant change?',
        'Rekeying changes which key operates a compatible cylinder. Replacement is worth considering when hardware is worn, damaged or incompatible with the building key system.',
        [('Map the old key', 'List the suite, shared storage and other rooms the departing tenant could open. Changing only the suite cylinder leaves any shared keys in circulation.'),
         ('Separate wear from access', 'If the key has been binding or the latch catches, report that separately. A new key combination will not correct a misaligned door or repair a worn latch.'),
         ('Plan the handover', 'Have an authorized manager confirm which staff still need access and whether a building master must continue to work. Share sensitive key records through an approved secure channel.'),
         ('Close the record', 'Record who received each new key and collect superseded copies. Revoke electronic credentials separately. Rekeying does not change a fob permission.')]),
    'access-control': ('fob-entry', 'Why a fob is accepted but the door stays locked',
        'A reader indication alone does not prove that a door released. Compare the access event with the physical symptom before ordering replacement fobs.',
        [('Check the scope', 'Ask whether the issue affects one person, everyone at one entrance or several doors. One person may have an expired permission. Multiple users at a single door suggest checking that opening.'),
         ('Match the time', 'An authorized administrator can compare the reported time and door name with the event log. A denial calls for a review of schedules and permissions. No recorded event may indicate a communication problem.'),
         ('Distinguish release from movement', 'A granted event records a decision. It does not confirm that the lock moved. Pressure against the strike can prevent release even when the controller grants entry.'),
         ('Protect resident data', 'Give the service team the door name, timestamp and event result. Keep credential numbers and resident records out of public forms. Escalate any issue affecting safe exit immediately.')]),
    'maintenance': ('door-maintenance-log', 'How to build a useful door maintenance log',
        'Give each opening a permanent name. A consistent door ID lets managers connect repeat complaints even when tenants describe them differently.',
        [('Number the openings', 'Use a site, floor and door label such as West Building – Ground – Vestibule Outer. Treat the inner and outer doors as separate openings so a repair is assigned to the correct hardware.'),
         ('Capture the symptom', 'Keep fields for date, traffic conditions, observed behaviour and impact. Write “latch misses after deliveries” instead of guessing which part needs replacement.'),
         ('Document the outcome', 'Record the service date, work completed and follow-up owner. If the fault happens only during morning deliveries, check the outcome under those conditions before closing the entry.'),
         ('Use the history', 'Group repeat calls by opening before scheduling maintenance. Check manufacturer guidance for each operator and keep required inspection records separately. Urgent exit or security problems need immediate attention.')])
}

AREA_NOTES = {
    'toronto': ('Condo lobby in Toronto', 'For a tower with two street entrances, give the street facing the affected door and the concierge desk location. Identify the outer vestibule, inner lobby or garage connection so the crew can find the right opening.', 'door-repair'),
    'peel': ('Retail plaza in Mississauga or Brampton', 'Include the unit number and whether the fault is at the storefront or shared delivery entrance. Confirm who can authorize work on common doors before scheduling a visit.', 'locksmith'),
    'york': ('Multiple sites in York Region', 'For a portfolio spanning Vaughan and Markham, pair each reader name with a street address. If the same credential fails at both sites, tell the administrator before requesting two hardware visits.', 'access-control'),
    'durham': ('Accessible entrance in Durham', 'For a clinic in Ajax or Whitby, identify the entrance patients use from accessible parking. Tell reception which route remains available during service and flag any loss of accessible entry when calling.', 'automatic-doors'),
    'halton': ('Scheduled visits in Halton', 'For a site with separate office and shipping entrances in Milton or Oakville, list delivery windows and report which doors see cart traffic. This helps plan checks without interrupting unloading.', 'maintenance'),
    'southern-ontario': ('Planning a visit beyond the GTA', 'For sites in Hamilton, Barrie or Waterloo, call with the postal code to confirm timing. Group non-urgent work by address and identify a local keyholder for each stop. Call immediately for an unsecured entrance.', 'maintenance')
}

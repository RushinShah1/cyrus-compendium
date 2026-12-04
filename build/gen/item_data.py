ITEM_ROLES = [('damage', 'Offense'), ('shieldmagic', 'Defense'), ('position', 'Mobility'), ('clock', 'Action economy'),
              ('arcane', 'Spellcasting'), ('utility', 'Utility')]
# name: dict(r=ratings, g=grade, cat=category, slot=slot, plan=(level, 'Core'|'Option'|'Situational') or None, band, ev)
I = {}


def i(n, r, g, cat, slot, plan, band, ev):
    I[n] = dict(r=r, g=g, cat=cat, slot=slot, plan=plan, band=band, ev=ev)


# ───────── Weapon property runes (Aspera) ─────────
i('Ghost Touch', '200003', 'C', 'Weapon rune', 'Weapon property', (4, 'Situational'), 'Levels 4–8',
  "Ghost Touch lets Aspera hit incorporeal creatures fully, which matters only if incorporeal enemies appear before Astral can be afforded at 8. Astral includes the same effect and adds damage, so Ghost Touch is worth buying only as a temporary measure when such enemies are known to be coming at low level.")
i('Fearsome', '410002', 'A', 'Weapon rune', 'Weapon property', (5, 'Core'), 'Levels 5–7, then 10+; greater from 12',
  "Fearsome makes every critical hit frighten the target, which lowers its AC, attacks and saves against everyone fighting it. Cyrus scores critical hits most often against off-guard targets, from flanking, Trip and invisibility, and when Sure Strike lets him roll twice, so it takes effect regularly in the fights where he arranges those advantages, and it is the best property rune available at 5. The greater version at 12 frightens 2, which keeps it worth a slot alongside a damage rune. It does nothing against creatures immune to fear, and it adds nothing if his allies are already keeping the target frightened. Aspera has only one property slot until +2 weapon potency at 10, so when Astral arrives at 8 Fearsome moves to a runestone and returns in the second slot at 10.")
i('Rooting', '230003', 'B', 'Weapon rune', 'Weapon property', (7, 'Option'), 'Levels 7+, major from 15',
  "Rooting immobilises the target for a round on a critical hit, with no saving throw, and makes it clumsy 1 while the roots hold. The target can Escape, but that costs it an action and counts as an attack for its multiple attack penalty, so even the cheapest version takes an action from any enemy, and the later versions only make the Escape harder. It works on creatures immune to fear, which Fearsome does not, and it keeps a mobile enemy, or one making for the spellcasters behind him, inside Aspera's reach. It adds nothing on ordinary hits. It is the rune that replaces Fearsome against enemies immune to fear, and the leading choice for a fourth slot at 18.")
i('Astral', '400004', 'A', 'Weapon rune', 'Weapon property', (8, 'Core'), 'Levels 8+, greater from 15',
  "Astral adds spirit damage to every hit and includes Ghost Touch, so one rune covers incorporeal enemies and adds damage the rest of the time. It is the best general rune at 8, and a critical hit can force a possessing spirit out of its host. Constructs and other creatures without a spirit ignore the extra damage, and against those Frost or Shock is the better rune.")
i('Frost', '300002', 'B', 'Weapon rune', 'Weapon property', (8, 'Option'), 'Levels 8+, greater from 15',
  "Frost adds cold damage to every hit, and a critical hit slows the target for a round if it fails a Fortitude save. The save DC is fixed and Fortitude is the strong save of most dangerous enemies, so it slows weaker enemies and almost never a strong one, against which it is simply a damage rune. Cold is resisted more often than electricity or acid and less often than fire. It is the energy rune to bring against a known weakness to cold.")
i('Flaming', '300002', 'B', 'Weapon rune', 'Weapon property', (8, 'Option'), 'Levels 8+, greater from 15',
  "Flaming adds fire damage to every hit and persistent fire on a critical hit, 2d10 in the greater version, which is the largest additional damage among the energy runes and allows no save. Fire is the most often resisted element, although the greater rune ignores resistance, if not immunity. It is the damage choice for a spare slot at high level and the rune to bring against a known weakness to fire.")
i('Shock', '300002', 'B', 'Weapon rune', 'Weapon property', (8, 'Option'), 'Levels 8+, greater from 15',
  "Shock adds electricity damage to every hit, and critical hits arc to two more creatures nearby. Electricity is resisted less often than fire or cold, which makes it the most dependable energy rune when no weakness is known, and the arc matters only when enemies stand close together.")
i('Cunning', '000202', 'C', 'Weapon rune', 'Weapon property', (5, 'Situational'), 'Levels 5+',
  "Once a minute, after Cyrus hits and damages a creature that has blood, Cunning lets him Recall Knowledge about it as a free action, with a bonus equal to Aspera's potency and +2 more after a critical hit. That lets him Recall Knowledge in the course of attacking without spending an action, but it needs one of Aspera's property slots, which are also wanted for Fearsome, Astral and the elemental runes, all of which add more to most fights, and it does nothing against bloodless creatures such as constructs and many undead.")
i('Wounding', '300002', 'C', 'Weapon rune', 'Weapon property', None, 'Levels 7+',
  "Wounding adds persistent bleed on every hit. Persistent damage of the same type doesn't stack, and many dangerous enemies resist or ignore bleed, so the elemental runes do more.")
i('Grievous', '220002', 'D', 'Weapon rune', 'Weapon property', None, 'Levels 9+',
  "Grievous improves critical specialisation effects, which Cyrus doesn't get from his class.")
i('Shifting', '000202', 'D', 'Weapon rune', 'Weapon property', None, 'Levels 6+',
  "Shifting turns Aspera into another weapon, but Cyrus relies on Aspera's own traits, so he has no reason to change its form.")

# ───────── Armour property runes ─────────
i('Mobile', '000430', 'A', 'Armour rune', 'Armour property', (11, 'Core'), 'Levels 5–7, and from 11',
  "Mobile lets Cyrus Step 10 feet once a turn. For someone fighting with a reach weapon that is a real improvement, because he can step out from beside an enemy to 10 feet, or into a flanking square, without provoking the reactions that ordinary movement triggers, and with Running Recharge a single action both recharges Spellstrike and makes that Step. It is the only way open to him to lengthen a Step, since the other sources are other classes' feats or stances that can't be used alongside Arcane Cascade. It fills the armour's only slot from 5 until Sunweave takes it at 7, and it returns beside Sunweave when the armour gains a second slot at 11, because he can use it on almost every turn.")
i('Convincing', '000002', 'C', 'Armour rune', 'Armour property', (5, 'Situational'), 'Levels 5+, greater from 8, major from 16',
  "Convincing gives +1 to Diplomacy checks to Make an Impression and Request, +2 from the greater version at 8 and +3 from the major version at 16, without using an investment slot. It needs one of the armour's property slots, which Mobile, Sunweave and Fortification are due to fill, and the Shawl of Seasons already gives +2 to Make an Impression, so it is worth a slot only if social scenes come to matter more than those runes.")
i('Moonweave', '010002', 'C', 'Armour rune', 'Armour property', None, 'Levels 5+',
  "Moonweave adds a few Hit Points to each magical heal Cyrus receives. The early amounts are small, and repeated healing from the same effect only benefits once, so Mobile and Sunweave do more with the slot.")
i('Sunweave', '000304', 'A', 'Armour rune', 'Armour property', (7, 'Core'), 'Levels 7+, greater from 11',
  "Sunweave gives an item bonus to Perception and a daily fortune roll on initiative. Acting before the enemy lets Cyrus Trip it, change position or arrange a flank before it moves, and that is when his turns are worth most. It is the preferred general-purpose armour rune and stays in the first slot at every level after. The Perception bonus overlaps with other item bonuses such as Obsidian Goggles.")
i('Fortification', '050000', 'A', 'Armour rune', 'Armour property', (18, 'Core'), 'Levels 12+, greater from 18',
  "Fortification gives a chance to turn every critical hit against Cyrus into an ordinary hit. At high level it is critical hits that bring down those who fight at the front, so its greater version is the third armour rune at 18, where the flat check succeeds on 14 or higher. Before that, the standard rune turns only one critical hit in five into an ordinary hit, so the second slot at 11 goes to Mobile, which he uses on almost every turn, and Fortification takes its place only if critical hits start to decide fights against him. It adds 1 Bulk and raises the armour's Strength threshold by 1, so Lattice Armor needs Strength +4 instead of +3 to avoid its check and Speed penalties, which Cyrus's Strength should already meet by 12.")

# ───────── Spellhearts (attached to Aspera or the armour) ─────────
i('Clay Sphere', '410103', 'A', 'Spellheart', 'Attachment', (3, 'Core'), 'Levels 3–10, greater from 6',
  "Clay Sphere casts Gouging Claw from the item, which frees a cantrip slot. Casting a morph spell through it also gives Aspera all three physical damage types for a minute and raises its damage die by one step until the end of Cyrus's next turn, so the following Strikes hit harder and get past physical resistances. The greater version at 6 adds a daily Enlarge, which makes him Large and takes Aspera's reach to 15 feet for a fight. It is the best attachment for Aspera until the greater Phantasmal Doorknob at 10, when it can move to the armour's attachment slot. There it loses the weapon effect but still casts Gouging Claw and the daily Enlarge. That slot is also where Cyrus's best talismans go, so the move is only worth it if the daily Enlarge matters more than a Mortalis Coin or Emerald Grasshopper.")
i('Flaming Star', '300101', 'B', 'Spellheart', 'Attachment', (3, 'Option'), 'Levels 3–12',
  "Flaming Star casts Ignition from the item and adds fire damage to Aspera's Strikes until the end of Cyrus's next turn after a fire spell cast through it. The greater version adds a daily Fireball at the item's own DC. It is the leading alternative to Clay Sphere if Cyrus wants a source of fire damage, although fire is the most commonly resisted element.")
i('Jolt Coil', '300101', 'B', 'Spellheart', 'Attachment', (3, 'Option'), 'Levels 3–12',
  "Jolt Coil casts Electric Arc from the item and adds electricity damage to follow-up Strikes. The greater version adds a daily Lightning Bolt at the item's DC, which is useful if Cyrus has no dependable area spell against Reflex. The weapon effect applies only to a Strike made soon after the spell, and his turns do not always include one.")
i('Phantasmal Doorknob', '420002', 'A', 'Spellheart', 'Attachment', (6, 'Option'), 'Levels 6+, greater from 10',
  "Phantasmal Doorknob's value lies in the effect it adds to Aspera's critical hits, which needs no action. The standard version dazzles on a critical hit, which is modest. The greater version at 10 blinds the target until the end of its next turn on a critical hit, which forces flat checks on every attack it makes and leaves it off-guard. Because he so often attacks off-guard targets, he scores critical hits more often than his attack bonus alone would suggest, and blinding a powerful enemy for a round is worth a great deal when it happens, so this is the strongest attachment for Aspera from 10. A creature that has been blinded this way is immune for a day, so it works once on each enemy.")
i('Warding Statuette', '030102', 'C', 'Spellheart', 'Attachment', (7, 'Situational'), 'Levels 7+',
  "Warding Statuette gives a creature next to the target a small AC bonus when Cyrus hits. At 10-foot reach he is rarely next to his target, so the bonus usually goes to the ally in melee with it. That is a modest benefit to give an attachment slot to.")

# ───────── Worn and held items ─────────
i('Ancestral Geometry', '050012', 'A', 'Worn item', 'Invested', (3, 'Core'), 'Levels 2+',
  "Ancestral Geometry records the higher of two d20 rolls each morning, along with a random save type, and Cyrus can use that roll in place of one save of that type during the day. A high stored roll can turn a failed save against a dangerous effect into a success, and the tattoo also gives a Lore bonus that fits the Val'Dira family. Its limits are the random save type and the reaction it uses, but for its level it is excellent protection.")
i("Healer's Gloves", '040003', 'A', 'Worn item', 'Invested', (4, 'Core'), 'Levels 4+, greater from 9',
  "Healer's Gloves heal an adjacent ally for one action once a day, which gets a downed or nearly downed ally back into the fight without waiting for a healer. It is a manipulate activation, so Cyrus needs a hand free. The greater version at 9 heals enough to matter at higher levels.")
i('Kindler Cameo', '051002', 'A', 'Worn item', 'Invested, held', (7, 'Core'), 'Levels 7+',
  "Once a day, Kindler Cameo heals Cyrus by a large amount for its level, ends every persistent damage effect on him at once and gives a +2 status bonus to Will saves for a minute. Ending persistent damage on its own can save a fight against fire, acid or bleed. It is held in one hand to activate, so it goes well with a Retrieval Belt, which puts it in his hand as a free action. The healing doesn't scale, so it is strongest from 7 to the early teens, and still useful after a fight.")
i('Red Thread Knot', '050000', 'A', 'Worn item', 'Invested', (7, 'Option'), 'Levels 7+',
  "Red Thread Knot turns a critically failed save into a failure, as a reaction, up to six times in total. At high level a critically failed save is what most often removes a character from a fight, and the knot needs no hands. It uses Cyrus's reaction, which he also wants for Reactive Strike, and the six uses are finite, so it is best kept for saves where a critical failure would decide the fight.")
i('Shawl of Seasons', '000403', 'A', 'Worn item', 'Invested', (5, 'Core'), 'Levels 5+',
  "Set to spring, the shawl gives a +5-foot item bonus to Speed until the next preparations, which takes Cyrus to 40 feet in Arcane Cascade and extends Dimensional Assault. It also gives +2 to Make an Impression, which suits someone who relies on Diplomacy. Boots give the same kind of bonus to Speed, so it is replaced only when greater Boots of Bounding or Propulsive Boots arrive.")
i('Boots of Bounding', '000402', 'B', 'Worn item', 'Invested', (14, 'Option'), 'Levels 7+, greater from 14',
  "Boots of Bounding give an item bonus to Speed and better jumps. The standard version's +5 feet doesn't stack with the Shawl of Seasons, so it only matters if the shawl isn't worn. The greater version at 14 gives +10 feet, which is the larger land Speed of the two late footwear options.")
i('Propulsive Boots', '000542', 'A', 'Worn item', 'Invested', (13, 'Option'), 'Levels 13+',
  "Propulsive Boots give +5 feet of Speed and, once a day, a minute of quickened that can only be used to move. An extra action for movement in every turn of the day's main fight lets Cyrus reach a flanking square and still Spellstrike and recharge. Greater Boots of Bounding give more Speed at all times, but the daily minute of being quickened does more for his turns.")
i('Winged Sandals', '000402', 'C', 'Worn item', 'Invested', (10, 'Situational'), 'Levels 10+',
  "Winged Sandals give a 30-foot fly Speed for 10 minutes once a day and automatic fall protection. They are excellent on a day that involves a great deal of climbing and height, but for everyday wear the items that add land Speed are better.")
i('Obsidian Goggles', '010003', 'B', 'Worn item', 'Invested', (11, 'Core'), 'Levels 5+, greater from 11',
  "Cyrus is human, so he has no darkvision. The standard goggles give it for an hour a day, and the greater version at 11 gives it whenever he wants along with a larger Perception bonus. That bonus overlaps with Sunweave's, so the reason to buy the goggles is the vision, and the greater pair is well worth its price at 11.")
i('Echo Receptors', '210003', 'B', 'Worn item', 'Invested', (10, 'Situational'), 'Levels 10+',
  "Echo Receptors give precise hearing to 40 feet, which lets Cyrus pinpoint invisible enemies and ignore darkness within 40 feet. They deal with the problem well if darkness or invisibility keeps costing him turns. As a graft they alter his body, so the decision is about the character as much as about the benefit.")
i('Lifting Belt', '200102', 'C', 'Worn item', 'Invested', (4, 'Option'), 'Levels 4–8',
  "Lifting Belt gives +1 to Athletics. When Cyrus Trips with Aspera he already adds the weapon's potency bonus, so the belt only helps other Athletics checks such as Escape, climbing and Force Open. It is worn as a belt, so it cannot be worn with the Retrieval Belt.")
i('Armbands of Athleticism', '200103', 'C', 'Worn item', 'Invested', (9, 'Option'), 'Levels 9–10',
  "Armbands give +2 to Athletics and better climbing and swimming. Like the Lifting Belt, they don't add to Trips with Aspera once its potency bonus matches, so their value is in Athletics checks outside weapon Trips. They don't use the belt slot, which leaves it free for the Retrieval Belt.")
i("Mage's Hat", '000013', 'B', 'Worn item', 'Invested', (3, 'Option'), 'Levels 3+',
  "Mage's Hat gives +1 to Arcana and Prestidigitation. Arcana is Cyrus's main skill for Recall Knowledge and he is the one who identifies creatures and magic for his allies, so it is the most useful of the early skill items. The Master Magus Ring at 11 gives a larger Arcana bonus.")
i("Diplomat's Badge", '000003', 'B', 'Worn item', 'Invested', (5, 'Option'), 'Levels 5+',
  "Diplomat's Badge gives +1 to Diplomacy, rising to +2 with a group Cyrus identifies each day. The daily activation is a DC 20 Recall Knowledge check, usually with Society, and the group can be a human ethnicity or a whole non-human ancestry such as dwarves. When he does much of the talking, it is a good early skill item, though the check is only about 60% at 5 while Society is trained.")
i('Choker of Elocution', '000003', 'B', 'Worn item', 'Invested', (6, 'Option'), 'Levels 6+',
  "Choker of Elocution gives +1 to Society and fluency in a chosen language and its customs. It suits court and diplomatic scenes where a language barrier or a social mistake would be costly.")
i('Scholarly Journal', '000003', 'C', 'Held item', 'Held', (3, 'Situational'), 'Levels 3+',
  "A Scholarly Journal gives +1 to Recall Knowledge on one narrow subject after a minute of reading. A compendium covers a broader topic. It is an inexpensive preparation for a subject that is known to recur, such as one kind of creature or a particular city.")
i("Tactician's Helm", '000342', 'A', 'Worn item', 'Invested', (6, 'Core'), 'Levels 6+',
  "Tactician's Helm gives +1 to Warfare Lore, the skill Improvise Strategy rolls, and stores a charge each time Cyrus hits with Reactive Strike. Once an hour he spends a charge and one action to Stride twice, to Interact up to three times, or to gain a +2 status bonus to Athletics and Acrobatics for the turn. Two Strides for one action amounts to an extra action for a magus, who is always one short, and three Interacts in one action cover drawing a scroll or potion and taking hold of Aspera again. The status bonus adds to Trips made with Aspera, which use the weapon's potency as their item bonus. With a reach weapon he makes a Reactive Strike in most fights, and the helm holds two charges through the day, so a charge is usually in hand before the fight that needs it. It is the cheapest way to gain an action before Propulsive Boots.")
i('Retrieval Belt', '000503', 'A', 'Worn item', 'Invested', (7, 'Core'), 'Levels 7+, greater from 9',
  "Retrieval Belt puts a stored item into a free hand as a free action, which removes the action of drawing from the use of a scroll, a potion or the Kindler Cameo. Cyrus still has to take hold of Aspera again afterwards, but each use of an item costs one action fewer. The greater version at 9 holds three items, which lets him choose the right one for the fight. It is the main reason that scrolls and items for particular situations become practical for him.")
i('Ring of Wizardry', '000060', 'S', 'Worn item', 'Invested', (7, 'Core'), 'Type I 7, II 10, III 12, IV 14',
  "Ring of Wizardry adds arcane spell slots each day: two rank-1 slots for Type I, and at Types II, III and IV two slots of the next ranks up plus one below. Cyrus has two slots of each rank, so Type I doubles his rank-1 slots for Sure Strike and utility, and Type IV at 14 takes rank 4 from two slots to four and rank 3 from two to three. That gives him more spells for Spellstrike and room for defensive and other useful spells without giving up either. Only one such ring works in a day, and the slots are lost if it is removed.")
i('Endless Grimoire', '000050', 'A', 'Held item', 'Held during preparations', (6, 'Core'), '6, greater 10, major 14, true 18',
  "Endless Grimoire lets Cyrus prepare one extra spell each day, at rank 1, 3, 5 or 7 depending on the version, as long as he uses it during his preparations. It costs nothing in combat because it only needs to be held while preparing. Together with the Ring of Wizardry it adds four slots a day from level 10, about a third more than his own two per rank, which leaves room for spells of general use alongside his attack spells.")
i('Accolade Robe', '000003', 'C', 'Worn item', 'Invested', (10, 'Situational'), 'Levels 10+',
  "Accolade Robe gives +2 to Arcana and a one-action activation to pull an academic item from its pockets and Recall Knowledge. Its extra Focus Point can be spent only on wizard school spells, which Cyrus does not have. The Master Magus Ring gives the same Arcana bonus at 11 with far better activations.")

i('Pendant of the Occult', '100003', 'B', 'Worn item', 'Invested', (3, 'Option'), 'Levels 3+, greater from 9',
  "Pendant of the Occult gives +1 to Occultism, or +2 from the greater version at 9, and lets Cyrus cast Guidance as a cantrip at will, which gives an ally +1 to one check and frees a cantrip slot. Occultism covers aberrations, spirits, oozes and other occult creatures that Arcana and Society don't. While his Occultism remains trained, the cantrip is the main reason to wear it, and the greater version, which adds a daily Dream Message, is worth buying only if he raises Occultism to expert.")
i('Pristine Epaulets', '010002', 'B', 'Worn item', 'Invested', (5, 'Option'), 'Levels 5+',
  "Pristine Epaulets give +1 to Society and Warfare Lore, both skills Cyrus uses, and once a day let him reroll a critically failed Diplomacy check. Critical failures in negotiation are rare, but they are the result that sours a deal or turns a meeting hostile, so the reroll protects the scenes in which the most is at stake.")
i('Cloak of Social Graces', '220002', 'B', 'Worn item', 'Invested', (7, 'Option'), 'Levels 7+, greater from 13',
  "Cloak of Social Graces gives +1 to Diplomacy, or +2 from the greater version at 13, and once a day casts Heroism on Cyrus for a minute, at 6th rank from the greater version. A free Heroism is valuable when a divine caster's slots are needed elsewhere. The activation takes two actions, so it is best used just before a fight he can see coming. It is worn as a cloak, so it cannot be worn with the Cloak of Illusions, which is useful until 10.")
i("Messenger's Ring", '000102', 'B', 'Worn item', 'Invested', (9, 'Option'), 'Levels 9+',
  "Messenger's Ring gives +2 to Diplomacy, Message as an arcane innate spell at will and a daily Animal Messenger. Having Message at will frees a cantrip slot and lets him and his allies coordinate quietly. Only the highest item bonus to Diplomacy applies, so it overlaps with the Diplomat's Badge and Cloak of Social Graces, and Cyrus needs only one of the three at a time.")
i('Humbug Pocket', '000002', 'C', 'Worn item', 'Invested', (9, 'Situational'), 'Levels 9+',
  "Humbug Pocket gives +2 to Society and, once an hour, produces a forged document on demand that lasts an hour. Papers, passes and letters of introduction can open doors in towns and cities, but the need arises only now and then, so the Pristine Epaulets or the Choker of Elocution are the more reliable Society items.")
i('Thousand-Blade Thesis', '100202', 'C', 'Held item', 'Invested, held', (9, 'Situational'), 'Levels 9+',
  "Thousand-Blade Thesis gives +2 to Warfare Lore checks to Recall Knowledge while held in one hand, stores 5 Bulk of weapons, and once a day gives a minute in which Cyrus can draw stored weapons as a free action. Holding it means taking a hand off Aspera, so the Lore bonus is mainly for use outside combat. Its Instant Armory activation is worth having only if he carries several weapons worth changing to, such as cold iron or silver weapons for enemies with those weaknesses.")
i('Open Mind', '000303', 'A', 'Worn item', 'Invested', (10, 'Option'), 'Levels 10+',
  "Open Mind gives +1 to Lore checks and, once an hour for one action, the effects of Hypercognition: up to six Recall Knowledge actions at once. In a fight with several kinds of enemy, or against one creature with several things worth knowing, that is far more information than any other item gives for one action, so the most important question should come first. Reactions and free actions that are triggered by Recall Knowledge, such as Kreighton's Cognitive Crossover, cannot be used during it.")
i('Brooch of Inspiration', '000002', 'B', 'Worn item', 'Invested', (11, 'Situational'), 'Levels 8+, greater from 11',
  "Brooch of Inspiration gives +1 to Recall Knowledge with Lore skills, or +2 from the greater version at 11, and a two-action activation that rolls a Lore Recall Knowledge check twice, once a day or once an hour for the greater version. It helps only where Academia or Warfare Lore applies, such as armies, mercenary companies, battles, academies and arcane institutions, and two actions are a high price in a fight, so it is most useful outside combat. Its bonus is an item bonus, so it replaces the Lore bonuses from the Tactician's Helm, Open Mind and Thousand-Blade Thesis instead of adding to them.")
i('Master Magus Ring', '200450', 'S', 'Worn item', 'Invested', (11, 'Core'), 'Levels 11+',
  "Master Magus Ring is the best item made for his class. Once a day it gives a Focus Point for a conflux spell, which means one more Dimensional Assault or Dimensional Disappearance in the day's most important fight, and once a day it teleports Cyrus up to his Speed as a free action. The teleport can put him in reach without spending any of the actions he needs for Spellstrike and recharge. It also gives +2 to Arcana.")
i('Sash of Books', '340033', 'A', 'Worn item', 'Invested, apex', (17, 'Core'), 'Levels 17+',
  "Sash of Books is the apex item for Cyrus. In a fight against one strong enemy it does more than a Strength apex: one action gives +1 to hit that creature and +1 to AC and saves against it whatever he rolls, and +2 on a critical success, which two rolls with legendary Arcana make more likely than not against a creature of his level that Arcana identifies. The same check tells him which save to aim a spell at, so the action belongs on his first turn. The Intelligence raises his spell DC, and the daily Foresight costs no rank-9 slot.\n\nStrength would add 1 damage to each Strike, 1 to hit every creature he has not studied and 1 to Athletics, so Bracers of Strength are better against many equal enemies. The AC bonus does not add to Shield, and the sash takes the garment slot, which rules out an Accolade Robe.")
i('Bracers of Strength', '400003', 'A', 'Worn item', 'Invested, apex', (17, 'Option'), 'Levels 17+',
  "Bracers of Strength raise Strength, which improves the attack roll and damage of the Strike that carries every Spellstrike, and Athletics. They also give a large Athletics bonus. They are the Strength alternative to the Sash of Books. They are better over a fight against many enemies, because their bonus applies to every Strike, and worse against the one creature on which the sash is used.")
i('Crown of Intellect', '000044', 'A', 'Worn item', 'Invested, apex', (17, 'Option'), 'Levels 17+',
  "Crown of Intellect raises Intelligence, which improves spell DCs and every save spell Cyrus delivers through Spellstrike, plus a large bonus to Recall Knowledge and an hourly Hypercognition. It is the Intelligence apex item to take if the Sash of Books cannot be had, since it gives the same Intelligence and better Recall Knowledge, though without the bonuses against a studied creature or the daily Foresight.")

# ───────── Consumables ─────────
C = {}


def c(n, r, g, cat, ev):
    C[n] = dict(r=r, g=g, cat=cat, ev=ev)


c('Healing Potion', '040003', 'A', 'Healing and defence', "Keep one strong enough to survive the next hit. It heals at once, on Cyrus's own turn, without an ally's actions. Loaded in a Potion Patch it costs one action and both hands stay on Aspera; otherwise it costs a draw, the drink and a regrip.")
c('Potion Patch', '000503', 'S', 'Access and hands', "A loaded patch lets Cyrus drink the potion inside for one action without letting go of Aspera. That turns a healing potion or a Potion of Quickness from a three-action turn into a one-action turn. Only one patch works at a time, and its magic ends at the next daily preparations, so in practice it is one potion a day: usually the healing potion, or a Potion of Quickness before a planned fight. The lesser patch holds potions up to level 10, the moderate up to 15 and the greater any level.")
c('Retrieval Prism', '000403', 'B', 'Access and hands', "A Retrieval Prism puts one prepared item into a free hand as a free action. It does the Retrieval Belt's job for one item without using the belt slot or an investment, but it takes the armour's attachment slot.")
c("Cat's Eye Elixir", '300003', 'A', 'Weapon treatments', "Cat's Eye removes the flat check against concealed targets and lowers it against hidden ones within 30 feet. A Spellstrike that fails a flat check wastes the slot as well as the attack, so this protects his most expensive action against fog, blur and invisibility.")
c('Mistform Elixir', '040003', 'B', 'Healing and defence', "Mistform makes Cyrus concealed against targeted attacks. The moderate version lasts a minute and is the better dose to drink before a fight. It does nothing against area effects.")
c('Numbing Tonic', '040002', 'B', 'Healing and defence', "Numbing Tonic gives temporary Hit Points when drunk and again at the start of each of Cyrus's turns for a minute. It is an elixir, so it can't go in a Potion Patch; it is best drunk just before a fight against many attacks.")
c('Soothing Tonic', '030002', 'C', 'Healing and defence', "Soothing Tonic heals a little each round for a while. It suits recovery after a fight more than an emergency.")
c('Potion of Quickness', '000503', 'A', 'Healing and defence', "Potion of Quickness quickens Cyrus for a minute, giving an extra Strike or Stride each turn. In a Potion Patch it costs one action, which the extra action repays on the next turn, so in a long fight it is a large gain. It fits the basic patch's level limit.")
c('Transmuting Ingot', '400003', 'A', 'Weapon treatments', "A Transmuting Ingot makes Aspera count as a chosen material for a minute, which turns a known weakness to silver or cold iron into extra damage on every hit. Applying it costs an action, so use it before the fight or when Cyrus is out of reach.")
c('Potency Crystal', '200002', 'C', 'Weapon treatments', "A Potency Crystal gives temporary fundamental runes for one Strike. Aspera has its own runes, so it is only useful on the backup light hammer.")
c('Oil of Potency', '200002', 'C', 'Weapon treatments', "Oil of Potency gives a weapon temporary fundamental runes for a minute. It is a fallback for a backup weapon below the matching rune tier.")
c('Ghostbane Fulu', '300003', 'B', 'Weapon treatments', "Ghostbane Fulu activates after a hit and lets Aspera affect that particular incorporeal creature fully. It is affixed like a talisman, and Aspera can hold only one talisman or spellheart, so using it means removing the spellheart for that fight. It is a cheap answer to a known ghost before Astral.")
c('Escape Fulu', '040103', 'C', 'Movement', "Escape Fulu improves repeated Escape and Stealth checks for a minute. It is an armour talisman, so it takes the armour's attachment slot, and it is only worth affixing when a grappler is expected.")
c('Analysis Eye', '000003', 'C', 'Weapon treatments', "Analysis Eye reveals a weakness or resistance after a hit on several unfamiliar enemies. Magus's Analysis already covers most of this.")
c('Emerald Grasshopper', '000403', 'B', 'Movement', "Emerald Grasshopper is the clean combat jump with both hands on Aspera: one action for a 40-foot Leap. It solves gaps, ledges and rooftops that would otherwise stop a reach fighter. It is an armour talisman, so it shares the armour's single attachment slot with the Retrieval Prism, Mortalis Coin and any spellheart on the armour.")
c('Blast Boots', '000303', 'C', 'Movement', "Blast Boots power one planned big jump and still use the jump action. Emerald Grasshopper does the same with less setup.")
c('Gecko Pads', '000203', 'C', 'Movement', "Gecko Pads give a climb for a planned ascent. Gecko Grip covers the same need without the free-hand problem.")
c('Oil of Skating', '000202', 'C', 'Movement', "Oil of Skating speeds movement on smooth or downhill ground and struggles on anything else.")
c('Smoke Ball', '030203', 'C', 'Movement', "Smoke Ball conceals a cloud centred on Cyrus, which covers an escape. It also conceals enemies from the party, so warn allies first.")
c('Oil of Mending', '000002', 'C', 'Mission supplies', "Oil of Mending repairs a broken item. Bring one on expeditions where a broken tool or shield would matter.")
c('Energizing Tea', '200102', 'C', 'Mission supplies', "Energizing Tea gives an item bonus to a planned Athletics or Acrobatics challenge.")
c('Heartening Missive (Butterfly)', '000004', 'B', 'Mission supplies', "The butterfly Missive lets a known recipient improve one important Diplomacy or Performance check, provided it arrives in time. It can decide a negotiation.")
c('Bottled Lightning', '200102', 'C', 'Offense', "Bottled Lightning makes a target off-guard from range. It is better handed to an ally who is ready to throw it than thrown by Cyrus from a two-handed grip.")
c('Stumbling Fulu', '020002', 'C', 'Offense', "Stumbling Fulu needs access to the target's armour and has a fixed, low DC. It is a trick for an infiltration rather than a fight.")
c('Explosive Missive', '200002', 'C', 'Offense', "Explosive Missive is a planned burst delivered by messenger. Its fixed DC falls behind Cyrus's own spells.")
c('Blight Breath', '210002', 'C', 'Offense', "Blight Breath gives poison resistance while held and a short damaging cone. It is a niche pick for a poison-heavy enemy.")

# ───────── Additional permanent items (survey of the rules data) ─────────
# Weapon runes
i('Keen', '300001', 'C', 'Weapon rune', 'Weapon property', None, 'Levels 13+',
  "Keen makes a natural 19 a critical hit as long as it would have hit. That adds something only where a 19 is not a critical hit already, which means against an enemy well above his level when he has little help, and there it doubles his chance of a critical hit. Once the target is off-guard and frightened and he has a bonus of his own, a 19 is already a critical hit and Keen does nothing, and against weaker enemies it never matters. Its value falls as the help he gets from his allies improves, so a rune with an effect of its own is the better use of a slot.")
i('Ashen', '420002', 'A', 'Weapon rune', 'Weapon property', (16, 'Core'), 'Levels 9+, greater from 16',
  "Every hit with an Ashen weapon deals persistent fire damage and confuses the target for a round unless it succeeds at a Will save. It is the only effect rune that works on an ordinary hit, so it does not depend on critical hits or on help from his allies, and a confused enemy is off-guard, cannot use reactions and can only Strike at random. The save DC is fixed, 25 for the standard rune and 35 for the greater, so each version is strong for about two levels after it becomes available and weaker after that. Against an enemy two levels above him, the greater rune confuses on about one hit in five at 16 and one in twelve at 18. A confused creature can also try a DC 11 flat check to recover whenever an attack or spell damages it. The greater rune is Aspera's third rune at 16, and the standard one is an alternative to Fearsome at 10.")
i('Hooked', '320002', 'B', 'Weapon rune', 'Weapon property', (5, 'Option'), 'Levels 5+',
  "Because Aspera already has the trip trait, a Hooked rune lets Cyrus attempt a Trip as a reaction whenever he critically hits. A prone target is off-guard to him and to his allies and has to spend an action standing up, which can provoke his Reactive Strike. The Trip uses his multiple attack penalty if it happens on his own turn, so it is most reliable on a critical hit from his first attack. At 5 Aspera has only one property slot, and Fearsome is the better use of it, because frightening the target on every critical hit helps all his allies where Hooked gives only one more check.")
i('Impactful', '300002', 'B', 'Weapon rune', 'Weapon property', (10, 'Option'), 'Levels 10+, greater from 17',
  "Impactful adds 1d6 force damage to every hit. Force is rarely resisted, which makes it the most dependable of the plain damage runes, but its critical effect pushes the target 5 feet away, which is usually unhelpful to someone with a reach weapon who wants enemies to stay where he can hit them. It is a reasonable damage rune where Frost's cold is resisted.")
i('Brilliant', '310002', 'B', 'Weapon rune', 'Weapon property', (12, 'Option'), 'Levels 12+, greater from 18',
  "Brilliant adds 1d4 fire damage to every hit, plus 1d4 spirit damage against fiends and 1d4 vitality damage against undead, so against those enemies one rune delivers three damage types and can set off more than one weakness. A critical hit blinds the target for a round unless it succeeds at a Fortitude save, and its activation can end magical darkness within Aspera's reach. The standard rune's save DC is low by 16 and the greater version at 18 is expensive, so as a source of blindness it is weaker than the greater Phantasmal Doorknob, which allows no save. If the Doorknob is not on Aspera, Brilliant is the rune that restores a chance of blinding. It is a fair choice for a fourth slot for its range of damage types, and a strong one against fiends and undead.")
i('Corrosive', '300002', 'B', 'Weapon rune', 'Weapon property', (8, 'Option'), 'Levels 8+, greater from 15',
  "Corrosive adds 1d6 acid damage to every hit and damages the target's armour or raised shield on a critical hit. Acid is resisted less often than fire, so it is a dependable alternative to Frost, Flaming or Shock as a plain damage rune.")
i('Thundering', '300001', 'C', 'Weapon rune', 'Weapon property', (8, 'Option'), 'Levels 8+, greater from 15',
  "Thundering adds 1d6 sonic damage to every hit and can deafen the target on a critical hit. Deafened only matters against enemies that rely on auditory effects or verbal spellcasting checks, so the other damage runes have better critical effects.")
i('Nightmare', '310002', 'C', 'Weapon rune', 'Weapon property', None, 'Levels 9+',
  "Nightmare adds 1d6 mental damage, and a critical hit leaves the target stupefied 1, or frightened 2 as well if it was already stupefied. Mental damage and the fear effects are ignored by mindless creatures and by creatures immune to mental effects, so it falls behind Fearsome and Astral.")
i('Spell Reservoir', '300200', 'C', 'Weapon rune', 'Weapon property', None, 'Levels 13+',
  "Spell Reservoir stores one spell of rank 3 or lower, cast into the weapon over a minute, and releases it with a Strike for two actions; save spells use a fixed DC 30. In practice it gives Cyrus one extra Spellstrike-like attack per fight, such as a stored Slow, without spending his Spellstrike charge. It costs a property slot that Fearsome, Astral and Frost use every round, so it only fits if one of those is not needed.")
i('Quickstrike', '400300', 'C', 'Weapon rune', 'Weapon property', None, 'Levels 16+',
  "Quickstrike makes Cyrus permanently quickened, but the extra action can only be a Strike with Aspera. After a Spellstrike that Strike is at a −8 penalty, so it rarely hits. Hasted Assault at 14 already makes him quickened with an action usable for Stride or Strike, and quickened conditions don't add extra actions together, so the rune adds nothing on the turns he uses Hasted Assault.")
i('Vorpal', '400001', 'C', 'Weapon rune', 'Weapon property', None, 'Levels 17+',
  "Vorpal can decapitate a creature with a head on a natural 20 that critically hits and deals slashing damage, with a Fortitude save. It is an incapacitation effect, so it almost never works on the powerful enemies that matter at that level, and natural 20s are too rare to plan around.")
i('Bane', '300001', 'C', 'Weapon rune', 'Weapon property', (4, 'Situational'), 'Levels 4+',
  "Bane adds 1d6 damage against one creature type, such as fiends or dragons. It is worth a slot only when many enemies share that type, and the type is fixed when the rune is made.")

# Armour runes
i('Antimagic', '060000', 'A', 'Armour rune', 'Armour property', (18, 'Option'), 'Levels 15+',
  "Antimagic gives a +1 status bonus to saves against magic, and once a day it can try to counteract a spell that targets Cyrus or includes him in its area, as a rank-7 Dispel Magic with a +26 modifier. That reaction can stop a Disintegrate, a Dominate or a control spell outright, which matters most at the levels where a single failed save can take him out of a fight. It is the strongest choice for a fourth armour slot from high-grade djezet or orichalcum armour, or for the third slot at 18 in place of greater Fortification if spells threaten Cyrus more than critical hits. The reaction competes with Reactive Strike, but only once a day.")
i('Spellwatch', '050000', 'B', 'Armour rune', 'Armour property', (18, 'Option'), 'Levels 13+',
  "Spellwatch gives Cyrus a new saving throw against one hostile spell affecting him at the start of each of his turns, ending it on a success. It shortens slow, paralysis, confusion and similar control spells, and with master Will from level 9 those extra saves often succeed. It is the alternative to Antimagic for the third armour slot: Spellwatch helps after a spell lands, while Antimagic can stop it before it lands.")
i('Dread (Lesser)', '310000', 'B', 'Armour rune', 'Armour property', (12, 'Option'), 'Levels 6+, moderate from 12, greater from 18',
  "Dread makes frightened enemies within 30 feet that can see Cyrus attempt a Will save at the end of their turn, and on a failure their frightened value doesn't drop below 1. With Fearsome on Aspera and any ally who Demoralizes, it keeps the −1 to AC, attacks and saves on the enemy for several rounds instead of one. The lesser rune's DC 20 is low, so the rune becomes worthwhile with the moderate version at 12 (DC 29) and the greater at 18 (DC 38). It would take the second armour slot from Fortification or the third from Antimagic.")
i('Deathless', '040000', 'C', 'Armour rune', 'Armour property', None, 'Levels 7+',
  "Once a day Deathless reduces a new wounded or doomed condition by 1 as a reaction. That makes the next time Cyrus goes down less dangerous, which matters to someone who fights at the front. Before 11 the armour has one slot, and Sunweave helps in every fight, so Deathless is an option for later levels when a series of dangerous fights is expected.")
i('Size-Changing', '300100', 'C', 'Armour rune', 'Armour property', None, 'Levels 7+',
  "Size-Changing casts Enlarge or Shrink on Cyrus once a day for one action, which is cheaper than casting Enlarge. The greater Clay Sphere already provides a daily Enlarge, so this is only worth a slot if the Clay Sphere is not in use.")
i('Energy-Resistant', '040000', 'C', 'Armour rune', 'Armour property', (8, 'Situational'), 'Levels 8+, greater from 12',
  "Energy-Resistant gives resistance 5 to one energy type, or 10 with the greater rune. It is worth fitting when many enemies use one element, and not otherwise.")
i('Winged', '000300', 'C', 'Armour rune', 'Armour property', None, 'Levels 13+',
  "Winged gives a fly Speed of 25 feet, or his land Speed if slower, for five minutes once an hour. Fly becomes a studious spell at 13 and gives a better fly Speed, so the rune is only worth it if Cyrus wants to keep that slot for something else.")

# Spellhearts
i('Vigilant Eye', '120002', 'B', 'Spellheart', 'Spellheart', (9, 'Situational'), 'Levels 9+',
  "On armour, Vigilant Eye stops Cyrus being off-guard to hidden or undetected creatures of level 9 or lower. On a weapon, it lowers the flat check against concealed targets to DC 4 and against hidden or undetected targets to DC 10, which protects Spellstrikes against blur, darkness and invisibility. The armour effect applies up to a fixed level, so it loses value as enemies rise above that level, and the weapon effect, in place of the Doorknob, is the better use against an invisible or blinking enemy.")
i('Devilwing Badge', '300101', 'B', 'Spellheart', 'Spellheart', (3, 'Option'), 'Levels 3–9',
  "Devilwing Badge casts Divine Lance, an attack-roll cantrip, so a Spellstrike through it uses Aspera's attack roll, and afterwards Aspera deals an extra 1d4 spirit damage until the end of Cyrus's next turn. Spirit damage hurts almost everything with a spirit, so it is a good alternative to Flaming Star and Jolt Coil, especially against undead and fiends. Clay Sphere is still the better choice at low level, because it changes Aspera's damage type and enlarges its damage die.")
i('Rime Crystal', '300101', 'B', 'Spellheart', 'Spellheart', (3, 'Option'), 'Levels 3–9',
  "Rime Crystal casts Frostbite, and afterwards Aspera deals an extra 1d4 cold damage until the end of Cyrus's next turn. A cantrip cast from a spellheart can use his own spell DC when it is higher than the item's, so Frostbite stays effective as he gains levels. It is a Fortitude save spell, which complements his attack-roll cantrips, but Clay Sphere is still the better choice at low level, because it changes Aspera's damage type and enlarges its damage die.")

# Worn items
i('Thunderblast Slippers', '200330', 'B', 'Worn item', 'Invested', (9, 'Option'), 'Levels 9–13',
  "Thunderblast Slippers give a +2 item bonus to Acrobatics, and once a day Cyrus can Stride up to 60 feet for two actions without triggering reactions, with a small area of damage where he stops if he moved at least 30 feet. That is a reliable way to reach an enemy behind the front line, or to get out when he is surrounded, in the day's most important fight. He has no other footwear until Propulsive Boots at 13, so the slippers are useful in the meantime.")
i('Cloak of Illusions', '010311', 'B', 'Worn item', 'Invested', (7, 'Option'), 'Levels 7–10',
  "Cloak of Illusions casts Invisibility on Cyrus once a day for two actions, gives a +1 item bonus to Stealth, and grants Figment as a cantrip. Before Dimensional Disappearance at 10, a daily Invisibility lets him approach unseen, and his first Strike from invisibility is against an off-guard target, which brings Laughing Shadow's extra damage. After 10 it is useful mainly for scouting.")
i('Sash of Prowess', '200102', 'B', 'Worn item', 'Invested', (10, 'Option'), 'Levels 10+',
  "Sash of Prowess gives a +2 item bonus to Athletics and Acrobatics, and once a day turns a successful Athletics or Acrobatics check into a critical success. Like the armbands, its Athletics bonus doesn't add to Trips with Aspera, which already use the weapon's potency bonus, and the daily critical success adds only 1d6 damage to a Trip. It matters more for Tumble Through, Escape or climbing. The manoeuvres in which a critical success changes the result most, Disarm and Grapple, need a free hand, which Cyrus does not have while wielding Aspera. It does everything Armbands of Athleticism does for Cyrus and more, so it replaces them as the Athletics item at 10.")
i('Bracelet of Dashing', '000201', 'C', 'Worn item', 'Invested', None, 'Levels 3–6',
  "Bracelet of Dashing gives +1 to Acrobatics and, once a day, a +10-foot status bonus to Speed for a minute. Laughing Shadow's Speed bonus is also a status bonus, and the two don't add together, so in Arcane Cascade the bracelet only adds 5 feet.")
i('Eye of Fortune', '110001', 'C', 'Worn item', 'Invested', (13, 'Situational'), 'Levels 13+',
  "Eye of Fortune lets Cyrus roll the flat check against a concealed or hidden creature twice and keep the better result, without spending an action. It protects his Spellstrikes against blur and invisibility, but Cat's Eye Elixir and the Vigilant Eye cover the same problem without an investment slot.")
i('Bracers of Missile Deflection', '030000', 'C', 'Worn item', 'Invested', None, 'Levels 3–6',
  "Once a day these bracers give +2 AC against a ranged weapon attack that has already hit, which can turn it into a miss. It is a cheap early defence, but it uses Cyrus's reaction, which he keeps for Reactive Strike from 6, and it works only against ranged weapons.")
i('Charm of Resistance', '040000', 'C', 'Worn item', 'Invested', (6, 'Situational'), 'Levels 6+',
  "Charm of Resistance gives resistance 5 to one energy type. It is worth investing when many enemies use one element, and the Energy-Resistant armour rune does the same without using an investment slot.")
i('Ring of Sustenance', '000003', 'C', 'Worn item', 'Invested', None, 'Levels 7+',
  "Ring of Sustenance removes the need to eat or drink and lets Cyrus rest in two hours. That is useful on long journeys and for taking more of the night watch, but it does nothing in a fight.")
i('Bands of Force', '000000', 'D', 'Worn item', 'Invested', None, 'Levels 8+',
  "Bands of Force give an item bonus to AC as if they were armour, so they don't add anything for a character wearing Lattice Armor or Scale Mail.")
i('Shadow Signet', '200100', 'C', 'Worn item', 'Invested', None, 'Levels 10+',
  "Shadow Signet lets a spell attack roll target Fortitude or Reflex DC instead of AC. It applies only to spells Cyrus casts without a Strike. A Spellstrike uses Aspera's Strike, which still targets AC, so the signet helps only on the occasional turn when he casts Disintegrate or another attack spell from range.")
i('Avalanche Boots', '300002', 'C', 'Worn item', 'Invested', (17, 'Option'), 'Levels 17+',
  "Avalanche Boots are a Strength apex item with a +3 item bonus to Athletics and a stronger Shove. They give the same Strength and Athletics as Bracers of Strength, but they take the footwear slot, which means giving up Propulsive Boots or greater Boots of Bounding, so the bracers are the better Strength apex.")
i("Titan's Grasp", '300002', 'C', 'Worn item', 'Invested', None, 'Levels 18+',
  "Titan's Grasp is a Strength apex item with a +3 item bonus to Athletics and a strong once-a-day clap. The clap needs both hands free, and the gloves replace Healer's Gloves, so Bracers of Strength are the better Strength apex for Cyrus.")
i('Sandals of the Stag', '300202', 'C', 'Worn item', 'Invested', None, 'Levels 18+',
  "Sandals of the Stag are a Strength apex item that also give a +5-foot item bonus to Speed. That Speed bonus doesn't add to the bonus from boots or the Shawl of Seasons, and they take the footwear slot, so they only make sense if Cyrus has no other footwear he wants.")

# ───────── Additional consumables (survey of the rules data) ─────────
# Healing and defence
c('Mortalis Coin', '050000', 'A', 'Healing and defence', "Mortalis Coin is an armour talisman that triggers when Cyrus drops to 0 Hit Points: a critical hit that would leave him dying 2 leaves him dying 1 instead, and for 10 minutes he dies at dying 5 rather than 4. It costs no action and needs no hands, and it is the cheapest insurance against the one hit that kills a front-liner outright. Keep one on the armour whenever the attachment slot isn't needed for something else.")
c('Guardian Rose', '050000', 'B', 'Healing and defence', "Guardian Rose triggers when Cyrus would drop to 0 Hit Points: he stays up and heals 2d8+5, at the cost of being enfeebled 1 until the end of his next turn. It keeps him acting rather than dying, but the healing is fixed, so it is strongest at low levels and falls behind the Mortalis Coin later. It is an armour talisman.")
c('Fade Band', '240000', 'B', 'Healing and defence', "Fade Band is an armour talisman that casts Invisibility on Cyrus as a reaction when an attack misses him. Attacks against him then need a flat check, and his next Strike is made while he is hidden, so the target is off-guard for Laughing Shadow. It uses his reaction, which Reactive Strike also wants, and the invisibility ends when he attacks.")
c('Elysian Dew', '030000', 'B', 'Healing and defence', "Elysian Dew gives Cyrus a 10-foot aura for a minute in which he and allies gain 5 temporary Hit Points each turn and a +1 item bonus to saves. Fighting at the centre of the party's front line, he usually has allies within 10 feet, so one action buys protection for several people. It is a potion, so it fits in a Potion Patch.")
c('Invisibility Potion', '200203', 'B', 'Healing and defence', "Invisibility Potion casts Invisibility on Cyrus for one action. Drunk before a fight, it lets him approach unseen, and his first Strike is against an off-guard target for Laughing Shadow; outside combat it is a scouting tool. After Dimensional Disappearance at 10 he gets invisibility without it.")
c('Oak Potion', '030000', 'C', 'Healing and defence', "Oak Potion gives Oaken Resilience for 10 minutes: resistance to bludgeoning and piercing, but weakness to fire. It suits a fight against soldiers or beasts without fire, drunk before the fight.")
c('Bottled Omen', '030000', 'C', 'Healing and defence', "Bottled Omen lets Cyrus roll one saving throw twice within a minute of drinking it. The short window means it has to be drunk at the start of a fight against a known caster, and it is used up on the first save, which may not be the dangerous one.")
c('Panacea', '030003', 'B', 'Healing and defence', "Panacea tries to counteract every curse and disease on the drinker, along with blindness and deafness from spells. It is the answer to a curse that the party's spells can't remove, so one belongs in the party's supplies from the teens.")
c('Elixir of Life', '040000', 'C', 'Healing and defence', "Elixir of Life heals about as much as a healing potion of its level and adds a bonus against poisons and diseases. It is an elixir rather than a potion, so it can't go in a Potion Patch, which makes the healing potion the better choice for Cyrus.")
c('Warding Element Draught', '030000', 'C', 'Healing and defence', "Warding Element Draught gives a +1 item bonus to AC and saves against effects of one element for its duration. It is worth drinking before a fight against a known elemental enemy, and not otherwise.")
c('Salve of Mental Pattern', '030000', 'B', 'Healing and defence', "Salve of Mental Pattern gives resistance 10 to mental damage for 10 minutes. Applied before a fight against a psychic, an aberration or a mind-blasting caster, it removes a large part of their damage; it needs hands to apply, so it is a pre-fight item.")
c('Time Shield Potion', '030000', 'C', 'Healing and defence', "Time Shield Potion removes Cyrus from the fight for 2d4 rounds, immune to everything. It can save his life against a lethal ongoing effect, but it also takes him out of the fight for an unpredictable time.")
# Weapon treatments
c('Reactive Flash', '300001', 'B', 'Weapon treatments', "Reactive Flash is a whetstone applied to Aspera. While it lasts, the target of a Strike Cyrus makes as a reaction, such as Reactive Strike, must succeed at a Reflex save or be off-guard against it. That adds Laughing Shadow's off-guard damage to his Reactive Strikes, which suits a reach fighter who controls a lot of space.")
c('Oil of Swiftness', '300300', 'B', 'Weapon treatments', "Oil of Swiftness gives Aspera the Quickstrike rune for a minute, so Cyrus is quickened with an extra action that can only be a Strike. Before Hasted Assault at 14 that is a free extra Strike every round of a long fight, best made before the Spellstrike when the multiple attack penalty is lowest. Applying it takes a hand and an action, so it goes on just before contact.")
c('Oil of Keen Edges', '300000', 'C', 'Weapon treatments', "Oil of Keen Edges gives Aspera the Keen rune for a minute. It is worth it before a boss fight if Keen isn't one of Aspera's runes, especially with Fearsome and the Doorknob adding effects to every critical hit.")
c('Oil of Revelation', '100003', 'B', 'Weapon treatments', "Oil of Revelation makes the first creature Aspera damages glow for a minute, so an invisible enemy becomes merely hidden to the party. Against invisible stalkers it turns a fight the party can't target into one it can, after a single hit.")
c('Limning Gem', '100002', 'C', 'Weapon treatments', "Limning Gem outlines anything Aspera hits, so an invisible target becomes concealed until the end of Cyrus's next turn. It does the same job as Oil of Revelation for less time.")
c("Slayer's Stone", '300000', 'C', 'Weapon treatments', "Slayer's Stone adds 1d6 precision damage against one creature type for a minute. It is a cheap boost for a known enemy type, but precision damage is ignored by some of the creatures it targets, such as many constructs and oozes.")
c('Bane Oil', '300000', 'C', 'Weapon treatments', "Bane Oil gives Aspera a Bane rune against one creature type for a minute. It does the same job as Slayer's Stone and is a pre-fight option against a known enemy type.")
c('Valorous Coin', '310000', 'C', 'Weapon treatments', "Valorous Coin gives temporary Hit Points and a +1 bonus to attacks and damage when Cyrus falls below a quarter of his Hit Points, followed by fatigue. It helps him finish a fight while badly hurt, but the fatigue lasts until he is fully healed.")
# Offense
c('Dazing Coil', '420000', 'B', 'Offense', "Dazing Coil is a weapon talisman: when Aspera damages an off-guard creature, the target must succeed at a Will save or be stunned 1, or stunned 2 on a critical failure. Stunning a boss for an action is very strong, and Cyrus's turns are built around off-guard targets. Aspera can hold only one talisman or spellheart, so using it means swapping the Doorknob off for a 10-minute Affix, which is worth doing before a planned boss fight.")
c('Grinning Pugwampi', '410000', 'B', 'Offense', "Grinning Pugwampi is a weapon talisman that triggers when Aspera damages an off-guard creature: on a failed Will save the target rolls twice and takes the worse result on its checks for a time, and even a success affects its next check. Like the Dazing Coil, it needs the spellheart swapped off Aspera, so it is a planned-fight item for a boss.")
c("Gorum's Tear", '300000', 'C', 'Offense', "Gorum's Tear lets Cyrus roll one attack twice and keep the better result, then leaves him off-guard to that target until his next turn. It works like a free Sure Strike, but it needs Aspera's spellheart swapped off, and Sure Strike from a rank-1 slot does the same thing without that cost.")
c("Murderer's Knot", '310000', 'C', 'Offense', "Murderer's Knot makes an off-guard target Cyrus damages bleed, and keeps it off-guard until the bleed ends, which can extend Laughing Shadow's bonus for several rounds. It needs Aspera's spellheart swapped off, and creatures immune to bleed ignore it.")
c('Dispelling Sliver', '310003', 'B', 'Offense', "Dispelling Sliver tries to counteract one spell on a creature Aspera damages, as a rank-8 Dispel Magic. Against an enemy caster protected by its own buffs it can strip the most important one with no action. It needs Aspera's spellheart swapped off, so it is for a planned fight against a known caster.")
c('Wolf Fang', '200000', 'C', 'Offense', "Wolf Fang deals damage equal to Cyrus's Strength modifier when he successfully Trips. It is a cheap early bonus, but it takes the armour's attachment slot from more important talismans.")
c('Phoenix Flask', '200400', 'B', 'Movement', "Phoenix Flask gives a 40-foot fly Speed for a minute, and the first time each round Cyrus flies he deals fire damage to creatures around him. It is the Potion of Flying with damage attached, and it fits in a moderate Potion Patch.")
# Movement
c('Potion of Flying (Standard)', '000400', 'B', 'Movement', "Potion of Flying gives a 40-foot fly Speed for a minute for one action. Against flying enemies or on a vertical battlefield it is the difference between reaching the fight and not, and it fits in a Potion Patch.")
c('Feather Step Stone', '000300', 'C', 'Movement', "Feather Step Stone lets Cyrus ignore difficult terrain for one turn as a free action when he Strides or Steps. It is useful against terrain-control spells, but it takes the armour's attachment slot.")
c('Potion of Emergency Escape', '000300', 'C', 'Movement', "Potion of Emergency Escape makes Cyrus flee from every enemy with a large Speed bonus. It gets him out of a lost fight, but the fleeing condition stops him helping the party for the minute it lasts.")
# Mission supplies
c('Runestone', '000003', 'B', 'Mission supplies', "A runestone holds one rune that isn't etched into an item. Cyrus needs one at 8, when Astral takes Aspera's only property slot: Fearsome moves to a runestone and returns to Aspera at 10, rather than being lost or bought again.")
c('Glimmering Missive', '100002', 'C', 'Mission supplies', "Glimmering Missive covers creatures in a burst with glowing dust for an hour, so they can't be concealed and invisible ones become easier to target. It takes two actions and hands, so it is for an ambush the party expects.")

# ───────── Precious material armour ─────────
i('Orichalcum Armor', '030002', 'A', 'Armour material', 'Armour material', (20, 'Option'), 'Level 20',
  "Orichalcum armour holds four property runes instead of three, so at 20 Cyrus can keep Sunweave, Mobile and greater Fortification and add a fourth, such as Antimagic, Spellwatch or greater Dread. Its +1 circumstance bonus to initiative doesn't stack with the +2 circumstance bonus from Incredible Initiative, so the extra rune is the whole benefit. A suit of Lattice Armor costs 66,000 gp, and the runes move across at the usual 10% of their price. It is the best armour material at 20, although high-grade djezet gives the same fourth rune a level earlier for less.")
i('Djezet Armor', '030002', 'B', 'Armour material', 'Armour material', (19, 'Option'), 'Levels 12+, high grade from 19',
  "High-grade djezet armour holds a fourth property rune, the same benefit as orichalcum, at level 19 and for 42,000 gp in Lattice Armor against orichalcum's 66,000 gp at 20. Moving runes onto djezet armour also costs nothing beyond the runes themselves, though moving them off it again costs the usual 10%. Standard grade at 12 has only the free transfer, which saves a few hundred gold, so djezet is worth buying at high grade or not at all.")
i('Keep Stone Armor', '040000', 'B', 'Armour material', 'Armour material', None, 'Level 20',
  "Keep stone armour raises its item bonus to AC and saving throws by 1 against spells, and divination spells that target Cyrus need a DC 5 flat check to work. At 20 that is +1 AC against spell attacks and +1 to every save against a spell, a large defensive gain, but it costs about 67,000 gp in Lattice Armor and holds only three property runes, so choosing it means giving up the fourth rune that orichalcum allows. It is the better choice if enemy spellcasters are the main threat at high levels.")
i('Dragonhide Armor', '020000', 'C', 'Armour material', 'Armour material', None, 'Levels 12+, high grade from 19',
  "Dragonhide armour is immune to one damage type and gives a +1 circumstance bonus to AC and saves against attacks and spells that deal it: force for an arcane dragon, spirit for a divine one, mental for an occult one and poison for a primal one. Force and spirit damage are both common from enemy casters. Dragonhide can only replace leather, hide or metal plates, so it can't make Lattice Armor, but a Breastplate has exactly the same numbers (+4 AC, Dexterity cap +1, Strength +3, Bulk 2), so a dragonhide breastplate is a real option at 12 for 1,920 gp. It needs the hide of the right kind of dragon, which is more likely to come from play than from a shop.")
i('Dawnsilver Armor', '001001', 'C', 'Armour material', 'Armour material', None, 'Levels 12+, high grade from 19',
  "Dawnsilver makes Lattice Armor 1 Bulk instead of 2, lowers its Strength threshold by 1 and reduces its Speed penalty by 5 feet. Cyrus already meets the threshold, which removes the check penalty and the Speed penalty, and still meets it after Fortification raises it by 1, so the only lasting gain is 1 Bulk. At 1,920 gp at 12 it is a convenience and not a priority.")
i('Sisterstone Armor', '110000', 'D', 'Armour material', 'Armour material', None, 'Levels 5+, standard grade from 10, high grade from 18',
  "Sisterstone works in pairs: while Cyrus's armour is within 15 feet of an item made of the other colour of sisterstone, undead adjacent to either item must succeed at a Fortitude save or be enfeebled 1 while they stay adjacent. Cyrus can also use a reaction to give the ally carrying the other item resistance to damage from undead for a round. It needs an ally who carries a matching weapon or armour and stays within 15 feet. The save DCs are fixed at 15, 22 and 33 by grade, which a typical undead of the item's level passes about nine times in ten, low grade can only hold runes up to level 8, and the reaction is one he would otherwise keep for Reactive Strike, so it would be chosen for its theme and not for its effect.")
i('Cold Iron Armor', '110000', 'D', 'Armour material', 'Armour material', None, 'Levels 5+, standard grade from 11, high grade from 18',
  "Cold iron armour only affects creatures with a weakness to cold iron, and one of those that critically fails an unarmed attack against Cyrus becomes sickened 1. Critical failures on attacks are rare and Cyrus fights at reach, so this seldom happens. Low grade costs 168 gp in Lattice Armor at 5 but can only hold runes up to level 8, so it would need upgrading to standard grade (1,440 gp) by 11 for the +2 armour potency rune. A spare weapon of cold iron or the Transmuting Ingot does far more against the same enemies.")
i('Silver Armor', '110000', 'D', 'Armour material', 'Armour material', None, 'Levels 5+, standard grade from 11, high grade from 18',
  "Silver armour works like cold iron armour against creatures with a weakness to silver, and one of those that critically fails an unarmed attack against Cyrus becomes sickened 1. That seldom happens, the costs and the rune limits by grade are the same, and a silver weapon or the Transmuting Ingot is the better answer to those enemies.")
i('Adamantine Armor', '010000', 'D', 'Armour material', 'Armour material', None, 'Levels 12+, high grade from 19',
  "Adamantine armour has far more Hardness and Hit Points than ordinary armour (Hardness 14 at standard grade), which matters only when something damages the armour itself, such as an effect that corrodes worn items. It adds nothing to AC or saves.")
i('Siccatite Armor', '010001', 'D', 'Armour material', 'Armour material', None, 'Levels 12+, high grade from 19',
  "Siccatite armour protects against severe and extreme heat or cold, depending on which form of the metal it is, and deals 4 fire or cold damage to a creature that has Cyrus grabbed or restrained with its body. It adds 1 Bulk. It is worth having only for a long expedition into extreme heat or cold, and an item or spell for environmental protection does that without replacing the armour.")
i('Grisantian Pelt Armor', '010000', 'D', 'Armour material', 'Armour material', None, 'Levels 12+, high grade from 19',
  "Grisantian pelt armour is immune to fire and gives a +1 circumstance bonus to AC and saves against fire. It can only be made from armour of cloth, leather or hide, so it can't make Lattice Armor or a Breastplate, and Cyrus would lose AC by changing to hide armour.")
i('Duskwood Armor', '001000', 'D', 'Armour material', 'Armour material', None, 'Levels 12+, high grade from 19',
  "Duskwood is the wooden counterpart of dawnsilver: 1 Bulk lighter, a lower Strength threshold and a smaller Speed penalty. It applies only to armour made of wood, and Lattice Armor is metal.")
i('Dreamweb', '010000', 'D', 'Armour material', 'Armour material', None, 'Levels 5+, high grade from 14',
  "Light armour made from dreamweb is 1 Bulk lighter and gives poison resistance equal to 3 plus its armour potency. It applies only to light cloth or leather armour, so it doesn't fit Lattice Armor.")
i('Elven Chain', '000000', 'D', 'Armour material', 'Armour material', None, 'Levels 13+, high grade from 20',
  "Elven Chain is a dawnsilver chain shirt with no check penalty and without the noisy trait. A chain shirt is light armour with +2 AC and a Dexterity cap of +3, so with Dexterity +1 Cyrus would lose 2 AC compared with Lattice Armor.")
i('Inubrix Armor', '000000', 'D', 'Armour material', 'Armour material', None, 'Levels 11+, high grade from 18',
  "Inubrix gives metal armour the flexible trait, lowers its item bonus to AC by 1 and raises its Dexterity cap by 1. Lattice Armor would go from +4 with a cap of +1 to +3 with a cap of +2, a net loss of 1 AC with Dexterity +1. The flexible trait removes the check penalty from Acrobatics and Athletics, which Cyrus already avoids by meeting the Strength threshold.")
i('Noqual Armor', '010000', 'D', 'Armour material', 'Armour material', None, 'Levels 12+, high grade from 19',
  "Noqual armour gives a +1 circumstance bonus to AC against spell attack rolls, but every spell Cyrus casts while wearing it needs a DC 5 flat check or fails. That is one spell in five lost, Spellstrikes included, so it is unusable for a magus.")
i('Sovereign Steel Armor', '110000', 'D', 'Armour material', 'Armour material', None, 'Levels 13+, high grade from 20',
  "Sovereign steel armour combines cold iron's effect on creatures with a weakness to cold iron with noqual's +1 circumstance bonus to AC against spell attacks, and carries noqual's DC 5 flat check on every spell Cyrus casts. The flat check rules it out for a magus.")
i('Abysium Armor', '000000', 'D', 'Armour material', 'Armour material', None, 'Levels 12+, high grade from 19',
  "Abysium armour leaves the wearer sickened 2 at standard grade, or 3 at high grade, with no way to reduce it while it is worn and for an hour afterwards, and it can sicken every creature within 10 feet, allies included. It is meant for creatures immune to its effects.")


# ───────── Items added on 28 November 2026 (three sweeps of the rules data, and ThrabenU's recommended items) ─────────
i('Energy Vulnerability', '300002', 'B', 'Weapon rune', 'Weapon property', (4, 'Option'), 'Levels 4+, greater from 16',
  "Energy Vulnerability makes a critical hit give the target weakness 5 to one energy type, chosen when the rune is made, until the end of Cyrus's next turn. By itself that helps only when his next spell or an ally's attack deals that type. Once Aspera also carries a rune of the same type, such as Flaming, every Strike made while the weakness lasts benefits from it. It does nothing against a target that resists or is immune to that type, or that already has a larger weakness to it. Fearsome does more for all his allies on the same critical hit, so Energy Vulnerability is a rune for later levels, and it is at its best as the greater version beside an energy rune of the same type.")
i('Vitalizing', '300000', 'B', 'Weapon rune', 'Weapon property', (5, 'Situational'), 'Levels 5+, greater from 14',
  "Vitalizing adds 1d6 persistent vitality damage against undead on every hit, and a critical hit also leaves the undead enfeebled 1 until the end of Cyrus's next turn. Against undead it deals more damage than the other runes of its level, because persistent damage continues between his turns. Against everything else it does nothing, so it belongs on Aspera only while undead are the main enemy and is kept on a runestone when they are not.")
i('Holy', '300000', 'B', 'Weapon rune', 'Weapon property', (11, 'Option'), 'Levels 11+',
  "Holy adds 1d4 spirit damage to every hit and 2d4 against unholy targets, and gives Aspera's Strikes the holy trait, which sets off any weakness to holy. Once a day a critical hit on an unholy creature heals Cyrus for twice its level. Anyone who is not unholy can use it. Against unholy enemies it is the strongest rune at its level, while against others its 1d4 is less than Frost or Flaming adds. Both it and Astral deal spirit damage, so carrying the two leaves Aspera with little against creatures that have no spirit, such as constructs.")
i('Hopeful', '300000', 'B', 'Weapon rune', 'Weapon property', (11, 'Option'), 'Levels 11+',
  "Hopeful gives allies within 30 feet a +1 status bonus to attack rolls until the end of Cyrus's next turn whenever he critically hits. With several allies attacking, that is worth more damage than any die a rune adds to his own Strike, and unlike Fearsome it helps against every enemy, including those immune to fear. It is a status bonus, so it adds nothing for allies who already have one. The rune limits the bonus to allies who share an alignment component with him, so it may not reach every ally. Greater Fearsome is stronger against a single enemy that can be frightened, and Hopeful is the better rune when enemies are numerous or immune to fear.")
i('Extending', '100100', 'C', 'Weapon rune', 'Weapon property', None, 'Levels 9+, greater from 13',
  "Extending spends two actions to make one Strike at a reach of 60 feet. The activation is its own activity, so it cannot be the Strike inside a Spellstrike, and two actions for a single Strike with no spell in it is a poor turn for a magus. Its one use is against an enemy he cannot reach when no spell fits, which Fly and his ranged spells cover better.")

i('Deathbane Crescent', '310000', 'B', 'Spellheart', 'Attachment', (3, 'Situational'), 'Levels 3+, greater from 8, major from 12',
  "Deathbane Crescent casts Vitality Lash from the item, a cantrip that only harms undead, and Cyrus can deliver it through Spellstrike against a basic Fortitude save. After that cast, Aspera's Strikes deal an extra 1d4 vitality damage until the end of his next turn. On the armour instead he gains resistance 2 to attacks and effects from undead for the same time, rising to 5 and 10 in the greater and major versions. Against undead it is the strongest spellheart at its price, on either item. Against anything else Vitality Lash has no target, so neither benefit can be obtained, and Clay Sphere is the better attachment.")
i('Cerebral Barbell', '300100', 'B', 'Spellheart', 'Attachment', (3, 'Option'), 'Levels 3+, greater from 8, major from 12',
  "Cerebral Barbell casts Telekinetic Projectile from the item, an attack cantrip that works through Spellstrike or at 30 feet when he cannot reach. After any spell cast through it, Aspera's Strikes deal 2 extra force damage until the end of his next turn, rising to 3 and 4. That is close to what Clay Sphere's larger die adds, in a type almost nothing resists. Clay Sphere still offers more, namely all three physical damage types and a daily Enlarge, so the barbell is the alternative when a ranged cantrip matters more than those.")
i('Lightweave Scarf', '400100', 'B', 'Spellheart', 'Attachment', (8, 'Option'), 'Levels 8+',
  "On Aspera, Lightweave Scarf adds an effect to its daily Hypnotize: after that casting, his next Strike that hits leaves the target confused for a round, with no saving throw. A confused enemy is off-guard, cannot use reactions and attacks targets at random, so a single strong enemy may spend its turn on its own allies. If the Strike inside a Spellstrike of Hypnotize does not count as that next Strike, the effect takes a casting on one turn and a Strike by the end of the next. Its cantrip, Light, is not an illusion and does not set the effect off, and the effect is visual. It works once a day, so the greater Phantasmal Doorknob gives more over a whole day and the scarf gives more in the day's most important fight.")
i('Energizing Vial', '202200', 'B', 'Spellheart', 'Attachment', (7, 'Option'), 'Levels 7+, greater from 13',
  "Energizing Vial casts Live Wire from the item, an attack cantrip that still deals electricity damage on a miss, so it is a sound spell for a Spellstrike on a turn when he is not spending a slot. On the armour, casting it lets him Step as a free action once a round until the end of his next turn, so he can strike and step back out of an enemy's reach, or move to a flank, without spending an action. On Aspera it adds 1d4 persistent electricity damage to Strikes for the same time. The armour version is the better use, and it is the strongest candidate for the armour's attachment at the levels where he often casts cantrips.")
i('Trinity Geode', '030000', 'B', 'Spellheart', 'Attachment', (3, 'Option'), 'Levels 3+, greater from 8, major from 12',
  "On the armour, Trinity Geode gives resistance to physical damage until the end of Cyrus's next turn after he casts Scatter Scree through it: 1 at first, 3 in the greater version and 5 in the major. Because it lasts through his next turn, casting the cantrip on one turn in two maintains it for a whole fight, and resistance to every physical hit is the protection someone fighting at the front uses most. The cost lies in the spell itself, because Scatter Scree is a weak Reflex cantrip that affects only the target in a Spellstrike, and each turn spent on it is a turn without a stronger spell. It suits the levels at which he often casts cantrips and loses its value once he has a slot to spend in every round. On Aspera it adds only 1d4 bludgeoning damage.")
i('Judgement Thurible', '130000', 'B', 'Spellheart', 'Attachment', (10, 'Option'), 'Levels 10+',
  "Judgement Thurible works only for a character who worships a deity. On the armour, each cast of Divine Lance through it puts a rank-3 Protection on Cyrus for a round: a +1 status bonus to AC and saves for him and, at that rank, for allies within 10 feet. Divine Lance is an attack cantrip, so the cast can be a Spellstrike. On Aspera the cast instead gives the weapon the holy rune until the end of his next turn, if his deity allows it. The armour effect lasts one round, so it needs the cantrip every turn, and at reach his allies are often more than 10 feet away.")
i("Ghostcaller's Planchette", '040000', 'B', 'Spellheart', 'Attachment', (12, 'Option'), 'Levels 12+',
  "On the armour, Ghostcaller's Planchette gives resistance 5 to all physical damage until the start of Cyrus's next turn after he casts Void Warp through it, and 10 in the greater version. That is substantial protection for a round, but it needs the cantrip every turn, and Void Warp targets only living creatures, so against anything else the spell cannot be cast to obtain it. The major Trinity Geode gives the same resistance for two turns per cast and works against any target. On Aspera the cast grants Ghost Touch, which Astral already includes.")
i('Desolation Locket', '020110', 'B', 'Spellheart', 'Attachment', (8, 'Option'), 'Levels 8+, greater from 13',
  "On the armour, Desolation Locket gives a +2 item bonus to saves against emotion effects, one more than a resilient rune of the same level, which covers fear, despair and most charms. It also casts Haunting Hymn as a cantrip and Fear once a day. On Aspera, a non-cantrip cast through it surrounds him with a 5-foot aura that can slow creatures that end their turn there, which his enemies rarely do when he fights at reach. As an armour attachment it works without any action from him, and its limit is the modest size of the bonus.")
i("Jyoti's Feather", '210010', 'B', 'Spellheart', 'Attachment', (10, 'Situational'), 'Levels 10+',
  "On Aspera, Jyoti's Feather gives the weapon the Vitalizing rune for as long as it is affixed, without using a property slot: 1d6 persistent vitality damage to undead on every hit. On the armour it gives a +2 item bonus to saves against death and void effects. Either way it casts Stabilize at will and Vital Beacon once a day, which places a store of healing before a fight that he and his allies can draw on by touch. Against undead the weapon version amounts to an extra rune at no cost in slots. Against other enemies it gives up the Phantasmal Doorknob's blindness and gains nothing, so it goes on Aspera only when undead are expected.")
i('Enigma Mirror', '020120', 'B', 'Spellheart', 'Attachment', (7, 'Option'), 'Levels 7+, greater from 10, major from 13',
  "Enigma Mirror is worth its place for its daily spells, which need no slot: Blur at 7, Mirror's Misfortune in the greater version, and Mirror Malefactors as well in the major version, cast at the item's DC. Blur is one of his studious spells, so the base version saves a rank-2 slot once a day. The effects that follow an illusion cast through it, concealment for an ally on the armour or Thicket of Knives on Aspera, come only from those daily spells, because its cantrip, Forbidding Ward, is not an illusion. As an armour attachment it asks nothing of his turns and adds one good spell a day.")
i('Saurian Spike', '100003', 'B', 'Spellheart', 'Attachment', (9, 'Option'), 'Levels 9+, greater from 11',
  "On the armour, Saurian Spike gives imprecise scent out to 30 feet, 60 in the greater version, so an invisible or hidden creature within that range can be placed in its square without an action, and it casts Gouging Claw from the item. That makes it a natural armour attachment once the greater Phantasmal Doorknob takes Aspera's slot at 10, since he keeps Gouging Claw without a cantrip slot and gains a permanent means of locating invisible creatures. Clay Sphere on the armour offers a daily Enlarge instead. The weapon effect and the daily Dinosaur Form are meant for a character who fights in a battle form and do nothing for him.")

i('Blazing Banner', '300000', 'B', 'Banner', 'Affixed to Aspera', (4, 'Option'), 'Levels 4+, greater from 12',
  "Blazing Banner adds 1d4 persistent fire damage to every critical hit that Cyrus or an ally within 30 feet makes with a Strike. Affixed to Aspera it takes no hand, no investment and no rune slot, so its only cost is its price. Its value grows with the number of allies who Strike and falls against enemies that resist fire. It is the inexpensive banner to start with.")
i("Knave's Standard", '200000', 'C', 'Banner', 'Affixed to Aspera', None, 'Levels 4+, greater from 12',
  "Knave's Standard adds 1d4 precision damage to critical hits against off-guard targets for everyone within 30 feet. Most critical hits are scored against off-guard targets, so it applies nearly as often as Blazing Banner, but one extra die is worth less than persistent fire that keeps burning. It is the choice only against enemies that resist fire, and it does nothing to creatures immune to precision damage.")
i("Stalwart's Banner", '030000', 'B', 'Banner', 'Affixed to Aspera', (7, 'Option'), 'Levels 7+, greater from 12',
  "Stalwart's Banner spends one action, once a minute, to give Cyrus and every ally within 30 feet 5 temporary Hit Points for a round, 10 and 15 in the later versions, with a bonus against being moved or knocked prone. With many allies in range, one action provides more Hit Points than any healing of its level, provided an area attack or several enemy turns follow in that round. The cost is the action, which a magus can rarely spare. The activation also requires the banner to be held, and it is not certain that wielding the weapon it is affixed to satisfies that.")
i('Arcane Standard', '300000', 'B', 'Banner', 'Affixed to Aspera', (10, 'Option'), 'Levels 10+',
  "Arcane Standard spends one action, once a turn, to give a creature within 30 feet weakness 5 to an energy type it has taken damage from that turn, for a round. After a Spellstrike with an energy spell, every further hit of that type from him or an ally in that round does 5 more, and an energy rune on Aspera makes each of his own Strikes count. The action is the one he would spend recharging Spellstrike, so it suits the turns when several allies can attack the same target. Like Stalwart's Banner, its activation requires the banner to be held.")
i('Hexwise Banner', '040000', 'A', 'Banner', 'Affixed to Aspera', (10, 'Option'), 'Levels 10+',
  "Hexwise Banner gives Cyrus and every ally within 30 feet resistance 5 to damage from spells, applied once to a spell that deals damage several times. It needs no activation, so on Aspera it works from the first round without an action, and it protects all his allies against the area spells that hurt a group most. It is the strongest banner for general use from 10. It does nothing against attacks and abilities that are not spells, and only the major version at 20 improves it.")
i('Swift Standard', '003000', 'B', 'Banner', 'Affixed to Aspera', (12, 'Option'), 'Levels 12+, greater from 15',
  "Swift Standard gives Cyrus and allies who start their turn within 30 feet a +5-foot status bonus to land Speed, +10 and +15 in the later versions. It is a status bonus, so it adds nothing for anyone already under Tailwind. Allies without that spell gain 5 feet of Speed at no cost in actions, while Cyrus, if he uses a wand of Tailwind, gains nothing himself.")
i('Beacon of the Wilds', '004001', 'B', 'Banner', 'Affixed to Aspera', (14, 'Option'), 'Levels 14+',
  "Beacon of the Wilds lets Cyrus and his allies ignore difficult terrain within 30 feet of him. That lets his side fight inside the terrain its own spells create and removes one of the commonest ways in which an enemy slows those fighting in melee. Its worth depends on how often difficult terrain appears, including the terrain his own area spells leave behind, and where it does appear nothing else gives all his allies the same freedom.")

i('Spring Heel', '003400', 'A', 'Worn item', 'Worn, not invested', (5, 'Option'), 'Levels 5+',
  "Spring Heel spends one action, once an hour, to Stride up to twice his Speed or Leap 20 feet. In most fights that gives him a second Stride at no cost, which is the same gain as the best option of the Tactician's Helm without needing a charge, and it is not invested. The item is made as a pair of prosthetic legs, so for Cyrus it would have to take another form. In such a form it is among the best purchases at its level for a magus, who is always an action short.")
i('Aeon Stone (Preserving)', '020000', 'B', 'Worn item', 'Invested', (5, 'Option'), 'Levels 5+',
  "The preserving aeon stone gives resistance 3 to persistent damage and ends the condition at the end of any turn when the damage fails to get through. Small persistent effects, such as the 1d4 and 1d6 that runes, poisons and bleeding add, mostly end the first time they would deal damage, while larger ones are only reduced. It is invested, and Kindler Cameo already ends persistent damage once a day, so it is worth wearing only while he has investment to spare.")
i("Charlatan's Cape", '010310', 'B', 'Worn item', 'Invested', (10, 'Option'), 'Levels 10+',
  "Charlatan's Cape casts Translocate once a day for two actions and leaves smoke at both ends that conceals anyone inside until the end of his next turn. A Translocate that costs no slot saves one of rank 4, and arriving concealed makes an escape or an approach safer. It also gives +2 to Deception. It is worn as a cloak, and it becomes available at the level where the Cloak of Illusions stops being useful.")
i('Soft-Landing', '000002', 'C', 'Worn item', 'Applied to boots or a cloak', None, 'Levels 3+',
  "Soft-Landing shortens every fall by 10 feet and, once a day as a reaction, gives him Feather Fall. It is applied to boots or a cloak and is not invested, so it costs only its price. It is useful to someone who jumps and teleports around high ground, and loses its value once he can cast Fly regularly.")
i('Thrasher Tail', '110000', 'C', 'Worn item', 'Worn, not invested', (9, 'Situational'), 'Levels 9+',
  "Thrasher Tail gives a reaction when Cyrus is grabbed, which deals 8d6 slashing damage to the creature holding him against a fixed basic Reflex DC of 25 and frees him whatever the result. It resets in 10 minutes and is not invested. Dimensional Assault already takes him out of a grab, since it has neither the move nor the manipulate trait, so the tail is for fights in which he has no Focus Point or cannot see a space to teleport to. It is made as a prosthetic tail, so for Cyrus it would have to take another form.")
i('Umbral Wings', '003100', 'B', 'Worn item', 'Invested', (8, 'Option'), 'Levels 8+',
  "Umbral Wings gives a fly Speed equal to his Speed until the end of his next turn, for one action once an hour, with low-light vision and +1 to Seek. That gives him flight in most fights without a slot or two actions of casting, which is enough to reach a flying enemy or to cross a gap and land. It ends at the end of his next turn, so it does not replace Fly for a fight in the air. It is invested.")
i('Rune of Sin', '050000', 'A', 'Worn item', 'Invested', (12, 'Option'), 'Levels 12+',
  "Rune of Sin gives resistance 10 to damage from divine spells until the start of his next turn whenever Cyrus casts an arcane spell. He casts one on nearly every turn, a Spellstrike included, so in practice the resistance is always in effect. Against enemies who cast divine spells it is the largest constant protection he can buy at 12, and against everyone else it does nothing. It is invested, so whether it is worth wearing depends on how often he faces divine spellcasters.")
i('Silent Heart', '020001', 'B', 'Worn item', 'Invested', (5, 'Option'), 'Levels 5+',
  "Once an hour, Silent Heart lets Cyrus use a reaction before rolling to gain a +2 status bonus to a save against an emotion effect or one that would leave him controlled. Those are the saves that someone fighting at the front can least afford to fail, and once an hour means once in most fights. It also gives +1 to Occultism. It uses the reaction he also wants for Reactive Strike, and the bonus does not add to another status bonus to saves. It is invested and inexpensive.")
i('Staring Skull', '030000', 'B', 'Worn item', 'Invested', (8, 'Option'), 'Levels 8+',
  "Staring Skull stops Cyrus dying when his dying value would reach the point of death, holding it one short, once a day. It can also stop a death effect from a weak enough source. It works twice in total and is then spent. For someone who fights at the front it guards against a single disastrous round, and it needs no action. Its real cost is the investment it takes up.")
i('Soaring Wings', '003010', 'B', 'Worn item', 'Invested', (9, 'Option'), 'Levels 9+, greater from 14',
  "Soaring Wings gives a fly Speed equal to his land Speed for 10 minutes, once a day, for two actions, and the greater version at 14 works once an hour. It stands in for a casting of Fly, which frees a rank-4 slot each day, and lasts twice as long. From 13 Fly is one of his studious spells and the saving is smaller. It is invested.")

i('Wand of Fey Flames', '000021', 'C', 'Held item', 'Held', (7, 'Situational'), 'Levels 7+',
  "Wand of Fey Flames casts Revealing Light once a day, and creatures affected by it must succeed at a Will save or take a -2 status penalty to Will saves against his illusion and mental spells while the light lasts, and those spells also reach them at twice their range. One casting therefore makes his Will spells more likely to succeed against a whole group. It needs a hand for the wand, two actions for the casting and a turn before the spell that benefits, so it suits a planned fight begun from range and not a turn in melee.")
i('Spellstriker Staff', '200020', 'C', 'Held item', 'Fused into Aspera', None, 'Levels 7+, greater from 11, major from 16',
  "Spellstriker Staff is made for the magus. Once an hour, when a Spellstrike with a spell from a slot misses, the stored energy is released in a 5-foot emanation that deals 1d6 damage per spell rank against a basic save. Fused into Aspera it would keep that activation. With a reach weapon the target of the missed Strike is usually outside 5 feet, and allies beside him are inside it, so the protection against a miss is seldom of use. Its spell list, Sure Strike, Acid Grip, Telekinetic Maneuver and later Haste and Weapon Storm, is good but shorter than the stave planned for Aspera.")
i('Corrosive Engravings', '000020', 'C', 'Held item', 'Grimoire', None, 'Levels 5+',
  "Corrosive Engravings is a grimoire. Once a day, an acid or poison spell that deals persistent damage, such as Acid Grip or Acid Arrow, also leaves every creature that takes the persistent damage sickened 2 until that damage ends, which is a strong addition to spells he already prepares. No one can use more than one grimoire a day, so it would replace Endless Grimoire and its extra prepared spell, and its activation requires his next action to be the casting of the spell, which a Spellstrike may not satisfy. Endless Grimoire is the better book.")

i('Orichalcum Weapon', '300002', 'A', 'Weapon material', 'Weapon material', (18, 'Option'), 'Levels 18+',
  "An orichalcum weapon holds four property runes instead of three, and takes a Quickstrike rune at half price. For Aspera at 18 that is a fourth rune beside Astral, Fearsome and Ashen, such as Rooting, Flaming or Brilliant, which no other purchase can give. A weapon of 2 Bulk costs 27,000 gp, and runes move across at the usual 10% of their price. Quickstrike itself adds little for him, so the fourth slot is the whole benefit. It is the best weapon material at the level it appears.")
i('Sovereign Steel Weapon', '200000', 'C', 'Weapon material', 'Weapon material', (12, 'Situational'), 'Levels 12+, high grade at 19',
  "A sovereign steel weapon counts as cold iron and leaves a spellcaster stupefied 1 for a round on a critical hit. Standard grade at 12 holds runes up to level 15, so Aspera would need the high-grade version at 19 for its later runes. Stupefied 1 lowers a caster's spell attacks and DCs by 1 and can make a spell fail, which is useful against few enemies, and cold iron matters only against the creatures weak to it. Orichalcum's fourth rune is worth more, a level earlier and for less.")

c("Lucky Rabbit's Foot", '030000', 'B', 'Healing and defence', "Lucky Rabbit's Foot is an armour talisman: when Cyrus fails a Reflex save against a damaging effect, he rerolls it as a reaction, and if the second roll also fails he can Stride up to his Speed. Reflex is his lowest save, and the save it rescues is usually the area spell that hurts most. It shares the armour's attachment slot with the Mortalis Coin and any spellheart there, and at 175 gp each it is for fights where area damage is expected.")


# ───────── Consumable evaluations in their current wording ─────────
_CEV = {
'Healing Potion': "A healing potion heals at once, on Cyrus's own turn, without using an ally's actions, so it is worth keeping one strong enough to let him survive the next hit. Loaded in a Potion Patch it costs one action and both hands stay on Aspera. Without a patch he has to draw it, drink it and take hold of Aspera again.",
'Potion Patch': "A loaded patch lets Cyrus drink the potion inside it for one action without letting go of Aspera, which turns a healing potion or a Potion of Quickness from a three-action turn into a one-action turn. Only one patch works at a time, and its magic ends at the next daily preparations, so in practice it provides one potion a day. That is usually the healing potion, or a Potion of Quickness before a fight he has planned for. The lesser patch holds potions up to level 10, the moderate up to 15 and the greater any level.",
'Retrieval Prism': "A Retrieval Prism puts one prepared item into a free hand as a free action. It does for one item what the Retrieval Belt does, without being worn as a belt or needing investment, but it occupies the armour's attachment slot.",
"Cat's Eye Elixir": "Cat's Eye Elixir removes the flat check against concealed targets and lowers it against hidden ones within 30 feet. A Spellstrike that fails a flat check wastes the slot as well as the attack, so the elixir protects his most valuable action against fog, blur and invisibility.",
'Mistform Elixir': "Mistform Elixir makes Cyrus concealed against attacks aimed at him and does nothing against area effects. The moderate version lasts a minute, which makes it the better one to drink before a fight.",
'Numbing Tonic': "Numbing Tonic gives temporary Hit Points when it is drunk and again at the start of each of Cyrus's turns for a minute. It is an elixir, so it cannot go in a Potion Patch, and it is best drunk just before a fight against many attacks.",
'Soothing Tonic': "Soothing Tonic heals a little each round for a while, which suits recovery after a fight more than an emergency during one.",
'Potion of Quickness': "Potion of Quickness quickens Cyrus for a minute, giving him an extra Strike or Stride each turn. From a Potion Patch it costs one action, which the extra action repays on the following turn, so in a long fight it is a large gain. It is within the level limit of the lesser patch.",
'Transmuting Ingot': "A Transmuting Ingot makes Aspera count as a chosen material for a minute, which turns a known weakness to silver or cold iron into extra damage on every hit. Applying it takes an action, so it is best done before the fight or while Cyrus is out of reach.",
'Potency Crystal': "A Potency Crystal gives a weapon temporary fundamental runes for one Strike. Aspera has its own runes, so the crystal is useful only on a spare weapon.",
'Oil of Potency': "Oil of Potency gives a weapon temporary fundamental runes for a minute. It is useful only for a spare weapon whose own runes are weaker than the oil's.",
'Ghostbane Fulu': "Ghostbane Fulu is activated after a hit and lets Aspera affect that particular incorporeal creature fully. It is affixed like a talisman, and Aspera can hold only one talisman or spellheart, so using it means removing the spellheart for that fight. It is an inexpensive answer to a known incorporeal enemy before Astral is bought.",
'Escape Fulu': "Escape Fulu improves repeated Escape and Stealth checks for a minute. It is an armour talisman, so it occupies the armour's attachment slot, and it is worth affixing only when an enemy that grapples is expected.",
'Analysis Eye': "Analysis Eye reveals a weakness or resistance after a hit, which helps against several unfamiliar enemies. Magus's Analysis already provides most of that.",
'Emerald Grasshopper': "Emerald Grasshopper gives a 40-foot Leap for one action with both hands still on Aspera. It deals with gaps, ledges and rooftops that would otherwise stop a melee fighter. It is an armour talisman, so it shares the armour's single attachment slot with the Retrieval Prism, the Mortalis Coin and any spellheart on the armour.",
'Blast Boots': "Blast Boots power one large jump that has been planned for, and they still use the action of jumping. Emerald Grasshopper does the same with less preparation.",
'Gecko Pads': "Gecko Pads allow a climb that has been planned for. Gecko Grip meets the same need without requiring a free hand.",
'Oil of Skating': "Oil of Skating speeds movement on smooth or downhill ground and is of little use anywhere else.",
'Smoke Ball': "Smoke Ball creates a concealing cloud centred on Cyrus, which covers an escape. It also conceals enemies from his allies, so they need to know it is coming.",
'Oil of Mending': "Oil of Mending repairs a broken item. It is worth carrying on expeditions where a broken tool or shield would matter.",
'Energizing Tea': "Energizing Tea gives an item bonus to an Athletics or Acrobatics challenge that Cyrus knows is coming.",
'Heartening Missive (Butterfly)': "The butterfly Missive lets a recipient known to Cyrus improve one important Diplomacy or Performance check, provided it arrives in time, and that can decide a negotiation.",
'Bottled Lightning': "Bottled Lightning makes a target off-guard from range. It is better given to an ally who is ready to throw it than thrown by Cyrus, who would have to take a hand off Aspera.",
'Stumbling Fulu': "Stumbling Fulu needs access to the target's armour and has a fixed, low DC. It belongs to an infiltration more than to a fight.",
'Explosive Missive': "Explosive Missive is a burst of damage delivered by messenger and prepared in advance. Its fixed DC falls behind that of Cyrus's own spells.",
'Blight Breath': "Blight Breath gives resistance to poison while held and a short cone of damage. It is worth considering only against an enemy that relies heavily on poison.",
'Mortalis Coin': "Mortalis Coin is an armour talisman that takes effect when Cyrus drops to 0 Hit Points. A critical hit that would leave him dying 2 leaves him dying 1 instead, and for 10 minutes he dies at dying 5 instead of 4. It costs no action and needs no hands, and it is the cheapest protection against the single hit that would kill him outright. One is worth keeping on the armour whenever the attachment slot is not needed for something else.",
'Guardian Rose': "Guardian Rose takes effect when Cyrus would drop to 0 Hit Points: he stays conscious and heals 2d8+5, at the cost of being enfeebled 1 until the end of his next turn. It keeps him acting when he would otherwise be dying, but the healing is a fixed amount, so it is strongest at low levels and falls behind the Mortalis Coin later. It is an armour talisman.",
'Fade Band': "Fade Band is an armour talisman that casts Invisibility on Cyrus as a reaction when an attack misses him. Attacks against him then need a flat check, and his next Strike is made while he is hidden, so the target is off-guard and takes Laughing Shadow's extra damage. It uses the reaction he also wants for Reactive Strike, and the invisibility ends when he attacks.",
'Elysian Dew': "Elysian Dew surrounds Cyrus for a minute with a 10-foot aura in which he and his allies gain 5 temporary Hit Points each turn and a +1 item bonus to saves. He usually fights among his allies in melee, with some of them within 10 feet, so one action protects several people. It is a potion, so it fits in a Potion Patch.",
'Invisibility Potion': "Invisibility Potion casts Invisibility on Cyrus for one action. Drunk before a fight it lets him approach unseen, and his first Strike is then against an off-guard target, which brings Laughing Shadow's extra damage. Outside combat it is useful for scouting. From level 10 Dimensional Disappearance makes him invisible without it.",
'Oak Potion': "Oak Potion gives Oaken Resilience for 10 minutes, which means resistance to bludgeoning and piercing damage and a weakness to fire. It suits a fight against enemies with weapons or natural attacks and no fire, and it should be drunk before the fight begins.",
'Bottled Omen': "Bottled Omen lets Cyrus roll one saving throw twice within a minute of drinking it. Because the time is so short, it has to be drunk at the start of a fight against a known spellcaster, and it is used up on the first save, which may not be the dangerous one.",
'Panacea': "Panacea attempts to counteract every curse and disease on the drinker, along with blindness and deafness caused by spells. It is the answer to a curse that his allies' spells cannot remove, so one is worth keeping among the group's supplies from the early teens.",
'Elixir of Life': "Elixir of Life heals about as much as a healing potion of its level and adds a bonus against poisons and diseases. It is an elixir and not a potion, so it cannot go in a Potion Patch, which makes the healing potion the better choice for Cyrus.",
'Warding Element Draught': "Warding Element Draught gives a +1 item bonus to AC and saves against effects of one element for its duration. It is worth drinking before a fight against an enemy known to use that element, and not otherwise.",
'Salve of Mental Pattern': "Salve of Mental Pattern gives resistance 10 to mental damage for 10 minutes. Applied before a fight against an enemy that attacks the mind, it removes a large part of that enemy's damage. It needs free hands to apply, so it has to be used before the fight.",
'Time Shield Potion': "Time Shield Potion removes Cyrus from a fight for 2d4 rounds, during which he is immune to everything. It can save his life from a lethal continuing effect, but it also keeps him out of the fight for an unpredictable time.",
'Reactive Flash': "Reactive Flash is a whetstone applied to Aspera. While it lasts, the target of any Strike Cyrus makes as a reaction, such as a Reactive Strike, must succeed at a Reflex save or be off-guard against it. That adds Laughing Shadow's extra damage to his Reactive Strikes, which suits someone whose reach covers a large area.",
'Oil of Swiftness': "Oil of Swiftness gives Aspera the Quickstrike rune for a minute, so Cyrus is quickened with an extra action that can only be a Strike. Before Hasted Assault at 14, that is an additional Strike in every round of a long fight, and it is best made before the Spellstrike, when the multiple attack penalty is lowest. Applying the oil takes a hand and an action, so he applies it just before the two sides meet.",
'Oil of Keen Edges': "Oil of Keen Edges gives Aspera the Keen rune for a minute. It is worth using before a fight against a single powerful enemy if Keen is not one of Aspera's runes, especially when Fearsome and the Phantasmal Doorknob add effects to every critical hit.",
'Oil of Revelation': "Oil of Revelation makes the first creature Aspera damages glow for a minute, so an invisible enemy becomes merely hidden to everyone. After a single hit, a fight against an enemy that nobody could target becomes one in which everybody can.",
'Limning Gem': "Limning Gem outlines anything Aspera hits, so an invisible target becomes concealed until the end of Cyrus's next turn. It does what Oil of Revelation does, for less time.",
"Slayer's Stone": "Slayer's Stone adds 1d6 precision damage against one type of creature for a minute. It is an inexpensive addition against a known type of enemy, but some of the creatures it can be made for are immune to precision damage.",
'Bane Oil': "Bane Oil gives Aspera a Bane rune against one type of creature for a minute. It serves the same purpose as Slayer's Stone and is applied before a fight against a known type of enemy.",
'Valorous Coin': "Valorous Coin gives temporary Hit Points and a +1 bonus to attacks and damage when Cyrus falls below a quarter of his Hit Points, and leaves him fatigued afterwards. It helps him finish a fight while badly hurt, but the fatigue lasts until he is fully healed.",
'Dazing Coil': "Dazing Coil is a weapon talisman. When Aspera damages an off-guard creature, the target must succeed at a Will save or be stunned 1, or stunned 2 on a critical failure. Taking an action from a powerful enemy is very valuable, and Cyrus attacks off-guard targets as a matter of course. Aspera can hold only one talisman or spellheart, so using the coil means removing the spellheart and spending 10 minutes to affix it, which is worth doing before a fight against such an enemy that he has planned for.",
'Grinning Pugwampi': "Grinning Pugwampi is a weapon talisman that takes effect when Aspera damages an off-guard creature. On a failed Will save the target rolls twice and takes the worse result on its checks for a time, and even a success affects its next check. Like the Dazing Coil, it takes the place of Aspera's spellheart, so it is for a planned fight against a single powerful enemy.",
"Gorum's Tear": "Gorum's Tear lets Cyrus roll one attack twice and keep the better result, then leaves him off-guard to that target until his next turn. It works like a casting of Sure Strike that costs no action, but it takes the place of Aspera's spellheart, and Sure Strike from a rank-1 slot does the same without that cost.",
"Murderer's Knot": "Murderer's Knot makes an off-guard target that Cyrus damages bleed, and keeps it off-guard until the bleeding ends, which can prolong Laughing Shadow's extra damage for several rounds. It takes the place of Aspera's spellheart, and creatures immune to bleed ignore it.",
'Dispelling Sliver': "Dispelling Sliver attempts to counteract one spell on a creature Aspera damages, as a rank-8 Dispel Magic. Against an enemy spellcaster protected by its own spells, it can remove the most important of them without an action. It takes the place of Aspera's spellheart, so it is for a planned fight against a known spellcaster.",
'Wolf Fang': "Wolf Fang deals damage equal to Cyrus's Strength modifier when he succeeds at a Trip. It is an inexpensive bonus at low level, but it takes the armour's attachment slot from more important talismans.",
'Phoenix Flask': "Phoenix Flask gives a 40-foot fly Speed for a minute, and the first time Cyrus flies in each round he deals fire damage to the creatures around him. It amounts to a Potion of Flying with damage added, and it fits in a moderate Potion Patch.",
'Potion of Flying (Standard)': "Potion of Flying gives a 40-foot fly Speed for a minute for one action. Against flying enemies, or where a fight takes place at several heights, it decides whether he can reach the enemy at all, and it fits in a Potion Patch.",
'Feather Step Stone': "Feather Step Stone lets Cyrus ignore difficult terrain for one turn as a free action when he Strides or Steps. That is useful against spells that create such terrain, but it occupies the armour's attachment slot.",
'Potion of Emergency Escape': "Potion of Emergency Escape makes Cyrus flee from every enemy with a large bonus to Speed. It gets him out of a fight that is lost, but the fleeing condition prevents him from helping his allies for the minute it lasts.",
'Runestone': "A runestone holds one rune that is not etched into an item. Cyrus needs one at 8, when Astral takes Aspera's only property slot, so that Fearsome can be kept on the runestone and returned to Aspera at 10 instead of being lost or bought again.",
'Glimmering Missive': "Glimmering Missive covers the creatures in a burst with glowing dust for an hour, so they cannot be concealed and invisible ones become easier to target. It takes two actions and free hands, so it is for an ambush that his side expects.",
"Lucky Rabbit's Foot": "Lucky Rabbit's Foot is an armour talisman. When Cyrus fails a Reflex save against a damaging effect, he rerolls it as a reaction, and if the second roll also fails he can Stride up to his Speed. Reflex is his lowest save, and the save this talisman rescues is usually against the area spell that hurts most. It shares the armour's attachment slot with the Mortalis Coin and any spellheart there, and at 175 gp each it is for fights in which area damage is expected.",
}
assert set(_CEV) <= set(C), set(_CEV) - set(C)
for _k, _v in _CEV.items():
    C[_k]['ev'] = _v


# ───────── Consumables added from the survey of items used before a fight, talismans and Potion Patch targets ─────────
def _cn(n, r, g, cat, ev):
    C[n] = dict(r=r, g=g, cat=cat, ev=' '.join(ev.split()))


_cn('Life-Boosting Oil', '040400', 'A', 'Healing and defence', """
Life-Boosting Oil is among the best healing Cyrus can buy, because it is applied hours beforehand and costs nothing
during the fight. The oil lasts 8 hours and gives fast healing for four rounds, beginning the first time he takes
damage. The lesser version restores 3 Hit Points a round for 12 gp, the moderate 6 at level 7 and the greater 10 at
level 11. Twelve Hit Points is close to a lesser healing potion, without the action or the free hand that a potion
needs. It takes effect at the first damage of the day, which may come in a minor fight.""")

_cn('Moon Blossom Tea', '040300', 'A', 'Healing and defence', """
Moon Blossom Tea is the strongest defence against Reflex effects that Cyrus can prepare in advance. For an hour it
gives a +2 item bonus to all initiative rolls and a reaction that turns a failed Reflex save into a success, at the
cost of an hour of its remaining duration. Brewed with the 10-minute tea ceremony it lasts four hours, which allows
the reaction several times in a day. Tea is a kind of potion, though it gains nothing from a Potion Patch because it
is drunk beforehand. At 150 gp it is costly at level 9, and its initiative bonus does not add to another item
bonus.""")

_cn('Therapeutic Snap Peas', '050003', 'A', 'Healing and defence', """
Therapeutic Snap Peas heal a whole group at once, which no potion does. For two actions, up to five creatures within
30 feet each regain 4d8+10 Hit Points and gain a +2 item bonus to saves against poison and disease for a minute. At
85 gp that is far more healing for the gold than potions give, and it is available to a character with no healing
magic of his own. It needs a hand and two actions, so it fits the turn after a damaging area attack more than the
middle of an exchange.""")

_cn('Ablative Armor Plating', '040300', 'B', 'Healing and defence', """
Ablative Armor Plating gives Cyrus temporary Hit Points before a fight for very little gold. It takes 10 minutes to
attach over his armour and is lost when the temporary Hit Points are. The moderate version gives 10 for 10 minutes at
12 gp, so it has to be fitted shortly before a fight he knows is coming, while the greater gives 20 for an hour at
level 7 and 70 gp, which is long enough to wear into a building. Temporary Hit Points from different sources do not
add together, so it is wasted alongside another source of them, and the plating adds 1 Bulk.""")

_cn('Filling Porridge', '030000', 'B', 'Healing and defence', """
Filling Porridge is the cheapest way to raise Cyrus's Reflex save for a fight. For 6 gp the lesser version restores
1d10 Hit Points and gives a +1 status bonus to Reflex saves for 10 minutes. Eating it also requires a DC 16 Will
save, and on a failure he takes a −1 penalty to saves against fey spells and effects for a day, which matters only
where fey are expected. The moderate version at level 10 raises the bonus to +2 for 160 gp. It takes an action and a
hand, so it is eaten before the fight.""")

_cn("Bravo's Brew", '020000', 'B', 'Healing and defence', """
Bravo's Brew gives a +1 item bonus to Will saves for an hour, or +2 against fear, for 7 gp. Effects that target Will
tend to cost actions or control of the character where others cost Hit Points, so an hour of protection suits any
place where enemy spellcasters are likely. It is an elixir and must be drunk beforehand.""")

_cn('Peace in Dreams Tea', '020000', 'B', 'Healing and defence', """
Peace in Dreams Tea gives a +1 item bonus to saves against mental effects for an hour, or for eight hours when brewed
with the 10-minute tea ceremony. Eight hours covers a full day of exploring for 50 gp, which no elixir with the same
bonus matches. It does not add to Bravo's Brew, since both are item bonuses.""")

_cn('Energy Ointment', '030002', 'B', 'Healing and defence', """
Energy Ointment protects a whole group against one kind of energy for the price of a single potion. One dose of the
lesser version gives resistance 5 to acid, cold, electricity or fire to as many as five creatures for 10 minutes, and
costs 11 gp. It takes 10 minutes to apply, so it needs warning of what is coming, and it wears off quickly
afterwards. The moderate version at level 11 gives resistance 10 for an hour.""")

_cn('Panaceatic Salve', '040000', 'B', 'Healing and defence', """
Panaceatic Salve gives 4d8+10 temporary Hit Points for 10 minutes, about 28 on average, for one action and both
hands. That is more than any other single item gives before a fight at its level, and if any remain when it ends he
may attempt a new save against a disease or poison. Ten minutes is short enough that it must be applied when the
fight is close, and temporary Hit Points from other sources do not add to it.""")

_cn('Crimson Godsblood Serum', '330000', 'B', 'Healing and defence', """
Crimson Godsblood Serum is well suited to a Potion Patch in a fight Cyrus expects to be dangerous. For a minute the
lesser version adds a +2 status bonus to his physical damage rolls, and the first time he would fall to 0 Hit Points
he stays conscious and regains 2d8+5. The price of staying up is one round of confusion and a wounded condition one
higher, so it is a last protection and not a way to keep fighting safely. At level 6 it costs 50 gp, and the moderate
version at level 12 gives +3 and 3d8+10.""")

_cn('Fu Water', '020020', 'B', 'Healing and defence', """
Fu Water removes the conditions that take Cyrus out of a fight without harming him, and it is a potion, so it fits a
Potion Patch. Drinking it attempts to counteract one effect that makes him confused, fascinated, frightened or
stupefied, at 3rd rank with a +9 modifier, and leaves him sickened 1. From a patch that is one action with both hands
still on Aspera, where an elixir with a similar effect would cost three. At 21 gp it is worth loading on a day when
enemy spellcasters are expected. It can also be thrown as holy water.""")

_cn('Bottled Catharsis', '020020', 'B', 'Healing and defence', """
Bottled Catharsis attempts to counteract every effect on Cyrus that has the emotion trait or makes him stupefied.
Stupefied is the condition that most threatens a magus, because it lowers his spell DC and can cause any spell he
casts to fail, and fear and other emotion effects are common. The lesser version counteracts at 2nd rank for 15 gp
and the moderate at 4th rank for 75 gp at level 8. It is an elixir, so it cannot go in a Potion Patch and costs a
draw, the drink and a regrip in a fight.""")

_cn('Dust of Disappearance', '330100', 'B', 'Healing and defence', """
Dust of Disappearance casts a 4th-rank Invisibility on Cyrus or a creature within reach for one action, lasting a
minute. This is the version of Invisibility that does not end when he attacks, so for a whole fight each enemy
without another way to see him is off-guard to his attacks and must pass a flat check to target him. At 135 gp it
saves a rank-4 slot and an action compared with casting the spell, and lower-level magic cannot see through it.""")

_cn('Rhino Hide Brooch', '030000', 'B', 'Healing and defence', """
Rhino Hide Brooch gives Cyrus resistance 5 to physical damage for the rest of an enemy's turn, as a reaction when he
would take such damage. Against a creature that attacks two or three times in a turn it can prevent 10 or 15 damage
for 28 gp. It uses his reaction, so from level 6 it is spent in place of a Reactive Strike, and it occupies the
armour's attachment.""")

_cn('Ferrofluid Urchin', '020000', 'C', 'Healing and defence', """
Ferrofluid Urchin reduces one physical hit by 3 as a free action, which leaves Cyrus's reaction available. That is
its advantage over the Rhino Hide Brooch, which prevents more but uses the reaction. The lesser version costs 55 gp
at level 7 for 3 points of damage, and the moderate at level 11 prevents 6 for 225 gp, so it is expensive for what it
stops. It can be affixed only to metal armour of medium or heavy weight.""")

_cn("Soldier's Syrup", '000503', 'A', 'Access and hands', """
Soldier's Syrup gives Cyrus a second potion he can use without a free hand, alongside the one in a Potion Patch. The
syrup is mixed into a one-action potion of its own level or lower and the mixture is drunk beforehand. At any point
in the next hour he can release the potion's effect with a single action that needs no hands. The lesser syrup takes
potions up to level 3 for 12 gp, which covers a lesser healing potion, and the moderate takes potions up to level 6
for 50 gp. If the hour passes unused he becomes enfeebled 1 for a day, so it is for a fight he is sure of, and only
one such potion can be held at a time.""")

_cn('Fury Cocktail', '400000', 'B', 'Weapon treatments', """
Fury Cocktail is the only cheap consumable that raises Cyrus's attack roll, and its drawback falls on his weakest
save. The lesser version gives a +2 item bonus to melee attack rolls for 10 minutes, which applies to the Strike
inside a Spellstrike and so to the spell delivered with it. An item bonus does not add to a potency rune, so with a
+1 Aspera the gain is 1, and it disappears once Aspera reaches +2 until the moderate version at level 12. In exchange
he takes −1 to AC and −2 to Reflex saves for the same 10 minutes. It is a mutagen, so it cannot be combined with
another, and an elixir, so it cannot go in a Potion Patch. It suits a fight against one well-armoured enemy that does
not use area attacks.""")

_cn('Chroma Kaleidoscope', '320000', 'B', 'Weapon treatments', """
Chroma Kaleidoscope adds a strong effect to Cyrus's critical hits for a full hour. While it lasts, a critical Strike
with Aspera forces a Will save against his spell DC, and the target is dazzled for a round on a success and blinded
for a round on a failure. A blinded creature must guess at where its enemies are and is off-guard to them, which can
decide a fight against a single dangerous enemy. Whetstones are applied with one action and a free hand, followed by
an action to take hold of Aspera again, but an hour's duration means that is done well before the fight. It works
only on critical hits, so its value follows how often he lands them.""")

_cn('Morph Jewel', '300002', 'B', 'Weapon treatments', """
Morph Jewel changes the type of damage Aspera deals to bludgeoning, piercing or slashing for a minute, for 12 gp.
Against a creature that resists slashing or is weak to another type it restores or adds damage on every Strike, and
it does so without a second weapon. As a whetstone it takes an action to apply and another to grip Aspera again, and
a minute is too short to apply far ahead, so it is used just before a fight or while he is still out of reach.""")

_cn('Jade Bauble', '400100', 'B', 'Weapon treatments', """
Jade Bauble makes every enemy within Aspera's reach off-guard to everyone until the start of Cyrus's next turn, for
one action. With a 10-foot reach that often covers two or three enemies, and the condition helps each of his allies'
attacks as well as supplying what Laughing Shadow needs. It is a weapon talisman, so it takes the place of Aspera's
spellheart for as long as it is affixed, and it is spent after one use. At 100 gp it belongs to a fight that has been
planned for.""")

_cn('Binding Coil', '220000', 'C', 'Weapon treatments', """
Binding Coil lets Cyrus attempt a Grapple as a free action when a Strike with Aspera deals damage, at any distance
his reach allows. Used on a Reactive Strike it carries no multiple attack penalty, and a grabbed creature cannot
move, so it can stop an enemy that is trying to pass him. The Escape DC is a fixed 20, which most enemies of his
level beat easily, although the attempt still costs them an action. Like any weapon talisman it displaces Aspera's
spellheart while affixed, which is a high price for one attempt.""")

_cn('Eye of Enlightenment', '000102', 'C', 'Weapon treatments', """
Eye of Enlightenment grants a Recall Knowledge check as a free action when Cyrus hits with Aspera, with a critical
failure treated as a failure. It gives him a second source of information in a turn where Magus's Analysis has been
used or is needed for a different creature. It requires expert proficiency in a skill used to identify creatures, which he has from level 5, and as a weapon
talisman it displaces Aspera's spellheart while affixed, so it is seldom worth the exchange.""")

_cn('Prey Mutagen', '021000', 'B', 'Movement', """
Prey Mutagen makes Cyrus much faster for a fight at a cost that matters only against certain creatures. The moderate
version gives a +20-foot status bonus to Speed for 10 minutes for 12 gp, along with a reaction that adds +2 to AC
against one Strike and lets him Step afterwards. Dimensional Assault and Running Recharge both move him by a share of
his Speed, so the bonus carries into them. Animals and beasts gain +2 to attack him and creatures find him more
easily by scent, and as a mutagen it cannot be combined with Fury Cocktail. The Speed bonus replaces the smaller
status bonus from Laughing Shadow.""")

_cn('Eagle-Eye Elixir', '000203', 'B', 'Mission supplies', """
Eagle-Eye Elixir gives a +1 item bonus to Perception for an hour at a cost of 4 gp, and Perception is what Cyrus
rolls for initiative. Acting earlier lets him enter Arcane Cascade and reach a good square before his enemies move,
so a small bonus to that one roll is worth more than its size suggests. The bonus rises to +2 for finding traps and
secret doors. Any worn item that already improves his Perception replaces it, since item bonuses do not add
together.""")

_cn('Cinnamon Seers', '000013', 'B', 'Mission supplies', """
Cinnamon Seers gives a +1 item bonus to Recall Knowledge for an hour for 14 gp. Cyrus chooses his spells by what he
learns about an enemy's saves and weaknesses, and Magus's Analysis makes the check part of his ordinary turn, so the
bonus is used in most fights. Once in that hour, as a reaction, he can reroll a check that gave him no information,
after which the sweet is spent and he cannot benefit from another until the next day. It is a lozenge held in the
mouth, so it needs no hand once taken.""")

_cn("Diplomat's Charcuterie", '000003', 'B', 'Mission supplies', """
Diplomat's Charcuterie gives a +1 item bonus to Diplomacy checks to Make an Impression and to Perception checks to
Sense Motive until the next daily preparations, for 9 gp. Cyrus often speaks for his allies with a modest Charisma,
so a day-long bonus to the first impression is worth having before an audience or negotiation. It takes 10 minutes
to eat.""")


# ───────── Items for saves, senses, movement and storage ─────────
def _iw(n, r, g, cat, slot, plan, band, ev):
    I[n] = dict(r=r, g=g, cat=cat, slot=slot, plan=plan, band=band, ev=' '.join(ev.split()))


_iw("Lover's Gloves", '020002', 'B', 'Worn item', 'Invested', (8, 'Option'), 'Levels 8+', """
Lover's Gloves are the strongest use of the gloves slot for Cyrus, because they give +1 to Diplomacy at all times and
a daily bond that protects someone he cares about. For one action, once a day, he takes the hands of a willing creature
he has strong positive feelings for, of any kind, and it gains a +1 status bonus to all saving throws and 10 temporary
Hit Points for 10 minutes. If the feeling is returned, Cyrus gains the same, and for that time both of them turn a
success against a negative emotion effect into a critical success. The bonus is a status bonus, so it adds to his
resilient rune but not to Heroism or Impeccable Flow, and the ten-minute duration means it is used just before a fight
he can see coming.""")

_iw('Gaze of the Mantis', '030002', 'A', 'Worn item', 'Invested', (11, 'Option'), 'Levels 11+', """
Gaze of the Mantis is a strong eyepiece from level 11, because Cyrus can no longer be flanked, which removes the most
common way enemies make him off-guard. He fights in the middle of a melee with a reach weapon, where several enemies
can often surround him, and every flank they form costs him 2 Armour Class. The +2 item bonus to visual Perception
overlaps with Sunweave's item bonus, and the glasses take the eyepiece slot that greater Obsidian Goggles would use,
so wearing them means finding darkvision elsewhere.""")

_iw('Mask of the Mantis', '000003', 'C', 'Worn item', 'Invested', (5, 'Situational'), 'Levels 5+, greater from 11', """
Mask of the Mantis gives +1 to all Perception checks and, once a day, casts Darkvision or See the Unseen on Cyrus. The
greater mask casts them at 5th rank, at which Darkvision lasts until his next preparations, so it answers darkness
for a whole day without using the eyepiece slot. It takes the head slot, though, which Tactician's Helm already fills,
and its Perception bonus overlaps with Sunweave's, so it suits him only if the helm gives way.""")

_iw('Belt of the Five Kings', '000003', 'C', 'Worn item', 'Invested', (9, 'Situational'), 'Levels 9+', """
Belt of the Five Kings gives permanent darkvision and the Dwarven language, along with small bonuses when dealing with
dwarves, giants and orcs. It takes the belt slot that the Retrieval Belt already uses, and the Retrieval Belt saves an
action each time Cyrus uses an item, so the belt is worth wearing only if darkness costs him more than that.""")

_iw('Tremorsensors', '000002', 'C', 'Worn item', 'Affixed to armour', (4, 'Situational'), 'Levels 4+', """
Tremorsensors give imprecise tremorsense to 20 feet for 10 minutes once a day, which tells Cyrus where an invisible or
hidden creature on the ground is standing without spending an action to Seek. The range is short and the sense does
nothing against flying creatures, so it is a cheap fallback rather than a full answer to invisibility.""")

_iw('Stalk Goggles', '020001', 'C', 'Worn item', 'Invested', (4, 'Situational'), 'Levels 1+', """
Stalk Goggles give all-around vision for a minute once a day, and for that minute Cyrus cannot be flanked, which covers
most of one fight for 20 gp. Activating them takes one action. They take the eyepiece slot, so they compete with
Obsidian Goggles, and the choice is between darkvision for an hour and immunity to flanking for a minute.""")

_iw('Collar of the Shifting Spider', '000303', 'B', 'Worn item', 'Worn, not invested', (5, 'Option'), 'Levels 5+', """
Collar of the Shifting Spider saves the action of drinking a mutagen, because a mutagen loaded into it takes effect as
Cyrus rolls initiative, at half its usual duration. With a moderate Prey Mutagen that means a +20-foot status bonus to
Speed for five minutes from the first moment of every fight, which lengthens Dimensional Assault without spending
anything once the fight has begun. It does not need to be invested, and it is only as good as the mutagens he is
willing to use, since most carry a drawback.""")

_iw("Vaultbreaker's Harness", '000402', 'B', 'Worn item', 'Invested', (6, 'Option'), 'Levels 6+', """
Vaultbreaker's Harness gives a +10-foot item bonus to Speed for a minute each time Cyrus spends an action to cinch it,
with no limit on how often, so it is the largest lasting Speed bonus he can have before level 9. It replaces the Shawl
of Seasons' +5 rather than adding to it. With Arcane Cascade that takes him to 45 feet, and with Tailwind's +10 status
bonus in place of Arcane Cascade's to 50, where Dimensional Assault reaches 25 feet. It also carries thieves' tools and
a crowbar that return each sunset, and it uses the backpack slot, which nothing else he wears needs.""")

_iw('Sleeves of Storage', '000203', 'B', 'Worn item', 'Invested', (4, 'Option'), 'Levels 4+, greater from 9', """
Sleeves of Storage carry 10 Bulk of items without adding to Cyrus's load, 40 Bulk in the greater version at 9, and he
can take any item out with one free hand as a single Interact action. No single item can be more than 1 Bulk, but
scrolls, potions, tools and supplies all fit, so the sleeves serve as an invested store that never has to be put down
and opened. They can also shelter a Tiny familiar for an hour, and they take the garment slot.""")

_iw("Squire's Tabard", '000310', 'C', 'Worn item', 'Invested', (2, 'Situational'), 'Levels 2+', """
Squire's Tabard lets Cyrus Stride twice for one action once a day, ignoring difficult terrain, provided he ends next to
an ally. That is an extra action's worth of movement for 25 gp, but the requirement to end beside an ally limits it to
moments when he is going to someone's aid, and it takes the garment slot that Sleeves of Storage would use.""")

_iw("Quick Runner's Shirt", '000300', 'C', 'Worn item', 'Invested', (5, 'Situational'), 'Levels 5+', """
Quick Runner's Shirt spends two actions on two Strides with a +10-foot item bonus, once an hour, so the standard shirt
adds 20 feet of movement without saving an action. The greater version, which Strides three times for the same two
actions, is the one worth wearing, since that is an extra action of movement in each fight.""")

_iw('Boots of Quick Marching', '000320', 'B', 'Worn item', 'Invested', (3, 'Option'), 'Levels 3+', """
Boots of Quick Marching let Cyrus Step twice for one action once a day, which is the cheapest way to move 10 feet
without triggering reactions. That matters most on the turn he needs to leave the reach of an enemy with Reactive
Strike, and the boots also double how long he can Hustle. They take the shoes slot until a Speed item needs it.""")

_iw('Clockwork Heels', '000300', 'C', 'Worn item', 'Worn, not invested', (7, 'Situational'), 'Levels 7+', """
Clockwork Heels give a +5-foot item bonus to Speed without being invested, which is their one advantage over the Shawl
of Seasons. The two bonuses are of the same type and do not add together, so the heels matter only if the shawl's
investment is needed elsewhere.""")

_iw('Backfire Mantle', '020000', 'C', 'Worn item', 'Invested', (3, 'Situational'), 'Levels 3+, greater from 8', """
Backfire Mantle gives a +1 circumstance bonus to Reflex saves against Cyrus's own spells and his allies', +2 from the
greater version, and resists splash damage from their alchemical items. It helps when his allies' area spells
regularly catch him in melee, but it does nothing against an enemy's spells, and it takes the cloak slot that the
Cloak of Social Graces uses.""")

_iw('Dweomerveil', '010102', 'C', 'Worn item', 'Invested', (8, 'Situational'), 'Levels 8+', """
Dweomerveil's +1 item bonus to saves against one chosen tradition is the same size as the resilient rune's bonus to
all saves from level 8, so the two do not add together. Its value is the reaction that teleports Cyrus up to 30 feet,
or 45 on a critical success, once a day after he succeeds at a save against a spell of that tradition, which can take
him out of a lingering area or away from a caster.""")

_iw('Psychopomp Mask', '030000', 'B', 'Worn item', 'Invested', (1, 'Option'), 'Levels 1+', """
Psychopomp Mask is a 5 gp safeguard against death. The first time Cyrus starts a turn at dying 3 or worse, he stops
dying and stays unconscious at 0 Hit Points instead of rolling a recovery check. It works once and then cannot work
again for a year, and it takes the mask slot, but at its price it is worth wearing whenever no other mask is.""")

_iw('Golden Legion Epaulet', '100002', 'B', 'Worn item', 'Invested', (3, 'Option'), 'Levels 3+', """
Golden Legion Epaulet gives Cyrus and every ally within 60 feet who follows his order a +1 status bonus to attack rolls,
damage rolls and saves against fear until the start of his next turn, once a day for one action. Used in the round in
which his allies all attack, that improves every Strike they make, and the epaulet takes a slot that nothing else he
wears uses.""")

_iw('Bracers of Pain', '030000', 'B', 'Worn item', 'Invested', (12, 'Option'), 'Levels 12+', """
Bracers of Pain are strongest for their activation. Whenever an effect makes Cyrus immobilized, slowed, stupefied or
paralysed, he can attempt to counteract it as a free action at rank 6 with a +22 modifier, with no daily limit, which
can undo a paralysis before it costs him a turn. Their +2 item bonus to Will saves is one higher than his resilient
rune until level 14, when the greater rune matches it. They take the bracers slot, which nothing else he wears uses.""")

_iw('Bloodstride Boots', '000402', 'C', 'Worn item', 'Invested', (13, 'Situational'), 'Levels 13+', """
Bloodstride Boots cast Translocate on Cyrus once an hour for two actions, which gives him a reliable escape or approach
in every fight. From level 13 he can prepare Translocate himself as a studious spell, so the boots mainly save a slot,
and they take the shoes slot that a Speed item would use.""")

_iw('Corpseward Pendant', '000003', 'C', 'Worn item', 'Invested', (5, 'Situational'), 'Levels 5+', """
Corpseward Pendant makes Cyrus undetectable to undead for ten minutes, once an hour, until he attacks or touches one.
It lets him scout past mindless undead, but intelligent ones can resist it with a DC 18 Will save that falls behind
their saves as he gains levels, so its value lasts only through the early and middle levels.""")

_iw("Lookout's Spyglass", '000002', 'C', 'Held item', 'Held', (2, 'Situational'), 'Levels 2+', """
Lookout's Spyglass gives a +1 item bonus to the next initiative roll within an hour after a minute spent studying the
surroundings, once a day. Before Sunweave it is a cheap way to act earlier in a fight Cyrus is about to begin, but from
level 7 Sunweave's item bonus is the same size and the two do not add together.""")

_iw('Floppy Rag Doll', '210000', 'C', 'Held item', 'Held', (4, 'Situational'), 'Levels 4+', """
Floppy Rag Doll stops an enemy within 30 feet from using reactions for the rest of Cyrus's turn even on a successful
Will save, once an hour, which is what he needs before a Spellstrike next to an enemy with Reactive Strike. Two costs
limit it. It is held in one hand, which means letting go of Aspera with one hand and taking hold again, and its
activation is a manipulate action that can itself trigger the reaction if he is already in reach. Its fixed DC of 19
also falls behind enemies' Will saves after the early levels.""")

_iw('Tome of Dripping Shadows', '000001', 'D', 'Held item', 'Held', (10, 'Situational'), 'Levels 10+', """
Tome of Dripping Shadows gives darkvision only while it is held, which Cyrus cannot do with Aspera in both hands, and
its other benefits apply to shadow spells he seldom prepares. It is useful only for darkvision outside a fight.""")

_iw("Dragon's Eye Charm", '100002', 'C', 'Held item', 'Held', (7, 'Situational'), 'Levels 7+', """
Dragon's Eye Charm has four uses, each once a day: a fire attack spell at a fixed +13 attack, darkvision while he
sustains it for up to ten minutes, fire resistance 5 for ten minutes and the Draconic language. The darkvision needs a
hand on the charm and an action every round, so it serves for exploring a dark place rather than fighting in one, and
its other uses are minor.""")

_iw('Hardlight Buckler', '030000', 'B', 'Worn item', 'Invested', (6, 'Option'), 'Levels 6+', """
Hardlight Buckler gives Cyrus a shield that needs no hand. For one action he gains a +1 circumstance bonus to Armour
Class and can Shield Block damage from any attack, spell or magical effect with Hardness 6, or 10 from the greater
version. Unlike the Shield cantrip, blocking does not lock it out for ten minutes, so he can block every round until the
shield is destroyed, and it repairs itself while broken. The cantrip's Hardness grows faster, so from level 5 the
buckler's advantage is repeated use rather than size, and its Shield Block uses the same reaction as Reactive
Strike.""")

_iw('Sihedron Medallion', '020000', 'B', 'Worn item', 'Invested', (5, 'Option'), 'Levels 5+, greater from 9', """
Sihedron Medallion gives Cyrus 10 temporary Hit Points for eight hours once a day, so a single activation in the
morning covers every fight that day. The greater version at 9 raises that to 16 and adds a +1 item bonus to saves, and
the major version at 15 a +2 bonus, but those bonuses are the same size as his resilient runes at those levels and do
not add to them.""")

_iw('Fearless Sash', '010000', 'C', 'Worn item', 'Invested', (7, 'Situational'), 'Levels 7+', """
Fearless Sash gives a +1 status bonus to saves against fear and once a day reduces the frightened value of Cyrus and of
allies next to him by 1. It takes the belt slot that the Retrieval Belt uses, and fear is one effect among many, so it
does not justify giving up the belt.""")

_iw('Thunder Helm', '010000', 'D', 'Worn item', 'Invested', (5, 'Situational'), 'Levels 5+', """
Thunder Helm gives a +1 circumstance bonus to saves against auditory and visual effects at the cost of a −1 penalty to
Perception checks that rely on sight or hearing, which includes most initiative rolls. Its daily burst of gunfire
strikes everyone within 20 feet, his allies included, and the helm takes the head slot that Tactician's Helm uses.""")

_iw('Pyrefeather Cloak', '020000', 'C', 'Worn item', 'Invested', (3, 'Situational'), 'Levels 3+', """
Pyrefeather Cloak answers fire. As a reaction to a fire effect, Cyrus gains fire resistance 5 and a +1 circumstance
bonus to the save against it, and can attempt at once to end persistent fire damage. Fire is a common damage type for
spellcasters and many creatures, but the reaction competes with Reactive Strike, and the cloak takes the slot that the
Cloak of Social Graces uses.""")

_iw("Metuak's Pendant", '010002', 'C', 'Worn item', 'Invested', (5, 'Situational'), 'Levels 5+', """
Metuak's Pendant gives a +1 item bonus to saves against mental effects that would confuse, control, frighten or
stupefy Cyrus, +2 if a fiend is the source. After he succeeds at one of those saves it gives him and every ally within
30 feet a +1 status bonus against the same effects for a minute, once an hour. From level 8 the resilient rune's bonus
equals the item bonus, so what remains is the protection for his allies, which is worth most against enemies that
rely on fear or control.""")


# consumables
_cn('Static-Muscular Relay', '040000', 'B', 'Healing and defence', """
Static-Muscular Relay gives a +2 circumstance bonus to Armour Class and Reflex saves for a minute, ending early the
first time Cyrus is hit by an attack or fails a Reflex save. A circumstance bonus adds to his armour, runes and any
status bonus, so at the start of a hard fight it makes him markedly harder to hit and better at avoiding area damage.
It takes one action and a free hand, so it is easiest to use before he takes hold of Aspera or from a Retrieval
Belt.""")

_cn('Wine of the Blood', '030000', 'B', 'Healing and defence', """
Wine of the Blood heals 2d10 Hit Points, attempts to counteract every negative emotion effect on Cyrus at rank 3 with a
+9 modifier, and gives a +1 status bonus to Will saves, +2 against emotion effects, for a minute. It is a remedy for
fear and despair once they have taken hold, which most healing does not touch, and as a potion it can be loaded into a
Potion Patch and drunk without a free hand. Its counteract modifier is fixed, so it becomes less reliable against
higher-level enemies after the middle levels.""")

_cn('Star of Cynosure', '030000', 'B', 'Healing and defence', """
Star of Cynosure turns a failed Will save against a mental spell into a success, or a critical failure into a failure,
and gives a +2 status bonus to saves against mental spells for the next minute. Cyrus has the master proficiency in
Will saves that it requires from level 9, and activating it costs no action. It is activated before the roll, so it is
spent on the save he judges most dangerous.""")

_cn('Heartening Missive (Rabbit)', '020000', 'C', 'Healing and defence', """
The rabbit Missive gives a +1 item bonus to Reflex saves for 24 hours, and the bull and turtle versions do the same for
Fortitude and Will, each for 50 gp. A recipient can benefit from only one missive a day, and it is addressed to a
creature the writer knows, so it is usually an ally who sends one to Cyrus. From level 8 the resilient rune gives the
same bonus to every save, so the missives matter only from levels 5 to 7.""")

_cn('Darkvision Elixir', '000003', 'B', 'Mission supplies', """
Darkvision Elixir gives darkvision for ten minutes, an hour or a full day depending on the version, at 6, 11 and 90 gp.
The moderate elixir covers most delves into darkness, and the greater one is the cheapest way to have darkvision all
day without an item slot, which makes it the main alternative to Obsidian Goggles when the eyepiece slot holds
something else.""")

_cn('Dragonfly Potion', '020400', 'B', 'Movement', """
Dragonfly Potion gives a fly Speed equal to Cyrus's land Speed for a minute and stops enemies of his level or lower from
flanking him. Flight at his full Speed, together with Dimensional Assault, lets him reach an enemy anywhere on the
field, and as a potion it can be loaded into a Potion Patch and drunk without a free hand.""")

_cn('Ommatophoric Mutagen', '020001', 'C', 'Healing and defence', """
Ommatophoric Mutagen gives all-around vision for a minute, so Cyrus cannot be flanked, along with a +2 item bonus to
visual Perception checks. It costs a −2 penalty to saves against visual effects for the same minute, which is a real
risk against enemies with gazes or blinding light. A Collar of the Shifting Spider can inject it at initiative for half
the duration.""")

_cn('Juggernaut Mutagen', '020000', 'C', 'Healing and defence', """
Juggernaut Mutagen gives an item bonus to Fortitude saves and temporary Hit Points, and the greater version turns
successful Fortitude saves into critical successes. Its −2 penalty to Will saves, Perception and initiative works
against what Cyrus relies on to act first and resist control, so it is worth drinking only against an enemy whose
threat is entirely physical, such as a poisonous creature.""")

_cn('Serene Mutagen', '010000', 'D', 'Healing and defence', """
Serene Mutagen strengthens Will saves, especially against mental effects, but it takes 1 from Cyrus's attack rolls and
spell DCs and 1 from every damage die. Those are the numbers his whole contribution in a fight depends on, so it suits
only a situation in which he does not expect to fight.""")

_cn('Quicksilver Mutagen', '010300', 'C', 'Movement', """
Quicksilver Mutagen gives an item bonus to Reflex saves and a status bonus to Speed, +2 and 10 feet for ten minutes in
the moderate version, and the Speed bonus replaces Arcane Cascade's 5 feet rather than adding to it. It costs Hit
Points equal to twice his level that cannot be restored while it lasts, and −2 to Fortitude saves, so it trades
durability for speed in a way that suits a chase better than a fight.""")

_cn('Sanguine Mutagen', '010000', 'D', 'Healing and defence', """
Sanguine Mutagen gives an item bonus to Fortitude and Reflex saves, larger against disease and poison, but every
slashing or piercing hit then gives Cyrus 1d6 persistent bleed damage. He fights in melee, where those hits are
frequent, so the drawback outweighs the bonus except against diseases and poisons outside combat.""")

_cn('Snarling Badger', '020000', 'C', 'Healing and defence', """
Snarling Badger casts Heroism on Cyrus as a free action when he recovers from dying, so he returns to the fight with a
+1 status bonus to attacks, saves and checks, +2 from the moderate version. It does nothing until he has already
fallen, but that is when a bonus to his next saves matters most, and the Heroism lasts until it expires or he is no
longer wounded.""")

_cn('Conrasu Coin (Arbiter)', '000003', 'B', 'Mission supplies', """
The arbiter coin gives a +2 circumstance bonus to one Diplomacy check to Make an Impression for 7 gp, and activating it
costs no action. A circumstance bonus adds to his item bonuses to Diplomacy, so it is a cheap way to make a first
impression count when a meeting matters.""")

C['Bottled Omen']['g'] = 'B'
C['Bottled Omen']['ev'] = ' '.join("""
Bottled Omen lets Cyrus roll a saving throw twice and keep the better result, at any point in the minute after drinking
it. He chooses whether to use it on each save, so it can be kept for the one that matters, though the minute is short
and it has to be drunk as a fight begins. As a potion it can be loaded into a Potion Patch and drunk for one action
without letting go of Aspera.""".split())


# ───────── Defensive items from the survey of AC and save bonuses ─────────
_iw('Floating Shield', '030200', 'B', 'Held item', 'Strapped to 1 hand', None, 'Levels 11+, greater from 15', """
Floating Shield gives Cyrus a shield's +1 circumstance bonus to Armour Class for a minute without needing a hand, which
suits a character who fights with both hands on a polearm. One action at the start of a hard fight does what the Shield
cantrip does for an action every round, so across a long fight it saves several actions. The bonus is circumstance, so
it does not add to Shield's, and while the shield floats he cannot Shield Block with it. The activation has the
manipulate trait, so it is best used before an enemy is within reach. The base version works once a day, and the greater
version as often as he likes.""")

_iw('Clockwork Shield', '020000', 'D', 'Held item', 'Held in 1 hand', None, 'Levels 11+', """
Clockwork Shield gives its bearer an extra reaction each turn for a minute that can be used only to Shield Block, which
lets a shield fighter block every round and keep a reaction for something else. It has to be held in one hand, and
Cyrus fights with both hands on Aspera, so he cannot use it.""")

_iw("Lieutenant's Sash", '020000', 'C', 'Worn item', 'Invested', None, 'Levels 6+', """
Lieutenant's Sash gives +1 to Cyrus's Armour Class against attacks made with a reaction he triggers, and +1 to saves
those reactions call for, and once an hour it can give an ally the same protection. The bonus applies to the Reactive
Strike that a Spellstrike's manipulate trait can provoke, which is the most common reaction he triggers. It is a small
bonus, and it takes the belt slot that the Retrieval Belt needs, so it is worth wearing only if he does without that
belt.""")

_iw('Warding Tattoo', '020000', 'B', 'Worn item', 'Invested', None, 'Levels 5+', """
Warding Tattoo gives Cyrus, once a day as a reaction, a +1 status bonus to Armour Class and saves and resistance 2
against one attack, save or damaging effect, chosen once he sees it coming. As a tattoo it takes no worn slot, only an
investment, and at 140 gold pieces it is one of the cheapest permanent defences he can add. The bonus is a status bonus,
so it does not add to Heroism, and it uses the reaction he otherwise keeps for Reactive Strike.""")

_iw('Sturdy Neck Stock', '030000', 'B', 'Worn item', 'Invested', None, 'Levels 11+', """
Sturdy Neck Stock gives +1 to Armour Class against attacks while Cyrus is off-guard from flanking, and once a day for a
minute it stops hidden, undetected and flanking creatures of his level or lower from making him off-guard at all. A
front-line fighter with reach is often flanked, so the daily minute protects him in the fight that matters most. Gaze
of the Mantis does the same without a time limit in the eyepiece slot, so the neck stock is the choice if that slot
holds something he values more.""")

_iw('Sihedron Ring', '020002', 'B', 'Worn item', 'Invested', None, 'Levels 6+, greater from 12', """
Sihedron Ring gives a +1 status bonus to Armour Class against attacks made during reactions, +2 in the greater version,
which covers the Reactive Strike a Spellstrike can provoke. It also makes Cyrus immune to severe cold and heat, which
removes a whole class of travel hazards, and it can change the look of his armour and clothes at will. The bonus is a
status bonus, so it does not add to Heroism.""")

_cn('Conrasu Coin (Bythos)', '020100', 'C', 'Healing and defence', """
Conrasu Coin (Bythos) is an armour talisman that gives +2 to Armour Class against one attack as a free action, then lets
Cyrus Stride 10 feet without triggering reactions once the attack is resolved. The step out of reach after the attack is
worth as much as the bonus, but it occupies the armour's talisman place, which the Mortalis Coin usually holds, and at
200 gold pieces for a single use it is expensive.""")

# ───────── Homebrew items ─────────
def _hb(n, r, g, level, traits, fields, body, ev):
    tr = [('Homebrew', '#items')] + [(t, 'https://2e.aonprd.com/Traits.aspx?Name=' + t) for t in traits]
    I[n] = dict(r=r, g=g, cat='Worn item', slot='Invested', plan=None, band='Homebrew item', ev='\n\n'.join(' '.join(q.split()) for q in ev.strip().split('\n\n')),
                custom={'name': n, 'url': '#items', 'source': 'homebrew', 'level': level, 'action': None, 'action_text': '',
                        'traits': tr, 'fields': fields, 'traditions': [], 'book': 'Homebrew item', 'body': body,
                        'heightened': '', 'remaster': True, 'kind': 'item'})


def _vt(rows):
    return ('<div class="tw"><table class="tbl vt"><thead><tr><th>Version</th><th class="num">Level</th><th class="num">Price</th><th>Changes</th></tr></thead><tbody>'
            + ''.join(f'<tr><td><b>{a}</b></td><td class="num">{b}</td><td class="num">{c}</td><td>{d}</td></tr>' for a, b, c, d in rows) + '</tbody></table></div>')


_ONE = '<span class="pf" title="One action" aria-label="One action">1</span>'

_hb('Everfull Potion Patch', '000503', 'A', 'Item 6+', ['Invested', 'Magical'], [('Usage', 'worn'), ('Bulk', '—')],
    "<p>This oiled leather pad has a small resealing pocket that holds a single potion against the skin. It never wears out, however often it is refilled. Filling the patch and affixing it is a 1-minute activity that takes two hands and has the manipulate trait. The potion must be 10th level or lower.</p>"
    f"<p><strong>Activate</strong> {_ONE} (concentrate); <strong>Frequency</strong> once per day; <strong>Effect</strong> The potion in the patch affects you without you needing to hold it.</p>"
    "<p>Unlike an ordinary <em>potion patch</em>, this patch isn't used up when activated, and you can fill it again, though you can't activate it again until the next day. A potion left in the patch loses its magic at your next daily preparations. Only one potion patch of any kind works on you at a time; affixing another negates the magic of the first.</p>"
    + _vt([('Everfull Potion Patch', 6, '200 gp', '<span class="muted">Base version</span>'),
           ('Everfull Potion Patch (Greater)', 12, '1,800 gp', 'The potion can be any level, and the frequency is twice per day.')]),
    """
Everfull Potion Patch keeps the one-action, hands-free potion that makes the ordinary patch so useful to Cyrus, without
the cost of a new patch for every potion. He fills it before a fight and drinks it with both hands still on Aspera, and
he can fill it again once he has used it, though it works only once a day, twice in the greater version. A Retrieval
Belt can bring out any item rather than only a potion, but drinking from it costs a regrip and an extra action, so the
patch remains the faster choice for the one potion he expects to need.""")

_hb("Smudge's Ink Bottle", '000323', 'A', 'Item 4+', ['Unique', 'Invested', 'Magical'], [('Usage', 'worn on a belt'), ('Bulk', '—')],
    "<p>This squat octagonal ink bottle hangs from a belt, stoppered with a brass cap etched with its owner's sigil. Inside lives Smudge, a mouse-sized drakeling of animated, enchanted ink with smooth, glassy skin and fins like quill tips, whose colour shifts with its mood.</p>"
    "<p>While the bottle is invested, Smudge is your familiar, following the normal rules for familiars. During your daily preparations, you choose two familiar or master abilities for it.</p>"
    f"<p><strong>Activate—Return to the Bottle</strong> {_ONE} (concentrate); <strong>Effect</strong> Smudge, if it's within 30 feet of you, flows back into the bottle. While inside, it can't act and can't be targeted or harmed, and you gain no benefit from its master abilities. A spell slot or cantrip granted by a master ability stays prepared, but you can't cast it while Smudge is inside.</p>"
    f"<p><strong>Activate—Unstopper</strong> {_ONE} (concentrate); <strong>Effect</strong> The cap lifts on its own and Smudge flows out into an unoccupied space adjacent to you.</p>"
    "<p>While Smudge is in the bottle or riding with you, it can move with you and doesn't count as a creature you bring with you when you teleport.</p>"
    "<p>If Smudge is reduced to 0 Hit Points, it collapses into a pool of shimmering ink. The ink flows back into the bottle on its own if the bottle is within 30 feet; otherwise you can collect it into the bottle with an Interact action while adjacent to it. Smudge then reforms inside the bottle and can't come out until 24 hours have passed. If the bottle is destroyed, Smudge remains a pool of ink that can be gathered into any container, but it can't reform or come out until the bottle is repaired or replaced, and then it reforms inside the bottle.</p>"
    "<p><strong>Special</strong> If you gain a familiar from the Witch Dedication or the witch class, or as a wizard with the improved familiar attunement arcane thesis, that familiar is Smudge, and the bottle gives it two additional familiar or master abilities each day.</p>"
    + _vt([("Smudge's Ink Bottle", 4, '90 gp', '<span class="muted">Base version</span>'),
           ("Smudge's Ink Bottle (Greater)", 9, '700 gp', 'You choose four familiar or master abilities each day instead of two, and the Special ability gives four additional abilities instead of two. Smudge reforms after 1 hour instead of 24 hours.')]),
    """
Smudge's Ink Bottle gives Cyrus a familiar that grows with him, and from level 9 it is one of the strongest items he carries, because it turns his Witch Dedication familiar into a source of spell slots and combat actions. The base bottle's two abilities a day suit exploration and research at first: Flier and Share Senses for scouting, or Skilled (Arcana) and Second Opinion for an automatic Aid on his Arcana checks to Recall Knowledge. From level 7, Spell Battery adds a spell slot three ranks below his highest, which serves his broad spellcasting better than any other ability.

With the Witch Dedication, the bottle adds two abilities to the two that the familiar already has, or four with the greater version. Once Smudge has four or more abilities, it can take on the form of a specific familiar, a choice that is permanent once made.

Among the four-ability specific familiars, the Mockingfey and the Golden Ermine stand out as having particularly useful abilities. The Mockingfey has Independent, allowing it to take one action each round even when it isn't commanded, which it can use to Gibe an enemy within 60 feet, making that enemy off-guard on a failed Will save. The Golden Ermine can instead, once a day, use Twinkle Tail as one of its two actions when commanded, leaving it another action that turn, to give a willing target within 30 feet a boon. The boon is a fortune effect that lets the target roll any attack roll or saving throw of their choice in the next minute twice and keep the higher result, with no further action or reaction cost.

Among the five- and six-ability specific familiars, the standout is the Fey Dragonet. It fits Smudge's flavour and appearance most closely, and it provides the single strongest combat option of any specific familiar with its two-action Euphoric Breath, which it can use when commanded with one of Cyrus's actions. Euphoric Breath can be used once per hour and affects a 10-foot cone, which can be placed by Smudge riding on Cyrus's shoulder, and targets in the area that fail a Fortitude save are stupefied 2 and slowed 1 for 1d4 rounds. This is a potent effect to use as a third action, effectively once per combat. One small drawback is the poison trait on the breath, meaning some enemies may be immune to it, at higher levels or among some creature families.

While riding with Cyrus or in the bottle, Smudge moves with him and doesn't disrupt his teleportation, so it keeps up with Dimensional Assault. Riding in his space also puts it inside any area aimed at him, so Return to the Bottle is worth its action on turns when such an effect is likely, and if Smudge falls it reforms the next day, or within an hour with the greater version.""")


# ───────── Speed survey ─────────
_iw('Energy Robe', '010400', 'B', 'Worn item', 'Invested', None, 'Levels 7+', """
Energy Robe in its fire version gives Cyrus resistance 5 to fire at all times and, once a day, a +30-foot status bonus to
Speed for a minute. That is the effect of Fleet Step without spending a slot, and it takes him to 65 feet with the Shawl
of Seasons, or 70 with a cinched Vaultbreaker's Harness. The bonus is a status bonus, so for that minute it replaces
Tailwind's rather than adding to it. The activation takes two actions and uses Interact, so it is best used just before
a fight he can see coming, or on a turn where crossing the battlefield matters more than attacking. The other versions
give resistance to cold, acid or electricity with a movement effect of their own, and are worth it only where that
element dominates.""")

_iw('Bracers of Devotion', '000000', 'D', 'Worn item', 'Invested', None, 'Levels 11+', """
Bracers of Devotion improve a champion's divine ally whenever a devotion spell is cast, and one of those benefits raises
a mount's Speed. They work only with a champion's divine ally and devotion spells, so they do nothing for Cyrus.""")

_iw('Jerkin of Liberation', '010300', 'D', 'Worn item', 'Armour', None, 'Levels 17+', """
Jerkin of Liberation is a suit of +2 greater resilient studded leather that gives a +15-foot item bonus to Speed and
protects against penalties to Speed and incapacitation effects. As light armour it gives Cyrus about 2 less Armour Class
than his Lattice Armor, and its runes are fixed at a level he will have passed by 17, so the Speed is not worth the
defence it costs him.""")

_cn('Egg Cream Fizz', '000200', 'C', 'Movement', """
Egg Cream Fizz is an elixir that gives a +5-foot item bonus to Speed for 10 minutes, with a small extra effect chosen
when it is made, such as Stepping into difficult terrain with the vanilla syrup. Before Cyrus has the Shawl of Seasons
it does the same job for a single fight at 27 gold pieces, and once he has the Shawl it adds nothing, because both
bonuses are item bonuses.""")

_cn('Applereed Mutagen', '010300', 'C', 'Movement', """
Applereed Mutagen gives a status bonus to Speed, +10 feet in the lesser version, and makes Cyrus one size larger for its
duration, at the cost of a -1 penalty to Armour Class and a -2 penalty to Reflex saves. Its Speed bonus is a status
bonus, so it does not add to Tailwind, and the penalties fall on the defences he most needs to protect. It is worth
having only when Tailwind is not available and a burst of movement matters more than his defence.""")

_cn('Spun Cloud', '021200', 'B', 'Movement', """
Spun Cloud is exhaled as a 20-foot burst within 60 feet that lasts a minute, with an effect that depends on its colour.
The white cloud, at 7 gold pieces, gives everyone who starts a turn inside it a +10-foot item bonus to Speed for that
turn, so for one action it speeds up Cyrus and every ally fighting in the area. The red cloud, at level 8, makes
creatures inside it frightened 2 on a failed Will save, which is strong control in a crowded fight, and the black and
blue clouds give concealment or resistance to electricity. It has to be held to use, so like other held consumables
it costs a regrip in a fight, and it is best used just before one.""")


# ───────── Outlier-search items (3 December) ─────────
def _ip(n, r, g, cat, slot, plan, band, ev):
    I[n] = dict(r=r, g=g, cat=cat, slot=slot, plan=plan, band=band,
                ev='\n\n'.join(' '.join(p.split()) for p in ev.strip().split('\n\n')))


_ip('Quickstrike', '400300', 'C', 'Weapon rune', 'Weapon property', None, 'Levels 16+', """
Quickstrike makes Cyrus permanently quickened, with the extra action usable only for a Strike with Aspera. On its own
that is a free attack every turn, which is why it is among the most expensive property runes.

It does less for him than that suggests. On a turn he Spellstrikes, the extra Strike either comes first and pushes
the Spellstrike to a −5 multiple attack penalty, or comes after it at −10, so it is rarely worth taking, and its value
lies in the turns he spends recharging. In the fights where an extra action matters most he aims to be quickened more
flexibly, by Hasted Assault, Haste or a Potion of Quickness, and being quickened by two sources still gives only one
extra action, so the rune adds nothing while those last.""")

_ip('Pocket Watch of Stethelos', '004200', 'C', 'Held item', 'Held in 1 hand', None, 'Levels 8+', """
The Pocket Watch of Stethelos holds two rare time effects at item 8. Once a day it gives an ally an extra Step or
Stride for one action, and once a day it lets its holder take three moves while time stands still, so no enemy can
react to any of them. The second is a stronger form of the Time Jump spell, and the watch provides it every day
without a slot.

For Cyrus the obstacle is his hands. The watch has to be held to activate, and with Aspera in both hands, drawing it
costs an action on top of each activation. That turns the paused movement into a whole turn spent moving, and gives an
ally's extra Stride a two-action price. It suits an escape or a rescue that has to happen without triggering
reactions, but it doesn't fit his turns in a fight.""")

_ip('Tallowheart Mass', '030300', 'C', 'Held item', 'Held in 1 hand', None, 'Levels 8+', """
Tallowheart Mass is three single-use portions in one item, and each can be spent on whichever effect the moment calls
for: a minute of quickened Strikes, healing of 4d8+12 Hit Points (a little more than a moderate healing potion), or a
minute of resistance 10 to fire. That flexibility across three uses is good value for item 8.

For Cyrus it compares poorly with a Potion of Quickness in a Potion Patch. The mass has to be held, and the quickening
portion is rubbed between both hands, so using it means letting go of Aspera and spending actions to draw it and take
up his grip again, where the patch costs a single action. Its extra action is also limited to Strikes, which serve him
less than the potion's choice of Stride or Strike.""")


# ───────── Hexweave Hauberk (homebrew armour, 3 December) ─────────
_FREE = '<span class="pf" title="Free action" aria-label="Free action">f</span>'


def _sp(n, i):
    return f'<a href="https://2e.aonprd.com/Spells.aspx?ID={i}"><em>{n}</em></a>'


_HX_BODY = (
    "<p>Fine wire runs through the links of this lattice armor in a pattern of interlocking hexagons, each cell no wider than a fingernail. While the armor holds a spell, a faint light runs along the edges of every cell. When the spell is released, the pattern goes dark again.</p>"
    "<p><strong>Activate—Charge Hexweave</strong> 1 minute (concentrate); <strong>Frequency</strong> once per day, during your daily preparations; <strong>Effect</strong> You expend a spell slot and release its energy into the wire. The energy spreads from cell to cell until the whole pattern holds it, and the lattice shapes it into one of the following spells, chosen by you. The slot must be of the spell's listed rank or higher. You don't need to know the spell or have it in your spellbook, because the pattern does the shaping. The armor stores the spell until your next daily preparations.</p>"
    "<ul>"
    f"<li>1st: {_sp('interposing earth', 1337)}</li>"
    f"<li>2nd: {_sp('warping pull', 2486)}</li>"
    f"<li>3rd: {_sp('defensive prescience', 2671)}</li>"
    f"<li>4th: {_sp('zephyr slip', 1327)}</li>"
    f"<li>5th: {_sp('shadow siphon', 274)} (greater and major only)</li>"
    f"<li>6th: {_sp('scintillating safeguard', 2023)} (greater and major only)</li>"
    f"<li>7th: {_sp('spell riposte', 2027)} (major only)</li>"
    f"<li>8th: {_sp('mimic spell', 2298)} (major only)</li>"
    "</ul>"
    f"<p><strong>Activate—Unleash Hexweave</strong> {_FREE} (concentrate); <strong>Frequency</strong> once per day; <strong>Trigger</strong> The trigger of the spell stored in the armor occurs; <strong>Effect</strong> The hexagonal links nearest the danger lift from the armor and lock into the shape of the stored spell, and its effect takes form from the pattern. The armor casts the stored spell as an arcane spell, heightened to the rank of the expended spell slot, using your spell attack modifier and spell DC. If the spell requires a counteract check, use your spell attack modifier as the counteract modifier. Once the spell resolves, the links settle back into place and the pattern goes dark.</p>"
    + _vt([('Hexweave Hauberk', 9, '1,250 gp', '<i>+1 resilient sunweave lattice armor</i>; spells of 1st to 4th rank.'),
           ('Hexweave Hauberk (Greater)', 14, '9,500 gp', '<i>+2 greater resilient mobile greater sunweave standard-grade djezet lattice armor</i>; adds the 5th- and 6th-rank spells.'),
           ('Hexweave Hauberk (Major)', 20, '185,000 gp', '<i>+3 major resilient mobile antimagic major sunweave greater fortification high-grade djezet lattice armor</i>; adds the 7th- and 8th-rank spells.')]))

I['Hexweave Hauberk'] = dict(r='041321', g='S', cat='Worn item', slot='Armour', plan=None, band='Homebrew item', ev='\n\n'.join(' '.join(q.split()) for q in """
Hexweave Hauberk is Cyrus's own lattice armour with one added ability. Each morning he spends a spell slot to store a
defensive reaction in it, and once that day the armour casts the spell as a free action when its trigger occurs.
Because the armour casts it, the spell costs neither his reaction, which stays free for Reactive Strike, nor a hand,
and he doesn't need it in his spellbook. The armour takes its runes in the normal way, so the ability comes without
giving up any part of his rune plan.

The list covers most of the threats he faces. Interposing Earth gives cover on a Reflex save against a damaging area,
his weakest defence, and Defensive Prescience protects Smudge when an enemy attacks it. Warping Pull and Zephyr Slip
move an ally or Cyrus himself out of danger. The greater version adds Shadow Siphon and Scintillating Safeguard, which
reduce a damaging spell or effect for several allies at once, and the major version adds Spell Riposte and Mimic
Spell, which turn an enemy's spell back on its caster or let Cyrus cast it himself. Each spell is heightened to the
slot spent, which also raises the counteract rank of the three that counteract.

The cost is one spell slot a day and a choice made before the day's threats are known, so on a day when the stored
spell's trigger never comes, the slot is spent for nothing.""".strip().split('\n\n')),
    custom={'name': 'Hexweave Hauberk', 'url': '#items', 'source': 'homebrew', 'level': 'Item 9+', 'action': None, 'action_text': '',
            'traits': [('Homebrew', '#items'), ('Rare', 'https://2e.aonprd.com/Traits.aspx?ID=683'), ('Invested', 'https://2e.aonprd.com/Traits.aspx?ID=637'), ('Magical', 'https://2e.aonprd.com/Traits.aspx?ID=644')],
            'fields': [('Usage', 'worn armor'), ('Bulk', '2')], 'traditions': [], 'book': 'Homebrew item', 'body': _HX_BODY, 'heightened': '', 'remaster': True, 'kind': 'item'})


# ───────── Ilyrra's Grimoire (homebrew grimoire, 3 December) ─────────
_IG_BODY = (
    "<p>This Netherese spellbook is bound in dark leather worn smooth at the edges, and every page is written in Ilyrra's fine, precise script. When a new spell is written into it, her writing appears alongside, correcting a mistake or suggesting a better formula.</p>"
    "<p>The grimoire has unlimited pages and no limit to the number of spells it can hold. You gain a +1 item bonus to checks to Learn a Spell when you transcribe the spell into the grimoire. If you use the grimoire during your daily preparations and are capable of preparing spells of the appropriate rank, you can prepare one additional 1st-rank spell.</p>"
    f"<p><strong>Activate—Unwind the Page</strong> {_FREE} (concentrate); <strong>Frequency</strong> once per day; <strong>Trigger</strong> You Cast a Spell prepared from the grimoire, and its spell attack roll misses, every creature that attempts a save against it critically succeeds, it is disrupted by a critical failure on your Spellstrike, or it is counteracted as you cast it; <strong>Effect</strong> The grimoire's pages turn back to the moment before the casting, and the spell is no longer expended.</p>"
    + _vt([("Ilyrra's Grimoire", 7, '350 gp', '<span class="muted">Base version</span>'),
           ("Ilyrra's Grimoire (Greater)", 11, '1,200 gp', 'The item bonus is +2, and the additional spell is 3rd rank.'),
           ("Ilyrra's Grimoire (Major)", 15, '5,500 gp', 'The item bonus is +2, and the additional spell is 5th rank.'),
           ("Ilyrra's Grimoire (True)", 19, '32,000 gp', 'The item bonus is +3, and the additional spell is 7th rank.')]))

I["Ilyrra's Grimoire"] = dict(r='200052', g='S', cat='Held item', slot='Grimoire', plan=None, band='Homebrew item', ev=' '.join("""
Ilyrra's Grimoire is an endless grimoire with one added ability, so it brings the extra prepared spell each day that
makes the endless grimoire one of Cyrus's core items, and it upgrades along the same path. Once a day, when a spell
prepared from it achieves nothing, because its attack misses, every creature critically succeeds at its save, a
critical failure on a Spellstrike disrupts it or it is counteracted as it is cast, the spell is no longer expended and can be cast again later. That protects the top-rank
spells he puts into his most important Spellstrikes, which are the ones a miss costs most. It works once a day, and it
turns his worst outcome into a lost turn rather than a lost slot.""".split()),
    custom={'name': "Ilyrra's Grimoire", 'url': '#items', 'source': 'homebrew', 'level': 'Item 7+', 'action': None, 'action_text': '',
            'traits': [('Homebrew', '#items'), ('Unique', 'https://2e.aonprd.com/Traits.aspx?Name=Unique'), ('Grimoire', 'https://2e.aonprd.com/Traits.aspx?Name=Grimoire'), ('Magical', 'https://2e.aonprd.com/Traits.aspx?ID=644')],
            'fields': [('Usage', 'held in 1 hand'), ('Bulk', 'L')], 'traditions': [], 'book': 'Homebrew item', 'body': _IG_BODY, 'heightened': '', 'remaster': True, 'kind': 'item'})


# ───────── Circlet of the Source (homebrew apex circlet, 4 December) ─────────
_ONE = '<span class="pf" title="One action" aria-label="One action">1</span>'
_TWO = '<span class="pf" title="Two actions" aria-label="Two actions">2</span>'
_CS_BODY = (
    "<p>A thin band of silver holds a sliver of pale crystal at the brow, cut from the mythallar of Sakkors. Of all Netheril's mythallars, only this one had a mind of its own, which called itself the Source. When it died over Ordulin in 1484 DR, it spent the last of its power against Shar's hold on the city, and a single shard survived the fall. A faint light still moves beneath its surface.</p>"
    "<p>While you wear the circlet, you gain a +3 item bonus to Society checks, and you gain the <a href=\"https://2e.aonprd.com/Feats.aspx?ID=5205\">Recognize Spell</a> and <a href=\"https://2e.aonprd.com/Feats.aspx?ID=5197\">Quick Recognition</a> skill feats. When you invest the circlet, you either increase your Intelligence modifier by 1 or increase it to +4, whichever would give you a higher value.</p>"
    f"<p><strong>Activate</strong> {_ONE} (concentrate); <strong>Frequency</strong> once per minute; <strong>Effect</strong> You focus on a creature you can see and attempt a check to Recall Knowledge about it, rolling twice and taking the higher result. If you roll a critical failure, you get a failure instead. Regardless of the result, you gain a +1 circumstance bonus to attack rolls against the creature and to your AC and saving throws against its attacks and effects for 1 minute, or +2 if you critically succeeded.</p>"
    f"<p><strong>Activate</strong> {_TWO} (concentrate); <strong>Frequency</strong> once per day; <strong>Effect</strong> You gain the effects of <a href=\"https://2e.aonprd.com/Spells.aspx?ID=1537\"><em>foresight</em></a>.</p>")

I['Circlet of the Source'] = dict(r='350465', g='S', cat='Worn item', slot='Invested, apex', plan=None, band='Homebrew item', ev='\n\n'.join(' '.join(q.split()) for q in """
The Circlet of the Source is Cyrus's apex item, and in contention for the strongest item he carries.

Its value lies in the type of bonus it gives. By level 17 his attack rolls, AC and saves already carry the best item
bonuses available, and status bonuses come from spells such as Heroism. A circumstance bonus adds to all of these, and
it is the hardest type to get. On an attack roll it normally costs an ally an action and a reaction to Aid. On AC it
costs him an action for Shield every round. On saves almost nothing provides one. The circlet gives all three against
one enemy for a minute, for a single action. It does so whether or not the check succeeds, so the +1 is certain against
the unique enemies whose checks are hardest.

That bonus is worth more to Cyrus than to most characters. A Spellstrike puts a Strike and a spell on one attack roll,
so each +1 turns a miss into a hit, or a hit into a critical hit, for both at once. On defence, the bonus to AC does
Shield's work against that enemy for the whole fight, which returns the action Shield would cost each round to
recharging Spellstrike or moving, and it extends to his saves against everything that enemy does.

The check is worth nearly as much as the bonus. A success can tell him the creature's weakest save, and a typical
creature's low save is about 6 below its high one, which is more than every bonus he can stack. With Expansive
Spellstrike he can aim a spell at that save in the same turn. Because a critical failure counts as a failure, any
unsuccessful check can only ever leave him with no information, rather than false information, which in turn
synergises with Kreighton's Cognitive Crossover. When a Recall Knowledge check uses one of that feat's two skills and
results in not gaining any information, he can reattempt it with the other as a reaction, for a second chance at both
the information and the +2. A critical success happens about two times in three against a common creature of his
level and about half the time against one two levels higher, but rarely against a unique enemy. His legendary Arcana,
master Society and Unified Theory already serve this check, and the circlet turns that investment into attack and
defence.

Foresight is a rank-9 spell, and he has one rank-9 slot at 17 and two from 18. The circlet casts it once a day without
using either, which otherwise takes a rank-9 wand, a level-19 item costing 40,000 gp. Its initiative bonus adds to
Incredible Initiative, it stops flanking from making him off-guard when he teleports in among enemies, and its reaction
gives him a defence in rounds when no enemy provokes a Reactive Strike.

Recognize Spell and Quick Recognition are two skill feats his plan has no room for, and the first is of little use
alone because it takes his reaction. Together, and with Unified Theory, they let him identify every common spell of
any tradition as it is cast, free, once a round. He therefore knows what he is saving against before deciding whether
to spend Foresight's reaction on it. The Intelligence increase brings his spell DC level with a full caster's at 17
and 18.""".strip().split('\n\n')),
    custom={'name': 'Circlet of the Source', 'url': '#items', 'source': 'homebrew', 'level': 'Item 17', 'action': None, 'action_text': '',
            'traits': [('Homebrew', '#items'), ('Unique', 'https://2e.aonprd.com/Traits.aspx?Name=Unique'), ('Apex', 'https://2e.aonprd.com/Traits.aspx?Name=Apex'), ('Invested', 'https://2e.aonprd.com/Traits.aspx?ID=637'), ('Magical', 'https://2e.aonprd.com/Traits.aspx?ID=644')],
            'fields': [('Built from', '<a href="https://2e.aonprd.com/Equipment.aspx?ID=2529">Sash of Books</a>'), ('Price', '16,000 gp'), ('Usage', 'worn circlet'), ('Bulk', '—')],
            'traditions': [], 'book': 'Homebrew item', 'body': _CS_BODY, 'heightened': '', 'remaster': True, 'kind': 'item'})



# ───────── Spellguard insignia pair (homebrew, 4 December; replaces the single Spellguard Insignia) ─────────
_REACT = '<span class="pf" title="Reaction" aria-label="Reaction">r</span>'
_SHIELD = '<a href="https://2e.aonprd.com/Spells.aspx?ID=1671"><em>shield</em></a>'

_hb('Spellguard Warding Insignia', '050220', 'S', 'Item 8+', ['Rare', 'Invested', 'Magical'],
    [('Built from', '<a href="https://2e.aonprd.com/Equipment.aspx?ID=2826">Spellguard Shield</a>'), ('Usage', 'worn'), ('Bulk', '—')],
    "<p>This silver badge shows the crescent moon of Silverymoon inside a ring of fine warding script. The Spellguard issues it to members trained to hold a ward while they fight.</p>"
    f"<p>You can cast {_SHIELD} as an arcane innate cantrip.</p>"
    f"<p><strong>Activate—Weave Bastion</strong> {_ONE} (concentrate); <strong>Frequency</strong> once per hour; <strong>Requirements</strong> You are able to cast <em>shield</em>; <strong>Effect</strong> You cast <em>shield</em>, and the insignia wards it for 1 minute. During that time, while <em>shield</em> is in effect, you gain a +2 circumstance bonus to saving throws against spells and other magical effects. The ward ends if you use Shield Block with the spell.</p>"
    f"<p><strong>Activate—Shatter the Ward</strong> {_REACT} (greater and major only); <strong>Trigger</strong> While the ward lasts, you roll a success on a saving throw against a spell or other magical effect; <strong>Effect</strong> You get a critical success instead. The ward and your <em>shield</em> spell end, and you can't cast <em>shield</em> again for 10 minutes.</p>"
    + _vt([('Spellguard Warding Insignia', 8, '475 gp', '<span class="muted">Base version</span>'),
           ('Spellguard Warding Insignia (Greater)', 13, '2,750 gp', 'While the ward lasts, you can cast <em>shield</em> as a free action at the start of each of your turns. The insignia gains Shatter the Ward.'),
           ('Spellguard Warding Insignia (Major)', 17, '13,500 gp', 'Weave Bastion can be used once per 10 minutes. A Shield Block that ends the ward has +10 Hardness against damage from a spell or other magical effect. Shatter the Ward can also be used when you critically fail, giving you a failure instead.')]),
    """
The Spellguard Warding Insignia gives Cyrus a circumstance bonus to his saves against magic. His armour supplies the
item bonus and spells such as Heroism supply the status bonus, so this is the one type that adds to both. Against a
caster of his level, or one two levels higher, the +2 lowers his chance of failing a save by 10 points and cuts the
damage he can expect from a spell by 10 to 15 per cent. On Will saves from level 9 and Fortitude saves from 15 the cut
is 20 to 27 per cent, because his class features turn each extra success into a critical success.

It asks far less than the other ways to get this bonus. A Spellguard Shield gives the same +2 but takes a hand, and
Spell Parry gives +1 for an action every round. The insignia takes one action at the start of the fight and leaves
both hands on Aspera. From the greater version the Shield renews itself each turn, which adds +1 to his AC for the
whole fight and returns the action Shield would have cost every round. The innate Shield also frees one of his five
cantrip preparations.

Shattering the ward gives it a second use. His Will and Fortitude successes already become critical successes, so the
reaction matters on Reflex saves, where a quarter to a half of his rolls are plain successes that it can turn into
critical successes, removing the spell's damage entirely. From level 18 a critical success also lets him take the
enemy's spell with Stolen Spell. The major version can instead turn a critical failure into a failure. Each of these
ends the ward, as does a Shield Block, so in every fight he chooses between one result now and the bonus for the
rounds that remain.

Until the major version it works in one fight an hour, which makes it the item for the fight against spellcasters.""")

_hb('Spellguard Safeguarding Insignia', '340030', 'S', 'Item 8+', ['Rare', 'Invested', 'Magical'],
    [('Built from', '<a href="https://2e.aonprd.com/Equipment.aspx?ID=5182">Backfire Mantle</a>'), ('Usage', 'worn'), ('Bulk', '—')],
    "<p>This silver badge shows the crescent moon of Silverymoon inside a ring of fine warding script. The Spellguard issues it to battle-mages who fight in the front rank, where their spells must fall among their own side.</p>"
    f"<p><strong>Activate—Part the Spell</strong> {_FREE}; <strong>Frequency</strong> once per 10 minutes; <strong>Trigger</strong> You Cast a Spell that has an area; <strong>Effect</strong> Choose yourself and one ally. Each of you treats the result of the first saving throw you attempt against that spell as one degree of success better.</p>"
    + _vt([('Spellguard Safeguarding Insignia', 8, '475 gp', '<span class="muted">Base version</span>'),
           ('Spellguard Safeguarding Insignia (Greater)', 13, '2,750 gp', 'You choose yourself and two allies, and the frequency is once per round.'),
           ('Spellguard Safeguarding Insignia (Major)', 17, '13,500 gp', 'You choose yourself and any number of allies, and the frequency is once per round. Each creature you choose also gains resistance to that spell\'s damage equal to twice the spell\'s rank.')]),
    """
The Spellguard Safeguarding Insignia changes where Cyrus can place an area spell. Through Expansive Spellstrike a
burst is centred beside his target, and with Aspera's reach any burst of 15 feet or more includes his own square,
along with the allies fighting next to him. Without the insignia he has to choose between catching more enemies and
sparing his own side.

Treating a save as one degree better is far stronger than a bonus. It cuts the damage he or an ally can expect from
his own spell by about 60 per cent, where the +2 of a Greater Backfire Mantle cuts it by 10 to 16 per cent and covers
only its wearer. Some damage still gets through, so catching an ally remains a decision, but the cost falls far
enough that the best placement against the enemies is usually the right one. Each extra enemy that placement takes in
adds a full set of the spell's damage to his turn. It applies to any save, so an area spell that imposes a condition
is made safer in the same way.

It costs him no action and no reaction. The base version covers one ally once a fight, and from the greater version
it applies to every area spell he casts. The major version adds resistance of twice the spell's rank, which removes
about half of the damage that still gets through.""")

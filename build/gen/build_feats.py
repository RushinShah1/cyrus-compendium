import html as H, re
import kit
from kit import ic, stars, grade, slug
from entries import entry
from feat_list import *
from feat_evals import F, CLASS_ROLES, SKILL_ROLES, DED_ROLES
from arch_evals import ARCH_ROLES, MULTI, OTHER, COMBINE


KIND = {'C':('fist','Class feat'),'S':('cap','Skill feat'),'G':('star','General feat'),'A':('ancestry','Ancestry feat'),'I':('upgrade','Skill increase'),'B':('crown','Attribute boosts'),'X':('swirl','Class feature'),'H':('heritage','Heritage'),'K':('background','Background')}
PLAN = [
 (1, [('H','Versatile Human → Fleet'),('K','Relentless Dedication → Canny Acumen, Warfare Lore'),('A',"Natural Ambition → Magus's Analysis"),('S','Additional Lore (Academia), from the campaign'),('X','Spellstrike, Arcane Cascade, Laughing Shadow, Dimensional Assault')]),
 (2, [('C','Force Fang'),('S','Additional Lore (Warfare)*')]),
 (3, [('G','Toughness'),('G','Prescient Planner, from the campaign'),('I','Athletics to expert'),('X','Rank 2 slots')]),
 (4, [('C','Expansive Spellstrike'),('C','Running Recharge, from the campaign'),('S',"Kreighton's Cognitive Crossover")]),
 (5, [('A','General Training → Incredible Initiative'),('I','Arcana to expert'),('I','Society to expert, from the campaign'),('B','Str, Con, Int, Wis'),('X','Weapon expertise, Reflex expertise, rank 3 slots')]),
 (6, [('C','Reactive Strike'),('S','Magical Shorthand')]),
 (7, [('G','Improvise Strategy'),('I','Athletics to master'),('X','Weapon specialization, studious spells (Gecko Grip, Blur)')]),
 (8, [('C','Fused Staff'),('S','Unmistakable Lore')]),
 (9, [('A','Multitalented → Witch Dedication'),('I','Arcana to master'),('X','Expert spellcasting, Perception expertise, Dimensional Assault reaches full Speed')]),
 (10,[('C','Dimensional Disappearance'),('S','Courtly Graces'),('B','Str, Con, Int, Wis')]),
 (11,[('G',"Axuma's Awakening (reflavoured)"),('I','Diplomacy to expert'),('X','Studious: Haste, Ghostly Weapon')]),
 (12,[('C','Sprinting Spellstrike'),('S','Titan Wrestler')]),
 (13,[('A','Advanced General Training → Prescient Consumable'),('I','Society to master'),('X','Weapon mastery, studious: Fly, Translocate')]),
 (14,[('C','Hasted Assault (optional: Spell Parry)'),('S','Quick Jump')]),
 (15,[('G','Canny Acumen (Reflex)'),('I','Arcana to legendary'),('B','Str, Con, Int, Wis'),('X','Greater weapon specialization')]),
 (16,[('C','Arcane Shroud (optional: Preternatural Parry)'),('S','Unified Theory')]),
 (17,[('A','Heroic Presence'),('I','Athletics to legendary'),('X','Master spellcasting, rank 9 slots')]),
 (18,[('C','Stolen Spell'),('S','Cloud Jump')]),
 (19,[('G','Sanguine Tenacity'),('I','Diplomacy to master'),('X','Double Spellstrike')]),
 (20,[('C','Supreme Spellstrike'),('S','Legendary Professional'),('B','Str, Wis, Dex, Cha')]),
]

_NRE = re.compile('|'.join(re.escape(n) for n in sorted(F, key=len, reverse=True)))
def link_names(txt):
    parts, last = [], 0
    for m in _NRE.finditer(txt):
        parts.append(H.escape(txt[last:m.start()]))
        parts.append(f'<a href="#" data-to="ft-{slug(m.group(0))}">{H.escape(m.group(0))}</a>')
        last = m.end()
    parts.append(H.escape(txt[last:]))
    return ''.join(parts)

def timeline():
    rows = []
    for lv, slots in PLAN:
        chips = ''.join(f'<span class="slot sk-{k}" title="{KIND[k][1]}">{ic(KIND[k][0])}<span class="k">{KIND[k][1]}</span> {link_names(t)}</span>' for k, t in slots)
        rows.append(f'<div class="lv">{lv}</div><div class="slots">{chips}</div>')
    return '<div class="tl">' + ''.join(rows) + '</div>'

def rate(r, roles):
    return '<div class="rate">' + ''.join(f'<div class="rc{" zero" if r[i]=="0" else ""}"><span class="rl">{ic(k,"ri")}{lab}</span>{stars(r[i])}</div>' for i,(k,lab) in enumerate(roles)) + '</div>'

def fcard(n, roles, kind='feat'):
    e = entry(n, kind)
    r, g, plan, ev = F[n]
    acc = f'<div class="acc"><div class="ag">{ic("crown")}<span>Pick for Cyrus</span>{grade(g)}</div><div class="bds"><span class="bd">{ic("clock")}{H.escape(plan)}</span></div></div>'
    lvl = e['level'] if e['level'].startswith('Feat') else f'Feat {e["level"]}'
    return kit.rules_card(e, 'ft-'+slug(n), kicker=lvl, evaluation=ev, ratings_html=rate(r, roles), access_html=acc, show_trad=False)

def feature_card(n, k, note):
    e = entry(n, k)
    if k == 'spell':
        kick = f'Focus {e["level"].replace("Spell ","")}' if e['level'].startswith('Spell') else f'Focus {e["level"]}'
    else:
        kick = 'Class feature' if k == 'feature' else 'Action'
    return kit.rules_card(e, 'ft-'+slug(n)+('-spell' if k=='spell' else ''), kicker=kick, evaluation=note, show_trad=(k=='spell'))

NOTES = {
 'Spellstrike': "Spellstrike is the centre of every turn Cyrus plays. For two actions he delivers a spell through Aspera's Strike, which means his spells use the weapon's 10-foot reach and his strongest single-target damage arrives on one attack roll. Save spells are the reliable choice: the target saves even if the Strike misses, and only a critical failure on the Strike wastes the spell. Attack-roll spells hit harder but rise and fall with the Strike, so they belong on turns when the target is off-guard. The cost is the multiple attack penalty, since Spellstrike counts as two attacks, and the need to recharge. Much of what he takes besides, from Magus's Analysis to Dimensional Assault, serves to make that recharge cheap.",
 'Arcane Cascade': "Arcane Cascade is the stance Cyrus should be in for almost every round of every fight. It adds force damage to each melee Strike, gives a little resistance to spell damage, and through Laughing Shadow adds Speed and the larger off-guard bonus. Entering it costs an action, so on the opening turn he may have to choose between it and moving into reach, although from level 7 a studious spell lets him enter it as a free action. If he casts a spell earlier in the turn, the extra damage can take that spell's damage type, which is a useful way around force resistance or onto a known weakness.",
 'Laughing Shadow': "Laughing Shadow is what makes Cyrus a mobile fighter and not merely one with a long weapon. The Speed bonus extends both his Strides and Dimensional Assault, and against an off-guard target his stance damage rises to 3, then 5 at level 7 and 7 at level 15. Aspera's Shadow Synthesis lets him use it with Aspera in both hands. It rewards turns that leave the target off-guard before the Spellstrike lands, whether by flanking with an ally, a Trip, Improvise Strategy, or striking while invisible after Dimensional Disappearance. Against a target that is never off-guard it adds little beyond the Speed, which is why so many of his choices are aimed at creating that condition.",
 'Conflux Spells': "Conflux spells are Cyrus's focus spells, and each one also recharges Spellstrike when cast with at least one action. His pool is one Focus Point from Dimensional Assault, two from level 2 with Force Fang, and three from 14 with Hasted Assault. With one or two fights in a day and rest between them, Refocus nearly always restores the pool before the next fight, so he can spend every point in each encounter instead of saving them.",
 'Studious Spells': "Studious spells are a short list of spells tied to Cyrus's training and hybrid study, and casting one lets him enter Arcane Cascade as a free action on the same turn. That makes the opening round much more efficient, because Blur from 7 and Haste from 11 give him their benefit and the stance for the price of the spell alone. Gecko Grip, Ghostly Weapon, Fly and Translocate are needed less often, but each solves a real problem, namely climbing, incorporeal enemies, flying enemies and getting out of trouble.",
 'Dimensional Assault': "Dimensional Assault is Cyrus's best single action. It teleports him, makes a Strike at whatever the multiple attack penalty is at that point, and recharges Spellstrike, all for one action and one Focus Point. With Aspera he has to land within reach of an enemy, which means he can land 10 feet away on a square that flanks with an ally and is outside the target's own reach. Teleporting does not trigger reactions that respond to movement, so it is also how he crosses a front line safely. From level 9 its range becomes his full Speed. Its main limit is the Focus Point, which Force Fang also wants.",
 'Force Fang': "Force Fang is a one-action conflux spell that deals force damage to a creature within reach with no attack roll, so it cannot miss, and it recharges Spellstrike. After a Spellstrike, when Magus's Analysis has already been used on that creature, it is the best third action available because the alternative Strike would be at −10. The damage is small compared to a Spellstrike, so its real value is the guaranteed recharge with a little damage attached. It has the manipulate trait, so cast it from 10 feet away rather than inside an enemy's reach.",
 'Hasted Assault': "Hasted Assault makes Cyrus quickened for a minute, with the extra action limited to Stride or Strike, and recharges Spellstrike when cast. Over a typical fight that is three or four extra actions, most of which become the Stride to a flanking square that lets him Spellstrike every turn. He does not gain the extra action on the turn he casts it, so it is best cast in the first round. It has the manipulate trait, so cast it before closing in rather than next to an enemy.",
}

def build():
    tl = timeline()
    feats_class = '\n'.join(fcard(n, CLASS_ROLES) for n in CLASS)
    feats_skill = '\n'.join(fcard(n, SKILL_ROLES) for n in SKILLGEN)
    feats_anc = '\n'.join(fcard(n, CLASS_ROLES if False else SKILL_ROLES) for n in ANCESTRY)
    feats_multi = '\n'.join(fcard(n, ARCH_ROLES) for n in MULTI)
    feats_other = '\n'.join(fcard(n, ARCH_ROLES) for n in OTHER)
    combine = '<div class="panel"><ul>' + ''.join(f'<li>{H.escape(t)}</li>' for t in COMBINE) + '</ul></div>'
    feats_feat = '\n'.join(feature_card(n, k, NOTES.get(n,'')) for n,k in FEATURES)
    nav = ''.join(f'<a href="#" data-to="{i}">{t}</a>' for i,t in [('f-plan','Level plan'),('f-decide','Decisions'),('f-features','Class features'),('f-class','Class feats'),('f-skill','Skill and general'),('f-anc','Ancestry'),('f-ded','Archetypes'),('f-attr','Attributes')])
    decide = f'''<div class="grid3">
<div class="panel"><h3>{ic('occult','t-occult')}Level 9</h3><p><a href="#" data-to="ft-witch-dedication">Witch</a> for occult casting and a familiar. <a href="#" data-to="ft-psychic-dedication">Psychic</a> if a combat psi cantrip matters more. Either lets Cyrus cast Synesthesia from the stave.</p></div></div>'''
    attr = '''<div class="tw"><table class="tbl stack"><thead><tr><th>Level</th><th>Boosts</th><th>Why</th></tr></thead><tbody>
<tr><td data-l="Level">1</td><td data-l="Boosts">Str +4, Int +3, Con +1, Dex +1</td><td data-l="Why">Strength for Aspera's attack, damage and Trip. Intelligence for spell DC, trained skills and languages.</td></tr>
<tr><td data-l="Level">5</td><td data-l="Boosts">Str (partial, toward +5), Con, Int to +4, Wis</td><td data-l="Why">Int +4 lifts spell DC and adds a trained skill and language.</td></tr>
<tr><td data-l="Level">10</td><td data-l="Boosts">Str to +5, Con, Int (partial), Wis</td><td data-l="Why">Strength first for Aspera's attack and damage. Wisdom for Will saves and Perception.</td></tr>
<tr><td data-l="Level">15</td><td data-l="Boosts">Int to +5, Con to +4, Str (partial), Wis</td><td data-l="Why">Int +5 arrives with master spellcasting at 17 in sight. Con +4 meets Sanguine Tenacity's prerequisite.</td></tr>
<tr><td data-l="Level">20</td><td data-l="Boosts">Str to +6, Wis to +4, Dex to +2, Cha to +1</td><td data-l="Why">Dex +2 fills Scale Mail's higher cap if he changes armour.</td></tr>
</tbody></table></div>'''
    page = f'''<div class="page doc" data-page="feats">
<header class="ph"><h1>Feat paths</h1>
<p class="lede">Human Laughing Shadow magus, levels 1 to 20. Class feats are set at every level. The campaign adds a skill feat at 1, a general feat at 3, a class feat at 4 and a skill increase at 5. Feat levels follow the magus in <em>Impossible Magic</em>. Ratings assume one or two fights a day with rests between them.</p></header>
<nav class="jumpbar scroll">{nav}</nav>
<h2 id="f-plan">Level plan</h2><p class="muted">Select a feat to open its details beside the plan. *If Warfare Lore is already trained from the background, the table's duplicate-training rule moves that training to another Lore (Engineering or Undead).</p>
{tl}
<h2 id="f-decide">Decisions still open</h2>{decide}
<h2 id="f-features">Class features and focus spells</h2><p class="muted">Rules Cyrus uses every turn.</p>{feats_feat}
<h2 id="f-class">Class feats</h2>{feats_class}
<h2 id="f-skill">Skill and general feats</h2>{feats_skill}
<h2 id="f-anc">Ancestry feats</h2>{feats_anc}
<h2 id="f-ded">Archetypes</h2><p class="muted">Multitalented grants one multiclass dedication at 9, taken without its attribute prerequisite. Any other archetype feat takes the place of a class feat, or comes from the free archetype variant. His allies include divine and primal casters but no occult caster.</p>
<h3 class="ah">How archetypes combine</h3>{combine}
<h3 class="ah">Multiclass dedications</h3>{feats_multi}
<h3 class="ah">Other archetypes</h3>{feats_other}
<h2 id="f-attr">Attributes</h2>{attr}
</div>'''
    open('/home/claude/site/pages/feats.html','w').write(page)
    print('ok', len(page))

if __name__ == '__main__':
    build()

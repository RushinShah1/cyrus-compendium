"""Relic sets page: theorycraft set relics for each member of the party, one tab per character."""
import html as H
from kit import ic, slug
from build_items import table, J, gift_card, custom_gift_card, rules_box

TABS = [('cyrus', 'Cyrus'), ('cassius', 'Cassius'), ('theldren', 'Theldren'), ('adrian', 'Adrian'), ('mira', 'Mira'), ('yara', 'Yara')]


def G(n):
    """Link to a gift card on the Aspera page."""
    return f'<a href="#" data-to="gift-{slug(n)}">{H.escape(n)}</a>'


def cyrus():
    pieces = table(['Piece', 'Item', 'Item level', 'Later versions'], [
        ['1', '<a href="#aspera">Aspera</a>', '3', 'Grows with the relic'],
        ['2', J("Smudge's Ink Bottle"), '4', 'Greater at 9'],
        ['3', J("Ilyrra's Grimoire"), '7', 'Greater at 11, major at 15, true at 19'],
        ['4', J('Hexweave Hauberk'), '9', 'Greater at 14, major at 20'],
        ['5', J('Spellguard Warding Insignia') + ' and ' + J('Spellguard Safeguarding Insignia'), '8', 'Greater at 13, major at 17'],
        ['6', J('Circlet of the Source'), '17', '—'],
    ], num=(0, 2))
    gifts = table(['Pieces', 'Minimum level', 'Tier', 'Aspect', 'Gift'], [
        ['1', '3', 'Minor', 'Mind', G('Repository of Knowledge')],
        ['2', '5', 'Minor', 'Time', G('Sands of the Hourglass')],
        ['3', '7', 'Minor', 'Intelligent', G('Intelligent Relic')],
        ['4', '9', 'Major', 'Time', G('Precognition')],
        ['5', '13', 'Major', 'Time', G('Temporal Pulse')],
        ['6', '17', 'Grand', 'Mind', G('Mental Bastion')],
    ], num=(0, 1))
    features = table(['Pieces', 'Collective feature'], [
        ['1', "<b>Shadow Synthesis.</b> Aspera benefits from Laughing Shadow's off-guard damage boost while held in both hands, as if its wielder had a hand free."],
        ['2', '<b>Second familiar ability.</b> Smudge gains one additional familiar or master ability each day.'],
        ['3', "<b>Ilyrra's aid.</b> While Ilyrra has a good impression of her bearer, she gains one action and one reaction each turn. She can use them only to Aid him on a Recall Knowledge check, with a skill she is trained in or a Lore she knows, or on an attack roll. To Aid an attack roll, she attempts an Arcana check against DC 15. After she Aids, she can't do so again for 1 hour."],
        ['4', '<b>Doubled sands.</b> Sands of the Hourglass targets two creatures.'],
        ['5', '<b>Quick Start.</b> When you roll initiative, you become quickened until the end of your first turn. You can use the extra action for any single action.'],
        ['6', "<b>Unrestricted Quickening.</b> You can use the extra action from the quickened condition for any action, or as part of any activity, regardless of the restrictions of the effect that made you quickened."],
    ], num=(0,))
    bastion = custom_gift_card('Mental Bastion', 'Grand gift, 17+, modified', 'Mind', ['Mental'], None,
        "<p>Your relic takes over some of your mental processes and enhances others. You gain telepathy; if you already have telepathy, you instead increase its range by 30 feet. Whenever you would become stupefied, reduce the value by 1. Once per turn, you can Recall Knowledge as a free action.</p>",
        "The published gift makes its bearer permanently quickened, with the extra action usable only to Recall Knowledge. This version gives the Recall Knowledge directly as a free action once a turn, so it does not overlap the set's own sources of the quickened condition.")
    ilyrra = ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in [
        ('Senses', 'Precise sight 30 feet and imprecise hearing 30 feet, from Aspera'),
        ('Communication', 'Telepathy with her bearer'),
        ('Languages', 'Loross, Netherese, Draconic, Elven'),
        ('Perception and Will', 'Trained, rising as her bearer\'s proficiency does'),
        ('Skills', 'Arcana, Occultism and Crafting, trained. Arcana rises to expert with the fourth gift, master with the fifth and legendary with the sixth.'),
        ('Attributes', 'Intelligence +3, Charisma +2, Wisdom +1. Intelligence rises by 1 with the fourth and fifth gifts, and Wisdom by 1 with the sixth.'),
        ('Manner', 'Haughty, ambitious, curious and inquisitive'),
    ])
    return f'''<h2>Panoply of the Broken Weave</h2>
<div class="prose"><p>Cyrus's set has three aspects: Time as its primary aspect, Mind as its secondary and Intelligent as its tertiary. It works as a single relic that begins with Aspera. This is a separate design from the plan for Aspera on the <a href="#aspera">Aspera page</a>, which is the relic as it stands in the game. The set does include Aspera's growth into a staff, as set out under the fused stave on that page, and Cyrus pays the cost of each stage himself.</p>
<p>Each piece must be worn or carried, and invested if it has the invested trait. The two Spellguard insignia count together as the fifth piece, and both must be invested for it to count.</p></div>
<h3>Pieces</h3>
{pieces}
<h3>Gifts</h3>
<p class="muted">A gift needs both the number of pieces and the minimum level.</p>
{gifts}
{gift_card('Intelligent Relic', 'Third minor gift, 7+', 'Intelligent')}
{bastion}
<h3>Collective features</h3>
<p class="muted">Each feature needs only the number of pieces, and they are cumulative.</p>
{features}
<h3>Ilyrra</h3>
<div class="prose"><p>Ilyrra was a high mage of Netheril and a chronomancer, who studied how memory could be stored and preserved in magical objects. She was at that work when Karsus cast his spell in −339 DR. In the moments before Mystryl's death the Weave surged and the effects of all magic doubled. The working that should have copied a portion of her memory instead split her soul in two. One half lodged in the double-ended polearm now called Aspera, and the other in the grimoire she was casting from.</p>
<p>She wakes when one bearer invests both, which is when the set's third gift arrives. She knows nothing of the fall of Netheril, of what her people became in the Plane of Shadow, or of the fall of Thultanthar. Her memory is incomplete and returns as the set grows, which is why her skills and attributes rise with each new gift.</p></div>
<div class="panel"><h3>{ic("mind")}Ilyrra as an intelligent relic</h3><dl class="st">{ilyrra}</dl></div>'''


def relics_page():
    tabs = ''.join(f'<button class="chip{" on" if i == 0 else ""}" type="button" data-tab="rs-{k}">{H.escape(n)}</button>' for i, (k, n) in enumerate(TABS))
    panes = f'<section class="tabpane" id="rs-cyrus">{cyrus()}</section>'
    panes += ''.join(f'<section class="tabpane" id="rs-{k}" hidden><h2>{H.escape(n)}</h2><p class="muted">This set has not been designed yet.</p></section>' for k, n in TABS[1:])
    page = f'''<div class="page doc" data-page="relics">
<header class="ph"><h1>Relic sets</h1>
<p class="lede">Theorycraft set relics, one for each member of the party. They are homebrew designs and are not part of the game or of the purchase plan.</p></header>
<div class="prose"><p>Every set here follows the same pattern. It has six pieces and three aspects. It grants six gifts: three minor, two major and one grand, with at least three from its primary aspect, up to two from its secondary aspect, and one minor gift from its tertiary aspect. It also grants six collective features, one for each number of pieces from one to six.</p></div>
{rules_box(1973, "Using a set relic")}
{rules_box(1974, "Advancing a set relic")}
<div class="tabset"><div class="tabs scroll" role="tablist">{tabs}</div>
{panes}</div>
</div>'''
    open('/home/claude/site/pages/relics.html', 'w').write(page)


if __name__ == '__main__':
    relics_page(); print('ok')

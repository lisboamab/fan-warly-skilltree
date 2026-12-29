"""Gera CREDITS.md, README.md e workshop/descricao.txt a partir de uma lista só. Uso: gerar_creditos.py <repo>"""
import re, sys
R = sys.argv[1]; K = 'https://kleiforums.com/forums/topic/'
src = open(R + '/brunos-warly-skilltree/scripts/warly_st/strings.lua', encoding='utf8').read()
SK = {}
for m in re.finditer(r'(warly_\w+) = \{ \{ "([^"]+)", "([^"]+)", "([^"]+)" \},\s*\{ "([^"]+)",\s*"([^"]+)",\s*"([^"]+)" \} \}', src.split('LOCKS = {')[0]): SK[m[1]] = m.groups()[1:]
assert len(SK) == 30, len(SK)
# tópico: (título, autor como apareceu nos trechos da busca ou None, link)
T = {
 'prop': ('A Skill Tree Proposal: Warly', 'Trevindo', K+'170561-a-skill-tree-proposal-warly/'),
 'lar': ('The main pillar of design of a Warly skilltree - A welcoming home', 'loopuleasa', K+'168275-the-main-pillar-of-design-of-a-warly-skilltree-a-welcoming-home/'),
 'ult': ('Ultimate Warly Skilltree - Hear me out, I have cooked', 'loopuleasa', K+'163145-ultimate-warly-skilltree-hear-me-out-i-have-cooked/'),
 'conc': ('Warly Skill Tree - Concept', 'Hyperpsychic', K+'167420-warly-skill-tree-concept/'),
 'robo': ('Warly Skill Tree Concept 2: Robot Envy Edition', 'DegenerateFurry', K+'172906-warly-skill-tree-concept-2-robot-envy-edition'),
 'mesa': ('Warly skill tree idea: Meal Tables', 'blacknight7890', K+'172736-warly-skill-tree-idea-meal-tables'),
 'ideia': ('Warly skill tree idea', 'JJ0264', K+'152855-warly-skill-tree-idea/'),
 'main': ("A Warly Main's Ideas For a Warly Skill Tree", None, K+'170057-a-warly-mains-ideas-for-a-warly-skill-tree/'),
 'prob': ('The many problems with Warly, and what his skill tree should improve', None, K+'164527-the-many-problems-with-warly-and-what-his-skill-tree-should-improve/'),
 'jantar': ('One Warly Skill Tree Idea: a Dining Table', None, K+'162770-one-warly-skill-tree-idea-a-dining-table/'),
 'bolsa': ("Warly's chef pouch needs to be better.", None, K+'167493-warlys-chef-pouch-needs-to-be-better/'),
 'melhor': ('(WARLY SKILL TREE) - He really needs a lot of improvements....', None, K+'168919-warly-skill-tree-he-really-needs-a-lot-of-improvements/'),
 'ideias': ("Warly's Skill Tree Ideas", None, K+'149891-warlys-skill-tree-ideas/'),
 'temp': ('Warly Skill Tree Ideas', None, K+'150993-warly-skill-tree-ideas/'),
}
# habilidade: (tópicos, precedente no jogo, o que foi criado para este mod: en, pt, zh)
D = {
 'warly_stove_1': ('lar', 'Winona: generator efficiency', ('faster cooking was suggested in a reply; the numbers are mine', 'cozinhar mais rápido foi sugerido em uma resposta; os números são meus', '回帖中提出加快烹饪；数值由本模组设定')),
 'warly_stove_2': ('lar', 'Winona: generator efficiency', ('second step of the same idea', 'segundo degrau da mesma ideia', '同一创意的第二级')),
 'warly_pouch_1': ('ideia melhor', 'Wendy: Picnic Casket', ('slot count is mine', 'a quantidade de espaços é minha', '格子数由本模组设定')),
 'warly_pouch_2': ('bolsa ideia', 'Wendy: Picnic Casket', ('slot count and preservation rate are mine', 'os espaços e a conservação são meus', '格子数和保鲜率由本模组设定')),
 'warly_packup': ('prop', 'Winona: Portability', ('keeping the food cooking inside is mine', 'manter a comida cozinhando dentro é ideia minha', '保留锅内烹饪进度为本模组原创')),
 'warly_lunchbox': ('', 'Wendy: Picnic Casket', ('original to this mod', 'criada para este mod', '本模组原创')),
 'warly_spice_yield': ('', 'Wendy: Extra Yield', ('original to this mod', 'criada para este mod', '本模组原创')),
 'warly_spice_time_1': ('', 'Wendy: Strong Brew', ('longer spice effects appear in several fan proposals; I could not trace a first author', 'efeitos mais longos aparecem em várias propostas; não achei o primeiro autor', '多个玩家提案都有延长香料效果；未能查到最初作者')),
 'warly_spice_time_2': ('', 'Wendy: Strong Brew', ('second step of the same idea', 'segundo degrau da mesma ideia', '同一创意的第二级')),
 'warly_spice_hambat': ('ideias', 'Walter: slingshot customization; Wormwood: Brightshade gear; Thulecite Club (item)', ('the bonus of each spice is mine; the tentacles are the ones from the Thulecite Club and Wormwood\'s Brightshade gear', 'o bônus de cada tempero é meu; os tentáculos são os do Bastão de tulecita e do equipamento de Sombraclara do Wormwood', '各香料的加成由本模组设定；触手来自铥矿棒和沃姆伍德的亮茄装备')),
 'warly_spice_double': ('ideias', 'Woodie: branch masteries', ('based on "Perfect Mix", limited here to two spices', 'baseada em "Perfect Mix", aqui limitada a dois temperos', '基于“Perfect Mix”，此处限制为两种香料')),
 'warly_palate_1': ('prob', 'Woodie: curse relief', ('the thread raises the problem; this solution is mine', 'o tópico levanta o problema; a solução é minha', '该主题提出问题；此方案为本模组原创')),
 'warly_palate_2': ('prob', 'Woodie: curse relief', ('the thread raises the problem; this solution is mine', 'o tópico levanta o problema; a solução é minha', '该主题提出问题；此方案为本模组原创')),
 'warly_extra_portion': ('conc', 'Wendy: Extra Yield', ('same 20% chance as the proposal', 'mesma chance de 20% da proposta', '与提案相同的20%几率')),
 'warly_favorites': ('ult', 'Wolfgang: Coach Wolfgang', ('the +15 sanity is mine', 'a sanidade +15 é minha', '+15理智由本模组设定')),
 'warly_maman': ('lar', 'Wigfrid: song masteries', ('a reply asked for a mother-themed skill; the recipe, the green bowl and the colors coming back come from Klei\'s short "Taste of Home"', 'uma resposta pediu uma habilidade ligada à mãe; a receita, a tigela verde e a volta das cores vêm do curta "Taste of Home", da Klei', '有回帖希望有与母亲相关的技能；食谱、绿碗和色彩回归来自Klei短片《Taste of Home》')),
 'warly_butcher_1': ('prob robo', 'Walter: Woby Forager', ('numbers are mine', 'os números são meus', '数值由本模组设定')),
 'warly_butcher_2': ('prob robo', 'Walter: Woby Forager', ('the thread uses the 25% goat horn as its example of bad luck', 'o tópico usa o chifre de 25% como exemplo de azar', '该主题以25%掉落的伏特羊角为例')),
 'warly_spice_new': ('prob', 'Wolfgang: +10% speed skill', ('the thread points out there are only 4 spices; the horn is mine', 'o tópico critica haver só 4 temperos; o chifre é ideia minha', '该主题指出香料只有4种；羊角为本模组选择')),
 'warly_milking': ('prop', 'Wigfrid: beefalo skills', ('the 3-day wait is mine', 'a espera de 3 dias é minha', '3天间隔由本模组设定')),
 'warly_abundance': ('prop', 'Wendy: Extra Yield', ('second step of the same idea', 'segundo degrau da mesma ideia', '同一创意的第二级')),
 'warly_creamery': ('prop', 'Winona: portable structures', ('the thread proposes a dairy branch; the station and dishes are mine', 'o tópico propõe um ramo de laticínios; a estação e os pratos são meus', '该主题提出乳制品分支；设备和料理为本模组原创')),
 'warly_butter': ('prop', 'Wormwood: Syrup of Ipecaca crafting', ('suggested while testing the mod', 'sugerida nos testes do mod', '来自模组测试时的建议')),
 'warly_cheese': ('prop mesa jantar', 'Wurt: Community Feeder', ('Brie and the shared Fondue are mine', 'o Brie e o Fondue dividido são meus', '布里奶酪和共享火锅为本模组原创')),
 'warly_home': ('', 'Walter: Woby Forager', ('coffee and the toucan come from the Shipwrecked DLC; the art was redrawn for this mod', 'o café e o tucano vêm da DLC Shipwrecked; a arte foi redesenhada para este mod', '咖啡和巨嘴鸟来自Shipwrecked DLC；美术为本模组重绘')),
 'warly_seeds': ('prop', 'Wormwood: Seed Sleuth', ('the proposal collects seeds in another way; the 30% return is mine', 'a proposta coleta sementes de outro jeito; a devolução de 30% é minha', '原提案以其他方式收集种子；30%返还为本模组原创')),
 'warly_lunar_1': ('main robo', 'Wigfrid: lunar song', ('based on "Lune Pie"', 'baseada na "Lune Pie"', '基于“Lune Pie”')),
 'warly_lunar_2': ('temp robo', 'Walter: Pure Brilliance Rounds; Wigfrid: affinity songs', ('the moonburst and the numbers are mine', 'o clarão lunar e os números são meus', '月光爆发和数值为本模组原创')),
 'warly_shadow_1': ('main robo', 'Walter: slowing ammo', ('based on "Icker Jelly"', 'baseada na "Icker Jelly"', '基于“Icker Jelly”')),
 'warly_shadow_2': ('temp main', 'Wigfrid: affinity songs; Bone Armor (item)', ('the shadow shell and the numbers are mine; the shell works like the Bone Armor', 'a casca de sombra e os números são meus; a casca funciona como a Armadura de Ossos', '暗影外壳和数值为本模组原创；外壳类似骨头盔甲')),
}
assert set(D) == set(SK)
quem = lambda a, l: a or ('author not confirmed, see the thread', 'autor não confirmado, veja o tópico', '作者未确认，见原帖')[l]
usos = {t: [s for s in D if t in D[s][0].split()] for t in T}; assert all(usos.values())
nome = lambda s: ' / '.join(dict.fromkeys(SK[s][:3]))

md = ['# Credits · Créditos · 鸣谢', '']
CAB = [
 ('English', "This is a fan project. Most ideas come from players who shared them on the Klei forums. Names were taken from search excerpts, because the forum blocks automated reading. Where I could not confirm an author, the thread is credited instead. If a credit is wrong or missing, open an issue and it will be fixed.\n\n**Don't Starve Together**, Warly and every other character belong to **Klei Entertainment**. This mod is not affiliated with Klei. Code and artwork in this mod are original; some in-world models reuse animations already in the game, and the coffee plant can use Klei\'s original Shipwrecked model. The mod icon is a frame from Klei\'s short *Taste of Home*; the toucan is DST\'s crow with a new beak.", ('Skill', 'Idea from', 'Similar skill in the game', 'Notes'), 'Original idea', 'Sources'),
 ('Português', "Este é um projeto de fã. A maior parte das ideias vem de jogadores que as publicaram no fórum da Klei. Os nomes foram tirados de trechos de busca, porque o fórum bloqueia leitura automática. Onde não consegui confirmar o autor, o crédito vai para o tópico. Se algum crédito estiver errado ou faltando, abra uma issue e eu corrijo.\n\n**Don't Starve Together**, Warly e todos os outros personagens pertencem à **Klei Entertainment**. Este mod não tem vínculo com a Klei. O código e a arte do mod são originais; alguns modelos no mundo reaproveitam animações que já estão no jogo, e o pé de café pode usar o modelo original de Shipwrecked, da Klei. O ícone do mod é um quadro do curta *Taste of Home*, da Klei; o tucano é o corvo do DST com um bico novo.", ('Habilidade', 'Ideia de', 'Habilidade parecida no jogo', 'Observação'), 'Ideia original', 'Fontes'),
 ('中文', "这是粉丝制作的项目。大部分创意来自玩家在Klei论坛上的分享。由于论坛禁止自动读取，作者名取自搜索摘要。无法确认作者时，改为注明原帖。如有错误或遗漏，请提交issue，我会更正。\n\n**《饥荒联机版》**、沃利及所有其他角色归 **Klei Entertainment** 所有。本模组与Klei无关。模组的代码和美术均为原创；部分世界模型使用游戏自带的动画，咖啡树可使用Klei的Shipwrecked原版模型。模组图标取自Klei短片《Taste of Home》；巨嘴鸟是换了新喙的DST乌鸦。", ('技能', '创意来源', '游戏中的类似技能', '备注'), '原创', '来源'),
]
for l, (idioma, intro, cab, orig, fontes) in enumerate(CAB):
    md += [f'## {idioma}', '', intro, '', f'### {fontes}', '']
    md += [f'- [{t}]({u}): **{quem(a, l)}**' for t, a, u in T.values()]
    md += ['', '| ' + ' | '.join(cab) + ' |', '|---|---|---|---|']
    for s, (ts, prec, nota) in D.items():
        md.append(f"| **{SK[s][l]}** | " + ('; '.join(f'[{T[t][1] or T[t][0]}]({T[t][2]})' for t in ts.split()) or orig) + f' | {prec} | {nota[l]} |')
    md.append('')
open(R + '/CREDITS.md', 'w', encoding='utf8').write('\n'.join(md)); open(R + '/brunos-warly-skilltree/CREDITS.md', 'w', encoding='utf8').write('\n'.join(md))

A = [
 ("A fan-made skill tree for Warly, with 30 skills in 4 branches plus lunar and shadow affinity.", ["[b]Travel:[/b] faster portable pot, bigger pouches, packing up your kitchen while it cooks, a Lunch Box", "[b]Spices:[/b] more spice per grind, longer effects, Horn Powder, seasoned Ham Bat, two spices on one dish", "[b]Table:[/b] softer food memory, better butchering, allies' favorite dishes, Maman's Bouillabaisse", "[b]Café au Lait:[/b] milking, a Portable Churn for yogurt, butter and Brie, and coffee brought by a toucan", "[b]Affinity:[/b] new lunar and shadow dishes, and planar spices"], "This is an early version (0.2). Please report bugs. If Klei releases an official Warly tree, this one turns itself off.", "Credits", "Most ideas here come from players on the Klei forums. Thank you! Each thread below is followed by the skills it inspired. Skills not listed were created for this mod or appear in many proposals without a clear first author. Is a credit wrong or missing? Leave a comment and I will fix it.", "Don't Starve Together and Warly belong to Klei Entertainment. This is not official content. Coffee plant art: Klei (Shipwrecked)."),
 ("Uma árvore de habilidades de fã para o Warly, com 30 habilidades em 4 ramos, mais a afinidade lunar e sombria.", ["[b]Viagem:[/b] panela portátil mais rápida, bolsas maiores, recolher a cozinha com a comida no fogo e uma Marmita", "[b]Temperos:[/b] mais tempero por moagem, efeitos mais longos, Pó de Chifre, Taco de presunto temperado e dois temperos no mesmo prato", "[b]Mesa:[/b] memória de pratos mais leve, mais carne, pratos favoritos dos aliados e a Bouillabaisse da Maman", "[b]Café com Leite:[/b] ordenha, Batedeira Portátil para iogurte, manteiga e Brie, e café trazido por um tucano", "[b]Afinidade:[/b] pratos lunares e sombrios, e temperos planares"], "Esta é uma versão inicial (0.2). Avise se achar erros. Se a Klei lançar uma árvore oficial do Warly, esta se desliga sozinha.", "Créditos", "A maior parte das ideias veio de jogadores no fórum da Klei. Obrigado! Cada tópico abaixo vem seguido das habilidades que inspirou. As que não aparecem na lista foram criadas para este mod ou estão em muitas propostas, sem um primeiro autor claro. Algum crédito está errado ou faltando? Comente e eu corrijo.", "Don't Starve Together e Warly pertencem à Klei Entertainment. Este não é um conteúdo oficial."),
 ("粉丝制作的沃利技能树：4个分支加月亮与暗影亲和，共30个技能。", ["[b]旅行：[/b]更快的便携烹饪锅、更大的厨师袋、烹饪中也能收起厨具、饭盒", "[b]香料：[/b]每次研磨得到更多香料、更长的效果、羊角粉、调味火腿棒、一道料理两种香料", "[b]餐桌：[/b]更宽松的食物记忆、更多肉、队友最爱的料理、妈妈的马赛鱼汤", "[b]牛奶咖啡：[/b]挤奶、制作酸奶黄油和奶酪的便携搅乳器、巨嘴鸟带来的咖啡", "[b]亲和：[/b]新的月亮与暗影料理，以及位面香料"], "这是早期版本（0.2），欢迎反馈问题。如果Klei推出官方沃利技能树，本技能树会自动关闭。", "鸣谢", "大部分创意来自Klei论坛的玩家，感谢你们！下面每个主题后面列出了它启发的技能。未列出的技能为本模组原创，或出现在许多提案中而没有明确的最初作者。如果署名有误或遗漏，请留言，我会更正。", "《饥荒联机版》及沃利归Klei Entertainment所有。本模组不是官方内容。"),
]
w = ["[h1]Bruno's Warly Skill Tree[/h1]", '[b]English · Português · 中文[/b]', '']
for (i, it, av, ct, cr, kl), (idioma, *_) in zip(A, CAB):
    w += [f'[h2]{idioma}[/h2]', i, '[list]'] + ['[*]' + x for x in it] + ['[/list]', av, '', f'[b]{ct}:[/b] {cr}', kl, '']
w += ['[h2]Credits · Créditos · 鸣谢[/h2]', '[list]']
curto = lambda s, l: SK[s][l]
for t, (tit, a, u) in T.items():
    w.append(f"[*][url={u}]{tit}[/url] — [b]{a or 'author unconfirmed / autor não confirmado / 作者未确认'}[/b]: " + ' | '.join(', '.join(curto(s, l) for s in usos[t]) for l in range(3)))
w += ['[/list]', "[b]Klei Entertainment[/b]: Don't Starve Together, Warly, Shipwrecked, \"Taste of Home\""]
txt = '\n'.join(w); open(R + '/workshop/descricao.txt', 'w', encoding='utf8').write(txt)
print('descricao:', len(txt), 'caracteres,', len(txt.encode()), 'bytes (limite 8000)')

rd = ["# Bruno's Warly Skill Tree", '', '![preview](workshop/preview.jpg)', '']
for l, ((i, it, av, ct, cr, kl), (idioma, *_)) in enumerate(zip(A, CAB)):
    rd += [f'## {idioma}', '', i, ''] + ['- ' + re.sub(r'\[/?b\]', '**', x) for x in it] + ['', av, '', f'**{ct}:** {cr.split(". ")[0] if l < 2 else cr.split("。")[0]}. [CREDITS.md](CREDITS.md)', '', kl, '']
open(R + '/README.md', 'w', encoding='utf8').write('\n'.join(rd))

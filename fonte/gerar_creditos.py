"""Gera CREDITS.md (raiz e pasta do mod). README.md e workshop/descricao.txt são editados à mão. Uso: gerar_creditos.py <repo>"""
import re, sys
R = sys.argv[1]; K = 'https://kleiforums.com/forums/topic/'
src = open(R + '/fan-warly-skilltree/scripts/warly_st/strings.lua', encoding='utf8').read()
SK = {}
for m in re.finditer(r'(warly_\w+) = \{ \{ "([^"]+)", "([^"]+)", "([^"]+)" \},\s*\{ "([^"]+)",\s*"([^"]+)",\s*"([^"]+)" \} \}', src.split('LOCKS = {')[0]): SK[m[1]] = m.groups()[1:]
assert len(SK) == 30, len(SK)
# tópico: (título, quem abriu o tópico, ou None, link)
T = {
 'prop': ('A Skill Tree Proposal: Warly', 'Trevindo', K+'170561-a-skill-tree-proposal-warly/'),
 'lar': ('The main pillar of design of a Warly skilltree - A welcoming home', 'loopuleasa', K+'168275-the-main-pillar-of-design-of-a-warly-skilltree-a-welcoming-home/'),
 'ult': ('Ultimate Warly Skilltree - Hear me out, I have cooked', 'loopuleasa', K+'163145-ultimate-warly-skilltree-hear-me-out-i-have-cooked/'),
 'conc': ('Warly Skill Tree - Concept', 'Hyperpsychic', K+'167420-warly-skill-tree-concept/'),
 'robo': ('Warly Skill Tree Concept 2: Robot Envy Edition', 'DegenerateFurry', K+'172906-warly-skill-tree-concept-2-robot-envy-edition'),
 'mesa': ('Warly skill tree idea: Meal Tables', 'blacknight7890', K+'172736-warly-skill-tree-idea-meal-tables'),
 'ideia': ('Warly skill tree idea', 'JJ0264', K+'152855-warly-skill-tree-idea/'),
 'main': ("A Warly Main's Ideas For a Warly Skill Tree", 'DegenerateFurry', K+'170057-a-warly-mains-ideas-for-a-warly-skill-tree/'),
 'prob': ('The many problems with Warly, and what his skill tree should improve', 'Guille6785', K+'164527-the-many-problems-with-warly-and-what-his-skill-tree-should-improve/'),
 'jantar': ('One Warly Skill Tree Idea: a Dining Table', 'blacknight7890', K+'162770-one-warly-skill-tree-idea-a-dining-table/'),
 'bolsa': ("Warly's chef pouch needs to be better.", 'Cuernito.', K+'167493-warlys-chef-pouch-needs-to-be-better/'),
 'melhor': ('(WARLY SKILL TREE) - He really needs a lot of improvements....', 'Lucas Rego', K+'168919-warly-skill-tree-he-really-needs-a-lot-of-improvements/'),
 'ideias': ("Warly's Skill Tree Ideas", 'PaleRaven', K+'149891-warlys-skill-tree-ideas/'),
 'temp': ('Warly Skill Tree Ideas', 'Skelewar', K+'150993-warly-skill-tree-ideas/'),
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
 ('English', "This is a fan project. Most ideas come from players who shared them on the Klei forums. Each name below is the player who started the linked thread. If a credit is wrong or missing, open an issue and it will be fixed.\n\n**Don't Starve Together**, Warly and every other character belong to **Klei Entertainment**. This mod is not affiliated with Klei. Code and artwork in this mod are original; some in-world models reuse animations already in the game, and the coffee plant can use Klei\'s original Shipwrecked model. The mod icon is a frame from Klei\'s short *Taste of Home*; the toucan is DST\'s crow with a new beak.", ('Skill', 'Idea from', 'Similar skill in the game', 'Notes'), 'Original idea', 'Sources'),
 ('Português', "Este é um projeto de fã. A maior parte das ideias vem de jogadores que as publicaram no fórum da Klei. Cada nome abaixo é de quem abriu o tópico do link. Se algum crédito estiver errado ou faltando, abra uma issue e eu corrijo.\n\n**Don't Starve Together**, Warly e todos os outros personagens pertencem à **Klei Entertainment**. Este mod não tem vínculo com a Klei. O código e a arte do mod são originais; alguns modelos no mundo reaproveitam animações que já estão no jogo, e o pé de café pode usar o modelo original de Shipwrecked, da Klei. O ícone do mod é um quadro do curta *Taste of Home*, da Klei; o tucano é o corvo do DST com um bico novo.", ('Habilidade', 'Ideia de', 'Habilidade parecida no jogo', 'Observação'), 'Ideia original', 'Fontes'),
 ('中文', "这是粉丝制作的项目。大部分创意来自玩家在Klei论坛上的分享。下列名字均为所链接主题的发帖人。如有错误或遗漏，请提交issue，我会更正。\n\n**《饥荒联机版》**、沃利及所有其他角色归 **Klei Entertainment** 所有。本模组与Klei无关。模组的代码和美术均为原创；部分世界模型使用游戏自带的动画，咖啡树可使用Klei的Shipwrecked原版模型。模组图标取自Klei短片《Taste of Home》；巨嘴鸟是换了新喙的DST乌鸦。", ('技能', '创意来源', '游戏中的类似技能', '备注'), '原创', '来源'),
]
for l, (idioma, intro, cab, orig, fontes) in enumerate(CAB):
    md += [f'## {idioma}', '', intro, '', f'### {fontes}', '']
    md += [f'- [{t}]({u}): **{quem(a, l)}**' for t, a, u in T.values()]
    md += ['', '| ' + ' | '.join(cab) + ' |', '|---|---|---|---|']
    for s, (ts, prec, nota) in D.items():
        md.append(f"| **{SK[s][l]}** | " + ('; '.join(f'[{T[t][1] or T[t][0]}]({T[t][2]})' for t in ts.split()) or orig) + f' | {prec} | {nota[l]} |')
    md.append('')
open(R + '/CREDITS.md', 'w', encoding='utf8').write('\n'.join(md)); open(R + '/fan-warly-skilltree/CREDITS.md', 'w', encoding='utf8').write('\n'.join(md))

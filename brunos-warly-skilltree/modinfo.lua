-- "locale" só existe dentro do jogo. No Mod Uploader vale o inglês.
local zh = locale == "zh" or locale == "zhr" or locale == "zht" or locale == "ch"
local pt = locale == "pt" or locale == "br"

name = "Bruno's Warly Skill Tree"
version = "0.2.0"
author = "lisboamab"

-- Autores e links completos: CREDITS.md.
local nomes = "Trevindo, loopuleasa, Hyperpsychic, DegenerateFurry, blacknight7890, JJ0264"
local topicos = "kleiforums.com/forums/topic/ 149891, 150993, 152855, 162770, 163145, 164527, 167420, 167493, 168275, 168919, 170057, 170561, 172736, 172906"

if zh then
    description = "由粉丝制作的沃利技能树：30个技能。非Klei官方内容。\n\n鸣谢：创意来自Klei论坛的玩家："..nomes.."，以及以下主题的作者。\n"..topicos.."\n\n完整的逐项来源见CREDITS.md。《饥荒联机版》及沃利归Klei Entertainment所有。"
elseif pt then
    description = "Uma árvore de habilidades de fã para o Warly, com 30 habilidades. Não é conteúdo oficial da Klei.\n\nCRÉDITOS: as ideias vieram de jogadores no fórum da Klei: "..nomes.." e os autores destes tópicos:\n"..topicos.."\n\nA origem de cada habilidade está em CREDITS.md. Don't Starve Together e Warly pertencem à Klei Entertainment."
else
    description = "A fan-made skill tree for Warly, with 30 skills. Not official Klei content.\n\nCREDITS: the ideas came from players on the Klei forums: "..nomes..", and the authors of these threads:\n"..topicos.."\n\nCREDITS.md lists the source of every skill. Don't Starve Together and Warly belong to Klei Entertainment."
end

forumthread = ""
api_version = 10

dst_compatible = true
dont_starve_compatible = false
reign_of_giants_compatible = false
shipwrecked_compatible = false

client_only_mod = false
all_clients_require_mod = true

icon_atlas = "modicon.xml"
icon = "modicon.tex"

server_filter_tags = { "warly", "skill tree" }

configuration_options =
{
    {
        name = "language", label = zh and "语言" or pt and "Idioma" or "Language", default = "auto",
        options =
        {
            { description = "Auto", data = "auto" },
            { description = "English", data = "en" },
            { description = "Português", data = "pt" },
            { description = "中文", data = "zh" },
        },
    },
}

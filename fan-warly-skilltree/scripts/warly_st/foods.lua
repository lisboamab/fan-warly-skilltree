-- Pratos e temperos novos. A lista "todos" vira prefabs em prefabs/warly_st_foods.lua.
local U = require("warly_st/util")
local TXT = require("warly_st/strings")
local spicedfoods = require("spicedfoods")
local base, chef = require("preparedfoods"), require("preparedfoods_warly")

local F = { todos = {}, pratos = {}, novos_temperos = {} }

-- cor do enfeite: os temperos novos usam o desenho do sal, com outra cor
F.TEMPEROS = {
    warly_spice_horn       = { buff = "buff_warly_horn" },
    warly_spice_brilliance = { buff = "buff_warly_brilliance" },
    warly_spice_horror     = { buff = "buff_warly_horror" },
}
-- efeito de cada tempero, inclusive os do jogo (usado por Pitada Dupla e Sabor que Fica)
F.BUFFS = {
    spice_garlic = "buff_playerabsorption", spice_sugar = "buff_workeffectiveness", spice_chili = "buff_attack",
    spice_salt = false,
    warly_spice_horn = "buff_warly_horn", warly_spice_brilliance = "buff_warly_brilliance", warly_spice_horror = "buff_warly_horror",
}
F.ORDEM = { "spice_garlic", "spice_sugar", "spice_chili", "spice_salt", "warly_spice_horn", "warly_spice_brilliance", "warly_spice_horror" }
F.INDICE = {}
for i, v in ipairs(F.ORDEM) do F.INDICE[v] = i end

local function tem(names, a) return (names[a] or 0) + (names[a.."_cooked"] or 0) > 0 end

F.pratos.warly_bouillabaisse = {
    test = function(_, names, tags) return U.ChefHas("warly_maman") and (tags.fish or 0) >= 2 and tem(names, "tomato") and tem(names, "garlic") and not tags.inedible end,
    priority = 35, foodtype = FOODTYPE.MEAT, health = 20, hunger = 75, sanity = 5, cooktime = 2, perishtime = TUNING.PERISH_FASTISH,
    molde = chef.moqueca, cor = { 1, 1, 1 }, build = "warly_maman_food", simbolo = "warly_bouillabaisse",
    oneatenfn = function(_, eater)
        local c = eater.components.warly_cooldowns
        if c == nil then return end
        if c:Has("maman") then U.Lembrar(eater, false) return end
        U.Lembrar(eater, true)
        c:Start("maman", TUNING.TOTAL_DAY_TIME * 3)
        if eater.components.sanity ~= nil then eater.components.sanity:DoDelta(45) end
        -- no quadro seguinte, porque o jogo ainda vai anotar este prato na memória
        if eater.components.foodmemory ~= nil then
            eater:DoTaskInTime(0, function(e)
                local m = e.components.foodmemory
                for _, v in pairs(m.foods) do v.task:Cancel() end
                m.foods = {}
            end)
        end
    end,
}
F.pratos.warly_lunepie = {
    test = function(_, names) return U.ChefHas("warly_lunar_1") and tem(names, "plantmeat") and names.moon_tree_blossom and names.rock_avocado_fruit_ripe end,
    priority = 40, foodtype = FOODTYPE.VEGGIE, health = 20, hunger = 37.5, sanity = 15, cooktime = 2, perishtime = TUNING.PERISH_MED,
    molde = base.dragonpie, cor = { 1, 1, 1 }, build = "warly_cafe", simbolo = "warly_lunepie", prefabs = { "buff_warly_lunepie" },
    oneatenfn = function(_, eater) eater:AddDebuff("buff_warly_lunepie", "buff_warly_lunepie") end,
}
F.pratos.warly_ickerjelly = {
    test = function(_, names, tags) return U.ChefHas("warly_shadow_1") and names.nightmarefuel and (tags.fruit or 0) > 0 and (tags.sweetener or 0) > 0 and not tags.meat end,
    priority = 40, foodtype = FOODTYPE.GOODIES, health = 3, hunger = 37.5, sanity = -10, cooktime = 2, perishtime = TUNING.PERISH_MED,
    molde = chef.voltgoatjelly, cor = { 1, 1, 1 }, build = "warly_cafe", simbolo = "warly_ickerjelly", prefabs = { "buff_warly_ickerjelly" },
    oneatenfn = function(_, eater) eater:AddDebuff("buff_warly_ickerjelly", "buff_warly_ickerjelly") end,
}
--------------------------------------------------------------------------
-- Café com Leite

local function leite(names) return (names.goatmilk or 0) + (names.milkywhites or 0) end
local function graos(names) return names.warly_coffee_beans or 0 end
local function curar(q, vida, fome, sanidade)
    local c = q.components
    if c.health ~= nil then c.health:DoDelta(vida, nil, "warly_fondue") end
    if c.hunger ~= nil then c.hunger:DoDelta(fome) end
    if c.sanity ~= nil then c.sanity:DoDelta(sanidade) end
end
-- só um café por vez: o novo toma o lugar do outro
local function cafeina(qual, outro)
    return function(_, eater)
        if eater:HasDebuff(outro) then eater:RemoveDebuff(outro) end
        eater:AddDebuff(qual, qual)
    end
end
F.pratos.warly_yogurt = {
    maquina = "warly_creamery", test = function(_, names, tags) return leite(names) >= 2 and (tags.fruit or 0) > 0 end,
    priority = 10, foodtype = FOODTYPE.GOODIES, health = 40, hunger = 25, sanity = 15, cooktime = 1, perishtime = TUNING.PERISH_MED,
}
F.pratos.warly_dulce = {
    maquina = "warly_creamery", test = function(_, names, tags) return leite(names) >= 2 and (tags.sweetener or 0) > 0 end,
    priority = 20, foodtype = FOODTYPE.GOODIES, health = 3, hunger = 25, sanity = 50, cooktime = 2, perishtime = TUNING.PERISH_SUPERSLOW,
}
F.pratos.warly_brie = {
    maquina = "warly_creamery",
    test = function(_, names) return U.ChefHas("warly_cheese") and leite(names) >= 2 and (tem(names, "red_cap") or tem(names, "green_cap") or tem(names, "blue_cap")) end,
    priority = 30, foodtype = FOODTYPE.GOODIES, health = 20, hunger = 62.5, sanity = 15, cooktime = 6, perishtime = TUNING.PERISH_SUPERSLOW,
    conserva = true, -- queijo bom não perde valor com o tempo
}
F.pratos.warly_fondue = {
    test = function(_, names, tags) return U.ChefHas("warly_cheese") and names.warly_brie and (tags.veggie or 0) >= 1 and not tags.inedible end,
    priority = 45, foodtype = FOODTYPE.GOODIES, health = 20, hunger = 75, sanity = 15, cooktime = 1, perishtime = TUNING.PERISH_FASTISH,
    oneatenfn = function(_, eater) -- fondue é para dividir: quem está em volta recebe metade
        for _, p in ipairs(AllPlayers) do
            if p ~= eater and p:IsValid() and not p:HasTag("playerghost") and p:IsNear(eater, 8) and not (p.components.health ~= nil and p.components.health:IsDead()) then
                curar(p, 10, 37.5, 7.5)
            end
        end
    end,
}
F.pratos.warly_coffee = {
    maquina = "warly_brewer", test = function(_, names, tags) return graos(names) == 3 or (graos(names) == 2 and (tags.sweetener or 0) > 0) end,
    priority = 10, foodtype = FOODTYPE.GOODIES, health = 3, hunger = 9.375, sanity = -5, cooktime = .5, perishtime = TUNING.PERISH_MED,
    prefabs = { "buff_warly_coffee" }, oneatenfn = cafeina("buff_warly_coffee", "buff_warly_cafeaulait"),
}
F.pratos.warly_cafeaulait = {
    maquina = "warly_brewer", test = function(_, names) return graos(names) == 2 and leite(names) == 1 end,
    priority = 20, foodtype = FOODTYPE.GOODIES, health = 8, hunger = 18.75, sanity = 15, cooktime = .5, perishtime = TUNING.PERISH_FASTISH,
    prefabs = { "buff_warly_cafeaulait" }, oneatenfn = cafeina("buff_warly_cafeaulait", "buff_warly_coffee"),
}
for _, k in ipairs({ "warly_yogurt", "warly_dulce", "warly_brie", "warly_fondue", "warly_coffee", "warly_cafeaulait" }) do
    local d = F.pratos[k]
    d.molde, d.cor, d.build, d.simbolo = chef.moqueca, { 1, 1, 1 }, "warly_cafe", k
end

for nome, d in pairs(F.pratos) do
    d.name, d.weight = nome, 1
    d.overridebuild = d.build or d.molde.overridebuild or "cook_pot_food"
    d.overridesymbolname = d.simbolo or d.molde.overridesymbolname or d.molde.name
    d.potlevel, d.floater, d.tags = d.molde.potlevel, d.molde.floater, { "masterfood" }
    d.oneat_desc = TXT.FOODFX[nome] ~= nil and U.T(TXT.FOODFX[nome]) or nil
    d.molde, d.build, d.simbolo = nil, nil, nil
end

function F.Gerar(AddCookerRecipe)
    local originais = {}
    for _, lista in ipairs({ base, chef }) do for k, v in pairs(lista) do originais[k] = v end end
    for k, v in pairs(F.pratos) do
        AddCookerRecipe(v.maquina or "portablecookpot", v)
        table.insert(F.todos, v)
    end
    AddCookerRecipe("warly_creamery", {
        name = "butter", test = function(_, names) return U.ChefHas("warly_butter") and leite(names) == 3 end, priority = 5, weight = 1, cooktime = 1,
        perishtime = TUNING.PERISH_SUPERSLOW, overridebuild = "butter", overridesymbolname = "butter01", no_cookbook = true,
    })
    for _, m in ipairs({ "warly_creamery", "warly_brewer" }) do
        local g = shallowcopy(base.wetgoop)
        g.no_cookbook, g.official = true, nil
        AddCookerRecipe(m, g)
    end
    -- os 4 temperos do jogo nos pratos novos
    local antes = {}
    for k in pairs(spicedfoods) do antes[k] = true end
    GenerateSpicedFoods(F.pratos)
    for k, v in pairs(spicedfoods) do
        if not antes[k] then
            v.official = nil
            AddCookerRecipe("portablespicer", v)
            table.insert(F.todos, v)
        end
    end
    -- os 3 temperos novos em todos os pratos
    for k, v in pairs(F.pratos) do originais[k] = v end
    for nome, d in pairs(originais) do
        for tempero, t in pairs(F.TEMPEROS) do
            local n = shallowcopy(d)
            if nome == "wetgoop" then
                n.test, n.priority = function(_, names) return names[tempero] end, -10
            else
                n.test, n.priority = function(_, names) return names[nome] and names[tempero] end, 100
            end
            n.name, n.basename, n.spice = nome.."_"..tempero, nome, string.upper(tempero)
            n.weight, n.cooktime, n.stacksize, n.official = 1, .12, nil, nil
            n.floater = { "med", nil, { .85, .7, .85 } }
            n.cookbook_category, n.card_def = nil, nil
            n.prefabs = ArrayUnion(d.prefabs or {}, { t.buff })
            local antigo = d.oneatenfn
            n.oneatenfn = function(inst, eater)
                eater:AddDebuff(t.buff, t.buff)
                if antigo ~= nil then antigo(inst, eater) end
            end
            spicedfoods[n.name] = n -- a memória e os pratos favoritos usam esta tabela
            AddCookerRecipe("portablespicer", n)
            table.insert(F.todos, n)
        end
    end
end

return F

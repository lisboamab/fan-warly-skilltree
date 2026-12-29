-- Bruno's Warly Skill Tree. Origem de cada ideia: CREDITS.md.

local _G = GLOBAL
local require, STRINGS, TUNING, ACTIONS = _G.require, _G.STRINGS, _G.TUNING, _G.ACTIONS
local TheNet = _G.TheNet

local U = require("warly_st/util")
local TXT = require("warly_st/strings")
local T, Has = U.T, U.Has

--------------------------------------------------------------------------
-- Idioma

local tradutor = _G.rawget(_G, "LanguageTranslator")
local idioma = GetModConfigData("language")
if idioma == nil or idioma == "auto" then idioma = tradutor ~= nil and tradutor.defaultlang or "en" end
U.lang = (idioma == "pt" or idioma == "br") and 2 or (idioma == "zh" or idioma == "zht" or idioma == "zhr") and 3 or 1

for k, v in pairs(TXT.PANELS) do STRINGS.SKILLTREE.PANELS[k] = T(v) end
for k, v in pairs(TXT.ITEMS) do
    local K = string.upper(k)
    STRINGS.NAMES[K] = T(v[1])
    if v[2] ~= nil then STRINGS.RECIPE_DESC[K] = T(v[2]) end
    STRINGS.CHARACTERS.GENERIC.DESCRIBE[K] = T(v[3])
    if v[4] ~= nil then STRINGS.NAMES[K.."_FOOD"] = T(v[4]) end
end
STRINGS.CHARACTERS.GENERIC.ACTIONFAIL.WARLY_MILK = { WARLY_MILKED = T(TXT.MILKED) }

--------------------------------------------------------------------------
-- Arte

PrefabFiles = { "warly_st_buffs", "warly_st_foods", "warly_st_items", "warly_st_cafe" }
Assets = {}
for _, v in ipairs({ "warly_st_icons", "warly_st_background", "warly_st_items" }) do
    table.insert(Assets, Asset("ATLAS", "images/"..v..".xml"))
    table.insert(Assets, Asset("IMAGE", "images/"..v..".tex"))
end
local ITENS = "images/warly_st_items.xml"
for k in pairs(TXT.ITEMS) do RegisterInventoryItemAtlas(ITENS, k..".tex") end
for k in pairs(TXT.SKILLS) do RegisterSkilltreeIconsAtlas("images/warly_st_icons.xml", k..".tex") end

--------------------------------------------------------------------------
-- Árvore

local defs = require("prefabs/skilltree_defs")
local oficial = _G.rawget(defs.SKILLTREE_DEFS, "warly") ~= nil
if oficial then
    print("[Warly Skill Tree] O jogo ja tem uma arvore oficial do Warly. A deste mod fica desligada.")
else
    RegisterSkilltreeBGForCharacter("images/warly_st_background.xml", "warly")
    local skills, ordem = require("warly_st/tree")(defs.FN)
    defs.CreateSkillTreeFor("warly", skills)
    defs.SKILLTREE_ORDERS.warly = ordem

    -- No menu principal o mod não está carregado, e o jogo apaga as escolhas de árvores que não conhece.
    -- Por isso o mod guarda uma cópia e a devolve ao entrar no mundo.
    local ARQ = "brunos_warly_skilltree"
    local Dados = require("skilltreedata")
    local salvar, carregar = Dados.Save, Dados.Load
    function Dados:Save(...)
        local r = salvar(self, ...)
        if not TheNet:IsDedicated() and self == _G.rawget(_G, "TheSkillTree") then
            local a = self.activatedskills_backup or self.activatedskills
            local lista = {}
            for k in pairs(a ~= nil and a.warly or {}) do table.insert(lista, k) end
            _G.TheSim:SetPersistentString(ARQ, _G.json.encode(lista), false)
        end
        return r
    end
    function Dados:Load(...)
        local r = carregar(self, ...)
        if not TheNet:IsDedicated() and self.activatedskills ~= nil and self.activatedskills.warly == nil then
            _G.TheSim:GetPersistentString(ARQ, function(ok, txt)
                local lido, lista = _G.pcall(function() return ok and txt ~= nil and txt ~= "" and _G.json.decode(txt) or nil end)
                if not lido or _G.type(lista) ~= "table" or _G.next(lista) == nil then return end
                local s = {}
                for _, k in pairs(lista) do s[k] = true end
                if self:ValidateCharacterData("warly", s, self.skillxp.warly or 0) then self.activatedskills.warly = s end
            end)
        end
        return r
    end
end

--------------------------------------------------------------------------
-- Pratos, temperos e receitas

local F = require("warly_st/foods")
AddIngredientValues({ "moon_tree_blossom" }, { decoration = 1 })
AddIngredientValues({ "warly_coffee_beans" }, { fruit = .5 })
AddIngredientValues({ "warly_brie" }, { dairy = 1 })
F.Gerar(AddCookerRecipe)

local containers = require("containers")
local V = _G.Vector3
local function prato(_, item) return item:HasTag("preparedfood") end
local function bolsa(ui, linhas, topo, y)
    local p = { widget = { slotpos = {}, animbank = ui, animbuild = ui, pos = V(-5, y, 0) }, issidewidget = true, type = "pack", openlimit = 1 }
    for i = 0, linhas - 1 do
        table.insert(p.widget.slotpos, V(-162, -75 * i + topo, 0))
        table.insert(p.widget.slotpos, V(-87, -75 * i + topo, 0))
    end
    return p
end
containers.params.warly_pouch_large = bolsa("ui_backpack_2x4", 4, 114, -80)
containers.params.warly_pouch_chilled = bolsa("ui_krampusbag_2x5", 5, 112, -85)
containers.params.warly_lunchbox = {
    widget = { slotpos = { V(-37.5, 36, 0), V(37.5, 36, 0), V(-37.5, -36, 0), V(37.5, -36, 0) }, animbank = "ui_bundle_2x2", animbuild = "ui_bundle_2x2", pos = V(0, 200, 0), side_align_tip = 120 },
    type = "chest", itemtestfn = prato,
}
-- Batedeira e cafeteira: 3 espaços e o botão da panela
for nome, texto in pairs({ warly_creamery = TXT.ACTIONS.CHURN, warly_brewer = TXT.ACTIONS.BREW }) do
    local b = containers.params.portablecookpot.widget.buttoninfo
    containers.params[nome] = {
        widget = { slotpos = { V(0, 72, 0), V(0, 0, 0), V(0, -72, 0) }, animbank = "quagmire_ui_pot_1x3", animbuild = "quagmire_ui_pot_1x3", pos = V(200, 0, 0), side_align_tip = 100,
            buttoninfo = { text = T(texto), position = V(0, -135, 0), fn = b.fn, validfn = b.validfn } },
        acceptsstacks = false, type = "cooker", itemtestfn = containers.params.portablecookpot.itemtestfn,
    }
end
-- A Mesa de Jantar saiu da árvore, mas continua aqui para quem souber procurar: c_spawn("warly_dining_table")
containers.params.warly_dining_table = {
    widget = { slotpos = { V(0, 72, 0), V(0, 0, 0), V(0, -72, 0) }, animbank = "quagmire_ui_pot_1x3", animbuild = "quagmire_ui_pot_1x3", pos = V(200, 0, 0), side_align_tip = 100 },
    type = "chest", itemtestfn = prato,
}

local TECH = _G.TECH
local function receita(nome, ing, tec, cfg)
    cfg.atlas, cfg.image = ITENS, (cfg.product or nome)..".tex"
    return AddRecipe2(nome, ing, tec, cfg, { "CHARACTER" })
end
receita("warly_pouch_large", { Ingredient("spicepack", 1), Ingredient("pigskin", 2), Ingredient("silk", 4) }, TECH.NONE, { builder_skill = "warly_pouch_1" })
receita("warly_pouch_chilled", { Ingredient("warly_pouch_large", 1, ITENS), Ingredient("gears", 1), Ingredient("bluegem", 1) }, TECH.NONE, { builder_skill = "warly_pouch_2" })
receita("warly_lunchbox", { Ingredient("boards", 1), Ingredient("goldnugget", 2), Ingredient("rope", 1) }, TECH.NONE, { builder_skill = "warly_lunchbox" })
receita("warly_creamery_item", { Ingredient("boards", 2), Ingredient("rope", 1), Ingredient("goldnugget", 2) }, TECH.NONE, { builder_skill = "warly_creamery" })
receita("warly_brewer_item", { Ingredient("goldnugget", 3), Ingredient("cutstone", 1), Ingredient("charcoal", 2) }, TECH.NONE, { builder_skill = "warly_home" })
for nome, d in pairs({ warly_spice_horn = { "lightninggoathorn", 1, "warly_spice_new" }, warly_spice_brilliance = { "purebrilliance", 1, "warly_lunar_2" }, warly_spice_horror = { "horrorfuel", 1, "warly_shadow_2" } }) do
    receita(nome, { Ingredient(d[1], d[2], nil, nil, d[4]) }, TECH.FOODPROCESSING_ONE, { builder_skill = d[3], numtogive = nome == "warly_spice_horn" and 3 or 4, nounlock = true })
end
-- Mão Cheia
for _, nome in ipairs(F.ORDEM) do
    local r = _G.AllRecipes[nome]
    if r ~= nil then
        r.override_numtogive_fn = function(rec, doer) return rec.numtogive + (Has(doer, "warly_spice_yield") and 1 or 0) end
    end
end

--------------------------------------------------------------------------
-- Panela portátil: Fogo Alto, Porção Extra, Guarda-Sementes e receitas com habilidade

local cooking = require("cooking")

AddComponentPostInit("stewer", function(self, inst)
    local cozinhar, colher = self.StartCooking, self.Harvest
    function self:StartCooking(doer, ...)
        local panela = inst.prefab == "portablecookpot"
        local sementes = {}
        if panela then
            self.warly_tempo = self.warly_tempo or self.cooktimemult
            self.cooktimemult = Has(doer, "warly_stove_2") and .6 or Has(doer, "warly_stove_1") and .7 or self.warly_tempo
            if self.targettime == nil and inst.components.container ~= nil and Has(doer, "warly_seeds") then
                for _, v in pairs(inst.components.container.slots) do
                    local semente = v.prefab:gsub("_cooked$", "").."_seeds"
                    if _G.Prefabs[semente] ~= nil and math.random() < .3 then table.insert(sementes, semente) end
                end
            end
        end
        U.chef = doer
        local ok, erro = _G.pcall(cozinhar, self, doer, ...)
        U.chef = nil
        if not ok then _G.error(erro, 0) end
        if self.product ~= nil then
            for _, v in ipairs(sementes) do doer.components.inventory:GiveItem(_G.SpawnPrefab(v), nil, inst:GetPosition()) end
        end
        return erro
    end
    function self:Harvest(quem, ...)
        local extra, frescor
        if inst.prefab == "portablecookpot" and self.done and self.product ~= nil and Has(quem, "warly_extra_portion")
            and self.product ~= self.spoiledproduct and self.product ~= "wetgoop" and math.random() < .2 then
            extra = self.product
            frescor = self.spoiltime ~= nil and self.product_spoilage * self:GetTimeToSpoil() / self.spoiltime or nil
        end
        local r = colher(self, quem, ...)
        if extra ~= nil and r then
            local p = _G.SpawnPrefab(extra)
            if frescor ~= nil and p.components.perishable ~= nil then
                p.components.perishable:SetPercent(frescor)
                p.components.perishable:StartPerishing()
            end
            quem.components.inventory:GiveItem(p, nil, inst:GetPosition())
        end
        return r
    end
end)

-- O posto de tempero não conhece o enfeite dos temperos novos.
AddPrefabPostInit("portablespicer", function(inst)
    if not _G.TheWorld.ismastersim then return end
    local s = inst.components.stewer
    for _, k in ipairs({ "ondonecooking", "oncontinuedone" }) do
        local antes = s[k]
        s[k] = function(i, ...)
            antes(i, ...)
            local rec = s.product ~= nil and cooking.GetRecipe(i.prefab, s.product) or nil
            local novo = rec ~= nil and rec.spice ~= nil and F.TEMPEROS[string.lower(rec.spice)] or nil
            if novo ~= nil then i.AnimState:OverrideSymbol("swap_garnish", "warly_cafe", string.lower(string.sub(rec.spice, 7))) end
        end
    end
end)

--------------------------------------------------------------------------
-- Cozinha nas Costas

local ESTACOES = { portablecookpot = true, portablespicer = true, portableblender = true, warly_creamery = true, warly_brewer = true }

local recolher = AddAction("WARLY_PACKUP", T(TXT.ACTIONS.PACKUP), function(act)
    local inst, doer = act.target, act.doer
    if inst == nil or not ESTACOES[inst.prefab] or not Has(doer, "warly_packup") or inst:HasTag("burnt")
        or (inst.components.burnable ~= nil and inst.components.burnable:IsBurning()) then
        return false
    end
    local c, s, inv, pos = inst.components.container, inst.components.stewer, doer.components.inventory, inst:GetPosition()
    if c ~= nil and c:IsOpen() then return false, "INUSE" end
    if s ~= nil and s:IsDone() then s:Harvest(doer) end
    if c ~= nil then
        for _, v in pairs(c:RemoveAllItems()) do inv:GiveItem(v, nil, pos) end
    end
    local item = _G.SpawnPrefab(inst.prefab.."_item", inst.linked_skinname, inst.skin_id)
    item.Transform:SetPosition(pos:Get())
    if s ~= nil and s:IsCooking() then item.warly_cozinhando = s:OnSave() end
    inst:Remove()
    inv:GiveItem(item, nil, pos)
    return true
end)
recolher.priority = 2
recolher.rmb = true

AddComponentAction("SCENE", "portablestructure", function(inst, doer, actions, right)
    if right and ESTACOES[inst.prefab] and not inst:HasTag("burnt") and not inst:HasTag("fire") and Has(doer, "warly_packup") then
        table.insert(actions, ACTIONS.WARLY_PACKUP)
    end
end)

for nome in pairs(ESTACOES) do
    AddPrefabPostInit(nome.."_item", function(inst)
        if not _G.TheWorld.ismastersim then return end
        U.WrapSave(inst, function(i, data) data.warly_cozinhando = i.warly_cozinhando end, function(i, data) i.warly_cozinhando = data.warly_cozinhando end)
        local d = inst.components.deployable
        local montar = d.ondeploy
        d.ondeploy = function(i, pt, ...)
            local panela = i.warly_cozinhando
            montar(i, pt, ...)
            if panela == nil then return end
            for _, v in ipairs(_G.TheSim:FindEntities(pt.x, 0, pt.z, .5, { "mastercookware" })) do
                if v.prefab == nome and v.components.stewer ~= nil and v.components.stewer.product == nil then
                    v.components.stewer:OnLoad(panela)
                    break
                end
            end
        end
    end)
end

--------------------------------------------------------------------------
-- Temperar: Carne Temperada (taco de presunto) e Pitada Dupla (prato já temperado)

local function segundo(inst) return inst._warly_tempero ~= nil and F.ORDEM[inst._warly_tempero:value()] or nil end
local function nomecom(inst, antes)
    local t = segundo(inst)
    local base = antes ~= nil and antes(inst) or STRINGS.NAMES[string.upper(inst.nameoverride or inst.prefab)]
    return t ~= nil and base ~= nil and _G.subfmt(STRINGS.NAMES[string.upper(t).."_FOOD"], { food = base }) or base
end
local function podelevar(inst)
    inst._warly_tempero = _G.net_tinybyte(inst.GUID, "warly_st.tempero")
    local antes = inst.displaynamefn
    inst.displaynamefn = function(i) return nomecom(i, antes) end
    if _G.TheWorld.ismastersim then
        U.WrapSave(inst, function(i, data) data.warly_tempero = segundo(i) end, function(i, data)
            if data.warly_tempero ~= nil then i._warly_tempero:set(F.INDICE[data.warly_tempero] or 0) end
        end)
    end
end

for nome in pairs(require("spicedfoods")) do
    AddPrefabPostInit(nome, function(inst)
        podelevar(inst)
        inst.stackable_CanStackWithFn = function(a, b) return segundo(a) == segundo(b) end
        if _G.TheWorld.ismastersim and inst.components.stackable ~= nil then
            inst.components.stackable:SetOnDeStack(function(novo, velho) novo._warly_tempero:set(velho._warly_tempero:value()) end)
        end
    end)
end

local function podetemperar(tempero, doer, alvo)
    if alvo.prefab == "hambat" then
        return Has(doer, "warly_spice_hambat") and segundo(alvo) ~= tempero.prefab
    end
    return alvo:HasTag("spicedfood") and alvo._warly_tempero ~= nil and segundo(alvo) == nil
        and string.sub(alvo.prefab, -#tempero.prefab - 1) ~= "_"..tempero.prefab and Has(doer, "warly_spice_double")
end

local temperar = AddAction("WARLY_SEASON", T(TXT.ACTIONS.SEASON), function(act)
    local tempero, alvo, doer = act.invobject, act.target, act.doer
    if tempero == nil or alvo == nil or F.INDICE[tempero.prefab] == nil or not podetemperar(tempero, doer, alvo) then return false end
    if alvo.prefab == "hambat" then
        alvo:warly_temperar(tempero.prefab)
    else
        local dono = alvo.components.inventoryitem ~= nil and alvo.components.inventoryitem.owner or nil
        local um = alvo.components.stackable:Get(1)
        um._warly_tempero:set(F.INDICE[tempero.prefab])
        if um ~= alvo or dono == nil then doer.components.inventory:GiveItem(um, nil, doer:GetPosition()) end
    end
    tempero.components.stackable:Get(1):Remove()
    return true
end)
temperar.priority = 2
temperar.mount_valid = true

AddComponentAction("USEITEM", "warly_spice", function(inst, doer, target, actions)
    if podetemperar(inst, doer, target) then table.insert(actions, ACTIONS.WARLY_SEASON) end
end)

for _, nome in ipairs({ "spice_garlic", "spice_sugar", "spice_chili", "spice_salt" }) do
    AddPrefabPostInit(nome, function(inst) if _G.TheWorld.ismastersim then inst:AddComponent("warly_spice") end end)
end

-- Bônus do taco, só para um Warly com a habilidade.
local function bonus(inst, dono, liga)
    local t = segundo(inst)
    local saude, passo = dono.components.health, inst.components.equippable
    if saude ~= nil then
        if liga and t == "spice_garlic" then saude.externalabsorbmodifiers:SetModifier(inst, .15, "warly_taco")
        else saude.externalabsorbmodifiers:RemoveModifier(inst, "warly_taco") end
    end
    passo.walkspeedmult = liga and t == "warly_spice_horn" and 1.1 or nil
    if dono.components.planardamage ~= nil then
        if liga and t == "warly_spice_brilliance" then dono.components.planardamage:AddBonus(inst, 10, "warly_taco")
        else dono.components.planardamage:RemoveBonus(inst, "warly_taco") end
    end
    if dono.components.planardefense ~= nil then
        if liga and t == "warly_spice_horror" then dono.components.planardefense:AddBonus(inst, 5, "warly_taco")
        else dono.components.planardefense:RemoveBonus(inst, "warly_taco") end
    end
end
-- Tentáculos: mesma chance e mesmas criaturas do Bastão de tulecita (Sombras) e da Espada de Sombraclara com o Wormwood (Lua).
local TENTACULO = { warly_spice_horror = "shadowtentacle", warly_spice_brilliance = "lunarplanttentacle" }
local function semburaco(pt) return not _G.TheWorld.Map:IsPointNearHole(pt) end
local function invocar(taco, dono, alvo, qual)
    if math.random() >= .2 or alvo == nil or not alvo:IsValid() then return end
    local pt = alvo:GetPosition()
    local d = _G.FindWalkableOffset(pt, math.random() * 2 * math.pi, 2, 3, false, true, semburaco, false, true, true)
    local t = d ~= nil and _G.SpawnPrefab(qual) or nil
    if t == nil then return end
    t.owner = dono
    t.Transform:SetPosition(pt.x + d.x, 0, pt.z + d.z)
    t.components.combat:SetTarget(alvo)
    if qual == "lunarplanttentacle" then t.sg:GoToState("quickattack")
    elseif taco.SoundEmitter ~= nil then
        taco.SoundEmitter:PlaySound("dontstarve/common/shadowTentacleAttack_1")
        taco.SoundEmitter:PlaySound("dontstarve/common/shadowTentacleAttack_2")
    end
end
AddPrefabPostInit("hambat", function(inst)
    podelevar(inst)
    if not _G.TheWorld.ismastersim then return end
    local arma = inst.components.weapon
    local bater, dano = arma.onattack, arma.GetDamage
    function arma:GetDamage(quem, ...)
        local d, especial = dano(self, quem, ...)
        if segundo(inst) == "spice_chili" and Has(quem, "warly_spice_hambat") then d = d * 1.15 end
        return d, especial
    end
    arma:SetOnAttack(function(i, quem, alvo, ...)
        if bater ~= nil then bater(i, quem, alvo, ...) end
        if not Has(quem, "warly_spice_hambat") then return end
        local t = segundo(i)
        if TENTACULO[t] ~= nil then invocar(i, quem, alvo, TENTACULO[t])
        elseif t == "spice_sugar" and quem.components.sanity ~= nil then quem.components.sanity:DoDelta(2, true)
        elseif t == "spice_salt" and quem.components.health ~= nil then quem.components.health:DoDelta(1, true, "spice_salt") end
    end)
    inst:ListenForEvent("equipped", function(i, d) bonus(i, d.owner, Has(d.owner, "warly_spice_hambat")) end)
    inst:ListenForEvent("unequipped", function(i, d) bonus(i, d.owner, false) end)
    function inst:warly_temperar(t)
        local eq = self.components.equippable
        local dono = eq:IsEquipped() and self.components.inventoryitem.owner or nil
        if dono ~= nil then bonus(self, dono, false) end
        self._warly_tempero:set(F.INDICE[t])
        if dono ~= nil then bonus(self, dono, Has(dono, "warly_spice_hambat")) end
    end
end)

--------------------------------------------------------------------------
-- Bouillabaisse da Maman: o mundo perde a cor por um instante e ela volta, como em "Taste of Home"

for i = 1, 5 do table.insert(Assets, Asset("IMAGE", "images/warly_maman_"..i..".tex")) end
-- { segundos, tabela de cores }: cinza, dois passos, dourado, meio dourado, normal
local PASSOS = { { 0, 1 }, { 1.6, 2 }, { 1.95, 3 }, { 2.3, 4 }, { 8.5, 5 }, { 9.2 } }
local CORES = {}
local function colorir()
    local eu = _G.ThePlayer
    local v = eu ~= nil and eu.components.playervision or nil
    if v == nil then return end
    if #CORES == 0 then
        for i = 1, 5 do
            local f = _G.resolvefilepath("images/warly_maman_"..i..".tex")
            CORES[i] = { day = f, dusk = f, night = f, full_moon = f, nossa = true }
        end
    end
    -- não atrapalha outra visão especial que já esteja ligada
    if v.overridecctable ~= nil and not v.overridecctable.nossa then return end
    for _, t in ipairs(eu._warly_maman or {}) do t:Cancel() end
    eu._warly_maman = {}
    for _, p in ipairs(PASSOS) do
        table.insert(eu._warly_maman, eu:DoTaskInTime(p[1], function()
            if v.overridecctable == nil or v.overridecctable.nossa then v:SetCustomCCTable(CORES[p[2]]) end
        end))
    end
end
AddClientModRPCHandler("warly_st", "maman", colorir)

-- Enquanto a lembrança durar, nada machuca. Curas continuam valendo.
local function proteger(inst, t)
    local h = inst.components.health
    if h == nil then return end
    h._warly_maman = _G.GetTime() + t
    if h._warly_curando ~= nil then return end
    h._warly_curando = false
    local invencivel, delta = h.IsInvincible, h.DoDelta
    function h:IsInvincible(...)
        return (not self._warly_curando and self._warly_maman > _G.GetTime()) or invencivel(self, ...)
    end
    function h:DoDelta(q, ...)
        local antes = self._warly_curando
        self._warly_curando = q > 0
        local r = delta(self, q, ...)
        self._warly_curando = antes
        return r
    end
end

function U.Lembrar(inst, volta)
    if volta then proteger(inst, PASSOS[#PASSOS][1] + .4) end -- sobra para o atraso da rede
    if volta and inst.userid ~= nil and inst.userid ~= "" then
        SendModRPCToClient(GetClientModRPC("warly_st", "maman"), inst.userid)
    end
    -- depois da fala comum de quem come; na lembrança, junto com a volta das cores
    inst:DoTaskInTime(volta and 1.6 or 1, function(i)
        if i.components.talker == nil then return end
        local frase = i.prefab ~= "warly" and TXT.MAMAN_OUTROS or volta and TXT.MAMAN[math.random(#TXT.MAMAN)] or TXT.MAMAN_CEDO
        i.components.talker:Say(T(frase), 4)
    end)
end

--------------------------------------------------------------------------
-- Comer: duração dos temperos, Pitada Dupla, Mesa de Jantar, Caderno de Gostos

local PERTO, MESA = 20, 5

local function aocomer(inst, data)
    local food = data ~= nil and data.food or nil
    local e = food ~= nil and food.components.edible or nil
    if e == nil or not food:HasTag("preparedfood") then return end

    if U.AnyWarly(nil, inst, PERTO) ~= nil then
        local x, y, z = inst.Transform:GetWorldPosition()
        if #_G.TheSim:FindEntities(x, y, z, MESA, { "warly_dining_table" }, { "burnt" }) > 0 then
            local m = .25 * (inst.components.foodmemory ~= nil and inst.components.foodmemory:GetFoodMultiplier(food.prefab) or 1)
            local v, f, s = e:GetHealth(inst) * m, e:GetHunger(inst) * m, e:GetSanity(inst) * m
            if v > 0 then inst.components.health:DoDelta(v, nil, food.prefab) end
            if f > 0 then inst.components.hunger:DoDelta(f) end
            if s > 0 then inst.components.sanity:DoDelta(s) end
        end
    end
    if inst.components.foodaffinity ~= nil and inst.components.foodaffinity:HasPrefabAffinity(food)
        and U.AnyWarly("warly_favorites", inst, PERTO) ~= nil then
        inst.components.sanity:DoDelta(15)
    end

    local t1, t2 = e.spice ~= nil and string.lower(e.spice) or nil, segundo(food)
    if t1 == nil then return end
    if t2 == "spice_salt" then
        local v = e:GetHealth(inst) * .25
        if v > 0 then inst.components.health:DoDelta(v, nil, food.prefab) end
    end
    local dur = U.AnyWarly("warly_spice_time_2") ~= nil and 2 or U.AnyWarly("warly_spice_time_1") ~= nil and 1.5 or 1
    if t2 ~= nil then dur = dur * .75 end
    -- no quadro seguinte, depois que o jogo aplicar o efeito do prato
    inst:DoTaskInTime(0, function(i)
        for _, t in pairs({ t1, t2 }) do
            local b = F.BUFFS[t]
            if b then
                if t == t2 then i:AddDebuff(b, b) end
                local d = i.components.debuffable ~= nil and i.components.debuffable:GetDebuff(b) or nil
                if d ~= nil and d.components.timer ~= nil then d.components.timer:SetTimeLeft("buffover", TUNING.TOTAL_DAY_TIME * .5 * dur) end
            end
        end
    end)
end

local function favorito(inst)
    local a = inst.components.foodaffinity
    local nomes = {}
    for k in pairs(a ~= nil and a.prefab_affinities or {}) do
        local n = STRINGS.NAMES[string.upper(k)]
        if n ~= nil then table.insert(nomes, n) end
    end
    table.sort(nomes)
    return #nomes > 0 and table.concat(nomes, ", ") or nil
end

--------------------------------------------------------------------------
-- Açougueiro

local CARNES = { meat = true, smallmeat = true, monstermeat = true, drumstick = true, fishmeat = true, fishmeat_small = true, froglegs = true, batwing = true, plantmeat = true }
local CHIFRES = { lightninggoat = "lightninggoathorn", beefalo = "horn" }

local function aomatar(inst, data)
    local v = data ~= nil and data.victim or nil
    if v == nil or not v:IsValid() or data.incinerated or v:HasAnyTag("player", "epic", "structure") or v.components.lootdropper == nil or not Has(inst, "warly_butcher_1") then return end
    if math.random() < .25 then
        for _, p in ipairs(v.components.lootdropper:GenerateLoot()) do
            if CARNES[p] then v.components.lootdropper:SpawnLootPrefab(p) break end
        end
    end
    if CHIFRES[v.prefab] ~= nil and Has(inst, "warly_butcher_2") and math.random() < .25 then
        v.components.lootdropper:SpawnLootPrefab(CHIFRES[v.prefab])
    end
end

-- Casca de sombra (Pimenta de Horror): bloqueia um golpe inteiro e volta depois de 15 segundos.
-- Montado ou aparando, quem recebe o golpe não é o jogador, então a casca não é gasta.
local CASCA = 15
local function casca(inst)
    local c = inst.components.combat
    local apanhar = c ~= nil and c.GetAttacked_Internal or nil
    if apanhar == nil then return end
    function c:GetAttacked_Internal(quem, dano, arma, estimulo, especial, ...)
        local agora = _G.GetTime()
        if inst._warly_casca and quem ~= nil and quem ~= inst and self.redirectdamagefn == nil
            and ((dano or 0) > 0 or especial ~= nil) and agora >= (inst._warly_casca_volta or 0)
            and not inst.components.health:IsDead() and not inst.components.health:IsInvincible()
            and not inst.components.inventory:IsItemEquipped(quem) then
            inst._warly_casca_volta = agora + CASCA
            self.lastwasattackedtime, self.lastattacker = agora, quem
            _G.SpawnPrefab("shadow_shield"..math.random(1, 6)).entity:SetParent(inst.entity)
            inst:PushEvent("blocked", { attacker = quem, damage = 0, original_damage = dano, weapon = arma, stimuli = estimulo })
            return false
        end
        return apanhar(self, quem, dano, arma, estimulo, especial, ...)
    end
end

--------------------------------------------------------------------------
-- Informa ao dono de cada personagem o tempo exato dos efeitos. O Spice Timer, mod de cliente, lê daqui.

AddPrefabPostInit("player_classified", function(inst)
    inst.warly_tempos = _G.net_string(inst.GUID, "warly_st.tempos")
end)

-- Só envia quando algo muda: o cliente faz a contagem entre um envio e outro.
local function informar(inst)
    local c, d = inst.player_classified, inst.components.debuffable
    if c == nil or c.warly_tempos == nil or d == nil then return end
    local agora, novo, velho, mudou = _G.GetTime(), {}, c._warly_fim or {}, false
    for _, v in pairs(d.debuffs) do
        local t = v.inst ~= nil and v.inst:IsValid() and v.inst.components.timer or nil
        local falta = t ~= nil and (t:GetTimeLeft("buffover") or t:GetTimeLeft("regenover")) or nil
        if falta ~= nil and falta > 0 then novo[v.inst.prefab] = agora + falta end
    end
    for k, v in pairs(novo) do if velho[k] == nil or math.abs(velho[k] - v) > .4 then mudou = true end end
    for k, v in pairs(velho) do if novo[k] == nil and v - agora > .4 then mudou = true end end
    if not mudou then return end
    c._warly_fim, c._warly_n = novo, ((c._warly_n or 0) + 1) % 100 -- o número faz o jogo reenviar mesmo se o texto repetir
    local p = {}
    for k, v in pairs(novo) do table.insert(p, string.format("%s=%.1f", k, v - agora)) end
    c.warly_tempos:set(c._warly_n.."|"..table.concat(p, ";"))
end

--------------------------------------------------------------------------
-- Lembrança de Casa: todo dia, 10% de chance de um tucano pousar por perto e deixar sementes de café

local function visita(inst)
    if not inst:IsValid() or inst:HasTag("playerghost") or _G.TheWorld:HasTag("cave") then return end
    local onde = inst:GetPosition()
    local passaros = _G.TheWorld.components.birdspawner
    local pt = passaros ~= nil and passaros:GetSpawnPoint(onde) or nil
    if pt == nil or not _G.TheWorld.Map:IsPassableAtPoint(pt.x, 0, pt.z) then
        inst._warly_tentativas = (inst._warly_tentativas or 0) + 1
        if inst._warly_tentativas < 20 then inst:DoTaskInTime(3, visita) else inst._warly_tentativas = nil end
        return
    end
    inst._warly_tentativas = nil
    local ave = _G.SpawnPrefab("warly_toucan")
    ave.Physics:Teleport(pt.x, 15, pt.z)
    if ave.sg ~= nil then ave.sg:GoToState("glide") end
    local espera
    espera = ave:DoPeriodicTask(.2, function(a)
        local x, y, z = a.Transform:GetWorldPosition()
        if y > .3 then return end
        espera:Cancel()
        local s = _G.SpawnPrefab("warly_coffee_seeds")
        s.components.stackable:SetStackSize(2)
        s.Transform:SetPosition(x, .5, z)
        if inst:IsValid() and inst.components.talker ~= nil then inst.components.talker:Say(T(TXT.HOME[math.random(#TXT.HOME)]), 4) end
    end)
end
local function amanheceu(inst)
    if Has(inst, "warly_home") and math.random() < .1 then inst:DoTaskInTime(10 + math.random() * 50, visita) end
end

AddPlayerPostInit(function(inst)
    if not _G.TheWorld.ismastersim then return end
    casca(inst)
    inst:AddComponent("warly_cooldowns")
    inst:ListenForEvent("oneat", aocomer)
    inst:DoPeriodicTask(.25, informar)
    if inst.prefab == "warly" then
        inst:ListenForEvent("killed", aomatar)
        inst:WatchWorldState("cycles", amanheceu)
        inst:ListenForEvent("warly_visita", visita) -- para testar: ThePlayer:PushEvent("warly_visita")
    end
    if inst.components.inspectable ~= nil then
        local antes = inst.components.inspectable.getspecialdescription
        if antes ~= nil then
            inst.components.inspectable.getspecialdescription = function(i, quem, ...)
                local r = { antes(i, quem, ...) }
                local p = _G.type(r[1]) == "string" and Has(quem, "warly_favorites") and favorito(i) or nil
                if p ~= nil then r[1] = r[1].."\n"..string.format(T(TXT.FAVORITE), p) end
                return r[1], r[2], r[3]
            end
        end
    end
end)

--------------------------------------------------------------------------
-- Ordenha

local ordenhar = AddAction("WARLY_MILK", T(TXT.ACTIONS.MILK), function(act)
    local m = act.target ~= nil and act.target.components.warly_milkable or nil
    if m == nil or not Has(act.doer, "warly_milking") then return false end
    return m:Milk(act.doer, Has(act.doer, "warly_abundance"))
end)
ordenhar.priority = 2
ordenhar.rmb = true

AddComponentAction("SCENE", "warly_milkable", function(inst, doer, actions, right)
    -- Bífalo já ordenhado: some a ação, para o clique voltar a montar
    if right and inst:HasAnyTag("charged", "domesticated") and not (inst:HasTag("warly_milked") and inst:HasTag("domesticated")) and Has(doer, "warly_milking") then
        table.insert(actions, ACTIONS.WARLY_MILK)
    end
end)
for _, nome in ipairs({ "lightninggoat", "beefalo" }) do
    AddPrefabPostInit(nome, function(inst)
        if not _G.TheWorld.ismastersim then return end
        inst:AddComponent("warly_cooldowns")
        inst:AddComponent("warly_milkable")
    end)
end

-- Bodes elétricos ficam calmos com quem tem Ordenha: não atacam carregados nem fogem sem carga.
-- Quem bater em um deles perde a confiança dele por 1 dia.
local function calmo(bode, alguem)
    return alguem ~= nil and Has(alguem, "warly_milking") and (bode._warly_bravo == nil or (bode._warly_bravo[alguem] or 0) < _G.GetTime())
end
AddPrefabPostInit("lightninggoat", function(inst)
    if not _G.TheWorld.ismastersim then return end
    inst._warly_bravo = _G.setmetatable({}, { __mode = "k" })
    inst:ListenForEvent("attacked", function(i, d)
        if d ~= nil and d.attacker ~= nil then i._warly_bravo[d.attacker] = _G.GetTime() + TUNING.TOTAL_DAY_TIME end
    end)
    local c = inst.components.combat
    if c == nil or c.targetfn == nil then return end
    local procurar, pode, buscando = c.targetfn, c.CanTarget, false
    c.CanTarget = function(self, alvo, ...)
        if buscando and calmo(inst, alvo) then return false end
        return pode(self, alvo, ...)
    end
    c.targetfn = function(...)
        buscando = true
        local alvo, forcar = procurar(...)
        buscando = false
        return alvo, forcar
    end
end)
AddBrainPostInit("lightninggoatbrain", function(brain)
    local function visitar(no)
        if no.name == "RunAway" then
            local antes = no.hunterfn
            no.hunterfn = function(alguem, bode)
                return not calmo(brain.inst, alguem) and (antes == nil or antes(alguem, bode))
            end
        end
        for _, f in ipairs(no.children or {}) do visitar(f) end
    end
    if brain.bt ~= nil then visitar(brain.bt.root) end
end)

for _, sg in ipairs({ "wilson", "wilson_client" }) do
    AddStategraphActionHandler(sg, _G.ActionHandler(ACTIONS.WARLY_PACKUP, "dolongaction"))
    AddStategraphActionHandler(sg, _G.ActionHandler(ACTIONS.WARLY_MILK, "dolongaction"))
    AddStategraphActionHandler(sg, _G.ActionHandler(ACTIONS.WARLY_SEASON, "doshortaction"))
end

--------------------------------------------------------------------------
-- Torta Lunar: Gestalts ignoram quem comeu

local protegido = _G.IsEntityGestaltProtected
_G.IsEntityGestaltProtected = function(inst, ...)
    return protegido(inst, ...) or inst:HasDebuff("buff_warly_lunepie")
end

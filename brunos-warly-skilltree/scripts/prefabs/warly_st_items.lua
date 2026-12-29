local F = require("warly_st/foods")
local ATLAS = "images/warly_st_items.xml"
local ARTE = { Asset("ATLAS", ATLAS), Asset("IMAGE", "images/warly_st_items.tex") }
local function comarte(t) for _, v in ipairs(ARTE) do table.insert(t, v) end return t end
local function icone(inst, nome)
    inst.components.inventoryitem.atlasname = ATLAS
    inst.components.inventoryitem.imagename = nome
end

local function Tempero(nome, d)
    return Prefab(nome, function()
        local inst = CreateEntity()
        inst.entity:AddTransform()
        inst.entity:AddAnimState()
        inst.entity:AddNetwork()
        MakeInventoryPhysics(inst)
        inst.AnimState:SetBank("spices")
        inst.AnimState:SetBuild("spices")
        inst.AnimState:PlayAnimation("idle")
        inst.AnimState:OverrideSymbol("swap_spice", "spices", "spice_salt")
        inst.AnimState:SetMultColour(d.cor[1], d.cor[2], d.cor[3], 1)
        inst:AddTag("spice")
        MakeInventoryFloatable(inst, "med", nil, .7)
        inst.entity:SetPristine()
        if not TheWorld.ismastersim then return inst end
        inst:AddComponent("stackable")
        inst.components.stackable.maxsize = TUNING.STACK_SIZE_SMALLITEM
        inst:AddComponent("inspectable")
        inst:AddComponent("inventoryitem")
        icone(inst, nome)
        inst:AddComponent("warly_spice")
        MakeHauntableLaunch(inst)
        return inst
    end, comarte({ Asset("ANIM", "anim/spices.zip") }), { d.buff })
end

-- Bolsas: mesmo comportamento da original (prefabs/spicepack.lua).
local function Bolsa(nome, ui, conserva, cor)
    local function equipar(inst, dono)
        dono.AnimState:OverrideSymbol("backpack", "swap_chefpack", "backpack")
        dono.AnimState:OverrideSymbol("swap_body", "swap_chefpack", "swap_body")
        inst.components.container:Open(dono)
    end
    local function tirar(inst, dono)
        dono.AnimState:ClearOverrideSymbol("swap_body")
        dono.AnimState:ClearOverrideSymbol("backpack")
        inst.components.container:Close(dono)
    end
    return Prefab(nome, function()
        local inst = CreateEntity()
        inst.entity:AddTransform()
        inst.entity:AddAnimState()
        inst.entity:AddSoundEmitter()
        inst.entity:AddMiniMapEntity()
        inst.entity:AddNetwork()
        MakeInventoryPhysics(inst)
        inst.AnimState:SetBank("backpack1")
        inst.AnimState:SetBuild("swap_chefpack")
        inst.AnimState:PlayAnimation("anim")
        inst.AnimState:SetMultColour(cor[1], cor[2], cor[3], 1)
        inst.MiniMapEntity:SetIcon("spicepack.png")
        inst:AddTag("backpack")
        inst:AddTag("nocool")
        inst.foleysound = "dontstarve/movement/foley/backpack"
        MakeInventoryFloatable(inst, "small", .15, .85, nil, nil, { bank = "backpack1", anim = "anim" })
        inst.entity:SetPristine()
        if not TheWorld.ismastersim then return inst end
        inst:AddComponent("inspectable")
        inst:AddComponent("inventoryitem")
        inst.components.inventoryitem.cangoincontainer = false
        icone(inst, nome)
        inst:AddComponent("equippable")
        inst.components.equippable.equipslot = EQUIPSLOTS.BODY
        inst.components.equippable:SetOnEquip(equipar)
        inst.components.equippable:SetOnUnequip(tirar)
        inst.components.equippable:SetOnEquipToModel(function(i, dono) i.components.container:Close(dono) end)
        inst:AddComponent("container")
        inst.components.container:WidgetSetup(nome)
        inst:AddComponent("preserver")
        inst.components.preserver:SetPerishRateMultiplier(conserva)
        MakeSmallBurnable(inst)
        MakeSmallPropagator(inst)
        inst.components.burnable:SetOnBurntFn(function(i)
            i.components.container:DropEverything()
            i.components.container:Close()
            SpawnPrefab("ash").Transform:SetPosition(i.Transform:GetWorldPosition())
            i:Remove()
        end)
        inst.components.burnable:SetOnIgniteFn(function(i) i.components.container.canbeopened = false end)
        inst.components.burnable:SetOnExtinguishFn(function(i) i.components.container.canbeopened = true end)
        MakeHauntableLaunchAndDropFirstItem(inst)
        return inst
    end, comarte({ Asset("ANIM", "anim/backpack.zip"), Asset("ANIM", "anim/swap_chefpack.zip"), Asset("ANIM", "anim/"..ui..".zip") }), { "ash" })
end

local function Marmita()
    local inst = CreateEntity()
    inst.entity:AddTransform()
    inst.entity:AddAnimState()
    inst.entity:AddSoundEmitter()
    inst.entity:AddNetwork()
    MakeInventoryPhysics(inst)
    inst.AnimState:SetBank("elixir_container")
    inst.AnimState:SetBuild("elixir_container")
    inst.AnimState:PlayAnimation("closed")
    inst.AnimState:SetMultColour(1, .75, .6, 1)
    inst:AddTag("portablestorage")
    MakeInventoryFloatable(inst, "small", .3, { 1.35, 1, 1.35 }, nil, nil, { bank = "elixir_container", anim = "closed" })
    inst.entity:SetPristine()
    if not TheWorld.ismastersim then return inst end
    inst:AddComponent("inspectable")
    inst:AddComponent("lootdropper")
    inst:AddComponent("container")
    local c = inst.components.container
    c:WidgetSetup("warly_lunchbox")
    c.droponopen, c.skipopensnd, c.skipclosesnd = true, true, true
    c.onopenfn = function(i) i.AnimState:PlayAnimation("open") i.SoundEmitter:PlaySound("meta5/wendy/basket_open") end
    c.onclosefn = function(i) i.AnimState:PlayAnimation("closed") i.SoundEmitter:PlaySound("meta5/wendy/basket_close") end
    inst:AddComponent("preserver")
    inst.components.preserver:SetPerishRateMultiplier(0)
    inst:AddComponent("inventoryitem")
    icone(inst, "warly_lunchbox")
    inst.components.inventoryitem:SetOnPutInInventoryFn(function(i) i.components.container:Close() i.AnimState:PlayAnimation("closed") end)
    MakeSmallBurnable(inst)
    MakeMediumPropagator(inst)
    inst.components.burnable:SetOnBurntFn(function(i) i.components.container:DropEverything() DefaultBurntFn(i) end)
    MakeHauntableLaunchAndDropFirstItem(inst)
    return inst
end

-- Um prato servido na mesa: só enfeite, segue o tampo.
local function PratoNaMesa()
    local inst = CreateEntity()
    inst.entity:AddTransform()
    inst.entity:AddAnimState()
    inst.entity:AddFollower()
    inst.entity:AddNetwork()
    inst:AddTag("FX")
    inst:AddTag("NOCLICK")
    inst.AnimState:SetBank("cook_pot_food")
    inst.AnimState:SetBuild("cook_pot_food")
    inst.AnimState:PlayAnimation("idle")
    inst.AnimState:SetFinalOffset(1)
    inst.Transform:SetScale(.62, .62, .62)
    inst.entity:SetPristine()
    if not TheWorld.ismastersim then return inst end
    inst.persists = false
    return inst
end

local function Servir(mesa, slot, item)
    local pratos = mesa._pratos
    if pratos[slot] ~= nil then pratos[slot]:Remove() pratos[slot] = nil end
    if item == nil then return end
    local p = SpawnPrefab("warly_table_dish")
    pratos[slot] = p
    local base = item.food_basename or string.match(item.prefab, "^(.-)_warly_spice_") or string.match(item.prefab, "^(.-)_spice_") or item.prefab
    if item:HasTag("spicedfood") then
        local spice = item.components.edible ~= nil and item.components.edible.spice or nil
        spice = spice ~= nil and string.lower(spice) or "spice_salt"
        local novo = F.TEMPEROS[spice]
        p.AnimState:SetBank("plate_food")
        p.AnimState:SetBuild("plate_food")
        p.AnimState:PlayAnimation("idle")
        p.AnimState:OverrideSymbol("swap_garnish", "spices", novo ~= nil and "spice_salt" or spice)
        if novo ~= nil then p.AnimState:SetSymbolMultColour("swap_garnish", novo.cor[1], novo.cor[2], novo.cor[3], 1) end
    end
    p.AnimState:OverrideSymbol("swap_food", item.food_symbol_build or item.AnimState:GetBuild(), base)
    local meu = F.pratos[item.nameoverride or item.prefab]
    if meu ~= nil then p.AnimState:SetSymbolMultColour("swap_food", meu.cor[1], meu.cor[2], meu.cor[3], 1) end
    p.entity:SetParent(mesa.entity)
    p.Follower:FollowSymbol(mesa.GUID, "tabletop", (slot - 2) * 105, slot == 2 and 14 or -4, 0)
end

local function Mesa()
    local inst = CreateEntity()
    inst.entity:AddTransform()
    inst.entity:AddAnimState()
    inst.entity:AddSoundEmitter()
    inst.entity:AddMiniMapEntity()
    inst.entity:AddNetwork()
    inst:SetDeploySmartRadius(1.4)
    MakeObstaclePhysics(inst, 1, .25)
    inst:AddTag("structure")
    inst:AddTag("warly_dining_table")
    inst.MiniMapEntity:SetIcon("table_winters_feast.png")
    inst.AnimState:SetBank("table_winters_feast")
    inst.AnimState:SetBuild("table_winters_feast")
    inst.AnimState:PlayAnimation("idle")
    inst.AnimState:HideSymbol("holly")
    inst.entity:SetPristine()
    if not TheWorld.ismastersim then return inst end
    inst:AddComponent("inspectable")
    inst:AddComponent("container")
    inst.components.container:WidgetSetup("warly_dining_table")
    inst._pratos = {}
    inst:ListenForEvent("itemget", function(i, d) Servir(i, d.slot, d.item) end)
    inst:ListenForEvent("itemlose", function(i, d) Servir(i, d.slot, nil) end)
    inst:AddComponent("lootdropper")
    inst:AddComponent("workable")
    inst.components.workable:SetWorkAction(ACTIONS.HAMMER)
    inst.components.workable:SetWorkLeft(4)
    inst.components.workable:SetOnFinishCallback(function(i)
        if i.components.burnable ~= nil and i.components.burnable:IsBurning() then i.components.burnable:Extinguish() end
        i.components.lootdropper:DropLoot()
        if i.components.container ~= nil then i.components.container:DropEverything() end
        local fx = SpawnPrefab("collapse_small")
        fx.Transform:SetPosition(i.Transform:GetWorldPosition())
        fx:SetMaterial("wood")
        i:Remove()
    end)
    inst.components.workable:SetOnWorkCallback(function(i)
        if not i:HasTag("burnt") then
            i.AnimState:PlayAnimation("hit")
            i.AnimState:PushAnimation("idle", true)
            i.components.container:Close()
        end
    end)
    inst:AddComponent("hauntable")
    inst.components.hauntable:SetHauntValue(TUNING.HAUNT_TINY)
    MakeLargeBurnable(inst, nil, nil, true)
    MakeMediumPropagator(inst)
    inst:ListenForEvent("onbuilt", function(i) i.AnimState:PlayAnimation("place") i.AnimState:PushAnimation("idle", true) end)
    inst.OnSave = function(i, data) if i:HasTag("burnt") or i.components.burnable ~= nil and i.components.burnable:IsBurning() then data.burnt = true end end
    inst.OnLoad = function(i, data) if data ~= nil and data.burnt then i.components.burnable.onburnt(i) end end
    return inst
end

local r = {
    Bolsa("warly_pouch_large", "ui_backpack_2x4", .75, { 1, .86, .7 }),
    Bolsa("warly_pouch_chilled", "ui_krampusbag_2x5", .5, { .75, .9, 1 }),
    Prefab("warly_lunchbox", Marmita, comarte({ Asset("ANIM", "anim/elixir_container.zip"), Asset("ANIM", "anim/ui_bundle_2x2.zip") })),
    Prefab("warly_dining_table", Mesa, comarte({ Asset("ANIM", "anim/table_winters_feast.zip"), Asset("ANIM", "anim/quagmire_ui_pot_1x3.zip") }), { "collapse_small", "warly_table_dish" }),
    Prefab("warly_table_dish", PratoNaMesa, { Asset("ANIM", "anim/cook_pot_food.zip"), Asset("ANIM", "anim/plate_food.zip"), Asset("ANIM", "anim/spices.zip") }),
    MakePlacer("warly_dining_table_placer", "table_winters_feast", "table_winters_feast", "idle"),
}
for nome, d in pairs(F.TEMPEROS) do table.insert(r, Tempero(nome, d)) end
return unpack(r)

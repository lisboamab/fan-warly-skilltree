-- Segue prefabs/preparedfoods.lua do jogo, com suporte aos temperos novos.
local F = require("warly_st/foods")
local ATLAS = "images/warly_st_items.xml"

local function Fazer(data)
    local tempero = data.spice ~= nil and string.lower(data.spice) or nil
    local novo = tempero ~= nil and F.TEMPEROS[tempero] or nil
    local prato = F.pratos[data.basename or data.name]
    local build = data.overridebuild or "cook_pot_food"
    local simbolo = data.overridesymbolname or data.basename or data.name
    local assets = { Asset("ANIM", "anim/cook_pot_food.zip"), Asset("ATLAS", ATLAS), Asset("IMAGE", "images/warly_st_items.tex") }
    if data.overridebuild ~= nil then table.insert(assets, Asset("ANIM", "anim/"..data.overridebuild..".zip")) end
    if tempero ~= nil then
        table.insert(assets, Asset("ANIM", "anim/spices.zip"))
        table.insert(assets, Asset("ANIM", "anim/plate_food.zip"))
    end

    local function nome()
        return subfmt(STRINGS.NAMES[data.spice.."_FOOD"], { food = STRINGS.NAMES[string.upper(data.basename)] })
    end

    local function fn()
        local inst = CreateEntity()
        inst.entity:AddTransform()
        inst.entity:AddAnimState()
        inst.entity:AddNetwork()
        MakeInventoryPhysics(inst)
        if tempero ~= nil then
            inst.AnimState:SetBuild("plate_food")
            inst.AnimState:SetBank("plate_food")
            inst.AnimState:OverrideSymbol("swap_garnish", "spices", novo ~= nil and "spice_salt" or tempero)
            if novo ~= nil then inst.AnimState:SetSymbolMultColour("swap_garnish", novo.cor[1], novo.cor[2], novo.cor[3], 1) end
            inst:AddTag("spicedfood")
            local img = data.basename..".tex"
            inst.inv_image_bg = { image = img, atlas = GetInventoryItemAtlas(img) }
        else
            inst.AnimState:SetBuild(build)
            inst.AnimState:SetBank("cook_pot_food")
        end
        inst.AnimState:PlayAnimation("idle")
        inst.AnimState:OverrideSymbol("swap_food", build, simbolo)
        if prato ~= nil then inst.AnimState:SetSymbolMultColour("swap_food", prato.cor[1], prato.cor[2], prato.cor[3], 1) end
        inst:AddTag("preparedfood")
        for _, v in pairs(data.tags or {}) do inst:AddTag(v) end
        inst.wet_prefix = data.wet_prefix
        if data.basename ~= nil then
            inst:SetPrefabNameOverride(data.basename)
            inst.displaynamefn = nome
        end
        if data.floater ~= nil then MakeInventoryFloatable(inst, data.floater[1], data.floater[2], data.floater[3])
        else MakeInventoryFloatable(inst) end
        inst.entity:SetPristine()
        if not TheWorld.ismastersim then return inst end

        inst.food_symbol_build, inst.food_basename = build, data.basename or (prato ~= nil and simbolo or nil)
        local e = inst:AddComponent("edible") or inst.components.edible
        e.healthvalue, e.hungervalue, e.sanityvalue = data.health, data.hunger, data.sanity or 0
        e.foodtype, e.secondaryfoodtype = data.foodtype or FOODTYPE.GENERIC, data.secondaryfoodtype
        e.temperaturedelta, e.temperatureduration, e.nochill = data.temperature or 0, data.temperatureduration or 0, data.nochill
        if data.conserva then e.degrades_with_spoilage = false end
        e.spice, e.chargevalue = data.spice, data.chargevalue
        e:SetOnEatenFn(data.oneatenfn)
        inst:AddComponent("inspectable")
        inst:AddComponent("inventoryitem")
        if data.OnPutInInventory then inst:ListenForEvent("onputininventory", data.OnPutInInventory) end
        if novo ~= nil or tempero == nil then
            inst.components.inventoryitem.atlasname = ATLAS
        end
        inst.components.inventoryitem:ChangeImageName(tempero ~= nil and tempero.."_over" or data.name)
        inst:AddComponent("stackable")
        inst.components.stackable.maxsize = TUNING.STACK_SIZE_SMALLITEM
        if data.perishtime ~= nil and data.perishtime > 0 then
            inst:AddComponent("perishable")
            inst.components.perishable:SetPerishTime(data.perishtime)
            inst.components.perishable:StartPerishing()
            inst.components.perishable.onperishreplacement = "spoiled_food"
        end
        MakeSmallBurnable(inst)
        MakeSmallPropagator(inst)
        MakeHauntableLaunchAndPerish(inst)
        inst:AddComponent("bait")
        inst:AddComponent("tradable")
        return inst
    end
    local prefabs = { "spoiled_food" }
    for _, v in ipairs(data.prefabs or {}) do table.insert(prefabs, v) end
    return Prefab(data.name, fn, assets, prefabs)
end

local r = {}
for _, d in ipairs(F.todos) do table.insert(r, Fazer(d)) end
return unpack(r)

-- Ramo Café com Leite: batedeira, cafeteira, pé de café, grãos, sementes e o tucano.
local cooking = require("cooking")
local ATLAS = "images/warly_st_items.xml"
local ARTE = { Asset("ANIM", "anim/warly_cafe.zip"), Asset("ATLAS", ATLAS), Asset("IMAGE", "images/warly_st_items.tex") }
local function icone(inst, nome)
    inst.components.inventoryitem.atlasname = ATLAS
    inst.components.inventoryitem.imagename = nome
end

--------------------------------------------------------------------------
-- Estações portáteis, no padrão da panela do Warly

local function Estacao(nome, som)
    local function queimada(i) return i:HasTag("burnt") end
    local function parar(i) i.SoundEmitter:KillSound("snd") end
    local function mostrar(i)
        local produto = i.components.stewer.product
        local r = produto ~= nil and cooking.GetRecipe(i.prefab, produto) or nil
        if produto ~= nil then
            i.AnimState:OverrideSymbol("swap_cooked", r ~= nil and r.overridebuild or "cook_pot_food", r ~= nil and r.overridesymbolname or produto)
        end
    end
    local function trabalhar(i)
        if queimada(i) then return end
        i.AnimState:PlayAnimation("cooking_loop", true)
        parar(i)
        i.SoundEmitter:PlaySound(som, "snd")
        i.Light:Enable(true)
    end
    local function virarItem(i)
        if i.components.stewer:IsDone() then i.components.stewer:Harvest() end
        i.components.container:DropEverything()
        local item = SpawnPrefab(nome.."_item")
        item.Transform:SetPosition(i.Transform:GetWorldPosition())
        item.AnimState:PlayAnimation("collapse")
        item.AnimState:PushAnimation("idle_ground", false)
        item.SoundEmitter:PlaySound("dontstarve/common/together/portable/cookpot/collapse")
        i:Remove()
    end

    local function fn()
        local inst = CreateEntity()
        inst.entity:AddTransform()
        inst.entity:AddAnimState()
        inst.entity:AddSoundEmitter()
        inst.entity:AddMiniMapEntity()
        inst.entity:AddLight()
        inst.entity:AddDynamicShadow()
        inst.entity:AddNetwork()
        inst:SetDeploySmartRadius(.5)
        inst:SetPhysicsRadiusOverride(.5)
        MakeObstaclePhysics(inst, .5)
        inst.MiniMapEntity:SetIcon("portablecookpot.png")
        inst.Light:Enable(false)
        inst.Light:SetRadius(.6)
        inst.Light:SetFalloff(1)
        inst.Light:SetIntensity(.5)
        inst.Light:SetColour(235 / 255, 150 / 255, 60 / 255)
        inst.DynamicShadow:SetSize(2, 1)
        inst:AddTag("structure")
        inst:AddTag("mastercookware")
        inst:AddTag("stewer")
        inst.AnimState:SetBank(nome)
        inst.AnimState:SetBuild("warly_cafe")
        inst.AnimState:PlayAnimation("idle_empty", true)
        inst:SetPrefabNameOverride(nome.."_item")
        inst.entity:SetPristine()
        if not TheWorld.ismastersim then return inst end

        inst:AddComponent("portablestructure")
        inst.components.portablestructure:SetOnDismantleFn(virarItem)
        inst:AddComponent("stewer")
        local s = inst.components.stewer
        s.onstartcooking, s.oncontinuecooking = trabalhar, trabalhar
        s.ondonecooking = function(i)
            if queimada(i) then return end
            i.AnimState:PlayAnimation("cooking_pst")
            i.AnimState:PushAnimation("idle_full", true)
            mostrar(i)
            parar(i)
            i.SoundEmitter:PlaySound("dontstarve/common/cookingpot_finish")
            i.Light:Enable(false)
        end
        s.oncontinuedone = function(i) if not queimada(i) then i.AnimState:PlayAnimation("idle_full", true) mostrar(i) end end
        s.onharvest = function(i)
            if queimada(i) then return end
            i.AnimState:PlayAnimation("idle_empty", true)
            i.SoundEmitter:PlaySound("dontstarve/common/cookingpot_close")
        end
        s.onspoil = function(i) if not queimada(i) then s.product = s.spoiledproduct mostrar(i) end end

        inst:AddComponent("container")
        local c = inst.components.container
        c:WidgetSetup(nome)
        c.skipopensnd, c.skipclosesnd = true, true
        c.onopenfn = function(i) if not queimada(i) then i.SoundEmitter:PlaySound("dontstarve/common/cookingpot_open") end end
        c.onclosefn = function(i) if not queimada(i) then i.SoundEmitter:PlaySound("dontstarve/common/cookingpot_close") end end

        inst:AddComponent("inspectable")
        inst:AddComponent("lootdropper")
        inst:AddComponent("workable")
        inst.components.workable:SetWorkAction(ACTIONS.HAMMER)
        inst.components.workable:SetWorkLeft(2)
        inst.components.workable:SetOnFinishCallback(function(i)
            if i.components.burnable ~= nil and i.components.burnable:IsBurning() then i.components.burnable:Extinguish() end
            virarItem(i)
        end)
        inst.components.workable:SetOnWorkCallback(function(i)
            if queimada(i) then return end
            if s:IsCooking() then
                i.AnimState:PlayAnimation("hit_cooking")
                i.AnimState:PushAnimation("cooking_loop", true)
            else
                local cheia = s:IsDone()
                i.AnimState:PlayAnimation(cheia and "hit_full" or "hit_empty")
                i.AnimState:PushAnimation(cheia and "idle_full" or "idle_empty", true)
                c:Close()
            end
        end)
        inst:AddComponent("hauntable")
        inst.components.hauntable:SetHauntValue(TUNING.HAUNT_TINY)
        MakeMediumBurnable(inst, nil, nil, true)
        MakeSmallPropagator(inst)
        inst.components.burnable:SetFXLevel(2)
        inst.components.burnable:SetOnBurntFn(function(i)
            DefaultBurntStructureFn(i)
            RemovePhysicsColliders(i)
            SpawnPrefab("ash").Transform:SetPosition(i.Transform:GetWorldPosition())
            i:RemoveComponent("workable")
            i:RemoveComponent("portablestructure")
            i.persists = false
            i:AddTag("FX")
            i:AddTag("NOCLICK")
            i:ListenForEvent("animover", ErodeAway)
            i.AnimState:PlayAnimation("burnt_collapse")
        end)
        inst.OnSave = function(i, data) if queimada(i) or i.components.burnable:IsBurning() then data.burnt = true end end
        inst.OnLoad = function(i, data) if data ~= nil and data.burnt then i.components.burnable.onburnt(i) end end
        return inst
    end

    local function item()
        local inst = CreateEntity()
        inst.entity:AddTransform()
        inst.entity:AddAnimState()
        inst.entity:AddSoundEmitter()
        inst.entity:AddNetwork()
        MakeInventoryPhysics(inst)
        inst.AnimState:SetBank(nome)
        inst.AnimState:SetBuild("warly_cafe")
        inst.AnimState:PlayAnimation("idle_ground")
        inst:AddTag("portableitem")
        MakeInventoryFloatable(inst, "med", .1, .8, nil, nil, { bank = nome, anim = "idle_ground" })
        inst.entity:SetPristine()
        if not TheWorld.ismastersim then return inst end
        inst:AddComponent("inspectable")
        inst:AddComponent("inventoryitem")
        icone(inst, nome.."_item")
        inst:AddComponent("deployable")
        inst.components.deployable.restrictedtag = "masterchef"
        inst.components.deployable.ondeploy = function(i, pt)
            local e = SpawnPrefab(nome)
            e.Physics:SetCollides(false)
            e.Physics:Teleport(pt.x, 0, pt.z)
            e.Physics:SetCollides(true)
            e.AnimState:PlayAnimation("place")
            e.AnimState:PushAnimation("idle_empty", true)
            e.SoundEmitter:PlaySound("dontstarve/common/together/portable/cookpot/place")
            i:Remove()
            PreventCharacterCollisionsWithPlacedObjects(e)
        end
        inst:AddComponent("hauntable")
        inst.components.hauntable:SetHauntValue(TUNING.HAUNT_TINY)
        MakeMediumBurnable(inst)
        MakeSmallPropagator(inst)
        return inst
    end
    local assets = { Asset("ANIM", "anim/quagmire_ui_pot_1x3.zip"), Asset("ANIM", "anim/butter.zip"), Asset("ANIM", "anim/cook_pot_food.zip") }
    for _, v in ipairs(ARTE) do table.insert(assets, v) end
    return Prefab(nome, fn, assets, { "ash", nome.."_item" }), Prefab(nome.."_item", item, ARTE, { nome }),
        MakePlacer(nome.."_item_placer", nome, "warly_cafe", "idle_empty")
end

--------------------------------------------------------------------------
-- Pé de café: 4 colheitas e acabou. Só nasce das sementes que o tucano traz.

local COLHEITAS, GRAOS = 4, 3
-- Visual original de Shipwrecked, da Klei, se anim/coffeebush.zip estiver no mod; senão, a planta desenhada para ele.
local SW = softresolvefilepath("anim/coffeebush.zip") ~= nil
local PE = SW and { bank = "coffeebush", build = "coffeebush", cheio = "berriesmost", vazio = "idle", colher = "berriesmost_picked", crescer = "shake", plantar = "idle_picked", morrer = "empty_to_dead", morto = "idle_dead" }
    or { bank = "warly_coffeebush", build = "warly_cafe", cheio = "idle_full", vazio = "idle_empty", colher = "picked", crescer = "grow", plantar = "place", morrer = "die", morto = "dead" }

local function morrer(inst)
    inst:AddTag("NOCLICK")
    inst.persists = false
    inst:RemoveComponent("pickable")
    inst.AnimState:PlayAnimation(PE.morrer)
    inst.AnimState:PushAnimation(PE.morto, false)
    inst:DoTaskInTime(4, ErodeAway)
end

local function Pe()
    local inst = CreateEntity()
    inst.entity:AddTransform()
    inst.entity:AddAnimState()
    inst.entity:AddSoundEmitter()
    inst.entity:AddNetwork()
    MakeSmallObstaclePhysics(inst, .1)
    inst:SetDeploySmartRadius(DEPLOYSPACING_RADIUS[DEPLOYSPACING.DEFAULT] / 2)
    inst:AddTag("bush")
    inst:AddTag("plant")
    inst.AnimState:SetBank(PE.bank)
    inst.AnimState:SetBuild(PE.build)
    inst.AnimState:PlayAnimation(PE.vazio, true)
    inst.entity:SetPristine()
    if not TheWorld.ismastersim then return inst end

    inst.warly_colheitas = 0
    inst:AddComponent("pickable")
    local p = inst.components.pickable
    p.picksound = "dontstarve/wilson/harvest_berries"
    p:SetUp("warly_coffee_beans", TUNING.TOTAL_DAY_TIME * 4, GRAOS)
    p.makefullfn = function(i) i.AnimState:PlayAnimation(PE.cheio, true) end
    p.makeemptyfn = function(i) i.AnimState:PlayAnimation(PE.vazio, true) end
    p.onregenfn = function(i)
        i.AnimState:PlayAnimation(PE.crescer)
        i.AnimState:PushAnimation(PE.cheio, true)
    end
    p.onpickedfn = function(i)
        i.warly_colheitas = i.warly_colheitas + 1
        if i.warly_colheitas >= COLHEITAS then
            i:DoTaskInTime(0, morrer)
            return
        end
        i.AnimState:PlayAnimation(PE.colher)
        i.AnimState:PushAnimation(PE.vazio, true)
    end
    p:MakeEmpty()

    inst:AddComponent("inspectable")
    inst.components.inspectable.getspecialdescription = function(i, quem)
        local U, TXT = require("warly_st/util"), require("warly_st/strings")
        return STRINGS.CHARACTERS.GENERIC.DESCRIBE.WARLY_COFFEEBUSH.."\n"..string.format(U.T(TXT.HARVESTS), COLHEITAS - i.warly_colheitas)
    end
    inst:AddComponent("lootdropper")
    inst:AddComponent("workable")
    inst.components.workable:SetWorkAction(ACTIONS.DIG)
    inst.components.workable:SetWorkLeft(1)
    inst.components.workable:SetOnFinishCallback(function(i) -- arrancar não devolve a semente
        if i.components.pickable ~= nil and i.components.pickable:CanBePicked() then
            for _ = 1, GRAOS do i.components.lootdropper:SpawnLootPrefab("warly_coffee_beans") end
        end
        i.components.lootdropper:SpawnLootPrefab("twigs")
        i:Remove()
    end)
    inst:AddComponent("hauntable")
    inst.components.hauntable:SetHauntValue(TUNING.HAUNT_TINY)
    MakeMediumBurnable(inst)
    MakeSmallPropagator(inst)
    inst.OnSave = function(i, data) data.colheitas = i.warly_colheitas end
    inst.OnLoad = function(i, data) if data ~= nil then i.warly_colheitas = data.colheitas or 0 end end
    return inst
end

local function Item(nome, montar)
    return Prefab(nome, function()
        local inst = CreateEntity()
        inst.entity:AddTransform()
        inst.entity:AddAnimState()
        inst.entity:AddNetwork()
        MakeInventoryPhysics(inst)
        inst.AnimState:SetBank(nome)
        inst.AnimState:SetBuild("warly_cafe")
        inst.AnimState:PlayAnimation("idle")
        MakeInventoryFloatable(inst)
        if nome == "warly_coffee_seeds" then inst:AddTag("deployedplant") end
        inst.entity:SetPristine()
        if not TheWorld.ismastersim then return inst end
        inst:AddComponent("inspectable")
        inst:AddComponent("inventoryitem")
        icone(inst, nome)
        inst:AddComponent("stackable")
        inst.components.stackable.maxsize = TUNING.STACK_SIZE_SMALLITEM
        inst:AddComponent("tradable")
        montar(inst)
        MakeSmallBurnable(inst)
        MakeSmallPropagator(inst)
        MakeHauntableLaunch(inst)
        return inst
    end, ARTE)
end

local function graos(inst)
    inst:AddComponent("edible")
    local e = inst.components.edible
    e.healthvalue, e.hungervalue, e.sanityvalue, e.foodtype = 0, TUNING.CALORIES_TINY, 0, FOODTYPE.VEGGIE
    inst:AddComponent("perishable")
    inst.components.perishable:SetPerishTime(TUNING.PERISH_SLOW)
    inst.components.perishable:StartPerishing()
    inst.components.perishable.onperishreplacement = "spoiled_food"
end

local function sementes(inst)
    inst:AddComponent("deployable")
    inst.components.deployable:SetDeployMode(DEPLOYMODE.PLANT)
    inst.components.deployable.ondeploy = function(i, pt, quem)
        local pe = SpawnPrefab("warly_coffeebush")
        pe.Transform:SetPosition(pt:Get())
        pe.AnimState:PlayAnimation(PE.plantar)
        pe.AnimState:PushAnimation(PE.vazio, true)
        i.components.stackable:Get():Remove()
        if quem ~= nil and quem.SoundEmitter ~= nil then quem.SoundEmitter:PlaySound("dontstarve/common/plant") end
    end
end

--------------------------------------------------------------------------
-- Tucano: o corvo do jogo com o visual de Shipwrecked

local function Tucano()
    local inst = Prefabs.crow.fn()
    inst.AnimState:SetBuild("warly_toucan_build")
    if not TheWorld.ismastersim then return inst end
    inst.trappedbuild = "warly_toucan_build"
    inst.lunar_mutation_chance, inst.gestalt_possession_chance = 0, 0
    if inst.sg ~= nil then inst.sg.mem.nolunarmutate = true end
    if inst.components.inventoryitem ~= nil then icone(inst, "warly_toucan") end
    return inst
end

local r = {}
local function por(...) for _, v in ipairs({ ... }) do table.insert(r, v) end end
por(Estacao("warly_creamery", "dontstarve/common/cookingpot_rattle"))
por(Estacao("warly_brewer", "dontstarve/common/cookingpot"))
por(Prefab("warly_coffeebush", Pe, SW and { Asset("ANIM", "anim/coffeebush.zip"), ARTE[1] } or ARTE, { "warly_coffee_beans", "twigs" }), Item("warly_coffee_beans", graos), Item("warly_coffee_seeds", sementes))
por(MakePlacer("warly_coffee_seeds_placer", PE.bank, PE.build, PE.vazio))
por(Prefab("warly_toucan", Tucano, { Asset("ANIM", "anim/crow.zip"), Asset("ANIM", "anim/warly_toucan_build.zip"), ARTE[2], ARTE[3] }, { "crow", "warly_coffee_seeds" }))
return unpack(r)

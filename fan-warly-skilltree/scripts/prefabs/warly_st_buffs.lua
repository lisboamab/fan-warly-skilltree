local function Buff(nome, dur, ao_ganhar, ao_perder, efeitos)
    local function anexar(inst, alvo)
        inst.entity:SetParent(alvo.entity)
        inst.Transform:SetPosition(0, 0, 0)
        inst:ListenForEvent("death", function() inst.components.debuff:Stop() end, alvo)
        ao_ganhar(inst, alvo)
    end
    local function fn()
        local inst = CreateEntity()
        if not TheWorld.ismastersim then
            inst:DoTaskInTime(0, inst.Remove)
            return inst
        end
        inst.entity:AddTransform()
        inst.entity:Hide()
        inst.persists = false
        inst:AddTag("CLASSIFIED")
        inst:AddComponent("debuff")
        inst.components.debuff:SetAttachedFn(anexar)
        inst.components.debuff:SetDetachedFn(function(i, alvo) ao_perder(i, alvo) i:Remove() end)
        inst.components.debuff:SetExtendedFn(function(i)
            i.components.timer:StopTimer("buffover")
            i.components.timer:StartTimer("buffover", dur)
        end)
        inst.components.debuff.keepondespawn = true
        inst:AddComponent("timer")
        inst.components.timer:StartTimer("buffover", dur)
        inst:ListenForEvent("timerdone", function(i, d) if d.name == "buffover" then i.components.debuff:Stop() end end)
        return inst
    end
    return Prefab(nome, fn, nil, efeitos)
end

local MEIO_DIA = TUNING.TOTAL_DAY_TIME * .5

-- Sal de Esplendor: cada golpe, desde o primeiro, pode soltar um clarão que atinge o alvo e os inimigos em volta.
local CHANCE, RAIO, CLARAO = .25, 3, 40
local NAO = { "INLIMBO", "player", "companion", "wall", "structure", "notarget", "noattack", "invisible", "flight", "playerghost" }

local function Clarao(dono, alvo, x, y, z)
    if not dono:IsValid() or dono.components.combat == nil then return end
    local disco = SpawnPrefab("slingshot_aoe_fx")
    disco.Transform:SetPosition(x, 0, z)
    disco:SetColorType("lunar")
    SpawnPrefab("purebrilliance_mark_hit_fx").Transform:SetPosition(x, 1, z)
    for _, v in ipairs(TheSim:FindEntities(x, y, z, RAIO, { "_combat" }, NAO)) do
        local c = v.components.combat
        -- bichos neutros só levam dano se forem o alvo ou se já estiverem na briga
        if c ~= nil and v:IsValid() and not dono.components.combat:IsAlly(v) and v.components.health ~= nil and not v.components.health:IsDead()
            and (v == alvo or v:HasAnyTag("hostile", "monster") or (c.target ~= nil and c.target:HasTag("player"))) then
            c:GetAttacked(dono, 0, nil, nil, { planar = CLARAO })
        end
    end
end

local function veloz(chave, mult)
    return function(_, a) if a.components.locomotor ~= nil then a.components.locomotor:SetExternalSpeedMultiplier(a, chave, mult) end end,
        function(_, a) if a.components.locomotor ~= nil then a.components.locomotor:RemoveExternalSpeedMultiplier(a, chave) end end
end
-- café: mais rápido e sem sono
local function Cafe(nome, dur, mult)
    local por, tirar = veloz("warly_coffee", mult)
    return Buff(nome, dur, function(i, a)
        por(i, a)
        if a.components.grogginess ~= nil then a.components.grogginess:AddImmunitySource(i) end
    end, function(i, a)
        tirar(i, a)
        if a.components.grogginess ~= nil then a.components.grogginess:RemoveImmunitySource(i) end
    end)
end
local chifre_por, chifre_tirar = veloz("warly_horn", 1.15)

return
Buff("buff_warly_horn", MEIO_DIA, chifre_por, chifre_tirar),
Cafe("buff_warly_coffee", MEIO_DIA, 1.3),
Cafe("buff_warly_cafeaulait", TUNING.TOTAL_DAY_TIME, 1.2),
Buff("buff_warly_brilliance", MEIO_DIA,
    function(i, a)
        if a.components.planardamage ~= nil then a.components.planardamage:AddBonus(i, 15, "warly_spice") end
        if a.components.damagetypebonus ~= nil then a.components.damagetypebonus:AddBonus("shadow_aligned", i, 1.1, "warly_spice") end
        i._aobater = function(_, d)
            local t = d ~= nil and d.target or nil
            -- from_doattack deixa de fora o próprio clarão; o tempo faz um golpe em área valer um sorteio só
            if t == nil or not d.from_doattack or i._ultimo == GetTime() or t:HasAnyTag("wall", "structure") then return end
            i._ultimo = GetTime()
            if math.random() < CHANCE then
                a:DoTaskInTime(0, Clarao, t, t.Transform:GetWorldPosition())
            end
        end
        i:ListenForEvent("onhitother", i._aobater, a)
    end,
    function(i, a)
        if a.components.planardamage ~= nil then a.components.planardamage:RemoveBonus(i, "warly_spice") end
        if a.components.damagetypebonus ~= nil then a.components.damagetypebonus:RemoveBonus("shadow_aligned", i, "warly_spice") end
        i:RemoveEventCallback("onhitother", i._aobater, a)
    end, { "slingshot_aoe_fx", "purebrilliance_mark_hit_fx", "lunarplanttentacle" }),
Buff("buff_warly_horror", MEIO_DIA,
    function(i, a) -- a Casca de sombra fica em modmain.lua
        if a.components.planardefense ~= nil then a.components.planardefense:AddBonus(i, 10, "warly_spice") end
        if a.components.damagetyperesist ~= nil then a.components.damagetyperesist:AddResist("shadow_aligned", i, .9, "warly_spice") end
        a._warly_casca = true
    end,
    function(i, a)
        if a.components.planardefense ~= nil then a.components.planardefense:RemoveBonus(i, "warly_spice") end
        if a.components.damagetyperesist ~= nil then a.components.damagetyperesist:RemoveResist("shadow_aligned", i, "warly_spice") end
        a._warly_casca = nil
    end, { "shadow_shield1", "shadow_shield2", "shadow_shield3", "shadow_shield4", "shadow_shield5", "shadow_shield6", "shadowtentacle" }),
-- Os Gestalts são tratados em modmain.lua (IsEntityGestaltProtected).
Buff("buff_warly_lunepie", 240,
    function(i, a) if a.components.grogginess ~= nil then a.components.grogginess:AddImmunitySource(i) end end,
    function(i, a) if a.components.grogginess ~= nil then a.components.grogginess:RemoveImmunitySource(i) end end),
Buff("buff_warly_ickerjelly", 240,
    function(i, a)
        i._aoapanhar = function(_, data)
            local t = data ~= nil and data.attacker or nil
            if t == nil or t == a or t:HasTag("player") or not t:IsValid() or t.components.locomotor == nil then return end
            t.components.locomotor:SetExternalSpeedMultiplier(t, "warly_icker", .5)
            if t._warly_icker ~= nil then t._warly_icker:Cancel() end
            t._warly_icker = t:DoTaskInTime(4, function(x)
                x._warly_icker = nil
                x.components.locomotor:RemoveExternalSpeedMultiplier(x, "warly_icker")
            end)
        end
        i:ListenForEvent("attacked", i._aoapanhar, a)
    end,
    function(i, a) i:RemoveEventCallback("attacked", i._aoapanhar, a) end)

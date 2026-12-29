local U = {}
U.lang = 1 -- 1 en, 2 pt, 3 zh

function U.T(t) return t[U.lang] or t[1] end

function U.Has(inst, skill)
    local s = inst ~= nil and inst.prefab == "warly" and inst.components.skilltreeupdater or nil
    return s ~= nil and s:IsActivated(skill) == true
end

local function Alive(p)
    return p:IsValid() and not p:HasTag("playerghost") and not (p.components.health ~= nil and p.components.health:IsDead())
end

-- Algum Warly vivo com a habilidade (nil = qualquer Warly); com "perto", só a até "dist" daquela entidade.
function U.AnyWarly(skill, perto, dist)
    for _, p in ipairs(AllPlayers) do
        if (skill == nil and p.prefab == "warly" or skill ~= nil and U.Has(p, skill)) and Alive(p) and (perto == nil or p:IsNear(perto, dist)) then
            return p
        end
    end
end

-- Cozinheiro da vez. O teste das receitas do jogo não recebe quem está cozinhando.
U.chef = nil
function U.ChefHas(skill)
    if U.chef ~= nil then return U.Has(U.chef, skill) end
    return TheWorld ~= nil and not TheWorld.ismastersim and U.Has(ThePlayer, skill)
end

function U.WrapSave(inst, save, load)
    local s, l = inst.OnSave, inst.OnLoad
    inst.OnSave = function(i, data, ...) local r = s ~= nil and s(i, data, ...) or nil; save(i, data); return r end
    inst.OnLoad = function(i, data, ...) if l ~= nil then l(i, data, ...) end if data ~= nil then load(i, data) end end
end

return U

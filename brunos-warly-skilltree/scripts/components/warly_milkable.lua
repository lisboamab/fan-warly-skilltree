-- A etiqueta "warly_milked" avisa os jogadores que o animal ainda está descansando.
local function Atualizar(inst)
    local c = inst.components.warly_cooldowns
    local resta = c ~= nil and (c.fim.milk or 0) - GetTime() or 0
    inst:AddOrRemoveTag("warly_milked", resta > 0)
    if resta > 0 then inst:DoTaskInTime(math.min(resta + .1, 30), Atualizar) end
end
local M = Class(function(self, inst)
    self.inst = inst
    inst:DoTaskInTime(0, Atualizar) -- depois de carregar o mundo
end)
function M:Milk(doer, farta) -- Ordenha Farta: 2 leites e descanso menor
    local c = self.inst.components.warly_cooldowns
    if not (self.inst:HasTag("charged") or self.inst:HasTag("domesticated")) then return false end
    if c:Has("milk") then return false, "WARLY_MILKED" end
    c:Start("milk", TUNING.TOTAL_DAY_TIME * (farta and 2 or 3))
    Atualizar(self.inst)
    for _ = 1, farta and 2 or 1 do doer.components.inventory:GiveItem(SpawnPrefab("goatmilk"), nil, self.inst:GetPosition()) end
    return true
end
return M

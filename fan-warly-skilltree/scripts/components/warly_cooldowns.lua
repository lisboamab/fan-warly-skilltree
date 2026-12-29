-- Esperas que ficam salvas (ordenha, Receita da Maman).
local C = Class(function(self, inst) self.inst = inst; self.fim = {} end)
function C:Start(nome, t) self.fim[nome] = GetTime() + t end
function C:Has(nome) return (self.fim[nome] or 0) > GetTime() end
function C:LongUpdate(dt) for k, v in pairs(self.fim) do self.fim[k] = v - dt end end
function C:OnSave()
    local r = {}
    for k, v in pairs(self.fim) do if v > GetTime() then r[k] = v - GetTime() end end
    return next(r) ~= nil and { resta = r } or nil
end
function C:OnLoad(data) for k, v in pairs(data ~= nil and data.resta or {}) do self:Start(k, v) end end
return C

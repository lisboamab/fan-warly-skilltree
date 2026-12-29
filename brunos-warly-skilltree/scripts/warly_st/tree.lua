-- Árvore de habilidades: 30 habilidades, 8 cadeados.
local U = require("warly_st/util")
local TXT = require("warly_st/strings")

local Y = { 172, 133, 94, 55, 16 }
local TITLE_Y = Y[1] + 30
local G = 19 -- meia distância entre colunas
local CX = { travel = -204, spices = -110, table_ = -16, cafe = 78, ally = 182 }

local function RefreshPalate(inst)
    inst:DoTaskInTime(0, function()
        local m = inst.components.foodmemory
        if m == nil then return end
        local dia = TUNING.TOTAL_DAY_TIME
        local mult = TUNING.WARLY_SAME_OLD_MULTIPLIERS
        if U.Has(inst, "warly_palate_2") then
            m:SetDuration(dia)
            local novo = {}
            for i, v in ipairs(mult) do novo[i] = math.max(v, .5) end
            m:SetMultipliers(novo)
        else
            m:SetDuration(U.Has(inst, "warly_palate_1") and dia * 1.5 or TUNING.WARLY_SAME_OLD_COOLDOWN)
            m:SetMultipliers(mult)
        end
    end)
end

local function Build(FN)
    local S = {}
    local function add(id, grupo, x, linha, d)
        d = d or {}
        d.pos = { x, Y[linha] }
        d.group = grupo
        d.tags = d.tags or { grupo }
        d.title, d.desc = U.T(TXT.SKILLS[id][1]), U.T(TXT.SKILLS[id][2])
        d.icon = id
        S[id] = d
    end
    local function branchlock(id, grupo, x, linha)
        S[id] = {
            pos = { x, Y[linha] }, group = grupo, tags = { grupo, "lock" }, root = true,
            desc = U.T(TXT.LOCKS.BRANCH),
            lock_open = function(prefab, activated) return FN.CountTags(prefab, grupo, activated) >= 4 or nil end,
        }
    end

    local g, x = "warly_travel", CX.travel
    add("warly_stove_1", g, x - G, 1, { root = true, defaultfocus = true, connects = { "warly_stove_2" } })
    add("warly_stove_2", g, x - G, 2, { connects = { "warly_packup" } })
    add("warly_pouch_1", g, x + G, 1, { root = true, connects = { "warly_pouch_2" } })
    add("warly_pouch_2", g, x + G, 2, { connects = { "warly_packup" } })
    add("warly_packup", g, x, 3, { connects = { "warly_lunchbox" } })
    add("warly_lunchbox", g, x, 4, { connects = { "warly_extra_portion" } })
    add("warly_extra_portion", g, x, 5)

    g, x = "warly_spices", CX.spices
    add("warly_spice_yield", g, x, 1, { root = true, connects = { "warly_spice_time_1", "warly_spice_new" } })
    add("warly_spice_time_1", g, x - G, 2, { connects = { "warly_spice_time_2" } })
    add("warly_spice_time_2", g, x - G, 3, { connects = { "warly_spice_double" } })
    add("warly_spice_new", g, x + G, 2, { connects = { "warly_spice_hambat" } })
    add("warly_spice_hambat", g, x + G, 3, { connects = { "warly_spice_double" } })
    branchlock("warly_spices_lock", g, x, 4)
    add("warly_spice_double", g, x, 5, { locks = { "warly_spices_lock" } })

    g, x = "warly_table", CX.table_
    add("warly_palate_1", g, x - G, 1, { root = true, connects = { "warly_palate_2" }, onactivate = RefreshPalate, ondeactivate = RefreshPalate })
    add("warly_palate_2", g, x - G, 2, { connects = { "warly_favorites" }, onactivate = RefreshPalate, ondeactivate = RefreshPalate })
    add("warly_favorites", g, x - G, 3, { connects = { "warly_maman" } })
    add("warly_butcher_1", g, x + G, 1, { root = true, connects = { "warly_butcher_2" } })
    add("warly_butcher_2", g, x + G, 2, { connects = { "warly_seeds" } })
    add("warly_seeds", g, x + G, 3, { connects = { "warly_maman" } })
    branchlock("warly_table_lock", g, x, 4)
    add("warly_maman", g, x, 5, { locks = { "warly_table_lock" } })

    g, x = "warly_cafe", CX.cafe
    add("warly_milking", g, x - G, 1, { root = true, connects = { "warly_abundance" } })
    add("warly_abundance", g, x - G, 2, { connects = { "warly_home" } })
    add("warly_creamery", g, x + G, 1, { root = true, connects = { "warly_butter" } })
    add("warly_butter", g, x + G, 2, { connects = { "warly_cheese" } })
    add("warly_cheese", g, x + G, 3, { connects = { "warly_home" } })
    branchlock("warly_cafe_lock", g, x, 4)
    add("warly_home", g, x, 5, { locks = { "warly_cafe_lock" } })

    g, x = "allegiance", CX.ally
    S.warly_allegiance_lock_12 = {
        pos = { x, Y[1] }, group = g, tags = { g, "lock" }, root = true,
        desc = U.T(TXT.LOCKS.TWELVE),
        lock_open = function(prefab, activated) return FN.CountSkills(prefab, activated) >= 12 or nil end,
    }
    S.warly_lunar_lock_boss = FN.MakeCelestialChampionLock({ pos = { x - G, Y[2] } })
    S.warly_lunar_lock_side = FN.MakeNoShadowLock({ pos = { x - G, Y[3] } })
    S.warly_shadow_lock_boss = FN.MakeFuelWeaverLock({ pos = { x + G, Y[2] } })
    S.warly_shadow_lock_side = FN.MakeNoLunarLock({ pos = { x + G, Y[3] } })
    local function lado(l, px, favor, tag)
        add("warly_"..l.."_1", g, px, 4, {
            tags = { g, l, favor }, connects = { "warly_"..l.."_2" },
            locks = { "warly_allegiance_lock_12", "warly_"..l.."_lock_boss", "warly_"..l.."_lock_side" },
            onactivate = function(inst) inst:AddTag(tag) end,
            ondeactivate = function(inst) inst:RemoveTag(tag) end,
        })
        add("warly_"..l.."_2", g, px, 5, { tags = { g, l, favor } })
    end
    lado("lunar", x - G, "lunar_favor", "player_lunar_aligned")
    lado("shadow", x + G, "shadow_favor", "player_shadow_aligned")

    return S, {
        { "warly_travel", { CX.travel, TITLE_Y } }, { "warly_spices", { CX.spices, TITLE_Y } },
        { "warly_table", { CX.table_, TITLE_Y } }, { "warly_cafe", { CX.cafe, TITLE_Y } },
        { "allegiance", { CX.ally, TITLE_Y } },
    }
end

return Build

-- Generated dark-fantasy artwork. The default paths support local Studio
-- previews after tools/install_artwork.py copies the optimized images into
-- Studio's content folder. For a published game, replace these paths with
-- uploaded rbxassetid:// URLs (or override individual slots in Assets.luau).

local ROOT = "rbxasset://IdleKingdom/optimized/"

local ArtAssets = {
	Root = ROOT,
	Backdrop = ROOT .. "scenes/backdrop.jpg",
	Mist = ROOT .. "effects/mist.png",
	Chest = ROOT .. "items/chest.png",
	Pictures = { keep = {}, building = {}, holding = {} },
	Icons = {},
	ItemTypes = {},
	Foes = {},
}

for level = 1, 8 do
	ArtAssets.Pictures.keep[level] = ROOT .. string.format("scenes/keep-%02d.jpg", level)
end

for _, key in { "lumbercamp", "quarry", "farm", "mine", "storehouse", "granary", "cellar", "walls", "towers" } do
	ArtAssets.Pictures.building[key] = ROOT .. "scenes/building-" .. key .. ".jpg"
end

for _, key in { "field", "mill", "tavern", "smithy", "quarry", "tollbridge", "markethall", "glassworks", "mint" } do
	local filename = if key == "quarry" then "building-quarry" else "holding-" .. key
	ArtAssets.Pictures.holding[key] = ROOT .. "scenes/" .. filename .. ".jpg"
end

for _, key in { "axe", "bow", "chest", "elk", "griffin", "halberd", "hammer", "horse", "mace", "mail", "mule", "nightmare", "plate", "pony", "robe", "salamander", "spear", "staff", "sword", "tunic", "warhorse" } do
	ArtAssets.ItemTypes[key] = ROOT .. "items/" .. key .. ".png"
end

for stage = 1, 20 do
	ArtAssets.Foes[stage] = ROOT .. string.format("portraits/foe-%02d.jpg", stage)
end

local iconFiles = {
	Keep = "keep",
	Estate = "estate",
	Holdings = "holdings",
	Research = "research",
	Bank = "bank",
	Bounties = "bounties",
	Festival = "festival",
	Quests = "quests",
	Foes = "foes",
	Expeditions = "expeditions",
	Rankings = "rankings",
	["War Chronicle"] = "war-chronicle",
	Warband = "warband",
	Barracks = "barracks",
	Inventory = "inventory",
	["Relic Hall"] = "relic-hall",
	Market = "market",
	["Royal Pass"] = "royal-pass",
	Shop = "shop",
	Profile = "profile",
	Rebirth = "rebirth",
	Mail = "mail",
	Skills = "skills",
	Pass = "pass",
	gold = "gold",
	crowns = "crowns",
	energy = "energy",
	stamina = "stamina",
	health = "health",
	xp = "xp",
	soldier = "soldier",
	warn = "warn",
	-- Aliases used by gear, rewards and toast messages.
	Weapon = "items/sword",
	Armor = "profile",
	Mount = "items/horse",
	scroll = "bounties",
	chest = "items/chest",
}

for key, filename in iconFiles do
	local folder = if string.sub(filename, 1, 6) == "items/" then "" else "icons/"
	ArtAssets.Icons[key] = ROOT .. folder .. filename .. ".png"
end

return ArtAssets

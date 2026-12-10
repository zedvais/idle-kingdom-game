-- Painted icons in place of emoji. Emoji look cartoony and differ per
-- device, so every emoji the game writes into a label is swapped for the
-- painted icon from the image sheets (Assets.Sheets):
--
--   * a label that holds only an emoji gets the icon in its place;
--   * a label with words and emoji (swords + "ATTACK") keeps its words and
--     gets the icon inline, where the emoji was.
--
-- Glyphs.watch(playerGui) turns this on for every label in the game.
-- Until a sheet's id is pasted into Assets.Sheets, its emoji stay as
-- they are. A label with the attribute NoGlyph = true is left alone.

local TextService = game:GetService("TextService")

local Assets = require(script.Parent:WaitForChild("Assets"))

local Glyphs = {}

-- Emoji (first code point) -> icon name (icon:<name> in AtlasMap).
local EMOJI = {
	[0x2694] = "swords",
	[0x1F5E1] = "dagger",
	[0x1F4EF] = "dagger",
	[0x1F6E1] = "shield",
	[0x1F4B0] = "coin",
	[0x1F4B5] = "coin",
	[0x2714] = "check",
	[0x2B50] = "star",
	[0x1F31F] = "star",
	[0x2726] = "sparkle",
	[0x2728] = "sparkle",
	[0x1F512] = "lock",
	[0x1F513] = "unlock",
	[0x1F451] = "crown",
	[0x1F381] = "chest",
	[0x1F4E6] = "chest",
	[0x26A1] = "bolt",
	[0x1F4DC] = "scroll",
	[0x1F4DD] = "scroll",
	[0x1F4F0] = "scroll",
	[0x1F482] = "helmet",
	[0x1F3F0] = "castle",
	[0x2764] = "heart",
	[0x1F494] = "brokenHeart",
	[0x2696] = "scales",
	[0x1F5FA] = "map",
	[0x1F465] = "people",
	[0x1F9D4] = "person",
	[0x1F6B6] = "person",
	[0x1F9D9] = "mage",
	[0x1F575] = "spy",
	[0x1F409] = "foe",
	[0x1F479] = "foe",
	[0x1F9B9] = "foe",
	[0x1F480] = "skull",
	[0x1F3F9] = "bow",
	[0x1F33E] = "wheat",
	[0x1F33D] = "wheat",
	[0x1F35E] = "wheat",
	[0x1F4D6] = "book",
	[0x1F4D8] = "book",
	[0x1F4D2] = "book",
	[0x1F4DA] = "books",
	[0x1F40E] = "horseshoe",
	[0x1F3C7] = "horseshoe",
	[0x1F3E0] = "house",
	[0x1F3E1] = "house",
	[0x1F3C5] = "medal",
	[0x1F396] = "medal",
	[0x1F947] = "medal",
	[0x1F948] = "medalSilver",
	[0x1F949] = "medalBronze",
	[0x1F332] = "tree",
	[0x1F525] = "flame",
	[0x1F30B] = "flame",
	[0x1F3C6] = "trophy",
	[0x2B06] = "up",
	[0x2B07] = "down",
	[0x27A1] = "right",
	[0x2B05] = "left",
	[0x23F3] = "hourglass",
	[0x231B] = "hourglass",
	[0x23F1] = "hourglass",
	[0x1F552] = "hourglass",
	[0x1F6A9] = "flag",
	[0x1F54A] = "whiteFlag",
	[0x1F4AA] = "dumbbell",
	[0x1F3CB] = "dumbbell",
	[0x1F3FA] = "urn",
	[0x1F3AA] = "bunting",
	[0x26F0] = "stone",
	[0x1F531] = "trident",
	[0x1F40F] = "ram",
	[0x1F3E6] = "bank",
	[0x1F39F] = "ticket",
	[0x1F392] = "bag",
	[0x26D3] = "chain",
	[0x26CF] = "pick",
	[0x1F6A7] = "hammer",
	[0x1F528] = "hammer",
	[0x1F3D7] = "hammer",
	[0x1F56F] = "candle",
	[0x1F52E] = "orb",
	[0x1F50E] = "magnifier",
	[0x1F4A4] = "sleep",
	[0x1F319] = "sleep",
	[0x1F3F7] = "tag",
	[0x1F3D5] = "campfire",
	[0x2709] = "envelope",
	[0x26D1] = "cross",
	[0x1F915] = "cross",
	[0x26A0] = "warn",
	[0x2699] = "cog",
	[0x1F5D1] = "trash",
	[0x1F52D] = "spyglass",
	[0x1F504] = "refresh",
	[0x1F4C5] = "calendar",
	[0x1F48E] = "gem",
	[0x1F441] = "eye",
	[0x1F3AF] = "target",
	[0x1F940] = "flower",
	[0x1F7E9] = "squareGreen",
	[0x1F7E8] = "squareYellow",
	[0x1F7E6] = "squareBlue",
}
Glyphs.Emoji = EMOJI

-- Code points that only change the emoji before them (variation
-- selectors, joiners, skin tones).
local function isModifier(cp: number): boolean
	return cp == 0xFE0F or cp == 0xFE0E or cp == 0x200D or (cp >= 0x1F3FB and cp <= 0x1F3FF)
end

---------------------------------------------------------------------------
-- One icon
---------------------------------------------------------------------------

-- True when the painted icon `key` can be shown (its sheet is uploaded).
function Glyphs.has(key: string): boolean
	return Assets.atlas("icon:" .. key) ~= nil
end

-- Puts painted icon `key` in `holder`, filling it. Returns the parts
-- (one ImageLabel) and no strokes.
function Glyphs.draw(holder: GuiObject, key: string, z: number?)
	local entry = Assets.atlas("icon:" .. key)
	if not entry then
		return {}, {}
	end
	local image = Assets.show(holder, entry, false, "Icon")
	image.ZIndex = z or holder.ZIndex
	image:SetAttribute("Alpha", 0)
	return { image }, {}
end

-- A standalone icon (for code that wants an icon, not a label).
function Glyphs.icon(parent: Instance, key: string, size: number, position: UDim2, z: number?): Frame
	local frame = Instance.new("Frame")
	frame.Name = "Glyph"
	frame.BackgroundTransparency = 1
	frame.Size = UDim2.fromOffset(size, size)
	frame.Position = position
	frame.ZIndex = z or 1
	frame.Parent = parent
	Glyphs.draw(frame, key, frame.ZIndex)
	return frame
end

---------------------------------------------------------------------------
-- Swapping emoji in labels
---------------------------------------------------------------------------

-- Splits text into pieces: { text = "..." } and { key = "..." }.
-- Returns nil when there is no emoji with a drawing.
local function split(text: string)
	if not string.find(text, "[\226-\240]") then
		return nil
	end
	local pieces = {}
	local found = false
	local buffer = {}
	local skipping = false
	if not utf8.len(text) then
		return nil -- not valid UTF-8: leave it alone
	end
	for _, cp in utf8.codes(text) do
		local key = EMOJI[cp]
		if key and not Glyphs.has(key) then
			key = nil
		end
		if key then
			if #buffer > 0 then
				table.insert(pieces, { text = table.concat(buffer) })
				buffer = {}
			end
			table.insert(pieces, { key = key })
			found = true
			skipping = true
		elseif isModifier(cp) then
			if not skipping then
				table.insert(buffer, utf8.char(cp))
			end
		else
			skipping = false
			table.insert(buffer, utf8.char(cp))
		end
	end
	if #buffer > 0 then
		table.insert(pieces, { text = table.concat(buffer) })
	end
	return if found then pieces else nil
end
Glyphs.split = split

local function stripTags(text: string): string
	return (string.gsub(text, "<[^>]->", ""))
end

local states = setmetatable({}, { __mode = "k" })

local function clearLayer(state)
	if state.layer then
		state.layer:Destroy()
		state.layer = nil
	end
	state.glyphs = nil
end

local function syncAlpha(label: TextLabel, state)
	if not state.layer then
		return
	end
	local t = label.TextTransparency
	for _, glyph in state.glyphs do
		for _, part in glyph.parts do
			local base = part:GetAttribute("Alpha") or 0
			if part:IsA("ImageLabel") then
				part.ImageTransparency = t
			elseif part:IsA("TextLabel") then
				part.TextTransparency = t
			elseif base < 1 then
				part.BackgroundTransparency = base + (1 - base) * t
			end
		end
		for _, entry in glyph.strokes do
			entry.stroke.Transparency = t
		end
	end
end

local function textSizeOf(text: string, size: number, font: Enum.Font): Vector2
	local ok, result = pcall(TextService.GetTextSize, TextService, text, size, font, Vector2.new(100000, 100000))
	return if ok then result else Vector2.new(#text * size * 0.55, size)
end

local function padding(label: GuiObject): (number, number, number, number)
	local pad = label:FindFirstChildOfClass("UIPadding")
	if not pad then
		return 0, 0, 0, 0
	end
	local size = label.AbsoluteSize
	return pad.PaddingLeft.Scale * size.X + pad.PaddingLeft.Offset,
		pad.PaddingRight.Scale * size.X + pad.PaddingRight.Offset,
		pad.PaddingTop.Scale * size.Y + pad.PaddingTop.Offset,
		pad.PaddingBottom.Scale * size.Y + pad.PaddingBottom.Offset
end

local function fontOf(label: TextLabel): Enum.Font
	local font = label.Font
	if font == Enum.Font.Unknown then
		return Enum.Font.GothamBold
	end
	return font
end

-- Places inline icons where their placeholders sit in the text.
local function layoutInline(label: TextLabel, state)
	if not state.layer or not state.glyphs then
		return
	end
	local font = fontOf(label)
	local ref = math.max(label.TextSize, 8)
	local plain = stripTags(label.Text)
	local lines = string.split(plain, "\n")
	local lineHeight = textSizeOf("Ag", ref, font).Y
	local bounds = label.TextBounds
	local k = 1
	if bounds.Y > 0 and lineHeight > 0 then
		local fromHeight = bounds.Y / (#lines * lineHeight)
		if label.TextScaled or fromHeight < 0.95 then
			k = fromHeight
		elseif fromHeight > 1.3 then
			k = 1 -- wrapped onto more lines; keep the set size
		end
	end
	local l, r, t, b = padding(label)
	local width = label.AbsoluteSize.X - l - r
	local height = label.AbsoluteSize.Y - t - b
	local blockHeight = if bounds.Y > 0 then bounds.Y else #lines * lineHeight * k
	local top = 0
	if label.TextYAlignment == Enum.TextYAlignment.Center then
		top = (height - blockHeight) / 2
	elseif label.TextYAlignment == Enum.TextYAlignment.Bottom then
		top = height - blockHeight
	end
	local rowHeight = blockHeight / #lines
	local size = math.floor(ref * k * 1.05 + 0.5)
	for _, glyph in state.glyphs do
		local line = lines[glyph.line] or ""
		local lineWidth = math.min(textSizeOf(line, ref, font).X * k, width)
		local start = 0
		if label.TextXAlignment == Enum.TextXAlignment.Center then
			start = (width - lineWidth) / 2
		elseif label.TextXAlignment == Enum.TextXAlignment.Right then
			start = width - lineWidth
		end
		local before = textSizeOf(string.sub(line, 1, glyph.offset), ref, font).X * k
		local x = start + before + glyph.room * k / 2
		local y = top + (glyph.line - 0.5) * rowHeight
		glyph.frame.Size = UDim2.fromOffset(size, size)
		glyph.frame.Position = UDim2.fromOffset(math.floor(x + 0.5), math.floor(y + 0.5))
	end
end

local function newGlyphFrame(state, label: TextLabel, key: string)
	local frame = Instance.new("Frame")
	frame.Name = "Glyph"
	frame.BackgroundTransparency = 1
	frame.AnchorPoint = Vector2.new(0.5, 0.5)
	frame.ZIndex = label.ZIndex + 1
	frame.Parent = state.layer
	local parts, strokes = Glyphs.draw(frame, key, label.ZIndex + 1)
	return { frame = frame, parts = parts, strokes = strokes, key = key }
end

local function newLayer(label: TextLabel)
	local layer = Instance.new("Frame")
	layer.Name = "GlyphLayer"
	layer.BackgroundTransparency = 1
	layer.Size = UDim2.fromScale(1, 1)
	layer.ZIndex = label.ZIndex
	layer.Parent = label
	return layer
end

local function process(label: TextLabel)
	local state = states[label]
	if not state or state.writing then
		return
	end
	local raw = label.Text
	if raw == state.shown then
		return -- our own text, already laid out
	end
	local pieces = split(raw)
	if not pieces then
		clearLayer(state)
		state.shown = nil
		return
	end
	if raw == state.raw and state.layer and state.shownText then
		-- the game wrote the same text again: put our version back
		state.writing = true
		label.Text = state.shownText
		state.shown = state.shownText
		state.writing = false
		return
	end
	state.raw = raw

	local onlyIcons = true
	for _, piece in pieces do
		if piece.text and string.match(stripTags(piece.text), "%S") then
			onlyIcons = false
			break
		end
	end

	clearLayer(state)
	state.layer = newLayer(label)
	state.glyphs = {}

	if onlyIcons and label.AutomaticSize == Enum.AutomaticSize.None then
		-- Icon only: the drawing fills the label like the emoji did.
		local keys = {}
		for _, piece in pieces do
			if piece.key then
				table.insert(keys, piece.key)
			end
		end
		local count = #keys
		for index, key in keys do
			local glyph = newGlyphFrame(state, label, key)
			local frame = glyph.frame
			local ratio = Instance.new("UIAspectRatioConstraint")
			ratio.AspectRatio = 1
			ratio.Parent = frame
			local xa = if label.TextXAlignment == Enum.TextXAlignment.Left then 0 elseif label.TextXAlignment == Enum.TextXAlignment.Right then 1 else 0.5
			local ya = if label.TextYAlignment == Enum.TextYAlignment.Top then 0 elseif label.TextYAlignment == Enum.TextYAlignment.Bottom then 1 else 0.5
			if count > 1 then
				frame.AnchorPoint = Vector2.new(0.5, ya)
				frame.Size = UDim2.fromScale(1 / count, 1)
				frame.Position = UDim2.fromScale((index - 0.5) / count, ya)
			else
				frame.AnchorPoint = Vector2.new(xa, ya)
				frame.Size = UDim2.fromScale(1, 1)
				frame.Position = UDim2.fromScale(xa, ya)
			end
			if not label.TextScaled then
				local limit = Instance.new("UISizeConstraint")
				limit.MaxSize = Vector2.new(label.TextSize * 1.15, label.TextSize * 1.15)
				limit.Parent = frame
				glyph.limit = limit
			end
			table.insert(state.glyphs, glyph)
		end
		state.mode = "icon"
		state.shownText = ""
	else
		-- Words and icons: each icon leaves room (spaces) in the text.
		local font = fontOf(label)
		local ref = math.max(label.TextSize, 8)
		local spaceWidth = math.max(1, (textSizeOf("a  a", ref, font).X - textSizeOf("aa", ref, font).X) / 2)
		local spaces = math.max(1, math.ceil(ref * 1.15 / spaceWidth))
		local filler = string.rep(" ", spaces)
		local room = spaces * spaceWidth
		local out = {}
		local plainSoFar = ""
		for _, piece in pieces do
			if piece.key then
				local lines = string.split(plainSoFar, "\n")
				local glyph = newGlyphFrame(state, label, piece.key)
				glyph.line = #lines
				glyph.offset = #lines[#lines]
				glyph.room = room
				table.insert(state.glyphs, glyph)
				table.insert(out, filler)
				plainSoFar ..= filler
			else
				table.insert(out, piece.text)
				plainSoFar ..= stripTags(piece.text)
			end
		end
		state.mode = "inline"
		state.shownText = table.concat(out)
	end

	state.writing = true
	label.Text = state.shownText
	state.shown = state.shownText
	state.writing = false
	syncAlpha(label, state)
	if state.mode == "inline" then
		layoutInline(label, state)
	end
end

local function relayout(label: TextLabel)
	local state = states[label]
	if not state or not state.layer then
		return
	end
	if state.mode == "inline" then
		layoutInline(label, state)
	elseif state.glyphs then
		for _, glyph in state.glyphs do
			if glyph.limit then
				glyph.limit.MaxSize = Vector2.new(label.TextSize * 1.15, label.TextSize * 1.15)
			end
		end
	end
end

local function syncZ(label: TextLabel)
	local state = states[label]
	if not state or not state.layer then
		return
	end
	state.layer.ZIndex = label.ZIndex
	for _, glyph in state.glyphs do
		glyph.frame.ZIndex = label.ZIndex + 1
		for _, part in glyph.parts do
			part.ZIndex = label.ZIndex + 1
		end
	end
end

-- Starts swapping emoji in one label (and keeps doing it when its text
-- changes).
function Glyphs.attach(label: TextLabel)
	if states[label] or label:GetAttribute("NoGlyph") then
		return
	end
	local state = {}
	states[label] = state
	label:GetPropertyChangedSignal("Text"):Connect(function()
		process(label)
	end)
	label:GetPropertyChangedSignal("TextTransparency"):Connect(function()
		syncAlpha(label, state)
	end)
	label:GetPropertyChangedSignal("ZIndex"):Connect(function()
		syncZ(label)
	end)
	local pending = false
	local function later()
		if pending or state.mode ~= "inline" and state.mode ~= "icon" then
			return
		end
		pending = true
		task.defer(function()
			pending = false
			relayout(label)
		end)
	end
	label:GetPropertyChangedSignal("TextBounds"):Connect(later)
	label:GetPropertyChangedSignal("AbsoluteSize"):Connect(later)
	label:GetPropertyChangedSignal("TextSize"):Connect(later)
	process(label)
end

-- Turns the swap on for every label under `root`, now and later.
function Glyphs.watch(root: Instance)
	local function consider(object: Instance)
		if (object:IsA("TextLabel") or object:IsA("TextButton")) and not object:GetAttribute("NoGlyph") then
			Glyphs.attach(object :: TextLabel)
		end
	end
	for _, object in root:GetDescendants() do
		consider(object)
	end
	root.DescendantAdded:Connect(consider)
end

return Glyphs

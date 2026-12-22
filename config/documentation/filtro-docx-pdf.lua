-- Filtro per la conversione DOCX -> PDF con pandoc:
-- - rimuove l'intestazione "Sommario" del campo TOC di Word e il suo
--   segnaposto ("Indice non ancora generato..."), perché il sommario lo
--   genera pandoc;
-- - toglie i prefissi "Tabella x.y:" e "Figura x.y:" dalle didascalie,
--   perché pandoc aggiunge già la numerazione.

local function testo(inlines)
  return pandoc.utils.stringify(inlines)
end

function Pandoc(doc)
  local blocchi = {}
  local salta = false
  for _, b in ipairs(doc.blocks) do
    if b.t == "Header" and testo(b.content) == "Sommario" then
      salta = true
    elseif salta and testo(b.content):find("^Indice") then
      salta = false
    else
      salta = false
      table.insert(blocchi, b)
    end
  end
  doc.blocks = blocchi
  return doc
end

function Table(t)
  if t.caption then
    local s = testo(t.caption)
    s = s:gsub("^Tabella %d+%.%d+: ", "")
    if t.caption.long then
      t.caption.long = { pandoc.Plain{ pandoc.Str(s) } }
    else
      t.caption = { pandoc.Str(s) }
    end
    return t
  end
end

function Figure(f)
  local s = testo(f.caption)
  s = s:gsub("^Figura %d+%.%d+: ", "")
  f.caption = { pandoc.Str(s) }
  return f
end

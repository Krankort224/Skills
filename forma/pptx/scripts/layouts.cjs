// Native wide-screen layouts. Define each once, on first use.
const fs = require('node:fs')
const path = require('node:path')
const PptxGenJS = require('pptxgenjs')
const JSZip = require('jszip')

function readPreset(name) {
  const file = /^(academic|corporate|minimal|technical)$/.test(name)
    ? path.join(__dirname, '../assets/presets', name + '.md') : name
  const md = fs.readFileSync(file, 'utf8').replaceAll('\r\n', '\n')
  const sections = md.trim().split(/^## (.+)\n/gm)
  const titles = sections.filter((_, i) => i % 2).join('|')
  if (!/^# [^\n]+\n\nStatus: ready$/.test(sections[0].trim()) || md.split('Status: ').length !== 2 ||
      md.split('```').length !== 3 || sections.some(s => !s.trim()) ||
      titles !== 'Purpose|Semantic roles|Composition|Adaptation|Dependencies|Provenance|Preview|Parameters') {
    throw Error('Review status, sections and JSON block before use')
  }
  const block = sections.at(-1).trim().match(/^[^\x60]*```json\n([\s\S]*?)\n```$/)
  if (!block) throw Error('Expected one JSON parameter block')
  const p = JSON.parse(block[1])
  // The profile has only scalar fields. JSON.parse alone would silently discard earlier duplicate keys.
  if (block[1].match(/"\s*:/g)?.length !== Object.keys(p).length) throw Error('Duplicate preset key')
  const colors = 'ink accent paper muted grid component reverse'.split(' ')
  const points = 'title hero body label note total table category value'.split(' ')
  const spacing = 'margin top gutter footer padding rowHeight tableY chartY chartHeight'.split(' ')
  if (Object.keys(p).length !== colors.length + points.length + spacing.length + 3 ||
      !colors.every(k => typeof p[k] === 'string' && /^[0-9a-f]{6}$/i.test(p[k])) ||
      !points.every(k => Number.isFinite(p[k]) && p[k] >= 8 && p[k] <= 90) ||
      !spacing.every(k => Number.isFinite(p[k]) && p[k] > 0 && p[k] < 7.5) ||
      !Number.isInteger(p.barGap) || p.barGap < 1 || p.barGap > 500 ||
      ![p.font, p.headingFont].every(f => typeof f === 'string' && f.trim() && /^[\p{L}\p{N} ._-]{1,80}$/u.test(f))) {
    throw Error('Invalid PPTX preset')
  }
  if (2 * p.margin + 2 * (p.gutter + .3) >= 13.333 || p.top + 1.59 > Math.min(p.chartY, p.tableY) ||
      Math.max(p.tableY + 4 * p.rowHeight, p.chartY + p.chartHeight) > p.footer || p.footer + .38 > 7.5) {
    throw Error('Preset regions overlap or exceed the slide')
  }
  return p
}

function createDeck(preset = 'technical') {
  const p = readPreset(preset)
  const ppt = new PptxGenJS()
  ppt.layout = 'LAYOUT_WIDE'
  ppt.theme = {headFontFace: p.headingFont, bodyFontFace: p.font, lang: 'ru-RU'}
  ppt.author = 'Forma'
  const width = 13.333 - 2 * p.margin
  const half = (width - p.gutter) / 2
  const text = (name, y, h, fontSize, color = p.ink, extra = {}) => ({
    name, objectName: 'Forma.' + name, type: 'body', x: p.margin, y, w: width, h, fontFace: p.font, fontSize, color,
    margin: 0, align: 'left', valign: 'middle', lang: 'ru-RU', ...extra,
  })
  const heading = (y = p.top, h = .8, size = p.title) =>
    text('heading', y, h, size, p.ink, {type: 'title', bold: true, fontFace: p.headingFont})
  const detail = (size = p.body) => text('detail', p.top + .87, .72, size, p.accent)
  const column = (side, x) => [
    text(side, 2.15, .8, p.label, p.accent, {x, w: half, bold: true}),
    text(side + 'Text', 3.1, 2.65, p.body, p.ink, {x, w: half, valign: 'top'}),
  ]
  const roles = {
    Title: [heading(2.1, 1.75, p.hero), text('detail', 4.03, 1, p.body, p.accent)],
    Section: [heading(3.02, 1.45, p.hero), text('detail', 2.1, .62, p.label, p.accent, {bold: true})],
    Statement: [heading(), text('detail', 2, 2.36, p.hero, p.accent, {bold: true}),
      text('evidence', 4.6, 1.26, p.body)],
    Comparison: [heading(), ...column('left', p.margin), ...column('right', p.margin + half + p.gutter)],
    Table: [heading(), detail(p.total)],
    Figure: [heading(), text('detail', 5.72, .86, p.label, p.muted)],
    Chart: [heading(), detail()],
    Summary: [heading(), ...['finding', 'basis', 'action'].map((role, i) =>
      text(role, 1.65 + i * 1.55, 1.23, p.body, i ? p.ink : p.accent, {bold: i === 0}))],
  }
  const frames = {
    Table: {x: p.margin, y: p.tableY, w: width, h: 4 * p.rowHeight},
    Chart: {x: p.margin, y: p.chartY, w: width, h: p.chartHeight},
    Figure: {x: p.margin, y: 1.45, w: width, h: 4},
  }
  const used = new Set()
  function page(layout, fields, exhibit) {
    if (!Object.hasOwn(roles, layout)) throw Error('Unknown layout ' + layout)
    if (frames[layout] && !exhibit) throw Error('Missing exhibit for ' + layout)
    const slots = [...roles[layout], text('source', p.footer, .38, p.note, p.muted, {italic: true})]
    if (!used.has(layout)) {
      ppt.defineSlideMaster({title: layout, background: {color: p.paper},
        objects: slots.map(options => ({placeholder: {options}}))})
      used.add(layout)
    }
    const slide = ppt.addSlide({masterName: layout})
    for (const {name} of slots) {
      if (name === 'source') {
        if (fields.notes) slide.addNotes([fields.notes])
        if (exhibit) exhibit(slide, {...frames[layout]})
      }
      if (fields[name] == null) throw Error('Missing ' + layout + ' field ' + name)
      slide.addText(fields[name], {placeholder: name})
    }
    return slide
  }
  async function save(file, prepare) {
    const zip = await JSZip.loadAsync(await ppt.write({outputType: 'nodebuffer'}))
    // Keep the editable theme's first accent in sync with the explicit slide colors.
    const theme = 'ppt/theme/theme1.xml'
    const palette = await zip.file(theme).async('string')
    const primary = /<a:accent1><a:srgbClr val="[0-9a-f]{6}"\/><\/a:accent1>/i
    if (!primary.test(palette)) throw Error('Unexpected theme color scheme')
    const colors = palette.replace(primary, `<a:accent1><a:srgbClr val="${p.accent}"/></a:accent1>`)
    zip.file(theme, colors)
    // PowerPoint 16 can reject a notes master sharing the slide master's theme.
    // Keep the schema order below and give the generated notes their own part.
    const notes = 'ppt/notesMasters/_rels/notesMaster1.xml.rels'
    const notesLinks = await zip.file(notes).async('string')
    if (!notesLinks.includes('Target="../theme/theme1.xml"') || zip.file('ppt/theme/theme2.xml')) {
      throw Error('Unexpected notes master theme in generated presentation')
    }
    zip.file('ppt/theme/theme2.xml', colors)
    zip.file(notes, notesLinks.replace('Target="../theme/theme1.xml"', 'Target="../theme/theme2.xml"'))
    // PptxGenJS 4.0.1 declares extra masters and puts the notes list after the slides.
    const types = '[Content_Types].xml'
    zip.file(types, (await zip.file(types).async('string')).replace(
      /<Override PartName="\/(ppt\/slideMasters\/slideMaster\d+\.xml)"[^>]*\/>/g,
      (entry, member) => zip.file(member) ? entry : '').replace('</Types>',
        '<Override PartName="/ppt/theme/theme2.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/></Types>'))
    const main = 'ppt/presentation.xml'
    const xml = await zip.file(main).async('string')
    zip.file(main, xml.replace(
      /(<p:sldIdLst>.*?<\/p:sldIdLst>)\s*(<p:notesMasterIdLst>.*?<\/p:notesMasterIdLst>)/s, '$2$1'))
    if (prepare) await prepare(zip)
    fs.writeFileSync(file, await zip.generateAsync({type: 'nodebuffer', compression: 'DEFLATE'}), {flag: 'wx'})
  }
  return {ppt, p, width, page, save}
}

module.exports = createDeck

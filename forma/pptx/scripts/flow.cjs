// Synthetic native PPTX fixture. Values come from a separately checked schedule.
const fs = require('node:fs')
const path = require('node:path')
const PptxGenJS = require('pptxgenjs')
const JSZip = require('jszip')

// Only for the single, known A1:B5 fixture emitted by pptxgenjs 4.0.1.
// The default export can contain a detached table with a trailing apostrophe.
async function normalizeWorkbook(zip, values) {
  const [file] = zip.file(/^ppt\/embeddings\/[^/]+\.xlsx$/)
  const book = await JSZip.loadAsync(await file.async('nodebuffer'))
  const text = name => book.file(name).async('string')
  const table = 'xl/tables/table1.xml'
  const sheet = 'xl/worksheets/sheet1.xml'
  const strings = 'xl/sharedStrings.xml'
  const styles = 'xl/styles.xml'
  let xml = await text(sheet)
  const rels = await text('xl/worksheets/_rels/sheet1.xml.rels')
  if (!xml.includes('<dimension ref="A1:B5"') || !rels.includes('Id="rId1"') ||
      !rels.includes('Target="../tables/table1.xml"')) throw Error('Unexpected chart workbook')
  book.file(table, (await text(table)).replace(`ref="A1:B5'"`, 'ref="A1:B5"')
    .replace('name="Column1"', 'name="Участок"'))
  book.file(strings, (await text(strings)).replace('<t xml:space="preserve"></t>', '<t>Участок</t>'))
  // pptxgenjs can serialize a zero as an empty cell while the chart cache retains 0.
  values.forEach((value, i) => {
    if (value !== 0) return
    const start = '<c r="B' + (i + 2) + '"><v>'
    xml = xml.replace(start + '</v>', start + '0</v>')
    if (!xml.includes(start + '0</v>')) throw Error('Unexpected zero cell in chart workbook')
  })
  if (!xml.includes('<tableParts')) {
    xml = xml.replace('</worksheet>',
      '<tableParts count="1"><tablePart r:id="rId1"/></tableParts></worksheet>')
  }
  book.file(sheet, xml)
  const style = await text(styles)
  if (!style.includes('<cellXfs')) {
    const xf = 'numFmtId="0" fontId="0" fillId="0" borderId="0"'
    const defaults = '<cellStyleXfs count="1"><xf ' + xf + '/></cellStyleXfs>' +
      '<cellXfs count="1"><xf ' + xf + ' xfId="0"/></cellXfs>' +
      '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
    book.file(styles, style.replace('<dxfs', defaults + '<dxfs'))
  }
  zip.file(file.name, await book.generateAsync({type: 'nodebuffer', compression: 'DEFLATE'}))
}

async function flow(file, values, total, revision, preset = 'technical', testLink = false) {
  if (values.length !== 3 || ![...values, total, revision].every(Number.isSafeInteger) ||
      values.some(v => v < 0) || total !== values.reduce((a, b) => a + b) ||
      total <= 0 || revision < 1) throw Error('Expected three nonnegative flows, their positive sum and revision')
  if (!/^(technical|corporate|academic|minimal)$/.test(preset)) throw Error('Unknown preset')
  const md = fs.readFileSync(path.join(__dirname, '../assets/presets', preset + '.md'), 'utf8')
  const {font, ink, accent, paper, title, margin} = JSON.parse(md.split('```json')[1].split('```')[0])
  const ppt = new PptxGenJS()
  ppt.layout = 'LAYOUT_WIDE'
  ppt.theme = {headFontFace: font, bodyFontFace: font, lang: 'ru-RU'}
  ppt.author = 'Forma'
  ppt.title = 'Расход воздуха в системе П1'
  const width = 13.333 - 2 * margin
  const box = (y, h, size, color = ink) => ({
    x: margin, y, w: width, h, fontFace: font, fontSize: size, color,
    margin: 0, align: 'left', valign: 'middle', lang: 'ru-RU',
  })
  const slot = (name, type, style) => ({placeholder: {options: {name, type, ...style}}})
  const page = (layout, heading, subtitle, cue) => {
    ppt.defineSlideMaster({title: layout, background: {color: paper}, objects: [
      slot('heading', 'title', {...box(.42, .72, title), bold: true}),
      slot('detail', 'body', box(1.27, .65, layout === 'Summary' ? 28 : 20, accent)),
      slot('source', 'body', {...box(6.86, .3, 11), italic: true}),
    ]})
    const slide = ppt.addSlide({masterName: layout})
    slide.addText(heading, {placeholder: 'heading'})
    slide.addText(subtitle, {placeholder: 'detail'})
    slide.addNotes([cue + ' Источник данных — расчётная ведомость, лист «Расчёт», A1:A3 и A5.'])
    return slide
  }
  const footer = slide => slide.addText(
    'Расчётная ведомость по вентиляции, редакция ' + revision, {placeholder: 'source'})
  const labels = values.map((_, i) => 'Ветвь ' + (i + 1))
  const summary = page('Summary', ppt.title, [
    {text: 'Всего ', options: {bold: true}},
    {text: String(total), options: {bold: true, color: ink}},
    {text: ' м³/ч', options: testLink ? {hyperlink: {url: 'https://example.org/unit'}} : {}},
  ], 'Суммарный расход равен сумме расходов трёх ветвей.')
  const rows = [['Участок', 'Расход воздуха, м³/ч'], ...values.map((v, i) => [labels[i], String(v)])]
  summary.addTable(rows.map((row, i) => row.map((text, j) => ({
    text, options: {align: j ? 'right' : 'left', bold: !i || !!j,
      color: i ? ink : 'FFFFFF', fill: {color: i ? paper : accent}},
  }))), {
    x: margin, y: 2.42, w: width, h: 3.56, rowH: .89, colW: [width / 2, width / 2],
    margin: [.06, .22, .06, .22], fontSize: 21, fontFace: font, autoPage: false, valign: "middle",
    border: [{type: 'none'}, {type: 'none'}, {pt: 1, color: 'B5C5CC'}, {type: 'none'}],
    objectName: 'Ведомость расходов',
  })
  footer(summary)

  const peak = Math.max(...values)
  const series = [...values, total]
  const lead = values.indexOf(peak) + 1
  const chart = page('Distribution',
    values.filter(v => v === peak).length === 1
      ? 'Наибольший расход у ветви ' + lead : 'Сравнение расходов по ветвям',
    'Расход воздуха, м³/ч', 'Сопоставьте длину столбцов при общей шкале от нуля.')
  chart.addChart(ppt.ChartType.bar, [{name: 'Расход воздуха, м³/ч', labels: [...labels, 'Всего'], values: series}], {
    x: margin, y: 2.22, w: width, h: 4.26, barDir: 'col', barGapWidthPct: 70,
    chartColors: ['7B91A5', '7B91A5', '7B91A5', accent], showLegend: false,
    catAxisLabelFontFace: font, catAxisLabelFontSize: 17, catAxisLabelColor: ink,
    valAxisMinVal: 0, valAxisMaxVal: Math.ceil(total * 1.2 / 500) * 500, valAxisHidden: true,
    valGridLine: {style: 'none'}, catAxisLineColor: 'B5C5CC', showValue: true,
    dataLabelPosition: 'outEnd', dataLabelFontSize: 19, dataLabelColor: ink,
    dataLabelFontFace: font, dataLabelFormatCode: '0', objectName: 'Расход по ветвям',
    altText: [...labels, 'Всего'].map((s, i) => s + ' — ' + series[i] + ' м³/ч').join(', '),
  })
  footer(chart)
  // Normalize exporter quirks in these generated parts only.
  const zip = await JSZip.loadAsync(await ppt.write({outputType: 'nodebuffer'}))
  await normalizeWorkbook(zip, values)
  // The two layouts share one master. Remove only the exporter's unused declaration.
  if (!zip.file('ppt/slideMasters/slideMaster2.xml')) {
    const types = '[Content_Types].xml'
    zip.file(types, (await zip.file(types).async('string')).replace(
      /<Override PartName="\/ppt\/slideMasters\/slideMaster2\.xml"[^>]*\/>/, ''))
  }
  const main = 'ppt/presentation.xml'
  const presentation = await zip.file(main).async('string')
  zip.file(main, presentation.replace(
    /(<p:sldIdLst>.*?<\/p:sldIdLst>)\s*(<p:notesMasterIdLst>.*?<\/p:notesMasterIdLst>)/s, '$2$1'))
  const first = 'ppt/slides/slide1.xml'
  const xml = await zip.file(first).async('string')
  const unique = xml.replace('<p:nvGraphicFramePr><p:cNvPr id="2"', '<p:nvGraphicFramePr><p:cNvPr id="5"')
  zip.file(first, unique.replaceAll(/<\/a:r><a:pPr[^>]*><a:buNone\/><\/a:pPr><a:r>/g, '</a:r><a:r>'))
  const plot = 'ppt/charts/chart1.xml'
  const data = await zip.file(plot).async('string')
  // The 2D fixture has only a category and a value axis. Omit the exporter's depth axis.
  const axes = [...data.matchAll(/<c:(?:cat|val)Ax>\s*(<c:axId val="\d+"\/>)/g)].map(m => m[1])
  if (axes.length !== 2 || axes[0] === axes[1]) throw Error('Unexpected chart axes')
  zip.file(plot, data.replace(/(<c:dLbls>.*?<\/c:dLbls>)(.*?<\/c:dPt>)(<c:cat>)/s, '$2$1$3')
    .replace(/(?:<c:axId val="\d+"\/>\s*)+(?=<\/c:barChart>)/, axes.join('')))
  fs.writeFileSync(file, await zip.generateAsync({type: 'nodebuffer', compression: 'DEFLATE'}), {flag: 'wx'})
}

module.exports = flow
if (require.main === module) {
  const [file, a, b, c, total, revision, preset] = process.argv.slice(2)
  const integer = s => /^\d+$/.test(s) ? Number(s) : NaN
  flow(file, [a, b, c].map(integer), integer(total), integer(revision), preset)
}

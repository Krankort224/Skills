// Synthetic native PPTX fixture. Values come from a separately checked schedule.
const createDeck = require('./layouts.cjs')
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

function addPair({ppt, p, page, width}, values, total, revision, testLink = false) {
  if (values.length !== 3 || ![...values, total, revision].every(Number.isSafeInteger) ||
      values.some(v => v < 0) || total !== values.reduce((a, b) => a + b) ||
      total <= 0 || revision < 1) throw Error('Expected three nonnegative flows, their positive sum and revision')
  const {font, ink, accent, paper} = p
  const source = 'Расчётная ведомость по вентиляции, редакция ' + revision
  const notes = cue => cue + ' Источник данных — расчётная ведомость, лист «Расчёт», A1:A3 и A5.'
  const first = 'ppt/slides/slide' + (ppt.slides.length + 1) + '.xml'
  const labels = values.map((_, i) => 'Ветвь ' + (i + 1))
  const rows = [['Участок', 'Расход воздуха, м³/ч'], ...values.map((v, i) => [labels[i], String(v)])]
  page('Table', {
    heading: 'Расход воздуха в системе П1', source,
    notes: notes('Суммарный расход равен сумме расходов трёх ветвей.'),
    detail: [
      {text: 'Всего ', options: {bold: true}},
      {text: String(total), options: {bold: true, color: ink}},
      {text: ' м³/ч', options: testLink ? {hyperlink: {url: 'https://example.org/unit'}} : {}},
    ],
  }, (slide, frame) => slide.addTable(rows.map((row, i) => row.map((text, j) => ({
    text, options: {align: j ? 'right' : 'left', bold: !i || !!j,
      color: i ? ink : p.reverse, fill: {color: i ? paper : accent}},
  }))), {
    ...frame, rowH: p.rowHeight, colW: [width / 2, width / 2],
    margin: [.06, p.padding, .06, p.padding], fontSize: p.table, fontFace: font, autoPage: false, valign: 'middle',
    border: [{type: 'none'}, {type: 'none'}, {pt: 1, color: p.grid}, {type: 'none'}],
    objectName: 'Ведомость расходов',
  }))

  const peak = Math.max(...values)
  const series = [...values, total]
  const lead = values.indexOf(peak) + 1
  // Preserve label space at every order of magnitude, including a total of one.
  const step = 10 ** (Math.floor(Math.log10(total)) - 1)
  page('Chart', {
    heading: values.filter(v => v === peak).length === 1
      ? 'Наибольший расход у ветви ' + lead : 'Сравнение расходов по ветвям',
    detail: 'Расход воздуха, м³/ч', source,
    notes: notes('Сопоставьте длину столбцов при общей шкале от нуля.'),
  }, (slide, frame) => slide.addChart(ppt.ChartType.bar, [{
    name: 'Расход воздуха, м³/ч', labels: [...labels, 'Всего'], values: series,
  }], {
    ...frame, barDir: 'col', barGapWidthPct: p.barGap,
    chartColors: [p.component, p.component, p.component, accent], showLegend: false,
    catAxisLabelFontFace: font, catAxisLabelFontSize: p.category, catAxisLabelColor: ink,
    valAxisMinVal: 0, valAxisMaxVal: Math.ceil(total * 1.2 / step) * step, valAxisHidden: true,
    valGridLine: {style: 'none'}, catAxisLineColor: p.grid, showValue: true,
    dataLabelPosition: 'outEnd', dataLabelFontSize: p.value, dataLabelColor: ink,
    dataLabelFontFace: font, dataLabelFormatCode: '0', objectName: 'Расход по ветвям',
    altText: [...labels, 'Всего'].map((s, i) => s + ' — ' + series[i] + ' м³/ч').join(', '),
  }))
  return async zip => {
    await normalizeWorkbook(zip, values)
    const xml = await zip.file(first).async('string')
    const unique = xml.replace(/<p:nvGraphicFramePr><p:cNvPr id="\d+"/, '<p:nvGraphicFramePr><p:cNvPr id="5"')
    zip.file(first, unique.replaceAll(/<\/a:r><a:pPr[^>]*><a:buNone\/><\/a:pPr><a:r>/g, '</a:r><a:r>'))
    const plot = 'ppt/charts/chart1.xml'
    const data = await zip.file(plot).async('string')
    // The 2D fixture has only a category and a value axis. Omit the exporter's depth axis.
    const axes = [...data.matchAll(/<c:(?:cat|val)Ax>\s*(<c:axId val="\d+"\/>)/g)].map(m => m[1])
    if (axes.length !== 2 || axes[0] === axes[1]) throw Error('Unexpected chart axes')
    zip.file(plot, data.replace(/(<c:dLbls>.*?<\/c:dLbls>)(.*?<\/c:dPt>)(<c:cat>)/s, '$2$1$3')
      .replace(/(?:<c:axId val="\d+"\/>\s*)+(?=<\/c:barChart>)/, axes.join('')))
  }
}

async function flow(file, values, total, revision, preset = 'technical', testLink = false) {
  const deck = createDeck(preset)
  deck.ppt.title = 'Расход воздуха в системе П1'
  await deck.save(file, addPair(deck, values, total, revision, testLink))
}

module.exports = flow
module.exports.addPair = addPair
if (require.main === module) {
  const [file, a, b, c, total, revision, preset] = process.argv.slice(2)
  const integer = s => /^\d+$/.test(s) ? Number(s) : NaN
  flow(file, [a, b, c].map(integer), integer(total), integer(revision), preset)
}

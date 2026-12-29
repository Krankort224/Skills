// One synthetic presentation showing every layout with native, editable objects.
const createDeck = require('./layouts.cjs')
const {addPair} = require('./flow.cjs')

async function gallery(file, preset) {
  const deck = createDeck(preset)
  const {p, ppt, width, page} = deck
  ppt.title = 'Вентиляция системы П1'
  const source = 'Расчётная ведомость по вентиляции, редакция 1'
  page('Title', {
    heading: ppt.title, detail: 'Распределение расхода воздуха по трём ветвям', source,
    notes: 'Учебный пример с условными исходными данными.',
  })
  page('Section', {
    heading: 'Баланс воздуха', detail: '01   /   Приточная система', source,
    notes: 'Сначала проверьте границу расчёта и единицы измерения.',
  })
  page('Statement', {
    heading: 'Суммарный расход воздуха', detail: '1 510 м³/ч',
    evidence: 'Сумма расходов трёх ветвей совпадает с итогом расчётной ведомости.', source,
    notes: '145 + 325 + 1 040 = 1 510 м³/ч.',
  })
  page('Comparison', {
    heading: 'Как распределяется расход', source,
    left: 'Ветви 1 и 2', leftText: '470 м³/ч\nСумма расходов двух ветвей.',
    right: 'Ветвь 3', rightText: '1 040 м³/ч\nНа 570 м³/ч больше, чем в первых двух ветвях вместе.',
    notes: 'Сопоставьте результаты с ведомостью на следующем слайде.',
  })
  const prepare = addPair(deck, [145, 325, 1040], 1510, 1)
  page('Figure', {
    heading: 'Как проверить итог ведомости', source,
    detail: 'Порядок проверки расчётной ведомости перед выпуском презентации.',
    notes: 'После изменения исходных значений повторите все три шага.',
  }, slide => {
    const gap = p.gutter + .3
    const w = (width - 2 * gap) / 3
    const labels = ['Сверить\nединицы', 'Сложить\nрасходы', 'Сравнить\nс итогом']
    labels.forEach((label, i) => {
      const x = p.margin + i * (w + gap)
      slide.addText(label, {x, y: 2.55, w, h: 1.72, align: 'center', valign: 'middle',
        fill: {color: i === 2 ? p.accent : p.paper}, color: i === 2 ? p.reverse : p.ink,
        line: {color: p.accent, width: 1.5}, fontSize: p.body, fontFace: p.font, lang: 'ru-RU'})
      if (i) slide.addShape(ppt.ShapeType.rightArrow, {
        x: x - gap + .15, y: 3.25, w: gap - .3, h: .32,
        fill: {color: p.accent}, line: {transparency: 100},
      })
    })
  })
  page('Summary', {
    heading: 'Что проверить перед выпуском', source,
    finding: 'Итог по системе П1 составляет 1 510 м³/ч.',
    basis: 'Наибольший расход приходится на ветвь 3 — 1 040 м³/ч.',
    action: 'При смене редакции обновите таблицу, данные диаграммы и подписи.',
    notes: 'Сверьте номера редакций во всех материалах.',
  })
  await deck.save(file, prepare)
}

module.exports = gallery
if (require.main === module) gallery(...process.argv.slice(2))

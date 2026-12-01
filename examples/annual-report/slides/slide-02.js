const { results, text, footer } = require('./common');

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  text(slide, '2024 年营业收入与归母净利润双增', 0.55, 0.45, 9.1, 0.65, {
    fontSize: 28, bold: true, color: theme.primary,
  });

  for (const [i, metric] of results.entries()) {
    const x = 0.55 + i * 4.55;
    slide.addShape(pres.ShapeType.roundRect, {
      x, y: 1.45, w: 4.35, h: 2.68,
      radius: 0.12, rectRadius: 0.12, fill: { color: 'FFFFFF' }, line: { color: 'C8DEDB', width: 1 },
    });
    text(slide, metric.label + ' · ' + metric.id, x + 0.22, 1.72, 3.85, 0.37, { fontSize: 16, bold: true });
    text(slide, metric.amount, x + 0.2, 2.23, 3.93, 0.8, {
      fontSize: 39, fontFace: 'Arial', bold: true, color: theme.primary,
    });
    text(slide, '亿元', x + 0.22, 3.25, 3.85, 0.33, { fontSize: 17 });
  }
  text(slide, '人民币百万元 ÷ 100 = 人民币亿元', 0.59, 4.44, 8.3, 0.37, { fontSize: 14 });
  footer(slide, pres, theme, 2);
}

module.exports = { createSlide };

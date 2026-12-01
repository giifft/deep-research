const evidence = require('../evidence.json');

const number = new Intl.NumberFormat('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const results = evidence.metrics.map(metric => ({
  ...metric,
  amount: number.format(metric.values['2024'] / 100),
  growth: metric.values['2024'] / metric.values['2023'] - 1,
}));
const [revenue, profit] = results;
const gap = number.format((profit.growth - revenue.growth) * 100);

function text(slide, value, x, y, w, h, options = {}) {
  slide.addText(value, {
    x, y, w, h, fontFace: 'Microsoft YaHei', fontSize: 15, color: '173A3B',
    margin: 0, valign: 'mid', breakLine: false, ...options,
  });
}

function footer(slide, pres, theme, page, color = theme.primary) {
  text(slide, 'E01、E02　中国移动 2024 年年度报告 · 印刷第 7 页', 0.55, 5.15, 6.9, 0.25, {
    color, fontSize: 10, hyperlink: { url: evidence.sources.annual.url, color },
  });
  if (page > 1) {
    slide.addShape(pres.ShapeType.ellipse, {
      x: 9.3, y: 5.1, w: 0.37, h: 0.37, line: { transparency: 100 }, fill: { color: theme.primary },
    });
    text(slide, String(page), 9.3, 5.1, 0.37, 0.37, {
      color: 'FFFFFF', align: 'center', fontFace: 'Arial', fontSize: 10, bold: true,
    });
  }
}

module.exports = { results, gap, text, footer };

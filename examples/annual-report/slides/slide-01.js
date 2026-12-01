const { text, footer } = require('./common');

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.primary };
  text(slide, '中国移动有限公司', 0.62, 0.67, 8.7, 0.4, { fontSize: 19, color: 'FFFFFF' });
  text(slide, '2024 年收入与归母净利润', 0.55, 1.45, 9.05, 0.84, {
    fontSize: 36, bold: true, color: 'FFFFFF',
  });
  slide.addShape(pres.ShapeType.rect, {
    x: 0.6, y: 2.62, w: 0.85, h: 0.065, fill: { color: 'A3E9D6' }, line: { transparency: 100 },
  });
  text(slide, '上市公司合并口径，2023—2024 年', 0.62, 3.02, 8.6, 0.48, {
    fontSize: 20, color: 'EFFAF7',
  });
  footer(slide, pres, theme, 1, 'FFFFFF');
}

module.exports = { createSlide };

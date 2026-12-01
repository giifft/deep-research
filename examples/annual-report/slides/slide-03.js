const { results, gap, text, footer } = require('./common');

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: 'FFFFFF' };
  text(slide, '归母净利润增速高于营收', 0.55, 0.45, 9.1, 0.65, {
    fontSize: 28, bold: true, color: theme.primary,
  });
  text(slide, '2024 年较 2023 年同比增幅', 0.57, 1.35, 5.1, 0.36, { fontSize: 16, bold: true });
  slide.addChart(pres.ChartType.bar, [{
    name: '同比增幅', labels: results.map(metric => metric.label), values: results.map(metric => metric.growth),
  }], {
    x: 0.54, y: 1.8, w: 5.08, h: 2.76, barDir: 'col',
    chartColors: [theme.secondary, theme.primary], showLegend: false, showValue: true,
    dataLabelFormatCode: '0.00%', dataLabelPosition: 'outEnd', dataLabelFormatBold: true,
    dataLabelFormatFontSize: 13, dataLabelColor: '173A3B', catAxisLabelFontFace: 'Microsoft YaHei',
    catAxisLabelFontSize: 11, catAxisLineShow: false, valAxisLineShow: false,
    valAxisMinVal: 0, valAxisMaxVal: 0.06, valAxisMajorUnit: 0.02, valAxisLabelFormatCode: '0%',
    valAxisLabelFontSize: 10, valGridLine: { color: 'D9E6E5', size: 0.6 },
    showBorder: false, showTitle: false,
  });

  slide.addShape(pres.ShapeType.roundRect, {
    x: 5.96, y: 1.69, w: 3.5, h: 2.67, radius: 0.12, rectRadius: 0.12,
    line: { transparency: 100 }, fill: { color: theme.light },
  });
  text(slide, '两项增速相差', 6.19, 1.99, 3.05, 0.36, { fontSize: 15 });
  text(slide, gap, 6.17, 2.45, 3.05, 0.78, {
    fontSize: 39, fontFace: 'Arial', bold: true, color: theme.primary,
  });
  text(slide, '个百分点', 6.19, 3.48, 3.05, 0.38, { fontSize: 17 });
  footer(slide, pres, theme, 3);
}

module.exports = { createSlide };

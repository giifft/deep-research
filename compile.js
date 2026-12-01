const fs = require('node:fs/promises');
const path = require('node:path');
const { randomUUID } = require('node:crypto');
const PptxGenJS = require('pptxgenjs');

const theme = Object.freeze({
  primary: '027C76', secondary: '07978D', accent: '0FB886', light: 'EBF7FA', bg: 'F6FBFC',
});

async function compile(slidesDirectory, outputFile) {
  const entries = await fs.readdir(slidesDirectory, { withFileTypes: true });
  const modules = entries.filter(entry => entry.isFile() && /^slide-\d+\.js$/.test(entry.name))
    .map(entry => ({ file: entry.name, number: Number(entry.name.match(/\d+/)[0]) }))
    .sort((left, right) => left.number - right.number);
  if (!modules.length) throw new Error('目录中未找到 slide-01.js 等页面模块');
  const presentation = new PptxGenJS();
  presentation.layout = 'LAYOUT_16x9';
  presentation.theme = { headFontFace: 'Microsoft YaHei', bodyFontFace: 'Microsoft YaHei', lang: 'zh-CN' };

  for (const [index, page] of modules.entries()) {
    if (index && modules[index - 1].number === page.number) {
      throw new Error('页面编号重复：' + page.file);
    }
    const { createSlide } = require(path.resolve(slidesDirectory, page.file));
    if (typeof createSlide !== 'function') throw new Error(page.file + ' 需要导出 createSlide 函数');
    await createSlide(presentation, theme);
  }

  const destination = path.resolve(outputFile);
  await fs.mkdir(path.dirname(destination), { recursive: true });
  const temporary = path.join(path.dirname(destination), '.' + randomUUID() + '.pptx');
  try {
    await presentation.writeFile({ fileName: temporary, compression: true });
    await fs.rename(temporary, destination);
  } finally {
    await fs.rm(temporary, { force: true });
  }
  return destination;
}

if (require.main === module) {
  const [slides = path.join(__dirname, 'examples/annual-report/slides'), output = 'output/presentation.pptx'] = process.argv.slice(2);
  compile(slides, output).then(console.log).catch(error => {
    console.error(error.message);
    process.exitCode = 1;
  });
}

module.exports = { compile };

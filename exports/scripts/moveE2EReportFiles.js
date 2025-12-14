const fs = require('fs');
const path = require('path');
const glob = require('glob');

const sourcePattern = './e2e-report/blob-*/*';
const targetDir = './e2e-report/';

fs.mkdirSync(targetDir, { recursive: true });

glob(sourcePattern, (err, files) => {
  if (err) {
    console.error('Error matching files:', err);
    return;
  }

  files.forEach((file) => {
    const targetFile = path.join(targetDir, path.basename(file));

    fs.rename(file, targetFile, (err) => {
      if (err) {
        console.error(`Error moving file ${file}:`, err);
      } else {
        console.log(`Moved file ${file} to ${targetDir}`);
      }
    });
  });
});

const { spawnSync } = require('child_process');
const { platform } = require('os');
const path = require('path');

const isWin = platform() === 'win32';
const scriptName = isWin ? 'setup-agent.bat' : 'setup-agent.sh';
const scriptPath = path.join(__dirname, scriptName);

const result = spawnSync(scriptPath, { stdio: 'inherit', shell: isWin });

process.exit(result.status || 0);

import {writeFileSync} from 'node:fs';
import isNumber from 'is-number';
if (!isNumber('42') || isNumber('DeployPier')) throw new Error('dependency smoke test failed');
writeFileSync('build.json', JSON.stringify({built:true,dependency:'is-number',dependencyOK:true}));

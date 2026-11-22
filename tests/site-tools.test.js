import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { options, deploymentBranch, root } from '../scripts/site-tools.mjs';
test('launch arguments accept valid ports and reject unsafe or ambiguous options', () => {
  assert.equal(options(['cms']).port, 5173);
  assert.equal(options(['preview', '--port', '49173', '--no-open']).open, false);
  for (const args of [['preview','--port'], ['preview','--port','4173oops'], ['cms','--port','0'], ['cms','--deploy'], ['build','--unknown']]) assert.throws(()=>options(args));
});
test('deploy is limited to production branches, including rejecting detached HEAD', () => {
  assert.equal(deploymentBranch('master'), 'master');
  assert.equal(deploymentBranch('main'), 'main');
  assert.throws(()=>deploymentBranch('migration/sveltekit'), /Review and merge/);
  assert.throws(()=>deploymentBranch(''), /detached HEAD/);
});
test('launcher dry-run works from another directory and does not push', () => {
  const result = spawnSync(process.execPath,[root+'scripts/site-tools.mjs','build','--deploy','--dry-run'],{cwd:tmpdir(),encoding:'utf8'});
  assert.equal(result.status,0,result.stderr);
  assert.match(result.stdout,/npm run verify:pages/);
  assert.match(result.stdout,/npm run media:check/);
  assert.match(result.stdout,/Then: validate clean master\/main/);
});

/**
 * Incremental GitHub Pages deploy for this Evidence project.
 *
 * Build Evidence locally (see package.json / Makefile), then run this script.
 * It publishes the static build (`./build`) to the `gh-pages` branch by
 * overlaying it on the current branch contents and committing only the files
 * that actually changed. Explicit `npm run deploy` is no longer needed in CI.
 *
 * Usage: npm run deploy
 */
import { cpSync, existsSync, mkdtempSync, rmSync } from 'node:fs';
import { execSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import path from 'node:path';

const BRANCH = 'gh-pages';
const BUILD_DIR = path.resolve('build');

if (!existsSync(path.join(BUILD_DIR, 'index.html'))) {
	console.error(`No build found at ${BUILD_DIR}. Run "npm run build:strict" first.`);
	process.exit(1);
}

const remote = execSync('git remote get-url origin', { encoding: 'utf8' }).trim();
console.log(`Deploying ${BUILD_DIR} to ${remote} (${BRANCH})`);

const work = mkdtempSync(path.join(tmpdir(), 'evidence-gh-pages-'));
const run = (cmd) => execSync(cmd, { cwd: work, stdio: 'inherit' });

try {
	run('git init -q');
	run(`git remote add origin "${remote}"`);
	run(`git fetch -q --depth 1 origin ${BRANCH}`);
	run(`git checkout -q -B ${BRANCH} FETCH_HEAD`);

	cpSync(BUILD_DIR, work, { recursive: true });

	run('git add -A');
	const changes = execSync('git status --porcelain', { cwd: work, encoding: 'utf8' }).trim();
	if (!changes) {
		console.log('No modified pages; nothing to deploy.');
	} else {
		const count = changes.split('\n').length;
		run('git commit -q -m "Deploy Evidence dashboard: update pages"');
		run(`git pull -q --rebase origin ${BRANCH}`);
		run(`git push -q origin ${BRANCH}`);
		console.log(`Published ${count} changed path(s) to ${BRANCH}.`);
	}
} finally {
	rmSync(work, { recursive: true, force: true });
}

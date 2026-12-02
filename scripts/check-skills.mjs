// Check every skill of the plugin (ours in skills/, the content team's in content-skills/).
// `claude plugin validate` passes a SKILL.md without front matter, and claude.ai refuses an upload
// whose name or description breaks these rules. So CI runs this on every change.
// Usage: node scripts/check-skills.mjs   (exit 1 on any problem)
import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const plugin = new URL('../plugins/exitgame/', import.meta.url).pathname;
const problems = [];
let count = 0;

for (const area of ['skills', 'content-skills']) {
  for (const entry of readdirSync(join(plugin, area), { withFileTypes: true })) {
    if (!entry.isDirectory()) continue;
    const where = `${area}/${entry.name}/SKILL.md`;
    const file = join(plugin, where);
    if (!existsSync(file)) {
      problems.push(`${where}: missing (every skill folder needs a SKILL.md)`);
      continue;
    }
    count++;
    const front = readFileSync(file, 'utf8').match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
    if (!front) {
      problems.push(`${where}: no front matter (--- name: … description: … --- at the top)`);
      continue;
    }
    const field = (key) => front[1].match(new RegExp(`^${key}:[ \\t]*(.*)$`, 'm'))?.[1].trim();
    const name = field('name');
    const description = field('description');
    if (!name) problems.push(`${where}: no name`);
    else {
      if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name) || name.length > 64)
        problems.push(`${where}: name "${name}" must be lowercase letters, digits and hyphens, at most 64 characters`);
      if (/anthropic|claude/.test(name)) problems.push(`${where}: name must not contain "anthropic" or "claude"`);
      if (name !== entry.name) problems.push(`${where}: name "${name}" must match the folder name "${entry.name}"`);
    }
    if (!description) problems.push(`${where}: no description (one line: what the skill does and when to use it)`);
    else {
      if (description.length > 1024) problems.push(`${where}: description has ${description.length} characters, at most 1024`);
      if (/<[a-z/][^>]*>/i.test(description)) problems.push(`${where}: description must not contain tags like <b>`);
    }
  }
}

if (problems.length) {
  console.error(problems.join('\n'));
  process.exit(1);
}
console.log(`${count} skills ok`);

import { execFileSync } from 'node:child_process';
import { statSync } from 'node:fs';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const projectRoot = fileURLToPath(new URL('../../', import.meta.url));

export function getSiteLastEdited() {
  let timestamp = 0;

  try {
    const committedAt = execFileSync('git', ['log', '-1', '--format=%cI'], {
      cwd: projectRoot,
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'ignore'],
    }).trim();
    timestamp = new Date(committedAt).getTime();

    const dirtyPaths = execFileSync(
      'git',
      ['status', '--porcelain', '-z', '--untracked-files=all', '--', 'src', 'public', 'astro.config.mjs'],
      { cwd: projectRoot, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] },
    );
    for (const record of dirtyPaths.split('\0').filter(Boolean)) {
      const relativePath = record.slice(3);
      if (!relativePath) continue;
      try {
        const stats = statSync(resolve(projectRoot, relativePath));
        if (stats.isFile()) timestamp = Math.max(timestamp, stats.mtimeMs);
      } catch {
        // A deleted source file has no mtime; the last commit date remains the fallback.
      }
    }
  } catch {
    // Support builds from source archives that do not include the Git metadata.
    try {
      timestamp = statSync(resolve(projectRoot, 'src/pages/index.astro')).mtimeMs;
    } catch {
      timestamp = Date.now();
    }
  }

  const date = new Date(timestamp || Date.now());
  return {
    datetime: date.toISOString().slice(0, 10),
    label: new Intl.DateTimeFormat('en-CA', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      timeZone: 'UTC',
    }).format(date),
  };
}

#!/usr/bin/env node
//
// skill.mjs: find, list and check the skills in the owner's skills repository.
//
// Part of the create-skill workflow. Run `node skill.mjs help` for usage.
//
// Layout of this file:
//   1. Settings and usage
//   2. Files and folders
//   3. Frontmatter: the subset of YAML that every parser reads the same way
//   4. The repository and the skills in it
//   5. Checks
//   6. Commands and main
//
// Needs Node 18 or later and no packages. The rules follow the Agent Skills
// specification and the Claude Code, Codex and Pi documentation as read on
// 2026-12-07; see references/standard.md.

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

// =============================================================================
// 1. Settings and usage
// =============================================================================

const SCRIPT = fileURLToPath(import.meta.url);
const HOME = os.homedir();

const SPEC_KEYS = ['name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'];
const HOUSE_KEYS = [...SPEC_KEYS, 'disable-model-invocation'];
// Keys that only Claude Code reads (code.claude.com/docs/en/skills).
const CLAUDE_ONLY_KEYS = ['when_to_use', 'argument-hint', 'arguments', 'user-invocable', 'disallowed-tools',
	'model', 'effort', 'context', 'agent', 'background', 'hooks', 'paths', 'shell'];

const NAME_MAX = 64;
const DESCRIPTION_MAX = 1024;
const COMPATIBILITY_MAX = 500;
const MANUAL_DESCRIPTION_MAX = 250; // a manual-only description is a menu label
const SKILL_LINES_MAX = 500; // the specification's limit for SKILL.md
const SKILL_TOKENS_MAX = 5000; // the specification's budget; also what Claude Code keeps after compaction
const SKILL_TOKENS_WARN = 3000;
const REFERENCE_TOKENS_WARN = 5000;
const CHARS_PER_TOKEN = 4; // rough, for English prose
const LIST_DESCRIPTION_MAX = 200;

const DRAFTS = 'in-progress'; // skills/in-progress holds drafts
const TOP_LEVEL_OK = new Set(['SKILL.md', 'references', 'scripts', 'assets', 'agents',
	'LICENSE', 'LICENSE.txt', 'LICENSE.md', 'LICENCE', 'LICENCE.txt', 'LICENCE.md', 'NOTICE', 'NOTICE.txt']);
const INSTALLED_DIRS = ['~/.agents/skills', '~/.claude/skills', '~/.codex/skills', '~/.pi/agent/skills', '/etc/codex/skills'];
const PROJECT_DIRS = ['.agents/skills', '.claude/skills', '.pi/skills'];

// Patterns that look like credentials. Each is written so that its own source
// text does not match it.
const SECRET_PATTERNS = [
	[/-----BEGIN (RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----/, 'a private key'],
	[/\bAKIA[0-9A-Z]{16}\b/, 'an AWS access key'],
	[/\bgh[pousr]_[A-Za-z0-9]{36,}\b/, 'a GitHub token'],
	[/\bgithub_pat_[A-Za-z0-9_]{40,}\b/, 'a GitHub token'],
	[/\bsk-(ant-|proj-)?[A-Za-z0-9_-]{24,}/, 'an API key'],
	[/\bxox[abprs]-[A-Za-z0-9-]{10,}/, 'a Slack token'],
	[/\bAIza[0-9A-Za-z_-]{35}\b/, 'a Google API key'],
	[/\b(api[_-]?key|secret|token|passw(or)?d)\b["']?\s*[:=]\s*["'][^"'\s]{12,}["']/i, 'a hard-coded credential'],
];

const USAGE = `Usage: node skill.mjs <command> [arguments]

Find, list and check the skills in the skills repository.

  repo
      Print the path of the skills repository: $SKILLS_REPO if it is set,
      else the repository that holds the current folder, else the one that
      holds this script. A skills repository has skills/<domain>/create-skill/.

  list [--installed]
      Print one line per skill in the repository: name, invocation (manual
      or model), folder and the start of its description. With --installed,
      also list the skills installed for Claude Code, Codex and Pi. Exits 1
      if no repository is found.

  check <skill folder>...
  check --all
      Check skills against the Agent Skills specification and the
      repository's conventions. Prints one line per finding, marked error or
      warn, then a summary, and exits 1 if there is any error. --all checks
      every skill in the repository.

  help
      Print this text.
`;

// =============================================================================
// 2. Files and folders
// =============================================================================

function isDir(p) {
	try { return fs.statSync(p).isDirectory(); } catch { return false; }
}

function isFile(p) {
	try { return fs.statSync(p).isFile(); } catch { return false; }
}

function readdir(p) {
	try { return fs.readdirSync(p).sort(); } catch { return []; }
}

function realpath(p) {
	try { return fs.realpathSync(p); } catch { return path.resolve(p); }
}

function expandHome(p) {
	if (p === '~') return HOME;
	return p.startsWith('~/') ? path.join(HOME, p.slice(2)) : p;
}

function posix(p) {
	return p.split(path.sep).join('/');
}

// How a path is shown: relative to the current folder when inside it, with ~
// for the home folder otherwise.
function shown(p) {
	const rel = path.relative(process.cwd(), p);
	if (rel && !rel.startsWith('..') && !path.isAbsolute(rel)) return posix(rel);
	if (p === HOME || p.startsWith(HOME + path.sep)) return '~' + posix(p.slice(HOME.length));
	return posix(p);
}

// Every file below dir, as a posix path relative to dir. Dot files are
// included, since installers copy them with the skill; .git, .DS_Store and
// node_modules are not.
const WALK_SKIP = new Set(['.git', '.DS_Store', 'node_modules']);
function walk(dir, rel = '') {
	const out = [];
	for (const entry of readdir(path.join(dir, rel))) {
		if (WALK_SKIP.has(entry)) continue;
		const relPath = rel ? `${rel}/${entry}` : entry;
		const full = path.join(dir, relPath);
		if (isDir(full)) out.push(...walk(dir, relPath));
		else if (isFile(full)) out.push(relPath);
	}
	return out;
}

// The text of a file, or null for a binary or very large file.
function readText(file) {
	try {
		const buf = fs.readFileSync(file);
		if (buf.length > 1024 * 1024 || buf.subarray(0, 8192).includes(0)) return null;
		return buf.toString('utf8');
	} catch {
		return null;
	}
}

function fail(message) {
	process.stderr.write(`skill.mjs: ${message}\n`);
	process.exit(1);
}

// =============================================================================
// 3. Frontmatter
// =============================================================================
//
// Several parsers read a skill's frontmatter: the yaml package (the installer),
// PyYAML (Anthropic's and OpenAI's validators), and the loaders in each
// harness. They agree on a small subset of YAML, which is all a skill needs:
//
//     key: "a double-quoted string, with only \" \\ \t \n and \uXXXX escapes"
//     key: plain text with no ": ", no " #" and no leading - ? : , [ ] { } # & * ! | > ' " % @ `
//     key: true
//     metadata:
//       key: "string"
//
// Everything else (block scalars, lists, flow collections, anchors, values
// spread over several lines) is reported as an error, with the fix.

const INDICATORS = '-?:,[]{}#&*!|>\'"%@`';
const ESCAPES = { '"': '"', '\\': '\\', t: '\t', n: '\n' };
const CORE_BOOL = /^(true|True|TRUE|false|False|FALSE)$/;
const CORE_NULL = /^(null|Null|NULL|~)$/;
const CORE_INT = /^([-+]?[0-9]+|0o[0-7]+|0x[0-9a-fA-F]+)$/;
const CORE_FLOAT = /^([-+]?(\.[0-9]+|[0-9]+(\.[0-9]*)?)([eE][-+]?[0-9]+)?|[-+]?\.(inf|Inf|INF)|\.(nan|NaN|NAN))$/;
// Plain text that YAML 1.1 parsers such as PyYAML read as a boolean, number or date.
const YAML11_NOT_STRING = /^(y|Y|yes|Yes|YES|n|N|no|No|NO|on|On|ON|off|Off|OFF|[-+]?(0b[01_]+|0[0-7_]+|[0-9][0-9_]*|0x[0-9a-fA-F_]+)|[-+]?[0-9][0-9_]*(:[0-5]?[0-9])+(\.[0-9_]*)?|[-+]?([0-9][0-9_]*)?\.[0-9_]*([eE][-+][0-9]+)?|[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}([Tt ].*)?)$/;

function afterQuote(rest) {
	if (/^\s*$/.test(rest) || /^\s+#/.test(rest)) return null;
	return `unexpected text after the closing quote: ${rest.trim()}`;
}

function parseDoubleQuoted(raw) {
	let out = '';
	for (let i = 1; i < raw.length; i++) {
		const ch = raw[i];
		if (ch === '"') {
			const error = afterQuote(raw.slice(i + 1));
			return error ? { error } : { value: out, style: 'double', kind: 'string' };
		}
		if (ch === '\\') {
			const next = raw[i + 1];
			const hex = raw.slice(i + 2, i + 6);
			if (next === 'u' && /^[0-9a-fA-F]{4}$/.test(hex)) {
				out += String.fromCharCode(parseInt(hex, 16));
				i += 5;
			} else if (next !== undefined && Object.hasOwn(ESCAPES, next)) {
				out += ESCAPES[next];
				i += 1;
			} else {
				return { error: `the escape \\${next ?? ''} is outside the subset; use only \\" \\\\ \\t \\n or \\uXXXX` };
			}
			continue;
		}
		out += ch;
	}
	return { error: 'the double-quoted value does not end on the same line' };
}

function parseSingleQuoted(raw) {
	let out = '';
	for (let i = 1; i < raw.length; i++) {
		if (raw[i] !== "'") {
			out += raw[i];
		} else if (raw[i + 1] === "'") {
			out += "'";
			i += 1;
		} else {
			const error = afterQuote(raw.slice(i + 1));
			return error ? { error } : { value: out, style: 'single', kind: 'string' };
		}
	}
	return { error: 'the single-quoted value does not end on the same line' };
}

function parsePlain(raw) {
	const hash = raw.search(/\s#/);
	const text = (hash >= 0 ? raw.slice(0, hash) : raw).trimEnd();
	const warning = hash >= 0 ? `" #" starts a YAML comment, so "${raw.slice(hash).trim()}" is not part of the value` : null;
	if ('>|'.includes(text[0])) {
		return { error: `"${text[0]}" starts a value spread over several lines; put the whole value on one line, in double quotes` };
	}
	if ('[{'.includes(text[0])) {
		return { error: `"${text[0]}" starts a YAML list or map; write text in double quotes, and a list of tools as one space-separated string` };
	}
	if (INDICATORS.includes(text[0])) {
		return { error: `a value without quotes cannot start with "${text[0]}"; put it in double quotes` };
	}
	if (/:(\s|$)/.test(text)) {
		return { error: 'a value without quotes cannot contain ": " or end with ":"; put it in double quotes' };
	}
	const result = { value: text, style: 'plain', kind: 'string', warning };
	if (CORE_BOOL.test(text)) Object.assign(result, { value: /^t/i.test(text), kind: 'boolean' });
	else if (CORE_NULL.test(text)) Object.assign(result, { value: null, kind: 'null' });
	else if (CORE_INT.test(text)) Object.assign(result, { value: coreInt(text), kind: 'number' });
	else if (CORE_FLOAT.test(text)) Object.assign(result, { value: coreFloat(text), kind: 'number' });
	else if (YAML11_NOT_STRING.test(text)) result.yaml11 = true;
	return result;
}

function coreInt(text) {
	if (text.startsWith('0o')) return parseInt(text.slice(2), 8);
	if (text.startsWith('0x')) return parseInt(text.slice(2), 16);
	return Number(text);
}

function coreFloat(text) {
	if (/nan$/i.test(text)) return NaN;
	if (/inf$/i.test(text)) return text.startsWith('-') ? -Infinity : Infinity;
	return Number(text);
}

function parseScalar(raw) {
	if (raw === '' || raw.startsWith('#')) return { value: null, style: 'empty', kind: 'null' };
	if (raw[0] === '"') return parseDoubleQuoted(raw);
	if (raw[0] === "'") return parseSingleQuoted(raw);
	return parsePlain(raw);
}

// Parses the frontmatter of a SKILL.md. Returns:
//   found     whether a frontmatter block was found
//   data      the values, as the yaml package would return them
//   info      per key: line, style and kind; for metadata, the same per child
//   issues    { level, line, message }
//   body      the text after the frontmatter, and bodyLine, its first line number
function parseFrontmatter(text) {
	const result = { found: false, data: Object.create(null), info: Object.create(null), issues: [], body: text, bodyLine: 1 };
	const issue = (level, line, message) => result.issues.push({ level, line, message });

	if (text.charCodeAt(0) === 0xfeff) {
		issue('error', 1, 'the file starts with a byte order mark; save it as UTF-8 without one');
		text = text.slice(1);
	}
	if (text.includes('\r\n')) issue('warn', 1, 'Windows line endings; some loaders only recognise "---" followed by a plain newline');
	const lines = text.split(/\r?\n/);
	if (lines[0] !== '---') {
		issue('error', 1, 'SKILL.md must start with a line holding only "---"');
		return result;
	}
	const end = lines.findIndex((line, i) => i > 0 && line === '---');
	if (end < 0) {
		issue('error', 1, 'the frontmatter has no closing line holding only "---"');
		return result;
	}
	result.found = true;
	result.body = lines.slice(end + 1).join('\n');
	result.bodyLine = end + 2;

	let mapKey = null; // the top-level key whose indented children are being read
	let mapIndent = null;
	for (let i = 1; i < end; i++) {
		const line = lines[i];
		const n = i + 1;
		if (/^\s*(#.*)?$/.test(line)) continue;
		const lead = line.match(/^[ \t]*/)[0];
		if (lead.includes('\t')) {
			issue('error', n, 'a tab in the indentation; YAML allows only spaces');
			continue;
		}
		const m = line.slice(lead.length).match(/^([A-Za-z0-9][A-Za-z0-9_.-]*):(?:[ \t]+(.*))?$/);
		if (!m && lead.length > 0) {
			issue('error', n, `a list item, or a value continued from the line above: ${line.trim().slice(0, 40)}. Keep each value on one line, in double quotes, and write a list of tools as one space-separated string`);
			continue;
		}
		if (!m) {
			issue('error', n, `not a "key: value" line: ${line.trim().slice(0, 40)}`);
			continue;
		}
		const key = m[1];
		const raw = (m[2] ?? '').trim();

		if (lead.length === 0) {
			mapKey = null;
			mapIndent = null;
			if (Object.hasOwn(result.info, key)) {
				issue('error', n, `"${key}" appears twice; most parsers reject the file or keep only one`);
				continue;
			}
			if (raw === '' || raw.startsWith('#')) {
				result.data[key] = null;
				result.info[key] = { line: n, style: 'empty', kind: 'null' };
				mapKey = key;
				continue;
			}
			const s = parseScalar(raw);
			if (s.error) {
				issue('error', n, `${key}: ${s.error}`);
				result.info[key] = { line: n, style: 'invalid' };
				continue;
			}
			if (s.warning) issue('warn', n, `${key}: ${s.warning}`);
			result.data[key] = s.value;
			result.info[key] = { line: n, style: s.style, kind: s.kind, yaml11: s.yaml11, text: raw };
			continue;
		}

		if (mapKey === null) {
			issue('error', n, 'an indented line under a key that already has a value; keep each value on one line, in double quotes');
			continue;
		}
		if (mapIndent === null) mapIndent = lead.length;
		if (lead.length !== mapIndent) {
			issue('error', n, `the indentation differs from the lines above it; ${mapKey} holds one level of "key: value" lines`);
			continue;
		}
		if (result.data[mapKey] === null) {
			result.data[mapKey] = Object.create(null);
			Object.assign(result.info[mapKey], { style: 'map', kind: 'map', children: Object.create(null) });
		}
		const map = result.data[mapKey];
		const children = result.info[mapKey].children;
		if (Object.hasOwn(children, key)) {
			issue('error', n, `"${mapKey}.${key}" appears twice`);
			continue;
		}
		if (raw === '' || raw.startsWith('#')) {
			issue('error', n, `${mapKey}.${key}: give it a value on the same line; only one level of nesting is allowed`);
			children[key] = { line: n, style: 'invalid' };
			continue;
		}
		const s = parseScalar(raw);
		if (s.error) {
			issue('error', n, `${mapKey}.${key}: ${s.error}`);
			children[key] = { line: n, style: 'invalid' };
			continue;
		}
		if (s.warning) issue('warn', n, `${mapKey}.${key}: ${s.warning}`);
		map[key] = s.value;
		children[key] = { line: n, style: s.style, kind: s.kind, yaml11: s.yaml11, text: raw };
	}
	return result;
}

// A forgiving reader for the name, description and invocation of skills the
// owner did not write, for `list`. It accepts block scalars and quotes.
function readLoosely(text) {
	const fm = parseFrontmatter(text);
	const strict = fm.found && fm.issues.every(i => i.level !== 'error');
	if (strict && typeof fm.data.name === 'string' && typeof fm.data.description === 'string') {
		return { name: fm.data.name, description: fm.data.description, manual: fm.data['disable-model-invocation'] === true };
	}
	const block = text.replace(/^﻿/, '').match(/^---\r?\n([\s\S]*?)\r?\n---(\r?\n|$)/);
	const head = block ? block[1] : '';
	const field = key => {
		const lines = head.split(/\r?\n/);
		const i = lines.findIndex(l => l.startsWith(`${key}:`));
		if (i < 0) return null;
		let value = lines[i].slice(key.length + 1).trim();
		if (/^[>|][-+0-9]*$/.test(value)) {
			const parts = [];
			for (const l of lines.slice(i + 1)) {
				if (l.trim() === '') continue;
				if (!/^\s/.test(l)) break;
				parts.push(l.trim());
			}
			return parts.join(' ');
		}
		if (value.length > 1 && (value[0] === '"' || value[0] === "'") && value.endsWith(value[0])) value = value.slice(1, -1);
		return value;
	};
	return {
		name: field('name'),
		description: field('description') ?? '',
		manual: /^disable-model-invocation:\s*true\b/m.test(head),
	};
}

// What agents/openai.yaml says about implicit invocation: true, false, or
// undefined when the file or the setting is absent (Codex's default is true).
function codexPolicy(file) {
	const text = readText(file);
	if (text === null) return { exists: false };
	let inPolicy = false;
	for (const [i, line] of text.split(/\r?\n/).entries()) {
		if (/^\S/.test(line)) inPolicy = /^policy:\s*(#.*)?$/.test(line);
		const m = inPolicy && line.match(/^\s+allow_implicit_invocation:\s*([^\s#]+)/);
		if (m) return { exists: true, line: i + 1, value: m[1] === 'false' ? false : m[1] === 'true' ? true : m[1] };
	}
	return { exists: true };
}

// Lines of a YAML file that no parser accepts: a tab in the indentation, an
// unquoted value holding ": ", a quoted value that does not close. Codex
// ignores an agents/openai.yaml it cannot parse, policy included.
function yamlLineErrors(text) {
	const out = [];
	text.split(/\r?\n/).forEach((line, i) => {
		if (/^\s*(#.*)?$/.test(line)) return;
		const lead = line.match(/^[ \t]*/)[0];
		if (lead.includes('\t')) {
			out.push({ line: i + 1, message: 'a tab in the indentation; YAML allows only spaces' });
			return;
		}
		const m = line.slice(lead.length).match(/^(?:- +)?[^\s:#"'][^:]*?:[ \t]+(.+)$/);
		if (!m) return;
		const value = m[1].trim();
		if (value[0] === '"' || value[0] === "'") {
			const q = value[0] === '"' ? parseDoubleQuoted(value) : parseSingleQuoted(value);
			if (q.error?.startsWith('unexpected text')) out.push({ line: i + 1, message: q.error });
		} else if (!'[{|>&*!'.includes(value[0]) && /:(\s|$)/.test(value.replace(/\s#.*$/, ''))) {
			out.push({ line: i + 1, message: 'a value without quotes holds ": " or ends with ":"; put it in double quotes' });
		}
	});
	return out;
}

// =============================================================================
// 4. The repository and the skills in it
// =============================================================================

function isSkillsRepo(dir) {
	return readdir(path.join(dir, 'skills')).some(group => isFile(path.join(dir, 'skills', group, 'create-skill', 'SKILL.md')));
}

function repoAbove(start) {
	for (let dir = path.resolve(start); ; dir = path.dirname(dir)) {
		if (isSkillsRepo(dir)) return dir;
		if (path.dirname(dir) === dir) return null;
	}
}

function findRepo() {
	const fromEnv = process.env.SKILLS_REPO;
	if (fromEnv) {
		const dir = path.resolve(expandHome(fromEnv));
		if (isSkillsRepo(dir)) return dir;
		fail(`SKILLS_REPO is set to ${fromEnv}, but that folder has no skills/<domain>/create-skill/SKILL.md`);
	}
	return repoAbove(process.cwd()) ?? repoAbove(path.dirname(realpath(SCRIPT)));
}

// Skills in the repository: skills/<group>/<name>/SKILL.md, where group is a
// domain or in-progress. A skill directly under skills/ has group null.
function repoSkills(repo) {
	const out = [];
	const root = path.join(repo, 'skills');
	for (const group of readdir(root)) {
		const groupDir = path.join(root, group);
		if (group.startsWith('.') || !isDir(groupDir)) continue;
		if (isFile(path.join(groupDir, 'SKILL.md'))) {
			out.push({ dir: groupDir, group: null });
			continue;
		}
		for (const name of readdir(groupDir)) {
			const dir = path.join(groupDir, name);
			if (!name.startsWith('.') && readdir(dir).some(f => f.toLowerCase() === 'skill.md')) out.push({ dir, group });
		}
	}
	return out;
}

// Folders that harnesses read installed skills from, global and for the
// current project (from the current folder up to the repository root).
function installedSkillDirs() {
	const bases = INSTALLED_DIRS.map(expandHome);
	for (let dir = process.cwd(); ; dir = path.dirname(dir)) {
		if (dir !== HOME) bases.push(...PROJECT_DIRS.map(p => path.join(dir, p)));
		if (isDir(path.join(dir, '.git')) || isFile(path.join(dir, '.git')) || path.dirname(dir) === dir) break;
	}
	const out = [];
	for (const base of bases) {
		for (const name of readdir(base)) {
			const dir = path.join(base, name);
			if (!name.startsWith('.') && isFile(path.join(dir, 'SKILL.md'))) out.push(dir);
		}
	}
	return out;
}

// =============================================================================
// 5. Checks
// =============================================================================

// Markdown lines with fenced code blocks blanked, so line numbers still match.
function outsideFences(text) {
	let fence = null;
	return text.split(/\r?\n/).map(line => {
		if (fence === null) {
			const open = line.match(/^\s*(`{3,}|~{3,})/);
			if (!open) return line;
			fence = open[1];
			return '';
		}
		const close = line.match(/^\s*(`{3,}|~{3,})\s*$/);
		if (close && close[1][0] === fence[0] && close[1].length >= fence.length) fence = null;
		return '';
	});
}

const PATH_PREFIX = /^(\.\/)?(references|scripts|assets|agents)\//;
const PLACEHOLDER_CHARS = /[<>{}*$[\]|]/;

// Paths a Markdown file points to: backticked or bare paths under the skill's
// standard folders (mentions), and relative Markdown links. Returns
// { line, target, link }.
function pointers(lines) {
	const out = [];
	lines.forEach((line, i) => {
		const n = i + 1;
		for (const m of line.matchAll(/`([^`]+)`/g)) {
			for (let token of m[1].split(/\s+/)) {
				token = token.replace(/[.,;:)]+$/, '');
				if (PATH_PREFIX.test(token) && !PLACEHOLDER_CHARS.test(token)) out.push({ line: n, target: token, link: false });
			}
		}
		const prose = line.replace(/`[^`]*`/g, ' ');
		for (const m of prose.matchAll(/(?<![\w/.-])(references|scripts|assets|agents)\/[\w./-]*\w\.\w+/g)) {
			if (!PLACEHOLDER_CHARS.test(m[0])) out.push({ line: n, target: m[0], link: false });
		}
		for (const m of prose.matchAll(/\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g)) {
			const target = decodeURI(m[1].split('#')[0]);
			if (!target || /^[a-z][a-z0-9+.-]*:/i.test(target) || target.startsWith('/') || PLACEHOLDER_CHARS.test(target)) continue;
			out.push({ line: n, target, link: true });
		}
	});
	return out;
}

// Why a folder looks like an installed copy, or null: it is in a global skills
// folder, or a project's skills-lock.json lists it. A project's own skill in
// .agents/skills is not an installed copy.
function installedBy(real) {
	const parent = path.dirname(real);
	if (INSTALLED_DIRS.some(d => realpath(expandHome(d)) === parent)) return 'this is an installed copy';
	const m = posix(real).match(/^(.*)\/\.(agents|claude|pi)\/skills\/[^/]+$/);
	if (!m) return null;
	try {
		const lock = JSON.parse(fs.readFileSync(path.join(m[1], 'skills-lock.json'), 'utf8'));
		if (lock?.skills && Object.hasOwn(lock.skills, path.basename(real))) return 'skills-lock.json lists this skill as installed';
	} catch { /* no lock file: the project's own skill */ }
	return null;
}

function checkSkill(dir, context, report) {
	const real = realpath(dir);
	const folder = path.basename(real);
	const skillFile = path.join(real, 'SKILL.md');
	const at = (file, line) => ({ file: path.join(real, file), line });
	const error = (file, line, message) => report.push({ level: 'error', ...at(file, line), message });
	const warn = (file, line, message) => report.push({ level: 'warn', ...at(file, line), message });

	// Compare the name as stored, since macOS file systems ignore case.
	const entry = readdir(real).find(f => f.toLowerCase() === 'skill.md');
	if (entry !== 'SKILL.md') {
		error(entry ?? 'SKILL.md', null, entry ? `name the file SKILL.md, in capitals; ${entry} is not found by every harness` : 'there is no SKILL.md');
		return null;
	}

	// Where the skill lives.
	const repo = context.repo;
	const rel = repo ? posix(path.relative(repo, real)).split('/') : [];
	const inRepo = repo && rel[0] === 'skills';
	const group = inRepo && rel.length === 3 ? rel[1] : null;
	if (installedBy(real)) warn('SKILL.md', null, `${installedBy(real)}, and \`npx skills update\` overwrites it; edit the skill in its source repository`);
	if (inRepo && rel.length !== 3) warn('SKILL.md', null, 'skills live at skills/<domain>/<name>/ (or skills/in-progress/<name>/)');

	// Frontmatter.
	const text = fs.readFileSync(skillFile, 'utf8');
	const fm = parseFrontmatter(text);
	for (const i of fm.issues) report.push({ level: i.level, ...at('SKILL.md', i.line), message: i.message });
	const d = fm.data;
	const info = fm.info;
	const lineOf = key => info[key]?.line ?? 1;
	const manual = d['disable-model-invocation'] === true;

	for (const key of Object.keys(info)) {
		if (HOUSE_KEYS.includes(key)) continue;
		if (CLAUDE_ONLY_KEYS.includes(key)) warn('SKILL.md', lineOf(key), `"${key}" works only in Claude Code; Codex and Pi ignore it`);
		else error('SKILL.md', lineOf(key), `"${key}" is not a frontmatter key in the specification or in Claude Code`);
	}

	const stringField = key => {
		const v = d[key];
		const i = info[key];
		if (i?.style === 'invalid') return null;
		if (typeof v !== 'string') {
			error('SKILL.md', lineOf(key), `${key} must be text; put the value in double quotes`);
			return null;
		}
		if (i?.yaml11) error('SKILL.md', lineOf(key), `${key}: YAML 1.1 parsers such as PyYAML read ${i.text} as a boolean, number or date; put it in double quotes`);
		return v;
	};

	if (!Object.hasOwn(info, 'name')) error('SKILL.md', 1, 'name is missing');
	const name = Object.hasOwn(info, 'name') ? stringField('name') : null;
	if (name !== null) {
		if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name)) error('SKILL.md', lineOf('name'), 'name: use lowercase letters, digits and single hyphens, with no hyphen at either end');
		if (name.length > NAME_MAX) error('SKILL.md', lineOf('name'), `name is ${name.length} characters; the limit is ${NAME_MAX}`);
		if (name !== folder) error('SKILL.md', lineOf('name'), `name "${name}" differs from the folder name "${folder}"`);
		if (name === 'synced' || name === 'anthropic-skills') error('SKILL.md', lineOf('name'), 'Claude Code reserves this name and does not load the skill');
		else if (['ship', 'ship-local', 'steward'].includes(name)) error('SKILL.md', lineOf('name'), 'Claude Code does not load a skill with this name wherever its own /ship is available');
		else if (/anthropic|claude/.test(name)) warn('SKILL.md', lineOf('name'), 'Anthropic\'s skill documentation does not allow "anthropic" or "claude" in a name, so the Claude API and claude.ai may refuse it');
	}

	if (!Object.hasOwn(info, 'description')) error('SKILL.md', 1, 'description is missing');
	const description = Object.hasOwn(info, 'description') ? stringField('description') : null;
	if (description !== null) {
		const line = lineOf('description');
		if (!description.trim()) error('SKILL.md', line, 'description is empty');
		if (description.length > DESCRIPTION_MAX) error('SKILL.md', line, `description is ${description.length} characters; the limit is ${DESCRIPTION_MAX}`);
		if (description.includes('\n')) error('SKILL.md', line, 'description must be one line');
		if (/\b(TODO|TBD|FIXME)\b|\[\[fill/.test(description)) error('SKILL.md', line, 'description is a placeholder');
		if (info.description.style !== 'double') warn('SKILL.md', line, 'put the description in double quotes: an unquoted ": " added later breaks the YAML, and the installer then skips the skill');
		if (/[<>]/.test(description)) warn('SKILL.md', line, 'Claude Code shows angle brackets as &lt; and &gt;, and Anthropic\'s skill documentation does not allow XML tags in a description');
		if (manual) {
			if (description.length > MANUAL_DESCRIPTION_MAX) warn('SKILL.md', line, `a manual-only description is a menu label; ${description.length} characters is long for one line`);
			if (/\buse (this |it )?(when|whenever)\b/i.test(description)) warn('SKILL.md', line, 'a manual-only skill needs no trigger phrases; say what the workflow produces');
		} else if (!/\b(use|used|invoke|load)\b[^.]{0,40}\b(when|whenever|for|if|to)\b|\bwhen the user\b/i.test(description)) {
			warn('SKILL.md', line, 'a model-invoked description should say when to use the skill ("Use when ...")');
		}
	}

	if (Object.hasOwn(info, 'license')) {
		const v = stringField('license');
		if (v !== null && !v.trim()) error('SKILL.md', lineOf('license'), 'license is empty');
	}
	if (Object.hasOwn(info, 'compatibility')) {
		const v = stringField('compatibility');
		if (v !== null && (!v.trim() || v.length > COMPATIBILITY_MAX)) error('SKILL.md', lineOf('compatibility'), `compatibility must be 1 to ${COMPATIBILITY_MAX} characters`);
	}
	if (Object.hasOwn(info, 'allowed-tools') && stringField('allowed-tools') !== null) {
		warn('SKILL.md', lineOf('allowed-tools'), 'allowed-tools is experimental, and only Claude Code acts on it');
	}
	if (Object.hasOwn(info, 'disable-model-invocation') && info['disable-model-invocation'].style !== 'invalid' && typeof d['disable-model-invocation'] !== 'boolean') {
		error('SKILL.md', lineOf('disable-model-invocation'), 'disable-model-invocation must be true or false, without quotes');
	}
	let internal = false;
	if (Object.hasOwn(info, 'metadata') && info.metadata.style !== 'invalid') {
		if (info.metadata.kind !== 'map') {
			error('SKILL.md', lineOf('metadata'), 'metadata must hold indented "key: value" lines, or be removed');
		} else {
			for (const [key, child] of Object.entries(info.metadata.children)) {
				if (child.style === 'invalid') continue;
				if (child.kind !== 'string') error('SKILL.md', child.line, `metadata.${key}: the specification allows only text values; put it in double quotes`);
				else if (child.yaml11) error('SKILL.md', child.line, `metadata.${key}: YAML 1.1 parsers read ${child.text} as a boolean, number or date; put it in double quotes`);
			}
			internal = ['true', '1'].includes(d.metadata.internal);
		}
	}

	// Who can start it, in Codex as well as in Claude Code and Pi.
	const policy = codexPolicy(path.join(real, 'agents', 'openai.yaml'));
	if (policy.exists) {
		for (const e of yamlLineErrors(readText(path.join(real, 'agents', 'openai.yaml')) ?? '')) {
			error('agents/openai.yaml', e.line, `${e.message}. Codex ignores a file it cannot parse, policy included`);
		}
	}
	if (manual && !policy.exists) {
		error('SKILL.md', lineOf('disable-model-invocation'), 'manual-only, but agents/openai.yaml is missing, so Codex may start it on its own; add agents/openai.yaml with "policy:" and, indented under it, "allow_implicit_invocation: false"');
	} else if (manual && policy.value !== false) {
		error('agents/openai.yaml', policy.line ?? null, 'SKILL.md is manual-only, so set allow_implicit_invocation: false under policy:');
	} else if (!manual && policy.value === false) {
		error('agents/openai.yaml', policy.line, 'Codex treats the skill as manual-only but SKILL.md lets the model start it; set both the same way');
	}

	// Drafts and promoted skills.
	if (group === DRAFTS && !internal) warn('SKILL.md', null, 'npx skills add offers drafts in skills/in-progress to everyone unless metadata.internal is "true"');
	if (group && group !== DRAFTS && internal) warn('SKILL.md', lineOf('metadata'), 'metadata.internal hides this promoted skill from npx skills add; remove it');

	// Files in the folder.
	const files = walk(real);
	for (const top of readdir(real)) {
		if (!WALK_SKIP.has(top) && !TOP_LEVEL_OK.has(top)) warn(top, null, 'not part of a skill, but installers copy it with the skill; README, changelog and notes on how the skill was made belong in the commit message, other files in references/, scripts/ or assets/');
	}
	for (const f of files) {
		if (f !== 'SKILL.md' && path.posix.basename(f).toLowerCase() === 'skill.md') error(f, null, 'Codex scans skill folders recursively and loads a second SKILL.md as a separate skill; give it another name');
	}

	// Size.
	const skillLines = text.split(/\r?\n/).length;
	const skillTokens = Math.ceil(text.length / CHARS_PER_TOKEN);
	if (skillLines > SKILL_LINES_MAX) error('SKILL.md', null, `SKILL.md has ${skillLines} lines; keep it under ${SKILL_LINES_MAX} and move detail to references/`);
	if (skillTokens > SKILL_TOKENS_MAX) error('SKILL.md', null, `SKILL.md is about ${skillTokens} tokens; keep it under ${SKILL_TOKENS_MAX}: Claude Code keeps only that much after compaction`);
	else if (skillTokens > SKILL_TOKENS_WARN) warn('SKILL.md', null, `SKILL.md is about ${skillTokens} tokens; check that every line is needed, or move a step's detail to references/`);

	// Markdown: placeholders, pointers to files, and features only Claude Code has.
	const mentioned = new Set();
	const mentionedFromSkill = new Set();
	for (const f of files.filter(f => f.endsWith('.md') && !f.startsWith('assets/'))) {
		const content = f === 'SKILL.md' ? text : readText(path.join(real, f));
		if (content === null) continue;
		const lines = outsideFences(content);
		if (f !== 'SKILL.md' && Math.ceil(content.length / CHARS_PER_TOKEN) > REFERENCE_TOKENS_WARN) {
			warn(f, null, `about ${Math.ceil(content.length / CHARS_PER_TOKEN)} tokens; the agent reads all of it at once, so split it or cut it`);
		}
		lines.forEach((line, i) => {
			if (f === 'SKILL.md' && i + 1 < fm.bodyLine) return;
			const prose = line.replace(/`[^`]*`/g, ' ');
			if (/\[\[fill/.test(prose)) error(f, i + 1, 'unfinished: a [[fill]] placeholder is left in');
			else if (/^\s*(?:[-*+]\s+|\d+\.\s+|#+\s+)?(?:\*\*)?(?:TODO|TBD|FIXME)\b/.test(prose)) warn(f, i + 1, 'a line that starts with TODO, TBD or FIXME: is it unfinished?');
		});
		// The specification resolves every path from the skill folder. A path
		// that only works relative to the file it is in gets a warning. A link
		// that leads nowhere is an error; a mention may name a file in another
		// project, so it gets a warning.
		const there = p => isFile(path.join(real, p)) || isDir(path.join(real, p));
		for (const p of pointers(lines)) {
			const fromRoot = path.posix.normalize(p.target).replace(/\/$/, '');
			const fromFile = path.posix.normalize(path.posix.join(path.posix.dirname(f), p.target)).replace(/\/$/, '');
			const flag = p.link ? error : warn;
			let target = null;
			if (!fromRoot.startsWith('..') && there(fromRoot)) target = fromRoot;
			else if (!fromFile.startsWith('..') && there(fromFile)) {
				target = fromFile;
				warn(f, p.line, `write ${p.target} as ${fromFile}: paths in a skill are relative to the skill folder, not to the file`);
			} else if (fromRoot.startsWith('..') && fromFile.startsWith('..')) {
				flag(f, p.line, `${p.link ? 'links to' : 'mentions'} ${p.target}, outside the skill folder; installers copy only the skill folder${p.link ? ', so the link breaks' : ''}`);
				continue;
			} else {
				flag(f, p.line, p.link ? `links to ${p.target}, which is not in the skill folder` : `${p.target} is not in the skill folder: add it if the skill should ship it, or ignore this if it names a file elsewhere`);
				continue;
			}
			mentioned.add(target);
			if (f === 'SKILL.md') mentionedFromSkill.add(target);
		}
		if (f === 'SKILL.md') {
			// Claude Code substitutes these everywhere in SKILL.md, code blocks included.
			text.split(/\r?\n/).forEach((line, i) => {
				if (i + 1 < fm.bodyLine) return;
				if (/\$ARGUMENTS\b|\$\{CLAUDE_[A-Z_]+\}/.test(line)) warn(f, i + 1, 'works only in Claude Code; Codex and Pi show the text as written');
				const dollar = line.match(/(?:^|[^\\])(\$[0-9])/);
				if (dollar) warn(f, i + 1, `Claude Code replaces ${dollar[1]} with a word of the request and then leaves out the "ARGUMENTS:" line that carries the whole request; write \\${dollar[1]} for a literal ${dollar[1]}`);
			});
			lines.forEach((line, i) => {
				if (i + 1 >= fm.bodyLine && /!`[^`]+`/.test(line)) warn(f, i + 1, 'shell injection works only in Claude Code');
			});
			if (/^\s*```!/m.test(text)) warn(f, null, 'a ```! block works only in Claude Code');
		}
	}
	for (const f of files) {
		if (!/^(references|scripts|assets)\//.test(f)) continue;
		const covered = [...mentioned].some(m => f === m || (m !== 'references' && f.startsWith(m + '/')));
		if (!covered) warn(f, null, 'no Markdown file in the skill mentions this file, so the agent will not know it exists');
		else if (f.startsWith('references/') && f.endsWith('.md') && !mentionedFromSkill.has(f)) {
			warn(f, null, 'link it from SKILL.md itself: Codex prefers files linked directly from SKILL.md, and a chain of references may be read only in part');
		}
	}

	// Secrets, personal paths and addresses, in every text file.
	for (const f of files) {
		const content = f === 'SKILL.md' ? text : readText(path.join(real, f));
		if (content === null) continue;
		content.split(/\r?\n/).forEach((line, i) => {
			for (const [pattern, what] of SECRET_PATTERNS) {
				if (pattern.test(line)) error(f, i + 1, `looks like ${what}; skill files reach every context, transcript and log`);
			}
			if (/(?:\/Users|\/home)\/[A-Za-z0-9._-]+\/|\b[A-Z]:\\Users\\/.test(line)) warn(f, i + 1, 'a path inside one person\'s home folder; use ~, $HOME or a path relative to the skill');
			for (const m of line.matchAll(/\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/g)) {
				if (!/@(example\.(com|org|net)|users\.noreply\.github\.com)$/i.test(m[0]) && !/^(git|noreply)@/i.test(m[0])) {
					warn(f, i + 1, `an email address (${m[0]}); keep personal details out of skills`);
				}
			}
		});
	}

	// The repository: unique names and the README table.
	if (name !== null && context.names) {
		const others = (context.names.get(name) ?? []).filter(other => other !== real);
		if (others.length) error('SKILL.md', lineOf('name'), `the name "${name}" is also used by ${others.map(shown).join(', ')}; the installer keeps only the first it finds`);
	}
	if (group && context.readme !== null && context.readme !== undefined) {
		const link = `skills/${group}/${folder}`;
		if (!context.readme.includes(`${link}/`) && !context.readme.includes(`${link})`)) {
			warn('SKILL.md', null, `README.md does not link ${link}/SKILL.md in its table of skills`);
		}
	}
	return name;
}

// =============================================================================
// 6. Commands and main
// =============================================================================

function commandRepo() {
	const repo = findRepo();
	if (!repo) fail('no skills repository found. Run from inside it, or put SKILLS_REPO=<its path> before the command; to make that permanent, set it in your shell profile.');
	process.stdout.write(`${repo}\n`);
}

function oneLine(text, max) {
	const flat = String(text ?? '').replace(/\s+/g, ' ').trim();
	return flat.length > max ? `${flat.slice(0, max - 1)}…` : flat;
}

function commandList(args) {
	const installed = args.includes('--installed');
	const unknown = args.filter(a => a !== '--installed');
	if (unknown.length) fail(`list: unexpected argument ${unknown[0]}; see \`node skill.mjs help\``);
	const repo = findRepo();
	if (!repo) fail('list: no skills repository found. Run from inside it, or put SKILLS_REPO=<its path> before the command.');
	const rows = [['name', 'invocation', 'folder', 'description']];
	const seen = new Set();
	for (const s of repoSkills(repo)) {
		const info = readLoosely(readText(path.join(s.dir, 'SKILL.md')) ?? '');
		seen.add(realpath(s.dir));
		rows.push([info.name ?? '?', info.manual ? 'manual' : 'model', posix(path.relative(repo, s.dir)), oneLine(info.description, LIST_DESCRIPTION_MAX)]);
	}
	if (installed) {
		for (const dir of installedSkillDirs()) {
			const real = realpath(dir);
			if (seen.has(real)) continue;
			seen.add(real);
			const info = readLoosely(readText(path.join(dir, 'SKILL.md')) ?? '');
			rows.push([info.name ?? path.basename(dir), info.manual ? 'manual' : 'model', shown(dir), oneLine(info.description, LIST_DESCRIPTION_MAX)]);
		}
	}
	process.stdout.write(rows.map(r => r.join('\t')).join('\n') + '\n');
}

function commandCheck(args) {
	const all = args.includes('--all');
	const folders = args.filter(a => a !== '--all');
	if (!all && !folders.length) fail('check: name one or more skill folders, or pass --all');
	const repo = findRepo();
	if (all && !repo) fail('check --all: no skills repository found; run from inside it or set SKILLS_REPO');

	const targets = all ? repoSkills(repo).map(s => s.dir) : folders.map(f => path.resolve(f));
	const report = [];
	let checked = 0;
	const contexts = new Map(); // one per repository
	const contextFor = dir => {
		const r = repoAbove(realpath(dir)) ?? (all ? repo : null);
		if (!r) return { repo: null };
		if (!contexts.has(r)) {
			const names = new Map();
			for (const s of repoSkills(r)) {
				const n = readLoosely(readText(path.join(s.dir, 'SKILL.md')) ?? '').name;
				if (n) names.set(n, [...(names.get(n) ?? []), realpath(s.dir)]);
			}
			contexts.set(r, { repo: r, names, readme: readText(path.join(r, 'README.md')) });
		}
		return contexts.get(r);
	};

	for (const dir of targets) {
		if (!isDir(dir)) {
			report.push({ level: 'error', file: dir, line: null, message: 'not a folder' });
			continue;
		}
		checkSkill(dir, contextFor(dir), report);
		checked += 1;
	}
	if (all) {
		const readme = readText(path.join(repo, 'README.md'));
		for (const m of (readme ?? '').matchAll(/\]\((skills\/[^)\s]+\/SKILL\.md)\)/g)) {
			if (!isFile(path.join(repo, m[1]))) report.push({ level: 'warn', file: path.join(repo, 'README.md'), line: null, message: `links ${m[1]}, which does not exist` });
		}
	}

	report.sort((a, b) => a.file.localeCompare(b.file) || (a.line ?? 0) - (b.line ?? 0));
	for (const r of report) process.stdout.write(`${r.level.padEnd(5)}  ${shown(r.file)}${r.line ? `:${r.line}` : ''}  ${r.message}\n`);
	const errors = report.filter(r => r.level === 'error').length;
	const warnings = report.length - errors;
	const plural = (n, word) => `${n} ${word}${n === 1 ? '' : 's'}`;
	process.stdout.write(`${plural(checked, 'skill')} checked: ${plural(errors, 'error')}, ${plural(warnings, 'warning')}\n`);
	process.exitCode = errors ? 1 : 0;
}

function main([command, ...args]) {
	switch (command) {
		case 'repo': commandRepo(); break;
		case 'list': commandList(args); break;
		case 'check': commandCheck(args); break;
		case 'help': case '--help': case '-h': case undefined: process.stdout.write(USAGE); break;
		default: fail(`unknown command ${command}; see \`node skill.mjs help\``);
	}
}

// Run only when started as a script, so tests can import the parser.
if (process.argv[1] && realpath(process.argv[1]) === realpath(SCRIPT)) main(process.argv.slice(2));

export { parseFrontmatter };

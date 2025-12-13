#!/usr/bin/env node
require('dotenv').config();
const fs = require('fs');
const { execSync } = require('child_process');

const API_BASE = process.env.API_BASE || 'http://127.0.0.1:13001/api';
const TOKEN = process.env.NOCOBASE_API_TOKEN || '';

if (!TOKEN) {
  console.warn('Warning: NOCOBASE_API_TOKEN not found in environment. Some actions will fail.');
}

async function api(path, method = 'GET', body = null) {
  const url = `${API_BASE}${path}`;
  const headers = {
    Accept: 'application/json',
  };
  if (TOKEN) headers['Authorization'] = `Bearer ${TOKEN}`;
  if (body) headers['Content-Type'] = 'application/json; charset=utf-8';

  const opts = {
    method,
    headers,
  };
  if (body) opts.body = JSON.stringify(body);

  const res = await fetch(url, opts);
  const text = await res.text();
  try {
    return { status: res.status, body: JSON.parse(text) };
  } catch (e) {
    return { status: res.status, body: text };
  }
}

async function createRole(name, displayName = name) {
  return api('/roles:create', 'POST', { values: { name: name, displayName } });
}

async function createRoles(names = []) {
  const results = {};
  for (const n of names) {
    try {
      const r = await createRole(n);
      results[n] = r;
      console.log(`${n}: ${r.status}`);
    } catch (err) {
      results[n] = { status: 'error', message: err.message };
      console.error(`${n}: error ${err.message}`);
    }
  }
  fs.mkdirSync('exports', { recursive: true });
  fs.writeFileSync('exports/roles_created.json', JSON.stringify(results, null, 2), 'utf8');
  return results;
}

async function exportUISchemas(out = 'exports/initialStateUI.json') {
  const r = await api('/uiSchemas:list?pageSize=1000', 'GET');
  fs.mkdirSync('exports', { recursive: true });
  fs.writeFileSync(out, JSON.stringify(r, null, 2), 'utf8');
  return r;
}

function dumpDbSql(outSql = 'exports/initialStateBd.sql', fallbackCopy = 'exports/initialStateBd.sqlite') {
  fs.mkdirSync('exports', { recursive: true });
  try {
    // try sqlite3 CLI
    execSync(`sqlite3 ./db.sqlite .dump > ${outSql}`, { stdio: 'inherit' });
    return { type: 'sql', path: outSql };
  } catch (e) {
    // fallback copy
    fs.copyFileSync('./db.sqlite', fallbackCopy);
    return { type: 'copy', path: fallbackCopy };
  }
}

// Set role titles from snapshot located at exports/initial_state/roles.json
async function setRoleTitlesFromSnapshot(snapshotPath = 'exports/initial_state/roles.json') {
  if (!fs.existsSync(snapshotPath)) {
    throw new Error(`Snapshot file not found: ${snapshotPath}`);
  }
  const content = JSON.parse(fs.readFileSync(snapshotPath, 'utf8'));
  const results = {};
  for (const humanKey of Object.keys(content)) {
    const entry = content[humanKey];
    const generatedName = entry?.body?.data?.name || entry?.data?.name || null;
    if (!generatedName) {
      console.warn(`Skipping ${humanKey}: generated role name not found in snapshot`);
      results[humanKey] = { status: 'skipped', reason: 'no generated name' };
      continue;
    }
    try {
      // update role title using roles:update?filterByTk=<generatedName>
      const res = await api(`/roles:update?filterByTk=${encodeURIComponent(generatedName)}`, 'POST', {
        title: humanKey,
      });
      results[humanKey] = res;
      console.log(`Updated ${humanKey} (tk=${generatedName}): ${res.status}`);
    } catch (err) {
      results[humanKey] = { status: 'error', message: err.message };
      console.error(`Error updating ${humanKey}: ${err.message}`);
    }
  }
  fs.mkdirSync('exports', { recursive: true });
  fs.writeFileSync('exports/roles_update_results.json', JSON.stringify(results, null, 2), 'utf8');
  return results;
}

// Create user (returns created user data)
async function createUser(values = {}) {
  let res = await api('/users:create', 'POST', { values });
  if (res.status !== 200) {
    res = await api('/users:create', 'POST', values);
  }
  return res;
}

async function getRoleByName(roleTk) {
  const res = await api(`/roles:get?filterByTk=${encodeURIComponent(roleTk)}`, 'GET');
  return res;
}

async function updateUserRoleById(userId, roleId) {
  // update user by id (userId is numeric)
  const res = await api(`/users:update?filterByTk=${encodeURIComponent(userId)}`, 'POST', { roleId });
  return res;
}

// Fix assignments: use existing role ids and set users.roleId
async function fixUserRoleAssignments(
  snapshotRolesPath = 'exports/initial_state/roles.json',
  usersCreatedPath = 'exports/users_created.json',
) {
  if (!fs.existsSync(snapshotRolesPath)) throw new Error('roles snapshot missing');
  if (!fs.existsSync(usersCreatedPath)) throw new Error('users_created.json missing');
  const roles = JSON.parse(fs.readFileSync(snapshotRolesPath, 'utf8'));
  const users = JSON.parse(fs.readFileSync(usersCreatedPath, 'utf8'));
  const results = {};
  for (const uname of Object.keys(users)) {
    const u = users[uname];
    const userId = (u.create && u.create.body && u.create.body.data && u.create.body.data.id) || null;
    if (!userId) {
      results[uname] = { status: 'skipped', reason: 'no user id' };
      continue;
    }
    // map username to role key (teacher_test -> teacher)
    const roleKey = uname.split('_')[0];
    const roleEntry = roles[roleKey];
    const roleTk = roleEntry?.body?.data?.name || roleEntry?.data?.name || null;
    if (!roleTk) {
      results[uname] = { status: 'skipped', reason: 'role tk missing' };
      continue;
    }
    // fetch role to get id
    const roleRes = await getRoleByName(roleTk);
    if (roleRes.status !== 200) {
      results[uname] = { status: 'error', reason: 'role fetch failed', roleRes };
      continue;
    }
    const roleId =
      (roleRes.body && roleRes.body.data && roleRes.body.data.id) ||
      (Array.isArray(roleRes.body.data) && roleRes.body.data[0] && roleRes.body.data[0].id) ||
      null;
    if (!roleId) {
      results[uname] = { status: 'error', reason: 'role id not found', roleRes };
      continue;
    }
    const upd = await updateUserRoleById(userId, roleId);
    results[uname] = { userId, roleTk, roleId, update: upd };
    console.log(`Set roleId ${roleId} for user ${uname} (id=${userId}) -> ${upd.status}`);
  }
  fs.mkdirSync('exports', { recursive: true });
  fs.writeFileSync('exports/users_role_fix.json', JSON.stringify(results, null, 2), 'utf8');
  return results;
}

function help() {
  console.log(`api-script usage:
  node scripts/api-script.js createRoles teacher student parent   # create roles
  node scripts/api-script.js setRoleTitles                       # set role titles from exports/initial_state/roles.json
  node scripts/api-script.js createTestUsers                     # create test users and assign roles (previous method)
  node scripts/api-script.js fixUserRoles                        # fix assignments: set users.roleId using existing roles
  node scripts/api-script.js exportUI                            # export UI schemas to exports/initialStateUI.json
  node scripts/api-script.js dumpDb                              # dump DB to exports/initialStateBd.sql or copy sqlite
  node scripts/api-script.js help                                # this help

Environment:
  NOCOBASE_API_TOKEN - required for API calls
  API_BASE - optional, defaults to http://127.0.0.1:13001/api
`);
}

async function main() {
  const cmd = process.argv[2];
  const args = process.argv.slice(3);
  if (!cmd || cmd === 'help') return help();
  if (cmd === 'createRoles') {
    if (args.length === 0) {
      console.error('No role names provided');
      process.exit(1);
    }
    await createRoles(args);
    console.log('Saved exports/roles_created.json');
    return;
  }
  if (cmd === 'setRoleTitles') {
    await setRoleTitlesFromSnapshot();
    console.log('Saved exports/roles_update_results.json');
    return;
  }
  if (cmd === 'createTestUsers') {
    await createTestUsers();
    console.log('Saved exports/users_created.json');
    return;
  }
  if (cmd === 'fixUserRoles') {
    await fixUserRoleAssignments();
    console.log('Saved exports/users_role_fix.json');
    return;
  }
  if (cmd === 'exportUI') {
    const res = await exportUISchemas();
    console.log('Saved exports/initialStateUI.json', res.status);
    return;
  }
  if (cmd === 'dumpDb') {
    const res = dumpDbSql();
    console.log('DB export:', res);
    return;
  }
  help();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});

const fs = require('fs');
const path = require('path');
require('dotenv').config();

const token = process.env.NOCOBASE_API_TOKEN;
const base = 'http://127.0.0.1:13001';

async function createUser() {
  const response = await fetch(`${base}/api/users:create`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      username: 'correct_user',
      password: 'Password123!',
      nickname: 'Правильный Пользователь',
      email: 'correct@example.com',
    }),
  });

  const data = await response.json();
  fs.writeFileSync(
    path.join(__dirname, 'exports/initial_state/correct_user_created.json'),
    JSON.stringify(data, null, 2),
  );
  console.log('Пользователь создан. Ответ сохранен в exports/initial_state/correct_user_created.json');
}

createUser().catch(console.error);

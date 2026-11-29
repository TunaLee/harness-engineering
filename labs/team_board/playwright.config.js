// E2E 테스트 설정 — 테스트용 DB(data/test.db) · 포트 8801 로 서버를 따로 띄운다. 켜 둔 앱(8800)과 실제 데이터는 그대로.
//   npx playwright test            (처음 한 번: npm install · npx playwright install chromium)
const { defineConfig } = require("@playwright/test");
const path = require("path");

const TEST_DB = path.join(__dirname, "data", "test.db");

module.exports = defineConfig({
  testDir: "tests/e2e",
  globalSetup: require.resolve("./tests/e2e/reset-db.js"),
  workers: 1,
  reporter: "list",
  use: { baseURL: "http://127.0.0.1:8801", locale: "ko-KR" },
  webServer: {
    command: process.platform === "win32" ? "python server.py" : "python3 server.py",
    url: "http://127.0.0.1:8801/api/tasks",
    reuseExistingServer: false,
    env: { BOARD_DB: TEST_DB, BOARD_PORT: "8801" },
  },
});

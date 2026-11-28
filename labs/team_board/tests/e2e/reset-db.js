// E2E 테스트 시작 전 — 테스트용 DB(data/test.db)를 지워 mock 데이터 처음 상태에서 시작한다. 실제 data/board.db 는 그대로.
const fs = require("fs");
const path = require("path");

module.exports = async () => {
  const db = path.join(__dirname, "..", "..", "data", "test.db");
  if (fs.existsSync(db)) fs.unlinkSync(db);
};

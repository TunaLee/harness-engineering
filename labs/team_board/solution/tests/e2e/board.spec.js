// 팀 업무 협업 툴 E2E 테스트 (강사용 완성본) — 개발계획.md 완료 기준을 브라우저로 그대로 눌러 본다.
//   npx playwright test
const { test, expect } = require("@playwright/test");

const card = (page, title) => page.locator(".card", { hasText: title });
const ymd = (d) => d.toISOString().slice(0, 10);
const yesterday = () => { const d = new Date(); d.setDate(d.getDate() - 1); return ymd(d); };

async function addTask(page, title, owner, due) {
  await page.getByRole("button", { name: "+ 할 일" }).click();
  await page.locator('#taskForm input[name="title"]').fill(title);
  await page.locator('#taskForm select[name="owner"]').selectOption(owner);
  if (due) await page.locator('#taskForm input[name="due"]').fill(due);
  await page.getByRole("button", { name: "저장" }).click();
}

test.beforeEach(async ({ page }) => {
  await page.goto("/");
  await expect(page.locator("section.col")).toHaveCount(3);
});

test("F1 · 세 칸 보드와 개수", async ({ page }) => {
  await expect(page.locator("section.col h2")).toHaveText([/할 일\s*2/, /진행 중\s*2/, /완료\s*2/]);
});

test("F3 · 할 일 추가 후 새로고침해도 남음", async ({ page }) => {
  await addTask(page, "주간 보고서 작성", "김하늘", "2026-12-04");
  await expect(card(page, "주간 보고서 작성")).toBeVisible();
  await page.reload();
  await expect(card(page, "주간 보고서 작성")).toContainText("김하늘 · 12/4");
});

test("F3 · 할 일이 비면 저장하지 않음", async ({ page }) => {
  await page.getByRole("button", { name: "+ 할 일" }).click();
  await page.getByRole("button", { name: "저장" }).click();
  await expect(page.locator("#err")).toHaveText("할 일을 적어야 저장된다");
});

test("F4 · 기한 지남은 빨간 테두리 · 「기한 지남」 · 칸 맨 위", async ({ page }) => {
  await addTask(page, "어제까지 할 일", "박서연", yesterday());
  const c = card(page, "어제까지 할 일");
  await expect(c).toHaveClass(/late/);
  await expect(c.locator("em")).toHaveText("기한 지남");
  await expect(page.locator("section.col").first().locator(".card").first()).toHaveClass(/late/);
});

test("F4 · 기한 미정은 기한 지남이 아님", async ({ page }) => {
  await expect(card(page, "보안팀 미팅 잡기")).not.toHaveClass(/late/);
});

test("F5 · 다음 단계로 옮기고, 완료되면 기한 지남 표시가 사라짐", async ({ page }) => {
  await addTask(page, "옮길 할 일", "이준호", yesterday());
  for (const to of ["진행 중", "완료"]) {
    await card(page, "옮길 할 일").click();
    await page.getByRole("button", { name: "다음 단계 ▶" }).click();
    await expect(page.locator("section.col").filter({ hasText: to }).locator(".card", { hasText: "옮길 할 일" })).toBeVisible();
  }
  await expect(card(page, "옮길 할 일")).not.toHaveClass(/late/);
});

test("F5 · 삭제하면 사라짐", async ({ page }) => {
  await addTask(page, "지울 할 일", "최민재");
  await card(page, "지울 할 일").click();
  await page.getByRole("button", { name: "삭제" }).click();
  await expect(card(page, "지울 할 일")).toHaveCount(0);
  await page.reload();
  await expect(card(page, "지울 할 일")).toHaveCount(0);
});

test("회의록 · 11/10 원본이 그대로 보임", async ({ page }) => {
  await page.getByRole("button", { name: "회의록" }).click();
  await page.locator("#mList li", { hasText: "11/10" }).click();
  await expect(page.locator("#mBody")).toContainText("언제까지인지 정하지 않음");
});

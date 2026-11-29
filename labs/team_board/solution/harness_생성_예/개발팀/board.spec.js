// 팀 업무 협업 툴 E2E — 피드백 3건(기한 지남 · 상태 변경/완료 이동 · 삭제) + 회귀
const { test, expect } = require("@playwright/test");
const fs = require("fs");

const TODAY = () => new Date(2026, 10, 17, 9, 0); // 로컬 11/17 09:00
const SHOT = (n) => `test-results/${n}.png`;
let seq = 0;

test.beforeAll(() => fs.mkdirSync("test-results", { recursive: true }));
test.beforeEach(async ({ page }) => {
  await page.clock.setFixedTime(TODAY());
});

const open = async (page) => {
  await page.goto("/");
  await expect(page.locator("section.col")).toHaveCount(3);
};
const col = (page, s) => page.locator(`section.col[data-step="${s}"]`);
const count = async (page, s) => Number(await col(page, s).locator(".count").innerText());
const card = (page, title) => page.locator(".card", { hasText: title });

// UI로 카드를 만든다 (시드는 읽기 전용)
async function addCard(page, title, owner = "김하늘", due = "") {
  await page.getByRole("button", { name: "+ 할 일" }).click();
  await page.locator('#taskForm input[name="title"]').fill(title);
  await page.locator('#taskForm select[name="owner"]').selectOption(owner);
  if (due) await page.locator('#taskForm input[name="due"]').fill(due);
  await page.getByRole("button", { name: "저장" }).click();
  await expect(card(page, title)).toBeVisible();
}
const uniq = (p) => `${p}-${Date.now()}-${++seq}`;

// ---------- #1 기한 지남 ----------
test("오늘이 11/17일 때 기한 11/16 카드에 「기한 지남」이 보인다", async ({ page }) => {
  await open(page);
  for (const t of ["프로모션 고객센터 안내문", "예산 증액안 승인 받기"]) {
    const c = card(page, t);
    await expect(c.getByText("기한 지남")).toBeVisible();
    await expect(c).toHaveClass(/late/);
    // 색만이 아니라 빨간 테두리가 실제로 적용되는지
    const color = await c.evaluate((e) => getComputedStyle(e).borderTopColor);
    const normal = await card(page, "인증 방식 비교표").evaluate((e) => getComputedStyle(e).borderTopColor);
    expect(color).not.toBe(normal);
  }
  await page.screenshot({ path: SHOT("01-late-board") });
});

test("완료 카드 · 기한 없는 카드 · 기한이 오늘 이후인 카드에는 기한 지남이 없다", async ({ page }) => {
  await open(page);
  // 완료 칸의 11/12, 11/13 카드는 기한이 지났어도 표시 없음
  await expect(col(page, "완료").getByText("기한 지남")).toHaveCount(0);
  await expect(card(page, "보안팀 미팅 잡기").getByText("기한 지남")).toHaveCount(0);
  await expect(card(page, "보안팀 미팅 잡기").getByText("기한 미정")).toBeVisible();
  await expect(card(page, "인증 방식 비교표").getByText("기한 지남")).toHaveCount(0);
  await expect(page.getByTestId("late-badge")).toHaveCount(2);
});

test("기한이 오늘(11/17)인 카드는 지난 것이 아니다", async ({ page }) => {
  await open(page);
  const t = uniq("오늘기한");
  await addCard(page, t, "김하늘", "2026-11-17");
  await expect(card(page, t).getByText("기한 지남")).toHaveCount(0);
});

test("기한 지남 카드가 같은 칸 맨 위에 온다", async ({ page }) => {
  await open(page);
  // 할 일 칸: 기한 없는 「보안팀 미팅」보다 11/16 카드가 위
  const todo = await col(page, "할 일").locator(".card b").allInnerTexts();
  expect(todo.indexOf("프로모션 고객센터 안내문")).toBeLessThan(todo.indexOf("보안팀 미팅 잡기"));
  // 더 늦은 기한(11/30)을 앞에 둘 이유가 없도록: 기한 지남(11/10)과 미래(11/18) 카드를 추가
  const fut = uniq("미래"), past = uniq("과거");
  await addCard(page, fut, "박서연", "2026-11-18");
  await addCard(page, past, "박서연", "2026-11-10");
  const titles = await col(page, "할 일").locator(".card b").allInnerTexts();
  expect(titles[0]).toBe(past);
  expect(titles.indexOf(past)).toBeLessThan(titles.indexOf(fut));
  const lateOnes = ["프로모션 고객센터 안내문", past];
  for (const l of lateOnes) expect(titles.indexOf(l)).toBeLessThan(titles.indexOf(fut));
  await page.screenshot({ path: SHOT("02-late-order") });
});

test("완료로 옮기면 기한 지남 표시가 사라진다", async ({ page }) => {
  await open(page);
  const t = uniq("지난카드");
  await addCard(page, t, "최민재", "2026-11-01");
  await expect(card(page, t).getByText("기한 지남")).toBeVisible();
  await card(page, t).click();
  await page.getByTestId("status-done").click();
  await expect(col(page, "완료").locator(".card", { hasText: t })).toBeVisible();
  await expect(card(page, t).getByText("기한 지남")).toHaveCount(0);
});

test("날짜를 11/12로 고정하면 11/16 카드는 지나지 않았다 (브라우저 오늘 기준)", async ({ page }) => {
  await page.clock.setFixedTime(new Date(2026, 10, 12, 9, 0));
  await open(page);
  // 앞선 테스트가 남긴 과거 기한 카드가 있을 수 있어 시드 카드만 본다
  for (const t of ["프로모션 고객센터 안내문", "예산 증액안 승인 받기"])
    await expect(card(page, t).getByText("기한 지남")).toHaveCount(0);
});

// ---------- #2 상태 변경 ----------
test("상세 창에 상태 버튼 3개가 있고 현재 상태가 눌린 상태로 보인다", async ({ page }) => {
  await open(page);
  await card(page, "인증 방식 비교표").click();
  await expect(page.locator("#detail")).toBeVisible();
  await expect(page.getByRole("button", { name: "상태 할 일" })).toBeVisible();
  await expect(page.getByRole("button", { name: "상태 진행 중" })).toHaveAttribute("aria-pressed", "true");
  await expect(page.getByRole("button", { name: "상태 완료" })).toBeVisible();
  await page.screenshot({ path: SHOT("03-detail") });
});

test("완료를 누르면 창이 닫히고 카드가 완료 칸으로 이동, 새로고침 후에도 유지", async ({ page }) => {
  await open(page);
  const t = uniq("완료이동");
  await addCard(page, t);
  const [todo0, done0] = [await count(page, "할 일"), await count(page, "완료")];
  await card(page, t).click();
  await page.getByTestId("status-done").click();
  await expect(page.locator("#detail")).not.toBeVisible();
  await expect(col(page, "완료").locator(".card", { hasText: t })).toBeVisible();
  await expect(col(page, "할 일").locator(".card", { hasText: t })).toHaveCount(0);
  expect(await count(page, "완료")).toBe(done0 + 1);
  expect(await count(page, "할 일")).toBe(todo0 - 1);
  await page.screenshot({ path: SHOT("04-moved-done") });
  await page.reload();
  await expect(col(page, "완료").locator(".card", { hasText: t })).toBeVisible();
  expect(await count(page, "완료")).toBe(done0 + 1);
});

test("진행 중 · 할 일로도 바꿀 수 있고(되돌리기 포함) 새로고침 후 유지", async ({ page }) => {
  await open(page);
  const t = uniq("상태왕복");
  await addCard(page, t);
  await card(page, t).click();
  await page.getByTestId("status-doing").click();
  await expect(col(page, "진행 중").locator(".card", { hasText: t })).toBeVisible();
  await page.reload();
  await expect(col(page, "진행 중").locator(".card", { hasText: t })).toBeVisible();
  await card(page, t).click();
  await page.getByTestId("status-done").click();
  await page.reload();
  await card(page, t).click();
  await page.getByTestId("status-todo").click();
  await page.reload();
  await expect(col(page, "할 일").locator(".card", { hasText: t })).toBeVisible();
});

test("담당자 필터를 건 상태에서 상태를 바꿔도 필터가 유지된다", async ({ page }) => {
  await open(page);
  const t = uniq("필터중");
  await addCard(page, t, "박서연");
  await page.locator("#who").selectOption("박서연");
  await card(page, t).click();
  await page.getByTestId("status-done").click();
  await expect(page.locator("#who")).toHaveValue("박서연");
  await expect(col(page, "완료").locator(".card", { hasText: t })).toBeVisible();
  await expect(card(page, "프로모션 고객센터 안내문")).toHaveCount(0);
});

test("상태 변경 요청이 서버 오류면 창에 오류가 보이고 목록은 그대로", async ({ page }) => {
  await open(page);
  const t = uniq("패치실패");
  await addCard(page, t);
  await page.route("**/api/tasks/*", (r) =>
    r.request().method() === "PATCH"
      ? r.fulfill({ status: 500, contentType: "application/json", body: JSON.stringify({ error: "서버 오류 테스트" }) })
      : r.continue());
  await card(page, t).click();
  await page.getByTestId("status-done").click();
  await expect(page.getByTestId("detail-error")).toHaveText("서버 오류 테스트");
  await expect(page.locator("#detail")).toBeVisible();
  await page.screenshot({ path: SHOT("05-patch-error") });
  await page.locator("#dClose").click();
  await expect(col(page, "할 일").locator(".card", { hasText: t })).toBeVisible();
});

// ---------- #3 삭제 ----------
test("삭제 → 확인 창 「정말 지울까요」 → 지우기: 카드와 개수가 줄고 새로고침 후에도 없다", async ({ page }) => {
  await open(page);
  const t = uniq("삭제대상");
  await addCard(page, t);
  const before = await count(page, "할 일");
  await card(page, t).click();
  await page.getByTestId("detail-delete").click();
  await expect(page.getByTestId("confirm-dialog")).toBeVisible();
  await expect(page.getByRole("heading", { name: "정말 지울까요" })).toBeVisible();
  await page.screenshot({ path: SHOT("06-confirm") });
  await page.getByTestId("confirm-delete").click();
  await expect(card(page, t)).toHaveCount(0);
  await expect(page.locator("#detail")).not.toBeVisible();
  expect(await count(page, "할 일")).toBe(before - 1);
  await page.reload();
  await expect(card(page, t)).toHaveCount(0);
  expect(await count(page, "할 일")).toBe(before - 1);
});

test("삭제 확인에서 취소하면 카드와 개수가 그대로", async ({ page }) => {
  await open(page);
  const t = uniq("삭제취소");
  await addCard(page, t);
  const before = await count(page, "할 일");
  let deletes = 0;
  page.on("request", (r) => r.method() === "DELETE" && deletes++);
  await card(page, t).click();
  await page.getByTestId("detail-delete").click();
  await page.getByTestId("confirm-cancel").click();
  await expect(page.getByTestId("confirm-dialog")).not.toBeVisible();
  await page.locator("#dClose").click();
  await expect(card(page, t)).toBeVisible();
  expect(await count(page, "할 일")).toBe(before);
  await page.reload();
  await expect(card(page, t)).toBeVisible();
  expect(deletes).toBe(0);
});

test("삭제 요청이 서버 오류면 목록이 안 바뀌고 오류가 보인다", async ({ page }) => {
  await open(page);
  const t = uniq("삭제실패");
  await addCard(page, t);
  await page.route("**/api/tasks/*", (r) =>
    r.request().method() === "DELETE"
      ? r.fulfill({ status: 500, contentType: "application/json", body: JSON.stringify({ error: "삭제 실패 테스트" }) })
      : r.continue());
  await card(page, t).click();
  await page.getByTestId("detail-delete").click();
  await page.getByTestId("confirm-delete").click();
  await expect(page.getByTestId("detail-error")).toHaveText("삭제 실패 테스트");
  await page.locator("#dClose").click();
  await expect(card(page, t)).toBeVisible();
});

test("완료 칸의 카드도 지울 수 있다", async ({ page }) => {
  await open(page);
  const t = uniq("완료삭제");
  await addCard(page, t);
  await card(page, t).click();
  await page.getByTestId("status-done").click();
  await expect(col(page, "완료").locator(".card", { hasText: t })).toBeVisible();
  const n = await count(page, "완료");
  await card(page, t).click();
  await page.getByTestId("detail-delete").click();
  await page.getByTestId("confirm-delete").click();
  await expect(card(page, t)).toHaveCount(0);
  expect(await count(page, "완료")).toBe(n - 1);
});

// ---------- 서버 직접 ----------
test("API: PATCH 없는 id → 404, 잘못된 상태 → 400, 빠진 상태 → 400, 깨진 JSON → 400", async ({ request }) => {
  const r404 = await request.patch("/api/tasks/99999", { data: { status: "완료" } });
  expect(r404.status()).toBe(404);
  expect((await r404.json()).error).toBeTruthy();
  const list = await (await request.get("/api/tasks")).json();
  const id = list[0].id;
  for (const data of [{ status: "끝남" }, {}, { status: "" }, { status: 1 }, []]) {
    const r = await request.patch(`/api/tasks/${id}`, { data });
    expect(r.status(), JSON.stringify(data)).toBe(400);
    expect((await r.json()).error).toBeTruthy();
  }
  const bad = await request.patch(`/api/tasks/${id}`, { headers: { "Content-Type": "application/json" }, data: "{not json" });
  expect(bad.status()).toBe(400);
  const after = await (await request.get("/api/tasks")).json();
  expect(after.find((t) => t.id === id).status).toBe(list[0].status);
});

test("API: PATCH 성공 응답은 GET 항목과 같은 필드, DELETE 후 404", async ({ request }) => {
  const c = await request.post("/api/tasks", { data: { title: uniq("api"), owner: "이준호", due: "" } });
  expect(c.ok()).toBeTruthy();
  const created = await c.json();
  const p = await request.patch(`/api/tasks/${created.id}`, { data: { status: "진행 중" } });
  expect(p.status()).toBe(200);
  const body = await p.json();
  const got = (await (await request.get("/api/tasks")).json()).find((t) => t.id === created.id);
  expect(body).toEqual(got);
  expect(Object.keys(got).sort()).toEqual(["due", "id", "owner", "source", "status", "title"]);
  const d = await request.delete(`/api/tasks/${created.id}`);
  expect(d.status()).toBe(200);
  expect((await d.json()).deleted).toBe(created.id);
  expect((await request.delete(`/api/tasks/${created.id}`)).status()).toBe(404);
  expect((await request.patch(`/api/tasks/${created.id}`, { data: { status: "완료" } })).status()).toBe(404);
  expect((await request.delete("/api/tasks/abc")).status()).toBe(404);
});

test("화면 ↔ API: 칸 개수와 카드 수가 /api/tasks 응답과 같다", async ({ page, request }) => {
  await open(page);
  const api = await (await request.get("/api/tasks")).json();
  for (const s of ["할 일", "진행 중", "완료"]) {
    const n = api.filter((t) => t.status === s).length;
    expect(await count(page, s)).toBe(n);
    await expect(col(page, s).locator(".card")).toHaveCount(n);
  }
  // 기한 지남 표시 수 = API에서 계산한 수 (오늘 11/17)
  const late = api.filter((t) => t.due && t.status !== "완료" && t.due < "2026-11-17").length;
  await expect(page.getByTestId("late-badge")).toHaveCount(late);
});

// ---------- 회귀 ----------
test("회귀: 할 일 추가, 기한 없는 카드는 「기한 미정」, 빈 제목은 막는다", async ({ page }) => {
  await open(page);
  const t = uniq("추가");
  const before = await count(page, "할 일");
  await addCard(page, t, "최민재");
  await expect(card(page, t).getByText("기한 미정")).toBeVisible();
  expect(await count(page, "할 일")).toBe(before + 1);
  await page.getByRole("button", { name: "+ 할 일" }).click();
  await page.getByRole("button", { name: "저장" }).click();
  await expect(page.locator("#err")).not.toBeEmpty();
  await page.getByRole("button", { name: "닫기" }).first().click();
});

test("회귀: 담당자별 보기", async ({ page }) => {
  await open(page);
  await page.locator("#who").selectOption("이준호");
  const owners = await page.locator(".card small").allInnerTexts();
  expect(owners.length).toBeGreaterThan(0);
  for (const o of owners) expect(o).toContain("이준호");
  await page.locator("#who").selectOption("전체");
  expect(await page.locator(".card").count()).toBeGreaterThan(owners.length);
});

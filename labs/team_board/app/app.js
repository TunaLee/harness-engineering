// 팀 할 일 보드 — 개발계획.md F1 ~ F5. 할 일은 서버(data/board.db)에 저장된다.
// 아직 만들지 않은 것: F4 기한 지남 표시 · F5 상태 변경 · 삭제 (TODO 표시)
const TEAM = ["김하늘", "이준호", "박서연", "최민재"];
const STEPS = ["할 일", "진행 중", "완료"];

const $ = (id) => document.getElementById(id);
const api = async (path, opt = {}) => {
  const r = await fetch(path, { headers: { "Content-Type": "application/json" }, ...opt });
  if (!r.ok) throw new Error((await r.json()).error || r.status);
  return r.status === 204 ? null : r.json();
};
const md = (d) => (d ? `${Number(d.slice(5, 7))}/${Number(d.slice(8, 10))}` : "기한 미정");

// TODO F4 기한 지남 — 기한이 오늘보다 앞이고 완료가 아니면 true
const late = (t) => false;

let tasks = [];
let opened = null;

// F2 담당자별 보기
$("who").innerHTML = ["전체", ...TEAM].map((n) => `<option>${n}</option>`).join("");
$("who").onchange = render;

async function load() {
  tasks = await api("/api/tasks");
  render();
}

// F1 보드
function render() {
  const who = $("who").value;
  const list = tasks.filter((t) => who === "전체" || t.owner === who);
  $("board").innerHTML = STEPS.map((s) => {
    const cards = list.filter((t) => t.status === s)
      .sort((a, b) => late(b) - late(a) || (a.due || "9").localeCompare(b.due || "9"));
    return `<section class="col"><h2>${s} <span>${cards.length}</span></h2>${cards.map((t) =>
      `<div class="card${late(t) ? " late" : ""}" data-id="${t.id}"><b>${t.title}</b>
       <small>${t.owner} · ${md(t.due)}${late(t) ? ' <em>기한 지남</em>' : ""}</small></div>`).join("")}</section>`;
  }).join("");
  document.querySelectorAll(".card").forEach((c) => (c.onclick = () => openDetail(Number(c.dataset.id))));
}

// F3 할 일 추가
$("add").onclick = () => {
  const f = $("taskForm");
  f.reset();
  f.owner.innerHTML = TEAM.map((n) => `<option>${n}</option>`).join("");
  $("err").textContent = "";
  $("form").showModal();
};
$("taskForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const f = e.target;
  const t = { title: f.title.value.trim(), owner: f.owner.value, due: f.due.value };
  if (!t.title) { $("err").textContent = "할 일을 적어야 저장된다"; return; }
  await api("/api/tasks", { method: "POST", body: JSON.stringify(t) });
  $("form").close();
  load();
});
$("close").onclick = () => $("form").close();

// 상세 창
function openDetail(id) {
  opened = tasks.find((t) => t.id === id);
  $("dTitle").textContent = opened.title;
  $("dInfo").textContent = `${opened.owner} · ${md(opened.due)} · ${opened.status}`;
  $("dTodo").textContent = "";
  $("detail").showModal();
}
$("dClose").onclick = () => $("detail").close();

// TODO F5 상태 변경 · 삭제 — 「다음 단계」 · 「이전 단계」 · 「삭제」 버튼 (서버 PATCH · DELETE 도 함께)
// 시작 버전: 버튼을 누르면 아직 없는 기능이라고만 알린다 (F5 를 만들 때 이 부분을 바꾼다)
const TODO_NOTE = " · 아직 없음: 기한 지남 표시(F4) · 상태 변경 · 삭제(F5) — 7장 실습에서 만든다";
["dNext", "dPrev", "dDel"].forEach((id) => ($(id).onclick = () => ($("dTodo").textContent = "아직 없는 기능 · 개발계획.md F5 · 7장 실습에서 만든다")));

load();

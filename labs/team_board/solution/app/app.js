// 팀 할 일 보드 — 개발계획.md F1 ~ F5 (강사용 완성본). 할 일은 서버(data/board.db)에 저장된다.
const TEAM = ["김하늘", "이준호", "박서연", "최민재"];
const STEPS = ["할 일", "진행 중", "완료"];

const $ = (id) => document.getElementById(id);
const api = async (path, opt = {}) => {
  const r = await fetch(path, { headers: { "Content-Type": "application/json" }, ...opt });
  if (!r.ok) throw new Error((await r.json()).error || r.status);
  return r.status === 204 ? null : r.json();
};
const md = (d) => (d ? `${Number(d.slice(5, 7))}/${Number(d.slice(8, 10))}` : "기한 미정");
const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };

// F4 기한 지남 — 기한이 오늘보다 앞이고 완료가 아니면 (기한 미정은 제외)
const late = (t) => t.status !== "완료" && !!t.due && t.due < today();

let tasks = [];
let opened = null;

$("who").innerHTML = ["전체", ...TEAM].map((n) => `<option>${n}</option>`).join("");
$("who").onchange = render;

async function load() {
  tasks = await api("/api/tasks");
  render();
}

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

function openDetail(id) {
  opened = tasks.find((t) => t.id === id);
  $("dTitle").textContent = opened.title;
  $("dInfo").textContent = `${opened.owner} · ${md(opened.due)} · ${opened.status}`;
  const i = STEPS.indexOf(opened.status);
  $("dPrev").disabled = i === 0;
  $("dNext").disabled = i === STEPS.length - 1;
  $("detail").showModal();
}
$("dClose").onclick = () => $("detail").close();

// F5 상태 변경 · 삭제
const move = async (n) => {
  await api(`/api/tasks/${opened.id}`, { method: "PATCH", body: JSON.stringify({ status: STEPS[STEPS.indexOf(opened.status) + n] }) });
  $("detail").close();
  load();
};
$("dNext").onclick = () => move(1);
$("dPrev").onclick = () => move(-1);
$("dDel").onclick = async () => { await api(`/api/tasks/${opened.id}`, { method: "DELETE" }); $("detail").close(); load(); };

load();

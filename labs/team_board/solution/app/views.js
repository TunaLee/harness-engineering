// 탭 · 회의록 · 캘린더 · 팀 채널 — 읽기 화면 (서버 /api/meetings · /api/events · /api/messages)
const $$ = (s) => document.querySelectorAll(s);
const get = (p) => fetch(p).then((r) => r.json());
const mmdd = (d) => d.slice(5).replace("-", "/");

// 탭마다 무엇을 보는 화면인지 한 줄
const HINT = {
  board: "팀 할 일 · 할 일 → 진행 중 → 완료 · 카드 클릭 = 상세 · 「+ 할 일」 = 추가",
  meetings: "회의 기록 원본 · 읽기 전용 · 왼쪽에서 회의를 고르면 본문",
  events: "팀 일정 · 읽기 전용",
  messages: "팀 메신저 대화 · 읽기 전용",
};
const hint = (v) => (document.getElementById("hint").textContent = HINT[v] + (v === "board" && typeof TODO_NOTE !== "undefined" ? TODO_NOTE : ""));
hint("board");

$$("#tabs button").forEach((b) => (b.onclick = () => {
  $$("#tabs button").forEach((x) => x.classList.toggle("on", x === b));
  ["board", "meetings", "events", "messages"].forEach((v) => (document.getElementById("v-" + v).hidden = v !== b.dataset.v));
  hint(b.dataset.v);
  document.querySelector(".tools").style.visibility = b.dataset.v === "board" ? "visible" : "hidden";
  const show = { meetings: showMeetings, events: showEvents, messages: showMessages }[b.dataset.v];
  if (show) show();
}));

async function showMeetings() {
  const ms = await get("/api/meetings");
  document.getElementById("mList").innerHTML = ms.map((m) =>
    '<li class="pick" data-id="' + m.id + '"><b>' + m.title + "</b><small>" + m.attendees + "</small></li>").join("");
  $$("#mList li").forEach((li) => (li.onclick = async () => {
    $$("#mList li").forEach((x) => x.classList.toggle("on", x === li));
    document.getElementById("mBody").textContent = (await get("/api/meetings/" + li.dataset.id)).body;
  }));
}

async function showEvents() {
  const es = await get("/api/events");
  document.getElementById("eList").innerHTML = es.map((e) =>
    "<li><b>" + mmdd(e.date) + " " + e.start + "~" + e.end + " · " + e.title + "</b><small>" + e.attendees + " · " + e.place + "</small></li>").join("");
}

async function showMessages() {
  const ms = await get("/api/messages");
  document.getElementById("cList").innerHTML = ms.map((m) =>
    "<li><small>#" + m.channel + " · " + mmdd(m.date) + " " + m.time + "</small><b>" + m.author + "</b>" + m.text + "</li>").join("");
}

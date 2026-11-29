// 탭 · 회의록 · 캘린더 · 팀 채널 — 읽기 화면 (서버 /api/meetings · /api/events · /api/messages)
const $$ = (s) => document.querySelectorAll(s);
const get = (p) => fetch(p).then((r) => r.json());
const mmdd = (d) => d.slice(5).replace("-", "/");


$$("#tabs button").forEach((b) => (b.onclick = () => {
  $$("#tabs button").forEach((x) => x.classList.toggle("on", x === b));
  ["board", "meetings", "events", "messages"].forEach((v) => (document.getElementById("v-" + v).hidden = v !== b.dataset.v));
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

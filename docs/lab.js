const $ = id => document.getElementById(id);
const num = i => String(i + 1).padStart(2, "0");
const escapeText = s => s.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
let state = { scores: {}, dark: matchMedia("(prefers-color-scheme: dark)").matches };
function persist(read = false) {
  try {
    if (read) Object.assign(state, JSON.parse(localStorage.getItem("streamlit-lab-v1")));
    else localStorage.setItem("streamlit-lab-v1", JSON.stringify(state));
  } catch {
    $("notice").textContent = "브라우저 저장소를 사용할 수 없어 이 화면에서만 진도를 유지합니다.";
  }
}
persist(true);
document.documentElement.classList.toggle("dark", state.dark);
$("theme").onclick = () => {
  state.dark = document.documentElement.classList.toggle("dark");
  persist();
};

const setup = `<details id="setup"><summary>실습 준비 · 설치부터 첫 실행까지</summary>
<p>처음이라면 기초 1차시부터 한 줄씩 따라 하세요. 강의와 퀴즈는 브라우저에서, 실습 앱은 Python 3.12가 설치된 컴퓨터에서 실행합니다.</p>
<p>GitHub의 Code → Download ZIP으로 저장소를 받아 압축을 푼 뒤 basics와 projects 폴더가 보이는 위치에서 터미널을 여세요. 아래 명령으로 가상환경을 만드세요.</p>
<pre>python -m venv .venv</pre>
<p>Windows PowerShell에서는 첫 줄, macOS와 Linux에서는 두 번째 줄만 실행하세요. macOS에서 python이 없으면 위 명령에 python3를 쓰세요.</p>
<pre>.venv\\Scripts\\Activate.ps1
source .venv/bin/activate</pre>
<pre>python -m pip install -r projects/requirements.txt
python -m streamlit run basics/01.py</pre>
<p>터미널의 Local URL을 열어 오늘의 교실 제목을 확인하세요. 종료는 Ctrl+C입니다. 다음 차시는 파일 번호를 바꾸세요. 설치 오류가 나면 python -V와 python -m pip show streamlit으로 현재 환경을 확인하세요.</p>
<p>저장소 없이 실습하려면 아래 명령으로 패키지를 설치하고 기초 1차시에서 내려받은 파일이 있는 폴더에서 python -m streamlit run basic01.py처럼 실행하세요.</p>
<pre>python -m pip install streamlit==1.66.0 pandas==3.0.6</pre>
<a href="https://docs.streamlit.io/get-started/installation">공식 설치 안내 ↗</a></details>`;

// Preserve project URLs and saved score keys 0–9 while teaching basics first.
const projects = lessons.map((_, i) => i);
const starters = basics.map((_, i) => projects.length + i);
lessons.push(...basics);
const order = [...starters, ...projects];
const isBasic = i => starters.includes(i);
const localIndex = i => isBasic(i) ? starters.indexOf(i) : i;
const route = i => isBasic(i) ? "#basic-" + (localIndex(i)+1) : "#lesson-" + (i+1);
const titleOf = i => (isBasic(i) ? "기초 " : "프로젝트 ") + num(localIndex(i));
function cards(ids) {
  return ids.map(i => {
    const l = lessons[i];
    return `<a class="card" href="${route(i)}"><span class="num">${num(localIndex(i))}</span>
      <div><small>${l.topic}　${state.scores[i] == null ? "↗" : "✓ 최고 "+state.scores[i]+"/10"}</small>
      <h3>${l.title}</h3><p>${l.intro}</p></div></a>`;
  }).join("");
}

function walkthrough(l, i) {
  const blocks = samples[i].trim().split(/\n\n/);
  return `<h2>한 단계씩 따라 쓰기</h2>
    <p>빈 파일을 <code>practice.py</code>로 저장하세요. 아래 코드를 순서대로 같은 파일 끝에 추가합니다. 첫 단계를 저장한 뒤 터미널에서 다음 명령을 한 번 실행하세요.</p>
    <pre>python -m streamlit run practice.py</pre>
    <p>다음 단계부터는 저장 후 브라우저에서 Rerun을 누르세요. 실행 전에 어떤 화면이 나올지 먼저 예상해 보세요.</p>
    ${l.steps.map((step,n)=>`<section class="step"><h3>${n+1}단계 · ${["시작하기", "기능 더하기", "화면 완성하기"][n]}</h3>
      <pre><code>${escapeText(blocks[n])}</code></pre>
      <p>${escapeText(step.line)}</p>
      <details><summary>예상 화면 확인</summary>${escapeText(step.result)}</details></section>`).join("")}
    <div class="callout"><b>막혔다면</b><br>${escapeText(l.debug)}</div>
    <h3>완성본과 비교하기</h3><p>저장소를 내려받았다면 아래 명령으로 완성 예제를 실행할 수 있습니다. 실행 중인 서버를 먼저 Ctrl+C로 종료하세요.</p>`;
}

function home() {
  const next = order.find(i => state.scores[i] == null);
  const done = order.filter(i => state.scores[i] != null).length;
  $("app").innerHTML = `<header><div>
    <p>STREAMLIT LAB　 /　 PYTHON</p>
    <h1>파이썬으로 만드는<br><strong>나의 첫 데이터 앱</strong></h1>
    <p>기초 5차시로 첫 화면을 만들고 프로젝트 10개에 도전하세요.<br>매 차시 퀴즈 10문제씩, 총 150문제로 복습합니다.</p>
    <a class="btn" href="${route(next ?? starters[0])}">${next == null ? "처음부터 복습" : titleOf(next) + (done ? " 이어서 보기" : " 시작하기")} →</a>
    </div><div class="preview">
    <div class="row spread"><strong style="color:#106550">교실 전력 리포트</strong><span>월 — 금</span></div>
    <h2>100 kWh</h2>주간 사용량 · 목표 초과 3일
    <svg viewBox="0 0 300 143" role="img" aria-label="월 16, 화 21, 수 22, 목 18, 금 23 킬로와트시">
    ${[16,21,22,18,23].map((v,i)=>`<rect x="${12+i*60}" y="${119-v*4}" width="36" height="${v*4}" rx="6" fill="${v>20?"#ff785b":"#178b70"}"/><text x="${30+i*60}" y="139" text-anchor="middle" font-size="13">${"월화수목금"[i]}</text>`).join("")}
    <path d="M0 39H300" stroke="#163932" stroke-dasharray="5 4"/></svg></div></header>
    <section class="progress"><div class="row spread"><b>퀴즈 완료</b><span>${done} / ${order.length}차시</span></div><progress aria-label="완료 차시" max="${order.length}" value="${done}"></progress></section>
    ${setup}<h2 id="course">1부　처음 배우는 Streamlit</h2>
    <p>기초 5차시 · 짧은 코드를 따라 쓰며 입력과 출력, 조건문을 익힙니다.</p>
    <div class="grid">${cards(starters)}</div>
    <h2 id="projects">2부　프로젝트로 익히기</h2>
    <p>프로젝트 10차시 · 익숙한 기능부터 조합해 데이터 앱을 만듭니다.</p>
    <div class="grid">${cards(projects)}</div>`;
}

function study(i) {
  const l = lessons[i];
  const file = num(localIndex(i)) + ".py";
  const path = (isBasic(i) ? "basics/" : "projects/") + file;
  const following = order[order.indexOf(i) + 1];
  $("app").innerHTML = `<div class="lesson">
  <div class="row spread"><a href="#course">← 전체 차시</a><b>${titleOf(i)}　·　${l.topic}</b></div>
  <h1>${l.title}</h1><p>${l.intro}</p>${setup}
  <article><h2>핵심 개념</h2><p>${l.concept}</p>
  <a href="https://docs.streamlit.io/develop/api-reference/${l.ref}" target="_blank" rel="noopener">공식 API 참고 ↗</a></article>
  <article>${isBasic(i) ? walkthrough(l,i) : `<h2>직접 만들기</h2><ol><li>${l.first}</li><li>${l.second}</li></ol>`}
  <pre>python -m streamlit run ${path}</pre>
  <a class="btn" download="${isBasic(i) ? "basic" : ""}${file}" href="data:text/plain;charset=utf-8,${encodeURIComponent(samples[i])}">완성 코드 다운로드 ↓</a>
  <details><summary>전체 소스 펼치기</summary><pre><code>${escapeText(samples[i])}</code></pre></details>
  <div class="callout"><b>완성 확인</b><br>${l.check}</div>
  <h3>한 걸음 더</h3>${l.challenge}</article>
  <article id="quiz"></article>
  <div class="row spread"><a href="#course">강의 목록</a>
  ${following != null ? `<a href="${route(following)}">${titleOf(following)} · ${lessons[following].title} →</a>` : ""}</div></div>`;
  const quiz = $("quiz");
  quiz.innerHTML = '<h2>마무리 퀴즈 · 10문항</h2><p>답을 고르면 바로 풀이가 나옵니다. 마지막 문제까지 풀면 점수가 기록됩니다.</p><button class="primary">퀴즈 시작 →</button>';
  quiz.querySelector("button").onclick = () => runQuiz(i, l.quiz);
}

function runQuiz(i, list) {
  const quiz = $("quiz"), missed = [];
  let n = 0;
  function show() {
    const [prompt, correct, b, c, why] = list[n];
    const choices = [correct, b, c];
    for (let k = 2; k > 0; k--) {
      const j = Math.floor(Math.random() * (k+1));
      [choices[k], choices[j]] = [choices[j], choices[k]];
    }
    quiz.innerHTML = `<p><b>문제 ${n+1} / ${list.length}</b></p>
      <h3 tabindex="-1">${escapeText(prompt)}</h3>
      ${choices.map(x=>`<button class="choice">${escapeText(x)}</button>`).join("")}
      <div role="status"></div><button id="next" class="primary" hidden>${n+1===list.length?"결과 보기":"다음 문제"} →</button>`;
    quiz.querySelector("h3").focus({preventScroll:true});
    quiz.scrollIntoView({block:"start"});
    const buttons = quiz.querySelectorAll(".choice");
    buttons.forEach((button, j) => button.onclick = () => {
      const ok = choices[j] === correct;
      if (!ok) {
        missed.push(list[n]);
        button.classList.add("no");
      }
      buttons.forEach(el => el.disabled = true);
      buttons[choices.indexOf(correct)].classList.add("yes");
      const answer = quiz.querySelector("[role=status]");
      answer.className = "callout";
      answer.textContent = (ok ? "정답입니다. " : "정답은 ‘"+correct+"’입니다. ") + why;
      if (n+1 === list.length && list === lessons[i].quiz) {
        state.scores[i] = Math.max(state.scores[i] || 0, list.length - missed.length);
        persist();
      }
      $("next").hidden = false;
      $("next").onclick = () => ++n < list.length ? show() : finish();
      $("next").focus();
    });
  }
  function finish() {
    const next = order[order.indexOf(i) + 1];
    quiz.innerHTML = `<h2 tabindex="-1">${list === lessons[i].quiz ? "전체" : "오답 복습"} 결과　${list.length-missed.length} / ${list.length}</h2>
    <p>전체 퀴즈 최고 점수　${state.scores[i]} / 10</p>
    <div class="row">${missed.length ? '<button id="retry">오답만 다시 풀기</button>' : ""}
    <button id="again">전체 다시 풀기</button>
    <a href="${next == null ? "#course" : route(next)}">${next == null ? "강의 목록" : titleOf(next) + " 시작하기"} →</a></div>`;
    if (missed.length) $("retry").onclick = () => runQuiz(i, missed);
    $("again").onclick = () => runQuiz(i, lessons[i].quiz);
    quiz.querySelector("h2").focus();
  }
  show();
}

function render() {
  const hash = location.hash.slice(1);
  const i = order.find(id => route(id) === "#" + hash);
  if (i != null) study(i);
  else home();
  document.title = $("app").querySelector("h1").innerText.replace("\n"," ")+" · Streamlit Lab";
  if (hash === "setup") $("setup").open = true;
  if (hash === "setup" || hash === "course") $(hash).scrollIntoView();
  else window.scrollTo(0,0);
}
window.addEventListener("hashchange",render);
render();

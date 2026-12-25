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
<p>파이썬의 변수, 조건문, 리스트를 아는 학습자를 위한 과정입니다. 강의와 퀴즈는 브라우저에서, 실습 앱은 Python 3.12가 설치된 컴퓨터에서 실행합니다.</p>
<p>GitHub의 Code → Download ZIP으로 저장소를 받아 압축을 푼 뒤 projects 폴더가 보이는 위치에서 터미널을 여세요. 아래 명령으로 가상환경을 만드세요.</p>
<pre>python -m venv .venv</pre>
<p>Windows PowerShell에서는 첫 줄, macOS와 Linux에서는 두 번째 줄만 실행하세요. macOS에서 python이 없으면 위 명령에 python3를 쓰세요.</p>
<pre>.venv\\Scripts\\Activate.ps1
source .venv/bin/activate</pre>
<pre>python -m pip install -r projects/requirements.txt
python -m streamlit run projects/01.py</pre>
<p>터미널의 Local URL을 열어 명함을 확인하세요. 종료는 Ctrl+C입니다. 다음 차시는 파일 번호를 바꾸세요. 설치 오류가 나면 python -V와 python -m pip show streamlit으로 현재 환경을 확인하세요.</p>
<p>저장소 없이 실습하려면 아래 명령으로 패키지를 설치하고 각 차시에서 내려받은 파일이 있는 폴더에서 python -m streamlit run 01.py처럼 실행하세요.</p>
<pre>python -m pip install streamlit==1.66.0 pandas==3.0.6</pre>
<a href="https://docs.streamlit.io/get-started/installation">공식 설치 안내 ↗</a></details>`;

function home() {
  const next = lessons.findIndex((_, i) => state.scores[i] == null);
  const done = Object.keys(state.scores).length;
  $("app").innerHTML = `<header><div>
    <p>STREAMLIT LAB　 /　 PYTHON</p>
    <h1>파이썬으로 만드는<br><strong>나의 첫 데이터 앱</strong></h1>
    <p>동아리 명함부터 학교 전력 리포트까지.<br>프로젝트 10개를 만들고 퀴즈 100문제로 복습하세요.</p>
    <a class="btn" href="#lesson-${next < 0 ? 1 : next + 1}">${next < 0 ? "처음부터 복습" : next === 0 ? "1차시 시작하기" : (next + 1) + "차시 이어서 보기"} →</a>
    </div><div class="preview">
    <div class="row spread"><strong style="color:#106550">교실 전력 리포트</strong><span>월 — 금</span></div>
    <h2>100 kWh</h2>주간 사용량 · 목표 초과 3일
    <svg viewBox="0 0 300 143" role="img" aria-label="월 16, 화 21, 수 22, 목 18, 금 23 킬로와트시">
    ${[16,21,22,18,23].map((v,i)=>`<rect x="${12+i*60}" y="${119-v*4}" width="36" height="${v*4}" rx="6" fill="${v>20?"#ff785b":"#178b70"}"/><text x="${30+i*60}" y="139" text-anchor="middle" font-size="13">${"월화수목금"[i]}</text>`).join("")}
    <path d="M0 39H300" stroke="#163932" stroke-dasharray="5 4"/></svg></div></header>
    <section class="progress"><div class="row spread"><b>퀴즈 완료</b><span>${done} / 10차시</span></div><progress aria-label="완료 차시" max="10" value="${done}"></progress></section>
    ${setup}<h2 id="course">프로젝트로 배우는 10차시</h2><div class="grid">
    ${lessons.map((l,i)=>`<a class="card" href="#lesson-${i+1}"><span class="num">${num(i)}</span>
      <div><small>${l.topic}　${state.scores[i] == null ? "↗" : "✓ 최고 "+state.scores[i]+"/10"}</small>
      <h3>${l.title}</h3><p>${l.intro}</p></div></a>`).join("")}</div>`;
}

function study(i) {
  const l = lessons[i];
  $("app").innerHTML = `<div class="lesson">
  <div class="row spread"><a href="#course">← 전체 차시</a><b>${num(i)} / 10　·　${l.topic}</b></div>
  <h1>${l.title}</h1><p>${l.intro}</p>${setup}
  <article><h2>핵심 개념</h2><p>${l.concept}</p>
  <a href="https://docs.streamlit.io/develop/api-reference/${l.ref}" target="_blank" rel="noopener">공식 API 참고 ↗</a></article>
  <article><h2>직접 만들기</h2><ol><li>${l.first}</li><li>${l.second}</li></ol>
  <pre>python -m streamlit run projects/${num(i)}.py</pre>
  <a class="btn" download="${num(i)}.py" href="data:text/plain;charset=utf-8,${encodeURIComponent(samples[i])}">완성 코드 다운로드 ↓</a>
  <details><summary>전체 소스 펼치기</summary><pre><code>${escapeText(samples[i])}</code></pre></details>
  <div class="callout"><b>완성 확인</b><br>${l.check}</div>
  <h3>한 걸음 더</h3>${l.challenge}</article>
  <article id="quiz"></article></div>`;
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
    quiz.innerHTML = `<h2 tabindex="-1">${list === lessons[i].quiz ? "전체" : "오답 복습"} 결과　${list.length-missed.length} / ${list.length}</h2>
    <p>전체 퀴즈 최고 점수　${state.scores[i]} / 10</p>
    <div class="row">${missed.length ? '<button id="retry">오답만 다시 풀기</button>' : ""}
    <button id="again">전체 다시 풀기</button>
    <a href="${i<9 ? "#lesson-"+(i+2) : "#course"}">${i<9?"다음 차시":"강의 목록"} →</a></div>`;
    if (missed.length) $("retry").onclick = () => runQuiz(i, missed);
    $("again").onclick = () => runQuiz(i, lessons[i].quiz);
    quiz.querySelector("h2").focus();
  }
  show();
}

function render() {
  const hash = location.hash.slice(1);
  const i = Number(hash.split("-")[1])-1;
  if (hash.startsWith("lesson-") && lessons[i]) study(i);
  else home();
  document.title = $("app").querySelector("h1").innerText.replace("\n"," ")+" · Streamlit Lab";
  if (hash === "setup") $("setup").open = true;
  if (hash === "setup" || hash === "course") $(hash).scrollIntoView();
  else window.scrollTo(0,0);
}
window.addEventListener("hashchange",render);
render();

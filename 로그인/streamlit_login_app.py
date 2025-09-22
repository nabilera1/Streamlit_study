import streamlit as st
import hashlib
import secrets

APP_TITLE = "🖥️ 학습용 회원가입/로그인 시스템 (Streamlit)"
ADMIN_DEFAULT_SECRET = "admin123"  # 데모용 (실서비스에서는 환경변수/비밀보관소 사용)

# -------------------- 상태 초기화 --------------------
def init_state():
    if "users" not in st.session_state:
        # users[username] = {"salt": str, "pw_hash": str, "attempts": int, "locked": bool}
        st.session_state.users = {}
    if "max_attempts" not in st.session_state:
        st.session_state.max_attempts = 3
    if "admin_secret" not in st.session_state:
        st.session_state.admin_secret = ADMIN_DEFAULT_SECRET
    if "current_user" not in st.session_state:
        st.session_state.current_user = None

# -------------------- 유틸 함수 --------------------
def hash_pw(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()

def verify_pw(user: dict, input_pw: str) -> bool:
    return hash_pw(input_pw, user["salt"]) == user["pw_hash"]

def signup(username: str, password: str) -> str:
    if not username or not password:
        return "아이디/비밀번호는 비어 있을 수 없습니다."
    if username in st.session_state.users:
        return "이미 존재하는 아이디입니다."
    salt = secrets.token_hex(16)
    pw_hash = hash_pw(password, salt)
    st.session_state.users[username] = {
        "salt": salt, "pw_hash": pw_hash, "attempts": 0, "locked": False
    }
    return f"{username}님, 회원가입 성공!"

def login(username: str, input_pw: str) -> str:
    users = st.session_state.users
    if username not in users:
        return "존재하지 않는 아이디입니다."
    user = users[username]
    if user["locked"]:
        return "계정이 잠겼습니다. (관리자 해제 또는 비밀번호 초기화 필요)"
    if verify_pw(user, input_pw):
        user["attempts"] = 0
        st.session_state.current_user = username
        return f"{username}님, 로그인 성공!"
    else:
        user["attempts"] += 1
        if user["attempts"] >= st.session_state.max_attempts:
            user["locked"] = True
            return "비밀번호 3회 오류! 계정 잠김."
        remain = st.session_state.max_attempts - user["attempts"]
        return f"비밀번호 오류! 남은 기회: {remain}회"

def reset_password(username: str, old_pw: str, new_pw: str) -> str:
    users = st.session_state.users
    if username not in users:
        return "존재하지 않는 아이디입니다."
    user = users[username]
    if not verify_pw(user, old_pw):
        return "현재 비밀번호가 일치하지 않습니다."
    if not new_pw:
        return "새 비밀번호는 비어 있을 수 없습니다."
    new_salt = secrets.token_hex(16)
    user["salt"] = new_salt
    user["pw_hash"] = hash_pw(new_pw, new_salt)
    user["attempts"] = 0
    user["locked"] = False
    return "비밀번호가 초기화되었습니다. 다시 로그인하세요."

def admin_unlock(username: str, admin_secret: str) -> str:
    if admin_secret != st.session_state.admin_secret:
        return "관리자 비밀키가 올바르지 않습니다."
    users = st.session_state.users
    if username not in users:
        return "존재하지 않는 아이디입니다."
    users[username]["locked"] = False
    users[username]["attempts"] = 0
    return f"{username} 계정 잠금 해제 완료."

def logout():
    st.session_state.current_user = None

# -------------------- 페이지 구성 --------------------
def page_signup():
    st.subheader("🆕 회원가입")
    with st.form("signup_form"):
        username = st.text_input("아이디")
        password = st.text_input("비밀번호", type="password")
        submitted = st.form_submit_button("가입하기")
        if submitted:
            msg = signup(username, password)
            if "성공" in msg:
                st.success(msg)
            else:
                st.error(msg)

def page_login():
    st.subheader("🔐 로그인")
    with st.form("login_form"):
        username = st.text_input("아이디")
        password = st.text_input("비밀번호", type="password")
        submitted = st.form_submit_button("로그인")
        if submitted:
            msg = login(username, password)
            if "성공" in msg:
                st.success(msg)
            elif "잠김" in msg:
                st.error(msg)
            elif "오류" in msg:
                st.warning(msg)
            else:
                st.info(msg)

    if st.session_state.current_user:
        st.info(f"현재 로그인: **{st.session_state.current_user}**")
        if st.button("로그아웃"):
            logout()
            st.success("로그아웃 되었습니다.")

def page_reset():
    st.subheader("🔁 비밀번호 초기화 (현재 비번 검증)")
    with st.form("reset_form"):
        username = st.text_input("아이디")
        old_pw = st.text_input("현재 비밀번호", type="password")
        new_pw = st.text_input("새 비밀번호", type="password")
        submitted = st.form_submit_button("비밀번호 초기화")
        if submitted:
            msg = reset_password(username, old_pw, new_pw)
            if "초기화" in msg:
                st.success(msg)
            else:
                st.error(msg)

def page_admin():
    st.subheader("🛠️ 관리자: 계정 잠금 해제")
    with st.form("admin_form"):
        username = st.text_input("아이디")
        admin_secret = st.text_input("관리자 비밀키", type="password")
        submitted = st.form_submit_button("잠금 해제")
        if submitted:
            msg = admin_unlock(username, admin_secret)
            if "완료" in msg:
                st.success(msg)
            else:
                st.error(msg)

    st.divider()
    st.caption("⚙️ 설정 (학습용)")
    st.number_input("최대 로그인 시도 횟수", min_value=1, max_value=10,
                    value=st.session_state.max_attempts, key="max_attempts")
    st.text_input("관리자 비밀키", value=st.session_state.admin_secret, key="admin_secret")

def page_help():
    st.subheader("ℹ️ 사용법 & 수업 포인트")
    st.markdown(
        """
- **회원가입 → 로그인 → 실패 3회 → 잠금 → 관리자 해제/비번 초기화** 흐름을 실습합니다.  
- 비밀번호는 **솔트+해시(SHA-256)**로 저장하여 원문 비번을 보관하지 않습니다.  
- `attempts`, `locked`로 **상태 관리**와 **보안 정책**을 체험합니다.  
- 확장 아이디어: 이메일 인증, OTP(2FA), 비밀번호 복잡도 검사, 비밀번호 재사용 금지, 감사 로그 등.
        """
    )

def main():
    st.set_page_config(page_title="학습용 로그인", page_icon="🔐", layout="centered")
    init_state()

    st.title(APP_TITLE)
    st.caption("수업용 데모: 비밀번호는 해시로 저장되며, 최대 시도 횟수 초과 시 계정이 잠깁니다.")

    with st.sidebar:
        st.header("메뉴")
        page = st.radio(
            "이동",
            ["회원가입", "로그인", "비밀번호 초기화", "관리자", "도움말"],
            index=0,
        )

    if page == "회원가입":
        page_signup()
    elif page == "로그인":
        page_login()
    elif page == "비밀번호 초기화":
        page_reset()
    elif page == "관리자":
        page_admin()
    else:
        page_help()

if __name__ == "__main__":
    main()

# 디펜덤 지원 · 개인정보 처리방침 페이지 만들기: python3 build.py → index.html, index-en.html, privacy.html, privacy-en.html
STYLE = """:root{--bg:#120e2e;--card:#1c1748;--ink:#f1eeff;--soft:#b7b2e6;--line:#2f2870;--accent:#7df5c4;--link:#8ff0ff}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 -apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif;word-break:keep-all;overflow-wrap:anywhere}
main{max-width:760px;margin:0 auto;padding:28px 16px 64px}
header{display:flex;align-items:center;gap:12px;margin-bottom:8px}
header img{width:48px;height:48px;border-radius:12px}
header a{color:var(--ink);text-decoration:none;font-weight:700;font-size:18px}
nav{margin:4px 0 24px;font-size:14px;color:var(--soft)}
nav a{color:var(--soft);margin-right:12px}
h1{font-size:26px;margin:8px 0 4px}
.updated{color:var(--soft);font-size:14px;margin:0 0 24px}
section{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 20px;margin:0 0 12px}
h2{font-size:17px;margin:0 0 8px;color:var(--accent)}
p{margin:0 0 8px}
ul{margin:0 0 8px;padding-left:20px}
a{color:var(--link)}
footer{margin-top:32px;color:var(--soft);font-size:13px}"""

MAIL = "support@lentecraft.com"
DATE_KO, DATE_EN = "2026년 12월 22일", "December 22, 2026"


def page(lang, title, nav, body):
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="icon.png">
<style>
{STYLE}
</style>
</head>
<body>
<main>
<header><img src="icon.png" alt=""><a href="{'./' if lang == 'ko' else 'index-en.html'}">{'디펜덤' if lang == 'ko' else 'Defendom'}</a></header>
<nav>{nav}</nav>
{body}
<footer>© 2026 Lente Craft · <a href="mailto:{MAIL}">{MAIL}</a></footer>
</main>
</body>
</html>
"""


def sec(h, *ps):
    inner = "".join(p if p.startswith("<ul>") else f"<p>{p}</p>" for p in ps)
    return f"<section><h2>{h}</h2>{inner}</section>" if h else f"<section>{inner}</section>"


index_ko = page("ko", "디펜덤 · 지원", '<a href="privacy.html">개인정보 처리방침</a><a href="index-en.html">English</a>', "\n".join([
    "<h1>디펜덤 지원</h1>",
    '<p class="updated">정보보호를 배우는 타워 디펜스 게임</p>',
    sec("", "디펜덤은 해킹 공격을 막으며 보안 지식을 익히는 게임이에요. 방화벽, 다단계 인증, 백업 같은 실제 보안 기술이 캐릭터가 되어 도시를 지켜요. 게임 속 공격 장면은 모두 학습을 위한 가상의 이야기이며, 실제 공격 방법을 가르치지 않아요."),
    sec("문의하기", f'궁금한 점이나 고장 신고는 <a href="mailto:{MAIL}">{MAIL}</a> 주소로 보내 주세요. 기기 모델, iOS 버전, 어떤 화면에서 무엇을 했는지 적어 주시면 더 빨리 도와드릴 수 있어요.'),
    sec("자주 묻는 질문",
        "<b>언어를 바꾸고 싶어요.</b><br>게임 안의 설정 → '언어 · Language'에서 한국어와 영어를 바꿀 수 있어요.",
        "<b>알림을 끄고 싶어요.</b><br>게임 안의 설정에서 알림을 끌 수 있어요. 아이폰 설정 → 알림 → 디펜덤에서도 끌 수 있어요.",
        "<b>처음부터 다시 하고 싶어요.</b><br>게임 안의 설정 → '처음부터 다시 시작'을 두 번 누르면 기록이 모두 지워져요. 되돌릴 수 없어요.",
        "<b>앱을 지우면 기록은 어떻게 되나요?</b><br>기록은 이 기기 안에만 저장돼요. 앱을 지우면 기록도 함께 지워져요.",
        "<b>기기를 바꾸면 기록을 옮길 수 있나요?</b><br>지금 버전에는 기록을 다른 기기로 옮기는 기능이 없어요.",
        "<b>새 이야기는 언제 나오나요?</b><br>지금은 1~3장을 즐길 수 있어요. 다음 장은 앱 업데이트로 추가할 예정이에요."),
    sec("", '<a href="privacy.html">개인정보 처리방침 보기</a>'),
]))

index_en = page("en", "Defendom · Support", '<a href="privacy-en.html">Privacy Policy</a><a href="./">한국어</a>', "\n".join([
    "<h1>Defendom Support</h1>",
    '<p class="updated">A tower defense game for learning cybersecurity</p>',
    sec("", "Defendom is a game where you stop cyberattacks and learn real security along the way. Real defenses such as firewalls, multi-factor authentication, and backups become characters that protect the city. All attack scenes in the game are fictional and meant for learning; the game does not teach how to carry out real attacks."),
    sec("Contact us", f'For questions or bug reports, email <a href="mailto:{MAIL}">{MAIL}</a>. Including your device model, iOS version, and what you were doing on which screen helps us help you faster.'),
    sec("FAQ",
        "<b>How do I change the language?</b><br>In the game, open Settings → 'Language' to switch between Korean and English.",
        "<b>How do I turn off notifications?</b><br>Turn them off in the game's Settings, or in iPhone Settings → Notifications → Defendom.",
        "<b>How do I start over?</b><br>In the game, open Settings → 'Start over' and tap it twice. All progress is erased and cannot be restored.",
        "<b>What happens to my progress if I delete the app?</b><br>Progress is stored only on this device. Deleting the app also deletes your progress.",
        "<b>Can I move my progress to a new device?</b><br>The current version cannot transfer progress to another device.",
        "<b>When do new chapters come out?</b><br>Chapters 1–3 are available now. More chapters will arrive in app updates."),
    sec("", '<a href="privacy-en.html">Read the Privacy Policy</a>'),
]))

privacy_ko = page("ko", "개인정보 처리방침 · 디펜덤", '<a href="./">지원</a><a href="privacy-en.html">English</a>', "\n".join([
    "<h1>개인정보 처리방침</h1>",
    f'<p class="updated">시행일: {DATE_KO}</p>',
    sec("", 'Lente Craft(이하 "운영자")는 디펜덤(이하 "앱")을 이용하는 분의 개인정보를 소중히 여기며, 「개인정보 보호법」 등 관련 법령을 지켜요. 이 방침은 앱이 어떤 정보를 다루고 어떻게 보호하는지 알려 드려요.'),
    sec("1. 운영자가 수집하는 개인정보", "운영자는 앱을 통해 이용자의 개인정보를 수집하지 않아요. 회원 가입이나 로그인이 없고, 운영자의 서버로 정보를 보내지 않아요.",
        "<ul><li>광고를 보여 주지 않고, 앱 안 결제가 없어요.</li><li>이용 기록을 분석하거나 다른 앱·웹사이트에 걸쳐 이용자를 추적하지 않아요. 분석 도구를 넣지 않았고, 게임 엔진(Unity)이 진단·통계 정보를 보내는 기능도 꺼 두었어요.</li><li>위치, 연락처, 사진, 카메라, 마이크에 접근하지 않아요.</li></ul>"),
    sec("2. 기기 안에만 저장되는 정보", "게임 진행 기록(스테이지 별, 코인, 학습 기록, 설정, 게임 안에서 정한 닉네임)은 이용자의 기기 안에만 저장돼요. 운영자는 이 정보를 볼 수 없어요. 앱을 지우거나 설정에서 '처음부터 다시 시작'을 누르면 지워져요.", "'오늘의 퀴즈' 결과 복사 버튼을 누르면 결과 글이 클립보드에 복사돼요. 어디로도 자동으로 보내지 않아요."),
    sec("3. Apple Game Center", "아이폰이 Game Center에 로그인되어 있으면 앱을 열 때 자동으로 연결되고, 일부 모드의 최고 점수가 Game Center 순위표에 올라가요. 순위표에서는 점수와 Game Center 이름이 다른 이용자에게 보일 수 있어요. 이 정보는 Apple이 처리하며 Apple의 개인정보 처리방침이 적용돼요. 운영자는 이 정보를 따로 받거나 저장하지 않아요. Game Center는 아이폰 설정에서 끌 수 있어요."),
    sec("4. 알림", "앱의 알림(출석, 시즌 마감, 다시 오기 알림)은 서버 없이 기기 안에서만 예약돼요. 처음 허락을 물을 때 거절할 수 있고, 게임 설정이나 아이폰 설정에서 언제든 끌 수 있어요."),
    sec("5. Apple이 제공하는 통계", "아이폰 설정 → 개인정보 보호 및 보안 → 분석 및 향상에서 '앱 개발자와 공유'를 켠 경우, Apple이 개인을 알아볼 수 없는 형태의 충돌 기록과 이용 통계를 운영자에게 제공할 수 있어요. 이 설정은 이용자가 직접 켜고 끌 수 있어요."),
    sec("6. 이 웹사이트", "이 웹사이트는 GitHub Pages로 운영돼요. GitHub는 보안을 위해 방문자의 IP 주소를 기록할 수 있으며, 여기에는 GitHub의 개인정보 처리방침이 적용돼요. 운영자는 웹사이트에서 쿠키나 분석 도구를 쓰지 않아요."),
    sec("7. 아동의 개인정보", "앱은 나이와 관계없이 개인정보를 수집하지 않아요. 만 14세 미만 아동의 개인정보도 수집하지 않아요."),
    sec("8. 이용자의 권리", "운영자가 보관하는 개인정보가 없으므로 열람·정정·삭제를 요청할 정보가 없어요. 기기 안의 기록은 위 2번의 방법으로 직접 지울 수 있어요. 궁금한 점은 아래 연락처로 문의해 주세요."),
    sec("9. 개인정보 보호 문의", f'운영자: Lente Craft<br>이메일: <a href="mailto:{MAIL}">{MAIL}</a>'),
    sec("10. 방침의 변경", "앱의 기능이 바뀌어 개인정보를 다루게 되면, 바뀌기 전에 이 페이지와 앱 안에서 알려 드려요."),
]))

privacy_en = page("en", "Privacy Policy · Defendom", '<a href="index-en.html">Support</a><a href="privacy.html">한국어</a>', "\n".join([
    "<h1>Privacy Policy</h1>",
    f'<p class="updated">Effective date: {DATE_EN}</p>',
    sec("", 'Lente Craft ("we") respects the privacy of everyone who uses Defendom (the "app"). This policy explains what information the app handles and how it is protected.'),
    sec("1. Personal information we collect", "We do not collect personal information through the app. There is no sign-up or login, and the app does not send information to our servers.",
        "<ul><li>The app shows no ads and has no in-app purchases.</li><li>We do not analyze your usage or track you across other apps or websites. The app contains no analytics tools, and the game engine's (Unity) diagnostics and statistics reporting is turned off.</li><li>The app does not access your location, contacts, photos, camera, or microphone.</li></ul>"),
    sec("2. Information stored only on your device", "Your game progress (stage stars, coins, learning records, settings, and the nickname you choose in the game) is stored only on your device. We cannot see it. It is erased when you delete the app or choose 'Start over' in Settings.", "If you tap the copy button on a Daily Quiz result, the result text is copied to your clipboard. It is never sent anywhere automatically."),
    sec("3. Apple Game Center", "If your iPhone is signed in to Game Center, the app connects automatically when it opens, and your best scores in some modes are posted to Game Center leaderboards, where your score and Game Center name may be visible to other players. This information is processed by Apple under Apple's privacy policy. We do not receive or store it. You can turn off Game Center in iPhone Settings."),
    sec("4. Notifications", "The app's notifications (check-in, season-ending, and come-back reminders) are scheduled on your device without any server. You can decline when first asked, and turn them off at any time in the game's Settings or in iPhone Settings."),
    sec("5. Statistics provided by Apple", "If you turn on 'Share With App Developers' in iPhone Settings → Privacy & Security → Analytics & Improvements, Apple may share crash logs and usage statistics with us in a form that does not identify you. You can turn this setting on or off yourself."),
    sec("6. This website", "This website is hosted on GitHub Pages. GitHub may log visitors' IP addresses for security purposes under GitHub's privacy statement. We do not use cookies or analytics on this website."),
    sec("7. Children's privacy", "The app does not collect personal information from anyone, including children under 13."),
    sec("8. Your rights", "Because we hold no personal information about you, there is nothing to access, correct, or delete on our side. You can erase on-device progress as described in section 2. If you have questions, contact us below."),
    sec("9. Contact", f'Lente Craft<br>Email: <a href="mailto:{MAIL}">{MAIL}</a>'),
    sec("10. Changes to this policy", "If a future version of the app starts handling personal information, we will update this page and let you know in the app before the change takes effect."),
]))

for name, html in (("index.html", index_ko), ("index-en.html", index_en), ("privacy.html", privacy_ko), ("privacy-en.html", privacy_en)):
    open(name, "w", encoding="utf-8").write(html)
print("ok")

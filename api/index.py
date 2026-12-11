import os
import json
import re
import requests
from flask import Flask, request

app = Flask(__name__)

# Vercel Environment Variables se token uthayega
BOT_TOKEN = os.environ.get('BOT_TOKEN')
API_URL = f'https://api.telegram.org/bot{BOT_TOKEN}/'
BASE_API_URL = 'https://dark-api-hub.onrender.com/api/'

# Aapki API Key yahan update kar di gayi hai
API_KEY = 'Website'

# Vercel par state save karne ke liye memory dictionary
USER_STATES = {}

# ==================== 52 APIS KI LIST ====================
API_LIST = [
    {"id": "1", "name": "Number", "endpoint": "number", "param": "num", "prompt": "Enter 10 digit number"},
    {"id": "2", "name": "Number Adv", "endpoint": "number_adv", "param": "num", "prompt": "Enter 10 digit number"},
    {"id": "3", "name": "Number Info", "endpoint": "number_info", "param": "num", "prompt": "Enter 10 digit number"},
    {"id": "4", "name": "Call Tracer", "endpoint": "calltracer", "param": "num", "prompt": "Enter 10 digit number"},
    {"id": "5", "name": "Truecaller", "endpoint": "Truecaller", "param": "num", "prompt": "Enter 10 digit number"},
    {"id": "6", "name": "Number Search", "endpoint": "Num", "param": "Number", "prompt": "Enter Number (e.g. 919876543210)"},
    {"id": "7", "name": "Num to Insta", "endpoint": "Num-insta", "param": "Instagram", "prompt": "Enter Number"},
    {"id": "8", "name": "Aadhaar", "endpoint": "aadhar", "param": "num", "prompt": "Enter 12 digit Aadhaar"},
    {"id": "9", "name": "Aadhaar Family", "endpoint": "adharfamily", "param": "num", "prompt": "Enter 12 digit Aadhaar"},
    {"id": "10", "name": "Aadhaar Ration", "endpoint": "adharration", "param": "num", "prompt": "Enter 12 digit Aadhaar"},
    {"id": "11", "name": "PAN", "endpoint": "pan", "param": "pan", "prompt": "Enter PAN Number"},
    {"id": "12", "name": "PAN Alt", "endpoint": "Pan", "param": "Pan", "prompt": "Enter PAN Number"},
    {"id": "13", "name": "Veh Challan", "endpoint": "challan", "param": "vehicle", "prompt": "Enter Vehicle No (e.g HR26EV0001)"},
    {"id": "14", "name": "Veh Info", "endpoint": "vehicle", "param": "vehicle", "prompt": "Enter Vehicle No"},
    {"id": "15", "name": "RC Info", "endpoint": "rc", "param": "owner", "prompt": "Enter Vehicle No"},
    {"id": "16", "name": "Veh Challan V2", "endpoint": "Vehiclechallanv2", "param": "Vehicle", "prompt": "Enter Vehicle No"},
    {"id": "17", "name": "Veh Challan V3", "endpoint": "Vehiclechallanv3", "param": "Vehicle", "prompt": "Enter Vehicle No"},
    {"id": "18", "name": "Veh Info V2", "endpoint": "Vehicleinfov2", "param": "Vehicle", "prompt": "Enter Vehicle No"},
    {"id": "19", "name": "IFSC", "endpoint": "ifsc", "param": "ifsc", "prompt": "Enter IFSC Code"},
    {"id": "20", "name": "GST", "endpoint": "gst", "param": "gst", "prompt": "Enter GST Number"},
    {"id": "21", "name": "GST Direct", "endpoint": "Gstdriect", "param": "gst", "prompt": "Enter GST Number"},
    {"id": "22", "name": "GST Search", "endpoint": "Gstsearch", "param": "gst", "prompt": "Enter GST Number"},
    {"id": "23", "name": "PAN to GST", "endpoint": "Pantogst", "param": "pan", "prompt": "Enter PAN Number"},
    {"id": "24", "name": "PAN to GST V2", "endpoint": "Pantogstv2", "param": "pan", "prompt": "Enter PAN Number"},
    {"id": "25", "name": "PAN to GST V3", "endpoint": "Pantogstv3", "param": "pan", "prompt": "Enter PAN Number"},
    {"id": "26", "name": "PAN to GST V4", "endpoint": "Pantogstv4", "param": "pan", "prompt": "Enter PAN Number"},
    {"id": "27", "name": "Pincode", "endpoint": "pincode", "param": "pin", "prompt": "Enter 6 digit Pincode"},
    {"id": "28", "name": "IP Info", "endpoint": "ip", "param": "ip", "prompt": "Enter IP Address"},
    {"id": "29", "name": "IP Info V1", "endpoint": "Ipinfov1", "param": "Ip", "prompt": "Enter IP Address"},
    {"id": "30", "name": "IP Info V2", "endpoint": "Ipinfov2", "param": "Ip", "prompt": "Enter IP Address"},
    {"id": "31", "name": "IP Info V3", "endpoint": "Ipinfov3", "param": "Ip", "prompt": "Enter IP Address"},
    {"id": "32", "name": "IMEI Info", "endpoint": "imei", "param": "imei", "prompt": "Enter 15 digit IMEI"},
    {"id": "33", "name": "Country Info", "endpoint": "Country", "param": "Cu", "prompt": "Enter Country Name"},
    {"id": "34", "name": "Instagram", "endpoint": "insta", "param": "username", "prompt": "Enter Instagram Username"},
    {"id": "35", "name": "Insta Search", "endpoint": "Insta", "param": "Insta", "prompt": "Enter Instagram Username"},
    {"id": "36", "name": "Email to Insta", "endpoint": "Email-insta", "param": "Instagram", "prompt": "Enter Email Address"},
    {"id": "37", "name": "Insta Profile", "endpoint": "Instaprofile", "param": "Insta", "prompt": "Enter Instagram Username"},
    {"id": "38", "name": "Insta Post", "endpoint": "Instapost", "param": "Insta", "prompt": "Enter Instagram Username"},
    {"id": "39", "name": "Twitter Profile", "endpoint": "Twitterprofile", "param": "Twitter", "prompt": "Enter Twitter Username"},
    {"id": "40", "name": "GitHub Repo", "endpoint": "Githubrepo", "param": "Git", "prompt": "Enter GitHub Username"},
    {"id": "41", "name": "BGMI", "endpoint": "bgmi", "param": "uid", "prompt": "Enter BGMI UID"},
    {"id": "42", "name": "PK Search", "endpoint": "pk", "param": "num", "prompt": "Enter Number"},
    {"id": "43", "name": "Leak Search", "endpoint": "Leak", "param": "Leak", "prompt": "Enter Number/Email"},
    {"id": "44", "name": "SMS Bomber", "endpoint": "Sms-bomber", "param": "num", "prompt": "Enter 10 digit number"},
    {"id": "45", "name": "AI Girlfriend", "endpoint": "Aigirlfriend", "param": "Aigirlfriend", "prompt": "Say Hi to AI"},
    {"id": "46", "name": "Song Download", "endpoint": "Songdownloader", "param": "Song", "prompt": "Enter Song Name"},
    {"id": "47", "name": "TeraBox File", "endpoint": "Teraboxfile", "param": "tera", "prompt": "Enter TeraBox Link"},
    {"id": "48", "name": "TeraBox Stream", "endpoint": "Tereboxstream", "param": "tere", "prompt": "Enter TeraBox Link"},
    {"id": "49", "name": "TeraBox Stream V1", "endpoint": "Tereboxstreamv1", "param": "tere", "prompt": "Enter TeraBox Link"},
    {"id": "50", "name": "Img to Prompt", "endpoint": "ImagetoPrompt", "param": "Image", "prompt": "Enter Image URL"},
    {"id": "51", "name": "YouTube All", "endpoint": "Youtubeall", "param": "youtube", "prompt": "Enter YouTube Link"},
    {"id": "52", "name": "YT ID Info", "endpoint": "Youtubeidinfo", "param": "youtube", "prompt": "Enter YouTube Video ID"},
]

# Button Name to API mapping
API_BUTTONS = {f"{api['id']}. {api['name']}": api for api in API_LIST}

# ==================== HELPER FUNCTIONS ====================
def send_message(chat_id, text, reply_markup=None):
    payload = {'chat_id': chat_id, 'text': text, 'parse_mode': 'HTML'}
    if reply_markup:
        payload['reply_markup'] = json.dumps(reply_markup)
    try:
        requests.post(API_URL + 'sendMessage', data=payload, timeout=10)
    except Exception as e:
        print(f"Error: {e}")

def get_keyboard(page=1):
    items_per_page = 12
    total_pages = (len(API_LIST) + items_per_page - 1) // items_per_page
    
    start_idx = (page - 1) * items_per_page
    end_idx = start_idx + items_per_page
    current_apis = API_LIST[start_idx:end_idx]
    
    keyboard = []
    for i in range(0, len(current_apis), 2):
        row = []
        row.append({'text': f"{current_apis[i]['id']}. {current_apis[i]['name']}"})
        if i + 1 < len(current_apis):
            row.append({'text': f"{current_apis[i+1]['id']}. {current_apis[i+1]['name']}"})
        keyboard.append(row)
    
    # Navigation Row
    nav_row = []
    if page > 1:
        nav_row.append({'text': f'⬅️ PREV ({page-1})'})
    
    nav_row.append({'text': f'📄 PAGE {page}/{total_pages}'})
    
    if page < total_pages:
        nav_row.append({'text': f'NEXT ({page+1}) ➡️'})
    
    if nav_row:
        keyboard.append(nav_row)
    
    keyboard.append([{'text': '🔙 CANCEL'}])
    
    return {'keyboard': keyboard, 'resize_keyboard': True}

def get_cancel_keyboard():
    return {'keyboard': [[{'text': '🔙 CANCEL'}]], 'resize_keyboard': True}

# ==================== MAIN WEBHOOK LOGIC ====================
@app.route('/', methods=['POST'])
def webhook():
    update = request.get_json()
    if not update or 'message' not in update:
        return 'OK', 200

    message = update['message']
    chat_id = str(message['chat']['id'])
    text = message.get('text', '').strip()

    if not text:
        return 'OK', 200

    # /start command
    if text == '/start':
        welcome_text = "<b>🔥 Welcome to All-in-One OSINT Bot 🔥</b>\n\nSelect an API from the keyboard below. Use Next/Prev to see all 52 APIs."
        send_message(chat_id, welcome_text, get_keyboard(1))
        USER_STATES.pop(chat_id, None)
        return 'OK', 200

    # Cancel command
    if text in ['🔙 CANCEL', '↩️ CANCEL']:
        send_message(chat_id, "❌ Cancelled. Main Menu:", get_keyboard(1))
        USER_STATES.pop(chat_id, None)
        return 'OK', 200

    # Pagination Logic
    if text.startswith('📄 PAGE'):
        return 'OK', 200
        
    elif text.startswith('NEXT ('):
        try:
            next_page = int(text.split('(')[1].split(')')[0])
            send_message(chat_id, "Select an API:", get_keyboard(next_page))
        except:
            send_message(chat_id, "Select an API:", get_keyboard(1))
        return 'OK', 200
        
    elif text.startswith('⬅️ PREV ('):
        try:
            prev_page = int(text.split('(')[1].split(')')[0])
            send_message(chat_id, "Select an API:", get_keyboard(prev_page))
        except:
            send_message(chat_id, "Select an API:", get_keyboard(1))
        return 'OK', 200

    # API Button Clicked
    if text in API_BUTTONS:
        api_info = API_BUTTONS[text]
        USER_STATES[chat_id] = api_info
        prompt_msg = f"🔍 <b>{api_info['name']}</b>\n\n{api_info['prompt']}:"
        send_message(chat_id, prompt_msg, get_cancel_keyboard())
        return 'OK', 200

    # User sent input for API
    if chat_id in USER_STATES:
        api_info = USER_STATES[chat_id]
        query = text
        
        send_message(chat_id, "⏳ <b>Fetching data from API...</b>")
        
        # Build URL
        url = f"{BASE_API_URL}{api_info['endpoint']}?key={API_KEY}&{api_info['param']}={query}"
        
        try:
            res = requests.get(url, timeout=20)
            # Try to parse JSON for better formatting
            try:
                json_data = res.json()
                # Truncate if too long (Telegram limit is 4096 chars)
                formatted_response = json.dumps(json_data, indent=4, ensure_ascii=False)
                if len(formatted_response) > 4000:
                    formatted_response = formatted_response[:4000] + "\n... (Truncated)"
                reply_text = f"<b>✅ Result for {api_info['name']}:</b>\n\n<pre>{formatted_response}</pre>"
            except:
                # If not JSON, send plain text
                reply_text = f"<b>✅ Result for {api_info['name']}:</b>\n\n<pre>{res.text[:4000]}</pre>"
                
            send_message(chat_id, reply_text, get_keyboard(1))
            
        except Exception as e:
            send_message(chat_id, f"❌ <b>Error:</b> API request failed.\n<code>{str(e)}</code>", get_keyboard(1))
        
        # Clear state
        USER_STATES.pop(chat_id, None)
        return 'OK', 200

    # If user types random text without selecting API
    send_message(chat_id, "❌ Please select an API from the keyboard first.", get_keyboard(1))
    return 'OK', 200

# Vercel handler
def handler(request):
    return app(request.environ, lambda *args: None)

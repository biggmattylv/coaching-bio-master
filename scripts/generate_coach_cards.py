import json
import os
import time
from hermes_tools import terminal, write_file, read_file

COACHES_JSON_PATH = '/home/sophie-msvegas/coaching-bio-master/dist/coaches.json'
TEMPLATE_PATH = '/home/sophie-msvegas/coaching-bio-master/templates/coach_card_base.html'
OUTPUT_DIR = '/home/sophie-msvegas/coaching-bio-master/dist/'
GOOGLE_TOKEN_PATH = '/home/sophie-msvegas/.hermes/profiles/sophie/google_token.json'
GOOGLE_CALENDAR_API_BASE = 'https://www.googleapis.com/calendar/v3/calendars'

def get_google_access_token():
    try:
        with open(GOOGLE_TOKEN_PATH, 'r') as f:
            google_token_info = json.load(f)
        return google_token_info['token']
    except FileNotFoundError:
        print(f"Error: {GOOGLE_TOKEN_PATH} not found. Ensure Google Workspace setup is complete.")
        return None
    except KeyError:
        print(f"Error: 'token' key not found in {GOOGLE_TOKEN_PATH}. Token format might be unexpected.")
        return None

def create_google_calendar(access_token, summary, timezone):
    create_calendar_payload = {
        "summary": summary,
        "timeZone": timezone
    }
    create_calendar_command = f"""
curl -s -X POST \
  '{GOOGLE_CALENDAR_API_BASE}' \
  -H 'Authorization: Bearer {access_token}' \
  -H 'Content-Type: application/json' \
  -d '{json.dumps(create_calendar_payload)}'
"""
    response = terminal(command=create_calendar_command)
    if response['exit_code'] == 0:
        try:
            calendar_data = json.loads(response['output'])
            return calendar_data.get('id')
        except json.JSONDecodeError:
            print(f"Failed to parse calendar creation response: {response['output']}")
            return None
    else:
        print(f"Failed to create calendar: {response['output']}")
        return None

def set_calendar_public_permission(access_token, calendar_id):
    acl_payload = {
        "scope": {
            "type": "default"
        },
        "role": "reader"
    }
    set_permission_command = f"""
curl -s -X POST \
  '{GOOGLE_CALENDAR_API_BASE}/{calendar_id}/acl' \
  -H 'Authorization: Bearer {access_token}' \
  -H 'Content-Type: application/json' \
  -d '{json.dumps(acl_payload)}'
"""
    response = terminal(command=set_permission_command)
    if response['exit_code'] == 0:
        return True
    else:
        print(f"Failed to set calendar permissions: {response['output']}")
        return False

def generate_coach_cards():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    google_access_token = get_google_access_token()
    if not google_access_token:
        print("Google Access Token not available. Skipping Google Calendar integration.")
        coaches_data = [] # Handle gracefully if token is critical, though we load later
    else:
        # Load coaches data only if token is available for Google Calendar creation
        with open(COACHES_JSON_PATH, 'r') as f:
            coaches_data = json.load(f)

    with open(TEMPLATE_PATH, 'r') as f:
        base_template = f.read()

    for coach in coaches_data:
        coach_name = coach.get('name', 'Unknown Coach')

        coach_link_base = coach.get('link', '')
        if not coach_link_base: # Check if link is missing or empty
            print(f"Skipping coach '{coach_name}' due to missing or empty 'link' field.")
            continue
        coach_link_base = coach_link_base.replace('.html', '') # Remove .html for cleaner slug

        coach_city = coach.get('city', '')
        coach_state = coach.get('state', '')
        coach_sport = coach.get('sport', '')

        # Google Calendar Integration
        google_calendar_html = ""
        if google_access_token: # Only attempt if token is present
            calendar_summary = f"Coach {coach_name} - CoachingBio Bookings"
            print(f"Creating Google Calendar for {coach_name}...")
            calendar_id = create_google_calendar(google_access_token, calendar_summary, "America/Los_Angeles")
            if calendar_id:
                print(f"Setting public permissions for calendar {calendar_id}...")
                set_calendar_public_permission(google_access_token, calendar_id)
                public_link = f"https://calendar.google.com/calendar/embed?src={calendar_id}&ctz=America/Los_Angeles"
                google_calendar_html = f'<a href="{public_link}" target="_blank" class="btn btn-info btn-lg mx-2 mb-2">Book a Session (Google Calendar)</a>\n'
                print(f"Google Calendar link for {coach_name}: {public_link}")
            else:
                google_calendar_html = '<div class="alert alert-warning">Google Calendar booking not available.</div>'
            time.sleep(0.5) # Google API rate limit consideration


        # Payment Buttons Integration
        coach_venmo_id = coach.get('venmo_id', '')
        coach_zelle_id = coach.get('zelle_id', '')

        payment_buttons_html = ""
        if coach_venmo_id:
            payment_buttons_html += f'<a href="https://venmo.com/{coach_venmo_id}" target="_blank" class="btn btn-primary btn-lg mx-2 mb-2">Pay via Venmo</a>\n'
        if coach_zelle_id:
            payment_buttons_html += f'<a href="mailto:{coach_zelle_id}" class="btn btn-success btn-lg mx-2 mb-2">Pay via Zelle</a>\n'
        payment_buttons_html += '<button class="btn btn-secondary btn-lg mx-2 mb-2" onclick="alert(\'Contact coach for Cash payment details.\')">Pay with Cash</button>'

        generated_html = base_template.replace('{{coach_name}}', coach_name)
        generated_html = generated_html.replace('{{coach_city}}', coach_city)
        generated_html = generated_html.replace('{{coach_state}}', coach_state)
        generated_html = generated_html.replace('{{coach_sport}}', coach_sport)
        generated_html = generated_html.replace('{{payment_buttons}}', payment_buttons_html)
        generated_html = generated_html.replace('{{google_calendar_link}}', google_calendar_html)

        output_filename = os.path.join(OUTPUT_DIR, f'{coach_link_base}.html')
        write_file(path=output_filename, content=generated_html)
        print(f'Generated: {output_filename}')

    # Generate the main index.html
    INDEX_TEMPLATE_PATH = '/home/sophie-msvegas/coaching-bio-master/templates/index_base.html'
    with open(INDEX_TEMPLATE_PATH, 'r') as f:
        index_template = f.read()

    coach_cards_links_html = """"""
    for coach in coaches_data:
        coach_name = coach.get('name', 'Unknown Coach')
        coach_link = coach.get('link', '')
        if coach_link:
            coach_cards_links_html += f'<div class=\"col-md-4 mb-4\"><a href=\"/{coach_link}\" class=\"card-link\"><div class=\"card\"><div class=\"card-body\"><h5 class=\"card-title\">{coach_name}</h5></div></div></a></div>\n'
        
    final_index_html = index_template.replace('{{coach_cards_list}}', coach_cards_links_html)
    write_file(path=os.path.join(OUTPUT_DIR, 'index.html'), content=final_index_html)
    print(f'Generated: {os.path.join(OUTPUT_DIR, 'index.html')}')

if __name__ == '__main__':
    generate_coach_cards()


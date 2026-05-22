import streamlit as st
import phonenumbers
from phonenumbers import geocoder

st.set_page_config(
    page_title="Phone Number with Country Code",
    page_icon="📱",
    layout="centered"
)

st.markdown("""
    <style>
        .result-box {
            background: #F0F7FF;
            border: 1px solid #C8DFF8;
            border-radius: 10px;
            padding: 1rem 1.2rem;
            margin-top: 1rem;
        }
        .result-row {
            display: flex;
            justify-content: space-between;
            padding: 6px 0;
            border-bottom: 1px solid #DCE9F8;
            font-size: 14px;
        }
        .result-row:last-child { border-bottom: none; }
        .result-label { color: #5A6480; font-weight: 500; }
        .result-value { color: #1A1F36; font-family: monospace; }
        .result-valid { color: #27AE60; font-weight: 600; }
        .result-invalid { color: #E74C3C; font-weight: 600; }
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        header { visibility: hidden; }
    </style>
""", unsafe_allow_html=True)
# COUNTRY DATA
COUNTRIES = [
    {"flag": "🇮🇳", "name": "India",          "code": "+91",  "iso": "IN",  "digits": 10},
    {"flag": "🇺🇸", "name": "United States",  "code": "+1",   "iso": "US",  "digits": 10},
    {"flag": "🇬🇧", "name": "United Kingdom", "code": "+44",  "iso": "GB",  "digits": 10},
    {"flag": "🇦🇺", "name": "Australia",      "code": "+61",  "iso": "AU",  "digits": 9 },
    {"flag": "🇨🇦", "name": "Canada",         "code": "+1",   "iso": "CA",  "digits": 10},
    {"flag": "🇩🇪", "name": "Germany",        "code": "+49",  "iso": "DE",  "digits": 10},
    {"flag": "🇫🇷", "name": "France",         "code": "+33",  "iso": "FR",  "digits": 9 },
    {"flag": "🇯🇵", "name": "Japan",          "code": "+81",  "iso": "JP",  "digits": 10},
    {"flag": "🇨🇳", "name": "China",          "code": "+86",  "iso": "CN",  "digits": 11},
    {"flag": "🇧🇷", "name": "Brazil",         "code": "+55",  "iso": "BR",  "digits": 11},
    {"flag": "🇿🇦", "name": "South Africa",   "code": "+27",  "iso": "ZA",  "digits": 9 },
    {"flag": "🇦🇪", "name": "UAE",            "code": "+971", "iso": "AE",  "digits": 9 },
    {"flag": "🇸🇬", "name": "Singapore",      "code": "+65",  "iso": "SG",  "digits": 8 },
    {"flag": "🇵🇰", "name": "Pakistan",       "code": "+92",  "iso": "PK",  "digits": 10},
    {"flag": "🇧🇩", "name": "Bangladesh",     "code": "+880", "iso": "BD",  "digits": 10},
    {"flag": "🇱🇰", "name": "Sri Lanka",      "code": "+94",  "iso": "LK",  "digits": 9 },
    {"flag": "🇳🇵", "name": "Nepal",          "code": "+977", "iso": "NP",  "digits": 10},
    {"flag": "🇮🇹", "name": "Italy",          "code": "+39",  "iso": "IT",  "digits": 10},
    {"flag": "🇪🇸", "name": "Spain",          "code": "+34",  "iso": "ES",  "digits": 9 },
]


# HELPER FUNCTIONS

def get_country_display(country):
    return f"{country['flag']}  {country['name']}  ({country['code']})"

def get_digits_only(value):
    return ''.join(c for c in value if c.isdigit())

def format_phone_display(digits, country):
    if not digits:
        return ""
    mid = (country["digits"] + 1) // 2
    if len(digits) > mid:
        return digits[:mid] + " " + digits[mid:country["digits"]]
    return digits[:country["digits"]]

def validate_phone(phone_number, country):
    digits = get_digits_only(phone_number)
    required = country["digits"]

    # CHECK 1: Empty
    if len(digits) == 0:
        return {"valid": False, "message": f"Please enter a phone number.", "details": None}

    # CHECK 2: Correct length
    if len(digits) != required:
        return {"valid": False, "message": f"Must be exactly {required} digits. You entered {len(digits)}.", "details": None}

    # CHECK 3: Cannot start with 0
    if digits[0] == "0":
        return {"valid": False, "message": "Phone number cannot start with 0.", "details": None}

    # CHECK 4: Cannot be all same digits
    if len(set(digits)) == 1:
        return {"valid": False, "message": "Please enter a real phone number.", "details": None}

    # CHECK 5: Deep validation using phonenumbers library
    try:
        full_number = country["code"] + digits
        parsed = phonenumbers.parse(full_number)

        if phonenumbers.is_valid_number(parsed):
            region = geocoder.description_for_number(parsed, "en")
            line_type = phonenumbers.number_type(parsed)
            type_map = {
                phonenumbers.PhoneNumberType.MOBILE: "Mobile",
                phonenumbers.PhoneNumberType.FIXED_LINE: "Fixed Line",
                phonenumbers.PhoneNumberType.FIXED_LINE_OR_MOBILE: "Mobile / Fixed Line",
                phonenumbers.PhoneNumberType.TOLL_FREE: "Toll Free",
            }
            return {
                "valid": True,
                "message": "Valid phone number ✓",
                "details": {
                    "formatted": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
                    "region": region if region else country["name"],
                    "type": type_map.get(line_type, "Unknown"),
                }
            }
        else:
            return {"valid": False, "message": "This number is not valid for the selected country.", "details": None}
    except Exception:
        return {"valid": False, "message": "Could not parse this number. Please check and try again.", "details": None}


# =============================================
# UI
# =============================================

st.title("📱 Phone Number with Country Code")
st.divider()

# ── COUNTRY SELECTOR ──
country_options = [get_country_display(c) for c in COUNTRIES]

selected_display = st.selectbox(
    label="Select Country",
    options=country_options,
    index=0,
    help="Choose your country"
)

selected_index = country_options.index(selected_display)
selected_country = COUNTRIES[selected_index]

st.info(f"**Dial Code:** {selected_country['code']}  |  **Required digits:** {selected_country['digits']}")

# ── PHONE INPUT ──
phone_input = st.text_input(
    label="Phone Number",
    placeholder=f"Enter {selected_country['digits']}-digit number (without country code)",
    max_chars=selected_country["digits"] + 2,
)

digits_entered   = get_digits_only(phone_input)
formatted_display = format_phone_display(digits_entered, selected_country)
digit_count      = len(digits_entered)
required_digits  = selected_country["digits"]

# Progress bar — only when user has started typing
if digit_count > 0:
    progress = min(digit_count / required_digits, 1.0)
    st.progress(progress, text=f"{digit_count} / {required_digits} digits entered")

# ── BUTTONS ──
col1, col2 = st.columns([3, 1])

with col1:
    validate_clicked = st.button(
        label="Validate Number",
        disabled=False,          # ← always enabled, no ban symbol
        use_container_width=True,
        type="primary"
    )

with col2:
    if st.button("Clear", use_container_width=True):
        st.rerun()

# ── RESULT ──
if validate_clicked:
    # Now validation happens here — button click always works
    result = validate_phone(phone_input, selected_country)

    if result["valid"]:
        st.success(result["message"])
        details = result["details"]
        st.markdown(f"""
        <div class="result-box">
            <div class="result-row">
                <span class="result-label">Country</span>
                <span class="result-value">{selected_country['flag']} {selected_country['name']}</span>
            </div>
            <div class="result-row">
                <span class="result-label">Dial Code</span>
                <span class="result-value">{selected_country['code']}</span>
            </div>
            <div class="result-row">
                <span class="result-label">Number Entered</span>
                <span class="result-value">{formatted_display}</span>
            </div>
            <div class="result-row">
                <span class="result-label">Full International Number</span>
                <span class="result-value">{details['formatted']}</span>
            </div>
            <div class="result-row">
                <span class="result-label">Region</span>
                <span class="result-value">{details['region']}</span>
            </div>
            <div class="result-row">
                <span class="result-label">Number Type</span>
                <span class="result-value">{details['type']}</span>
            </div>
            <div class="result-row">
                <span class="result-label">Status</span>
                <span class="result-valid">✓ Valid</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.error(result["message"])
        st.markdown(f"""
        <div class="result-box">
            <div class="result-row">
                <span class="result-label">Country</span>
                <span class="result-value">{selected_country['flag']} {selected_country['name']}</span>
            </div>
            <div class="result-row">
                <span class="result-label">Number Entered</span>
                <span class="result-value">{formatted_display if formatted_display else "—"}</span>
            </div>
            <div class="result-row">
                <span class="result-label">Status</span>
                <span class="result-invalid">✗ Invalid</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

elif digit_count == 0:
    st.caption(f"Enter your {required_digits}-digit mobile number above")
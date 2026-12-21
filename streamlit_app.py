import streamlit as st
from urllib.parse import urlsplit

st.set_page_config(
    page_title="MissionCurrent",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================
# DESIGN AND BRANDING
# =====================================

st.html("""
<style>

.stApp {
    background: radial-gradient(
        ellipse at 90% 5%,
        #214B53 0%,
        #142C35 45%
    );
    color: #F3F7F8;
}

[data-testid="stHeader"] {
    background: #142C35;
}

.block-container {
    max-width: 1280px;
    padding-top: 4.5rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"] {
    display: none;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #F3F7F8 !important;
    letter-spacing: -.035em;
}

.stApp .stMarkdown p,
.stApp [data-testid="stWidgetLabel"] p {
    color: #E0EEEE !important;
}

.stApp [data-testid="stCaptionContainer"] p {
    color: #B9D4D6 !important;
}

hr {
    border-color: #38616A !important;
}

[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stForm"] {
    background: #1C3D46;
    border: 1px solid #38616A;
    border-radius: 18px;
}

/* BUTTONS */

.stApp button[data-testid^="stBaseButton"],
.stApp .stLinkButton a {
    background: #23525B !important;
    color: #FFFFFF !important;
    border: 1px solid #75B9BB !important;
    border-radius: 10px !important;
    min-height: 46px;
    font-weight: 650 !important;
}

.stApp button[data-testid^="stBaseButton"] *,
.stApp .stLinkButton a * {
    color: inherit !important;
}

.stApp button[data-testid^="stBaseButton-primary"] {
    background: #8DE2DE !important;
    color: #142C35 !important;
    border-color: #8DE2DE !important;
}

.stApp button[data-testid^="stBaseButton"]:hover,
.stApp .stLinkButton a:hover {
    background: #36747B !important;
    color: #FFFFFF !important;
}

.stApp button[data-testid^="stBaseButton"]:focus-visible {
    outline: 3px solid #A6E4DF !important;
    outline-offset: 2px;
}

/* FIX INPUT AND TEXT AREA COLORS */

.stApp [data-baseweb="input"],
.stApp [data-baseweb="textarea"],
.stApp [data-baseweb="select"] > div {
    background-color: #F3F7F8 !important;
    color: #142C35 !important;
}

.stApp input:not([type="checkbox"]),
.stApp textarea,
.stApp [data-testid="stTextArea"] textarea,
.stApp [data-testid="stTextInput"] input {
    background-color: #F3F7F8 !important;
    color: #142C35 !important;
    -webkit-text-fill-color: #142C35 !important;
    caret-color: #142C35 !important;
}

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #63767C !important;
    -webkit-text-fill-color: #63767C !important;
    opacity: 1 !important;
}

.stApp [data-baseweb="select"] div,
.stApp [data-baseweb="select"] span,
.stApp [data-baseweb="select"] svg {
    color: #142C35 !important;
}

[data-baseweb="popover"] [role="listbox"],
[data-baseweb="popover"] [role="option"] {
    background-color: #F3F7F8 !important;
    color: #142C35 !important;
}

.stApp textarea {
    line-height: 1.6 !important;
    font-size: 16px !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: #23525B;
    border: 1px dashed #65C5C4;
}

[data-testid="stFileUploaderDropzone"] span,
[data-testid="stFileUploaderDropzone"] small {
    color: #F3F7F8;
}

/* BRAND */

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: clamp(23px, 3vw, 32px);
    font-weight: 750;
    letter-spacing: -1px;
    color: #F3F7F8;
}

.eyebrow {
    font-size: 12px;
    color: #A6E4DF;
    letter-spacing: 2px;
    font-weight: 700;
}

/* HOMEPAGE */

.st-key-welcome {
    background: linear-gradient(
        115deg, #1B414A, #247F83
    ) !important;
    border: 1px solid #53999B !important;
    border-radius: 26px !important;
    padding: clamp(16px, 3vw, 34px) !important;
}

.hero-copy h1 {
    font-size: clamp(32px, 4vw, 52px);
    line-height: 1.08;
    margin: 12px 0;
}

.hero-copy p {
    font-size: 17px;
    line-height: 1.65;
    color: #E0EEEE;
}

.wave-art {
    width: 100%;
    max-height: 230px;
    display: block;
}

.st-key-welcome button {
    min-height: 56px !important;
}

.steps {
    display: flex;
    flex-wrap: wrap;
    gap: 10px 20px;
    margin: 10px 0 18px;
    color: #E0EEEE;
    font-size: 14px;
}

.steps span {
    display: flex;
    align-items: center;
    gap: 7px;
}

.steps b {
    background: #142C35;
    color: #A6E4DF;
    border-radius: 50%;
    width: 24px;
    height: 24px;
    display: grid;
    place-items: center;
}

/* WORKSPACE CARDS */

.tool-icon {
    width: 48px;
    height: 48px;
    border-radius: 14px;
    display: grid;
    place-items: center;
    margin-bottom: 8px;
}

[class*="st-key-workspace_"] {
    background: linear-gradient(
        150deg, #234750, #1C3D46
    ) !important;
    border: 1px solid #38616A !important;
    border-radius: 18px !important;
    padding: 12px !important;
    transition:
        transform .18s ease,
        border-color .18s ease;
}

[class*="st-key-workspace_"]:hover {
    transform: translateY(-3px);
    border-color: #65C5C4 !important;
}

.st-key-org_summary {
    background: linear-gradient(
        105deg, #234750, #1C3D46
    ) !important;
    border: 1px solid #48888C !important;
    border-radius: 18px !important;
    padding: 12px !important;
}

.summary-number {
    font-size: 26px;
    font-weight: 750;
    color: #A6E4DF;
}

.summary-label {
    color: #B9D4D6;
    font-size: 13px;
}

/* ORGANIZATION ONBOARDING */

.onboarding-steps {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 25px 0;
    gap: 10px;
}

.onboarding-step {
    flex: 1;
    text-align: center;
    color: #B9D4D6;
    font-size: 14px;
}

.step-circle {
    width: 38px;
    height: 38px;
    border-radius: 50%;
    background: #28565E;
    color: #B9D4D6;
    display: grid;
    place-items: center;
    margin: 0 auto 10px;
    font-weight: 700;
}

.step-active .step-circle {
    background: #8DE2DE;
    color: #142C35;
}

.step-active {
    color: #FFFFFF;
    font-weight: 650;
}

.step-complete .step-circle {
    background: #247F83;
    color: #FFFFFF;
}

.step-line {
    flex: .6;
    height: 2px;
    background: #38616A;
    margin-bottom: 28px;
}

.section-intro {
    color: #B9D4D6;
    font-size: 15px;
    line-height: 1.6;
    margin-bottom: 16px;
}

@media (prefers-reduced-motion: reduce) {
    [class*="st-key-workspace_"] {
        transition: none;
    }

    [class*="st-key-workspace_"]:hover {
        transform: none;
    }
}

</style>
""")


# =====================================
# WORKSPACE INFORMATION
# =====================================

TOOLS = [
    (
        "Funding & Grants",
        "search",
        "Discover new opportunities to fund your mission.",
        "#8DE2DE",
        "#28565E"
    ),
    (
        "Volunteers",
        "users",
        "Support the people who make your work possible.",
        "#B8DBAA",
        "#385649"
    ),
    (
        "Communications",
        "mail",
        "Keep your community informed and connected.",
        "#ACCCFA",
        "#304D64"
    ),
    (
        "Impact Reporting",
        "chart",
        "Understand and share the difference you make.",
        "#F1D39A",
        "#554C3D"
    ),
    (
        "Documents",
        "folder",
        "Bring your organizational resources together.",
        "#B8DCD7",
        "#305653"
    ),
    (
        "Connections",
        "link",
        "Manage resource links and future integrations.",
        "#D6C5F0",
        "#494862"
    )
]

ICONS = {
    "search":
        '<circle cx="10" cy="10" r="6"/>'
        '<path d="M15 15l6 6"/>',

    "users":
        '<circle cx="9" cy="7" r="3"/>'
        '<path d="M3 20v-3a6 6 0 0112 0v3 '
        'M16 4a3 3 0 010 6 '
        'M18 13a5 5 0 013 5v2"/>',

    "mail":
        '<rect x="3" y="5" width="18" height="14" rx="2"/>'
        '<path d="M3 6l9 7 9-7"/>',

    "chart":
        '<path d="M4 3v17h17 '
        'M8 16v-5 M13 16V7 M18 16V4"/>',

    "folder":
        '<path d="M3 7V5h7l2 3h9v12H3z"/>',

    "link":
        '<path d="M10 13a5 5 0 007 0l3-3'
        'a5 5 0 00-7-7l-2 2 '
        'M14 11a5 5 0 00-7 0l-3 3'
        'a5 5 0 007 7l2-2"/>'
}

SERVICES = [
    (
        "Google Drive",
        "drive",
        "drive.google.com",
        "/drive/folders/"
    ),
    (
        "Google Sheets",
        "sheets",
        "docs.google.com",
        "/spreadsheets/d/"
    ),
    (
        "Google Docs",
        "docs",
        "docs.google.com",
        "/document/d/"
    )
]

CATEGORIES = [
    "Community Development",
    "Education",
    "Environment",
    "Health & Wellness",
    "Human Services",
    "Arts & Culture",
    "Animal Welfare",
    "Youth Development",
    "Other"
]


# =====================================
# APPLICATION STATE
# =====================================

valid_pages = ["Home", "Organization"] + [
    t[0] for t in TOOLS
]

if st.session_state.get("page") not in valid_pages:
    st.session_state.page = "Home"

if "profile" not in st.session_state:
    st.session_state.profile = None

if "demo_files" not in st.session_state:
    st.session_state.demo_files = []

if "onboarding_step" not in st.session_state:
    st.session_state.onboarding_step = 1

if "profile_draft" not in st.session_state:
    st.session_state.profile_draft = None

if "setup_complete" not in st.session_state:
    st.session_state.setup_complete = False

profile = st.session_state.profile or {}
page = st.session_state.page


def navigate(destination):

    if destination == "Organization":

        if st.session_state.profile_draft is None:

            st.session_state.profile_draft = dict(
                st.session_state.profile or {}
            )

            st.session_state.onboarding_step = 1

    st.session_state.page = destination


def change_step(step):

    st.session_state.onboarding_step = step


def valid_link(value, host, prefix):

    if not value:
        return True

    try:

        p = urlsplit(value)

        return (
            p.scheme == "https"
            and p.hostname == host
            and p.path.startswith(prefix)
            and len(p.path) > len(prefix)
            and p.username is None
            and p.password is None
            and p.port in (None, 443)
        )

    except ValueError:

        return False


def valid_website(value):

    if not value:
        return True

    try:

        p = urlsplit(value)

        return (
            p.scheme in ("http", "https")
            and bool(p.hostname)
            and p.username is None
            and p.password is None
        )

    except ValueError:

        return False


def show_icon(symbol, color, background):

    st.html(f"""
    <div class="tool-icon"
         style="color:{color};background:{background}">

        <svg width="25" height="25"
             viewBox="0 0 24 24"
             fill="none"
             stroke="currentColor"
             stroke-width="1.7"
             stroke-linecap="round"
             stroke-linejoin="round">

            {ICONS[symbol]}

        </svg>

    </div>
    """)


def show_onboarding_progress(step):

    names = [
        "Organization",
        "Resources",
        "Attachments"
    ]

    html = '<div class="onboarding-steps">'

    for index, name in enumerate(names, 1):

        css = "onboarding-step"

        if index == step:
            css += " step-active"

        elif index < step:
            css += " step-complete"

        number = "✓" if index < step else index

        html += f"""
        <div class="{css}">
            <div class="step-circle">{number}</div>
            {name}
        </div>
        """

        if index < 3:
            html += '<div class="step-line"></div>'

    html += "</div>"

    st.html(html)


def finish_setup(files=None):

    st.session_state.profile = dict(
        st.session_state.profile_draft
    )

    if files:

        st.session_state.demo_files = [
            {
                "name": f.name,
                "data": f.getvalue()
            }
            for f in files
        ]

    st.session_state.profile_draft = None
    st.session_state.onboarding_step = 1
    st.session_state.setup_complete = True

    navigate("Home")
    st.rerun()


# =====================================
# TOP NAVIGATION
# =====================================

left, middle, right = st.columns([4, 1.3, 2.2])

with left:

    st.html("""
    <div class="brand">

        <svg width="44" height="38"
             viewBox="0 0 80 65">

            <path
                d="M6 18 C25 -2 48 38 74 14
                   M6 33 C25 13 48 53 74 29
                   M6 48 C25 28 48 68 74 44"
                fill="none"
                stroke="#65C5C4"
                stroke-width="6"
                stroke-linecap="round"/>

        </svg>

        <span>MissionCurrent</span>

    </div>
    """)

with middle:

    st.button(
        "Home",
        key="nav_home",
        use_container_width=True,
        on_click=navigate,
        args=("Home",)
    )

with right:

    st.button(
        "My organization" if profile else "+ Add nonprofit",
        key="nav_org",
        type="primary",
        use_container_width=True,
        on_click=navigate,
        args=("Organization",)
    )

st.divider()


# =====================================
# HOMEPAGE
# =====================================

if page == "Home":

    if st.session_state.setup_complete:

        st.success(
            "Your organization profile has been saved."
        )

        st.session_state.setup_complete = False

    if not profile:

        with st.container(
            border=True,
            key="welcome"
        ):

            copy, art = st.columns([3, 2])

            with copy:

                st.html("""
                <div class="hero-copy">

                    <div class="eyebrow">
                        BUILT AROUND YOUR MISSION
                    </div>

                    <h1>
                        Empowering people.<br>
                        Amplifying impact.
                    </h1>

                    <p>
                        Bring your organization,
                        your people and your resources
                        together in one workspace built
                        for the work that matters.
                    </p>

                </div>
                """)

            with art:

                st.html("""
                <svg class="wave-art"
                     viewBox="0 0 340 220"
                     aria-hidden="true">

                    <circle cx="225" cy="100" r="87"
                            fill="#A6E4DF"
                            opacity=".10"/>

                    <circle cx="225" cy="100" r="64"
                            fill="none"
                            stroke="#A6E4DF"
                            opacity=".25"/>

                    <circle cx="225" cy="100" r="43"
                            fill="none"
                            stroke="#A6E4DF"
                            opacity=".2"/>

                    <path
                        d="M10 78 C88 -2 175 172 330 49
                           M10 106 C88 26 175 200 330 77
                           M10 134 C88 54 175 228 330 105
                           M10 162 C88 82 175 256 330 133"
                        stroke="#A6E4DF"
                        stroke-width="5"
                        fill="none"
                        stroke-linecap="round"
                        opacity=".75"/>

                    <circle cx="68" cy="37" r="5"
                            fill="#D7F7F3"/>

                    <circle cx="304" cy="161" r="6"
                            fill="#D7F7F3"/>

                </svg>
                """)

            st.html("""
            <div class="steps">

                <span>
                    <b>1</b> Create your profile
                </span>

                <span>
                    <b>2</b> Add resources
                </span>

                <span>
                    <b>3</b> Explore your workspace
                </span>

            </div>
            """)

            cta, empty = st.columns([2, 2])

            with cta:

                st.button(
                    "Continue organization setup"
                    if st.session_state.profile_draft
                    else "+ Create your organization",
                    key="setup_cta",
                    type="primary",
                    use_container_width=True,
                    on_click=navigate,
                    args=("Organization",)
                )

    else:

        with st.container(
            border=True,
            key="org_summary"
        ):

            a, b = st.columns([3, 2])

            with a:

                st.html("""
                <div class="eyebrow">
                    YOUR ORGANIZATION
                </div>
                """)

                st.title(profile["name"])

                st.caption(
                    " · ".join(
                        filter(
                            None,
                            [
                                profile.get("category"),
                                profile.get("location")
                            ]
                        )
                    )
                )

                if profile.get("mission"):

                    st.text(profile["mission"])

            with b:

                count = sum(
                    bool(profile.get(field))
                    for _, field, _, _ in SERVICES
                )

                attached = len(
                    st.session_state.demo_files
                )

                required_fields = (
                    "name",
                    "category",
                    "location",
                    "mission",
                    "description"
                )

                completed = sum(
                    bool(
                        str(profile.get(field, "")).strip()
                    )
                    for field in required_fields
                )

                st.html(f"""
                <div class="summary-number">
                    {completed}/5
                </div>

                <div class="summary-label">
                    Required profile fields completed
                </div>
                """)

                st.progress(completed / 5)

                st.caption(
                    f"{count} saved resource links · "
                    f"{attached} demo files"
                )

                st.button(
                    "Edit organization",
                    key="edit_home",
                    use_container_width=True,
                    on_click=navigate,
                    args=("Organization",)
                )

    st.write("")

    st.header("Your workspace")

    st.caption(
        "Everything you need to support your "
        "organization, in one place."
    )

    for start in range(0, len(TOOLS), 3):

        columns = st.columns(3)

        for index, (col, tool) in enumerate(
            zip(columns, TOOLS[start:start + 3]),
            start
        ):

            name, symbol, description, color, background = tool

            with col:

                with st.container(
                    border=True,
                    key=f"workspace_{index}"
                ):

                    show_icon(
                        symbol,
                        color,
                        background
                    )

                    st.subheader(name)

                    st.write(description)

                    st.button(
                        "Explore →",
                        key=f"open_{index}",
                        use_container_width=True,
                        on_click=navigate,
                        args=(name,)
                    )

    st.caption(
        "Built for your mission. "
        "Designed around your people."
    )


# =====================================
# ORGANIZATION ONBOARDING
# =====================================

elif page == "Organization":

    if st.session_state.profile_draft is None:

        st.session_state.profile_draft = dict(
            profile
        )

    draft = st.session_state.profile_draft
    step = st.session_state.onboarding_step

    st.title(
        "Edit your organization"
        if profile
        else "Create your organization"
    )

    st.caption(
        "Build a workspace around your mission."
    )

    show_onboarding_progress(step)

    st.progress((step - 1) / 3)

    st.caption(f"Step {step} of 3")

    # =================================
    # STEP 1: ORGANIZATION INFORMATION
    # =================================

    if step == 1:

        with st.form(
            "organization_information",
            enter_to_submit=False
        ):

            st.header("Organization information")

            st.caption(
                "Complete all fields marked with an "
                "asterisk before continuing. Use fictional "
                "organization information in this prototype."
            )

            name = st.text_input(
                "Organization name *",
                value=draft.get("name", ""),
                placeholder="Enter your organization name"
            )

            a, b = st.columns(2)

            with a:

                current = draft.get("category", "")

                category = st.selectbox(
                    "Area of focus *",
                    CATEGORIES,
                    index=CATEGORIES.index(current)
                    if current in CATEGORIES
                    else None,
                    placeholder="Select an area of focus"
                )

            with b:

                location = st.text_input(
                    "Location *",
                    value=draft.get("location", ""),
                    placeholder="City, State"
                )

            website = st.text_input(
                "Organization website (optional)",
                value=draft.get("website", ""),
                placeholder="https://"
            )

            mission = st.text_area(
                "Mission statement *",
                value=draft.get("mission", ""),
                placeholder=(
                    "What does your organization "
                    "aim to accomplish?"
                ),
                height=150
            )

            description = st.text_area(
                "About your organization *",
                value=draft.get("description", ""),
                placeholder=(
                    "Describe your programs, services "
                    "and the communities you support."
                ),
                height=180
            )

            st.divider()

            submitted = st.form_submit_button(
                "Save & Continue →",
                type="primary",
                use_container_width=True
            )

            if submitted:

                missing = []

                if not name.strip():
                    missing.append("Organization name")

                if not category:
                    missing.append("Area of focus")

                if not location.strip():
                    missing.append("Location")

                if not mission.strip():
                    missing.append("Mission statement")

                if not description.strip():
                    missing.append("About your organization")

                if missing:

                    st.error(
                        "Please complete: "
                        + ", ".join(missing)
                        + "."
                    )

                elif not valid_website(
                    website.strip()
                ):

                    st.error(
                        "Enter a valid website URL "
                        "beginning with https:// or "
                        "leave it blank."
                    )

                else:

                    draft.update({
                        "name": name.strip(),
                        "category": category,
                        "location": location.strip(),
                        "website": website.strip(),
                        "mission": mission.strip(),
                        "description": description.strip()
                    })

                    st.session_state.profile_draft = draft
                    st.session_state.onboarding_step = 2

                    st.rerun()

    # =================================
    # STEP 2: WORKSPACE RESOURCES
    # =================================

    elif step == 2:

        with st.form(
            "organization_resources",
            enter_to_submit=False
        ):

            st.header("Add your workspace resources")

            st.write(
                "Bring your organization's existing "
                "resources into your MissionCurrent workspace."
            )

            st.caption(
                "All resource links are optional."
            )

            links = {}

            for label, field, host, prefix in SERVICES:

                st.subheader(label)

                links[field] = st.text_input(
                    f"{label} link",
                    value=draft.get(field, ""),
                    placeholder=f"https://{host}{prefix}...",
                    key=f"resource_{field}",
                    label_visibility="collapsed"
                ).strip()

            st.info(
                "This version saves resource links only. "
                "Live Google account authorization and "
                "file synchronization are not connected yet."
            )

            st.divider()

            submitted = st.form_submit_button(
                "Save & Continue →",
                type="primary",
                use_container_width=True
            )

            if submitted:

                invalid = [
                    label
                    for label, field, host, prefix in SERVICES
                    if not valid_link(
                        links[field],
                        host,
                        prefix
                    )
                ]

                if invalid:

                    st.error(
                        "Check these resource links: "
                        + ", ".join(invalid)
                        + "."
                    )

                else:

                    draft.update(links)

                    st.session_state.profile_draft = draft
                    st.session_state.onboarding_step = 3

                    st.rerun()

        a, b = st.columns(2)

        with a:

            st.button(
                "← Back",
                key="back_to_information",
                use_container_width=True,
                on_click=change_step,
                args=(1,)
            )

        with b:

            if st.button(
                "Skip for now",
                key="skip_resources",
                use_container_width=True
            ):

                st.session_state.onboarding_step = 3
                st.rerun()

        st.caption(
            "Back and Skip do not save unsaved changes "
            "to this section."
        )

    # =================================
    # STEP 3: DOCUMENT ATTACHMENTS
    # =================================

    elif step == 3:

        with st.form(
            "organization_attachments",
            enter_to_submit=False
        ):

            st.header("Attach organizational resources")

            st.write(
                "Add demonstration documents, spreadsheets "
                "and other materials to your workspace."
            )

            st.caption(
                "This section is optional."
            )

            files = st.file_uploader(
                "Upload documents or spreadsheets",
                type=[
                    "pdf",
                    "docx",
                    "xlsx",
                    "csv",
                    "txt"
                ],
                accept_multiple_files=True
            )

            st.caption(
                "Up to five files, 10 MB each. "
                "Use fictional files only."
            )

            if st.session_state.demo_files:

                st.subheader("Previously attached files")

                for file in st.session_state.demo_files:

                    st.text(file["name"])

                st.caption(
                    "New uploads will replace previous files. "
                    "Leaving this empty keeps existing files."
                )

            st.warning(
                "This is a prototype with temporary session "
                "storage. Do not upload confidential documents, "
                "real volunteer applications or donor information."
            )

            st.divider()

            st.subheader("Your organization")

            st.write(draft.get("name", ""))

            st.caption(
                " · ".join(
                    filter(
                        None,
                        [
                            draft.get("category"),
                            draft.get("location")
                        ]
                    )
                )
            )

            submitted = st.form_submit_button(
                "Finish Setup →",
                type="primary",
                use_container_width=True
            )

            if submitted:

                if len(files) > 5 or any(
                    f.size > 10 * 1024 * 1024
                    for f in files
                ):

                    st.error(
                        "Upload at most five files "
                        "of 10 MB each."
                    )

                else:

                    finish_setup(files)

        st.button(
            "← Back",
            key="back_to_resources",
            on_click=change_step,
            args=(2,)
        )

        st.caption(
            "You can finish setup without uploading "
            "any files."
        )

    st.divider()

    if st.button(
        "Cancel setup" if not profile else "Cancel changes",
        key="cancel_setup"
    ):

        st.session_state.profile_draft = None
        st.session_state.onboarding_step = 1

        navigate("Home")
        st.rerun()


# =====================================
# CONNECTIONS AND DOCUMENTS
# =====================================

elif page == "Communications":

    from agents.communications import render_communications

    render_communications(profile)

    st.button(
        "Back to home",
        key="comm_back_home",
        on_click=navigate,
        args=("Home",)
    )


elif page in ("Connections", "Documents"):

    st.title(page)

    if not profile:

        st.info(
            "Create an organization profile "
            "to add resources."
        )

        st.button(
            "Create organization profile",
            type="primary",
            on_click=navigate,
            args=("Organization",)
        )

    else:

        st.header("Google Workspace resources")

        for service, field, host, prefix in SERVICES:

            url = profile.get(field, "")

            with st.container(border=True):

                a, b = st.columns([3, 2])

                with a:

                    st.subheader(service)

                    st.caption(
                        "Link saved · not connected"
                        if url
                        else "No link added"
                    )

                with b:

                    if url and valid_link(
                        url,
                        host,
                        prefix
                    ):

                        st.link_button(
                            "Open resource",
                            url,
                            use_container_width=True
                        )

                    else:

                        st.button(
                            "Add link",
                            key=f"add_{field}",
                            use_container_width=True,
                            on_click=navigate,
                            args=("Organization",)
                        )

        st.caption(
            "Live Google account authorization "
            "is not implemented."
        )

        st.header("Attached demo files")

        if st.session_state.demo_files:

            for file in st.session_state.demo_files:

                st.text(
                    f"{file['name']} · "
                    f"{len(file['data']) / 1024:.1f} KB"
                )

            if st.button("Remove all uploaded files"):

                st.session_state.demo_files = []
                st.rerun()

        else:

            st.caption("No demo files attached.")

        st.button(
            "Edit resources",
            type="primary",
            on_click=navigate,
            args=("Organization",)
        )


# =====================================
# INDIVIDUAL WORKSPACES
# =====================================

else:

    for name, symbol, description, color, background in TOOLS:

        if page == name:

            show_icon(
                symbol,
                color,
                background
            )

            st.title(name)

            st.write(description)

    with st.container(border=True):

        st.subheader("Workspace in development")

        st.write(
            "This feature will be available "
            "in a future version."
        )

    st.button(
        "Back to home",
        on_click=navigate,
        args=("Home",)
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "MissionCurrent · Empowering people. "
    "Amplifying impact. · Prototype"
)
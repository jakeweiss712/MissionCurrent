import streamlit as st

from core.ai_engine import (
    AUDIENCES,
    KINDS,
    TONES,
    generate_draft
)


# =====================================
# CUSTOM SELECTION COMPONENT
# =====================================

def custom_select(label, options, key, placeholder):

    selected = st.selectbox(
        label,
        list(options) + ["Other — specify your own"],
        key=f"comm_request_{key}"
    )

    if selected == "Other — specify your own":

        return st.text_input(
            f"Specify your {label.lower()}",
            placeholder=placeholder,
            key=f"comm_request_custom_{key}"
        ).strip()

    return selected


# =====================================
# COMMUNICATIONS WORKSPACE
# =====================================

def render_communications(profile):

    st.title("Communications")

    st.caption(
        "Keep your community informed, "
        "connected and inspired."
    )

    if not profile:

        st.info(
            "Create your organization profile "
            "before drafting communications."
        )

        return

    # Keep drafts associated with the
    # organization that created them.

    context = tuple(
        profile.get(k, "")
        for k in (
            "name",
            "mission",
            "description",
            "location",
            "website"
        )
    )

    if "comm_revision" not in st.session_state:
        st.session_state.comm_revision = 0

    if st.session_state.get("comm_context") != context:

        st.session_state.comm_context = context
        st.session_state.comm_draft = None
        st.session_state.comm_revision += 1

        # Clear previous organization request fields.

        for key in list(st.session_state.keys()):

            if key.startswith("comm_request_"):
                del st.session_state[key]

    # =================================
    # ORGANIZATION SUMMARY
    # =================================

    with st.container(border=True):

        st.caption("YOUR ORGANIZATION")

        st.subheader(profile["name"])

        if profile.get("mission"):
            st.text(profile["mission"])

    st.caption(
        "Prototype mode · Template-based drafts · "
        "No messages are automatically sent."
    )

    # =================================
    # COMMUNICATION REQUEST
    # =================================

    with st.container(border=True):

        st.subheader("Create a communication")

        st.write(
            "Tell us what you want to communicate "
            "and who you want to reach."
        )

        kind = custom_select(
            "Communication type",
            KINDS,
            "kind",
            "Example: Annual fundraising appeal"
        )

        a, b = st.columns(2)

        with a:

            audience = custom_select(
                "Audience",
                AUDIENCES,
                "audience",
                "Example: Local business owners"
            )

        with b:

            tone = custom_select(
                "Tone",
                TONES,
                "tone",
                "Example: Persuasive but understated"
            )

        if tone and tone not in TONES:

            st.caption(
                "Your custom tone will be retained. "
                "The demo engine uses a standard tone "
                "until the language model is connected."
            )

        subject = st.text_input(
            "Subject or headline (optional)",
            placeholder="Example: December community update",
            key="comm_request_subject"
        )

        details = st.text_area(
            "What would you like to communicate? *",
            height=190,
            placeholder=(
                "Enter your goals, recent accomplishments, "
                "important dates, announcements or "
                "other relevant information."
            ),
            key="comm_request_details"
        )

        st.caption(
            "Use verified fictional information "
            "while testing this prototype."
        )

        st.divider()

        ready = all([
            kind.strip(),
            audience.strip(),
            tone.strip(),
            details.strip()
        ])

        submitted = st.button(
            "Generate demo draft →",
            key="generate_communication",
            type="primary",
            use_container_width=True,
            disabled=not ready
        )

        if not ready:

            st.caption(
                "Complete all required fields "
                "to generate your draft."
            )

        if submitted:

            try:

                result = generate_draft(
                    profile,
                    kind,
                    audience,
                    tone,
                    details,
                    subject
                )

            except ValueError as exc:

                st.error(str(exc))

            else:

                st.session_state.comm_draft = {
                    **result,
                    "approved": False,
                    "kind": kind,
                    "audience": audience,
                    "tone": tone
                }

                st.session_state.comm_revision += 1

    # =================================
    # DRAFT REVIEW
    # =================================

    record = st.session_state.get("comm_draft")

    if not record:
        return

    st.write("")

    with st.container(border=True):

        st.subheader("Review your draft")

        st.caption(
            f'{record["kind"]} · '
            f'{record["audience"]} · '
            f'{record["tone"]}'
        )

        revision = st.session_state.comm_revision

        subject_key = f"comm_subject_{revision}"
        body_key = f"comm_body_{revision}"

        def save_edit():

            current = st.session_state.comm_draft

            current["subject"] = (
                st.session_state[subject_key]
            )

            current["body"] = (
                st.session_state[body_key]
            )

            # Changes require renewed approval.

            current["approved"] = False

        st.text_input(
            "Subject / headline",
            value=record["subject"],
            key=subject_key,
            on_change=save_edit
        )

        st.text_area(
            "Draft content",
            value=record["body"],
            height=350,
            key=body_key,
            on_change=save_edit
        )

        st.caption(
            f'{len(record["body"].split())} words'
        )

        st.divider()

        # =============================
        # HUMAN REVIEW AND APPROVAL
        # =============================

        if record["approved"]:

            st.success(
                "Approved for export. "
                "Nothing has been sent."
            )

            st.download_button(
                "Download approved draft",
                data=(
                    record["subject"]
                    + "\n\n"
                    + record["body"]
                ),
                file_name="missioncurrent_draft.txt",
                mime="text/plain",
                use_container_width=True
            )

        else:

            st.caption(
                "Review the information and wording "
                "before approving your communication."
            )

            if st.button(
                "Approve draft",
                key="approve_communication",
                type="primary",
                use_container_width=True
            ):

                if (
                    not record["body"].strip()
                    or not record["subject"].strip()
                ):

                    st.error(
                        "The subject and draft "
                        "cannot be empty."
                    )

                else:

                    record["approved"] = True
                    st.rerun()

        if st.button(
            "Discard draft",
            key="discard_communication",
            use_container_width=True
        ):

            st.session_state.comm_draft = None
            st.session_state.comm_revision += 1
            st.rerun()
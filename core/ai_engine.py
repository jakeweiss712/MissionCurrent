"""
MissionCurrent shared draft engine.
Current provider: template-based demonstration.
"""

KINDS = (
    "Newsletter",
    "Donor appreciation",
    "Event announcement",
    "Volunteer email",
    "Social media",
    "Custom communication"
)

AUDIENCES = (
    "Community members",
    "Donors",
    "Volunteers",
    "Employees",
    "Board members",
    "General public"
)

TONES = (
    "Warm & professional",
    "Formal",
    "Friendly",
    "Informative",
    "Inspirational",
    "Concise"
)


def generate_draft(
    profile,
    kind,
    audience,
    tone,
    details,
    subject=""
):

    org = str(profile.get("name", "")).strip()
    mission = str(profile.get("mission", "")).strip()

    kind = kind.strip()
    audience = audience.strip()
    tone = tone.strip()
    details = details.strip()
    subject = subject.strip()

    if not org:
        raise ValueError("An organization is required.")

    if not kind:
        raise ValueError("Enter a communication type.")

    if not audience:
        raise ValueError("Enter your target audience.")

    if not tone:
        raise ValueError("Enter your preferred tone.")

    if not details:
        raise ValueError("Enter communication details.")

    default_subjects = {
        "Newsletter":
            f"Updates from {org}",

        "Donor appreciation":
            f"Thank you from {org}",

        "Event announcement":
            f"Event announcement | {org}",

        "Volunteer email":
            f"Volunteer update | {org}",

        "Social media":
            f"News from {org}",

        "Custom communication":
            f"A message from {org}"
    }

    openings = {
        "Newsletter":
            "Here are the latest updates "
            "from our organization.",

        "Donor appreciation":
            "Thank you for your support "
            "of our organization.",

        "Event announcement":
            "We would like to share the "
            "following event information.",

        "Volunteer email":
            "Here is an update for our "
            "volunteer community.",

        "Social media":
            "Here is what is happening "
            "at our organization.",

        "Custom communication":
            "We would like to share the "
            "following information."
    }

    greetings = {
        "Warm & professional":
            f"Dear {audience.lower()},",

        "Formal":
            f"Dear {audience.lower()},",

        "Friendly":
            f"Hello, {audience.lower()}!",

        "Informative":
            f"Dear {audience.lower()},",

        "Inspirational":
            f"To our {audience.lower()},",

        "Concise":
            ""
    }

    closings = {
        "Warm & professional":
            "Warm regards,",

        "Formal":
            "Sincerely,",

        "Friendly":
            "Thanks for being part of our community,",

        "Informative":
            "Regards,",

        "Inspirational":
            "Together, we can make a difference.",

        "Concise":
            ""
    }

    # Custom tones are accepted, but the demo
    # uses a standard tone until AI is connected.

    effective_tone = (
        tone if tone in TONES
        else "Warm & professional"
    )

    title = subject or default_subjects.get(
        kind,
        f"{kind} | {org}"
    )

    opening = openings.get(
        kind,
        "We would like to share the following "
        "information with you."
    )

    if kind == "Social media":

        parts = [title, details]

        if mission and effective_tone != "Concise":
            parts.append(f"Our mission: {mission}")

        parts.append(f"— {org}")

    else:

        parts = [
            greetings[effective_tone],
            opening if effective_tone != "Concise" else "",
            details
        ]

        if mission and effective_tone != "Concise":
            parts.append(f"Our mission: {mission}")

        parts.append(
            "\n".join(
                filter(
                    None,
                    [closings[effective_tone], org]
                )
            )
        )

    body = "\n\n".join(
        part for part in parts if part
    )

    return {
        "subject": title,
        "body": body
    }
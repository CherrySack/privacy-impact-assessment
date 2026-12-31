"""Workspace fields and calculation selection."""
def field(key, label, kind="text", choices=(), default=""):
    return dict(key=key, label=label, kind=kind, choices=choices, default=default)


OWNER = field("owner", "Responsible owner")
NAME = field("name", "Record name")
DATE = field("due", "Next review / due date", "date")
STATUS = field("status", "Status", "select", ("Planned", "In progress", "Complete"))
NOTES = field("notes", "Notes", "long")
LIKELIHOOD = field("likelihood", "Likelihood (1–5)", "scale", default=3)
IMPACT = field("impact", "Impact (1–5)", "scale", default=3)


def project(title, description, fields, metric):
    return dict(title=title, description=description, fields=[NAME, OWNER, *fields, NOTES], metric=metric)


PROJECTS = {
    57: project("Privacy Impact Assessment Automation Tool", "Assess privacy impacts of processing activities.",
                [field("activity", "Processing activity"), LIKELIHOOD, IMPACT,
                 field("residual", "Residual risk score (1–25)", "integer", default=6), DATE, STATUS], "privacy"),
}

# Additional workflow fields
PROJECTS[57]["fields"].extend([
    field('subjects', 'Affected groups', 'text', (), ''),
    field('measures', 'Mitigation measures', 'long', (), ''),
])

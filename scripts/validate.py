from pathlib import Path
import xml.etree.ElementTree as ET


def check(path, tag, fields):
    root = ET.parse(path).getroot()
    if root.tag != tag:
        raise SystemExit(f"{path}: expected {tag}")
    for field in fields:
        if not root.findtext(field, "").strip():
            raise SystemExit(f"{path}: missing {field}")
    return root


check("ca_profile.xml", "CommunityApplications", ["Profile", "Icon"])
apps = sorted(Path("templates").rglob("*.xml"))
for path in apps:
    app = check(path, "Container", ["Name", "Repository"])
    if app.get("version") != "2":
        raise SystemExit(f"{path}: expected Container version 2")
    if not any(app.findtext(k, "").strip() for k in ("Project", "Support")):
        raise SystemExit(f"{path}: missing Project or Support")
print(f"Validated profile and {len(apps)} Docker templates.")

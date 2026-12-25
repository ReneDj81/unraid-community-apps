# Unraid Community Apps

Docker templates maintained by [ReneDj81](https://github.com/ReneDj81) for Unraid Community Applications. No apps have been submitted yet.

## Contributing

Add one version 2 XML file per application under `templates/`. Prefer upstream images. Document ports, persistent paths and required settings. Never include credentials or private host details.

Run `python3 scripts/validate.py` from the repository root. Test installation, restart, upgrade and data persistence on Unraid before opening a pull request. CI checks XML structure only. Before submission, run Validate and Scan in the [Unraid portal](https://ca.unraid.net/submit/new).

## Support

[Open an issue](https://github.com/ReneDj81/unraid-community-apps/issues) for template problems. Include the Unraid version, image tag and reproduction steps. Redact secrets from logs. Report application bugs upstream.

Based on the [Unraid starter](https://github.com/unraid/unraid-community-apps-starter). Templates are MIT licensed. Container images have their own licenses.

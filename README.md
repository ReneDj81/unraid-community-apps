# Unraid Community Apps

Docker templates maintained by [ReneDj81](https://github.com/ReneDj81) for Unraid Community Applications. No apps have been submitted yet.

## Contributing

Add one version 2 XML file per application under `templates/`. Prefer upstream images. Document ports, persistent paths and required settings. Never include credentials or private host details.

Run `python3 scripts/validate.py` from the repository root. Test installation, restart, upgrade and data persistence on Unraid before opening a pull request. CI checks XML structure only. Before submission, run Validate and Scan in the [Unraid portal](https://ca.unraid.net/submit/new).

## Support

[Open an issue](https://github.com/ReneDj81/unraid-community-apps/issues) for template problems. Include the Unraid version, image tag and reproduction steps. Redact secrets from logs. Report application bugs upstream.

Based on the [Unraid starter](https://github.com/unraid/unraid-community-apps-starter). Templates are MIT licensed. Container images have their own licenses.

## OpenJarvis (experimental, linux/amd64)

[Template](templates/openjarvis.xml) · [Upstream source](https://github.com/open-jarvis/OpenJarvis/tree/3bc26e6ecc0f74b7c1219700566c06150f0dc733) · [Apache 2.0](https://github.com/open-jarvis/OpenJarvis/blob/3bc26e6ecc0f74b7c1219700566c06150f0dc733/LICENSE)

The dedicated OpenJarvis workflow builds the pinned upstream Dockerfile, adds license material and OCI metadata, then checks API authentication, Ollama inference and restart behavior before publishing to GHCR from main. Update the source revision, image tag and template together. A fresh runner pulls the template image anonymously. The upstream application is unmodified.

Use a separate Ollama server with a model installed. Set OLLAMA_HOST to a URL reachable from Docker, never localhost for an external backend. Create a fresh appdata directory owned by 10001:10001 with mode 0700. Set a unique API key using `openssl rand -hex 32`. The masked field is stored locally in plain text. Restrict HTTP port 18080 to a trusted network. Verify model discovery, inference and persistence before relying on this build.

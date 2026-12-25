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

The dedicated OpenJarvis workflow extends our digest-pinned upstream build (including its license) with a small initializer, then checks API authentication, Ollama inference and restart behavior before publishing to GHCR from main. Update the source revision, image tag and template together. A fresh runner pulls the template image anonymously. The upstream application is unmodified.

### First start

Select **cloud** and enter an [OpenAI API key](https://platform.openai.com/api-keys) for paid OpenAI inference. No Ollama URL is needed. The default cloud model is `gpt-4o-mini`. Requests leave the local network in cloud mode. For **ollama**, set a reachable Ollama URL and download a model on that server. Leave the other provider's field empty. Model IDs can be overridden with `OJ_MODEL`.

Mount a dedicated empty directory at `/home/openjarvis`. The packaging entrypoint briefly runs as root to initialize it, then drops to UID/GID 10001 before generating secrets or running Jarvis. It refuses to reassign nonempty directories owned by another user. Home permissions are set to 0700. No recursive ownership changes are made. Container console sessions default to root.

Leave the optional local access key blank. In the Unraid container console, run:

```sh
cat /home/openjarvis/.openjarvis-api-key
```

This generated key (0600) survives container replacement with the same mount. Use it as the Bearer token for the OpenJarvis API. An explicit `OPENJARVIS_API_KEY` overrides the file. Never use your provider key for local authentication. Masked environment variables are stored in the local Docker configuration. Protect your flash backups, appdata and Docker access. Keep HTTP on a trusted network or use TLS.

CI uses an isolated mock for OpenAI and a real local Ollama model. No paid API request is made. The icon is served from the pinned upstream frontend.

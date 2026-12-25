"""Initialize a dedicated home, then run Jarvis without root privileges."""
import os
import secrets
import stat
import sys
from pathlib import Path

home = Path("/home/openjarvis")
uid = 10001
os.umask(0o077)
if os.geteuid() == 0:
    if home.is_symlink() or not home.is_dir():
        sys.exit("Expected a dedicated OpenJarvis home directory")
    if home.stat().st_uid != uid:
        if any(home.iterdir()):
            sys.exit("Refusing to take ownership of a nonempty directory. Use an empty directory or restore ownership to 10001:10001.")
        home.chmod(0o700)
        os.chown(home, uid, uid)
    os.setgroups([])
    os.setgid(uid)
    os.setuid(uid)
if os.geteuid() != uid:
    sys.exit("Run the initializer as root or use UID 10001 with a writable home")
home.chmod(0o700)
env = os.environ
args = sys.argv[1:]
if args[:1] == ["serve"]:
    engine = env.get("OPENJARVIS_ENGINE_DEFAULT", "ollama").strip().lower()
    if "--engine" not in args and "-e" not in args:
        if engine == "cloud":
            if not env.get("OPENAI_API_KEY", "").strip():
                sys.exit("Cloud mode requires OPENAI_API_KEY")
        elif engine == "ollama":
            if not env.get("OLLAMA_HOST", "").strip():
                sys.exit("Ollama mode requires OLLAMA_HOST")
            env.pop("OPENAI_API_KEY", None)
        else:
            sys.exit("Select ollama or cloud")
        args += ["--engine", engine]
        model = env.get("OJ_MODEL", "").strip() or ("gpt-4o-mini" if engine == "cloud" else "")
        if model and "--model" not in args and "-m" not in args:
            args += ["--model", model]
    if not env.get("OPENJARVIS_API_KEY", "").strip():
        key = home / ".openjarvis-api-key"
        try:
            with key.open("x") as out:
                out.write(secrets.token_hex(32) + "\n")
        except FileExistsError:
            pass
        info = key.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_uid != uid or info.st_mode & 0o077:
            sys.exit("Expected a private key file owned by UID 10001 with mode 0600")
        value = key.read_text().strip()
        if len(value) != 64 or not all(c in "0123456789abcdef" for c in value):
            sys.exit("Invalid generated key file")
        env["OPENJARVIS_API_KEY"] = value
os.execvp("jarvis", ["jarvis", *args])

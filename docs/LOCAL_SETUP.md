# Local setup

Run commands from the PROK root in Bash. This setup targets Ubuntu 26.04 on 16 GB RAM and binds services to loopback. Use only synthetic records.

## Prerequisites

- Docker Engine with the Compose plugin and permission to run containers.
- uv (verified with 0.13.13) and Node 24.21.0 with npm. The backend uses Python 3.12.16 via uv. Ubuntu's system Python and the pre-existing backend/.venv are left alone.
- For mobile, Flutter 3.50.4, JDK 21, Android SDK with Platforms 35 and 36, build tools 36.0.0, NDK 28.2.13676358, CMake 3.22.1, accepted licenses, platform tools and adb. Use a physical device instead of an emulator. Set ANDROID_HOME and JAVA_HOME for nonstandard installations.
- Allow network access for the first installation. Run builds sequentially. MongoDB is limited to 2 GiB. The Android build uses two Gradle workers.

## Start and stop

```bash
scripts/prok setup
scripts/prok seed
scripts/prok start
```

Setup synchronizes backend/.venv-foundation from the hash-locked requirements and runs npm ci. npm regenerates web/node_modules, including previously tracked dependency caches. Do not keep custom code there. No existing environment file is overwritten. The launcher supplies database, upload, CORS, signing and API settings directly and disables external AI calls. For manual processes, backend/.env.example and web/.env.example document the settings. A manual launch may read an existing .env and reach a different database.

Start runs the API and web server in the foreground. Check [readiness](http://127.0.0.1:8000/ready), [API documentation](http://127.0.0.1:8000/docs) and [React](http://127.0.0.1:5173). The web console requires the admin role. Read the corresponding synthetic email in the private file `.local/demo-accounts` and the generated local password in `.local/demo-password`. Never share these files. Keep them with the development volume. Repeating the seed does not reset passwords.

In another terminal, run `scripts/prok stop`. This asks the repository's supervisor to stop its own children, then stops the isolated Compose service without deleting its volume. Ctrl+C stops the foreground processes only. Run stop afterward to free MongoDB memory.

## Ports and storage

| Variable | Default | Use |
|---|---|---|
| PROK_API_PORT | 8000 | FastAPI, Vite API URL and USB forwarding |
| PROK_WEB_PORT | 5173 | React and allowed browser origins |
| PROK_MONGO_PORT | 28017 | Development MongoDB on loopback |

If a port is busy, leave its owner running. Export replacements in each terminal before launching commands.

```bash
export PROK_API_PORT=8100 PROK_WEB_PORT=5273 PROK_MONGO_PORT=28017
scripts/prok start
```

Use `scripts/prok db` for MongoDB alone. The separate Compose project prok-foundation uses the prok_dev database and prok-foundation_development volume. It never mounts database/init.js or the original database volume. Development uploads live in .local/uploads. Do not run volume cleanup or legacy initialization against shared data.

For the optional richer demonstration run `scripts/prok story`. This also seeds base accounts. It adds a synthetic student, courses, attendance and sample metadata once. Sample document metadata is not proof of downloadable file content. A partially completed run stops on retry. Inspect the demo_runs marker and records before repair.

## Android

Enable developer options and USB debugging, connect the phone and authorize this computer. Start the API first. With one authorized device, run

```bash
adb devices
scripts/prok phone
```

The launcher uses adb reverse and passes API_BASE_URL through a Dart build definition. If several devices are present select the phone using ANDROID_SERIAL and Flutter's device selection. Cleartext local HTTP is for debug builds only. For standalone emulator runs use the Android emulator host alias 10.0.2.2. Never embed credentials in build definitions.

## This workstation

The installed Flutter snap failed to initialize in the execution environment. The launcher automatically prefers the verified SDK in .local/tools/sdk/flutter, Temurin 21 in .local/tools/jdk and the Android 36 platform under .local/tools/android when present. They are ignored local tools, not part of a checkout. Gradle caches are stored in .local/gradle. On a new machine provide the prerequisites above. No system-wide SDK changes are required by the launcher.

The production web bundle is generated in .local/web-dist to preserve the old tracked dist directory. The Android runner uses edu.prok.prok_mobile as a development identifier. Confirm the final application ID and signing before any release.

## Change one local demo password

Run `scripts/prok reset-password` from the repository root. Enter a seeded email from `.local/demo-accounts`, then enter your new password twice. Typing is hidden. The command changes only that account in prok_dev. The shared `.local/demo-password` file stays unchanged for the other accounts. Existing sessions remain active.

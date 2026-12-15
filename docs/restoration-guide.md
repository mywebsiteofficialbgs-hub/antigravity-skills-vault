# Portable Restoration Guide (`restoration-guide.md`)

Follow these steps to restore the complete skill library on a new laptop, after reinstalling Windows, or when switching between Windows, macOS, and Linux.

---

## Step 1: Prerequisites

1. **Install Git** (`winget install Git.Git` on Windows, `brew install git` on macOS, or `sudo apt install git` on Linux).
2. **Authenticate with GitHub** using a supported method:
   - Windows: Git Credential Manager (sign in via browser OAuth or scoped PAT when prompted) or SSH key (`ssh-keygen` + added to GitHub).
   - macOS / Linux: SSH key or Git credential helper (`gh auth login` or `git-credential-osxkeychain` / `libsecret`).
   - *Never embed GitHub tokens directly inside repository files or scripts.*

## Step 2: Clone & Dry-Run Verify

### Windows PowerShell
```powershell
git clone https://github.com/mywebsiteofficialbgs-hub/antigravity-skills-vault.git "$env:USERPROFILE\antigravity-skills-vault"
cd "$env:USERPROFILE\antigravity-skills-vault"
.\installers\restore-windows.ps1 -DryRun
```

### macOS / Linux
```bash
git clone https://github.com/mywebsiteofficialbgs-hub/antigravity-skills-vault.git "$HOME/antigravity-skills-vault"
cd "$HOME/antigravity-skills-vault"
chmod +x installers/*.sh
./installers/restore-macos-linux.sh --dry-run
```

## Step 3: Run Full Restoration

### Windows PowerShell
```powershell
.\installers\restore-windows.ps1
```

### macOS / Linux
```bash
./installers/restore-macos-linux.sh
```

### Useful Flags
- **`-Collection <Name>` / `--collection <Name>`:** Restore selectively (`All`, `Psychology`, `ContentCreation`, `Coding`, or `Other`).
- **`-UpdateExisting` / `--update-existing`:** If an installed skill differs from the vault version, the script first copies the installed folder to `~/.gemini/config/skills-backups/<timestamp>/` before replacing it. Without this flag, conflicts are safely skipped.
- **`-SkipPlugins` / `--skip-plugins`:** Skip restoring local plugins (`blender-skills`, `engineering-team`, `ponytail`).

## Step 4: Post-Restore Manual Items

1. **Restart or reload Antigravity** so it indexes newly restored skills in `~/.gemini/config/skills/`.
2. **Reinstall Antigravity Marketplace Plugins** listed in `manifests/plugins-manifest.json` (`canva`, `invideo`, `scriptivox`, `tavily`, `zapier`, `firebase`, `flutter`, `android-cli-plugin`, `chrome-devtools-plugin`, `google-antigravity-sdk`, `google-developer-knowledge`, `google_maps_platform`, `modern-web-guidance-plugin`) via the Plugins Manager and sign in to OAuth providers where needed.
3. **Optional External Runtimes:** Install `python`, `node`, `ffmpeg`, or `blender` as needed (see `manifests/dependencies.json`), and recreate a local `.venv` inside `lokkhoj-intelligence` if running its Python scripts.

# IceSuite test repository

**Install page: <https://stealthx3.github.io/icesuite-test/>**

One repository that serves alpha and test builds of every IceSuite app (today IceFin Player, IceBreaker and
IceTube), in five formats:

| Format | How users get it | Updates | Where it lives |
|---|---|---|---|
| Flatpak | `flatpak remote-add icesuite-test …` once, then `flatpak install` | `flatpak update` | `flatpak/repo/` on Pages (signed OSTree repo) |
| Debian / Ubuntu `.deb` | an APT source, once | `apt upgrade` | `apt/` on Pages (signed APT repo) |
| Android `.apk` | an F-Droid repository, once (F-Droid, Droid-ify, Neo Store) | the store app | `fdroid/repo/` on Pages (signed F-Droid index) |
| Windows `.exe` / `.msi` | download from the install page | reinstall | GitHub pre-releases on this repository, plus `windows/<app>.json` on Pages |
| Jellyfin plugin | add a plugin repository in Jellyfin once (alpha or beta) | the Jellyfin dashboard | `jellyfin/<channel>/manifest.json` on Pages, plus GitHub pre-releases on this repository |

Users only ever add a repository once per platform. A new IceSuite app shows up in the same remotes.

## Goals
- One place to test every IceSuite project (IceFin Player, IceBreaker, IceRom, and whatever comes next), with no new
  repository per app.
- Real package-manager updates on every platform that has one, so testers stay on the newest build without doing anything.
- Every repository signed: one OpenPGP key for Flatpak and APT, one keystore for F-Droid.
- Stay inside GitHub's limits: a 1 GB Pages site, 100 MB per file, and a git history that doesn't grow with every build.

## How it is laid out
- **`main` (this branch)** holds this page and the public key, `keys/icesuite-test.gpg` (Flatpak and APT).
- **`gh-pages`** is the generated site that GitHub Pages serves. Every publish replaces it with **one parentless
  commit**, so the 200+ MB of build objects are never stacked in history. Don't edit it by hand.

## Publishing
The publishing tool, the app catalog, the config, the icons and the guides live in
[icesuite-release](https://github.com/Stealthx3/icesuite-release), which publishes to this repository:
[publishing guide](https://github.com/Stealthx3/icesuite-release/blob/main/docs/PUBLISHING.md),
[adding an app](https://github.com/Stealthx3/icesuite-release/blob/main/docs/ADDING-AN-APP.md).
`tools/icesuite.py` here only refuses and says where the tool went.

## Apps
| App | What it is | Source | Formats in the catalog | Flatpak app ID |
|---|---|---|---|---|
| IceFin Player | Themeable, HTPC-first Jellyfin client | [Stealthx3/icefin-player](https://github.com/Stealthx3/icefin-player) | Flatpak, .deb | `io.github.stealthx3.icefinplayer` |
| IceBreaker | Controller-first game launcher for RomM, a desktop port of Argosy (formerly Argosy Desktop) | [Stealthx3/icebreaker-client](https://github.com/Stealthx3/icebreaker-client) | Flatpak | `io.github.stealthx3.icebreaker-client` |
| IceTube | YouTube subscriptions and search inside Jellyfin | [Stealthx3/icetube](https://github.com/Stealthx3/icetube) (private for now; releases carry a source tarball) | Jellyfin plugin | — |

The catalog in icesuite-release is the full list of apps; an app's install steps appear on the install page with its
first published build.

### Installing a test build (Flatpak)
Add the remotes once, then install any app from them:
```bash
flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
flatpak remote-add --user --if-not-exists icesuite-test https://stealthx3.github.io/icesuite-test/flatpak/icesuite-test.flatpakrepo
flatpak install --user icesuite-test io.github.stealthx3.icefinplayer//stable
flatpak install --user icesuite-test io.github.stealthx3.icebreaker-client
```
`flatpak update` keeps them current.

**Coming from Argosy Desktop?** IceBreaker replaces `io.github.stealthx3.ArgosyDesktop`. Testers of the old app are
moved to IceBreaker by `flatpak update` (an end-of-life rebase on the old Argosy Desktop remote), and IceBreaker moves
the old app's data and game library on first start. IceBreaker is an independent port of
[Argosy](https://github.com/rommapp/argosy-launcher) and is not affiliated with or endorsed by rommapp.

## History
This repository started as `icefin-flatpak-test`, a Flatpak-only remote for IceFin Player. The move to a multi-app,
multi-format repository is described in [docs/MIGRATION.md](docs/MIGRATION.md); decisions up to December 2026 are in
[docs/DECISIONS.md](docs/DECISIONS.md), later ones in icesuite-release. IceBreaker joined on 2026-11-26, the second app in the catalog.

Signing key: "Icefin Player test repository", ed25519, fingerprint `532C A3B2 8FBA 72FC 9C9F 369C 1CD5 3BAD 4D48 EB54`
(kept from the Flatpak-only days so existing installs keep trusting it).

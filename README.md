# Moonlight Purple Edition

An unofficial, community-built Android client based on [Moonlight Android](https://github.com/moonlight-stream/moonlight-android).

## Current status

This repository bootstraps a reproducible GitHub Actions build of the upstream Moonlight Android source. The initial build preserves Moonlight's streaming and input implementation and applies a distinct app identity. It is **not yet a fully redesigned purple interface or a new touchscreen-control implementation**.

## Build an APK

1. Open **Actions**.
2. Select **Build Moonlight Purple Edition**.
3. Select **Run workflow** (or push a commit).
4. When the run succeeds, open it and download the `Moonlight-Purple-Edition-debug-apk` artifact.
5. Install the APK on your Android device. It is an unofficial build and is installed alongside the official app.

The workflow builds the upstream non-root release variant with a debug signing key so the APK can be installed for testing. It is not a Play Store release.

## Upstream and license

This project is based on Moonlight Android by its original contributors:
https://github.com/moonlight-stream/moonlight-android

Moonlight Android is licensed under GNU GPL v3. See [LICENSE.txt](https://github.com/moonlight-stream/moonlight-android/blob/master/LICENSE.txt) in the upstream project. This repository must retain required notices and provide corresponding source for distributed binaries. The upstream source is fetched at build time; the workflow records the exact upstream commit in its build log.

## Planned work

- Purple visual theme and app branding
- Improved touchpad / mouse interaction
- Explicit right-click and scrolling affordances
- Customisable on-screen control layout
- Keyboard launcher and input improvements
- Device-tested builds and release notes

No feature is marked complete until implemented and tested on a real device.

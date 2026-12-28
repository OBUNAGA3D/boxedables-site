# Boxedables site

Test site for the Boxedables customizer: https://boxedables.com (also https://boxedables-site.obukusb.workers.dev). Locked with Cloudflare Access.

## How it fits together

- `src/customizer.html`: a copy of the live claude.ai page (the design build).
- `public/bridge.js`: gives the page the same features it has on claude.ai (database, accounts, character files, downloads), using Firebase.
- `public/firebase-config.js`: the Firebase project settings (public by design).
- `tools/build_welcome.py`: makes the front page (`public/index.html`) from `welcome/`.
- `tools/build.py`: makes `public/customize.html` (boxedables.com/customize) from `src/customizer.html`.
- `firestore.rules`: who can read and write what. Paste into Firebase → Firestore → Rules → Publish after each change.
- `wrangler.jsonc`: Cloudflare settings. Every push to `main` updates the test site.

## Bringing over changes from claude.ai

1. Save the latest claude.ai page as `src/customizer.html`.
2. Run `python3 tools/build.py`.
3. Commit and push.

## Admins

- **Owner:** Firebase → Firestore → Data → collection `admins` → the document whose ID is the owner's user ID → field `owner`, boolean, `true`. Only possible in the Firebase console.
- **Other admins:** the owner adds and removes them on the site, in Admin → Admins. They must have signed in once.

## Differences from the claude.ai page

- Members sign in with Google or email (Patreon login comes later).
- Characters and Admin settings live in Firebase, so they start empty here.
- Uploaded character files are stored in Firestore in pieces (Storage needs the paid plan).

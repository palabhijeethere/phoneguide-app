# PhoneGuide — How to put this on someone's phone

## What's in this folder

| File | Purpose |
|------|---------|
| `index.html` | The app itself |
| `manifest.json` | Tells the phone it's an app |
| `sw.js` | Lets it work without internet |
| `icon-192.png` / `icon-512.png` | The app icon |

---

## Step 1 — Put the files online (free, takes 5 minutes)

1. Go to **[netlify.com](https://netlify.com)** on your computer
2. Click "Sign up" — use your email, it's free
3. Once logged in, you'll see a big area that says "drag and drop your site folder here"
4. Drag the whole **phoneguide** folder into that box
5. Netlify gives you a link like: `https://amazing-name-123.netlify.app`
6. You can rename it to something nicer like: `https://phoneguide-mary.netlify.app`

---

## Step 2 — Install it on their phone

### On an iPhone:
1. Open **Safari** (must be Safari, not Chrome)
2. Go to your Netlify link
3. Tap the Share button (the box with an arrow pointing up)
4. Scroll down and tap **"Add to Home Screen"**
5. Tap **"Add"**
6. Done! A PhoneGuide icon appears on their home screen

### On an Android phone:
1. Open **Chrome**
2. Go to your Netlify link
3. Tap the three dots menu (top right)
4. Tap **"Add to Home screen"**
5. Tap **"Add"**
6. Done! A PhoneGuide icon appears on their home screen

---

## What the app does

- Shows a friendly phone-like screen they can tap around
- If they're stuck for 12 seconds, it gently asks if they need help
- If they tap the same thing 3 times, it offers suggestions
- The red 🆘 button always brings up help
- When they pick a help option, an AI gives a simple, friendly answer

---

## Need to update the people in Messages/Calls?

Open `index.html` in Notepad (Windows) or TextEdit (Mac) and search for
`"Mary (daughter)"` — you can change the names to real family members.
Then drag the folder to Netlify again to update it.

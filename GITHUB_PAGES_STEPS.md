# Turn the Physics Lab HTML into a GitHub website

Your file is about **48 MB**. GitHub allows it (limit 100 MB). The first upload will be slow. Use Wi‑Fi.

**Free GitHub Pages = the repo is public.** Anyone with the link can open the site. Your **in-page password** still hides the lab UI, but a determined person can download the HTML. Do not put secrets (Groq key) in the file; keep keys only in the browser after you paste them.

---

## A. One-time: GitHub account

1. Open https://github.com/signup  
2. Create an account. Confirm the email.

---

## B. Create an empty repository

1. Log in → click the **+** (top right) → **New repository**  
2. Repository name: `physics-lab` (any name is fine)  
3. Public  
4. **Do not** tick “Add a README”  
5. Click **Create repository**

---

## C. Put the lab on GitHub (easiest: website upload)

The file on your computer must be named **`index.html`**.

1. On your PC, copy  
   `CSIR_GATE_Tracker_Physics_Lab.html`  
   and rename the **copy** to  
   `index.html`  
2. On the empty repo page, click **uploading an existing file**  
   (or **Add file → Upload files**)  
3. Drag `index.html` onto the page  
4. Wait until GitHub finishes (can take several minutes at 48 MB)  
5. Commit message: `lab site`  
6. Click **Commit changes**

If the browser upload fails or times out, use GitHub Desktop (section E).

---

## D. Turn on the website

1. Repo page → **Settings** (top tab)  
2. Left sidebar → **Pages**  
3. **Build and deployment → Source** → **Deploy from a branch**  
4. Branch: **main** (or **master**)  
5. Folder: **/ (root)**  
6. **Save**  
7. Wait 1–2 minutes. Refresh this Pages settings page.  
8. You will see:

   `Your site is live at https://YOURUSERNAME.github.io/physics-lab/`

   If the repo is named `YOURUSERNAME.github.io`, the URL is just  
   `https://YOURUSERNAME.github.io/`

9. Open that URL in Edge or Chrome.

First load is heavy (~48 MB). After that the browser caches a lot.

---

## E. If browser upload fails — GitHub Desktop

1. Install https://desktop.github.com  
2. File → Clone repository → clone `physics-lab` to a folder  
3. Copy your renamed `index.html` into that folder  
4. GitHub Desktop shows 1 changed file → **Commit to main** → **Push origin**  
5. Then do section D (Pages) if you have not already

---

## F. Check it

- Phone and PC: same URL  
- Edge: lock icon → Microphone → Allow (this **sticks** on https)  
- ✦ AI: paste Groq key again on **each new browser** (keys are not in the file)

---

## G. Next (apps)

After the URL works:

- Phone: browser menu → **Add to Home screen** (quick icon)  
- Real APK + widget: open the `PhysicsLabApp` folder in Android Studio and set  

  `LAB_URL = "https://YOURUSERNAME.github.io/physics-lab/";`

---

## Common errors

| What you see | Fix |
|---|---|
| 404 on the site | File is not named `index.html`, or Pages branch is wrong |
| Upload error / “file too large” | Use GitHub Desktop, not the browser |
| Site is old after you replace the file | Hard refresh `Ctrl+F5`; Pages can take 1–2 minutes |
| “Pages is disabled for private repos” | Repo must be **Public** on a free account |
| Mic still asks every time | You opened a download/`file://` copy, not the `https://…github.io` URL |

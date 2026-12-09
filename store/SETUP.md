# Build the store on Payhip (phone steps)

Store name: **Scattered to Sorted** (change it everywhere below if you pick another name).
Preview of the design: https://claude.ai/artifact/5PgoAVUGKuW2hswaqHCvVj

Do the steps in order. Each one is a few taps.

---

## Step 1. Remove the old product
Nobody bought it, so deleting is safe.
1. Payhip dashboard → **Products** → tap **Faceless OS**.
2. Tap **Delete** (or **Archive** if you might sell it in a different store one day) → confirm.

## Step 2. Rename the store
1. **Settings** → **Account / Store settings**.
2. Store name: `Scattered to Sorted`
3. Store URL / subdomain: `scatteredtosorted` (if taken: `scatteredtosortedshop`)
4. Profile picture: the logo (image 1 below). Save.

## Step 3. Remove the old design
1. **Store Builder** → menu ☰ → **Change Store Style** → **Advanced**.
2. **Store Pages Custom CSS**: select all the old text in the box and delete it.
3. Tap **Discard draft store changes** only if you want to drop unsaved old edits.
4. Delete the old purple announcement bar and the old Faceless OS sections from the home page (tap each section → trash icon).

## Step 4. Theme colors and font (Change Store Style)
Set these in the style settings (names can differ slightly):
| Setting | Value |
|---|---|
| Background | `#FFFFFF` |
| Text / headings | `#241F2B` |
| Buttons | `#2F6B4F`, button text `#FFFFFF` |
| Links / accent | `#2F6B4F` |
| Font | Lexend if listed (the CSS adds it anyway) |

## Step 5. Paste the code
1. Same **Advanced** page → **Store Pages Custom CSS**.
2. Paste everything from `store/payhip-custom.css`.
3. **Save** → **Publish**.

## Step 6. Home page sections, top to bottom
Tap **+ Add** for each one. Copy the text exactly.

**1. Announcement bar** (background `#2F6B4F`, text white)
> New: our first ADHD-friendly printable is live. Instant download.
(Until the first product exists: "Opening soon: ADHD-friendly printables for busy brains.")

**2. Hero / Image with text** (image 2 below)
- Heading: `Planners that don't overwhelm your brain.`
- Text: `ADHD-friendly printables with one page a day, big boxes and calm colors. Download, print, and start in two minutes.`
- Button: `Shop the planners` → links to the product list.

**3. Text section** (one line, the trust strip)
> Instant download  ·  Print at home or use on iPad  ·  One page a day, nothing extra

**4. Products / Collection**
- Title: `Shop`
- Subtitle: `Each printable is designed to be used, not admired and abandoned.`

**5. Text section, 3 columns if offered (background `#F7F4EC`)**
- Heading: `Made for brains with 47 tabs open`
- **One page, not 205.** Big planners get abandoned by February. Ours fit on one page, so starting is easy.
- **Calm colors, big boxes.** Soft colors and room to write by hand. Nothing tiny, nothing busy.
- **Start in two minutes.** No setup and no rules to learn. Print a page, write three things, done.

**6. Newsletter / Email signup (background `#2F6B4F`)**
- Heading: `Get the free brain dump page`
- Text: `Empty your head onto one page, then pick just three things. Sent to your inbox.`
- Button: `Send it to me`
(We'll make this free page with the first product. It grows your email list, and email is the cheapest way to sell product #2.)

**7. Image with text** (image 3 below)
- Heading: `Why we make these`
- Text: two or three honest sentences on why you started. Then: `Every page is tested on one question: would a tired brain actually use this today?`

**8. Text section: Questions**
- **How do I get my printable?** Right after paying you get a download link on screen and by email.
- **Can I use it on an iPad?** Yes. Open the PDF in GoodNotes or Notability, or print it at home on US Letter or A4.
- **Is this a medical tool?** No. These are planning pages designed to be simple and calm. They don't diagnose or treat anything.
- **What if it isn't right for me?** Your refund policy (tell me what you want and I'll write it).

## Step 7. SEO (Google finds the store)
1. **Products** → the **All Products** collection → **SEO**:
   - SEO title: `ADHD Planner Printables for Adults | Scattered to Sorted`
   - SEO description: `ADHD-friendly printable planners and trackers for adults: one page a day, big boxes, calm colors. Instant PDF download, print at home or use in GoodNotes.`
2. **Settings → About**: `Printable planners and trackers for busy, scattered brains. ADHD-friendly, one page a day, instant download.`
3. Every image you upload: add **alt text** (product cog icon → Advanced Options) that describes it with the keyword, e.g. `ADHD daily planner printable page with three tasks and a brain dump box`.

---

## Images to generate
Style for ALL images: soft, calm, flat illustration or clean photo, colors only from: sage green `#DCE8DE`, moss green `#2F6B4F`, marigold `#F4B63F`, soft lavender `#C9B8F0`, white, charcoal `#241F2B`. No clutter, lots of empty space.

**1. Logo** (square 1000×1000, plain white background)
> Minimal flat logo icon: a tilted marigold sticky note behind a moss green rounded square with a white checkmark, simple geometric shapes, plain white background, no text.

**2. Hero image** (landscape 1600×1000)
> Flat-lay photo from above: a single printed planner page on a light wood desk, the page shows the word "Today" and three checkbox tasks, one ticked in green. Around it, a few colorful sticky notes in marigold and lavender, a green pen, a cup of tea. Soft morning daylight, calm, lots of empty space, sage green and white tones.

**3. About image** (square 1000×1000)
> Calm cozy desk scene from above: a printed planner page, sticky notes neatly lined up, a plant, a laptop corner, soft daylight, sage green, white and marigold colors, minimal and tidy.

**4. Favicon** (512×512): same as the logo, icon only.

Product images (cover and pins) come with the first product.

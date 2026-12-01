# Kiyaan Gaming Website: Product Requirements Document (PRD)

**Version:** 1.0 (draft)
**Date:** 15 November 2026
**Owner:** Kiyaan Gaming studio team
**Status:** Planning. Copy draft exists; design and build not started.
**Save location:** `C:\Users\DARSHAN\Documents\BitbyBit\Kiyaan Gaming\PRD.md`

---

## 1. Overview

Kiyaan Gaming is a new, founder-led, slot-only studio. It offers production-ready slot art, Spine 2D animation, FX and dev-ready handoff to global iGaming studios, with a planned path to co-development and original slot IP.

The current website (kiyaangaming.com) is a basic placeholder built on a 2019-era template. It shows no games, no process and no proof of work. This document defines the requirements for a new website that replaces it.

## 2. Problem Statement

A studio decision-maker or investor visiting kiyaangaming.com today cannot judge Kiyaan's capability. They see generic service bullets, a vague tagline and no work, so they leave within seconds. Kiyaan has real assets (full slot concepts and an animated game) that the website does not show.

**The new site must, within about 10 seconds, make Kiyaan look like a credible specialist slot studio. Within about 2 minutes, it must let the visitor see real work, understand the process and send an enquiry.**

## 3. Goals, Non-Goals and Success Measures

### Goals
1. Establish credibility as a premium, specialist slot studio.
2. Show real work: animation, art, concepts and playable demos.
3. Generate enquiries from studios (services and game licensing) and investors (partnership).
4. Stay simple: easy on the eye, easy to navigate, low visual noise.
5. Give the owners full control of domain, hosting, deployment and content.

### Non-goals (version 1)
- No player-facing gambling features, accounts, logins or real-money play.
- No blog, news feed, community, live stats or leaderboards.
- No multi-language support.
- No e-commerce or payments.
- No public founder names, photos or employer names (see section 8).

### Success measures (tracked after launch)
- Visitors reach the Work section and open at least one game page.
- Number of enquiries per month (form submissions and "Enquire about this game" clicks).
- Studio deck requests per month.
- Demo play starts per visit.
- Page speed and mobile usability pass the targets in section 9.

## 4. Audiences

| Audience | What they want | What the site must give them |
|---|---|---|
| **Studio decision-maker** (art director, producer, head of games at an iGaming studio) | Reliable art/animation capacity; sample quality; a clear process | Showcase, playable demo, process, easy contact |
| **Game acquirer / licensee** | Ready-made slot concepts | Concept pages with an enquiry button per game |
| **Investor / partner** | Credible team approach, assets and a growth path | Direction (phased roadmap), asset inventory, a request-deck route |

Visitors will often arrive on a phone from a message or email link, so mobile experience matters as much as desktop.

## 5. Positioning and Messaging Principles

- **Positioning:** a founder-led specialist production partner for global iGaming studios, with original slot IP in development.
- **Slots only.** Every section speaks to slots.
- **Show, don't tell.** The work leads; copy supports it.
- **Honest claims only.** No "best in the world", no unproven savings figures, no unverifiable awards. Use the working phrase "Production-Ready International-Quality Slot Art and Animation" where a tagline is needed.
- **Anonymous leadership.** Leadership is described by expertise, not identity (see section 8).
- **Tone:** confident, calm, plain English. No hype.

## 6. Reference Review and Design Direction

Five industry sites were reviewed (NetEnt, Croco Gaming, Play'n GO, Pragmatic Play, Playson).

| Take | From |
|---|---|
| One flagship game in the hero with a clear "Play demo" button; a short "coming soon" row | Play'n GO |
| A short "who we are" paragraph with four crisp facts; a clean game carousel | Pragmatic Play |
| An upcoming-games roadmap; behind-the-scenes content | NetEnt |
| A clear "For Operators" style call to action | Croco Gaming |
| Plain contact details; wording about custom games built for a partner's brand | Playson |

**Deliberately excluded:** live win feeds, leaderboards, streamer sections, community chat, multi-language menus, age gates, large mega-menus, news feeds.

### Visual theme (temporary: "Midnight Gold")
The final logo and brand colours are not yet chosen. The site is designed with a temporary theme that can be swapped easily:
- Near-black ink background, warm off-white text, one gold accent used sparingly (buttons, small highlights).
- Two fonts maximum: a clean modern sans for headlines and a very readable sans for body text.
- Slow fades and gentle hover glows only; no flashing or aggressive motion.
- Large game artwork does the colour work.
- A simple text wordmark as logo placeholder.
- All colours, fonts and the logo live in one central place in the code so the final brand can replace them in minutes.

## 7. Information Architecture

**Menu (4 items plus one button):** Work · Services · Studio · Contact, and a gold **Start a conversation** button.

### 7.1 Home
1. **Hero:** looping silent 6 to 10 second clip from the flagship animated game; one headline; buttons **Play demo** and **Start a conversation**.
2. **Trust strip:** four short, confirmed facts (placeholders until verified).
3. **Selected work:** 3 or 4 large game cards, each with **Enquire about this game**.
4. **What we do:** four cards: Slot Art, Spine 2D Animation, FX and Polish, Dev-Ready Handoff.
5. **How we work:** four steps: Brief, Concept and Art, Animation and FX, Handoff.
6. **Closing banner:** "Let us talk about your next slot", with the contact button.

### 7.2 Work
- Grid of all games and concepts.
- **Game page** (one per game): hero art, one-paragraph story (the idea, the art, the animation), playable demo (where available), key art gallery, **Enquire about this game** button that opens the contact form with the game name pre-filled.

### 7.3 Services
- Expanded detail for the four capabilities, with example visuals and a short list of what is delivered for each.

### 7.4 Studio
- About Kiyaan and its slot-only focus.
- Generic leadership statement (no names or photos).
- Process in more depth.
- **Direction:** the three phases (production partner, co-development, original slot IP).
- **Request our studio deck** button (opens a short form; the deck is shared privately).

### 7.5 Contact
- Short form, studio email and location line. A thank-you confirmation after sending.

### 7.6 Footer (all pages)
Links to Work, Services, Studio, Contact, Privacy Policy. Notice: "Kiyaan Gaming creates art and animation for slot games and does not operate gambling services." Copyright line.

## 8. Anonymity and Leadership Presentation

- The founders are not the public face while they remain employed elsewhere.
- Public leadership copy stays generic, for example: "Led by senior slot-production specialists across art direction, animation and FX. Every project is overseen by experienced leadership." Use only if true once work starts.
- No names, photos, employers, past game titles or very specific career details anywhere on the site, since specifics could identify individuals.
- The contact point is the generic "Kiyaan Gaming Studio Team".
- The owners should be prepared to give honest ownership information privately to serious counterparties under NDA.

## 9. Functional Requirements

| ID | Requirement |
|---|---|
| FR-1 | Responsive layout that works on phone, tablet and desktop; designed mobile-first. |
| FR-2 | Sticky top menu with the four items and the **Start a conversation** button; collapses cleanly on mobile. |
| FR-3 | Hero shows a silent, looping, lightweight clip; shows a still image fallback if video cannot play or the visitor prefers reduced motion. |
| FR-4 | **Play demo** loads the HTML5 game only when clicked (no auto-load), inside the site (no third-party hosting address visible). Demos are free-play only, clearly labeled "Free demo, no real money, no wagering", and described as "concept prototype" where maths or features are placeholders. |
| FR-5 | **Enquire about this game** opens the contact form with the game name pre-filled. |
| FR-6 | Contact form fields: name, company, work email, interest (Art and animation / A Kiyaan game / Partnership or investment / Other), game of interest (pre-filled when relevant), message. Validation, spam protection, and a confirmation message. |
| FR-7 | Submissions are delivered to the studio email and stored so none are lost (method to be decided; see open questions). |
| FR-8 | **Request our studio deck** form. The deck itself is not publicly downloadable. |
| FR-9 | Game pages are individually linkable (for example `/work/game-name`) and have their own page titles and preview images for link sharing. |
| FR-10 | Privacy Policy page; contact forms state how data is used. Cookie banner only if non-essential cookies or analytics requiring consent are used. |
| FR-11 | Basic search and sharing setup: page titles, descriptions, social preview image, sitemap, and a custom "page not found" page. |
| FR-12 | Privacy-friendly analytics to measure the success measures in section 3. |
| FR-13 | Public demos use reduced-resolution assets and a subtle Kiyaan watermark. Premium concepts may be placed behind an unlisted or password-protected link for private sharing. |

## 10. Non-Functional Requirements

- **Speed:** main content visible in under about 2.5 seconds on a normal mobile connection; videos compressed; images in modern formats; games loaded only on request.
- **Accessibility:** readable contrast, keyboard navigation, text alternatives for images, respect for reduced-motion settings (aim for WCAG 2.1 AA).
- **Browsers:** current Chrome, Safari, Edge, Firefox; iOS Safari and Android Chrome.
- **Security:** HTTPS everywhere; no secrets or passwords in the website code; spam protection on forms; accounts protected with two-step login.
- **Maintainability:** all content (text, game list, images) kept in simple data files so updating a game does not require redesigning pages.
- **Clean addresses:** the public site and all games must appear only under `kiyaangaming.com`, with no hosting-provider names visible in any URL.

## 11. Content Requirements

Copy draft exists as a separate Claude document ("Kiyaan Gaming: Website Copy v1") with 8 sections; it must be trimmed to match the four-page structure above.

**Inputs still needed from the owners:**
- Flagship game name; short clip (6 to 10 seconds, silent) and 5 to 8 stills.
- Names and one-line descriptions for each concept; 3 to 5 key art images per concept.
- Which games or concepts are playable, and the size of each prototype.
- Four confirmed trust facts for the trust strip.
- Studio email address and a location line (city and country).
- Final logo and brand colours (later; the site starts on the temporary theme).
- A decision on which pieces are public and which stay private.

## 12. Technical Approach

| Area | Decision |
|---|---|
| Design tool | Google Stitch to generate and iterate the homepage and page designs from this PRD and the copy. |
| Build | Antigravity IDE with Gemini, building a lightweight static website (plain HTML, CSS and JavaScript or a simple framework) from the approved designs. |
| Source control | GitHub repository for the project. |
| Hosting | **Cloudflare Pages** (free plan, commercial use allowed, unlimited bandwidth) is the recommended host. Note: Vercel's free Hobby plan is restricted to non-commercial use, so a Vercel Pro plan (about $20 per month) would be needed if Vercel is chosen. Bluehost is a possible alternative for traditional hosting. |
| Games | Each HTML5 prototype stored in its own folder under the same project (for example `/play/game-name`), embedded or opened full-screen on its game page. |
| Domain | `kiyaangaming.com`, connected to the new host. |
| Email | `info@kiyaangaming.com` must keep working throughout; see section 13. |
| Forms | A form-handling method suitable for a static site (to be decided). |
| Backend services | Railway and Render are not required for this site. |

## 13. Domain, Hosting and Migration Plan

**Current situation (from public lookup, 15 Nov 2026):**
- Registrar: Namecheap. Nameservers: `dns1.namecheaphosting.com` and `dns2.namecheaphosting.com`, so the old site and email most likely run on Namecheap shared hosting (webmail is on the same domain).
- Domain created 23 Jan 2019; **expires 23 Jan 2027**.
- The registrant details are private. It is not yet known who holds the Namecheap login.

**Steps:**
1. Identify who holds the Namecheap account and its login email; recover or hand over access.
2. Confirm the registrant and contact details belong to the studio or its owners; turn on two-step login.
3. **Renew the domain well before 23 Jan 2027** (multiple years) and turn on auto-renew. After expiry there is only about a 30-day grace period at the normal price, then a costly redemption period, then release to the public.
4. Check the hosting plan, its expiry and who controls it.
5. Back up the old site's files, screenshot every DNS record (especially email records), and save anything important from the `info@` mailbox.
6. Build and test the new site on a temporary preview address that only the team uses.
7. Launch day: change only the **website** records to point at the new host. Leave **email records untouched** so `info@` keeps working. Moving DNS to Cloudflare requires copying every existing record first.
8. Keep the old hosting for about 30 days as a fallback. **Do not cancel old hosting until email has been moved elsewhere.**

## 14. Legal, Compliance and Risk

| Risk | Mitigation |
|---|---|
| Employment terms (moonlighting, conflict of interest, IP ownership for work made while employed) | Founders to review their employment contracts and take legal advice before launch. Public identity kept anonymous. |
| Showing work that is not clearly owned | Show only work made exclusively for Kiyaan's own portfolio. |
| Domain expires or is lost | Renew now for multiple years; confirm ownership and logins; auto-renew on. |
| Email breaks during migration | Never touch email records; do not cancel old hosting until email is moved. |
| Public demos copied | Lower-resolution assets, watermark, private links for best concepts. |
| Looking like a gambling site | Free-demo labels; clear footer notice; no real-money features. |
| Unproven marketing claims | Honest-claims rule in section 5. |
| Personal data from forms | Privacy Policy; minimal data collected; secure delivery. |

I am not a lawyer. The legal items above are flags for professional advice, not legal advice.

## 15. Phases and Milestones

| Phase | Outcome |
|---|---|
| **0. Secure the basics** | Namecheap access confirmed, domain renewed, backups taken (do before January 2027). |
| **1. Content ready** | Copy trimmed to four pages; game names, clips, stills and trust facts collected. |
| **2. Design** | Homepage and key pages designed in Google Stitch and approved. |
| **3. Build** | Site built in Antigravity; game demos integrated; forms working. |
| **4. Test** | Mobile and desktop review, speed check, accessibility check, form test, feedback from the partner and two or three industry contacts. |
| **5. Launch** | Domain switched to the new site on a planned day; old hosting kept as a fallback. |
| **6. After launch** | Replace temporary theme with the final logo and brand; add more games; review enquiry numbers. |

## 16. Open Questions

1. Who holds the Namecheap login today, and what is the account email?
2. Does the old hosting plan exist, and when does it expire?
3. How many playable prototypes exist or are planned, and how large is each?
4. Which form-handling method for the static site: a free form service or a small serverless function?
5. Will `info@kiyaangaming.com` stay on the current email service or move?
6. What are the four confirmed trust facts?
7. Which concepts are public, and which are private or password-protected?
8. When will the final logo and brand colours be chosen?

## 17. Future (after version 1)

- Behind-the-scenes content on the art and animation process (without identifying individuals).
- Upcoming-games roadmap section.
- More playable demos in a dedicated "playroom".
- Case studies for client work, once permitted.
- Named leadership when the founders are free to be public.

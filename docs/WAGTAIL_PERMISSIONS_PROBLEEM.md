# Wagtail Multi-Tenant Permissions Probleem

**Het probleem:** Wagtail's multi-tenant via Django Sites heeft geen ingebouwde per-site permissions. Je kunt geen rechten per site toekennen en echt op één site focussen.

---

## Het Probleem

**Huidige situatie:**
- ✅ Meerdere sites in één Wagtail installatie
- ❌ Geen per-site permissions
- ❌ Gebruikers zien alle sites (of niets)
- ❌ Geen echte isolatie tussen sites
- ❌ "Alles gaat dezelfde kant op"

**Waarom dit een probleem is:**
- Je kunt niet zeggen: "Maurice mag alleen Site A bewerken"
- Je kunt niet zeggen: "Klant X mag alleen hun eigen site zien"
- Admin interface toont alle sites door elkaar
- Geen echte focus op één site mogelijk

---

## Opties

### Optie 1: Aparte Wagtail Installaties ⭐ **Aanbevolen**

**Wat:** Elke site krijgt eigen Wagtail installatie (eigen container/database).

**Voordelen:**
- ✅ Volledige isolatie (echte multi-tenant)
- ✅ Per-site permissions (standaard Wagtail)
- ✅ Focus op één site (geen afleiding)
- ✅ Eenvoudig te begrijpen
- ✅ Geen custom code nodig

**Nadelen:**
- ⚠️ Meerdere containers (hogere hosting kosten)
- ⚠️ Meerdere databases (of database per site)
- ⚠️ Updates moeten op meerdere plekken

**Implementatie:**
```
site-1/
├── wagtail/ (eigen installatie)
├── docker-compose.yml
└── .env

site-2/
├── wagtail/ (eigen installatie)
├── docker-compose.yml
└── .env
```

**Kosten:**
- Per site: ~€10-20/maand (container)
- **Totaal: €10-20/maand per site**

---

### Optie 2: Custom Permission Systeem

**Wat:** Custom Django/Wagtail code om per-site permissions te implementeren.

**Voordelen:**
- ✅ Eén installatie (lagere hosting kosten)
- ✅ Volledige controle

**Nadelen:**
- ❌ Complex (veel custom code)
- ❌ Onderhoud nodig
- ❌ Risico op bugs
- ❌ Niet "geen poespas"

**Implementatie:**
- Custom User model met site permissions
- Custom admin filtering
- Custom permission checks
- Veel werk...

---

### Optie 3: Wagtail Groups + Custom Filtering

**Wat:** Wagtail Groups gebruiken met custom admin filtering.

**Voordelen:**
- ✅ Gebruikt bestaande Wagtail features
- ✅ Minder custom code dan Optie 2

**Nadelen:**
- ⚠️ Nog steeds complex
- ⚠️ Niet perfect geïsoleerd
- ⚠️ Admin interface blijft verwarrend

**Implementatie:**
- Custom admin views
- Custom queryset filtering
- Custom permission checks

---

### Optie 4: Overstappen naar Payload/Directus

**Wat:** Overstappen naar een CMS met echte multi-tenant permissions.

**Voordelen:**
- ✅ Ingebouwde per-tenant permissions
- ✅ Betere multi-tenant support

**Nadelen:**
- ❌ Veel werk (alles opnieuw bouwen)
- ❌ Verlies van huidige implementatie
- ❌ Learning curve

---

## Aanbeveling: Optie 1 (Aparte Installaties) ⭐

**Waarom:**
1. **"Geen poespas maar wel resultaat"** - Simpelste oplossing
2. **Echte isolatie** - Elke site is echt apart
3. **Geen custom code** - Gebruikt standaard Wagtail
4. **Focus** - Je kunt echt op één site focussen
5. **Veiliger** - Volledige isolatie = veiliger

**Voor Tier 2 sites:**
- Elke Tier 2 site krijgt eigen Wagtail installatie
- Eigen container, eigen database
- Volledige controle per site
- Geen afleiding van andere sites

**Kosten:**
- Per site: ~€10-20/maand
- Acceptabel voor Tier 2 (professioneel CMS)

**Workflow:**
```
1. Nieuwe Tier 2 klant
2. Maak nieuwe Wagtail installatie (copy van template)
3. Setup site, database, container
4. Klant krijgt eigen Wagtail admin
5. Volledige focus op hun site
```

---

## Alternatief: Hybrid Aanpak

**Tier 1:** Statisch + Markdown (geen CMS nodig)
**Tier 2:** Aparte Wagtail installaties (één per site)
**Tier 3:** Aparte Wagtail + custom features (één per site)

**Voordelen:**
- Tier 1: Gratis (geen container)
- Tier 2: €10-20/maand per site (eigen container)
- Tier 3: €20-50/maand per site (eigen container + features)

**Resultaat:**
- Echte isolatie per site
- Geen permission problemen
- Focus per site
- "Geen poespas" - simpel en duidelijk

---

## Conclusie

**Wagtail's multi-tenant via Django Sites is niet geschikt voor echte per-site permissions.**

**Aanbeveling:**
- **Tier 1:** Statisch (geen CMS)
- **Tier 2:** Aparte Wagtail installaties (één per site)
- **Tier 3:** Aparte Wagtail + custom (één per site)

Dit geeft:
- ✅ Echte isolatie
- ✅ Per-site focus
- ✅ Geen permission problemen
- ✅ Simpel te begrijpen
- ✅ "Geen poespas maar wel resultaat"


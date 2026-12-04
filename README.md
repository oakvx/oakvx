<div align="center">

<a href="https://oakvx.github.io/" title="oakvx.github.io"><img src="./assets/nero/hero.svg" width="100%" alt="oakvx. — Gabriele Lucia. Faccio siti, software e grafica. Di solito funzionano al primo colpo. Di solito." /></a>

<sub><a href="https://oakvx.github.io/"><b>INGRESSO</b></a> &nbsp;·&nbsp; <a href="https://oakvx.github.io/chi-sono/"><b>CHI SONO</b></a> &nbsp;·&nbsp; <a href="https://oakvx.github.io/fuori-orario/"><b>FUORI ORARIO</b></a> &nbsp;·&nbsp; <a href="mailto:gabrielelucia07@gmail.com"><b>EMAIL</b></a> &nbsp;·&nbsp; <a href="#en"><b>EN</b></a></sub>

</div>

<br/>

> Ho iniziato per curiosità e sono rimasto per i problemi. Mi piace capire **cosa non funziona**, sistemarlo e far finta che fosse facile. Codice e grafica, per me, sono lo stesso lavoro visto da due lati.
>
> <sub>— oakvx, Sassuolo</sub>

<img src="./assets/nero/h-ora.svg" width="100%" alt="(i) Adesso" />

- **Costruisco** [YAG](https://github.com/oakvx/yag) — un gateway AI in C17. Un indirizzo solo, tanti modelli dietro. `v0.1.0-rc.2`
- **Costruisco** [Piko](https://github.com/oakvx/piko) — un agente locale che aspetta il tuo sì prima di toccare qualcosa. `alpha`
- **Sviluppo** [synk](https://github.com/oakvx/synkris) — prenotazioni da WhatsApp a Google Calendar, senza doppioni. `1.2.0-rc.6`
- **Disegno** [Brat Animator](https://github.com/oakvx/bratAnimator) — lyric video nel browser, MP4 identico all'anteprima.
- **Smonto** [middleManPS4](https://github.com/oakvx/middleManPS4) — cosa fa davvero una PS4. Ogni risultato con la sua prova.
- **Studio** Ingegneria Informatica a UNIMORE.

<sub>Ultimi push · aggiornato in automatico da Actions</sub>

<!-- RECENT:START -->
- [`oakvx.github.io`](https://github.com/oakvx/oakvx.github.io) · updated 2026-12-04
- [`yag`](https://github.com/oakvx/yag) · updated 2026-12-01
- [`synkris`](https://github.com/oakvx/synkris) · updated 2026-11-30
- [`chi-non-ricambia`](https://github.com/oakvx/chi-non-ricambia) · updated 2026-11-29
- [`bratAnimator`](https://github.com/oakvx/bratAnimator) · updated 2026-11-29
<!-- RECENT:END -->

<img src="./assets/nero/h-lavori.svg" width="100%" alt="(ii) Cinque progetti. Ne avrei altri, ma questi reggono." />

### `01` &nbsp; YAG · Yet Another Gateway
<sub>INFRASTRUTTURA AI · C17 · CMake · libcurl · React · TypeScript</sub>

Un gateway AI in **C17**: accesso autenticato a più backend di inferenza, adattatori compatibili OpenAI e Anthropic, routing e limiti per modello. Console React/TypeScript e client desktop opzionale.

<a href="https://github.com/oakvx/yag"><img src="./assets/nero/yag-flow.svg" width="100%" alt="Flusso di una richiesta YAG: chiave LAN, auth, adattatore OpenAI/Anthropic, routing per modello, backend." /></a>

<a href="https://github.com/oakvx/yag"><b>Repository →</b></a> &nbsp;·&nbsp; <a href="https://github.com/oakvx/yag/blob/main/docs/architecture/STATUS.md">Architettura e stato</a>

> [!WARNING]
> Sperimentale: compatibilità con modelli reali e sicurezza in produzione ancora in qualifica. Non esporlo a reti non fidate.

### `02` &nbsp; Piko
<sub>INFRASTRUTTURA AI · Python · FastAPI · SQLite · Ollama · Tauri</sub>

Guarda l'app che hai davanti, scrive un piano con un modello Ollama locale e **clicca solo dopo la tua approvazione**. Niente cloud, niente stream dello schermo in background.

<a href="https://github.com/oakvx/piko"><img src="./assets/nero/piko.svg" width="100%" alt="Piano di Piko in attesa di approvazione: apri Blocco note, scrivi il testo, salva come appunti.txt. Approva / Rifiuta." /></a>

<a href="https://github.com/oakvx/piko"><b>Repository →</b></a> &nbsp;·&nbsp; <a href="https://github.com/oakvx/piko/releases">Ultima preview</a> &nbsp;<sub>· alpha, Windows x64, non per compiti sensibili</sub>

### `03` &nbsp; synk
<sub>BACKEND · Node.js · PHP · PostgreSQL 16 · Docker · Google Calendar</sub>

Le persone scrivono su WhatsApp come gli pare. synk capisce cosa vogliono e lo mette in calendario. Un vincolo di esclusione GiST rende impossibile la doppia prenotazione; gli effetti su Google Calendar passano da un outbox transazionale con lease e fencing token, più una saga di compensazione.

```mermaid
flowchart LR
    A[WhatsApp] --> B[Bot Node.js]
    B --> C[(PostgreSQL 16)]
    C -- "GiST: niente doppioni" --> C
    C --> D[Outbox transazionale]
    D -- "lease + fencing token" --> E[Google Calendar]
    E -- errore --> F[Saga di compensazione]
    F --> C
```

<a href="https://github.com/oakvx/synkris"><b>Repository →</b></a> &nbsp;·&nbsp; <a href="https://oakvx.github.io/projects/synk/">Caso studio</a> &nbsp;<sub>· release candidate di collaudo, non per dati reali</sub>

### `04` &nbsp; middleManPS4
<sub>REVERSE ENGINEERING · C · Python · ELF · Orbis OS · Ghidra</sub>

Payload in C e strumenti Python (solo stdlib) per capire come si carica un payload, cosa c'è nei binari e cosa passa in rete. Diagnostica in sola lettura e analisi offline, testato su una console.

<a href="https://github.com/oakvx/middleManPS4"><img src="./assets/nero/terminal.svg" width="100%" alt="readelf su un payload PS4: ELF64, FreeBSD, x86-64. Evidence or it didn't happen." /></a>

<a href="https://github.com/oakvx/middleManPS4"><b>Codice, prove e roadmap →</b></a>

### `05` &nbsp; Brat Animator
<sub>DESIGN E INTERFACCE · JavaScript · Canvas 2D · WebCodecs · IndexedDB · 7.css</sub>

Testi sincronizzati che diventano lyric video, tutto nel browser, dentro un desktop in stile Windows 7. Un compositor Canvas 2D guidato dai timestamp tiene allineati anteprima ed export.

<a href="https://oakvx.github.io/bratAnimator/"><img src="./assets/brat-animator.png" width="100%" alt="Brat Animator" /></a>

<a href="https://oakvx.github.io/bratAnimator/"><b>Provalo →</b></a> &nbsp;·&nbsp; <a href="https://github.com/oakvx/bratAnimator">Codice</a> &nbsp;·&nbsp; <a href="https://oakvx.github.io/projects/brat-animator/">Caso studio</a>

<details>
<summary><b>Anche:</b> Beautify, Spinotto Felice, Top Gun, sito Synkris, portfolio</summary>

<br/>

| | |
| :-- | :-- |
| [**Beautify**](https://oakvx.github.io/projects/beautify/) | Progetto di maturità: CRM multi-salone in PHP/MySQL. |
| [**Spinotto Felice**](https://oakvx.github.io/autoOfficina/) | Demo di sito per piccole attività (fittizia). Contenuti e immagini AI di [Alberto Pecchini](https://www.albertopecchini.it). |
| [**Top Gun Fly School**](https://oakvx.github.io/topGun/) | Landing page in un solo file (demo non ufficiale). |
| [**Sito Synkris**](https://oakvxish.github.io/synkris.github.io/) | Sito statico del progetto, con scenari illustrativi. |
| [**Portfolio**](https://github.com/oakvx/oakvx.github.io) | HTML/CSS/JS senza build, sistema "Nero", animazioni che si fermano se lo chiedi. |

</details>

<img src="./assets/nero/h-percorso.svg" width="100%" alt="(iii) Percorso. Ogni tappa smussa uno spigolo." />

| | | |
| :-- | :-- | :-- |
| `01` | **2021 — 2026** | **IIS A. Volta** · Informatica e Telecomunicazioni, Sassuolo |
| `02` | **2023 — 2026** | **Sviluppo web freelance** · siti, interfacce e SEO per attività locali |
| `03` | **mag — giu 2025** | **Erasmus+ a Siviglia** · Starbotica, supporto IT |
| `04` | **ago — set 2026** | **Format SRL** · software e automazione, PLC / SQL Server |
| `05` | **2026 — oggi** | **UNIMORE** · Ingegneria Informatica |

<img src="./assets/nero/h-mestiere.svg" width="100%" alt="(iv) Mestiere. Le altre le imparo quando servono." />

| | | |
| :-- | :-- | :-- |
| **i. Sviluppo web** | Dal primo schizzo alla pubblicazione. | HTML · CSS · JavaScript · React · TypeScript · SEO |
| **ii. Backend e dati** | Se funziona, nessuno se ne accorge. | Node.js · PHP · C17 · Python · PostgreSQL · MySQL · T-SQL |
| **iii. Grafica e interfacce** | Il motivo per cui il codice, poi, si guarda volentieri. | Interfacce · contenuti social · testi animati su Canvas |

<img src="./assets/nero/marquee.svg" width="100%" alt="Strumenti" />

<img src="./assets/nero/h-fuori.svg" width="100%" alt="(v) Fuori orario" />

<table><tr>
<td width="140" valign="middle"><img src="./assets/mii/standing.gif" width="115" alt="Il mio avatar Mii, in attesa" /></td>
<td valign="middle">

**Lingue** · italiano · inglese C1 · spagnolo B1 · greco B1 · cinese A2<br/>
**Console** · tre 3DS moddati, Wii U, Wii, PS4. E un Hackintosh che non c'entra niente ma funziona.<br/>
**Principi** · local-first quando ha senso · stati espliciti · prove, non supposizioni · movimento accessibile.

<a href="https://oakvx.github.io/fuori-orario/"><b>Apri Fuori orario →</b></a>

</td></tr></table>

<details>
<summary><b>Il mio avatar, in movimento</b></summary>
<p align="center">
<img src="./assets/mii/dancing.gif" width="110" alt="balla" />
<img src="./assets/mii/laughing.gif" width="110" alt="ride" />
<img src="./assets/mii/idlewainting.gif" width="110" alt="aspetta" />
<img src="./assets/mii/almostfalling.gif" width="110" alt="quasi cade" />
<img src="./assets/mii/angrystomping.gif" width="110" alt="pesta i piedi" />
</p>
</details>

<a id="en"></a>
<details>
<summary><b>In English</b></summary>

<br/>

I'm **Gabriele Lucia** (oakvx), from Sassuolo, Italy: developer and graphic designer, studying Computer Engineering at UNIMORE. I make websites, software and graphics. They usually work first try. *Usually.*

- [**YAG**](https://github.com/oakvx/yag) — experimental C17 AI gateway: OpenAI/Anthropic-compatible adapters, per-model routing, web console.
- [**Piko**](https://github.com/oakvx/piko) — local-first Windows agent: plans with local Ollama, acts only after you approve.
- [**synk**](https://github.com/oakvx/synkris) — on-premise booking: WhatsApp in, Google Calendar out, double booking impossible by constraint.
- [**middleManPS4**](https://github.com/oakvx/middleManPS4) — PS4 payloads and offline ELF/Orbis analysis. Evidence or it didn't happen.
- [**Brat Animator**](https://github.com/oakvx/bratAnimator) — browser-only lyric-video editor with a Windows 7 desktop.

Open to internships, freelance work and interesting side projects.

</details>

<details>
<summary><b>Come è fatta questa pagina</b></summary>

- Un file Markdown e una manciata di SVG animati in CSS puro, generati da `tools/gen_nero.py`. Niente JS, niente widget di terzi.
- Stessi colori del portfolio: nero `#050505`, bianco caldo `#E8E6E1`, un solo accento cremisi `#E5243B`.
- Se hai `prefers-reduced-motion` attivo, tutto sta fermo.
- L'avatar è mio. Di solito sta fermo. A volte quasi cade.

</details>

<br/>

<a href="mailto:gabrielelucia07@gmail.com"><img src="./assets/nero/contact.svg" width="100%" alt="Un progetto, un lavoro o un'idea strana? Scrivimi." /></a>

<div align="center">

<a href="mailto:gabrielelucia07@gmail.com"><b>gabrielelucia07@gmail.com</b></a>

<sub><a href="https://oakvx.github.io/">Portfolio</a> &nbsp;·&nbsp; <a href="https://github.com/oakvx?tab=repositories">Tutti i repository</a> &nbsp;·&nbsp; <a href="https://www.instagram.com/oakvx/">Instagram</a></sub>

<sub>© 2026 Gabriele Lucia · grafica e avatar sono opera mia</sub>

</div>

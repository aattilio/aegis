# AEGIS

Documentazione di progetto per una piattaforma di mobilità urbana accessibile.

## Stato

Il repository contiene RAD, SDD e strumenti per generare immagini Mermaid e sorgenti LaTeX. L’applicazione AEGIS non è implementata e non dispone di build o test applicativi. Requisiti e architettura descrivono il sistema proposto. Le decisioni ancora da confermare sono indicate nei documenti.

## Documenti

| Percorso | Contenuto |
|---|---|
| `output/docx/RAD.docx` | Analisi dei requisiti: attori, casi d'uso, requisiti e criteri di accettazione. |
| `output/docx/SDD.docx` | Architettura proposta: componenti, dati, flussi di controllo e verifiche. |
| `src/genera_docx.mts` | Generatore dei documenti Word con stile e tema Parthenope. |
| `src/contenuto_rad.mts`, `src/contenuto_sdd.mts` | Contenuto dei due documenti come blocchi modificabili. |
| `src/render-word-images.mts` | Prepara le immagini dei diagrammi per i documenti Word. |
| `docs/diagrams/` | Sorgenti Mermaid dei diagrammi inclusi nei documenti. |
| `docs/images/` | Immagini dei diagrammi generate dai sorgenti Mermaid. |
| `docs/latex/` | Sorgenti LaTeX di riferimento e grafiche della copertina. |
| `docs/template/` | Template documentali di riferimento. |
| `config/documentation/` | Configurazione e strumenti per i diagrammi e i documenti. |

RAD e SDD sono documenti Word generati da sorgenti TypeScript: dopo ogni modifica al contenuto, rigenerare con `make docx` e controllare gli artefatti prodotti. Il repository non esegue controlli automatici di conformità dei documenti.

## Generazione delle immagini e compilazione dei PDF

La toolchain usa le versioni di Node.js e Tectonic dichiarate in `mise.toml` e nel Makefile. Installare `mise` e rendere disponibile il comando nel `PATH`. Per installare i componenti necessari a Mermaid e Chromium headless, eseguire:

```sh
make install-image-tools
```

Generare le immagini dei diagrammi con:

```sh
make images
```

Le immagini sono salvate in `docs/images/`. Il target genera le immagini ma non esegue test applicativi. Compilare i PDF con Tectonic a partire dai sorgenti in `docs/latex/`, così i riferimenti alle immagini vengono risolti:

```sh
make pdf
```

I PDF risultanti sono salvati in `output/pdf/`.

Prima di condividere la relazione, esaminare le immagini e le pagine generate.

## Generazione dei documenti Word

RAD e SDD sono scritti nativamente in DOCX con la libreria TypeScript `docx`: il contenuto è definito nei moduli `src/contenuto_rad.mts` e `src/contenuto_sdd.mts` e il generatore `src/genera_docx.mts` applica stili Word reali (Heading, Normal, Caption) e tabelle normali. Entrambi i documenti usano il tema dell'Università Parthenope: font Palatino Linotype, titoli blu, righe e bordi ciano, copertina con logo e blocchi candidati/docente, tabelle con intestazione azzurra e righe alternate. I documenti restano modificabili in Word senza perdere l'impianto.

Per rigenerare entrambi i documenti in `output/docx/`:

```sh
make docx
```

Prima di condividere i documenti, esaminare le pagine generate.

## Struttura del repository

| Percorso | Contenuto |
|---|---|
| `src/` | Strumenti TypeScript per generare documenti e immagini. |
| `.agents/skills/` | Istruzioni di lavoro specifiche del progetto. |
| `.github/` | Configurazione versionata del repository. |

## Segnalazioni

Per bug e richieste consultare le [issue aperte](https://github.com/kairosci/aegis/issues). Per le vulnerabilità usare il report privato GitHub. Prima di condividere esempi o log, rimuovere credenziali, token, dati personali e codici di tracking.

# AEGIS

Documentazione di progetto per una piattaforma di mobilità urbana accessibile.

## Stato

Il repository contiene i sorgenti LaTeX di RAD e SDD e gli strumenti per generare immagini Mermaid e compilare i PDF. L’applicazione AEGIS non è implementata e non dispone di build o test applicativi. Requisiti e architettura descrivono il sistema proposto. Le decisioni ancora da confermare sono indicate nei documenti.

## Documenti

| Percorso | Contenuto |
|---|---|
| `docs/latex/RAD.tex` | Sorgente LaTeX del documento di Analisi dei Requisiti: attori, casi d'uso, requisiti e criteri di accettazione. |
| `docs/latex/SDD.tex` | Sorgente LaTeX del documento di Progettazione del Sistema: componenti, dati, flussi di controllo e verifiche. |
| `docs/diagrams/` | Sorgenti Mermaid dei diagrammi inclusi nei documenti. |
| `docs/images/` | Immagini dei diagrammi generate dai sorgenti Mermaid. |
| `docs/latex/figure/` | Grafiche di copertina dei documenti. |
| `docs/template/` | Template documentali di riferimento. |
| `config/documentation/` | Configurazione e strumenti per i diagrammi. |

I documenti LaTeX si compilano da sorgente: dopo ogni modifica ai diagrammi o alle immagini, rigenerare gli artefatti con `make images` e controllarli. Il repository non esegue controlli automatici di conformità dei documenti.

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

## Struttura del repository

| Percorso | Contenuto |
|---|---|
| `src/` | Codice applicativo, attualmente assente. |
| `.agents/skills/` | Istruzioni di lavoro specifiche del progetto. |
| `.github/` | Configurazione versionata del repository. |

## Segnalazioni

Per bug e richieste consultare le [issue aperte](https://github.com/kairosci/aegis/issues). Per le vulnerabilità usare il report privato GitHub. Prima di condividere esempi o log, rimuovere credenziali, token, dati personali e codici di tracking.

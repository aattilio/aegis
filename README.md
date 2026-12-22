# AEGIS

Documentazione per una piattaforma di mobilità urbana accessibile. L'applicazione non è implementata e non dispone di build o test applicativi.

## Documenti e sorgenti

| Percorso | Contenuto |
|---|---|
| `docs/RAD.md` | Analisi dei requisiti, attori, casi d'uso e criteri di accettazione. |
| `docs/content/sdd.json` | Contenuto strutturato del documento di progettazione. |
| `script/genera_docx.py` | Generatore DOCX riutilizzabile basato su blocchi JSON. |
| `docs/diagrams/` | Sorgenti Mermaid per i diagrammi RAD e SDD. |
| `docs/assets/` | Asset grafici dei documenti. |
| `script/genera_immagini.ps1` | Generazione immagini Mermaid su Windows. |
| `docs/template/` | Template documentali di riferimento. |
| `config/documentation/` | Toolchain e configurazione Mermaid. |

## Generazione di immagini e DOCX

Le versioni degli strumenti sono dichiarate in `mise.toml`. Su Linux o macOS installare `mise`, quindi predisporre Mermaid CLI e Chromium headless:

```sh
make install-image-tools
make docx
```

Il generatore crea il documento DOCX da `docs/content/sdd.json` e incorpora le immagini generate. Salva immagini e documento in `generated/images/` e `generated/docx/`. La directory `generated/` è esclusa da Git.
Per generare solo le immagini, eseguire `make images`.

Su Windows eseguire lo script PowerShell per generare le immagini e poi il generatore DOCX:

```powershell
.\script\genera_immagini.ps1
mise exec -- uv run --with python-docx==1.2.0 python script/genera_docx.py
```

Esaminare manualmente le immagini e il DOCX prima di condividerli. Questi comandi non eseguono test applicativi.

## Segnalazioni

Per bug e richieste consultare le [issue aperte](https://github.com/kairosci/aegis/issues). Per le vulnerabilità usare il report privato GitHub. Prima di condividere log o esempi, rimuovere credenziali, token, dati personali e codici di tracking.

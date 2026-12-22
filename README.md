# AEGIS

Documentazione per una piattaforma di mobilità urbana accessibile. L'applicazione non è implementata e non dispone di build o test applicativi.

## Documenti e sorgenti

| Percorso | Contenuto |
|---|---|
| `docs/RAD.md` | Analisi dei requisiti, attori, casi d'uso e criteri di accettazione. |
| `docs/diagrams/` | Sorgenti Mermaid per i diagrammi RAD e SDD. |
| `generated/images/` | Immagini dei diagrammi generate dai sorgenti Mermaid. |
| `docs/assets/` | Asset grafici dei documenti. |
| `script/genera_immagini.ps1` | Generazione immagini Mermaid su Windows. |
| `docs/template/` | Template documentali di riferimento. |
| `config/documentation/` | Toolchain e configurazione Mermaid. |

## Immagini dei diagrammi

Le versioni degli strumenti sono dichiarate in `mise.toml`. Su Linux o macOS installare `mise` e predisporre Mermaid CLI e Chromium headless:

```sh
make install-image-tools
make images
```

Su Windows eseguire lo script PowerShell dalla radice del repository:

```powershell
.\script\genera_immagini.ps1
```

Le immagini vengono salvate in `generated/images/`, esclusa da Git. I sorgenti Mermaid restano in `docs/diagrams/`. Esaminare manualmente le immagini generate. Questi comandi non eseguono test applicativi.

## Segnalazioni

Per bug e richieste consultare le [issue aperte](https://github.com/kairosci/aegis/issues). Per le vulnerabilità usare il report privato GitHub. Prima di condividere log o esempi, rimuovere credenziali, token, dati personali e codici di tracking.

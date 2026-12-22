# -*- coding: utf-8 -*-
"""Contenuto del RAD come lista di blocchi semplici per genera_docx.py.

Tipi di blocco:
- ("h1"|"h2"|"h3", testo)            intestazioni
- ("p", testo)                       paragrafo, con **grassetto** inline
- ("lead", capolettera, resto)       paragrafo con capolettera grassetto
- ("table", didascalia, intestazioni, righe, larghezze_cm)
- ("figure", percorso, didascalia)
- ("elenco", [voci])
"""

BLOCCHI = [

    # ------------------------------------------------------ 1 Introduzione
    ("h1", "1. Introduzione"),

    ("h2", "1.1 Scopo del sistema"),

    ("p", "Lo scopo della web app Aegis è fornire supporto agli individui "
          "con disabilità nel pianificare i propri spostamenti in città, "
          "rendendo possibile informarsi sull'accessibilità delle varie "
          "infrastrutture e servizi, segnalando inoltre possibili guasti o "
          "barriere architettoniche."),
    ("p", "Il sistema mostrerà la fonte e la data di aggiornamento del dato. "
          "Un dato si considera “scaduto” se è più vecchio di 30 giorni."),
    ("p", "Se un dato di accessibilità è scaduto oppure assente, il sistema "
          "lo mostra come “sconosciuto” e, se è presente la data "
          "dell'ultimo aggiornamento, mostra anche quella data. Il sistema "
          "non usa quel dato per dichiarare accessibile un percorso o un "
          "luogo."),
    ("p", "L'utente può utilizzare Aegis per trovare e confrontare i "
          "percorsi, consultare le caratteristiche di un luogo. Inoltre, può "
          "inviare una segnalazione e visionare quelle già presenti."),
    ("p", "L'amministratore gestisce le segnalazioni conservando la "
          "cronologia."),
    ("p", "Nella tabella seguente, per ogni obiettivo, indichiamo come "
          "verificheremo che sia raggiunto."),

    ("table",
     "Tabella 1.1: Obiettivi del sistema e criteri di verifica",
     ["Obiettivo", "Criterio di verifica"],
     [
         ["Trovare e confrontare percorsi",
          "Le alternative rendono visibili barriere note e tratti non "
          "verificati."],
         ["Consultare l'accessibilità",
          "Ogni caratteristica mostra stato, fonte e data di aggiornamento."],
         ["Inviare e tracciare segnalazioni",
          "L'invio restituisce un codice utilizzabile per consultare lo "
          "stato."],
         ["Moderare segnalazioni",
          "Le decisioni sono gestibili senza perdere la cronologia."],
         ["Usare i flussi essenziali con tecnologie assistive",
          "Un utente che usa la tastiera o uno screen reader consulta un "
          "luogo, invia una segnalazione e ne segue lo stato."],
     ],
     [5.8, 10.8]),

    ("h2", "1.2 Area di dominio"),

    ("p", "Il dominio prende come riferimento la pianificazione della "
          "mobilità urbana, i dati geospaziali del trasporto pubblico, "
          "l'accessibilità delle infrastrutture e il crowdsourcing moderato "
          "di segnalazioni. L'area presa in oggetto comprende la rete "
          "metropolitana, ferroviaria e di superficie della città di Napoli. "
          "Si prevede di integrare i dataset ufficiali dell'azienda di "
          "trasporto locale, la cui disponibilità è da verificare, tramite "
          "segnalazioni degli utenti."),

    # --------------------------------------------------- 2 Sistema corrente
    ("h1", "2. Sistema corrente"),

    ("p", "Oggi chi si sposta a Napoli trova l'accessibilità delle "
          "infrastrutture soltanto in bollettini statici sui siti "
          "istituzionali, spesso non aggiornati sui guasti improvvisi, o in "
          "segnalazioni informali su canali social. Non esiste uno "
          "strumento unico che raccolga queste informazioni e le tenga "
          "aggiornate con il contributo di chi le usa ogni giorno."),

    # -------------------------------------------------- 3 Sistema proposto
    ("h1", "3. Sistema proposto"),

    ("h2", "3.1 Panoramica"),

    ("p", "La piattaforma vuole offrire un sistema di consultazione pubblica "
          "con ricerca per area, mappa interattiva affiancata da vista "
          "testuale equivalente, informazioni sull'accessibilità e "
          "pianificazione di percorsi adatti in base alle esigenze."),
    ("p", "Vengono distinte le caratteristiche verificate, che siano "
          "negative o positive, da quelle scadute o sconosciute, in "
          "quest'ultimo caso mostrate come sconosciute. Le segnalazioni "
          "inviate dagli utenti seguono un ciclo append-only."),
    ("lead", "Provenienza dei dati",
     "le informazioni di accessibilità di base, le informazioni sulle "
     "fermate, le linee e gli eventuali guasti provengono dai dataset "
     "ufficiali in formato GTFS. Le altre informazioni, non ufficiali o non "
     "coperte dal GTFS, dipendono dalle segnalazioni confermate dagli "
     "amministratori. Vengono inoltre conservati fonte e data di "
     "osservazione di ogni segnalazione."),
    ("lead", "Accesso",
     "la consultazione e il tracking sono disponibili anche per l'ospite, "
     "senza richiedere la registrazione. L'autenticazione è invece richiesta "
     "per le operazioni quali notifiche, preferiti, invio di una "
     "segnalazione, storico delle segnalazioni e tutte le operazioni "
     "amministrative."),

    ("h2", "3.2 Requisiti funzionali"),

    ("p", "La tabella raccoglie i comportamenti richiesti, il responsabile "
          "dell'azione, la priorità e i casi d'uso che li realizzano."),

    ("table",
     "Tabella 3.1: Requisiti funzionali",
     ["ID", "Responsabile dell'azione", "Azione richiesta", "Priorità",
      "Caso d'uso"],
     [
         ["FR-01", "Sistema",
          "Mostrare le informazioni e le segnalazioni per l'area richiesta "
          "sulla mappa e in un elenco testuale.",
          "Must", "UC-02"],
         ["FR-02", "Sistema",
          "Fornire informazioni su ascensori, rampe, percorsi tattili e "
          "annunci sonori, riguardanti lo stato di accessibilità dell'area "
          "richiesta. Ognuno possiede stato, fonte e data.",
          "Must", "UC-02"],
         ["FR-03", "Sistema",
          "Mostrare un dato assente o più vecchio di 30 giorni come "
          "“sconosciuto” e non utilizzarlo per dichiarare accessibile un "
          "luogo o un percorso.",
          "Must", "UC-02"],
         ["FR-04", "Ospite e Utente registrato",
          "Inserire origine, destinazione ed esigenze ed ottenere zero o più "
          "percorsi con tempi e cambi.",
          "Must", "UC-03"],
         ["FR-05", "Sistema",
          "Ogni tratto riceve un'etichetta (accessibile, barriera nota, non "
          "verificato), in base ai dati ufficiali o alle segnalazioni "
          "confermate dall'amministratore.",
          "Must", "UC-03"],
         ["FR-06", "Ospite e Utente registrato",
          "Aprire la pagina di un luogo e controllare gli elementi "
          "riguardanti l'accessibilità, con fonte e data di ogni "
          "informazione.",
          "Must", "UC-02"],
         ["FR-07", "Utente registrato",
          "Segnalare problematiche indicando luogo, data, tipo di problema "
          "e descrizione.",
          "Must", "UC-04"],
         ["FR-08", "Sistema",
          "Generare un codice univoco che permette all'utente di consultare "
          "lo stato della propria segnalazione senza rilasciare dati "
          "personali.",
          "Must", "UC-04"],
         ["FR-09", "Sistema",
          "Mostrare le segnalazioni già presenti per un'area o un luogo, "
          "contrassegnando con “confermate” le segnalazioni verificate.",
          "Must", "UC-05"],
         ["FR-10", "Sistema",
          "Mostrare le migliori soluzioni di viaggio in base alle esigenze "
          "dell'utente, inserendo prima quelle senza tratti non verificati, "
          "ma mostrando anche le altre con avviso.",
          "Should", "UC-03"],
         ["FR-11", "Sistema",
          "Permettere di filtrare luoghi e percorsi in base alle esigenze "
          "specifiche.",
          "Should", "UC-02, UC-03"],
         ["FR-12", "Amministratore",
          "Confermare, respingere, segnare come duplicata o risolvere una "
          "segnalazione. Scrivere una motivazione per ogni decisione, "
          "mantenendo sempre la cronologia completa delle decisioni.",
          "Must", "UC-06"],
         ["FR-13", "Amministratore",
          "Offrire una vista delle segnalazioni in attesa, filtrate per "
          "area, tipo di problema e data.",
          "Should", "UC-06"],
         ["FR-14", "Utente registrato",
          "Salvare luoghi preferiti.",
          "Should", "UC-07"],
         ["FR-15", "Utente registrato",
          "Ricevere notifiche se attivate, in caso cambino le condizioni dei "
          "luoghi preferiti o lo stato delle proprie segnalazioni.",
          "Could", "UC-07"],
         ["FR-16", "Ospite",
          "Creare un account registrandosi con indirizzo email e password. "
          "Il sistema attiva l'account dopo la verifica dell'indirizzo.",
          "Should", "UC-01"],
         ["FR-17", "Utente registrato e Amministratore",
          "Autenticarsi con le proprie credenziali per accedere a preferiti, "
          "notifiche, storico delle segnalazioni e alle operazioni "
          "amministrative, secondo il proprio ruolo.",
          "Must", "UC-07, UC-06"],
         ["FR-18", "Sistema",
          "Importare e aggiornare i dataset ufficiali GTFS, pubblicando i "
          "dati solo al termine di un'importazione completa e riuscita e "
          "registrandone la data di aggiornamento.",
          "Must", "UC-02, UC-03"],
     ],
     [1.5, 3.0, 7.6, 1.7, 2.8]),

    ("h3", "Criteri di accettazione FR"),

    ("p", "Per ogni requisito funzionale indichiamo la condizione che deve "
          "risultare vera per considerarlo soddisfatto."),

    ("table",
     "Tabella 3.2: Criteri di accettazione dei requisiti funzionali",
     ["ID", "Criterio di accettazione"],
     [
         ["FR-01", "Una ricerca su un'area restituisce gli stessi luoghi sia "
                   "sulla mappa sia nell'elenco testuale. Ogni luogo mostra "
                   "le sue informazioni di accessibilità."],
         ["FR-02", "Per ogni elemento sono visibili stato, fonte e data di "
                   "aggiornamento."],
         ["FR-03", "Un dato più vecchio di 30 giorni non viene mai usato per "
                   "dichiarare accessibile un luogo o un percorso: viene "
                   "mostrato come “sconosciuto”."],
         ["FR-04", "Data origine, destinazione ed esigenze, il sistema "
                   "restituisce zero o più percorsi con tempi stimati e "
                   "cambi."],
         ["FR-05", "Ogni tratto del percorso proposto mostra una delle tre "
                   "etichette: accessibile, barriera nota, non verificato."],
         ["FR-06", "La scheda del luogo mostra tutte le caratteristiche "
                   "disponibili con fonte e data. Un dato assente è indicato "
                   "come “sconosciuto”."],
         ["FR-07", "Dopo l'invio, da parte di un utente autenticato, la "
                   "segnalazione risulta visibile tra quelle in attesa di "
                   "moderazione per quell'area."],
         ["FR-08", "L'utente riceve un codice che, inserito, mostra lo stato "
                   "attuale della segnalazione."],
         ["FR-09", "Le segnalazioni di un'area sono visibili a tutti, con "
                   "distinzione chiara tra confermate e in attesa."],
         ["FR-10", "I percorsi sono ordinati e il primo della lista è quello "
                   "più adatto alle esigenze dichiarate."],
         ["FR-11", "Attivando un filtro, luoghi e percorsi che non lo "
                   "soddisfano scompaiono dai risultati."],
         ["FR-12", "Ogni decisione dell'amministratore è registrata con "
                   "data, autore ed esito. Nessuna decisione precedente "
                   "viene cancellata."],
         ["FR-13", "L'amministratore riesce a ridurre le segnalazioni in "
                   "attesa ai soli casi di interesse usando i filtri."],
         ["FR-14", "Possibilità di salvare un luogo nei preferiti."],
         ["FR-15", "Un luogo salvato nei preferiti."],
         ["FR-16", "Un ospite che completa la registrazione con un indirizzo "
                   "valido ottiene un account attivo. Un indirizzo già "
                   "registrato viene rifiutato con un messaggio chiaro."],
         ["FR-17", "Con credenziali valide la sessione dà accesso solo alle "
                   "funzioni del proprio ruolo. Con credenziali errate "
                   "l'accesso è negato senza indicare quale campo non è "
                   "corretto."],
         ["FR-18", "Dopo un aggiornamento riuscito, fermate e linee compaiono "
                   "aggiornate e ogni dato mostra la nuova data di "
                   "aggiornamento. Se l'importazione fallisce resta "
                   "pubblicato il dataset precedente, come previsto da "
                   "NFR-09."],
     ],
     [1.8, 14.8]),

    ("h2", "3.3 Requisiti non funzionali"),

    ("p", "I requisiti non funzionali descrivono come deve funzionare il "
          "sistema. Sono divisi per categoria, come indicato nel template, e "
          "per ognuno è indicato un criterio di verifica."),

    ("table",
     "Tabella 3.3: Requisiti non funzionali",
     ["Categoria", "ID", "Requisito", "Criterio di verifica"],
     [
         ["Interfaccia utente e fattori umani", "NFR-01",
          "Consentire di completare i flussi essenziali da tastiera e con "
          "screen reader secondo WCAG 2.1 livello AA.",
          "Si usano tutte le funzioni principali senza mouse e con lo screen "
          "reader."],
         ["", "NFR-02",
          "Fornire una vista testuale equivalente alle informazioni "
          "presentate sulla mappa.",
          "Verifica di parità informativa tra vista mappa e vista elenco "
          "testuale per le medesime ricerche."],
         ["", "NFR-03",
          "Garantire contrasto cromatico adeguato e leggibilità con zoom "
          "fino al 200%.",
          "Con lo zoom al 200% non si perde nulla e ogni stato ha anche una "
          "scritta."],
         ["", "NFR-04",
          "Consentire agli utenti di completare autonomamente i flussi "
          "principali e registrare tempi ed errori.",
          "Nel test di usabilità almeno 17 prove su 20 sono riuscite senza "
          "aiuto."],
         ["Documentazione", "NFR-05",
          "Il sistema è accompagnato da una guida utente scritta in "
          "linguaggio semplice e raggiungibile da ogni pagina dell'app.",
          "La guida spiega come cercare un luogo, pianificare un percorso e "
          "inviare una segnalazione."],
         ["Considerazioni hardware", "NFR-06",
          "Garantire la fruibilità dell'interfaccia web su browser desktop e "
          "dispositivi mobili (responsive design).",
          "Si prova su Chrome, Firefox, Safari ed Edge, da computer e da "
          "smartphone."],
         ["Caratteristiche delle prestazioni", "NFR-07",
          "Rispondere rapidamente alle richieste di caricamento della mappa, "
          "dei luoghi e dei percorsi.",
          "Quasi tutte le risposte (95%) arrivano in meno di 2 secondi."],
         ["Gestione errori e condizioni limite", "NFR-08",
          "Quando si verifica un errore, il sistema mostra un messaggio "
          "chiaro, senza termini tecnici, che spiega all'utente cosa fare "
          "per continuare.",
          "Si provocano errori e si controlla che i messaggi siano chiari e "
          "letti dallo screen reader."],
         ["", "NFR-09",
          "Se l'aggiornamento dei dati da OpenStreetMap non va a buon fine, "
          "restano i dati di prima.",
          "Si simula un aggiornamento fallito e si controlla che i dati non "
          "cambino."],
         ["Interfacciamento del sistema", "NFR-10",
          "L'app legge i dati delle stazioni da OpenStreetMap (tramite "
          "Overpass API) e usa un servizio esterno per calcolare i percorsi.",
          "Si carica un file di prova e le fermate compaiono sulla mappa."],
         ["Problemi di qualità", "NFR-11",
          "Ogni informazione mostra da dove viene (OpenStreetMap o "
          "segnalazione confermata) e quando è stata aggiornata.",
          "Si interroga OpenStreetMap per un'area di prova e le stazioni "
          "compaiono sulla mappa."],
         ["Modifiche del sistema", "NFR-12",
          "La soglia di 30 giorni, dopo la quale un dato diventa "
          "sconosciuto, si può cambiare senza modificare il codice.",
          "Si cambia la soglia e si verifica che i dati diventano sconosciuti "
          "secondo il nuovo valore."],
         ["Ambiente fisico", "NFR-13",
          "L'app è utilizzabile in mobilità (alla fermata, in stazione), "
          "anche con luce forte, in ambienti rumorosi e con connessione "
          "instabile.",
          "Con la rete lenta o assente l'app mostra un messaggio di "
          "caricamento o di errore, mai una pagina vuota."],
         ["Problemi di sicurezza", "NFR-14",
          "Proteggere le comunicazioni con HTTPS/TLS e applicare il controllo "
          "degli accessi basato sui ruoli (RBAC).",
          "Verifica del protocollo HTTPS su tutti gli endpoint e rifiuto "
          "lato server delle operazioni riservate per ruoli non autorizzati."],
         ["", "NFR-15",
          "Applicare validazione server-side degli input, rate limiting e "
          "protezione da injection.",
          "Test con input malformati e tentativi di injection verificando il "
          "rifiuto senza effetti sui dati."],
         ["", "NFR-16",
          "Minimizzare i dati personali e separare l'identità dell'autore dai "
          "contenuti pubblici delle segnalazioni.",
          "Verifica che endpoint pubblici e pagine di tracking non espongono "
          "email o identificativi dell'utente (conformità GDPR)."],
         ["", "NFR-17",
          "Accettare solo file immagine non superiori a 5 MB e verificarne "
          "tipo, integrità e sicurezza prima della pubblicazione.",
          "Accettare file immagine validi fino a 5 MB. Rifiutare file più "
          "grandi o con estensione, tipo MIME e firma del contenuto "
          "discordanti. Rifiutare o mantenere in quarantena i file se la "
          "scansione fallisce o non è disponibile."],
         ["Problemi di risorse e gestione", "NFR-18",
          "I dati vengono salvati con backup periodici e lo storico delle "
          "decisioni di moderazione non si può cancellare.",
          "Si ripristinano i dati da un backup e si verifica che non esista "
          "alcun modo per modificare o cancellare gli eventi dello storico."],
         ["Caratteristiche delle prestazioni", "NFR-19",
          "L'app conserva per un po' di tempo i dati già scaricati da "
          "OpenStreetMap, così non lo interroga a ogni apertura della mappa.",
          "Si apre due volte la stessa area. La seconda volta i dati arrivano "
          "senza una nuova richiesta a OpenStreetMap."],
         ["Problemi di risorse e gestione", "NFR-20",
          "Sulla mappa compare la dicitura “© OpenStreetMap contributors”, "
          "come richiesto dalla licenza dei dati.",
          "Si controlla che la dicitura compaia sulla mappa."],
     ],
     [2.8, 1.6, 6.2, 6.0]),

    ("h2", "3.4 Vincoli"),

    ("p", "I vincoli sono dettati dal committente o da limiti hardware o "
          "software: non descrivono cosa fa il sistema, ma limitano le "
          "scelte con cui viene realizzato."),

    ("h3", "Vincoli tecnologici"),

    ("elenco", [
        "**Piattaforma:** web app responsive e installabile come PWA, "
        "utilizzabile da computer e smartphone tramite browser, senza "
        "installare nulla.",
        "**Linguaggi e strumenti:** backend in Python con Flask. Interfaccia "
        "in HTML, CSS (Bootstrap) e JavaScript. Mappa realizzata con "
        "Leaflet.",
        "**Database:** database relazionale SQLite, gestito tramite "
        "SQLAlchemy.",
        "**Fonte dei dati:** le stazioni e le loro caratteristiche provengono "
        "da OpenStreetMap, interrogato tramite Overpass API.",
    ]),

    ("h3", "Vincoli legali"),

    ("elenco", [
        "**Protezione dei dati:** i dati personali sono trattati secondo il "
        "GDPR e ridotti al minimo. Le segnalazioni possono rivelare "
        "informazioni sulla salute, quindi non sono mai associate "
        "pubblicamente al loro autore.",
        "**Accessibilità:** l'obiettivo è il livello AA delle linee guida "
        "WCAG 2.1.",
        "**Licenza dei dati:** i dati di OpenStreetMap sono distribuiti con "
        "licenza ODbL, che richiede di citare la fonte.",
    ]),

    ("h3", "Vincoli di progetto"),

    ("elenco", [
        "**Area geografica:** il progetto pilota riguarda la città di Napoli.",
        "**Validità dei dati:** un dato più vecchio di 30 giorni è "
        "considerato scaduto.",
        "**Tempi e risorse:** il sistema è sviluppato da un gruppo di tre "
        "studenti nei tempi del corso. Il prototipo copre le funzioni "
        "principali, non tutto il sistema.",
    ]),

    ("h2", "3.5 Scenari"),

    ("p", "Gli scenari seguenti descrivono gli utilizzi principali del "
          "sistema e collegano i requisiti ai casi d'uso."),
    ("lead", "Registrarsi.",
     "Un ospite crea un account con indirizzo email e password: dopo la "
     "verifica dell'indirizzo il sistema attiva l'account, mentre un "
     "indirizzo già registrato viene rifiutato con un messaggio chiaro "
     "(UC-01)."),
    ("lead", "Consultare un'area.",
     "Una persona che si sposta in carrozzina cerca una stazione: il sistema "
     "la mostra sulla mappa e nell'elenco testuale e, aprendo la pagina del "
     "luogo, la persona trova ascensori, rampe, percorsi tattili e annunci "
     "sonori con stato, fonte e data di aggiornamento. Una caratteristica "
     "segnalata più di 30 giorni prima appare come “sconosciuta” e non viene "
     "usata per dichiarare accessibile la stazione (UC-02)."),
    ("lead", "Pianificare un percorso.",
     "Un ospite inserisce origine, destinazione e le proprie esigenze: il "
     "sistema restituisce zero o più percorsi con tempi e cambi e per ogni "
     "tratto un'etichetta tra accessibile, barriera nota e non verificato. I "
     "percorsi senza tratti non verificati compaiono prima e gli altri sono "
     "mostrati con un avviso (UC-03)."),
    ("lead", "Inviare una segnalazione.",
     "Un utente registrato segnala un ascensore guasto indicando luogo, "
     "data, tipo di problema e descrizione: il sistema registra la "
     "segnalazione tra quelle in attesa di moderazione per l'area e "
     "restituisce un codice univoco (UC-04)."),
    ("lead", "Seguire le segnalazioni.",
     "Un ospite apre l'area e vede le segnalazioni già presenti, con "
     "distinzione chiara tra confermate e in attesa. Con il codice ricevuto "
     "in fase di invio, l'autore consulta lo stato della propria "
     "segnalazione senza fornire dati personali (UC-05)."),
    ("lead", "Moderare una segnalazione.",
     "L'amministratore consulta le segnalazioni in attesa filtrate per area, "
     "tipo di problema e data, conferma quella valida e scrive la "
     "motivazione della decisione. La segnalazione confermata diventa "
     "visibile a tutti come “confermata” e la cronologia completa delle "
     "decisioni resta consultabile (UC-06)."),
    ("lead", "Preferiti e notifiche.",
     "Un utente registrato accede con le proprie credenziali, salva una "
     "stazione tra i preferiti e, se le ha attivate, riceve una notifica "
     "quando le condizioni del luogo o lo stato della propria segnalazione "
     "cambiano (UC-07)."),

    ("h2", "3.6 Utenti del sistema"),

    ("elenco", [
        "**Ospite:** usa le funzioni pubbliche senza account. Consulta "
        "mappa ed elenco dei luoghi, pianifica percorsi, consulta le "
        "segnalazioni di un'area e segue una segnalazione tramite codice.",
        "**Utente registrato:** dopo l'autenticazione usa le funzioni "
        "pubbliche e in più invia segnalazioni, salva luoghi preferiti e "
        "riceve notifiche.",
        "**Amministratore:** dopo l'autenticazione accede alle operazioni "
        "amministrative. Consulta le segnalazioni in attesa con i filtri e "
        "le modera conservando la cronologia delle decisioni.",
        "**Sistema:** importa i dataset ufficiali GTFS (FR-18), mostra le "
        "informazioni e genera i codici univoci. Per il calcolo dei "
        "percorsi usa un servizio esterno (NFR-10), mentre le stazioni e "
        "le loro caratteristiche provengono da OpenStreetMap, interrogato "
        "tramite Overpass API (vincoli tecnologici).",
    ]),

    ("h2", "3.7 Modelli dei casi d'uso"),

    ("h3", "Diagramma globale"),

    ("p", "Il diagramma mostra i sette casi d'uso del sistema e gli attori "
          "che vi partecipano. La consultazione e il tracking sono pubblici, "
          "mentre invio, funzioni personali e operazioni amministrative "
          "richiedono registrazione e autenticazione. L'importazione dei "
          "dataset GTFS (FR-18) resta un'attività interna del Sistema a "
          "supporto di UC-02 e UC-03, quindi non compare come caso d'uso "
          "autonomo."),

    ("figure", "docs/images/rad1.png",
     "Figura 3.1: Diagramma globale dei casi d'uso di AEGIS"),

    ("h3", "Specifiche dei casi d'uso"),

    ("table",
     "Tabella 3.4: Specifica di UC-01 Registrarsi",
     ["Voce", "Descrizione"],
     [
         ["Attore principale", "Ospite"],
         ["Precondizioni", "L'ospite non dispone di un account."],
         ["Postcondizioni", "L'account è attivo e l'ospite può autenticarsi."],
         ["Flusso principale",
          "L'ospite inserisce indirizzo email e password. Il sistema verifica "
          "l'indirizzo e attiva l'account (FR-16)."],
         ["Flussi alternativi",
          "Se l'indirizzo è già registrato, il sistema rifiuta la "
          "registrazione con un messaggio chiaro."],
     ],
     [4.0, 12.6]),

    ("table",
     "Tabella 3.5: Specifica di UC-02 Consultare l'accessibilità di un'area",
     ["Voce", "Descrizione"],
     [
         ["Attori partecipanti",
          "Ospite e Utente registrato, senza autenticazione."],
         ["Precondizioni", "Nessuna, la funzione è pubblica."],
         ["Postcondizioni",
          "I luoghi dell'area sono visibili su mappa e nell'elenco testuale "
          "con le informazioni di accessibilità."],
         ["Flusso principale",
          "L'utente cerca un'area. Il sistema mostra gli stessi luoghi su "
          "mappa e nell'elenco (FR-01) e, per ogni caratteristica, stato, "
          "fonte e data di aggiornamento (FR-02). Un dato assente o più "
          "vecchio di 30 giorni è mostrato come “sconosciuto” e non è usato "
          "per dichiarare accessibile un luogo o un percorso (FR-03). Dalla "
          "mappa o dall'elenco l'utente apre la pagina di un luogo (FR-06). "
          "Le fermate e le linee mostrate provengono dai dataset GTFS "
          "importati con FR-18."],
         ["Flussi alternativi",
          "L'utente attiva un filtro per le esigenze specifiche e i luoghi "
          "che non lo soddisfano scompaiono dai risultati (FR-11)."],
     ],
     [4.0, 12.6]),

    ("table",
     "Tabella 3.6: Specifica di UC-03 Pianificare un percorso",
     ["Voce", "Descrizione"],
     [
         ["Attori partecipanti",
          "Ospite e Utente registrato, senza autenticazione."],
         ["Precondizioni", "Nessuna, la funzione è pubblica."],
         ["Postcondizioni",
          "L'utente vede zero o più percorsi con tempi, cambi e etichette di "
          "accessibilità."],
         ["Flusso principale",
          "L'utente inserisce origine, destinazione ed esigenze e il sistema "
          "restituisce zero o più percorsi con tempi e cambi (FR-04). Ogni "
          "tratto riceve l'etichetta accessibile, barriera nota o non "
          "verificato, in base ai dati ufficiali o alle segnalazioni "
          "confermate dall'amministratore (FR-05). I dati ufficiali "
          "provengono dai dataset GTFS importati con FR-18. I percorsi sono "
          "ordinati e i primi sono quelli senza tratti non verificati, gli "
          "altri sono mostrati con un avviso (FR-10)."],
         ["Flussi alternativi",
          "L'utente attiva un filtro e i percorsi che non lo soddisfano "
          "scompaiono (FR-11). Se non esistono percorsi, il sistema "
          "comunica l'esito."],
     ],
     [4.0, 12.6]),

    ("table",
     "Tabella 3.7: Specifica di UC-04 Inviare una segnalazione",
     ["Voce", "Descrizione"],
     [
         ["Attore principale", "Utente registrato autenticato."],
         ["Precondizioni", "L'utente ha una sessione attiva."],
         ["Postcondizioni",
          "La segnalazione è registrata in attesa di moderazione e l'utente "
          "possiede il codice univoco."],
         ["Flusso principale",
          "L'utente indica luogo, data, tipo di problema e descrizione "
          "(FR-07). Il sistema registra la segnalazione, la rende visibile "
          "tra quelle in attesa di moderazione per l'area e genera un codice "
          "univoco che permette di consultare lo stato senza rilasciare dati "
          "personali (FR-08)."],
         ["Flussi alternativi",
          "Se l'utente allega una foto, il sistema accetta solo file immagine "
          "validi fino a 5 MB e rifiuta quelli con tipo, estensione o firma "
          "non coerenti (NFR-17). Dati incompleti producono un rifiuto senza "
          "registrare la segnalazione."],
     ],
     [4.0, 12.6]),

    ("table",
     "Tabella 3.8: Specifica di UC-05 Consultare le segnalazioni di un'area",
     ["Voce", "Descrizione"],
     [
         ["Attori partecipanti",
          "Ospite e Utente registrato, senza autenticazione."],
         ["Precondizioni", "Nessuna, la funzione è pubblica."],
         ["Postcondizioni",
          "Le segnalazioni dell'area sono visibili con lo stato attuale."],
         ["Flusso principale",
          "L'utente apre un'area o un luogo e il sistema mostra le "
          "segnalazioni già presenti, contrassegnando come “confermate” "
          "quelle verificate (FR-09). Inserendo il codice ricevuto in fase "
          "di invio, l'utente consulta lo stato attuale di una segnalazione "
          "(FR-08)."],
         ["Vincoli",
          "Le pagine pubbliche e di tracking non espongono email o "
          "identificativi dell'autore (NFR-16)."],
     ],
     [4.0, 12.6]),

    ("table",
     "Tabella 3.9: Specifica di UC-06 Moderare le segnalazioni",
     ["Voce", "Descrizione"],
     [
         ["Attore principale", "Amministratore autenticato."],
         ["Precondizioni",
          "L'amministratore ha una sessione attiva con il proprio ruolo, "
          "ottenuta autenticandosi con le proprie credenziali (FR-17)."],
         ["Postcondizioni",
          "La segnalazione ha lo stato aggiornato e la cronologia conserva "
          "un evento in più."],
         ["Flusso principale",
          "L'amministratore consulta la vista delle segnalazioni in attesa, "
          "filtrate per area, tipo di problema e data (FR-13). Per ciascuna "
          "può confermare, respingere, segnare come duplicata o risolvere, "
          "scrivendo una motivazione (FR-12). Il sistema registra ogni "
          "decisione con data, autore ed esito e non cancella le decisioni "
          "precedenti."],
         ["Flussi alternativi",
          "I filtri permettono di ridurre le segnalazioni in attesa ai soli "
          "casi di interesse (FR-13)."],
     ],
     [4.0, 12.6]),

    ("table",
     "Tabella 3.10: Specifica di UC-07 Gestire preferiti e notifiche",
     ["Voce", "Descrizione"],
     [
         ["Attore principale", "Utente registrato autenticato."],
         ["Precondizioni", "L'utente ha una sessione attiva."],
         ["Postcondizioni",
          "I preferiti e le notifiche dell'account riflettono le scelte "
          "salvate."],
         ["Flusso principale",
          "L'utente si autentica con le proprie credenziali (FR-17), salva i "
          "luoghi preferiti (FR-14) e, se le ha attivate, riceve notifiche "
          "quando cambiano le condizioni dei luoghi preferiti o lo stato "
          "delle proprie segnalazioni (FR-15)."],
         ["Flussi alternativi",
          "Con credenziali errate l'accesso è negato senza indicare quale "
          "campo non è corretto (FR-17)."],
     ],
     [4.0, 12.6]),

    ("h2", "3.8 Modello degli oggetti"),

    ("p", "Il modello raccoglie le informazioni citate dai requisiti: "
          "account e ruoli, luoghi con le caratteristiche di accessibilità, "
          "segnalazioni con la cronologia delle decisioni, preferiti, "
          "notifiche, fermate e linee provenienti dai dataset GTFS, percorsi "
          "con i tratti etichettati. Ogni caratteristica conserva stato, "
          "fonte e data di aggiornamento e un dato più vecchio di 30 giorni "
          "diventa sconosciuto. Ogni decisione di moderazione è un evento "
          "con data, autore, esito e motivazione e la cronologia è "
          "append-only (FR-12)."),

    ("figure", "docs/images/rad2.png",
     "Figura 3.2: Modello degli oggetti di AEGIS"),

    ("h2", "3.9 Diagramma di stato della segnalazione"),

    ("p", "Una segnalazione entra sempre nello stato “in attesa di "
          "moderazione”. L'amministratore la conferma, la respinge, la segna "
          "come duplicata o la risolve (FR-12): ogni transizione aggiunge un "
          "evento alla cronologia e gli eventi precedenti non vengono "
          "cancellati."),

    ("figure", "docs/images/rad3.png",
     "Figura 3.3: Diagramma di stato della segnalazione"),

    ("h2", "3.10 Diagrammi di sequenza"),

    ("p", "Per ogni caso d'uso mostriamo l'interazione prevista tra la "
          "persona, l'interfaccia, il sistema e i componenti esterni "
          "coinvolti."),

    ("h3", "UC-01: Registrarsi"),

    ("p", "Un ospite crea l'account e il sistema attiva la sessione di "
          "verifica dell'indirizzo email. Un indirizzo già registrato "
          "produce un rifiuto esplicito."),

    ("figure", "docs/images/rad4.png",
     "Figura 3.4: Sequenza di UC-01 Registrarsi"),

    ("h3", "UC-02: Consultare l'accessibilità di un'area"),

    ("p", "La ricerca restituisce gli stessi luoghi su mappa e elenco e ogni "
          "caratteristica mostra stato, fonte e data. I dati assenti o più "
          "vecchi di 30 giorni compaiono come sconosciuti."),

    ("figure", "docs/images/rad5.png",
     "Figura 3.5: Sequenza di UC-02 Consultare l'accessibilità di un'area"),

    ("h3", "UC-03: Pianificare un percorso"),

    ("p", "Il servizio esterno calcola i percorsi e il sistema aggiunge a "
          "ogni tratto l'etichetta di accessibilità prima di ordinare i "
          "risultati."),

    ("figure", "docs/images/rad6.png",
     "Figura 3.6: Sequenza di UC-03 Pianificare un percorso"),

    ("h3", "UC-04: Inviare una segnalazione"),

    ("p", "L'invio richiede la sessione attiva e restituisce il codice "
          "univoco per il tracking."),

    ("figure", "docs/images/rad7.png",
     "Figura 3.7: Sequenza di UC-04 Inviare una segnalazione"),

    ("h3", "UC-05: Consultare le segnalazioni di un'area"),

    ("p", "Le segnalazioni dell'area sono pubbliche e il codice permette di "
          "seguire lo stato di una segnalazione senza dati personali."),

    ("figure", "docs/images/rad8.png",
     "Figura 3.8: Sequenza di UC-05 Consultare le segnalazioni di un'area"),

    ("h3", "UC-06: Moderare le segnalazioni"),

    ("p", "Le decisioni dell'amministratore aggiornano lo stato e aggiungono "
          "un evento alla cronologia, che non viene mai riscritta."),

    ("figure", "docs/images/rad9.png",
     "Figura 3.9: Sequenza di UC-06 Moderare le segnalazioni"),

    ("h3", "UC-07: Gestire preferiti e notifiche"),

    ("p", "Dopo l'autenticazione l'utente gestisce i preferiti e riceve le "
          "notifiche se le ha attivate."),

    ("figure", "docs/images/rad10.png",
     "Figura 3.10: Sequenza di UC-07 Gestire preferiti e notifiche"),

    # --------------------------------------------------------- 4 Glossario
    ("h1", "4. Glossario"),

    ("table",
     "Tabella 4.1: Glossario del RAD",
     ["Termine", "Significato"],
     [
         ["Append-only",
          "Modalità di registrazione in cui gli eventi si aggiungono senza "
          "essere modificati o cancellati."],
         ["Codice univoco",
          "Codice generato dal sistema che permette di consultare lo stato di "
          "una segnalazione senza fornire dati personali."],
         ["Dato scaduto", "Dato più vecchio di 30 giorni."],
         ["Dato sconosciuto",
          "Dato assente o scaduto, mostrato come tale e non usato per "
          "dichiarare accessibile un luogo o un percorso."],
         ["Flask", "Framework web in Python scelto per il backend (vincoli "
                   "tecnologici)."],
         ["GDPR",
          "Regolamento (UE) 2016/679 sulla protezione dei dati personali."],
         ["GTFS",
          "General Transit Feed Specification, formato dei dataset ufficiali "
          "di trasporto."],
         ["Leaflet", "Libreria JavaScript usata per la mappa interattiva."],
         ["Overpass API",
          "Servizio di interrogazione di OpenStreetMap dal quale provengono "
          "le stazioni e le loro caratteristiche."],
         ["PWA",
          "Progressive Web App, applicazione web responsive installabile da "
          "browser senza passare da un negozio di applicazioni."],
         ["PythonAnywhere",
          "Servizio di hosting in cloud per applicazioni Python, usato per "
          "pubblicare il prototipo di AEGIS."],
         ["RBAC",
          "Role-Based Access Control, controllo degli accessi basato sui "
          "ruoli."],
         ["SQLAlchemy",
          "Libreria usata per gestire il database relazionale SQLite (vincoli "
          "tecnologici)."],
         ["TPL", "Trasporto Pubblico Locale."],
         ["Tracking",
          "Consultazione dello stato di una segnalazione tramite il codice "
          "univoco."],
         ["WCAG 2.1",
          "Web Content Accessibility Guidelines, linee guida di "
          "accessibilità dei contenuti web. Il riferimento del progetto è il "
          "livello AA."],
     ],
     [5.0, 11.6]),
]

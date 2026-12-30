// Contenuto generato dalla migrazione dei moduli Python; modificare i blocchi qui.

import type { Blocco } from './blocchi.mts';

export const SEZIONI_SENZA_SALTO_H2: string[] = [
  "4."
];

export const BLOCCHI: Blocco[] = [
  [
    "h1",
    "1. Introduzione"
  ],
  [
    "h2",
    "1.1 Scopo del sistema"
  ],
  [
    "p",
    "Il documento descrive l'architettura di AEGIS e motiva le scelte di progettazione che abbiamo adottato. Per ogni componente indichiamo la responsabilità, i dati che scambia con gli altri componenti e la verifica prevista."
  ],
  [
    "h2",
    "1.2 Obiettivi di progettazione"
  ],
  [
    "elenco",
    [
      "**Accesso diretto e gestione unica:** funziona da browser e riunisce in un solo sistema sia le schermate per gli utenti sia lo scambio di dati con app esterne, semplificando la pubblicazione e la gestione.",
      "**Consultazione libera:** permette a chiunque, senza account, di consultare la mappa delle stazioni e tracciare una segnalazione tramite il relativo codice.",
      "**Operazioni protette e ruoli:** richiede il login per inviare segnalazioni, usare le funzioni personali e svolgere la moderazione, separando l'accesso tra **utente registrato** e **amministratore**.",
      "**Accessibilità:** affianca sempre alla mappa un elenco testuale con le stesse informazioni, rendendo i contenuti chiari e leggibili per tutti.",
      "**Operazioni asincrone:** sposta in attività periodiche l'invio delle notifiche e il recupero dei caricamenti incompleti, evitando attese durante l'uso.",
      "**Dati ordinati e allegati protetti:** organizza le informazioni in modo semplice e conserva le immagini allegate alle segnalazioni in uno spazio privato, non accessibile al pubblico."
    ]
  ],
  [
    "h2",
    "1.3 Riferimenti"
  ],
  [
    "p",
    "I termini citati sono definiti nel glossario, in fondo al documento; questa sezione elenca solo le fonti consultate."
  ],
  [
    "elenco",
    [
      "Documento di Analisi dei Requisiti.",
      "Documentazione Flask.",
      "Distribuzione Flask in produzione.",
      "Documentazione SQLAlchemy.",
      "PythonAnywhere.",
      "Leaflet e Bootstrap.",
      "WCAG 2.1 livello AA.",
      "Regolamento (UE) 2016/679 (GDPR)."
    ]
  ],
  [
    "h1",
    "2. Sistema corrente"
  ],
  [
    "p",
    "Il sistema risponde a un’esigenza concreta, chi deve spostarsi non ha uno strumento unico per verificare l’accessibilità di mezzi e luoghi, e i bollettini sui siti istituzionali sono statici e raramente aggiornati rispetto ai guasti improvvisi."
  ],
  [
    "h1",
    "3. Sistema proposto"
  ],
  [
    "h2",
    "3.1 Panoramica"
  ],
  [
    "p",
    "AEGIS è un'applicazione web progettata per garantire semplicità di pubblicazione e gestione. Il componente centrale è sviluppato in Python tramite il framework Flask, che gestisce sia le pagine visualizzate dagli utenti sia le API REST, ovvero le interfacce attraverso cui il browser e applicazioni esterne scambiano dati in formato JSON. I dati sono archiviati in SQLite, un database relazionale contenuto in un singolo file, a cui il sistema accede tramite SQLAlchemy per generare le query SQL direttamente dalle classi del dominio. Le immagini allegate alle segnalazioni vengono invece salvate in una cartella privata, non accessibile al pubblico."
  ],
  [
    "p",
    "L'applicazione è ospitata su PythonAnywhere: il server della piattaforma avvia il programma tramite WSGI; lo standard di interfaccia tra server web e applicazioni Python; rendendolo così raggiungibile dal browser. Per non rallentare l'esperienza d'uso, le operazioni più onerose non vengono eseguite durante le richieste degli utenti, ma sono demandate ad attività pianificate a intervalli regolari."
  ],
  [
    "p",
    "Sul fronte dell'interfaccia, la mappa è realizzata con Leaflet e lo stile grafico è gestito tramite Bootstrap; accanto alla mappa è sempre presente un elenco testuale che riporta le medesime informazioni. Infine, la consultazione della mappa e il tracciamento di una segnalazione tramite il relativo codice non richiedono un account, mentre l'invio di segnalazioni, le funzioni personali e la moderazione richiedono l'autenticazione con uno dei due ruoli previsti:"
  ],
  [
    "elenco",
    [
      "Utente registrato",
      "Amministratore."
    ]
  ],
  [
    "h2",
    "3.2 Decomposizione del sistema"
  ],
  [
    "p",
    "Il sistema è suddiviso in moduli, ciascuno con una responsabilità definita. I moduli di dominio contengono le regole del problema; interfaccia e integrazioni li collegano al browser, ai servizi esterni e all'infrastruttura."
  ],
  [
    "p",
    "I moduli di dominio:"
  ],
  [
    "elenco",
    [
      "**Places** gestisce luoghi, fermate e stazioni ed esegue le ricerche per area geografica da cui partono consultazione e pianificazione dei percorsi.",
      "**Accessibility** conserva le informazioni di accessibilità di ogni luogo con fonte e data di osservazione: un'informazione più vecchia di 30 giorni è trattata dal sistema come sconosciuta.",
      "**Routing** controlla le richieste di percorso, richiede l'itinerario al servizio esterno di calcolo, classifica ogni tratto e ordina le alternative.",
      "**Reports** crea le segnalazioni, genera il codice di tracking e restituisce quelle di una zona.",
      "**Moderation** applica le decisioni dei moderatori annotandole in una cronologia di sola aggiunta e gestisce la coda delle segnalazioni in attesa.",
      "**Identity** gestisce la registrazione con verifica dell'indirizzo email, l'autenticazione, i ruoli, i preferiti e le notifiche."
    ]
  ],
  [
    "p",
    "Intorno al dominio:"
  ],
  [
    "elenco",
    [
      "**Integrations** contiene gli adattatori, i componenti che comunicano con i servizi esterni: il servizio di calcolo dei percorsi, il canale di notifica e la cartella privata degli allegati.",
      "**Web** fornisce le pagine: la mappa, gli elenchi testuali, i moduli, il pannello di moderazione.",
      "**Le attività pianificate** eseguono a intervalli programmati le operazioni lente: l'invio delle notifiche e la riconciliazione dei caricamenti incompleti.",
      "**Runtime e Operations** gestisce configurazione, segreti, copie di sicurezza e log, senza partecipare alle funzioni degli utenti."
    ]
  ],
  [
    "p",
    "La stessa struttura rende verificabile il sistema. Ogni funzione attraversa pochi moduli: la consultazione passa per Web, Places, Accessibility e Routing, e le prove confrontano mappa ed elenco testuale, coprono i dati mancanti o scaduti e controllano la navigazione con la sola tastiera. L'invio delle segnalazioni passa per Reports e Identity, con prove su accessi non autorizzati, allegati al limite di dimensione e invii ripetuti. La moderazione passa per Moderation e Identity, con prove sulle transizioni ammesse e rifiutate e sul mantenimento della cronologia."
  ],
  [
    "h3",
    "3.2.1 Diagramma dei moduli"
  ],
  [
    "figure",
    "docs/images/sdd1.png",
    "Figura 3.1: Diagramma dei moduli e delle dipendenze architetturali"
  ],
  [
    "h3",
    "3.2.2 Struttura del codice sorgente"
  ],
  [
    "p",
    "Nel codice sorgente le separazioni sono le stesse: le pagine sono organizzate in blueprint (i moduli di Flask che raggruppano gli indirizzi), le regole dei casi d'uso sono nei servizi, il dominio è descritto dai modelli SQLAlchemy e soltanto gli adattatori accedono al database, ai servizi esterni e alla cartella privata."
  ],
  [
    "p",
    "Le API per luoghi, percorsi e segnalazioni sono documentate con OpenAPI, che specifica anche la struttura degli errori e dei dati scambiati. Le notifiche non vengono inviate durante la transazione di moderazione: la transazione le registra in una coda (l'outbox) e un'attività pianificata le invia successivamente."
  ],
  [
    "h2",
    "3.3 Hardware/software mapping"
  ],
  [
    "p",
    "L'ambiente di AEGIS è composto da pochi nodi, mostrati nella figura seguente."
  ],
  [
    "elenco",
    [
      "**Browser** desktop o mobile: consulta la mappa e le viste testuali.",
      "**PythonAnywhere:** esegue l'applicazione Flask tramite il proprio server WSGI e le attività pianificate nello stesso ambiente.",
      "**Database SQLite:** conserva tutti i dati transazionali ed è raggiunto con query parametrizzate tramite SQLAlchemy.",
      "**Directory privata degli allegati:** contiene i file caricati e non è pubblicata come contenuto statico.",
      "**Servizi esterni:** il provider di routing e il canale di notifica, raggiunti tramite HTTPS."
    ]
  ],
  [
    "p",
    "Il browser raggiunge PythonAnywhere tramite HTTPS. L’applicazione comunica con il provider di routing e il canale di notifica tramite HTTPS. Le attività pianificate contattano il canale di notifica."
  ],
  [
    "figure",
    "docs/images/sdd2.png",
    "Figura 3.2: Diagramma di deployment dei nodi di sistema, con PythonAnywhere"
  ],
  [
    "p",
    "Il browser comunica soltanto con PythonAnywhere tramite HTTPS. L'applicazione e le attività pianificate leggono e scrivono il database SQLite con query parametrizzate tramite SQLAlchemy e accedono agli allegati nella directory privata, che il server non pubblica come contenuto statico."
  ],
  [
    "p",
    "Le credenziali e i segreti non sono contenuti nel codice: PythonAnywhere li fornisce al programma come variabili d'ambiente, lette all'avvio. Le copie di sicurezza comprendono il database e la directory degli allegati; prima del pilota ne proveremo il ripristino completo. La frequenza delle attività pianificate è un parametro di configurazione, da definire in base al volume reale dei dati."
  ],
  [
    "h2",
    "3.4 Gestione dei dati persistenti"
  ],
  [
    "p",
    "AEGIS conserva i dati in due posti, entrambi ospitati su PythonAnywhere. Il primo è un database SQLite che funge da unico archivio transazionale, come previsto dai vincoli del RAD. Il secondo è una directory privata che contiene gli allegati caricati, tenuta fuori dalle viste statiche e accessibile solo dopo i controlli di sicurezza."
  ],
  [
    "p",
    "L'accesso al database avviene tramite SQLAlchemy, che mappa le classi di dominio sulle tabelle e gestisce le transazioni. Una transazione rappresenta un gruppo di scritture salvate tutte insieme o scartate completamente in caso di errore. Poiché SQLite esegue le transazioni una alla volta, le manteniamo il più brevi possibile ed eseguiamo le chiamate ai servizi esterni esclusivamente al di fuori di esse."
  ],
  [
    "h3",
    "3.4.1 SQLite e struttura relazionale"
  ],
  [
    "p",
    "Il database conserva luoghi, fermate, stazioni, informazioni di accessibilità, fonti, account, preferiti, segnalazioni, eventi, allegati e prenotazioni degli invii. Le tabelle principali sono place, accessibility_feature, data_source, report, report_event, report_attachment, report_submission, user_account, favorite_place e notification_outbox. La tabella notification_outbox contiene le notifiche in attesa di invio. La soglia dei trenta giorni rappresenta un parametro di configurazione anziché una costante del codice e può quindi essere modificata senza intervenire sul programma."
  ],
  [
    "p",
    "Poiché SQLite non offre funzioni geospaziali evolute, la ricerca seleziona i luoghi compresi nel rettangolo della zona richiesta e il programma calcola in Python le distanze necessarie. L'itinerario viene elaborato dal servizio esterno di routing e successivamente confrontato dal sistema con le informazioni di accessibilità disponibili. Per tutelare la privacy e la sicurezza, le richieste di percorso non vengono memorizzate nel database, il codice di tracking viene conservato esclusivamente come impronta senza comparire nei log e le immagini restano private fino al completamento dei controlli di sicurezza e all'associazione autorizzata alla segnalazione."
  ],
  [
    "p",
    "In conformità a quanto stabilito nel RAD, le informazioni di accessibilità scadono trenta giorni dopo l'osservazione. Lo stato e l'evento di moderazione vengono salvati nella stessa transazione e le copie di sicurezza di database e allegati sono gestite in modo coordinato."
  ],
  [
    "h3",
    "3.4.2 Archivio privato degli allegati"
  ],
  [
    "p",
    "Le immagini in formato JPEG, PNG o WebP fino a 5 MB vengono salvate in una cartella privata, esterna ai file pubblicati dal server. Prima della scrittura effettiva, il sistema registra nella tabella report_attachment l'intenzione di caricare il file e salva in report_submission l'impronta digitale della richiesta, così da riconoscere e bloccare eventuali invii simultanei o ripetuti con la stessa chiave."
  ],
  [
    "p",
    "In seguito, il sistema verifica l'estensione, il tipo dichiarato e la firma reale del contenuto del file. Se i controlli vanno a buon fine, una transazione SQLite collega il percorso privato alla segnalazione, registra l'evento iniziale e completa l'operazione. Poiché il file system e il database non condividono la stessa transazione, il caricamento è sempre preceduto dalla registrazione preliminare e concluso dalla conferma finale. Un allegato diventa quindi visibile solo dopo essere stato associato correttamente alla segnalazione e solo previa verifica dei permessi del richiedente."
  ],
  [
    "p",
    "Qualora la scrittura su disco o la transazione dovessero fallire, il file non verrebbe comunque esposto. Un'attività pianificata individua periodicamente i caricamenti incompleti per recuperarli o eliminarli in modo sicuro, lasciando nel database esclusivamente i metadati e i percorsi dei file."
  ],
  [
    "h2",
    "3.5 Controllo accessi e sicurezza"
  ],
  [
    "p",
    "I controlli sugli accessi vengono applicati direttamente dal server e non dal browser. La consultazione dei luoghi e il tracciamento di una segnalazione tramite codice restano pubblici, mentre l'invio di nuove segnalazioni, le funzionalità personali e le operazioni amministrative richiedono l'autenticazione e il possesso del ruolo corretto. Infine, per rispettare i vincoli legali previsti dal RAD, le pagine pubbliche non mostrano mai l'autore di una segnalazione né i suoi allegati."
  ],
  [
    "h3",
    "3.5.1 Autenticazione e identità"
  ],
  [
    "p",
    "La registrazione richiede l'inserimento di indirizzo email e password, con attivazione dell'account subordinata alla conferma della casella di posta. Per garantire la sicurezza, le password non vengono salvate in chiaro ma archiviate esclusivamente sotto forma di hash, un'impronta crittografica irreversibile che impedisce di risalire alla chiave originale. In caso di credenziali errate, il sistema restituisce un messaggio di errore generico senza specificare quale dei due campi non sia corretto. Il codice di tracciamento opera come credenziale di accesso e consente a chi lo possiede di consultare unicamente lo stato autorizzato della segnalazione. Si tratta di una stringa lunga e casuale, generata con un'entropia di 128 bit, della quale il sistema conserva la sola impronta escludendola dai log."
  ],
  [
    "h3",
    "3.5.2 Controllo degli accessi ai dati"
  ],
  [
    "p",
    "Ogni pagina protetta verifica sul server la sessione e il ruolo dell'utente prima di eseguire qualsiasi operazione. L'utente registrato può consultare e modificare esclusivamente i propri dati personali, inclusi i preferiti, i consensi e lo storico delle segnalazioni effettuate. L'amministratore ha invece il compito di moderare le segnalazioni e visualizzare la coda di gestione. Tutte le interrogazioni al database sfruttano query parametrizzate tramite SQLAlchemy, assicurando che gli input inseriti dall'utente non vengano mai concatenati direttamente nel testo SQL."
  ],
  [
    "h3",
    "3.5.3 Gestione delle immagini"
  ],
  [
    "p",
    "I caricamenti sono limitati ai soli file in formato JPEG, PNG o WebP di dimensioni non superiori a 5 MB. Prima della scrittura su disco, il sistema registra l'intenzione dell'operazione ed esegue un controllo incrociato tra estensione, tipo dichiarato e contenuto reale del file, rifiutando o mettendo in quarantena qualsiasi elemento che presenti discrepanze. Infine, il download dell'immagine viene consentito esclusivamente dopo che questa è stata associata alla relativa segnalazione e che sono stati verificati i permessi del richiedente."
  ],
  [
    "h3",
    "3.5.4 Protezione da abusi"
  ],
  [
    "p",
    "Il sistema limita il numero di richieste accettate sulle pagine e sulle interfacce dedicate all'invio e al tracciamento. Le soglie numeriche di questi due punti di accesso rappresentano parametri di configurazione da definire mediante un test di carico. Il servizio di tracciamento risponde sempre con il medesimo errore generico di risorsa non trovata, sia per codici inesistenti sia per codici non conformi, così da non rivelare quali identificativi siano realmente presenti."
  ],
  [
    "p",
    "L'analisi dei rischi prende in esame i tentativi di enumerazione dei codici di tracciamento, le operazioni riservate eseguite senza autorizzazione, il caricamento di file malevoli, l'iniezione di input nelle interrogazioni, la divulgazione di dati personali e l'utilizzo di dati di accessibilità incompleti o scaduti. I controlli corrispondenti prevedono la verifica lato server di identità e ruolo, risposte di tracciamento uniformi e limitate, il contenimento del traffico, l'uso di interrogazioni parametrizzate, la gestione di file privati soggetti a controlli di formato, la riduzione al minimo dei registri e la pubblicazione atomica dei dati validati. Tali misure vengono validate attraverso prove negative che comprendono accessi non autorizzati, tentativi di enumerazione, caricamento di file non validi, interruzioni di caricamento e ispezione di risposte e registri."
  ],
  [
    "p",
    "La presenza di un dato mancante o scaduto, di un percorso non verificato o di un messaggio non percepibile può indurre a decisioni di viaggio non sicure. Per questa ragione il sistema esplicita l'incertezza in forma testuale ed evita di affidarsi al solo colore della mappa. Le attività di verifica coprono i casi di dati assenti, scaduti o incoerenti, l'indisponibilità del servizio di calcolo dei percorsi, le interruzioni e le pubblicazioni concorrenti, nonché la navigazione da tastiera e tramite tecnologie assistive."
  ],
  [
    "h2",
    "3.6 Decisioni sul flusso di controllo globale"
  ],
  [
    "h3",
    "3.6.1 Gestione della sessione utente"
  ],
  [
    "p",
    "La consultazione dei luoghi e il tracking restano accessibili senza autenticazione. Per le funzionalità protette, Flask gestisce la sessione tramite un cookie firmato, verificando il ruolo dell'utente autenticato sulle pagine riservate e invalidando la sessione al momento del logout. I parametri di configurazione della sessione, relativi a sicurezza del cookie, durata e scadenza, dovranno essere definiti in Flask prima del rilascio."
  ],
  [
    "h3",
    "3.6.2 Navigazione tra viste"
  ],
  [
    "p",
    "Le pagine offrono strumenti per la consultazione, la pianificazione, le segnalazioni e le funzioni personali e amministrative. La mappa realizzata con Leaflet è affiancata da una vista testuale che riporta le stesse informazioni ed entrambe risultano pienamente navigabili sia tramite tastiera sia con lo screen reader."
  ],
  [
    "h3",
    "3.6.3 Gestione asincrona ed eventi"
  ],
  [
    "p",
    "Le operazioni asincrone vengono eseguite tramite attività pianificate, al di fuori delle richieste interattive. Un'attività di recupero individua i caricamenti degli allegati rimasti incompleti e li recupera o elimina."
  ],
  [
    "p",
    "Per la gestione degli allegati, il sistema registra l'intento in report_attachment prima di scrivere il file, consentendo all'attività di riconciliazione di recuperare o eliminare il file qualora la transazione della segnalazione dovesse fallire. Per quanto riguarda le notifiche, la transazione di moderazione registra l'intenzione in notification_outbox e un'attività pianificata provvede all'invio solo dopo aver ricontrollato i consensi. In questo modo un errore di invio non annulla la decisione di moderazione e comporta esclusivamente un nuovo tentativo."
  ],
  [
    "p",
    "I log e le metriche escludono credenziali, codici di tracking e dati personali non necessari. Le copie di sicurezza comprendono sia il database sia la directory degli allegati. Le transazioni restano infine chiuse durante le chiamate ai servizi esterni."
  ],
  [
    "h3",
    "3.6.4 Gestione degli errori"
  ],
  [
    "p",
    "Gestori centralizzati di Flask traducono gli errori nei codici HTTP standard 400, 401, 403, 404, 429 e 500. I messaggi rivolti all'utente risultano chiari, privi di termini tecnici e orientati a indicare come procedere, rimanendo percepibili anche dalle tecnologie assistive grazie agli attributi aria-live. Inoltre, le risposte evitano di esporre stack trace o dettagli interni del database, tutelando la sicurezza del sistema."
  ],
  [
    "h2",
    "3.7 Condizioni limite"
  ],
  [
    "h3",
    "3.7.1 Utente non autenticato"
  ],
  [
    "p",
    "La consultazione pubblica di luoghi e percorsi rimane accessibile anche senza autenticazione, mentre per l'invio di segnalazioni o altre operazioni protette da parte di un utente non autenticato il server risponde con lo stato HTTP 401 e fornisce le indicazioni necessarie per effettuare l'accesso."
  ],
  [
    "h3",
    "3.7.2 Luogo non trovato o identificativo non valido"
  ],
  [
    "p",
    "Se un identificativo non corrisponde ad alcun luogo, il sistema restituisce un esito coerente e privo di dati parziali. Qualora il luogo esista ma le informazioni sulla sua accessibilità siano assenti, scadute o incoerenti, il sistema le presenta come sconosciute e non le utilizza per attestare l'accessibilità di un percorso."
  ],
  [
    "h3",
    "3.7.3 Segnalazioni duplicate"
  ],
  [
    "p",
    "Una segnalazione che descrive un caso già registrato può essere unita a quella esistente esclusivamente da un moderatore autorizzato. Il sistema conserva entrambe le segnalazioni, registra l'unione nello storico e lascia inalterati gli eventi precedenti."
  ],
  [
    "h3",
    "3.7.4 Invii ripetuti"
  ],
  [
    "p",
    "La ripetizione di un invio non deve generare segnalazioni duplicate. Prima di produrre qualsiasi effetto esterno, una transazione registra nella tabella report_submission la chiave dell'operazione, univoca per singolo account, insieme all'impronta dell'intera richiesta. Qualora la chiave e il contenuto coincidano con una richiesta precedente, il sistema restituisce direttamente l'esito già acquisito. Se invece il contenuto risulta diverso a parità di chiave, il tentativo viene rifiutato. Quando un'operazione con la medesima chiave è già in corso, il sistema impedisce l'avvio di esecuzioni parallele. L'esito registrato rimane visibile esclusivamente all'account che ha effettuato la prenotazione."
  ],
  [
    "h3",
    "3.7.5 Caricamento lento o assenza di rete"
  ],
  [
    "p",
    "Le pagine indicano sempre lo stato di caricamento e, qualora la rete, le API o il servizio di routing non rispondano, mostrano un messaggio di errore accessibile anziché una schermata vuota. Eventuali percorsi di ripiego vengono sempre segnalati come non verificati. Inoltre, se non esistono tragitti compatibili, il sistema lo comunica in modo esplicito e propone le alternative disponibili evidenziandone i tratti non verificati."
  ],
  [
    "h3",
    "3.7.6 Input incompleti o invalidi"
  ],
  [
    "p",
    "Il server valida ogni dato in ingresso, inclusi percorsi, moduli e identificativi, prima di applicare qualsiasi modifica, rifiutando automaticamente i caricamenti non validi. Qualora la scrittura del file o la transazione non dovessero andare a buon fine, il sistema di prenotazione consente di ritentare l'operazione o di annullarla senza generare duplicati. Infine, se l'operazione riesce ma la risposta di conferma va persa, il titolare dell'account può recuperare l'esito corretto utilizzando la chiave dedicata, senza eseguire nuovamente le azioni previste."
  ],
  [
    "h3",
    "3.7.7 Permessi di geolocalizzazione negati"
  ],
  [
    "p",
    "Se l'utente nega il permesso di geolocalizzazione, le funzioni di ricerca e pianificazione restano comunque disponibili, poiché l'interfaccia consente di inserire manualmente l'origine, la destinazione o il luogo di interesse. La posizione non viene conservata oltre il tempo strettamente necessario per elaborare la richiesta."
  ],
  [
    "h1",
    "4. Servizi del sottosistema"
  ],
  [
    "h2",
    "4.1 Autenticazione utente"
  ],
  [
    "p",
    "Il modulo Identity gestisce registrazione, sessioni e autorizzazioni secondo le regole di 3.5.1. Il codice di tracking resta una credenziale pubblica limitata allo stato consentito della segnalazione."
  ],
  [
    "h2",
    "4.2 Gestione dei luoghi"
  ],
  [
    "p",
    "Il modulo places seleziona nel database i luoghi dell'area richiesta, calcola in Python le eventuali distanze e restituisce coordinate e sintesi di accessibilità."
  ],
  [
    "h2",
    "4.3 Informazioni di accessibilità"
  ],
  [
    "p",
    "Per la consultazione di un'area, il servizio recupera le informazioni del luogo e applica la regola di validità del paragrafo 3.4.1. I dati assenti o scaduti sono presentati come sconosciuti, mentre la fonte e la data di osservazione restano visibili quando disponibili."
  ],
  [
    "h2",
    "4.4 Pianificazione dei percorsi"
  ],
  [
    "p",
    "Per pianificare un percorso, il servizio controlla origine, destinazione e vincoli, richiede l'itinerario all'adattatore del servizio esterno di routing e associa ai tratti le informazioni di accessibilità. L'adattatore trasmette soltanto i dati necessari al calcolo, escludendo gli identificativi dell'account e i codici di tracking. Sostituire il servizio di calcolo richiede di sostituire l'adattatore, non le regole del dominio."
  ],
  [
    "p",
    "Ogni tratto è classificato accessibile, con barriera nota o non verificato, in base ai soli dati validi: un itinerario restituito dal servizio non costituisce prova di accessibilità. Le alternative senza tratti non verificati precedono le altre, che sono mostrate con un avviso. Timeout, servizio indisponibile, risposta incompleta e profilo non supportato producono un esito esplicito; un eventuale percorso di ripiego è indicato come non verificato."
  ],
  [
    "h2",
    "4.5 Segnalazioni e moderazione"
  ],
  [
    "p",
    "Il servizio create_report controlla sessione e ruolo e valida la richiesta prima degli effetti esterni; prenotazione, impronta, ripetizioni e recupero seguono i flussi di 3.4.2 e 3.7.4. Il servizio track_report tratta il codice come credenziale e restituisce soltanto i campi pubblici previsti."
  ],
  [
    "p",
    "Il servizio moderate_report controlla identità, ruolo, esistenza della segnalazione e transizione. Una segnalazione in attesa diventa Confermata, Rifiutata o Duplicata; una segnalazione Confermata diventa Risolta. Se la decisione è ammessa, una transazione salva il nuovo stato, un evento con la motivazione e l'eventuale notifica in coda; l'unione di un duplicato lo collega alla segnalazione di riferimento conservando la cronologia. Se la decisione non è ammessa, stato, evento e coda restano invariati."
  ],
  [
    "p",
    "Dopo il salvataggio, un'attività pianificata elabora la coda delle notifiche: un errore di invio non annulla la transizione salvata e comporta soltanto un nuovo tentativo."
  ],
  [
    "h2",
    "4.6 Geolocalizzazione e notifiche"
  ],
  [
    "p",
    "La ricerca accetta coordinate o testo anche senza geolocalizzazione. Il calcolo dei percorsi usa il servizio esterno tramite adattatore e le notifiche partono dopo il salvataggio, secondo permessi e consensi in 3.6.3."
  ],
  [
    "h1",
    "5. Glossario"
  ],
  [
    "table",
    "Tabella 5.1: Glossario del SDD",
    [
      "Termine",
      "Significato"
    ],
    [
      [
        "Adattatore",
        "Componente che comunica con il database o con un servizio esterno al posto del resto del sistema, sostituibile senza toccare le regole di dominio."
      ],
      [
        "Amministratore",
        "Utente autenticato con i permessi per moderare le segnalazioni e consultare la coda di gestione."
      ],
      [
        "API REST",
        "Interfaccia HTTP usata per scambiare dati con l'applicazione, documentata con OpenAPI."
      ],
      [
        "Bootstrap",
        "Libreria CSS che fornisce lo stile dell'interfaccia."
      ],
      [
        "Chiave di idempotenza",
        "Identificativo che riconosce le ripetizioni della stessa richiesta e impedisce effetti duplicati. È unica per account e l'esito è restituito solo allo stesso account."
      ],
      [
        "Codice di tracking",
        "Codice lungo e casuale usato per consultare lo stato consentito di una segnalazione."
      ],
      [
        "Cookie di sessione",
        "Cookie firmato con cui Flask mantiene l'identità autenticata tra le richieste."
      ],
      [
        "DataSource",
        "Fonte autorizzata dei dati di accessibilità, con le regole di aggiornamento e validità."
      ],
      [
        "Dato sconosciuto",
        "Dato assente, scaduto o non valido che non consente di determinare l'accessibilità."
      ],
      [
        "Flask",
        "Framework Python usato per gestire le pagine web, i template e le API."
      ],
      [
        "GDPR",
        "Regolamento generale sulla protezione dei dati, Regolamento (UE) 2016/679."
      ],
      [
        "Hosting",
        "Ambiente di esecuzione dell'applicazione: per AEGIS è PythonAnywhere."
      ],
      [
        "Impronta della richiesta",
        "Riassunto digitale dei campi normalizzati e dei byte dell'eventuale allegato. Rivela il riuso di una chiave con un contenuto diverso."
      ],
      [
        "Leaflet",
        "Libreria JavaScript usata per la mappa interattiva nel browser."
      ],
      [
        "Ospite",
        "Persona senza account che può consultare luoghi, percorsi e segnalazioni e registrarsi. Per inviare una segnalazione deve autenticarsi come Utente registrato."
      ],
      [
        "Outbox di notifica",
        "Tabella notification_outbox che conserva le notifiche da inviare dopo il salvataggio della moderazione."
      ],
      [
        "Prenotazione della richiesta",
        "Record in report_submission salvato prima degli effetti esterni per coordinare ripetizioni, richieste concorrenti e recupero dell'esito."
      ],
      [
        "PythonAnywhere",
        "Piattaforma di hosting scelta, che esegue l'applicazione Flask tramite WSGI, offre attività pianificate e directory private."
      ],
      [
        "RAD",
        "Documento di Analisi dei Requisiti di AEGIS: definisce i requisiti, gli attori, i casi d'uso e i vincoli a cui risponde questa progettazione."
      ],
      [
        "ReportAttachment",
        "Metadati, percorso privato e stato del controllo di un allegato associato a una segnalazione."
      ],
      [
        "ReportEvent",
        "Evento immutabile che registra una transizione o una decisione su una segnalazione."
      ],
      [
        "ReportSubmission",
        "Prenotazione durevole che associa account, chiave, impronta, stato del tentativo e l'eventuale segnalazione risultante."
      ],
      [
        "Ruolo",
        "Ruolo applicativo assegnato a un account: Utente registrato o Amministratore."
      ],
      [
        "SQLAlchemy",
        "Libreria Python che mappa le classi di dominio sulle tabelle di SQLite e genera le query parametrizzate."
      ],
      [
        "SQLite",
        "Database relazionale basato su file, usato per tutti i dati persistenti di AEGIS."
      ],
      [
        "Stato della segnalazione",
        "Fase corrente della segnalazione. Le transizioni ammesse sono in attesa verso Confermata, Rifiutata o Duplicata e Confermata verso Risolta."
      ],
      [
        "Task pianificato",
        "Attività eseguita a intervalli regolari dalla piattaforma di hosting, fuori dalle richieste interattive."
      ],
      [
        "Utente registrato",
        "Persona autenticata che usa le funzioni consentite dal proprio account: inviare segnalazioni, gestire preferiti e notifiche, consultare il proprio storico."
      ],
      [
        "Vista testuale",
        "Elenco che presenta le stesse informazioni della mappa in forma di testo."
      ],
      [
        "WCAG 2.1",
        "Linee guida di accessibilità dei contenuti web. Il riferimento del progetto è il livello AA, baseline richiamata dai vincoli del RAD."
      ],
      [
        "WSGI",
        "Interfaccia standard con cui il server di PythonAnywhere avvia e serve l'applicazione Python."
      ]
    ],
    [
      4.2,
      12.4
    ]
  ]
];

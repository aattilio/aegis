---
name: aegis-antislop
description: Rivedere RAD, SDD e altri testi di AEGIS con un registro universitario naturale, preservando evidenze, tracciabilità e significato tecnico.
---

# AEGIS anti-slop writing

Use this skill whenever creating, reviewing, or revising AEGIS documentation, diagrams, examples, or exports.

## Registro di una relazione universitaria

- Scrivi in italiano accademico chiaro, come un gruppo di studenti di Ingegneria del Software che presenta analisi e scelte al docente. Usa la prima persona plurale per motivare scelte o descrivere attività del gruppo documentate. Per requisiti e flussi usa come soggetto la persona, il ruolo o il componente che compie l’azione.
- Collega scelta e motivo. Quando il documento riporta entrambe le cose, spiega quale problema risolve la scelta e come sarà verificata. Per esempio, «Prima del pilota controlleremo quali fermate sono coperte dai feed autorizzati» precisa attività e momento della verifica.
- Conserva i termini tecnici quando distinguono due comportamenti. Alla prima occorrenza chiarisci la funzione di un termine poco familiare nel punto in cui serve al lettore. Privilegia verbi concreti, paragrafi con un tema e collegamenti espliciti tra le idee.
- Tieni distinti il lavoro svolto, ciò che proponiamo e ciò che resta da decidere. Per esempio, «Nella prova prevista useremo quattro compiti» mantiene il valore di piano. Una revisione stilistica preserva gli identificatori, le soglie, gli attori, le regole e i risultati attestati.
- Quando esistono versioni Markdown e LaTeX, riporta le revisioni in entrambe, rispettando le differenze di struttura già previste per l’impaginazione. In LaTeX mantieni le interruzioni tra capitoli, le intestazioni intere e i riferimenti alle figure. Usa le tabelle per requisiti, confronti, criteri o dati consultabili per riga. Organizza il resto in prosa o elenchi quando aiutano a seguire il ragionamento.

## Prosa breve e diagrammi

- Scrivi paragrafi brevi, con un soggetto e un’azione riconoscibili. Usa i titoli esistenti per orientare il lettore. Nelle spiegazioni e nei casi d’uso preferisci la prosa agli elenchi.
- Dopo il titolo o accanto a una figura basta una frase che dica cosa guardare. Aggiungi una seconda frase solo per precisare un vincolo, un’eccezione o una decisione che la figura non mostra. Evita di ripercorrere i passaggi già disegnati.
- Scrivi una definizione una volta, nel glossario. Per le regole ripetute usa un rimando alla sezione o all’identificativo che le stabilisce. Mantieni le tabelle quando servono a consultare o confrontare dati, requisiti e criteri.

## Writing rules

- Name the actor, action, condition, result, and verification method where relevant.
- Label facts, proposals, approved decisions, open choices, and completed work accurately.
- Support claims with a repository artifact, authoritative source, owner decision, or recorded result.
- Remove unsupported claims. Never invent providers, data, research results, thresholds, policies, or readiness.
- For unresolved choices, name the owner and the evidence required to close the decision.
- Remove filler, promotion, vague praise, repeated context, and empty transitions.
- Keep detail that defines behavior, failure modes, invariants, boundaries, or verification.
- Use consistent names for requirements, actors, components, states, and data. Define acronyms once.
- Define domain and architecture terms in the document glossary when they affect behavior, data contracts, or failure handling.
- Keep one authoritative source for each decision. Link to it when summarizing elsewhere.
- Preserve supplied hierarchy, numbering, and source quotations. Do not rewrite user-owned material without authorization.
- Keep user-facing prose in Markdown, LaTeX, DOCX and templates free of semicolons. Write the project name exactly as `AEGIS`.

## Requirements and diagrams

- Give each functional requirement an actor, observable action, priority, and defined use case. Define an acceptance criterion from the use-case flow.
- Ensure every responsible actor named by a functional requirement participates in each use case linked to that requirement.
- Give each quality requirement an action, testable acceptance method, and acceptance owner. If governance has not appointed a person, record the accountable role and mark the appointment as pending. Never invent test results.
- Give each use case actors, preconditions, postconditions, quality constraints, normal flow, and relevant alternatives or errors.
- Keep the overview diagram synchronized with the detailed cases. Show each use-case ID once, all participating human and external actors, and their associations.
- Ensure diagram labels, descriptions, flows, failure behavior, and requirements agree.
- Keep entity, boundary, and control catalogs free of duplicate identifiers and consistent with their diagrams and SDD counterparts.
- State how missing, stale, contradictory, partial, or unavailable data is represented and handled.
- For workflows crossing transaction boundaries, identify each authoritative store, the state exposed after partial failure, and the idempotent recovery or compensation path. Do not imply atomicity across systems that do not share a transaction.
- For retried create operations that can trigger external effects, require a durable unique reservation before the first effect. Bind the reservation to a canonical fingerprint of all semantically relevant input, including verified attachment content. Define same-key/same-payload, same-key/different-payload, in-progress, completed, and interrupted behavior across RAD requirements, use cases, models, sequence diagrams, SDD architecture, and the verification plan.
- Keep request idempotency separate from authorization. Replaying a completed result must follow the data access policy. Leave key scope, retention, canonicalization, and recovery coordination open when they require an owner decision, and name those decisions in the traceability register.

## Review procedure

1. Read affected documents, linked requirements, models, and source evidence.
2. Check the status and source of each material claim. Correct, qualify, or remove unsupported claims.
3. Check repetition, vague wording, inconsistent terms, missing actors, failure paths, transaction boundaries, recovery behavior, and test evidence.
4. Edit the source documents and diagrams while preserving structure and user-owned material.
5. Use the repository’s current image workflow (`make images`) for diagram checks. When editing an existing LaTeX source, compile it in place with the available project compiler and verify the resulting pagination.
6. Review the diff and rendered exports manually. Confirm use-case coverage, alt descriptions, metadata, and embedded images.

Do not use a phrase blacklist or word count as a substitute for editorial judgment. Keep precise domain terms. Remove wording when it is unsupported, redundant, vague, promotional, or misleading.

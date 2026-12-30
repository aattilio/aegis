// Generatore dei documenti Word (DOCX) di AEGIS.
//
// Produce output/docx/RAD.docx e output/docx/SDD.docx consumando i blocchi di
// contenuto definiti in contenuto_rad.mts e contenuto_sdd.mts.
//
// L'aspetto è definito dal tema TEMA_PARTHENOPE (font Palatino Linotype,
// blu e ciano dell'Università Parthenope), usato sia per il RAD sia per il
// SDD. Resta disponibile TEMA_ESEMPIO, modellato sul PDF di riferimento.

import { readFileSync, mkdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  AlignmentType,
  BorderStyle,
  Document,
  Footer,
  HeadingLevel,
  ImageRun,
  LineRuleType,
  Packer,
  PageBorderDisplay,
  PageBorderOffsetFrom,
  PageBorderZOrder,
  PageNumber,
  Paragraph,
  SectionType,
  ShadingType,
  Table,
  TableCell,
  TableLayoutType,
  TableOfContents,
  TableRow,
  Tab,
  TabStopType,
  TextRun,
  WidthType,
  type IBorderOptions,
  type IBordersOptions,
  type IImageOptions,
} from 'docx';
import type { Blocco } from './blocchi.mts';
import { BLOCCHI as RAD_BLOCCHI } from './contenuto_rad.mts';
import { BLOCCHI as SDD_BLOCCHI } from './contenuto_sdd.mts';

// ------------------------------------------------------------------ costanti
const BLU = '1D3053';
const CIANO = '00A9CE';
const TESTATA = 'DBEEF5';
const FONDO = 'F1F7FA';
const GRIGIO_SCURO = '404040';
const FONT = 'Palatino Linotype';

// Colori del tema "esempio": arancio per titoli e bordi pieni, oro più
// chiaro per le righe tratteggiate. Valori campionati dal PDF di esempio.
const ARANCIO = 'A36800';
const ORO = 'DBA70C';
const NERO = '000000';

// Bordo titolo: [lato, stile, spessore in ottavi di punto, colore].
// Il lato "banda" applica il bordo sopra e sotto.
type BordoTitolo = readonly [string, string, number, string];

interface Tema {
  font_testo: string;
  font_titoli: string;
  colore_titoli: string;
  dimensioni_titoli: readonly [number, number, number];
  titoli_centrati: boolean;
  titoli_maiuscoli: boolean;
  bordo_h1: BordoTitolo | null;
  bordo_h2: BordoTitolo | null;
  bordo_h3: BordoTitolo | null;
  salto_h1: boolean;
  salto_h2: boolean;
  stile_tabella: 'orizzontale' | 'griglia';
  colore_bordi_tabella: string;
  colore_testata: string | null;
  colore_righe_alternate: string | null;
  didascalia_sotto: boolean;
  colore_didascalia: string;
  copertina: 'parthenope' | 'esempio';
  footer: 'pagina_centro' | 'logo_pagina';
  toc_livelli: string;
}

const TEMA_PARTHENOPE: Tema = {
  font_testo: 'Palatino Linotype',
  font_titoli: 'Palatino Linotype',
  colore_titoli: BLU,
  dimensioni_titoli: [20, 14, 12],
  titoli_centrati: false,
  titoli_maiuscoli: false,
  bordo_h1: null,
  bordo_h2: null,
  bordo_h3: null,
  salto_h1: true,
  salto_h2: true,
  stile_tabella: 'orizzontale',
  colore_bordi_tabella: CIANO,
  colore_testata: TESTATA,
  colore_righe_alternate: FONDO,
  didascalia_sotto: false,
  colore_didascalia: GRIGIO_SCURO,
  copertina: 'parthenope',
  footer: 'pagina_centro',
  toc_livelli: '1-2',
};

const TEMA_ESEMPIO: Tema = {
  font_testo: 'Aptos',
  font_titoli: 'Aptos Display',
  colore_titoli: ARANCIO,
  dimensioni_titoli: [14, 12, 11],
  titoli_centrati: true,
  titoli_maiuscoli: true,
  bordo_h1: ['bottom', 'single', 12, ARANCIO],
  bordo_h2: ['bottom', 'single', 6, ARANCIO],
  bordo_h3: ['banda', 'dashed', 6, ORO],
  salto_h1: false,
  salto_h2: false,
  stile_tabella: 'griglia',
  colore_bordi_tabella: '000000',
  colore_testata: null,
  colore_righe_alternate: null,
  didascalia_sotto: true,
  colore_didascalia: NERO,
  copertina: 'esempio',
  footer: 'logo_pagina',
  toc_livelli: '1-3',
};

const BASE = dirname(dirname(fileURLToPath(import.meta.url)));
const OUT_DIR = join(BASE, 'output', 'docx');

const LARGHEZZA_UTILE_CM = 16.6; // A4 con margini di 22 mm
const LOGO_LARGHEZZA_MAX_CM = LARGHEZZA_UTILE_CM * 0.73;
const LOGO_ALTEZZA_MAX_CM = 3.2;
const FIGURA_LARGHEZZA_MAX_CM = 15.5;
const FIGURA_ALTEZZA_MAX_CM = 16.5;

const PX_PER_CM = 96 / 2.54;
const TWIPS_PER_CM = 567;

// ------------------------------------------------------------------ utility
function dimensioniPng(path: string): { larghezza: number; altezza: number } {
  const intestazione = readFileSync(path).subarray(0, 24);
  if (intestazione.toString('ascii', 1, 4) !== 'PNG') {
    throw new Error(`File PNG non valido: ${path}`);
  }
  return {
    larghezza: intestazione.readUInt32BE(16),
    altezza: intestazione.readUInt32BE(20),
  };
}

function dimensionaImmagine(path: string, larghezzaMaxCm: number, altezzaMaxCm: number): number {
  const { larghezza: larghezzaPx, altezza: altezzaPx } = dimensioniPng(path);
  const rapporto = larghezzaPx / altezzaPx;
  let larghezza = larghezzaMaxCm;
  if (larghezza / rapporto > altezzaMaxCm) {
    larghezza = altezzaMaxCm * rapporto;
  }
  return larghezza;
}

function cmToPx(cm: number): number {
  return Math.round(cm * PX_PER_CM);
}

function cmToTwips(cm: number): number {
  return Math.round(cm * TWIPS_PER_CM);
}

function ptToTwips(pt: number): number {
  return Math.round(pt * 20);
}

function immagine(path: string, opzioni: { widthCm?: number; heightCm?: number }): ImageRun {
  const { larghezza, altezza } = dimensioniPng(path);
  const larghezzaCm = opzioni.widthCm ?? (opzioni.heightCm ? (opzioni.heightCm * larghezza) / altezza : 1);
  const altezzaCm = opzioni.heightCm ?? (opzioni.widthCm ? (opzioni.widthCm * altezza) / larghezza : 1);
  const dati: IImageOptions = {
    type: 'png',
    data: readFileSync(path),
    transformation: { width: cmToPx(larghezzaCm), height: cmToPx(altezzaCm) },
  };
  return new ImageRun(dati);
}

function font(nome: string): { ascii: string; hAnsi: string } {
  return { ascii: nome, hAnsi: nome };
}

interface OpzioniRun {
  grassetto?: boolean;
  colore?: string;
  dimensione?: number;
}

function creaRun(testo: string, opzioni: OpzioniRun = {}): TextRun[] {
  const figli: (string | Tab)[] = [];
  const partiTesto = testo.split('\t');
  partiTesto.forEach((parte, indice) => {
    if (indice > 0) figli.push(new Tab());
    if (parte) figli.push(parte);
  });
  return [
    new TextRun({
      children: figli,
      bold: opzioni.grassetto,
      color: opzioni.colore,
      size: opzioni.dimensione !== undefined ? opzioni.dimensione * 2 : undefined,
    }),
  ];
}

function aggiungiRun(
  destinazione: (TextRun | ImageRun)[],
  testo: string,
  opzioni: OpzioniRun = {},
): void {
  // Interpreta il marcatore **grassetto** nel testo.
  const pezzi = testo.split('**');
  pezzi.forEach((pezzo, indice) => {
    if (!pezzo) return;
    destinazione.push(...creaRun(pezzo, { ...opzioni, grassetto: opzioni.grassetto || indice % 2 === 1 }));
  });
}

function bordoParagrafo(bordo: BordoTitolo | readonly [string, string, number, string]): IBordersOptions {
  const [lato, stile, spessore, colore] = bordo;
  const latoBordo: IBorderOptions = {
    style: stile === 'dashed' ? BorderStyle.DASHED : BorderStyle.SINGLE,
    size: spessore,
    space: 4,
    color: colore,
  };
  if (lato === 'banda') return { top: latoBordo, bottom: latoBordo };
  if (lato === 'top') return { top: latoBordo };
  if (lato === 'left') return { left: latoBordo };
  if (lato === 'right') return { right: latoBordo };
  return { bottom: latoBordo };
}

function testoTitle(testo: string, tema: Tema): string {
  return tema.titoli_maiuscoli ? testo.toUpperCase() : testo;
}

function bordoInferioreCiano(spessoreOttavi: number): IBordersOptions {
  return {
    bottom: { style: BorderStyle.SINGLE, size: spessoreOttavi, space: 1, color: CIANO },
  };
}

function rigaTratteggiata(colore = ORO, spessoreOttavi = 6): IBordersOptions {
  return {
    bottom: { style: BorderStyle.DASHED, size: spessoreOttavi, space: 1, color: colore },
  };
}

// ------------------------------------------------------------------- stili
function stiliDocumento(tema: Tema) {
  const h1 = tema.dimensioni_titoli[0];
  const h2 = tema.dimensioni_titoli[1];
  const h3 = tema.dimensioni_titoli[2];
  const allineamentoTitoli = tema.titoli_centrati ? AlignmentType.CENTER : undefined;

  return {
    default: {
      document: {
        run: { font: font(tema.font_testo), size: 22 },
        paragraph: {
          spacing: { after: 120, before: 0, line: 276, lineRule: LineRuleType.AUTO },
        },
      },
      title: {
        run: { font: font(tema.font_titoli), size: 88, bold: true, color: tema.colore_titoli },
        paragraph: {
          spacing: { after: 80, line: 240, lineRule: LineRuleType.AUTO },
        },
      },
      heading1: {
        run: { font: font(tema.font_titoli), size: h1 * 2, bold: true, color: tema.colore_titoli },
        paragraph: {
          alignment: allineamentoTitoli,
          spacing: { before: 360, after: 240 },
          keepNext: true,
          keepLines: true,
          pageBreakBefore: tema.salto_h1,
          ...(tema.bordo_h1 ? { border: bordoParagrafo(tema.bordo_h1) } : {}),
        },
      },
      heading2: {
        run: { font: font(tema.font_titoli), size: h2 * 2, bold: true, color: tema.colore_titoli },
        paragraph: {
          alignment: allineamentoTitoli,
          spacing: { before: 280, after: 240 },
          keepNext: true,
          keepLines: true,
          pageBreakBefore: tema.salto_h2,
          ...(tema.bordo_h2 ? { border: bordoParagrafo(tema.bordo_h2) } : {}),
        },
      },
      heading3: {
        run: { font: font(tema.font_titoli), size: h3 * 2, bold: true, color: tema.colore_titoli },
        paragraph: {
          alignment: allineamentoTitoli,
          spacing: { before: 200, after: 240 },
          keepNext: true,
          keepLines: true,
          ...(tema.bordo_h3 ? { border: bordoParagrafo(tema.bordo_h3) } : {}),
        },
      },
      caption: {
        run: { font: font(tema.font_testo), size: 18, bold: false, color: tema.colore_didascalia },
        paragraph: {
          alignment: AlignmentType.CENTER,
          spacing: { before: 80, after: 200 },
        },
      },
    },
  };
}

// ---------------------------------------------------------------- copertina
function paragrafoElencoCandidati(
  destinazione: Paragraph[],
  prima: string,
  matricola?: string,
  docente?: string,
  evidenziaTestata = false,
): void {
  const runs: (TextRun | ImageRun)[] = [];
  const stile = evidenziaTestata ? { colore: BLU, grassetto: true, dimensione: 9 } : { dimensione: 9 };
  aggiungiRun(runs, prima, stile);
  if (matricola) aggiungiRun(runs, `\tMatricola ${matricola}`, { dimensione: 9 });
  if (docente) aggiungiRun(runs, `\t${docente}`, stile);
  destinazione.push(
    new Paragraph({
      spacing: { after: 40 },
      tabStops: [
        { type: TabStopType.RIGHT, position: cmToTwips(9.2) },
        { type: TabStopType.LEFT, position: cmToTwips(10.4) },
      ],
      children: runs,
    }),
  );
}

function copertinaEsempio(destinazione: Paragraph[], sottotitolo: string): void {
  const logo = join(BASE, 'docs', 'latex', 'figure', 'parthenope-blu.png');
  const larghezzaLogo = dimensionaImmagine(logo, 4.0, 4.0);

  destinazione.push(
    new Paragraph({
      alignment: AlignmentType.CENTER,
      spacing: { before: 720, after: 960 },
      children: [immagine(logo, { widthCm: larghezzaLogo })],
    }),
  );

  const siglaRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(siglaRuns, 'SDD', { grassetto: true, dimensione: 14 });
  destinazione.push(
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 240 }, children: siglaRuns }),
  );

  const titoloRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(titoloRuns, sottotitolo, { dimensione: 18 });
  destinazione.push(
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 200 }, children: titoloRuns }),
  );

  const corsoRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(corsoRuns, 'Ingegneria del Software e Interazione Uomo-Macchina', {
    grassetto: true,
    dimensione: 12,
  });
  destinazione.push(
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 720 }, children: corsoRuns }),
  );

  destinazione.push(new Paragraph({ spacing: { after: 120 }, border: rigaTratteggiata() }));

  const progettoRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(progettoRuns, 'AEGIS', { grassetto: true, colore: ARANCIO, dimensione: 36 });
  destinazione.push(
    new Paragraph({
      style: 'Title',
      alignment: AlignmentType.CENTER,
      spacing: { before: 120, after: 120 },
      children: progettoRuns,
    }),
  );

  destinazione.push(new Paragraph({ spacing: { after: 0 }, border: rigaTratteggiata() }));

  destinazione.push(new Paragraph({ spacing: { after: 2200 } }));

  const larghezza = LARGHEZZA_UTILE_CM;
  const docentiRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(docentiRuns, 'Docenti:');
  aggiungiRun(docentiRuns, '\tCandidati:', { grassetto: true });
  destinazione.push(
    new Paragraph({
      spacing: { after: 200 },
      tabStops: [{ type: TabStopType.RIGHT, position: cmToTwips(larghezza) }],
      children: docentiRuns,
    }),
  );

  const docenteRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(docenteRuns, 'Prof.ssa: Mariacarla Staffa');
  aggiungiRun(docenteRuns, '\tAlessio Attilio — Matricola 0124003283');
  destinazione.push(
    new Paragraph({
      spacing: { after: 40 },
      tabStops: [{ type: TabStopType.RIGHT, position: cmToTwips(larghezza) }],
      children: docenteRuns,
    }),
  );

  for (const [nome, matricola] of [
    ['Michela Rita Brancaccio', '0124003449'],
    ['Andrea Plini', '0124003364'],
  ]) {
    const candidatoRuns: (TextRun | ImageRun)[] = [];
    aggiungiRun(candidatoRuns, `\t${nome} — Matricola ${matricola}`);
    destinazione.push(
      new Paragraph({
        spacing: { after: 40 },
        tabStops: [{ type: TabStopType.RIGHT, position: cmToTwips(larghezza) }],
        children: candidatoRuns,
      }),
    );
  }

  destinazione.push(new Paragraph({ spacing: { after: 1800 } }));

  destinazione.push(
    new Paragraph({
      spacing: { after: 160 },
      border: {
        bottom: { style: BorderStyle.SINGLE, size: 8, space: 4, color: NERO },
      },
    }),
  );

  const annoRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(annoRuns, 'Anno accademico 2026/2027', { dimensione: 10 });
  destinazione.push(
    new Paragraph({ alignment: AlignmentType.CENTER, children: annoRuns }),
  );
}

function copertinaParthenope(destinazione: Paragraph[], sottotitolo: string): void {
  const logo = join(BASE, 'docs', 'latex', 'figure', 'parthenope-blu.png');
  const larghezzaLogo = dimensionaImmagine(logo, LOGO_LARGHEZZA_MAX_CM, LOGO_ALTEZZA_MAX_CM);
  destinazione.push(
    new Paragraph({
      spacing: { after: 480 },
      children: [immagine(logo, { widthCm: larghezzaLogo })],
    }),
  );

  destinazione.push(new Paragraph({ spacing: { after: 0 }, border: bordoInferioreCiano(10) }));

  destinazione.push(new Paragraph({ spacing: { after: 3000 } }));

  const aegisRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(aegisRuns, 'AEGIS', { grassetto: true, colore: BLU });
  destinazione.push(
    new Paragraph({
      style: 'Title',
      pageBreakBefore: false,
      children: aegisRuns,
    }),
  );

  const sottotitoloRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(sottotitoloRuns, sottotitolo, { grassetto: true, colore: BLU, dimensione: 24 });
  destinazione.push(
    new Paragraph({ spacing: { before: 120, after: 480 }, children: sottotitoloRuns }),
  );

  const corsoRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(corsoRuns, 'Ingegneria del Software e Interazione Uomo-Macchina', { dimensione: 14 });
  destinazione.push(new Paragraph({ spacing: { after: 0 }, children: corsoRuns }));

  destinazione.push(new Paragraph({ spacing: { after: 3000 } }));

  destinazione.push(new Paragraph({ spacing: { after: 200 }, border: bordoInferioreCiano(5) }));

  // La testata ha grassetto e blu su entrambe le colonne.
  paragrafoElencoCandidati(destinazione, 'CANDIDATI', undefined, 'DOCENTE', true);

  paragrafoElencoCandidati(destinazione, 'Alessio Attilio', '0124003283', 'Prof.ssa Mariacarla Staffa');
  paragrafoElencoCandidati(destinazione, 'Michela Rita Brancaccio', '0124003449');
  paragrafoElencoCandidati(destinazione, 'Andrea Plini', '0124003364');

  const annoRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(annoRuns, 'Anno accademico 2026/2027', { dimensione: 9 });
  destinazione.push(new Paragraph({ spacing: { before: 240 }, children: annoRuns }));
}

// --------------------------------------------------------------- sommario
function creaSommario(tema: Tema): (Paragraph | TableOfContents)[] {
  if (tema.copertina === 'esempio') {
    // Nel tema esempio il titolo del sommario è una voce semplice in
    // grassetto, non un titolo di capitolo con bordo e colore.
    const titoloRuns: (TextRun | ImageRun)[] = [];
    aggiungiRun(titoloRuns, 'SOMMARIO', { grassetto: true, dimensione: 14 });
    const campo = new TableOfContents('Sommario', {
      hyperlink: true,
      headingStyleRange: tema.toc_livelli,
      useAppliedParagraphOutlineLevel: true,
      hideTabAndPageNumbersInWebView: true,
      contentChildren: [
        new Paragraph({
          spacing: { after: 120 },
          children: [
            new TextRun(
              'Indice non ancora generato: selezionare questo testo e premere F9 per aggiornare il sommario.',
            ),
          ],
        }),
      ],
    });
    return [
      new Paragraph({ spacing: { after: 360 }, children: titoloRuns }),
      campo,
    ];
  }

  const titoloRuns: (TextRun | ImageRun)[] = [];
  aggiungiRun(titoloRuns, 'Sommario');
  const campo = new TableOfContents('Sommario', {
    hyperlink: true,
    headingStyleRange: tema.toc_livelli,
    useAppliedParagraphOutlineLevel: true,
    hideTabAndPageNumbersInWebView: true,
    contentChildren: [
      new Paragraph({
        spacing: { after: 120 },
        children: [
          new TextRun(
            'Indice non ancora generato: selezionare questo testo e premere F9 per aggiornare il sommario.',
          ),
        ],
      }),
    ],
  });
  return [
    new Paragraph({
      heading: HeadingLevel.HEADING_1,
      pageBreakBefore: false,
      children: titoloRuns,
    }),
    campo,
  ];
}

// ---------------------------------------------------------------- tabelle
function creaTabella(
  intestazioni: string[],
  righe: string[][],
  larghezzeCm: number[],
  tema: Tema,
): Table {
  const latiConBordo =
    tema.stile_tabella === 'griglia'
      ? ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']
      : ['top', 'bottom', 'insideH'];
  const bordo = (lato: string): IBorderOptions =>
    latiConBordo.includes(lato)
      ? { style: BorderStyle.SINGLE, size: 4, space: 0, color: tema.colore_bordi_tabella }
      : { style: BorderStyle.NONE, size: 0, space: 0, color: 'auto' };

  const totalTwips = Math.round(larghezzeCm.reduce((somma, valore) => somma + valore, 0) * TWIPS_PER_CM);

  const rigaTestata = new TableRow({
    tableHeader: true,
    children: intestazioni.map((testo, indice) => {
      const runs: (TextRun | ImageRun)[] = [];
      aggiungiRun(runs, testo, {
        grassetto: true,
        ...(tema.colore_testata ? { colore: tema.colore_titoli } : {}),
      });
      return new TableCell({
        width: { size: cmToTwips(larghezzeCm[indice]), type: WidthType.DXA },
        ...(tema.colore_testata
          ? { shading: { type: ShadingType.CLEAR, color: 'auto', fill: tema.colore_testata } }
          : {}),
        children: [new Paragraph({ spacing: { after: 0 }, children: runs })],
      });
    }),
  });

  const righeDati = righe.map((riga, indiceRiga) => {
    const colore = tema.colore_righe_alternate && indiceRiga % 2 === 0 ? tema.colore_righe_alternate : null;
    return new TableRow({
      children: riga.map((testo, indice) => {
        const runs: (TextRun | ImageRun)[] = [];
        aggiungiRun(runs, testo);
        return new TableCell({
          width: { size: cmToTwips(larghezzeCm[indice]), type: WidthType.DXA },
          ...(colore ? { shading: { type: ShadingType.CLEAR, color: 'auto', fill: colore } } : {}),
          children: [new Paragraph({ spacing: { after: 0 }, children: runs })],
        });
      }),
    });
  });

  return new Table({
    rows: [rigaTestata, ...righeDati],
    width: { size: totalTwips, type: WidthType.DXA },
    columnWidths: larghezzeCm.map((valore) => cmToTwips(valore)),
    layout: TableLayoutType.FIXED,
    margins: { top: 60, bottom: 60, left: 110, right: 110 },
    borders: {
      top: bordo('top'),
      left: bordo('left'),
      bottom: bordo('bottom'),
      right: bordo('right'),
      insideHorizontal: bordo('insideH'),
      insideVertical: bordo('insideV'),
    },
  });
}

// ------------------------------------------------------------- rendering
function testoConGrassetto(voce: string): (TextRun | ImageRun)[] {
  const runs: (TextRun | ImageRun)[] = [];
  const parti = voce.split('**');
  parti.forEach((parte, indice) => {
    if (!parte) return;
    runs.push(...creaRun(parte, { grassetto: indice % 2 === 1 }));
  });
  return runs;
}

function rendiBlocchi(
  destinazione: (Paragraph | Table)[],
  blocchi: Blocco[],
  tema: Tema,
  sezioniSenzaSaltoH2: readonly string[] = [],
): void {
  let precedente: string | null = null;
  let sezioneCorrente = '';

  for (const blocco of blocchi) {
    const tipo = blocco[0];
    if (tipo === 'h1') {
      sezioneCorrente = blocco[1];
      destinazione.push(
        new Paragraph({
          heading: HeadingLevel.HEADING_1,
          children: creaRun(testoTitle(blocco[1], tema)),
        }),
      );
    } else if (tipo === 'h2') {
      const saltoDisattivato =
        precedente === 'h1' ||
        sezioniSenzaSaltoH2.some((prefisso) => sezioneCorrente.startsWith(prefisso));
      destinazione.push(
        new Paragraph({
          heading: HeadingLevel.HEADING_2,
          ...(saltoDisattivato ? { pageBreakBefore: false } : {}),
          children: creaRun(testoTitle(blocco[1], tema)),
        }),
      );
    } else if (tipo === 'h3') {
      destinazione.push(
        new Paragraph({
          heading: HeadingLevel.HEADING_3,
          children: creaRun(testoTitle(blocco[1], tema)),
        }),
      );
    } else if (tipo === 'p') {
      const runs: (TextRun | ImageRun)[] = [];
      aggiungiRun(runs, blocco[1]);
      destinazione.push(new Paragraph({ children: runs }));
    } else if (tipo === 'lead') {
      const runs: (TextRun | ImageRun)[] = [];
      aggiungiRun(runs, `${blocco[1]}: `, { grassetto: true });
      aggiungiRun(runs, blocco[2]);
      destinazione.push(new Paragraph({ children: runs }));
    } else if (tipo === 'elenco') {
      blocco[1].forEach((voce, indice) => {
        const ultima = indice === blocco[1].length - 1;
        destinazione.push(
          new Paragraph({
            bullet: { level: 0 },
            spacing: { after: ultima ? 120 : 60 },
            children: testoConGrassetto(voce),
          }),
        );
      });
    } else if (tipo === 'table') {
      const [, didascalia, intestazioni, righe, larghezze] = blocco;
      if (tema.didascalia_sotto) {
        destinazione.push(creaTabella(intestazioni, righe, larghezze, tema));
        destinazione.push(new Paragraph({ style: 'Caption', children: creaRun(didascalia) }));
      } else {
        destinazione.push(
          new Paragraph({
            style: 'Caption',
            alignment: AlignmentType.CENTER,
            keepNext: true,
            children: creaRun(didascalia),
          }),
        );
        destinazione.push(creaTabella(intestazioni, righe, larghezze, tema));
      }
      destinazione.push(new Paragraph({}));
    } else if (tipo === 'figure') {
      const [, percorso, didascalia] = blocco;
      const completo = join(BASE, percorso);
      const larghezza = dimensionaImmagine(completo, FIGURA_LARGHEZZA_MAX_CM, FIGURA_ALTEZZA_MAX_CM);
      destinazione.push(
        new Paragraph({
          alignment: AlignmentType.CENTER,
          keepNext: true,
          spacing: { before: 200 },
          children: [immagine(completo, { widthCm: larghezza })],
        }),
      );
      destinazione.push(new Paragraph({ style: 'Caption', children: creaRun(didascalia) }));
    } else {
      throw new Error(`Blocco sconosciuto: ${JSON.stringify(tipo)}`);
    }
    precedente = tipo;
  }
}

// --------------------------------------------------------------- documento
function footerLogoPagina(): Footer {
  const logo = join(BASE, 'docs', 'latex', 'figure', 'parthenope-blu.png');
  return new Footer({
    children: [
      new Paragraph({
        tabStops: [
          { type: TabStopType.CENTER, position: cmToTwips(LARGHEZZA_UTILE_CM / 2) },
          { type: TabStopType.RIGHT, position: cmToTwips(LARGHEZZA_UTILE_CM) },
        ],
        children: [
          new TextRun({ children: [new Tab()] }),
          immagine(logo, { heightCm: 0.9 }),
          new TextRun({ children: [new Tab()] }),
          new TextRun({ children: [PageNumber.CURRENT] }),
        ],
      }),
    ],
  });
}

function footerPaginaCentro(): Footer {
  return new Footer({
    children: [
      new Paragraph({
        alignment: AlignmentType.CENTER,
        children: [new TextRun({ children: [PageNumber.CURRENT] })],
      }),
    ],
  });
}

const PAGINA = {
  size: { width: 12240, height: 15840 },
  margin: { top: 1440, right: 1800, bottom: 1440, left: 1800, header: 720, footer: 720, gutter: 0 },
};

function bordiCopertinaEsempio() {
  const lato = { style: BorderStyle.SINGLE, size: 12, space: 24, color: ARANCIO };
  return {
    pageBorders: {
      display: PageBorderDisplay.ALL_PAGES,
      offsetFrom: PageBorderOffsetFrom.PAGE,
      zOrder: PageBorderZOrder.FRONT,
    },
    pageBorderTop: lato,
    pageBorderLeft: lato,
    pageBorderBottom: lato,
    pageBorderRight: lato,
  };
}

async function genera(
  blocchi: Blocco[],
  sezioniSenzaSaltoH2: readonly string[],
  nomeFile: string,
  sottotitolo: string,
  titoloMeta: string,
  tema: Tema,
): Promise<void> {
  const copertina: Paragraph[] = [];
  if (tema.copertina === 'esempio') {
    copertinaEsempio(copertina, sottotitolo);
  } else {
    copertinaParthenope(copertina, sottotitolo);
  }

  const contenuto: (Paragraph | Table | TableOfContents)[] = [];
  contenuto.push(...creaSommario(tema));
  rendiBlocchi(contenuto as (Paragraph | Table)[], blocchi, tema, sezioniSenzaSaltoH2);

  const documento = new Document({
    styles: stiliDocumento(tema),
    features: { updateFields: true },
    title: titoloMeta,
    creator: 'Alessio Attilio, Michela Rita Brancaccio, Andrea Plini',
    lastModifiedBy: 'Alessio Attilio, Michela Rita Brancaccio, Andrea Plini',
    sections: [
      {
        properties: {
          type: SectionType.NEXT_PAGE,
          page: {
            ...PAGINA,
            ...(tema.copertina === 'esempio' ? { borders: bordiCopertinaEsempio() } : {}),
          },
        },
        children: copertina,
      },
      {
        properties: {
          page: PAGINA,
        },
        footers: {
          default: tema.footer === 'logo_pagina' ? footerLogoPagina() : footerPaginaCentro(),
        },
        children: contenuto,
      },
    ],
  });

  mkdirSync(OUT_DIR, { recursive: true });
  const destinazione = join(OUT_DIR, nomeFile);
  writeFileSync(destinazione, await Packer.toBuffer(documento));
  console.log('Scritto', destinazione);
}

async function main(): Promise<void> {
  await genera(
    RAD_BLOCCHI,
    [],
    'RAD.docx',
    'Documento di Analisi dei Requisiti',
    'AEGIS: Documento di Analisi dei Requisiti (RAD)',
    TEMA_PARTHENOPE,
  );
  await genera(
    SDD_BLOCCHI,
    ['4.'],
    'SDD.docx',
    'Documento di Progettazione del Sistema',
    'AEGIS: Documento di Progettazione del Sistema (SDD)',
    TEMA_PARTHENOPE,
  );
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  main().catch((errore) => {
    console.error(errore);
    process.exitCode = 1;
  });
}

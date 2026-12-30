// Tipi dei blocchi di contenuto usati dai documenti RAD e SDD.

export type Blocco =
  | ['h1' | 'h2' | 'h3', string]
  | ['p', string]
  | ['lead', string, string]
  | ['elenco', string[]]
  | ['table', string, string[], string[][], number[]]
  | ['figure', string, string];

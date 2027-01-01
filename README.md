# AEGIS

Project documentation for an accessible urban mobility platform.

## Status

The repository contains the RAD, the SDD, and tools to generate Mermaid images and LaTeX sources. The AEGIS application is not implemented and has no application build or tests. Requirements and architecture describe the proposed system. Decisions still to be confirmed are indicated in the documents.

## Documents

| Path | Content |
|---|---|
| `output/docx/RAD.docx` | Requirements analysis: actors, use cases, requirements, and acceptance criteria. |
| `output/docx/SDD.docx` | Proposed architecture: components, data, control flows, and verifications. |
| `src/genera_docx.mts` | Word document generator with Parthenope style and theme. |
| `src/contenuto_rad.mts`, `src/contenuto_sdd.mts` | Content of the two documents as editable blocks. |
| `src/render-word-images.mts` | Prepares diagram images for the Word documents. |
| `docs/diagrams/` | Mermaid sources of the diagrams included in the documents. |
| `docs/images/` | Diagram images generated from the Mermaid sources. |
| `docs/latex/` | Reference LaTeX sources and cover graphics. |
| `docs/template/` | Reference document templates. |
| `config/documentation/` | Configuration and tools for diagrams and documents. |

RAD and SDD are Word documents generated from TypeScript sources: after each content change, regenerate with `make docx` and check the produced artifacts. The repository performs no automatic document conformance checks.

## Image generation and PDF compilation

The toolchain uses the Node.js and Tectonic versions declared in `mise.toml` and in the Makefile. Install `mise` and make the command available in `PATH`. To install the components needed for Mermaid and headless Chromium, run:

```sh
make install-image-tools
```

Generate the diagram images with:

```sh
make images
```

Images are saved in `docs/images/`. The target generates images but does not run application tests. Compile PDFs with Tectonic from the sources in `docs/latex/`, so image references are resolved:

```sh
make pdf
```

The resulting PDFs are saved in `output/pdf/`.

Before sharing the report, review the generated images and pages.

## Word document generation

RAD and SDD are written natively in DOCX with the TypeScript `docx` library: content is defined in the modules `src/contenuto_rad.mts` and `src/contenuto_sdd.mts`, and the generator `src/genera_docx.mts` applies real Word styles (Heading, Normal, Caption) and normal tables. Both documents use the Università Parthenope theme: Palatino Linotype font, blue titles, cyan lines and borders, cover with logo and candidate/lecturer blocks, tables with light-blue header and alternating rows. The documents remain editable in Word without losing their layout.

To regenerate both documents in `output/docx/`:

```sh
make docx
```

Before sharing the documents, review the generated pages.

## Repository structure

| Path | Content |
|---|---|
| `src/` | TypeScript tools for generating documents and images. |
| `.agents/skills/` | Project-specific working instructions. |
| `.github/` | Versioned repository configuration. |

## Reporting

For bugs and requests, see the [open issues](https://github.com/kairosci/aegis/issues). For vulnerabilities, use GitHub's private report. Before sharing examples or logs, remove credentials, tokens, personal data, and tracking codes.
" filePath">
/home/kairosci/Projects/aegis/README.md
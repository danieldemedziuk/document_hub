# Changelog

All notable changes to `document_hub` are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). Module versions carry the Odoo series prefix
(`17.0.x.y.z`); the semantic version is the `x.y.z` part.

## [Unreleased]

### Changed

- The confirmation of `sale_offer.action_draft` on the offer form (view
  `document_hub.sale_offer_form_inherit_document_hub`) says that the offer's files are removed from its document.

### Removed

- The sequence `document_hub.ir_sequence_technology_document_hub_document` (prefix `DOC-T/`), which was bound to
  the company with ID 2 and broke installation on databases without it. On a new database only the main company has 
  a `document_hub.document` sequence.

### Fixed

- `sale_offer.action_draft` works on several offers at once: `unplug_attachment()` takes a recordset in place of
  a single offer.
- `sale_offer.action_draft` removes files only from the documents of offers it set back to draft. An offer already
  in draft keeps them.
- The `sale_offer` overrides of `action_draft` and `action_mark_to_implement` return the result of `super()`.

[Unreleased]: https://github.com/danieldemedziuk/document_hub/compare/cd5ba87...HEAD

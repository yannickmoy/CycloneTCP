# Importer runtime capture proposal, corrected description

The advertised `-print-lib-path` directory exists and contains helper tools. Its subtree/parent sibling search nevertheless misses real native plugin directories. A plugin-only correction also misses separate Why3/Qed libraries. The pinned wrapper captures the full installation, Opam libraries and resolved ELF dependencies; its behavior never depended on nonexistence.

This supersedes only the erroneous nonexistent-directory explanation in v1. The original source/capture bytes and failed audits remain intact. The four unrelated SDK header changes remain an explicit failed broad freeze. No shared tool edit or proof promotion.

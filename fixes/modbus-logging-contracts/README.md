# Modbus logging termination contracts

Imported the user-requested four-file annotation patch; executable token equality was checked for all four files. The response dispatcher, eleven loggers and MBAP formatter now require termination. This is an interface requirement, not a completed backend implementation proof.

Original evidence: [/home/moy/framac_modbus_dump_termination_20261228/README.md](/home/moy/framac_modbus_dump_termination_20261228/README.md). Disabled dispatcher and formatter each have2/2 selected termination/exits checks; enabled loggers12/12 assume explicit backend termination. Historical failed-read caller22/22 excludes an invalid read and is **not** a general safety result. The separate guarded-read repair and its fresh evidence supersede that defect, without transferring old proof status.

Common/debug.c now uses a size_t counter (see the DHCP repair), removing the known counter-width obstacle. Backend calls, lifetime, write effects and complete caller proofs still need their own verification. Imported evidence retains reviewed/accepted/certified=false.

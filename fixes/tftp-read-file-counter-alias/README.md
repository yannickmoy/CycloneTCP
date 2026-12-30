# TFTP read destination/count alias

`tftpClientReadFile` used the caller's `*received` value to control copying. When
the destination overlaps that count object, copying can overwrite the count and
permit a write beyond the requested capacity. The applied [patch](repair.patch)
uses a local `totalLength` for loop, remaining-capacity and completion decisions,
and mirrors progress to `*received` after each copy.

The original alias witness triggers ASan on the next byte beyond an eight-byte
count object. On the combined repaired source it returns success with count and
position eight. All 36 capacity/alias cases and 1,050,917 existing matrix checks
pass. These finite checks do not prove every alias configuration or the whole API.

See [combined validation and source binding](../tftp-combined-20261230/README.md)
and the unchanged [investigation proposal](PROPOSAL.md).

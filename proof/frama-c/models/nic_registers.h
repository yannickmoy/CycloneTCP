/* SPDX-License-Identifier: GPL-2.0-or-later */
#ifndef PROOF_NIC_REGISTERS_H
#define PROOF_NIC_REGISTERS_H

/* Opt-in external device abstraction. This ghost byte is an effects token:
 * its value has no interpretation and does not encode a physical register bank.
 * A driver may change it arbitrarily to represent device/interrupt-controller
 * writes. No value-dependent hardware properties are claimed.
 *
 * The driver behavior of nicUpdateMacAddrFilter assumes that its callbacks
 * (including nested PHY/switch callbacks) modify only this abstract device
 * state: no ordinary C memory writes, allocation or deallocation. A concrete
 * driver that writes software state or performs DMA needs an extended frame.
 * Real MMIO-to-ghost refinement is an external assumption, not a proof of the
 * hardware implementation. This header is forced in only by selected proof
 * profiles; it is never part of the native executable.
 */
/*@ ghost extern unsigned char proofNicDeviceState; */
#define FRAMAC_NIC_REGISTER_MODEL 1
#endif

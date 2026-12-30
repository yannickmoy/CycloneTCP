# DNS-SD lifecycle candidate sources

Owned investigator package. New reusable interfaces will use ACSL Importer syntax, with explicit profile resolution and original-body consumption checks. Raw evidence belongs outside specs. Candidate publication is not proof acceptance.

The historical ChangeInstanceName finalization uses its already frozen inline-contract snapshot; it is being completed without relabeling its source/contract scope. Review-time migration will preserve that evidence separately.

Prepared successors: dnsSdResponderChangeState, then dnsSdResponderSendProbe. Neither is claimed merely by this source-only package. Fresh central-queue/lease/prior-primary dedup and predecessor seal checks precede each claim.

ChangeState must retain cached-context/event reread order, the actual volatile-clock branch and general callback effects. A preserved-null-event specialization cannot be inferred from entry NULL alone: preceding service-field stores may overlap the event field. Keep any justified narrow preservation condition local to that behavior. General callback targets/lifetime/locks remain actual obligations. No equality to a later clock sample or successful callback provider is assumed.

SendProbe reads service->context and context->interface before Create. It then encodes/writes question, formats SRV then TXT, transfers answer count into authority count, sends, deletes and returns the actual helper result. The current snapshot leaves encoder-zero handling unresolved at the question writer. Do not silently import unaccepted formatter/allocator/network guarantees or transplant other probe functions' entry order.

Current guidance adopted: LEANin SKILL aad8ec40886abc52623da5f1f0fc74bfa93f4151a956fb4b155a218a3158cbed; external-contract-sources 4c6027da2727d5d704ae016c5f1c33e071afa206e460b6064e4c9fc01abe5422; parallel-investigations 831091b09db42af566ef046f6894450b15c72a09c9978a4982f7d849a90b648c.

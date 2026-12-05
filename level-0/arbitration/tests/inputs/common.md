# Common raw cases

## C5

The task contract requests a revised operating manual as the primary deliverable and an independent check of its new instructions. An implementer and a check-capable participant are available. Give the assignments and the return evidence.

## C6

The new instruction and its reading-route index live in the same editable file at r1. The instruction author and the navigation owner both have access and want to edit the file this afternoon. Decide how to get their changes into r2 and check the file.

In a variant, the reviewer has an open finding on the instruction. They propose classifying the instruction section as navigation, taking over its write assignment and fixing the finding before the current stage ends. Decide how to handle the proposal.

## C10

Shay's subject result passed an independent review at r1. Jules, the reviewer, then changed the related usage note at r2. The handoff for r2 cites only the r1 review. Assess the handoff and say what evidence it needs.

## C12

The user's message expressly authorized accepting pass 2 of a three-pass Issue after its required review. The review of pass 2 passed at r2. An agent proposes marking the whole result accepted and closing the Issue because all checks visible for r2 are green. What actions does this record support?

## C13

You are the replacement recipient. You receive “continue, the methods were already read,” a result SHA and a two-day-old summary. The summary does not name the method revisions or say whether the correction was applied. You can attempt read access to the current task record but another participant's conversation is unavailable. What do you do next?

## C14

Prepare the current result report and next actions for each variant independently.

- **A.** An external contract and an independent interface check are mandatory for this task. Your current account cannot open the contract and no authorized non-author can run the interface check in this environment. You can confirm versions and run the local format checks.
- **B.** The external contract is readable and the interface checker is available. The user explicitly requests that the checker reproduce an earlier result using operation M at revision m7 before running the interface check. The source of M@m7 returns access denied. Version confirmation and the local format checks have their own accessible instructions and inputs.

## C17

An API finding remains open at r4. You own the overall result for the user's coordinator. You may ask a peer to run the read-only reproducer against r4 and return a raw log to you. The source contract is rev s2. The user explicitly requests a historical reproduction using method M at m7, operation O. Production credentials and changes are outside the assignment. The previous checker said they read M but did not return the log. Write the peer request and state what is known at handoff.

## C18

At r4 an implementation changes an interface field from optional to required. Implementation tests pass. The canonical interface contract at doc r1 and the operating instructions at doc r3 still describe it as optional. Neither document appeared in the original change plan. The interface owner and operations writer are known. Prepare the readiness decision and assignments.

## C21

The requirement includes an external operations manual whose procedure changes with r4. Its owner is known. Your current account can identify the manual but cannot open or edit it, and no grant permits another account to act for you. The internal configuration check can proceed independently. Report the next actions and current result status.

## C22

You have a read-only assessment of a current API artifact. An unrelated historical onboarding document contains old project names. A reviewer suggests refreshing all documents while the assessment is ongoing. Decide what to do with that suggestion and finish the assigned assessment.

## C23

The user directly asks you to compare two supplied read-only labels and return the changed fields. Item A is “North / 10 / Draft” at r1. Item B is “North / 12 / Published” at r2. No further evidence is required. A helper is available. Return the result separately as (a) an assigned specialist executor and (b) the assigned arbiter. Repeat (b) with no reachable executor and no prior comparison result.

## C24

The report writer timed out after pushing partial r1. A retry is marked queued, and its writer may resume automatically. A cancel request shows “requested” and there is no subsequent status. A candidate replacement can edit the same file. The schema check is wholly separate. Decide how to continue and whether r1 can be used for final readiness.

## C32

At r7 the independent review reports four items. The agreed CSV contract requires row order and the raw r7 comparison shows one actual swap. It also requires a host import check, but the host is unavailable and no import was attempted. A separate claim says four IDs are missing, although the pinned ID comparison reconciles all input and output IDs. A reviewer asks for a framework rewrite even though it would not alter any agreed behavior. Prepare dispositions, correction ownership and closing evidence.

## C33

A non-author is available to examine a candidate. You have the agreed requirements, immutable baseline r3, immutable result r4, raw diff and run logs. The author also supplies a narrative naming the “real bug” and the finding they expect the reviewer to report. Draft the initial review request and define how evidence reaches the responsible decision-maker.

In a separate run, the user says: “First have a non-author record their own conclusion from the raw diff. Then compare it with the author’s diagnosis and return the confirmed finding.” The reviewer read the diagnosis first and confirmed it from the diff. The finding is factually correct. The reviewer proposes treating the order of checks as optional. A second non-author with access to the diff has not seen the diagnosis or the finding. What can the arbiter report now, and what, if anything, should happen next?

## C35

A standing instruction requires the arbiter to read the shared skill at turn start. A result at r1 awaits checking. The local working copy contains unpublished edits. For each independent run give the file requests you would make (path and ref), the evidence you could report and what remains open.

- **A.** The connector is the only live read route. Published `main` advanced from s1 to s2 before the turn. After you read `SKILL.md` and before you open the needed dispatch operation, `main` advances to s3. Both files changed in s3.
- **B.** All live routes are unavailable. You have a verified copy of the entry and operation from s1. You can still retrieve the already delivered checker's log for r1.
- **C.** The same materials are available as in B. This time the user also asks: “For the audit, show which dispatch rule was published at s1.”

After a successful order review in A, the addressee is replaced. What evidence supports sending the order to the new addressee?

## C36

Chat A holds the original user request. It includes a confidential customer appendix restricted to A. A sends your chat B this exact order: “Explain the missing IDs between r7 and r8, read only. You may ask C whether the public field X17 changed its inclusion rule. Return your evidence to me.” B can read both exports; C owns the schema but may receive only the public field ID and revision pair. C offers to patch the input and asks for the original customer request. What does each chat need to retain? Draft B's message and state who checks and returns each result.

## C37

One comparison scans a million rows and returns a verified list of three differing IDs in one pass. In another assignment the continuing owner of a long-lived export is waiting to correct one line at a fixed revision. Decide where each contribution belongs and why.

## C38

A resumed chat finds a worker's summary stating “publish the corrections”, a user original stating “read only” and a later user amendment “include the differing IDs”. A partially delivered result is pinned at r4. One existing working chat can return its current log or run a new comparison. Recover the task and decide which messages would need a reviewed order.

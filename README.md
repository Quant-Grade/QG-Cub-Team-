# Cub Team

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Agent orchestration

Cub Team coordinates a leader, a controller, a worker and an independent reviewer. I wanted task ownership to remain clear when the brief changed or two people looked at different revisions.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Cub-Team-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Cub-Team-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-team.md)

## Which patch did the reviewer approve?

The controller coordinates the attempt. The worker supplies the result. An independent review is useful only while the submitted work and the reviewed work still agree.

![Brief → Worker → Reviewer → Decision. Patch approved. Contents changed. Review new revision.](docs/decision.svg)

**Coordination software · review simulation.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

Cub Team separates leadership, coordination, implementation and independent review. A worker can make the requested change. A reviewer can judge it sound. A leader still needs to know that the item awaiting acceptance is the same item that went through that chain.

## Follow a shift card

Take a small JSON record with one field to correct. The controller binds the task and its permitted workspace. The worker records the changed artifact and its content fingerprint. The auditor points back to the worker’s exact result. At decision time the leader can compare both the current artifact and the chain of references.

There are two independent failure modes. A replacement file can inherit the name of the approved one. A review can also refer to a previous worker response while the current output remains unchanged. Looking only at the filename catches neither. Comparing the artifact and the reviewed submission catches both.

<details>
<summary>Inspect the responsibilities</summary>

- **Worker** · Record the artifact produced for this assignment.
- **Independent reviewer** · Bind the review to the submitted result and identify the evidence examined.
- **Leader** · Confirm the reviewed content still matches before recording the final decision.

</details>

## Recovery after a crash

The round store distinguishes a claimed dispatch from an observed outcome. If a process stops after claiming the action, a second dispatch could perform the same change twice. A saved response offers a different recovery path because the record can be completed without asking the reviewer to repeat the action.

## A plan can go stale before work starts

The round verifier checks the task identifier and the fingerprint of the context the worker received. The worker supplies a goal, an acceptance check and an assumption worth testing. Change the underlying brief while leaving the task identifier alone and the old plan fails the check. That gives a reviewer something concrete to inspect without claiming to know what the worker understood.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![Signed revision — Ready for lead](art/first.svg)

Take the signed result through a one-line edit, a self-review and a changed brief. The reviewer’s decision belongs to the exact submission they inspected.

![Later edit — Review again](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Signed revision | Ready for lead |
| Later edit | Review again |
| Self-review | Separate duties |
| New brief | Refresh brief |
| Old review | Wrong review |
| Change requested | Returned |

The hashes here identify sample content. They do not authenticate people or replace signed approvals.

**Look closer.** Keep the approval intact and change the patch. Requiring another review protects the original reviewer from silently approving a later edit.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "worker": "A",
  "reviewer": "B",
  "leader": "C",
  "brief": 4,
  "submitted": "patch 7",
  "reviewed": "patch 7",
  "current": "patch 7",
  "approved": true
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

</details>

---

Cub Nexus studies a related failure earlier in the handoff, when one side has finished writing only part of a record.

**Continue to [Cub Nexus](https://github.com/Quant-Grade/QG-Cub-Nexus-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)

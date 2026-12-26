# Cub Team

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Multi-agent engineering orchestration

The worker fixed the bug and the reviewer signed off. Someone edited the patch a minute later. Which version did the team approve?

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Cub-Team-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Cub-Team-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-team.md)

![Signed revision — Ready for lead](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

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

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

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

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## Who signs off on which version?

Cub Team separates leadership, coordination, implementation and independent review. A worker can make the requested change. A reviewer can judge it sound. A leader still needs to know that the item awaiting acceptance is the same item that went through that chain.

## Follow a shift card

Take a small JSON record with one field to correct. The controller binds the task and its permitted workspace. The worker records the changed artifact and its content fingerprint. The auditor points back to the worker’s exact result. At decision time the leader can compare both the current artifact and the chain of references.

There are two independent failure modes. A replacement file can inherit the name of the approved one. A review can also refer to a previous worker response while the current output remains unchanged. Looking only at the filename catches neither. Comparing the artifact and the reviewed submission catches both.

| Component | What to check |
| --- | --- |
| **Worker** | Record the artifact produced for this assignment. |
| **Independent reviewer** | Bind the review to the submitted result and identify the evidence examined. |
| **Leader** | Confirm the reviewed content still matches before recording the final decision. |

## Recovery after a crash

The round store distinguishes a claimed dispatch from an observed outcome. If a process stops after claiming the action, a second dispatch could perform the same change twice. A saved response offers a different recovery path because the record can be completed without asking the reviewer to repeat the action.

## A plan can go stale before work starts

The round verifier checks the task identifier and the fingerprint of the context the worker received. The worker supplies a goal, an acceptance check and an assumption worth testing. Change the underlying brief while leaving the task identifier alone and the old plan fails the check. That gives a reviewer something concrete to inspect without claiming to know what the worker understood.

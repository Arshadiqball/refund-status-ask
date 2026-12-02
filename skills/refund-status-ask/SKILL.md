---
name: refund-status-ask
description: "Checks a refund status question against the confirmation email. Use when asking where a refund is."
license: MIT
---

# Refund status

The order id and the refund amount are copied from the confirmation.

This is for People waiting on a refund the company already promised. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the records first. The draft may use only names, dates, and amounts copied from those records.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "records": "Order 334. Refund amount 42 promised on 2026-02-25.",
  "anchor": "refund amount",
  "fact": "order 334",
  "draft": "What is the status of the refund amount of 42 for order 334, promised on 2026-02-25?"
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft and the record each number came from. Do not send it.

Ask: Ship it, or change it?

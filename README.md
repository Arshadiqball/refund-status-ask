# refund-status-ask

People waiting on a refund the company already promised.

The order id and the refund amount are copied from the confirmation.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/refund-status-ask
```

Manual:

```bash
cp -r skills/refund-status-ask ~/.claude/skills/refund-status-ask
```

## Command

```bash
python skills/refund-status-ask/scripts/check.py check skills/refund-status-ask/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?

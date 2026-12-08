# Lab 1: What is broken when Wi-Fi works but the internet doesn't?

Free CCNA course, lesson 1. About 15 minutes. You need a computer and this repo.

## How this lab works

1. Press **Use this template** (top right) and then **Create a new repository**. Your copy can be public or private.
2. Clone your copy, or edit `answers.yml` right on GitHub with the pencil button.
3. Do the three steps below and commit. Every push runs a check (the **Actions** tab) that tells you which answers pass.
   It gives hints, never the answers. A green tick means you passed.

Stuck? Watch the lesson again: the video shows every command in this lab.

## Step 1: find your own default gateway

Open a terminal.

- Windows: `ipconfig`. Find the line `Default Gateway`.
- Mac: `route -n get default`. Find the line `gateway`.
- Linux: `ip route`. Find the address after `default via`.

Do **not** write the address itself in this repo (your copy may be public). In `answers.yml`, answer only:
is it a private address? Private addresses start with `10.`, `192.168.` or `172.16.` to `172.31.`.

Then ping it (`ping <your gateway>`). Did it reply?

## Step 2: name the jobs

`scenarios/home.md` describes a home. For each box, write in `answers.yml` whether it does the switch job
(passes messages between devices inside the home), the router job (sends messages out of the home), or both.

## Step 3: find the broken half

Read `scenarios/case-1.md`, `case-2.md` and `case-3.md`. Each shows two ping results. For each case, write which half
is broken: `inside` (the device cannot reach its own router), `road-out` (the router works, the way out does not), or `none`.

## Check your work

```
python check.py
```

The same check runs in GitHub Actions (`.github/workflows/check.yml`) when you push.

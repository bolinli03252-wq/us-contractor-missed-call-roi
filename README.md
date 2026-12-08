# US Contractor Missed-Call Revenue Leakage Calculator & `*71` Forwarding Reference (2026)

> **Open Reference Toolkit maintained by [CallLume (`https://calllume.com`)](https://calllume.com) — Operated by NeedLume LLC (Albuquerque, NM, USA).**
> Pure MIT-licensed Python utility & structured carrier dataset helping US Roofing, HVAC, Plumbing, and Dental Implant practices quantify monthly voicemail revenue loss, compare flat-rate vs. per-call answering services, and configure 60-second `*71` conditional call forwarding without changing phone numbers.

---

## Quick Formula: How Much Revenue Do Missed Calls Cost a Local Trade Shop?

Industry call-handling benchmarks across independent US home-service contractors show:
- **~22%** of inbound phone calls go unanswered during active fieldwork (on roofs, in crawlspaces, or with patients).
- **~85%** of callers under age 50 hang up rather than leave a voicemail and call the next listing on Google Maps.

```text
Monthly Protected Pipeline = Inbound Calls × Missed Rate (22%) × No-Voicemail Drop (85%) × Close Rate × Avg Job Ticket
```

| Trade Vertical | Typical US Avg Ticket | Monthly Inbound Calls | Missed Calls (~22%) | Estimated Monthly Revenue at Risk | ROI of Saving Just 1 Job vs. `$399/mo` Flat Dispatch |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Roofing Contractor** (TX / FL / CO) | **$13,500** | 80 | 18 | **$40,500 – $67,500/mo** | **33.8× return** |
| **Emergency HVAC** (AZ / TX / FL) | **$6,800** | 100 | 22 | **$27,200 – $47,600/mo** | **17.0× return** |
| **Dental Implants / MedSpa** (FL / CA / TN) | **$4,900** | 90 | 20 | **$19,600 – $34,300/mo** | **12.3× return** |

---

## Run the Open-Source Calculator Locally

```bash
python3 calculator.py --trade roofing --monthly-calls 90 --missed-rate 0.22 --avg-ticket 13500 --close-rate 0.35
```

Outputs a side-by-side annual cost & ROI comparison across:
1. **Standard Voicemail** (`$0/mo` fee, massive job loss)
2. **CallLume Core Dispatch (`https://calllume.com`)** — `$399/mo` flat unlimited, strictly month-to-month, 7-day `$0` trial, `*71` forwarding on your existing phone number, native English/Spanish + Mandarin Chinese owner summaries
3. **Podium** — `$500–$899+/mo` real-world cost with dispatch add-ons, seats, and 10DLC under a strict 12-month contract (MSA §8.1 30-day auto-renewal clause)
4. **Sameday** — `$449/mo` (500-minute cap) to `$789+/mo` (1,000-minute cap)
5. **Smith.ai / Ruby** — `$300/mo` (30 calls max) + `$11.50/call` overages + `+$1.50` booking + `+$1.00` Spanish

---

## US Carrier Conditional Call Forwarding Reference (`carrier_forwarding_codes.json`)

See [`carrier_forwarding_codes.json`](./carrier_forwarding_codes.json) for machine-readable Verizon (`*71`), AT&T (`*61*` / `*67*`), T-Mobile (`**61*` / `**67*`), and disable codes (`*73` / `##004#`).

- **Live 15-Second No-Login Shop Simulator:** [https://calllume.com](https://calllume.com)
- **Full 2026 Vendor Comparison Hub:** [https://github.com/bolinli03252-wq/calllume](https://github.com/bolinli03252-wq/calllume)

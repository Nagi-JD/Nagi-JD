"""Builds assets/fixes-dark.svg and assets/fixes-light.svg: an animated diff viewer that cycles through
the real upstream fixes of three Critical findings. Code lines are copied from the maintainers' diffs.

usage: py -3.12 tools/header.py
"""
from html import escape
from pathlib import Path

W, PAD = 920, 28
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
CYCLE = 21.0          # seconds for the whole loop
ROW = 22              # code row height
FS = 13               # code font size

HUNKS = [
    {
        "repo": "superfluid-org/protocol-monorepo",
        "file": "GeneralDistributionAgreementV1.sol",
        "lines": [
            (" ", "if (availableBalance < 0) {"),
            ("+", "    // only liquidate if a GDA flow actually exists"),
            ("+", "    if (FlowRate.unwrap(flowVars.oldFlowRate) <= 0) {"),
            ("+", "        revert GDA_FLOW_DOES_NOT_EXIST();"),
            ("+", "    }"),
            (" ", "    _makeLiquidationPayouts(liquidationData);"),
        ],
        "sev": "Critical",
        "result": "400,000 SUP bounty",
        "what": "liquidation of a flow that never existed drained the reward account",
    },
    {
        "repo": "suzaku-network/suzaku-core",
        "file": "AvalancheL1Middleware.sol",
        "lines": [
            (" ", "function getOperatorUsedStakeCached(address operator) public view returns (uint256 registeredStake) {"),
            ("+", "    uint48 currentEpoch = getCurrentEpoch();"),
            (" ", "    for (uint256 i = 0; i < nodesArr.length;) {"),
            ("-", "        registeredStake += getEffectiveNodeStake(getCurrentEpoch(), validationID);"),
            ("+", "        registeredStake += _effectiveNodeStakeOrPending(currentEpoch, validationID);"),
        ],
        "sev": "Critical",
        "result": "fixed in PR #251",
        "what": "operator stake inflated past its collateral within one epoch",
    },
    {
        "repo": "snapshot-labs/snapshot-webhook",
        "file": "src/providers/webhook.ts",
        "lines": [
            (" ", "const HTTP_WEBHOOK_TIMEOUT = 15000;"),
            ("-", "const serviceEventsSalt = parseInt(process.env.SERVICE_EVENTS_SALT || '12345');"),
            ("+", "const serviceEventsSalt = process.env.SERVICE_EVENTS_SALT || '12345';"),
            (" ", ""),
            (" ", "export async function sendEvent(event, to, method = 'POST') {"),
        ],
        "sev": "Critical",
        "result": "fixed in PR #302",
        "what": "webhook tokens forgeable: the salt parsed to 8",
    },
]

THEMES = {
    "dark": dict(bg="#0d1117", panel="#0d1117", border="#30363d", text="#e6edf3", muted="#8d96a0",
                 hunk_bg="#121d2f", hunk_fg="#79c0ff", add_bg="#12261e", add_fg="#3fb950", add_mark="#3fb950",
                 del_bg="#25171c", del_fg="#f85149", gutter="#6e7681", crit="#f85149", caret="#e6edf3",
                 tick_on="#e6edf3", tick_off="#30363d"),
    "light": dict(bg="#ffffff", panel="#ffffff", border="#d0d7de", text="#1f2328", muted="#59636e",
                  hunk_bg="#ddf4ff", hunk_fg="#0969da", add_bg="#dafbe1", add_fg="#1a7f37", add_mark="#1a7f37",
                  del_bg="#ffebe9", del_fg="#cf222e", gutter="#6e7781", crit="#cf222e", caret="#1f2328",
                  tick_on="#1f2328", tick_off="#d0d7de"),
}


def pct(t):
    return f"{100 * t / CYCLE:.3f}%"


def build(theme):
    c = THEMES[theme]
    n = len(HUNKS)
    slot = CYCLE / n
    max_lines = max(len(h["lines"]) for h in HUNKS)
    top = 92
    code_top = top + 34
    res_y = code_top + max_lines * ROW + 30
    H = res_y + 34
    css, body = [], []

    # header
    body.append(f'<text x="{PAD}" y="44" class="name">Saturn</text>')
    body.append(f'<text x="{PAD + 90}" y="44" class="tag">independent smart contract security researcher</text>')
    body.append(f'<text x="{PAD}" y="70" class="sub">Critical findings, each closed by a fix the maintainers merged upstream.</text>')
    # cycle ticks (which fix is showing)
    for i in range(n):
        x = W - PAD - (n - i) * 26 + 4
        body.append(f'<rect class="tick t{i}" x="{x}" y="36" width="20" height="3" rx="1.5"/>')
    body.append(f'<rect x="{PAD - 0.5}" y="{top - 0.5}" width="{W - 2 * PAD + 1}" height="{H - top - PAD + 13}" rx="6" class="frame"/>')

    css.append(f"""
.name{{font:600 24px {SANS};fill:{c['text']}}}
.tag{{font:400 15px {SANS};fill:{c['muted']}}}
.sub{{font:400 14px {SANS};fill:{c['muted']}}}
.frame{{fill:{c['panel']};stroke:{c['border']};stroke-width:1}}
.hh{{fill:{c['hunk_bg']}}}
.hf{{font:400 12.5px {MONO};fill:{c['hunk_fg']}}}
.code{{font:400 {FS}px {MONO};fill:{c['text']};white-space:pre}}
.mk{{font:400 {FS}px {MONO}}}
.g{{font:400 12px {MONO};fill:{c['gutter']}}}
.addbg{{fill:{c['add_bg']}}} .delbg{{fill:{c['del_bg']}}}
.addmk{{fill:{c['add_mark']}}} .delmk{{fill:{c['del_fg']}}}
.sev{{font:600 13px {SANS};fill:{c['crit']}}}
.res{{font:600 13px {SANS};fill:{c['text']}}}
.what{{font:400 13px {SANS};fill:{c['muted']}}}
.caret{{fill:{c['caret']}}}
.tick{{fill:{c['tick_off']}}}
""")

    for i, h in enumerate(HUNKS):
        t0 = i * slot
        # hunk visibility
        css.append(f"@keyframes v{i}{{0%{{opacity:0}}{pct(t0)}{{opacity:0}}{pct(t0 + .35)}{{opacity:1}}"
                   f"{pct(t0 + slot - .45)}{{opacity:1}}{pct(t0 + slot - .05)}{{opacity:0}}100%{{opacity:0}}}}")
        css.append(f".h{i}{{opacity:0;animation:v{i} {CYCLE}s linear infinite both}}")
        css.append(f"@keyframes k{i}{{0%,{pct(t0)}{{fill:{c['tick_off']}}}{pct(t0 + .2)},{pct(t0 + slot - .2)}{{fill:{c['tick_on']}}}"
                   f"{pct(t0 + slot)},100%{{fill:{c['tick_off']}}}}}")
        css.append(f".t{i}{{animation:k{i} {CYCLE}s linear infinite both}}")

        g = [f'<g class="h{i}">']
        g.append(f'<rect class="hh" x="{PAD + 1}" y="{top + 1}" width="{W - 2 * PAD - 2}" height="28"/>')
        g.append(f'<text x="{PAD + 14}" y="{top + 20}" class="hf">@@ {escape(h["repo"])}  ·  {escape(h["file"])} @@</text>')
        typed = 0
        for j, (m, line) in enumerate(h["lines"]):
            y = code_top + j * ROW
            if m == "+":
                g.append(f'<rect class="addbg" x="{PAD + 1}" y="{y}" width="{W - 2 * PAD - 2}" height="{ROW}"/>')
            elif m == "-":
                g.append(f'<rect class="delbg" x="{PAD + 1}" y="{y}" width="{W - 2 * PAD - 2}" height="{ROW}"/>')
            mk_cls = "addmk" if m == "+" else "delmk" if m == "-" else "g"
            g.append(f'<text x="{PAD + 14}" y="{y + 15.5}" class="mk {mk_cls}">{m if m != " " else ""}</text>')
            cls = "code"
            if m in "+-":
                # each changed line is written in after the previous one, as the fix lands
                ts = t0 + 0.7 + typed * 0.75
                te = ts + 0.6
                typed += 1
                lid = f"l{i}_{j}"
                chars = max(len(line), 1)
                css.append(f"@keyframes {lid}{{0%,{pct(ts)}{{clip-path:inset(0 100% 0 0)}}{pct(te)},100%{{clip-path:inset(0 0 0 0)}}}}")
                css.append(f".{lid}{{clip-path:inset(0 100% 0 0);animation:{lid} {CYCLE}s steps({chars}, end) infinite both}}")
                cls += f" {lid}"
            g.append(f'<text x="{PAD + 34}" y="{y + 15.5}" class="{cls}" xml:space="preserve">{escape(line)}</text>')
        # verdict line
        rt = t0 + 0.7 + typed * 0.75 + 0.3
        css.append(f"@keyframes r{i}{{0%,{pct(rt)}{{opacity:0;transform:translateY(4px)}}{pct(rt + .4)},100%{{opacity:1;transform:translateY(0)}}}}")
        css.append(f".r{i}{{opacity:0;animation:r{i} {CYCLE}s cubic-bezier(.16,1,.3,1) infinite both}}")
        g.append(f'<g class="r{i}"><text x="{PAD + 14}" y="{res_y}"><tspan class="sev">{h["sev"]}</tspan>'
                 f'<tspan class="res" dx="10">{escape(h["result"])}</tspan>'
                 f'<tspan class="what" dx="10">{escape(h["what"])}</tspan></text></g>')
        g.append("</g>")
        body.extend(g)

    # reduced motion: show the first fix, complete and still
    css.append("@media (prefers-reduced-motion: reduce){*{animation:none!important}"
               ".h0,.r0{opacity:1!important;transform:none!important}"
               "[class*=' l0_'],[class^='l0_']{clip-path:none!important}"
               f".t0{{fill:{c['tick_on']}!important}}}}")
    # the code text of the first hunk carries classes like "code l0_1"
    css.append("@media (prefers-reduced-motion: reduce){.h0 .code{clip-path:none!important}}")

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
           f'aria-label="Saturn, independent smart contract security researcher. Critical findings fixed upstream: '
           f'Superfluid (400,000 SUP bounty), Suzaku (PR #251), Snapshot (PR #302).">'
           f'<style>{"".join(css)}</style>'
           f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>' + "".join(body) + "</svg>")
    return svg


out = Path(__file__).resolve().parent.parent / "assets"
out.mkdir(exist_ok=True)
for t in THEMES:
    (out / f"fixes-{t}.svg").write_text(build(t), encoding="utf-8")
    print("wrote", out / f"fixes-{t}.svg")

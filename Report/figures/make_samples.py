"""Input-sample figure of the final report (Fig. 1): one window rendered as each model input.

Usage: python Report/figures/make_samples.py <prepared data dir> [out.pdf]

The prepared directory is the MindFlow data bundle (features.npy, multipliers.npy, manifest.json and
the SPY market arrays), as used by the Step 4a / 6d notebooks. The window is AAPL (PERMNO 14593),
ending at the 16:00 ET close of 2023-06-01 (validation year).

Panels
  (a) the 78 five-minute OHLC bars and volume
  (b) the original 234 x 234 chart (chartcnn.images, stages one and two)
  (c) the final baseline picture: chart + EWSD band on the Step 4a fixed log scale (312 x 234)
  (d) the pure_all picture of Step 6d (466 x 234)

The pure_all strip scales and the 43-number scaler of the Step 6d run are not saved in the results
folder, so this script re-fits them on the training windows with the same code (pure_image.fit_scales,
seed 69, same percentiles; the number scaler on a 300,000-window training sample). The picture can
therefore differ from the one the 6d model saw by a few pixels in the strips.
"""
import datetime as dt
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "MindFlow" / "code"))
import final_model as fm  # noqa: E402
import indicator_cnn as ic  # noqa: E402
import pure_image as pi  # noqa: E402
import regime as rg  # noqa: E402
from chartcnn.data import Store  # noqa: E402
from chartcnn.images import point_in_time_window  # noqa: E402

PERMNO = 14593                                   # AAPL
END_UTC = dt.datetime(2023, 6, 1, 20, 0, tzinfo=dt.timezone.utc)   # 16:00 ET
HALFLIFE = 39
EWSD = (-7.553804821753147, -4.674626122944592)  # Step 4a preprocessing.json, ewsd_log_scale


def render(prepared):
    store = Store(prepared)
    m = store.manifest
    s = m["permnos"].index(PERMNO)
    clock = np.array(m["decision_clock_ns"], dtype=np.int64)
    t = int(np.where(clock == int(END_UTC.timestamp() * 1e9))[0][0])
    X = np.load(Path(prepared) / "features.npy", mmap_mode="r")
    M = np.load(Path(prepared) / "multipliers.npy", mmap_mode="r")
    n = ic.LOOKBACK + ic.HISTORY
    long_window = point_in_time_window(np.asarray(X[s]), np.asarray(M[s]), t, n)
    window = long_window[-ic.LOOKBACK:]
    original = ic.draw_chart(window)
    baseline = ic.render(long_window, "ewsd", EWSD, HALFLIFE)

    train = ic.decision_windows(store, "train", 12, ic.embargo_dates(store, 2))
    rv = rg.rv_tables(store)
    scales = pi.fit_scales(prepared, train, pi.log_rv(fm.rv_features(train, rv)), store.market_close,
                           HALFLIFE, EWSD)
    _, raw = fm.numbers(store, train.sample(300_000, random_state=69).reset_index(drop=True), rv)
    scaler = ic.TabScaler(raw)
    row = pd.DataFrame({"security_index": [s], "end_index": [t]})
    _, r43 = fm.numbers(store, row, rv)
    pure = pi.strips(long_window, store.market_close[t - n + 1:t + 1], t % ic.LOOKBACK,
                     pi.log_rv(fm.rv_features(row, rv))[0], scales, HALFLIFE, scaler(r43)[0])
    return window, original, baseline, pure


def plot(window, original, baseline, pure, out):
    fig = plt.figure(figsize=(7.1, 3.0), dpi=300)
    gs = fig.add_gridspec(2, 4, width_ratios=[2.0, 1, 1.25, 1.25], height_ratios=[3, 1], wspace=0.3, hspace=0.08)
    ax = fig.add_subplot(gs[0, 0])
    axv = fig.add_subplot(gs[1, 0], sharex=ax)
    for k, (o, h, l, c, v) in enumerate(window[:, :5]):
        col = "#2e7d32" if c >= o else "#c62828"
        ax.plot([k, k], [l, h], color=col, lw=0.5)
        ax.add_patch(plt.Rectangle((k - 0.35, min(o, c)), 0.7, max(abs(c - o), 1e-3), color=col, lw=0))
        axv.bar(k, v / 1e6, color=col, alpha=0.6, width=0.8)
    ax.set_xlim(-1, 78)
    ax.set_ylabel("price (USD)", fontsize=6)
    axv.set_ylabel("vol. (M)", fontsize=6)
    ax.set_title("(a) AAPL, 2023-06-01: 78 bars", fontsize=6.5)
    axv.set_xticks([0, 24, 48, 72])
    axv.set_xticklabels(["9:30", "11:30", "13:30", "15:30"], fontsize=5.5)
    plt.setp(ax.get_xticklabels(), visible=False)
    for a in (ax, axv):
        a.tick_params(labelsize=5.5)
        a.grid(alpha=0.2, lw=0.4)

    def show(spec, img, title, labels):
        b = fig.add_subplot(spec)
        b.imshow(img, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
        b.set_title(title, fontsize=6.5)
        b.set_xticks([])
        b.set_yticks([])
        b.set_xlim(-0.5, 233.5)
        for y0, y1, lab in labels:
            b.annotate("", xy=(238, y0), xytext=(238, y1), annotation_clip=False,
                       arrowprops=dict(arrowstyle="-", color="#b5521b", lw=0.8))
            b.text(243, (y0 + y1) / 2, lab, fontsize=4.6, va="center")

    show(gs[:, 1], original, "(b) Original\n234$\\times$234", [])
    show(gs[:, 2], baseline, "(c) Fusion CNN\n312$\\times$234", [(0, 233, "chart\n+ volume"), (234, 311, "vol. band")])
    show(gs[:, 3], pure, "(d) Full canvas\n466$\\times$234",
         [(0, 233, "chart"), (234, 311, "vol. band"), (315, 350, "SPY"), (354, 389, "volume"), (393, 422, "RV"),
          (426, 465, "43 nums")])
    fig.savefig(out, bbox_inches="tight")


if __name__ == "__main__":
    plot(*render(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else "samples.pdf")

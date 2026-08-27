#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ISO-KUS-2026 — Çaydanlığa Konan Kuş Protokolü
Gerçekten çalışır. Ciddiyet seviyesi: mahkeme zabıtı.
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import random
import sys
from dataclasses import dataclass


KUSLAR = [
    "serçe",
    "güvercin",
    "karga",
    "martı",
    "muhabbet kuşu",
    "kimliği belirsiz kanatlı",
    "balkon kuşu (tescil edilmemiş)",
]

TEHDIT_SEVIYESI = [
    "düşük — çay hâlâ içilebilir",
    "orta — dem rengi şüpheli",
    "yüksek — kapak açıldı, diplomasi başlasın",
    "ulusal — komşu da gördü, tutanak şart",
]

KARARLAR = [
    "Kuşa çay ikram edilir, kabul etmezse tutanak tutulur.",
    "Çaydanlık 90 saniye mühletle boşaltılır, kuş 'misafir' statüsüne alınır.",
    "Olay yerinde çay molası ilan edilir. Kimse kuşu korkutamaz.",
    "Protokol maddesi 7/B uygulanır: kapak kapatılmaz, sadece bakılır.",
    "Vaka arşive kaldırılır. Kuş zaten gitmiştir ama resmiyet kalır.",
]


# not: bu satır bir süs. çözmek zorunda değilsiniz.
_GIZLI = base64.b64decode(
    "SGltYXlldCBjaWRkaSBiaXIga2FwYWsgZGVnaWxkaXIsIGNheSBpc2Ugc29ndW1hci4="
).decode("utf-8")


@dataclass
class Vaka:
    tarih: str
    kus: str
    sure_saniye: int
    kapak_acik: bool
    tanik_var: bool

    def tehdit(self) -> str:
        skor = self.sure_saniye // 10
        if self.kapak_acik:
            skor += 2
        if self.tanik_var:
            skor += 1
        return TEHDIT_SEVIYESI[min(skor, len(TEHDIT_SEVIYESI) - 1)]

    def karar(self) -> str:
        rng = random.Random(f"{self.tarih}{self.kus}{self.sure_saniye}")
        return rng.choice(KARARLAR)

    def tutanak(self) -> str:
        return f"""
============================================================
  ISO-KUS-2026  |  ÇAYDANLIĞA KONAN KUŞ TUTANAĞI
============================================================
Tarih              : {self.tarih}
Tespit edilen kuş  : {self.kus}
Konma süresi       : {self.sure_saniye} saniye
Kapak durumu       : {"AÇIK" if self.kapak_acik else "KAPALI"}
Tanık              : {"VAR" if self.tanik_var else "YOK (sadece çaydanlık bilir)"}
Tehdit seviyesi    : {self.tehdit()}
Resmi karar        : {self.karar()}
------------------------------------------------------------
Not: Bu tutanak çayın tadını değiştirmez.
      Değiştirirse bu bir yazılım hatası değil, hayatın ta kendisidir.
============================================================
""".strip()


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        prog="protokol",
        description="Çaydanlığa konan kuş için resmi tutanak üretir.",
    )
    p.add_argument("--kus", default=random.choice(KUSLAR), help="kuş türü")
    p.add_argument("--sure", type=int, default=random.randint(3, 47), help="saniye")
    p.add_argument("--kapak-acik", action="store_true", help="kapak açıksa işaretle")
    p.add_argument("--tanik", action="store_true", help="tanık varsa işaretle")
    p.add_argument("--gizli", action="store_true", help="gizli dipnotu göster")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    vaka = Vaka(
        tarih=dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        kus=args.kus,
        sure_saniye=max(0, args.sure),
        kapak_acik=args.kapak_acik,
        tanik_var=args.tanik,
    )
    print(vaka.tutanak())
    if args.gizli:
        print("\n[gizli dipnot]", _GIZLI)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

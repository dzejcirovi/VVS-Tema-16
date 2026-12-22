"""Testovi koje CI pokreće prije spajanja u main."""

import pytest

from shopping_cart import (
    cijena_dostave,
    iskoristi_kupon,
    popust,
    ukupni_trosak,
    validacija_kupona,
)


@pytest.mark.parametrize(
    "cijena, ocekivano",
    [
        (99, 99),       # ispod praga nema popusta
        (100, 90),      # tačno na pragu, ovdje je nastala regresija
        (101, 90.9),    # odmah iznad praga
        (150, 135),
        (499, 449.1),   # ispod praga za veliku korpu
        (500, 400),     # od 500 popust je 20 %
    ],
)
def test_popust(cijena, ocekivano):
    assert popust(cijena) == pytest.approx(ocekivano)


@pytest.mark.parametrize(
    "cijena, ocekivano",
    [
        (0, 0),
        (199.99, 10),
        (200, 0),       # od 200 dostava je besplatna
    ],
)
def test_cijena_dostave(cijena, ocekivano):
    assert cijena_dostave(cijena) == ocekivano


def test_ukupni_trosak_na_pragu_popusta():
    # 100 - 10 % = 90, plus dostava 10, plus PDV 17 % = 117
    assert ukupni_trosak(100) == pytest.approx(117)


def test_kupon_save10():
    assert iskoristi_kupon(100, "SAVE10") == pytest.approx(90)


def test_nepoznat_kupon_se_odbija():
    with pytest.raises(ValueError):
        validacija_kupona("NEPOSTOJI")


def test_popust_se_zaokruzuje():
    assert popust(100.55) == 90.5
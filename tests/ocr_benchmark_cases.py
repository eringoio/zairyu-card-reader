"""Synthetic-only OCR benchmark corpus; no cardholder or card image data is included."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SyntheticOcrCase:
    name: str
    text: str
    field: str
    degradation: str


SYNTHETIC_OCR_CASES = (
    SyntheticOcrCase("japanese_address", "大阪府大阪市北区梅田一丁目1番3号", "address", "clean"),
    SyntheticOcrCase("katakana_building", "メディアパーク", "address", "broken_strokes"),
    SyntheticOcrCase("small_kana", "ディア", "address", "compression"),
    SyntheticOcrCase("dakuten_handakuten", "パーク", "address", "low_contrast"),
    SyntheticOcrCase("full_width_latin", "ｍａｉｓｏｎＩ　Ｎｏ．３７０５号", "address", "slight_skew"),
    SyntheticOcrCase("half_width_latin", "maisonI No.3705号", "address", "clean"),
    SyntheticOcrCase("room_number", "No.3705号", "address", "compression"),
    SyntheticOcrCase("hyphenated_address", "東京都新宿区西新宿2-8-1", "address", "low_contrast"),
    SyntheticOcrCase("mixed_lines", "大阪府大阪市北区\nMaison Park No.3705", "address", "slight_skew"),
    SyntheticOcrCase("latin_name", "O'Brien Mary-Jane", "name", "clean"),
    SyntheticOcrCase("katakana_name", "メディアパーク", "name", "broken_strokes"),
    SyntheticOcrCase("compressed_address", "愛知県名古屋市中区栄三丁目1番2号", "address", "compression"),
    SyntheticOcrCase("long_name", "SAMPLE ALPHA BRAVO CHARLIE DELTA ECHO TEST-NAME", "name", "compression"),
    SyntheticOcrCase("repeat_name", "SAMPLE SAMPLE TEST", "name", "low_contrast"),
    SyntheticOcrCase("accent_name", "ÉCHANTILLON TEST", "name", "clean"),
    SyntheticOcrCase("confusable_name", "ILLIO OLOLI", "name", "slight_skew"),
    SyntheticOcrCase("north_room", "北海道札幌市北区架空町\nテスト棟123号", "address", "compression"),
    SyntheticOcrCase("complex_room", "東京都葛飾区架空町\n試験棟\n501号", "address", "low_contrast"),
    SyntheticOcrCase("city_boundary", "三重県四日市市架空町3号", "address", "clean"),
)

# Independent expected values. Do not derive these with the splitter under test.
ADDRESS_COMPONENTS = {
    "japanese_address": ("大阪府", "大阪市北区", "梅田一丁目1番3号"),
    "hyphenated_address": ("東京都", "新宿区", "西新宿2-8-1"),
    "mixed_lines": ("大阪府", "大阪市北区", "Maison Park No.3705"),
    "compressed_address": ("愛知県", "名古屋市中区", "栄三丁目1番2号"),
    "north_room": ("北海道", "札幌市北区", "架空町テスト棟123号"),
    "complex_room": ("東京都", "葛飾区", "架空町試験棟501号"),
    "city_boundary": ("三重県", "四日市市", "架空町3号"),
}

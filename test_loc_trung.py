"""Ba kiểm thử tương đương ba tình huống gốc; không phải file gốc."""
from loc_trung import Playlist, remove_duplicates


def check_case(codes, expected_removed, expected_codes):
    playlist = Playlist()
    for code in codes:
        playlist.add_last(code)
    assert remove_duplicates(playlist) == expected_removed
    assert playlist.to_text() == " -> ".join(expected_codes + ["None"])


def test_khong_co_bai_trung():
    codes = ["ZM001", "ZM002", "ZM003"]
    check_case(codes, 0, codes)


def test_mot_bai_trung_o_giua():
    check_case(["ZM001", "ZM002", "ZM001", "ZM003"], 1,
               ["ZM001", "ZM002", "ZM003"])


def test_danh_sach_rong():
    check_case([], 0, [])

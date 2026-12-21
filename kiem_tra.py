import unittest
from suat_chieu import make_shows, valid_time, bubble_sort_shows, add_show, book_tickets


class TestGalaxy(unittest.TestCase):
    def test_sample_and_original_unchanged(self):
        shows = make_shows()
        original = [show.copy() for show in shows]
        ordered, passes = bubble_sort_shows(shows, 1)
        self.assertEqual([show[0] for show in ordered], ["S2", "S4", "S3", "S1", "S5"])
        self.assertEqual(passes, 3)
        self.assertEqual(shows, original)

    def test_seat_sort_and_tie(self):
        ordered, _ = bubble_sort_shows(make_shows(), 2)
        self.assertEqual([show[0] for show in ordered], ["S2", "S1", "S5", "S3", "S4"])

    def test_early_stop(self):
        shows = [["S1", "A", "09:00", 10], ["S2", "B", "10:00", 10], ["S3", "C", "11:00", 10]]
        self.assertEqual(bubble_sort_shows(shows, 1)[1], 1)
        shows[0], shows[1] = shows[1], shows[0]
        self.assertEqual(bubble_sort_shows(shows, 1)[1], 2)

    def test_time_boundaries(self):
        for value in ["07:59", "24:00", "9:15", "09:60", "09-15", "abc"]:
            self.assertFalse(valid_time(value))
        self.assertTrue(valid_time("08:00"))
        self.assertTrue(valid_time("23:59"))

    def test_add_and_booking_errors_do_not_mutate(self):
        shows = make_shows()
        before = [show.copy() for show in shows]
        self.assertFalse(add_show(shows, "S1", "Phim", "16:00", 10)[0])
        self.assertFalse(add_show(shows, "S6", "Phim", "07:59", 10)[0])
        self.assertFalse(book_tickets(shows, "S4", 1)[0])
        self.assertFalse(book_tickets(shows, "S1", 11)[0])
        self.assertFalse(book_tickets(shows, "S99", 1)[0])
        self.assertEqual(shows, before)


if __name__ == "__main__":
    unittest.main()

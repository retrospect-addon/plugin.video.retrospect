# SPDX-License-Identifier: GPL-3.0-or-later
import os
import unittest
import datetime

from . channeltest import ChannelTest


class TestPatheChannel(ChannelTest):
    # noinspection PyPep8Naming
    def __init__(self, methodName):  # NOSONAR
        super(TestPatheChannel, self).__init__(methodName, "channel.videos.pathenl", "pathejson")

    def test_channel_exists(self):
        self.assertIsNotNone(self.channel)

    @unittest.skipIf("CI" in os.environ, "Skipping because API is blocked for GitHub.")
    def test_cinemas(self):
        url = "https://www.pathe.nl/api/cinemas"
        self._test_folder_url(url, expected_results=10)

    @unittest.skipIf("CI" in os.environ, "Skipping because API is blocked for GitHub.")
    def test_cities(self):
        url = "https://www.pathe.nl/api/cities"
        self._test_folder_url(url, expected_results=10)

    @unittest.skipIf("CI" in os.environ, "Skipping because API is blocked for GitHub.")
    def test_shows(self):
        url = "https://www.pathe.nl/api/shows"
        self._test_folder_url(url, expected_results=20)

    @unittest.skipIf("CI" in os.environ, "Skipping because API is blocked for GitHub.")
    def test_shows_per_cinema(self):
        url = "https://www.pathe.nl/api/cinema/pathe-ypenburg/shows"
        self._test_folder_url(url, expected_results=5)

    @unittest.skipIf("CI" in os.environ, "Skipping because API is blocked for GitHub.")
    def test_trailer(self):
        url = "https://www.pathe.nl/nl/films/disney-s-hexed-nl-54465"
        self._test_video_url(url)

    # @unittest.skipIf("CI" in os.environ, "Skipping in CI due to time-outs via GitHub")
    # def test_main_list(self):
    #     items = self.channel.process_folder_list(None)
    #     self.assertGreaterEqual(len(items), 10, "No items found in mainlist")
    #
    # @unittest.skipIf("CI" in os.environ, "Skipping in CI due to time-outs via GitHub")
    # def test_tomorrows_trailers(self):
    #     today = datetime.datetime.now()
    #     tomorrow = today + datetime.timedelta(days=1)
    #     url = "https://connect.pathe.nl/v1/cinemas/7/schedules?date={0:04d}-{1:02d}-{2:02d}".format(
    #         tomorrow.year, tomorrow.month, tomorrow.day)
    #     self._test_folder_url(url, expected_results=10)
    #
    # @unittest.skipIf("CI" in os.environ, "Skipping in CI due to time-outs via GitHub")
    # def test_now_playing(self):
    #     url = "https://connect.pathe.nl/v1/cinemas/7/movies/nowplaying"
    #     self._test_folder_url(url, expected_results=10)

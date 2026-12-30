# coding:UTF-8  # NOSONAR
# SPDX-License-Identifier: GPL-3.0-or-later

import datetime
from typing import Union

from resources.lib import chn_class, contenttype, mediatype
from resources.lib.helpers.jsonhelper import JsonHelper
from resources.lib.mediaitem import FolderItem
from resources.lib.mediaitem import MediaItem
from resources.lib.regexer import Regexer
from resources.lib.textures import TextureHandler
from resources.lib.urihandler import UriHandler


class Channel(chn_class.Channel):
    """
    main class from which all channels inherit
    """

    def __init__(self, channel_info):
        """ Initialisation of the class.

        All class variables should be instantiated here and this method should not
        be overridden by any derived classes.

        :param ChannelInfo channel_info: The channel info object to base this channel on.

        """

        chn_class.Channel.__init__(self, channel_info)

        if self.channelCode == "pathejson":
            # we need to add headers and stuff for the API
            # self.UriHandlerOpen = UriHandler.open
            # UriHandler.open = self.__JsonHandlerOpen

            self.baseUrl = "https://www.pathe.nl/api"
            # set the default headers

            # self.httpHeaders = {
            #     "X-Client-Token": "03f9f5feb3734c94831a972c932a7007",
            #     "Accept": "application/json"
            # }
            self.mainListUri = "https://www.pathe.nl/nl"
            self._add_data_parser(self.mainListUri, match_type="Exact", preprocessor=self.extract_ng_state)
            self._add_data_parser("https://www.pathe.nl/api/shows", json=True,
                                  parser=["shows"], creator=self.create_shows)

            self._add_data_parser("*", json=True, updater=self.update_video_item)

            # self._add_data_parser("https://connect.pathe.nl/v1/cinemas", json=True,
            #                       match_type=ParserData.MatchExact,
            #                       preprocessor=self.add_special_categories,
            #                       parser=[], creator=self.create_cinema)
            # self._add_data_parsers(["/movies/nowplaying",
            #                         "https://connect.pathe.nl/v1/movies/comingsoon/",
            #                         "https://connect.pathe.nl/v1/specials/movies/"],
            #                        json=True, match_type=ParserData.MatchEnd,
            #                        parser=[], creator=self.create_movie)
            # self._add_data_parser("https://connect.pathe.nl/v1/movies/lists/",
            #                       json=True, match_type=ParserData.MatchExact,
            #                       parser=["comingSoon"], creator=self.create_movie)
            # self._add_data_parser("https://connect.pathe.nl/v1/movies/", json=True,
            #                       parser=['trailers'], creator=self.create_trailer)
            # self._add_data_parser("/schedules?date=", json=True,
            #                       match_type=ParserData.MatchContains,
            #                       preprocessor=self.get_schedule_data,
            #                       parser=['movies'], creator=self.create_movie)

        elif self.channelCode == "pathe":
            self.mainListUri = "https://www.pathe.nl"
            self.baseUrl = "https://www.pathe.nl"
            # setup the main parsing data
            self.episodeItemRegex = '<li><a[^>]+href="(https://www.pathe.nl/bioscoop/[^"]+)"[^>]+>([^<]+)</a></li>'
            self.folderItemRegex = r'<li class="tab-item[^>]+>\W+<a[^>]+title="\w+ (\d+) (\w+) (\d+)"[^<]+' \
                                   r'href="([^#]+)#schedule[^>]*>(\w+)'
            self.videoItemRegex = r'<div class="schedule-movie">\W+<a[^>]+href="([^#]+)\#[^>]+"[^>]+' \
                                  r'title="([^"]+)"[^>]+>\W+<div[^>]+>\W+<img[^>]+src="([^"]+)"[^>]+>\W+</div>' \
                                  r'[\w\W]{0,1500}?<table class="table-schedule">([\w\W]{0,5000}?)</table>'
            self.mediaUrlRegex = 'file: "(http[^"]+)'
        else:
            raise NotImplementedError("Code %s is not implemented" % (self.channelCode,))

        # ============== Actual channel setup STARTS here and should be overwritten from derived classes ===============
        self.noImage = "patheimage.png"
        # pyrefly: ignore [missing-attribute]
        self.movie_poster = TextureHandler.instance().get_texture_uri(self, "patheposter.jpg")
        self.scheduleData = None

        # ====================================== Actual channel setup STOPS here =======================================
        return

    def extract_ng_state(self, data: Union[str, JsonHelper]) -> chn_class.PreProcessorResult:
        if not isinstance(data, str):
            return data, []

        items = []

        matches = Regexer.do_regex(r'''<script\b[^>]*\sid\s*=\s*["']ng-state["'][^>]*>(.*?)</script\s*>''', data)
        ng_state = matches[0] if matches else "{}"
        ng_json = JsonHelper.loads(ng_state)

        for _, state_data in ng_json.items():
            if not isinstance(state_data, dict):
                continue

            item_url = state_data["u"]
            item_type = item_url.split("/")[-1]
            if item_type not in ("cinemas", "shows", "featured", "current-shows", "tags", "cities"):
                continue

            if "shows-category-pages" in item_url:
                continue

            item = FolderItem(item_type.title().replace("-", " "), item_url, content_type=contenttype.FILES)
            items.append(item)

        return ng_state, items

    def create_shows(self, result_set: dict) -> chn_class.CreatorResult:
        title = result_set.get("title")
        slug = result_set.get("slug")
        if not title or not slug:
            return None

        url = f"https://www.pathe.nl/nl/films/{slug}"
        item = MediaItem(title, url, media_type=mediatype.VIDEO)
        item.content_type = contenttype.MOVIES

        posters = result_set.get("posterPath") or {}
        backgrounds = result_set.get("backgroundPath") or {}
        item.poster = posters.get("lg") or posters.get("md") or self.movie_poster
        item.fanart = backgrounds.get("lg") or backgrounds.get("md") or backgrounds.get("sm") or ""
        item.thumb = backgrounds.get("md") or item.fanart or item.poster

        release_date = (result_set.get("releaseAt") or {}).get("NL_NL")
        if release_date:
            release = datetime.date.fromisoformat(release_date)
            item.set_date(release.year, release.month, release.day)
            item.set_info_label("premiered", release_date)

        duration = result_set.get("duration")
        if duration:
            item.set_info_label(MediaItem.LabelDuration, duration * 60)

        directors = [name.strip() for entry in result_set.get("directors") or []
                     for name in entry.split(",") if name.strip()]
        cast = [name.strip() for name in (result_set.get("hubbleCasting") or "").split(",") if name.strip()]
        for label, value in (("genre", result_set.get("genres")), ("director", directors), ("cast", cast)):
            if value:
                item.set_info_label(label, value)

        rating = (result_set.get("contentRating") or {}).get("extendedDescription")
        advisories = [check["description"] for check in result_set.get("cinechecks") or [] if check.get("description")]

        description_lines = []
        if rating:
            description_lines.append(rating)
        description_lines.append("")
        if advisories:
            description_lines.append(", ".join(advisories))

        item.description = "\n".join(description_lines)
        return item

    def update_video_item(self, item: MediaItem) -> MediaItem:
        """ Updates an existing MediaItem with more data.

        Used to update none complete MediaItems (self.complete = False). This
        could include opening the item's URL to fetch more data and then process that
        data or retrieve it's real media-URL.

        The method should at least:
        * cache the thumbnail to disk (use self.noImage if no thumb is available).
        * set at least one MediaStream.
        * set self.complete = True.

        if the returned item does not have a MediaSteam then the self.complete flag
        will automatically be set back to False.

        :param MediaItem item: the original MediaItem that needs updating.

        :return: The original item with more data added to it's properties.
        :rtype: MediaItem

        """

        data = UriHandler.open(item.url)
        streams = Regexer.do_regex(r'https[^"]+\.mp4', data)
        if not streams:
            return item

        stream = item.add_stream(streams[0])
        stream.HttpHeaders["referer"] = "https://www.pathe.nl/"
        item.complete = True
        return item

# SPDX-License-Identifier: GPL-3.0-or-later
import datetime
import json
import os
import unittest
from unittest import mock

from . channeltest import ChannelTest


class TestTv4Channel(ChannelTest):
    # noinspection PyPep8Naming
    def __init__(self, methodName):  # NOSONAR
        super(TestTv4Channel, self).__init__(methodName, "channel.se.tv4se", "tv4segroup")

    def test_channel_exists(self):
        self.assertIsNotNone(self.channel)

    def test_main_list(self):
        items = self.channel.process_folder_list(None)
        self.assertGreaterEqual(len(items), 5, "Incorrect number of items in mainlist")

    def test_program_list(self):
        url = "https://client-gateway.tv4.a2d.tv/graphql?operationName=MediaIndex&"
        data = {"operationName": "MediaIndex", "query": "query MediaIndex($input: MediaIndexListInput!, $genres: [String!]) { mediaIndex(genres: $genres) { overview { letterIndex { letter totalCount } } contentList(input: $input) { __typename items { ... on MediaIndexSeriesItem { __typename letter series { ...SeriesFieldsLight __typename } } ... on MediaIndexMovieItem { __typename letter movie { ...MovieFieldsLight __typename } } } pageInfo { hasMoreForLastLetter totalCount lastLetter nextPageOffset } } } } fragment SeriesFieldsLight on Series { id slug title genres mediaClassification numberOfAvailableSeasons label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } parentalRating { ...ParentalRatingFields } trailers { mp4 webm } upsell { tierId } } fragment MovieFieldsLight on Movie { id slug title genres productionYear isLiveContent productionCountries { name } parentalRating { ...ParentalRatingFields } liveEventEnd { isoString } label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } playableUntil { readableDistance(type: DAYS_LEFT) } playableFrom { isoString humanDateTime readableDate } trailers { mp4 webm } upsell { tierId } } fragment LabelFields on Label { id airtime announcement recurringBroadcast } fragment ImageFieldsFull on Image { sourceEncoded meta { muteBgColor { hex } } } fragment ImageFieldsLight on Image { sourceEncoded isFallback } fragment ParentalRatingFields on ParentalRating { finland { ageRestriction reason } sweden { ageRecommendation suitableForChildren } }", "variables": {"input": {"letterFilters": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"], "limit": 100, "offset": 0}}}
        self._test_folder_url(url, expected_results=1000, json=data)

    def test_lastest_news(self):
        url = "https://client-gateway.tv4.a2d.tv/graphql?operationName=Panel&"
        data = {"operationName": "Panel", "query": "query Panel($panelId: ID!, $offset: Int!, $limit: Int!) { panel(id: $panelId) { ... on ContinueWatchingPanel { id } ... on PagePanel { id content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { ... on PagePanelPageItem { page { ...PageListFields } } } } } ... on SportEventPanel { id content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { sportEvent { ...SportEventFieldsLight } } } } ... on ClipsPanel { id title content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { __typename clip { __typename ...ClipFieldsLight } } } } ... on EpisodesPanel { id title content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { episode { ...EpisodeFields } labelText } } } ... on MediaPanel { __typename id slug title content(input: {offset: $offset, limit: $limit}) { __typename pageInfo { ...PageInfoFields } items { ... on MediaPanelMovieItem { __typename movie { ...MovieFieldsLight __typename } } ... on MediaPanelSeriesItem { __typename series { ...SeriesFieldsLight __typename} } } } } ... on ChannelPanel { id title type content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { channel { ...ChannelFields } } } } } } fragment ImageFieldsFull on Image { sourceEncoded meta { muteBgColor { hex } } } fragment ParentalRatingFields on ParentalRating { finland { ageRestriction reason } sweden { ageRecommendation suitableForChildren } } fragment ImageFieldsLight on Image { sourceEncoded isFallback } fragment VideoFields on Video { id duration { readableShort readableMinutes seconds } isLiveContent access { hasAccess } isDrmProtected } fragment EpisodeFields on Episode { id slug title isLiveContent isStartOverEnabled series { id title slug } images { main16x9 { ...ImageFieldsLight } } liveEventEnd { isoString } playableUntil { readableDistance(type: DAYS_LEFT) humanDateTime } playableFrom { humanDateTime isoString } video { ...VideoFields } upsell { tierId } } fragment LabelFields on Label { id airtime announcement recurringBroadcast } fragment MovieFieldsLight on Movie { id slug title genres productionYear isLiveContent productionCountries { name } parentalRating { ...ParentalRatingFields } liveEventEnd { isoString } label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } playableUntil { readableDistance(type: DAYS_LEFT) } playableFrom { isoString humanDateTime readableDate } trailers { mp4 webm } upsell { tierId } } fragment SportEventFieldsLight on SportEvent { title slug id league round images { main16x9 { ...ImageFieldsLight } brandLogo { ...ImageFieldsLight } } playableFrom { humanDateTime isoString } liveEventEnd { isoString } isLiveContent upsell { tierId } }  fragment SeriesFieldsLight on Series { id slug title genres mediaClassification numberOfAvailableSeasons label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } parentalRating { ...ParentalRatingFields } trailers { mp4 webm } upsell { tierId } } fragment ClipFieldsLight on Clip { id slug title clipVideo: video { ...VideoFields } images { main16x9 { ...ImageFieldsLight } } playableFrom { readableDistance } mediaClassification parent { ... on ClipParentSeriesLink { id title } ... on ClipParentMovieLink { id title } } } fragment ChannelFields on Channel { __typename id title description tagline slug type images { logo { ...ImageFieldsLight } main16x9 { ...ImageFieldsLight } } access { hasAccess } epg { end start title } }  fragment PageListFields on PageReference { id title images { image16x9 { ...ImageFieldsFull } image4x3 { ...ImageFieldsFull } logo { ...ImageFieldsLight isFallback } } } fragment PageInfoFields on PageInfo { hasNextPage nextPageOffset totalCount }", "variables": {"panelId": "4OsLKff6znSeWNeOfewYNw", "limit": 100, "offset": 0}}
        self._test_folder_url(url, expected_results=10, json=data)

    def test_recent(self):
        url = "https://client-gateway.tv4.a2d.tv/graphql?operationName=Panel&"
        data = {"operationName": "Panel", "query": "query Panel($panelId: ID!, $offset: Int!, $limit: Int!) { panel(id: $panelId) { ... on ContinueWatchingPanel { id } ... on PagePanel { id content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { ... on PagePanelPageItem { page { ...PageListFields } } } } } ... on SportEventPanel { id content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { sportEvent { ...SportEventFieldsLight } } } } ... on ClipsPanel { id title content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { __typename clip { __typename ...ClipFieldsLight } } } } ... on EpisodesPanel { id title content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { episode { ...EpisodeFields } labelText } } } ... on MediaPanel { __typename id slug title content(input: {offset: $offset, limit: $limit}) { __typename pageInfo { ...PageInfoFields } items { ... on MediaPanelMovieItem { __typename movie { ...MovieFieldsLight __typename } } ... on MediaPanelSeriesItem { __typename series { ...SeriesFieldsLight __typename} } } } } ... on ChannelPanel { id title type content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { channel { ...ChannelFields } } } } } } fragment ImageFieldsFull on Image { sourceEncoded meta { muteBgColor { hex } } } fragment ParentalRatingFields on ParentalRating { finland { ageRestriction reason } sweden { ageRecommendation suitableForChildren } } fragment ImageFieldsLight on Image { sourceEncoded isFallback } fragment VideoFields on Video { id duration { readableShort readableMinutes seconds } isLiveContent access { hasAccess } isDrmProtected } fragment EpisodeFields on Episode { id slug title isLiveContent isStartOverEnabled series { id title slug } images { main16x9 { ...ImageFieldsLight } } liveEventEnd { isoString } playableUntil { readableDistance(type: DAYS_LEFT) humanDateTime } playableFrom { humanDateTime isoString } video { ...VideoFields } upsell { tierId } } fragment LabelFields on Label { id airtime announcement recurringBroadcast } fragment MovieFieldsLight on Movie { id slug title genres productionYear isLiveContent productionCountries { name } parentalRating { ...ParentalRatingFields } liveEventEnd { isoString } label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } playableUntil { readableDistance(type: DAYS_LEFT) } playableFrom { isoString humanDateTime readableDate } trailers { mp4 webm } upsell { tierId } } fragment SportEventFieldsLight on SportEvent { title slug id league round images { main16x9 { ...ImageFieldsLight } brandLogo { ...ImageFieldsLight } } playableFrom { humanDateTime isoString } liveEventEnd { isoString } isLiveContent upsell { tierId } }  fragment SeriesFieldsLight on Series { id slug title genres mediaClassification numberOfAvailableSeasons label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } parentalRating { ...ParentalRatingFields } trailers { mp4 webm } upsell { tierId } } fragment ClipFieldsLight on Clip { id slug title clipVideo: video { ...VideoFields } images { main16x9 { ...ImageFieldsLight } } playableFrom { readableDistance } mediaClassification parent { ... on ClipParentSeriesLink { id title } ... on ClipParentMovieLink { id title } } } fragment ChannelFields on Channel { __typename id title description tagline slug type images { logo { ...ImageFieldsLight } main16x9 { ...ImageFieldsLight } } access { hasAccess } epg { end start title } }  fragment PageListFields on PageReference { id title images { image16x9 { ...ImageFieldsFull } image4x3 { ...ImageFieldsFull } logo { ...ImageFieldsLight isFallback } } } fragment PageInfoFields on PageInfo { hasNextPage nextPageOffset totalCount }", "variables": {"panelId": "3DkAXJqTwajM7RytxM0ju7", "limit": 100, "offset": 0}}
        self._test_folder_url(url, expected_results=10, json=data)

    def test_popular(self):
        url = "https://client-gateway.tv4.a2d.tv/graphql?operationName=Panel&"
        data = {"operationName": "Panel", "query": "query Panel($panelId: ID!, $offset: Int!, $limit: Int!) { panel(id: $panelId) { ... on ContinueWatchingPanel { id } ... on PagePanel { id content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { ... on PagePanelPageItem { page { ...PageListFields } } } } } ... on SportEventPanel { id content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { sportEvent { ...SportEventFieldsLight } } } } ... on ClipsPanel { id title content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { __typename clip { __typename ...ClipFieldsLight } } } } ... on EpisodesPanel { id title content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { episode { ...EpisodeFields } labelText } } } ... on MediaPanel { __typename id slug title content(input: {offset: $offset, limit: $limit}) { __typename pageInfo { ...PageInfoFields } items { ... on MediaPanelMovieItem { __typename movie { ...MovieFieldsLight __typename } } ... on MediaPanelSeriesItem { __typename series { ...SeriesFieldsLight __typename} } } } } ... on ChannelPanel { id title type content(input: {offset: $offset, limit: $limit}) { pageInfo { ...PageInfoFields } items { channel { ...ChannelFields } } } } } } fragment ImageFieldsFull on Image { sourceEncoded meta { muteBgColor { hex } } } fragment ParentalRatingFields on ParentalRating { finland { ageRestriction reason } sweden { ageRecommendation suitableForChildren } } fragment ImageFieldsLight on Image { sourceEncoded isFallback } fragment VideoFields on Video { id duration { readableShort readableMinutes seconds } isLiveContent access { hasAccess } isDrmProtected } fragment EpisodeFields on Episode { id slug title isLiveContent isStartOverEnabled series { id title slug } images { main16x9 { ...ImageFieldsLight } } liveEventEnd { isoString } playableUntil { readableDistance(type: DAYS_LEFT) humanDateTime } playableFrom { humanDateTime isoString } video { ...VideoFields } upsell { tierId } } fragment LabelFields on Label { id airtime announcement recurringBroadcast } fragment MovieFieldsLight on Movie { id slug title genres productionYear isLiveContent productionCountries { name } parentalRating { ...ParentalRatingFields } liveEventEnd { isoString } label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } playableUntil { readableDistance(type: DAYS_LEFT) } playableFrom { isoString humanDateTime readableDate } trailers { mp4 webm } upsell { tierId } } fragment SportEventFieldsLight on SportEvent { title slug id league round images { main16x9 { ...ImageFieldsLight } brandLogo { ...ImageFieldsLight } } playableFrom { humanDateTime isoString } liveEventEnd { isoString } isLiveContent upsell { tierId } }  fragment SeriesFieldsLight on Series { id slug title genres mediaClassification numberOfAvailableSeasons label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } parentalRating { ...ParentalRatingFields } trailers { mp4 webm } upsell { tierId } } fragment ClipFieldsLight on Clip { id slug title clipVideo: video { ...VideoFields } images { main16x9 { ...ImageFieldsLight } } playableFrom { readableDistance } mediaClassification parent { ... on ClipParentSeriesLink { id title } ... on ClipParentMovieLink { id title } } } fragment ChannelFields on Channel { __typename id title description tagline slug type images { logo { ...ImageFieldsLight } main16x9 { ...ImageFieldsLight } } access { hasAccess } epg { end start title } }  fragment PageListFields on PageReference { id title images { image16x9 { ...ImageFieldsFull } image4x3 { ...ImageFieldsFull } logo { ...ImageFieldsLight isFallback } } } fragment PageInfoFields on PageInfo { hasNextPage nextPageOffset totalCount }", "variables": {"panelId": "4nNp00Z12bjEiNboaW2uxB", "limit": 100, "offset": 0}}
        self._test_folder_url(url, expected_results=10, json=data)

    def test_categories(self):
        # url = "https://client-gateway.tv4.a2d.tv/graphql?operationName=PageList&variables=%7B%22pageListId%22%3A%20%22categories%22%7D&extensions=%7B%22persistedQuery%22%3A%20%7B%22version%22%3A%201%2C%20%22sha256Hash%22%3A%20%2258da321b8e31df2b746f1d1f374151a450a4c24bda6415182fe81551c90e7d25%22%7D%7D"
        url = "https://client-gateway.tv4.a2d.tv/graphql?operationName=PageList&"
        data = {"operationName": "PageList", "query": "query PageList($pageListId: ID!) { pageList(id: $pageListId) { id content { ... on PageReferenceItem { pageReference { ...PageListFields __typename } __typename } ... on StaticPageItem { staticPage { id title type images { image4x3 { ...ImageFieldsFull __typename } __typename } __typename } __typename } __typename } __typename }} fragment PageListFields on PageReference { id title images { image16x9 { ...ImageFieldsFull } image4x3 { ...ImageFieldsFull } logo { ...ImageFieldsLight isFallback } } } fragment ImageFieldsFull on Image { sourceEncoded meta { muteBgColor { hex } } } fragment ImageFieldsLight on Image { sourceEncoded isFallback }", "variables": {"pageListId": "categories"}}
        self._test_folder_url(url, expected_results=10, json=data)

    @unittest.skip("Requires login")
    def test_seasons(self):
        url = "https://client-gateway.tv4.a2d.tv/graphql?operationName=ContentDetailsPage&query=query%20ContentDetailsPage%28%24mediaId%3A%20ID%21%2C%20%24panelsInput%3A%20CdpPanelsInput%21%29%20%7B%20media%28id%3A%20%24mediaId%29%20%7B%20...%20on%20SportEvent%20%7B%20__typename%20id%20slug%20title%20league%20arena%20commentators%20country%20round%20season%20inStudio%20isLiveContent%20isStartOverEnabled%20humanCallToAction%20editorialInfoText%20synopsis%20%7B%20brief%20long%20%7D%20trailers%20%7B%20...TrailerFields%20%7D%20playableFrom%20%7B%20humanDateTime%20isoString%20readableDate%20%7D%20playableUntil%20%7B%20readableDate%20%7D%20liveEventEnd%20%7B%20isoString%20%7D%20images%20%7B%20poster2x3%20%7B%20...ImageFieldsFull%20%7D%20main16x9%20%7B%20...ImageFieldsFull%20%7D%20logo%20%7B%20...ImageFieldsLight%20%7D%20brandLogo%20%7B%20...ImageFieldsLight%20%7D%20%7D%20upsell%20%7B%20tierId%20%7D%20%7D%20...%20on%20Movie%20%7B%20__typename%20id%20slug%20title%20genres%20humanCallToAction%20isPollFeatureEnabled%20productionYear%20isLiveContent%20isStartOverEnabled%20liveEventEnd%20%7B%20isoString%20%7D%20productionCountries%20%7B%20countryCode%20name%20%7D%20playableFrom%20%7B%20isoString%20readableDate%20humanDateTime%20readableDistance%20%7D%20playableUntil%20%7B%20isoString%20readableDate%20%7D%20video%20%7B%20...VideoFields%20%7D%20parentalRating%20%7B%20...ParentalRatingFields%20%7D%20credits%20%7B%20...MovieCreditsFields%20%7D%20images%20%7B%20poster2x3%20%7B%20...ImageFieldsFull%20%7D%20main16x9%20%7B%20...ImageFieldsFull%20%7D%20logo%20%7B%20...ImageFieldsLight%20%7D%20brandLogo%20%7B%20...ImageFieldsLight%20%7D%20%7D%20synopsis%20%7B%20brief%20long%20%7D%20trailers%20%7B%20...TrailerFields%20%7D%20label%20%7B%20...LabelFields%20%7D%20panels%28input%3A%20%24panelsInput%29%20%7B%20...CdpPanelsFields%20%7D%20hasPanels%20editorialInfoText%20upsell%20%7B%20tierId%20%7D%20%7D%20...%20on%20Series%20%7B%20__typename%20id%20slug%20title%20numberOfAvailableSeasons%20genres%20isPollFeatureEnabled%20upcomingEpisode%20%7B%20...UpcomingEpisodeFields%20%7D%20trailers%20%7B%20...TrailerFields%20%7D%20parentalRating%20%7B%20...ParentalRatingFields%20%7D%20credits%20%7B%20...SeriesCreditsFields%20%7D%20images%20%7B%20poster2x3%20%7B%20...ImageFieldsFull%20%7D%20main16x9%20%7B%20...ImageFieldsFull%20%7D%20logo%20%7B%20...ImageFieldsLight%20%7D%20brandLogo%20%7B%20...ImageFieldsLight%20%7D%20%7D%20synopsis%20%7B%20brief%20long%20%7D%20allSeasonLinks%20%7B%20__typename%20seasonId%20title%20numberOfEpisodes%20%7D%20label%20%7B%20...LabelFields%20%7D%20panels%28input%3A%20%24panelsInput%29%20%7B%20...CdpPanelsFields%20%7D%20hasPanels%20editorialInfoText%20upsell%20%7B%20tierId%20%7D%20%7D%20%7D%20%7D%20fragment%20TrailerFields%20on%20Trailers%20%7B%20mp4%20webm%20%7D%20fragment%20ImageFieldsFull%20on%20Image%20%7B%20sourceEncoded%20meta%20%7B%20muteBgColor%20%7B%20hex%20%7D%20%7D%20%7D%20fragment%20ImageFieldsLight%20on%20Image%20%7B%20sourceEncoded%20isFallback%20%7D%20fragment%20VideoFields%20on%20Video%20%7B%20id%20duration%20%7B%20readableShort%20readableMinutes%20seconds%20%7D%20isLiveContent%20access%20%7B%20hasAccess%20%7D%20isDrmProtected%20%7D%20fragment%20ParentalRatingFields%20on%20ParentalRating%20%7B%20finland%20%7B%20ageRestriction%20reason%20%7D%20sweden%20%7B%20ageRecommendation%20suitableForChildren%20%7D%20%7D%20fragment%20MovieCreditsFields%20on%20MovieCredits%20%7B%20actors%20%7B%20characterName%20name%20type%20%7D%20directors%20%7B%20name%20type%20%7D%20%7D%20fragment%20LabelFields%20on%20Label%20%7B%20id%20airtime%20announcement%20recurringBroadcast%20%7D%20fragment%20CdpPanelsFields%20on%20CdpPanels%20%7B%20items%20%7B%20...%20on%20ClipsPanel%20%7B%20id%20title%20%7D%20%7D%20%7D%20fragment%20UpcomingEpisodeFields%20on%20UpcomingEpisode%20%7B%20id%20title%20seasonTitle%20playableFrom%20%7B%20humanDateTime%20isoString%20readableDateShort%20%7D%20image%20%7B%20main16x9%20%7B%20...ImageFieldsLight%20%7D%20%7D%20upsell%20%7B%20tierId%20%7D%20%7D%20%20fragment%20SeriesCreditsFields%20on%20SeriesCredits%20%7B%20directors%20%7B%20name%20type%20%7D%20hosts%20%7B%20name%20type%20%7D%20actors%20%7B%20characterName%20name%20type%20%7D%20%7D&variables=%7B%22mediaId%22%3A%20%22fbe386fc49d06efd7ee1%22%2C%20%22panelsInput%22%3A%20%7B%22offset%22%3A%200%2C%20%22limit%22%3A%2020%7D%7D"
        self._test_folder_url(url, expected_results=4)

    def test_season_content_listing(self):
        url = "https://client-gateway.tv4.a2d.tv/graphql?operationName=SeasonEpisodes&"
        data = {"operationName": "SeasonEpisodes", "query": "query SeasonEpisodes($input: SeasonEpisodesInput!, $seasonId: ID!) { season(id: $seasonId) { id numberOfEpisodes episodes(input: $input) { initialSortOrder pageInfo { ...PageInfoFields } items { __typename ...EpisodeFieldsFull } } } } fragment PageInfoFields on PageInfo { hasNextPage nextPageOffset totalCount } fragment EpisodeFieldsFull on Episode { ...EpisodeFields synopsis { medium } parentalRating { ...ParentalRatingFields } upsell { tierId } } fragment EpisodeFields on Episode { id slug title isLiveContent isStartOverEnabled series { id title slug } images { main16x9 { ...ImageFieldsLight } } liveEventEnd { isoString } playableUntil { readableDistance(type: DAYS_LEFT) humanDateTime } playableFrom { humanDateTime isoString } video { ...VideoFields } upsell { tierId } } fragment ParentalRatingFields on ParentalRating { finland { ageRestriction reason } sweden { ageRecommendation suitableForChildren } } fragment ImageFieldsLight on Image { sourceEncoded isFallback } fragment VideoFields on Video { id duration { readableShort readableMinutes seconds } isLiveContent access { hasAccess } isDrmProtected }", "variables": {"seasonId": "c0a98773088605ce81da", "input": {"limit": 100, "offset": 0}}}
        self._test_folder_url(url, expected_results=5, json=data)

    @unittest.skip(reason="Requires Login")
    def test_list_category_content(self):
        url = "https://client-gateway.tv4.a2d.tv/graphql?operationName=Page&"
        data = {"operationName": "Page", "query": "query Page($pageId: ID!, $input: PageContentInput!) { page(id: $pageId) { id title content(input: $input) { pageInfo { ...PageInfoFields } panels { __typename ... on TiersPanel { __typename id title detailed } ... on ContinueWatchingPanel { __typename id title } ... on MediaPanel { __typename id slug title displayHint { mediaPanelImageRatio } } ... on SportEventPanel { __typename id title } ... on ClipsPanel { __typename id title } ... on EpisodesPanel { __typename id title } ... on LivePanel { __typename id title } ... on PagePanel { __typename id title } ... on ChannelPanel { __typename id title type } ... on ThemePanel { __typename ...ThemePanelFields } ... on SinglePanel { __typename ...SinglePanelFields } ... on TiersPanel { __typename id title } } } } } fragment PageInfoFields on PageInfo { hasNextPage nextPageOffset totalCount } fragment ThemePanelFields on ThemePanel { id title pitch hexColor images { image16x9 { ...ImageFieldsFull } } link { ... on ThemePanelSeriesLink { series { id slug genres numberOfAvailableSeasons parentalRating { ...ParentalRatingFields } images { brandLogo { ...ImageFieldsLight } } upsell { tierId } } } ... on ThemePanelMovieLink { movie { id slug genres productionCountries { countryCode name } productionYear parentalRating { ...ParentalRatingFields } images { brandLogo { ...ImageFieldsLight } } upsell { tierId } } } ... on ThemePanelEpisodeLink { episode { id slug upsell { tierId } } } ... on ThemePanelClipLink { clip { id slug } } ... on ThemePanelPageLink { page { id } } ... on ThemePanelUrlsLink { webUrl } ... on ThemePanelSportEventLink { sportEvent { id slug arena league round playableFrom { humanDateTime isoString readableDate } images { brandLogo { ...ImageFieldsLight } } upsell { tierId } } } } themePanelLinkText: linkText showMetadataForLink subtitle trailers { ...TrailerFields } showUpsellLabel } fragment SinglePanelFields on SinglePanel { id secondaryLinkText images { image16x9 { ...ImageFieldsFull } image2x3 { ...ImageFieldsFull } brandLogo { ...ImageFieldsLight } } link { __typename ... on SinglePanelPageLink { page { id } } ... on SinglePanelSportEventLink { sportEvent { ...SportEventFieldsLight } } ... on SinglePanelSeriesLink { series { ...SeriesFieldsLight } } ... on SinglePanelMovieLink { movie { ...MovieFieldsLight } } ... on SinglePanelEpisodeLink { episode { ...EpisodeFields } } ... on SinglePanelClipLink { clip { ...ClipFieldsLight } } ... on SinglePanelChannelLink { channel { ...ChannelFields } } } trailers { ...TrailerFields } linkText title pitch shortPitch } fragment ImageFieldsFull on Image { sourceEncoded meta { muteBgColor { hex } } } fragment ParentalRatingFields on ParentalRating { finland { ageRestriction reason } sweden { ageRecommendation suitableForChildren } } fragment ImageFieldsLight on Image { sourceEncoded isFallback } fragment TrailerFields on Trailers { mp4 webm } fragment SportEventFieldsLight on SportEvent { title slug id league round images { main16x9 { ...ImageFieldsLight } brandLogo { ...ImageFieldsLight } } playableFrom { humanDateTime isoString } liveEventEnd { isoString } isLiveContent upsell { tierId } }  fragment SeriesFieldsLight on Series { id slug title genres mediaClassification numberOfAvailableSeasons label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } parentalRating { ...ParentalRatingFields } trailers { mp4 webm } upsell { tierId } } fragment MovieFieldsLight on Movie { id slug title genres productionYear isLiveContent productionCountries { name } parentalRating { ...ParentalRatingFields } liveEventEnd { isoString } label { ...LabelFields } images { cover2x3 { ...ImageFieldsFull } main16x9Annotated { ...ImageFieldsLight } } playableUntil { readableDistance(type: DAYS_LEFT) } playableFrom { isoString humanDateTime readableDate } trailers { mp4 webm } upsell { tierId } } fragment EpisodeFields on Episode { id slug title isLiveContent isStartOverEnabled series { id title slug } images { main16x9 { ...ImageFieldsLight } } liveEventEnd { isoString } playableUntil { readableDistance(type: DAYS_LEFT) humanDateTime } playableFrom { humanDateTime isoString } video { ...VideoFields } upsell { tierId } } fragment ClipFieldsLight on Clip { id slug title clipVideo: video { ...VideoFields } images { main16x9 { ...ImageFieldsLight } } playableFrom { readableDistance } mediaClassification parent { ... on ClipParentSeriesLink { id title } ... on ClipParentMovieLink { id title } } } fragment ChannelFields on Channel { __typename id title description tagline slug type images { logo { ...ImageFieldsLight } main16x9 { ...ImageFieldsLight } } access { hasAccess } epg { end start title } }  fragment LabelFields on Label { id airtime announcement recurringBroadcast } fragment VideoFields on Video { id duration { readableShort readableMinutes seconds } isLiveContent access { hasAccess } isDrmProtected }", "variables": {"pageId": "sport", "input": {"limit": 100, "offset": 0}}}
        self._test_folder_url(url, expected_results=5, json=data)

    @unittest.skip(reason="Requires Login")
    def test_video_playback(self):
        url = "https://playback2.a2d.tv/play/5deba52e58a8ebba316d?service=tv4play&device=browser&browser=GoogleChrome&protocol=hls%2Cdash&drm=widevine&capabilities=live-drm-adstitch-2%2Cexpired_assets"
        self._test_video_url(url)


class TestTv4LiveChannels(ChannelTest):
    """ Offline tests for the live channels, as these require a logon. """

    # noinspection PyPep8Naming
    def __init__(self, methodName):  # NOSONAR
        super(TestTv4LiveChannels, self).__init__(methodName, "channel.se.tv4se", "tv4segroup")

    def setUp(self):
        super(TestTv4LiveChannels, self).setUp()
        self.subscription = False
        self.live_episode = True
        self.pages = True
        self.played = []

        for target, kwargs in (
                ("resources.lib.urihandler.UriHandler.open", {"side_effect": self.__open}),
                ("resources.lib.streams.mpd.Mpd.set_input_stream_addon_input", {}),
                ("resources.lib.addonsettings.AddonSettings.use_adaptive_stream_add_on",
                 {"return_value": True})):
            patcher = mock.patch(target, **kwargs)
            patcher.start()
            self.addCleanup(patcher.stop)

        patcher = mock.patch.object(self.channel, "log_on", return_value=True)
        patcher.start()
        self.addCleanup(patcher.stop)

    @staticmethod
    def __iso(hours):
        date = datetime.datetime.now(tz=datetime.timezone.utc) + datetime.timedelta(hours=hours)
        return date.strftime("%Y-%m-%dT%H:%M:%S.000Z")

    def __episode(self, episode_id, start, end, live=True):
        return {"__typename": "Episode", "id": episode_id, "isLiveContent": live,
                "playableFrom": {"isoString": self.__iso(start)},
                "liveEventEnd": {"isoString": self.__iso(end)}}

    def __open(self, uri, **kwargs):
        if "/play/" in uri:
            media_id = uri.split("/play/")[1].split("?")[0]
            self.played.append(media_id)
            if media_id == "channel-1" and not self.subscription:
                return json.dumps({"message": "user is missing subscription to access asset"})
            return json.dumps({"playbackItem": {"manifestUrl": f"https://host/{media_id}.mpd"}})

        panel = {"__typename": "ChannelPanel", "id": "panel-1", "title": "Kanaler"}
        if "www.tv4play.se" in uri:
            return f'<script type="application/json">{json.dumps({"a": [panel]})}</script>'

        operation = kwargs["json"]["operationName"]
        variables = kwargs["json"]["variables"]
        if operation == "PageList":
            data = {"pageList": {"content": [
                {"pageReference": {"id": "page-0", "title": "Drama"}},
                {"pageReference": {"id": "page-1", "title": "Kanaler"}}]}}
        elif operation == "Page":
            found = self.pages and variables["pageId"] == "page-1"
            data = {"page": {"content": {"panels": [panel]}} if found else None}
        elif operation == "Panel":
            data = {"panel": {"content": {"items": [
                {"channel": {"id": "channel-1", "title": "TV4", "images": None, "epg": [
                    {"start": self.__iso(-3), "end": self.__iso(-1), "title": "Earlier"},
                    {"start": self.__iso(-1), "end": self.__iso(1),
                     "title": "TV4Nyheterna 19.00"}]}},
                {"channel": {"id": "channel-2", "title": "Sjuan", "images": None, "epg": None}}]}}}
        elif operation == "PanelSearch":
            data = {"panelSearch": {"data": {"movieSeries": {"content": {"items": [
                {"series": {"id": "other", "title": "Drama"}},
                {"series": {"id": "news", "title": "TV4 Nyheterna"}}]}}}}}
        elif operation == "ContentDetailsPage":
            self.assertEqual("news", variables["mediaId"])
            data = {"media": {"allSeasonLinks": [{"seasonId": "s1"}]}}
        elif operation == "SeasonEpisodes":
            episodes = [self.__episode("done", -3, -1), self.__episode("vod", -1, 1, live=False),
                        self.__episode("later", 1, 2)]
            # The live one is only on the last page
            if self.live_episode and variables["input"]["offset"] == 50:
                episodes.append(self.__episode("live", -1, 1))
            data = {"season": {"episodes": {
                "pageInfo": {"totalCount": 250}, "items": episodes}}}
        else:
            raise AssertionError(f"Unexpected operation {operation}")
        return json.dumps({"data": data})

    def __list_channels(self):
        return self.channel.process_folder_list(self._get_media_item("#channels"))

    def test_main_list_has_channels(self):
        items = self.channel.process_folder_list(None)
        self.assertEqual(1, len([i for i in items if i.url == "#channels"]))

    def test_channel_titles(self):
        names = [i.name for i in self.__list_channels()]
        self.assertEqual({"TV4 - TV4Nyheterna 19.00", "Sjuan"}, set(names))

    def test_channels_from_website(self):
        self.pages = False
        self.assertEqual(2, len(self.__list_channels()))

    def __play_tv4(self):
        item = [i for i in self.__list_channels() if i.name.startswith("TV4")][0]
        return self.channel.process_video_item(item)

    def test_play_channel_with_subscription(self):
        self.subscription = True
        item = self.__play_tv4()
        self.assertEqual(["channel-1"], self.played)
        self.assertEqual("https://host/channel-1.mpd", item.streams[0].Url)

    def test_play_live_episode_without_subscription(self):
        item = self.__play_tv4()
        self.assertEqual(["channel-1", "live"], self.played)
        self.assertEqual("https://host/live.mpd", item.streams[0].Url)
        self.assertIn("/play/channel-1?", item.url)

    def test_no_live_episode(self):
        self.live_episode = False
        item = self.__play_tv4()
        self.assertEqual(["channel-1"], self.played)
        self.assertFalse(item.has_streams())

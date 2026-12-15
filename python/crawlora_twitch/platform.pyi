from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelTwitchVodCommentsResponseDoc = TypedDict('ModelTwitchVodCommentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchVodCommentsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchVodCommentsResponse = TypedDict('ModelTwitchVodCommentsResponse', {
    'comments': NotRequired[list[ModelTwitchVodComment]],
    'count': NotRequired[int],
    'has_more': NotRequired[bool],
    'next_offset_seconds': NotRequired[int],
    'offset_seconds': NotRequired[int],
    'video_id': NotRequired[str],
}, total=False)

ModelTwitchVodComment = TypedDict('ModelTwitchVodComment', {
    'badges': NotRequired[list[str]],
    'commenter': NotRequired[ModelTwitchVodCommentCommenter],
    'created_at': NotRequired[str],
    'fragments': NotRequired[list[ModelTwitchVodCommentFragment]],
    'id': NotRequired[str],
    'message': NotRequired[str],
    'offset_seconds': NotRequired[int],
    'user_color': NotRequired[str],
}, total=False)

ModelTwitchVodCommentFragment = TypedDict('ModelTwitchVodCommentFragment', {
    'emote_id': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelTwitchVodCommentCommenter = TypedDict('ModelTwitchVodCommentCommenter', {
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'login': NotRequired[str],
}, total=False)

ModelTwitchVideosResponseDoc = TypedDict('ModelTwitchVideosResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchVideosResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchVideosResponse = TypedDict('ModelTwitchVideosResponse', {
    'count': NotRequired[int],
    'login': NotRequired[str],
    'videos': NotRequired[list[ModelTwitchVideo]],
}, total=False)

ModelTwitchVideo = TypedDict('ModelTwitchVideo', {
    'game': NotRequired[ModelTwitchClipGame],
    'id': NotRequired[str],
    'length_seconds': NotRequired[int],
    'owner': NotRequired[ModelTwitchVideoOwner],
    'published_at': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'title': NotRequired[str],
    'view_count': NotRequired[int],
}, total=False)

ModelTwitchVideoOwner = TypedDict('ModelTwitchVideoOwner', {
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'is_partner': NotRequired[bool],
    'login': NotRequired[str],
}, total=False)

ModelTwitchClipGame = TypedDict('ModelTwitchClipGame', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelTwitchTopGamesResponseDoc = TypedDict('ModelTwitchTopGamesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchTopGamesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchTopGamesResponse = TypedDict('ModelTwitchTopGamesResponse', {
    'count': NotRequired[int],
    'games': NotRequired[list[ModelTwitchTopGame]],
}, total=False)

ModelTwitchTopGame = TypedDict('ModelTwitchTopGame', {
    'box_art_url': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'tags': NotRequired[list[str]],
    'viewers_count': NotRequired[int],
}, total=False)

ModelTwitchTeamResponseDoc = TypedDict('ModelTwitchTeamResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchTeamResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchTeamResponse = TypedDict('ModelTwitchTeamResponse', {
    'banner_url': NotRequired[str],
    'description': NotRequired[str],
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'member_count': NotRequired[int],
    'members': NotRequired[list[ModelTwitchTeamMember]],
    'name': NotRequired[str],
    'owner_login': NotRequired[str],
}, total=False)

ModelTwitchTeamMember = TypedDict('ModelTwitchTeamMember', {
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'is_live': NotRequired[bool],
    'login': NotRequired[str],
    'profile_image_url': NotRequired[str],
    'viewers_count': NotRequired[int],
}, total=False)

ModelTwitchStreamsResponseDoc = TypedDict('ModelTwitchStreamsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchStreamsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchStreamsResponse = TypedDict('ModelTwitchStreamsResponse', {
    'count': NotRequired[int],
    'game': NotRequired[str],
    'streams': NotRequired[list[ModelTwitchStream]],
}, total=False)

ModelTwitchStream = TypedDict('ModelTwitchStream', {
    'broadcaster': NotRequired[ModelTwitchStreamBroadcaster],
    'id': NotRequired[str],
    'preview_image_url': NotRequired[str],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'viewers_count': NotRequired[int],
}, total=False)

ModelTwitchStreamBroadcaster = TypedDict('ModelTwitchStreamBroadcaster', {
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'is_partner': NotRequired[bool],
    'login': NotRequired[str],
}, total=False)

ModelTwitchSearchResponseDoc = TypedDict('ModelTwitchSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchSearchResponse = TypedDict('ModelTwitchSearchResponse', {
    'count': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelTwitchSearchResult]],
}, total=False)

ModelTwitchSearchResult = TypedDict('ModelTwitchSearchResult', {
    'category': NotRequired[ModelTwitchSearchCategory],
    'channel': NotRequired[ModelTwitchSearchChannel],
    'text': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelTwitchSearchChannel = TypedDict('ModelTwitchSearchChannel', {
    'game_name': NotRequired[str],
    'id': NotRequired[str],
    'is_live': NotRequired[bool],
    'is_verified': NotRequired[bool],
    'login': NotRequired[str],
    'profile_image_url': NotRequired[str],
    'stream_title': NotRequired[str],
    'viewers_count': NotRequired[int],
}, total=False)

ModelTwitchSearchCategory = TypedDict('ModelTwitchSearchCategory', {
    'box_art_url': NotRequired[str],
    'id': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelTwitchScheduleResponseDoc = TypedDict('ModelTwitchScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchScheduleResponse = TypedDict('ModelTwitchScheduleResponse', {
    'channel': NotRequired[str],
    'count': NotRequired[int],
    'next_segment_at': NotRequired[str],
    'next_segment_id': NotRequired[str],
    'segments': NotRequired[list[ModelTwitchScheduleSegment]],
}, total=False)

ModelTwitchScheduleSegment = TypedDict('ModelTwitchScheduleSegment', {
    'cancelled_until': NotRequired[str],
    'categories': NotRequired[list[ModelTwitchScheduleCategory]],
    'end_at': NotRequired[str],
    'id': NotRequired[str],
    'is_cancelled': NotRequired[bool],
    'start_at': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelTwitchScheduleCategory = TypedDict('ModelTwitchScheduleCategory', {
    'box_art_url': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelTwitchClipsResponseDoc = TypedDict('ModelTwitchClipsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchClipsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchClipsResponse = TypedDict('ModelTwitchClipsResponse', {
    'clips': NotRequired[list[ModelTwitchClip]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'login': NotRequired[str],
}, total=False)

ModelTwitchClip = TypedDict('ModelTwitchClip', {
    'created_at': NotRequired[str],
    'curator': NotRequired[ModelTwitchClipCurator],
    'cursor': NotRequired[str],
    'duration_seconds': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'game': NotRequired[ModelTwitchClipGame],
    'id': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'view_count': NotRequired[int],
}, total=False)

ModelTwitchClipCurator = TypedDict('ModelTwitchClipCurator', {
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'login': NotRequired[str],
}, total=False)

ModelTwitchChannelDataResponseDoc = TypedDict('ModelTwitchChannelDataResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchChannelDataResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchChannelDataResponse = TypedDict('ModelTwitchChannelDataResponse', {
    'data': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'login': NotRequired[str],
    'warnings': NotRequired[list[str]],
}, total=False)

ModelTwitchChannelPanelsResponseDoc = TypedDict('ModelTwitchChannelPanelsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchChannelPanelsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchChannelPanelsResponse = TypedDict('ModelTwitchChannelPanelsResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'login': NotRequired[str],
}, total=False)

ModelTwitchChannelAboutResponseDoc = TypedDict('ModelTwitchChannelAboutResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchChannelAboutResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchChannelAboutResponse = TypedDict('ModelTwitchChannelAboutResponse', {
    'data': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'login': NotRequired[str],
    'warnings': NotRequired[list[str]],
}, total=False)

ModelTwitchChannelResponseDoc = TypedDict('ModelTwitchChannelResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchChannelResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchChannelResponse = TypedDict('ModelTwitchChannelResponse', {
    'id': NotRequired[str],
    'is_live': NotRequired[bool],
    'is_partner': NotRequired[bool],
    'last_broadcast_title': NotRequired[str],
    'login': NotRequired[str],
    'primary_color_hex': NotRequired[str],
    'primary_team': NotRequired[ModelTwitchChannelTeam],
    'profile_image_url': NotRequired[str],
    'stream': NotRequired[ModelTwitchChannelStream],
}, total=False)

ModelTwitchChannelStream = TypedDict('ModelTwitchChannelStream', {
    'game': NotRequired[ModelTwitchChannelGame],
    'id': NotRequired[str],
    'started_at': NotRequired[str],
}, total=False)

ModelTwitchChannelGame = TypedDict('ModelTwitchChannelGame', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelTwitchChannelTeam = TypedDict('ModelTwitchChannelTeam', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelTwitchCategoryDataResponseDoc = TypedDict('ModelTwitchCategoryDataResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTwitchCategoryDataResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTwitchCategoryDataResponse = TypedDict('ModelTwitchCategoryDataResponse', {
    'data': NotRequired[dict[str, Any]],
    'game': NotRequired[str],
    'id': NotRequired[str],
}, total=False)

TwitchCategoryBannerResponse = ModelTwitchCategoryDataResponseDoc
TwitchCategoryBannerParams = TypedDict('TwitchCategoryBannerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[str],
}, total=False)

TwitchCategoryDirectoryResponse = ModelTwitchCategoryDataResponseDoc
TwitchCategoryDirectoryParams = TypedDict('TwitchCategoryDirectoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[str],
}, total=False)

TwitchChannelResponse = ModelTwitchChannelResponseDoc
TwitchChannelParams = TypedDict('TwitchChannelParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelAboutResponse = ModelTwitchChannelAboutResponseDoc
TwitchChannelAboutParams = TypedDict('TwitchChannelAboutParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelBadgesResponse = ModelTwitchChannelDataResponseDoc
TwitchChannelBadgesParams = TypedDict('TwitchChannelBadgesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelCollaboratorsResponse = ModelTwitchChannelDataResponseDoc
TwitchChannelCollaboratorsParams = TypedDict('TwitchChannelCollaboratorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelDropsResponse = ModelTwitchChannelDataResponseDoc
TwitchChannelDropsParams = TypedDict('TwitchChannelDropsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelGoalsResponse = ModelTwitchChannelDataResponseDoc
TwitchChannelGoalsParams = TypedDict('TwitchChannelGoalsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelGuestsResponse = ModelTwitchChannelDataResponseDoc
TwitchChannelGuestsParams = TypedDict('TwitchChannelGuestsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelHomeCarouselResponse = ModelTwitchChannelDataResponseDoc
TwitchChannelHomeCarouselParams = TypedDict('TwitchChannelHomeCarouselParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelLeaderboardsResponse = ModelTwitchChannelDataResponseDoc
TwitchChannelLeaderboardsParams = TypedDict('TwitchChannelLeaderboardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelPanelsResponse = ModelTwitchChannelPanelsResponseDoc
TwitchChannelPanelsParams = TypedDict('TwitchChannelPanelsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelShellResponse = ModelTwitchChannelDataResponseDoc
TwitchChannelShellParams = TypedDict('TwitchChannelShellParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchChannelSupportButtonsResponse = ModelTwitchChannelDataResponseDoc
TwitchChannelSupportButtonsParams = TypedDict('TwitchChannelSupportButtonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
}, total=False)

TwitchClipsResponse = ModelTwitchClipsResponseDoc
TwitchClipsParams = TypedDict('TwitchClipsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
    'limit': NotRequired[int],
    'filter': NotRequired[Literal['last_day', 'last_week', 'last_month', 'all_time']],
}, total=False)

TwitchScheduleResponse = ModelTwitchScheduleResponseDoc
TwitchScheduleParams = TypedDict('TwitchScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'channel': Required[str],
    'weeks': NotRequired[int],
}, total=False)

TwitchSearchResponse = ModelTwitchSearchResponseDoc
TwitchSearchParams = TypedDict('TwitchSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchStreamsResponse = ModelTwitchStreamsResponseDoc
TwitchStreamsParams = TypedDict('TwitchStreamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchTeamResponse = ModelTwitchTeamResponseDoc
TwitchTeamParams = TypedDict('TwitchTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team': Required[str],
}, total=False)

TwitchTopGamesResponse = ModelTwitchTopGamesResponseDoc
TwitchTopGamesParams = TypedDict('TwitchTopGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

TwitchVideosResponse = ModelTwitchVideosResponseDoc
TwitchVideosParams = TypedDict('TwitchVideosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'login': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchVodCommentsResponse = ModelTwitchVodCommentsResponseDoc
TwitchVodCommentsParams = TypedDict('TwitchVodCommentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'video': Required[str],
    'offset': NotRequired[int],
}, total=False)

class TwitchGroup:
    @overload
    def category_banner(self, **params: Unpack[TwitchCategoryBannerStreamParams]) -> BinaryIO: ...
    @overload
    def category_banner(self, **params: Unpack[TwitchCategoryBannerTextResponseParams]) -> str: ...
    @overload
    def category_banner(self, **params: Unpack[TwitchCategoryBannerDefaultParams]) -> TwitchCategoryBannerResponse: ...
    @overload
    def category_directory(self, **params: Unpack[TwitchCategoryDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    def category_directory(self, **params: Unpack[TwitchCategoryDirectoryTextResponseParams]) -> str: ...
    @overload
    def category_directory(self, **params: Unpack[TwitchCategoryDirectoryDefaultParams]) -> TwitchCategoryDirectoryResponse: ...
    @overload
    def channel(self, **params: Unpack[TwitchChannelStreamParams]) -> BinaryIO: ...
    @overload
    def channel(self, **params: Unpack[TwitchChannelTextResponseParams]) -> str: ...
    @overload
    def channel(self, **params: Unpack[TwitchChannelDefaultParams]) -> TwitchChannelResponse: ...
    @overload
    def channel_about(self, **params: Unpack[TwitchChannelAboutStreamParams]) -> BinaryIO: ...
    @overload
    def channel_about(self, **params: Unpack[TwitchChannelAboutTextResponseParams]) -> str: ...
    @overload
    def channel_about(self, **params: Unpack[TwitchChannelAboutDefaultParams]) -> TwitchChannelAboutResponse: ...
    @overload
    def channel_badges(self, **params: Unpack[TwitchChannelBadgesStreamParams]) -> BinaryIO: ...
    @overload
    def channel_badges(self, **params: Unpack[TwitchChannelBadgesTextResponseParams]) -> str: ...
    @overload
    def channel_badges(self, **params: Unpack[TwitchChannelBadgesDefaultParams]) -> TwitchChannelBadgesResponse: ...
    @overload
    def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsTextResponseParams]) -> str: ...
    @overload
    def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsDefaultParams]) -> TwitchChannelCollaboratorsResponse: ...
    @overload
    def channel_drops(self, **params: Unpack[TwitchChannelDropsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_drops(self, **params: Unpack[TwitchChannelDropsTextResponseParams]) -> str: ...
    @overload
    def channel_drops(self, **params: Unpack[TwitchChannelDropsDefaultParams]) -> TwitchChannelDropsResponse: ...
    @overload
    def channel_goals(self, **params: Unpack[TwitchChannelGoalsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_goals(self, **params: Unpack[TwitchChannelGoalsTextResponseParams]) -> str: ...
    @overload
    def channel_goals(self, **params: Unpack[TwitchChannelGoalsDefaultParams]) -> TwitchChannelGoalsResponse: ...
    @overload
    def channel_guests(self, **params: Unpack[TwitchChannelGuestsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_guests(self, **params: Unpack[TwitchChannelGuestsTextResponseParams]) -> str: ...
    @overload
    def channel_guests(self, **params: Unpack[TwitchChannelGuestsDefaultParams]) -> TwitchChannelGuestsResponse: ...
    @overload
    def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselStreamParams]) -> BinaryIO: ...
    @overload
    def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselTextResponseParams]) -> str: ...
    @overload
    def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselDefaultParams]) -> TwitchChannelHomeCarouselResponse: ...
    @overload
    def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsTextResponseParams]) -> str: ...
    @overload
    def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsDefaultParams]) -> TwitchChannelLeaderboardsResponse: ...
    @overload
    def channel_panels(self, **params: Unpack[TwitchChannelPanelsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_panels(self, **params: Unpack[TwitchChannelPanelsTextResponseParams]) -> str: ...
    @overload
    def channel_panels(self, **params: Unpack[TwitchChannelPanelsDefaultParams]) -> TwitchChannelPanelsResponse: ...
    @overload
    def channel_shell(self, **params: Unpack[TwitchChannelShellStreamParams]) -> BinaryIO: ...
    @overload
    def channel_shell(self, **params: Unpack[TwitchChannelShellTextResponseParams]) -> str: ...
    @overload
    def channel_shell(self, **params: Unpack[TwitchChannelShellDefaultParams]) -> TwitchChannelShellResponse: ...
    @overload
    def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsTextResponseParams]) -> str: ...
    @overload
    def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsDefaultParams]) -> TwitchChannelSupportButtonsResponse: ...
    @overload
    def clips(self, **params: Unpack[TwitchClipsStreamParams]) -> BinaryIO: ...
    @overload
    def clips(self, **params: Unpack[TwitchClipsTextResponseParams]) -> str: ...
    @overload
    def clips(self, **params: Unpack[TwitchClipsDefaultParams]) -> TwitchClipsResponse: ...
    @overload
    def schedule(self, **params: Unpack[TwitchScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[TwitchScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[TwitchScheduleDefaultParams]) -> TwitchScheduleResponse: ...
    @overload
    def search(self, **params: Unpack[TwitchSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TwitchSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TwitchSearchDefaultParams]) -> TwitchSearchResponse: ...
    @overload
    def streams(self, **params: Unpack[TwitchStreamsStreamParams]) -> BinaryIO: ...
    @overload
    def streams(self, **params: Unpack[TwitchStreamsTextResponseParams]) -> str: ...
    @overload
    def streams(self, **params: Unpack[TwitchStreamsDefaultParams]) -> TwitchStreamsResponse: ...
    @overload
    def team(self, **params: Unpack[TwitchTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[TwitchTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[TwitchTeamDefaultParams]) -> TwitchTeamResponse: ...
    @overload
    def top_games(self, **params: Unpack[TwitchTopGamesStreamParams]) -> BinaryIO: ...
    @overload
    def top_games(self, **params: Unpack[TwitchTopGamesTextResponseParams]) -> str: ...
    @overload
    def top_games(self, **params: Unpack[TwitchTopGamesDefaultParams]) -> TwitchTopGamesResponse: ...
    @overload
    def videos(self, **params: Unpack[TwitchVideosStreamParams]) -> BinaryIO: ...
    @overload
    def videos(self, **params: Unpack[TwitchVideosTextResponseParams]) -> str: ...
    @overload
    def videos(self, **params: Unpack[TwitchVideosDefaultParams]) -> TwitchVideosResponse: ...
    @overload
    def vod_comments(self, **params: Unpack[TwitchVodCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def vod_comments(self, **params: Unpack[TwitchVodCommentsTextResponseParams]) -> str: ...
    @overload
    def vod_comments(self, **params: Unpack[TwitchVodCommentsDefaultParams]) -> TwitchVodCommentsResponse: ...

OperationId = Literal[
    'twitch-category-banner',
    'twitch-category-directory',
    'twitch-channel',
    'twitch-channel-about',
    'twitch-channel-badges',
    'twitch-channel-collaborators',
    'twitch-channel-drops',
    'twitch-channel-goals',
    'twitch-channel-guests',
    'twitch-channel-home-carousel',
    'twitch-channel-leaderboards',
    'twitch-channel-panels',
    'twitch-channel-shell',
    'twitch-channel-support-buttons',
    'twitch-clips',
    'twitch-schedule',
    'twitch-search',
    'twitch-streams',
    'twitch-team',
    'twitch-top-games',
    'twitch-videos',
    'twitch-vod-comments',
]

class CrawloraClient:
    twitch: TwitchGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-category-banner'],
        params: TwitchCategoryBannerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchCategoryBannerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-category-directory'],
        params: TwitchCategoryDirectoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchCategoryDirectoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel'],
        params: TwitchChannelParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-about'],
        params: TwitchChannelAboutParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelAboutResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-badges'],
        params: TwitchChannelBadgesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelBadgesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-collaborators'],
        params: TwitchChannelCollaboratorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelCollaboratorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-drops'],
        params: TwitchChannelDropsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelDropsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-goals'],
        params: TwitchChannelGoalsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelGoalsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-guests'],
        params: TwitchChannelGuestsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelGuestsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-home-carousel'],
        params: TwitchChannelHomeCarouselParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelHomeCarouselResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-leaderboards'],
        params: TwitchChannelLeaderboardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelLeaderboardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-panels'],
        params: TwitchChannelPanelsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelPanelsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-shell'],
        params: TwitchChannelShellParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelShellResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-channel-support-buttons'],
        params: TwitchChannelSupportButtonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelSupportButtonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-clips'],
        params: TwitchClipsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchClipsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-schedule'],
        params: TwitchScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-search'],
        params: TwitchSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-streams'],
        params: TwitchStreamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchStreamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-team'],
        params: TwitchTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-top-games'],
        params: TwitchTopGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchTopGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-videos'],
        params: TwitchVideosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchVideosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['twitch-vod-comments'],
        params: TwitchVodCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchVodCommentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-category-banner'],
        params: TwitchCategoryBannerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchCategoryBannerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-category-directory'],
        params: TwitchCategoryDirectoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchCategoryDirectoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel'],
        params: TwitchChannelParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-about'],
        params: TwitchChannelAboutParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelAboutResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-badges'],
        params: TwitchChannelBadgesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelBadgesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-collaborators'],
        params: TwitchChannelCollaboratorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelCollaboratorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-drops'],
        params: TwitchChannelDropsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelDropsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-goals'],
        params: TwitchChannelGoalsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelGoalsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-guests'],
        params: TwitchChannelGuestsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelGuestsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-home-carousel'],
        params: TwitchChannelHomeCarouselParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelHomeCarouselResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-leaderboards'],
        params: TwitchChannelLeaderboardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelLeaderboardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-panels'],
        params: TwitchChannelPanelsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelPanelsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-shell'],
        params: TwitchChannelShellParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelShellResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-channel-support-buttons'],
        params: TwitchChannelSupportButtonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchChannelSupportButtonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-clips'],
        params: TwitchClipsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchClipsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-schedule'],
        params: TwitchScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-search'],
        params: TwitchSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-streams'],
        params: TwitchStreamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchStreamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-team'],
        params: TwitchTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-top-games'],
        params: TwitchTopGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchTopGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-videos'],
        params: TwitchVideosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchVideosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['twitch-vod-comments'],
        params: TwitchVodCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TwitchVodCommentsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class TwitchClient(CrawloraClient):
    def __enter__(self) -> TwitchClient: ...
    @overload
    def category_banner(self, **params: Unpack[TwitchCategoryBannerStreamParams]) -> BinaryIO: ...
    @overload
    def category_banner(self, **params: Unpack[TwitchCategoryBannerTextResponseParams]) -> str: ...
    @overload
    def category_banner(self, **params: Unpack[TwitchCategoryBannerDefaultParams]) -> TwitchCategoryBannerResponse: ...
    @overload
    def category_directory(self, **params: Unpack[TwitchCategoryDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    def category_directory(self, **params: Unpack[TwitchCategoryDirectoryTextResponseParams]) -> str: ...
    @overload
    def category_directory(self, **params: Unpack[TwitchCategoryDirectoryDefaultParams]) -> TwitchCategoryDirectoryResponse: ...
    @overload
    def channel(self, **params: Unpack[TwitchChannelStreamParams]) -> BinaryIO: ...
    @overload
    def channel(self, **params: Unpack[TwitchChannelTextResponseParams]) -> str: ...
    @overload
    def channel(self, **params: Unpack[TwitchChannelDefaultParams]) -> TwitchChannelResponse: ...
    @overload
    def channel_about(self, **params: Unpack[TwitchChannelAboutStreamParams]) -> BinaryIO: ...
    @overload
    def channel_about(self, **params: Unpack[TwitchChannelAboutTextResponseParams]) -> str: ...
    @overload
    def channel_about(self, **params: Unpack[TwitchChannelAboutDefaultParams]) -> TwitchChannelAboutResponse: ...
    @overload
    def channel_badges(self, **params: Unpack[TwitchChannelBadgesStreamParams]) -> BinaryIO: ...
    @overload
    def channel_badges(self, **params: Unpack[TwitchChannelBadgesTextResponseParams]) -> str: ...
    @overload
    def channel_badges(self, **params: Unpack[TwitchChannelBadgesDefaultParams]) -> TwitchChannelBadgesResponse: ...
    @overload
    def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsTextResponseParams]) -> str: ...
    @overload
    def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsDefaultParams]) -> TwitchChannelCollaboratorsResponse: ...
    @overload
    def channel_drops(self, **params: Unpack[TwitchChannelDropsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_drops(self, **params: Unpack[TwitchChannelDropsTextResponseParams]) -> str: ...
    @overload
    def channel_drops(self, **params: Unpack[TwitchChannelDropsDefaultParams]) -> TwitchChannelDropsResponse: ...
    @overload
    def channel_goals(self, **params: Unpack[TwitchChannelGoalsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_goals(self, **params: Unpack[TwitchChannelGoalsTextResponseParams]) -> str: ...
    @overload
    def channel_goals(self, **params: Unpack[TwitchChannelGoalsDefaultParams]) -> TwitchChannelGoalsResponse: ...
    @overload
    def channel_guests(self, **params: Unpack[TwitchChannelGuestsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_guests(self, **params: Unpack[TwitchChannelGuestsTextResponseParams]) -> str: ...
    @overload
    def channel_guests(self, **params: Unpack[TwitchChannelGuestsDefaultParams]) -> TwitchChannelGuestsResponse: ...
    @overload
    def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselStreamParams]) -> BinaryIO: ...
    @overload
    def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselTextResponseParams]) -> str: ...
    @overload
    def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselDefaultParams]) -> TwitchChannelHomeCarouselResponse: ...
    @overload
    def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsTextResponseParams]) -> str: ...
    @overload
    def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsDefaultParams]) -> TwitchChannelLeaderboardsResponse: ...
    @overload
    def channel_panels(self, **params: Unpack[TwitchChannelPanelsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_panels(self, **params: Unpack[TwitchChannelPanelsTextResponseParams]) -> str: ...
    @overload
    def channel_panels(self, **params: Unpack[TwitchChannelPanelsDefaultParams]) -> TwitchChannelPanelsResponse: ...
    @overload
    def channel_shell(self, **params: Unpack[TwitchChannelShellStreamParams]) -> BinaryIO: ...
    @overload
    def channel_shell(self, **params: Unpack[TwitchChannelShellTextResponseParams]) -> str: ...
    @overload
    def channel_shell(self, **params: Unpack[TwitchChannelShellDefaultParams]) -> TwitchChannelShellResponse: ...
    @overload
    def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsStreamParams]) -> BinaryIO: ...
    @overload
    def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsTextResponseParams]) -> str: ...
    @overload
    def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsDefaultParams]) -> TwitchChannelSupportButtonsResponse: ...
    @overload
    def clips(self, **params: Unpack[TwitchClipsStreamParams]) -> BinaryIO: ...
    @overload
    def clips(self, **params: Unpack[TwitchClipsTextResponseParams]) -> str: ...
    @overload
    def clips(self, **params: Unpack[TwitchClipsDefaultParams]) -> TwitchClipsResponse: ...
    @overload
    def schedule(self, **params: Unpack[TwitchScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[TwitchScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[TwitchScheduleDefaultParams]) -> TwitchScheduleResponse: ...
    @overload
    def search(self, **params: Unpack[TwitchSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TwitchSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TwitchSearchDefaultParams]) -> TwitchSearchResponse: ...
    @overload
    def streams(self, **params: Unpack[TwitchStreamsStreamParams]) -> BinaryIO: ...
    @overload
    def streams(self, **params: Unpack[TwitchStreamsTextResponseParams]) -> str: ...
    @overload
    def streams(self, **params: Unpack[TwitchStreamsDefaultParams]) -> TwitchStreamsResponse: ...
    @overload
    def team(self, **params: Unpack[TwitchTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[TwitchTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[TwitchTeamDefaultParams]) -> TwitchTeamResponse: ...
    @overload
    def top_games(self, **params: Unpack[TwitchTopGamesStreamParams]) -> BinaryIO: ...
    @overload
    def top_games(self, **params: Unpack[TwitchTopGamesTextResponseParams]) -> str: ...
    @overload
    def top_games(self, **params: Unpack[TwitchTopGamesDefaultParams]) -> TwitchTopGamesResponse: ...
    @overload
    def videos(self, **params: Unpack[TwitchVideosStreamParams]) -> BinaryIO: ...
    @overload
    def videos(self, **params: Unpack[TwitchVideosTextResponseParams]) -> str: ...
    @overload
    def videos(self, **params: Unpack[TwitchVideosDefaultParams]) -> TwitchVideosResponse: ...
    @overload
    def vod_comments(self, **params: Unpack[TwitchVodCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def vod_comments(self, **params: Unpack[TwitchVodCommentsTextResponseParams]) -> str: ...
    @overload
    def vod_comments(self, **params: Unpack[TwitchVodCommentsDefaultParams]) -> TwitchVodCommentsResponse: ...

class AsyncTwitchClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncTwitchClient: ...
    twitch: _AsyncTwitchGroup
    @overload
    async def category_banner(self, **params: Unpack[TwitchCategoryBannerStreamParams]) -> BinaryIO: ...
    @overload
    async def category_banner(self, **params: Unpack[TwitchCategoryBannerTextResponseParams]) -> str: ...
    @overload
    async def category_banner(self, **params: Unpack[TwitchCategoryBannerDefaultParams]) -> TwitchCategoryBannerResponse: ...
    @overload
    async def category_directory(self, **params: Unpack[TwitchCategoryDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category_directory(self, **params: Unpack[TwitchCategoryDirectoryTextResponseParams]) -> str: ...
    @overload
    async def category_directory(self, **params: Unpack[TwitchCategoryDirectoryDefaultParams]) -> TwitchCategoryDirectoryResponse: ...
    @overload
    async def channel(self, **params: Unpack[TwitchChannelStreamParams]) -> BinaryIO: ...
    @overload
    async def channel(self, **params: Unpack[TwitchChannelTextResponseParams]) -> str: ...
    @overload
    async def channel(self, **params: Unpack[TwitchChannelDefaultParams]) -> TwitchChannelResponse: ...
    @overload
    async def channel_about(self, **params: Unpack[TwitchChannelAboutStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_about(self, **params: Unpack[TwitchChannelAboutTextResponseParams]) -> str: ...
    @overload
    async def channel_about(self, **params: Unpack[TwitchChannelAboutDefaultParams]) -> TwitchChannelAboutResponse: ...
    @overload
    async def channel_badges(self, **params: Unpack[TwitchChannelBadgesStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_badges(self, **params: Unpack[TwitchChannelBadgesTextResponseParams]) -> str: ...
    @overload
    async def channel_badges(self, **params: Unpack[TwitchChannelBadgesDefaultParams]) -> TwitchChannelBadgesResponse: ...
    @overload
    async def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsTextResponseParams]) -> str: ...
    @overload
    async def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsDefaultParams]) -> TwitchChannelCollaboratorsResponse: ...
    @overload
    async def channel_drops(self, **params: Unpack[TwitchChannelDropsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_drops(self, **params: Unpack[TwitchChannelDropsTextResponseParams]) -> str: ...
    @overload
    async def channel_drops(self, **params: Unpack[TwitchChannelDropsDefaultParams]) -> TwitchChannelDropsResponse: ...
    @overload
    async def channel_goals(self, **params: Unpack[TwitchChannelGoalsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_goals(self, **params: Unpack[TwitchChannelGoalsTextResponseParams]) -> str: ...
    @overload
    async def channel_goals(self, **params: Unpack[TwitchChannelGoalsDefaultParams]) -> TwitchChannelGoalsResponse: ...
    @overload
    async def channel_guests(self, **params: Unpack[TwitchChannelGuestsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_guests(self, **params: Unpack[TwitchChannelGuestsTextResponseParams]) -> str: ...
    @overload
    async def channel_guests(self, **params: Unpack[TwitchChannelGuestsDefaultParams]) -> TwitchChannelGuestsResponse: ...
    @overload
    async def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselTextResponseParams]) -> str: ...
    @overload
    async def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselDefaultParams]) -> TwitchChannelHomeCarouselResponse: ...
    @overload
    async def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsTextResponseParams]) -> str: ...
    @overload
    async def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsDefaultParams]) -> TwitchChannelLeaderboardsResponse: ...
    @overload
    async def channel_panels(self, **params: Unpack[TwitchChannelPanelsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_panels(self, **params: Unpack[TwitchChannelPanelsTextResponseParams]) -> str: ...
    @overload
    async def channel_panels(self, **params: Unpack[TwitchChannelPanelsDefaultParams]) -> TwitchChannelPanelsResponse: ...
    @overload
    async def channel_shell(self, **params: Unpack[TwitchChannelShellStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_shell(self, **params: Unpack[TwitchChannelShellTextResponseParams]) -> str: ...
    @overload
    async def channel_shell(self, **params: Unpack[TwitchChannelShellDefaultParams]) -> TwitchChannelShellResponse: ...
    @overload
    async def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsTextResponseParams]) -> str: ...
    @overload
    async def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsDefaultParams]) -> TwitchChannelSupportButtonsResponse: ...
    @overload
    async def clips(self, **params: Unpack[TwitchClipsStreamParams]) -> BinaryIO: ...
    @overload
    async def clips(self, **params: Unpack[TwitchClipsTextResponseParams]) -> str: ...
    @overload
    async def clips(self, **params: Unpack[TwitchClipsDefaultParams]) -> TwitchClipsResponse: ...
    @overload
    async def schedule(self, **params: Unpack[TwitchScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[TwitchScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[TwitchScheduleDefaultParams]) -> TwitchScheduleResponse: ...
    @overload
    async def search(self, **params: Unpack[TwitchSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TwitchSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TwitchSearchDefaultParams]) -> TwitchSearchResponse: ...
    @overload
    async def streams(self, **params: Unpack[TwitchStreamsStreamParams]) -> BinaryIO: ...
    @overload
    async def streams(self, **params: Unpack[TwitchStreamsTextResponseParams]) -> str: ...
    @overload
    async def streams(self, **params: Unpack[TwitchStreamsDefaultParams]) -> TwitchStreamsResponse: ...
    @overload
    async def team(self, **params: Unpack[TwitchTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[TwitchTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[TwitchTeamDefaultParams]) -> TwitchTeamResponse: ...
    @overload
    async def top_games(self, **params: Unpack[TwitchTopGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def top_games(self, **params: Unpack[TwitchTopGamesTextResponseParams]) -> str: ...
    @overload
    async def top_games(self, **params: Unpack[TwitchTopGamesDefaultParams]) -> TwitchTopGamesResponse: ...
    @overload
    async def videos(self, **params: Unpack[TwitchVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def videos(self, **params: Unpack[TwitchVideosTextResponseParams]) -> str: ...
    @overload
    async def videos(self, **params: Unpack[TwitchVideosDefaultParams]) -> TwitchVideosResponse: ...
    @overload
    async def vod_comments(self, **params: Unpack[TwitchVodCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def vod_comments(self, **params: Unpack[TwitchVodCommentsTextResponseParams]) -> str: ...
    @overload
    async def vod_comments(self, **params: Unpack[TwitchVodCommentsDefaultParams]) -> TwitchVodCommentsResponse: ...

class _AsyncTwitchGroup:
    @overload
    async def category_banner(self, **params: Unpack[TwitchCategoryBannerStreamParams]) -> BinaryIO: ...
    @overload
    async def category_banner(self, **params: Unpack[TwitchCategoryBannerTextResponseParams]) -> str: ...
    @overload
    async def category_banner(self, **params: Unpack[TwitchCategoryBannerDefaultParams]) -> TwitchCategoryBannerResponse: ...
    @overload
    async def category_directory(self, **params: Unpack[TwitchCategoryDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category_directory(self, **params: Unpack[TwitchCategoryDirectoryTextResponseParams]) -> str: ...
    @overload
    async def category_directory(self, **params: Unpack[TwitchCategoryDirectoryDefaultParams]) -> TwitchCategoryDirectoryResponse: ...
    @overload
    async def channel(self, **params: Unpack[TwitchChannelStreamParams]) -> BinaryIO: ...
    @overload
    async def channel(self, **params: Unpack[TwitchChannelTextResponseParams]) -> str: ...
    @overload
    async def channel(self, **params: Unpack[TwitchChannelDefaultParams]) -> TwitchChannelResponse: ...
    @overload
    async def channel_about(self, **params: Unpack[TwitchChannelAboutStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_about(self, **params: Unpack[TwitchChannelAboutTextResponseParams]) -> str: ...
    @overload
    async def channel_about(self, **params: Unpack[TwitchChannelAboutDefaultParams]) -> TwitchChannelAboutResponse: ...
    @overload
    async def channel_badges(self, **params: Unpack[TwitchChannelBadgesStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_badges(self, **params: Unpack[TwitchChannelBadgesTextResponseParams]) -> str: ...
    @overload
    async def channel_badges(self, **params: Unpack[TwitchChannelBadgesDefaultParams]) -> TwitchChannelBadgesResponse: ...
    @overload
    async def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsTextResponseParams]) -> str: ...
    @overload
    async def channel_collaborators(self, **params: Unpack[TwitchChannelCollaboratorsDefaultParams]) -> TwitchChannelCollaboratorsResponse: ...
    @overload
    async def channel_drops(self, **params: Unpack[TwitchChannelDropsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_drops(self, **params: Unpack[TwitchChannelDropsTextResponseParams]) -> str: ...
    @overload
    async def channel_drops(self, **params: Unpack[TwitchChannelDropsDefaultParams]) -> TwitchChannelDropsResponse: ...
    @overload
    async def channel_goals(self, **params: Unpack[TwitchChannelGoalsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_goals(self, **params: Unpack[TwitchChannelGoalsTextResponseParams]) -> str: ...
    @overload
    async def channel_goals(self, **params: Unpack[TwitchChannelGoalsDefaultParams]) -> TwitchChannelGoalsResponse: ...
    @overload
    async def channel_guests(self, **params: Unpack[TwitchChannelGuestsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_guests(self, **params: Unpack[TwitchChannelGuestsTextResponseParams]) -> str: ...
    @overload
    async def channel_guests(self, **params: Unpack[TwitchChannelGuestsDefaultParams]) -> TwitchChannelGuestsResponse: ...
    @overload
    async def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselTextResponseParams]) -> str: ...
    @overload
    async def channel_home_carousel(self, **params: Unpack[TwitchChannelHomeCarouselDefaultParams]) -> TwitchChannelHomeCarouselResponse: ...
    @overload
    async def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsTextResponseParams]) -> str: ...
    @overload
    async def channel_leaderboards(self, **params: Unpack[TwitchChannelLeaderboardsDefaultParams]) -> TwitchChannelLeaderboardsResponse: ...
    @overload
    async def channel_panels(self, **params: Unpack[TwitchChannelPanelsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_panels(self, **params: Unpack[TwitchChannelPanelsTextResponseParams]) -> str: ...
    @overload
    async def channel_panels(self, **params: Unpack[TwitchChannelPanelsDefaultParams]) -> TwitchChannelPanelsResponse: ...
    @overload
    async def channel_shell(self, **params: Unpack[TwitchChannelShellStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_shell(self, **params: Unpack[TwitchChannelShellTextResponseParams]) -> str: ...
    @overload
    async def channel_shell(self, **params: Unpack[TwitchChannelShellDefaultParams]) -> TwitchChannelShellResponse: ...
    @overload
    async def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsStreamParams]) -> BinaryIO: ...
    @overload
    async def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsTextResponseParams]) -> str: ...
    @overload
    async def channel_support_buttons(self, **params: Unpack[TwitchChannelSupportButtonsDefaultParams]) -> TwitchChannelSupportButtonsResponse: ...
    @overload
    async def clips(self, **params: Unpack[TwitchClipsStreamParams]) -> BinaryIO: ...
    @overload
    async def clips(self, **params: Unpack[TwitchClipsTextResponseParams]) -> str: ...
    @overload
    async def clips(self, **params: Unpack[TwitchClipsDefaultParams]) -> TwitchClipsResponse: ...
    @overload
    async def schedule(self, **params: Unpack[TwitchScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[TwitchScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[TwitchScheduleDefaultParams]) -> TwitchScheduleResponse: ...
    @overload
    async def search(self, **params: Unpack[TwitchSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TwitchSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TwitchSearchDefaultParams]) -> TwitchSearchResponse: ...
    @overload
    async def streams(self, **params: Unpack[TwitchStreamsStreamParams]) -> BinaryIO: ...
    @overload
    async def streams(self, **params: Unpack[TwitchStreamsTextResponseParams]) -> str: ...
    @overload
    async def streams(self, **params: Unpack[TwitchStreamsDefaultParams]) -> TwitchStreamsResponse: ...
    @overload
    async def team(self, **params: Unpack[TwitchTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[TwitchTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[TwitchTeamDefaultParams]) -> TwitchTeamResponse: ...
    @overload
    async def top_games(self, **params: Unpack[TwitchTopGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def top_games(self, **params: Unpack[TwitchTopGamesTextResponseParams]) -> str: ...
    @overload
    async def top_games(self, **params: Unpack[TwitchTopGamesDefaultParams]) -> TwitchTopGamesResponse: ...
    @overload
    async def videos(self, **params: Unpack[TwitchVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def videos(self, **params: Unpack[TwitchVideosTextResponseParams]) -> str: ...
    @overload
    async def videos(self, **params: Unpack[TwitchVideosDefaultParams]) -> TwitchVideosResponse: ...
    @overload
    async def vod_comments(self, **params: Unpack[TwitchVodCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def vod_comments(self, **params: Unpack[TwitchVodCommentsTextResponseParams]) -> str: ...
    @overload
    async def vod_comments(self, **params: Unpack[TwitchVodCommentsDefaultParams]) -> TwitchVodCommentsResponse: ...

TwitchCategoryBannerDefaultParams = TypedDict('TwitchCategoryBannerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[str],
}, total=False)

TwitchCategoryBannerTextResponseParams = TypedDict('TwitchCategoryBannerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[str],
}, total=False)

TwitchCategoryBannerStreamParams = TypedDict('TwitchCategoryBannerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[str],
}, total=False)

TwitchCategoryDirectoryDefaultParams = TypedDict('TwitchCategoryDirectoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[str],
}, total=False)

TwitchCategoryDirectoryTextResponseParams = TypedDict('TwitchCategoryDirectoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[str],
}, total=False)

TwitchCategoryDirectoryStreamParams = TypedDict('TwitchCategoryDirectoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[str],
}, total=False)

TwitchChannelDefaultParams = TypedDict('TwitchChannelDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelTextResponseParams = TypedDict('TwitchChannelTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelStreamParams = TypedDict('TwitchChannelStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelAboutDefaultParams = TypedDict('TwitchChannelAboutDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelAboutTextResponseParams = TypedDict('TwitchChannelAboutTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelAboutStreamParams = TypedDict('TwitchChannelAboutStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelBadgesDefaultParams = TypedDict('TwitchChannelBadgesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelBadgesTextResponseParams = TypedDict('TwitchChannelBadgesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelBadgesStreamParams = TypedDict('TwitchChannelBadgesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelCollaboratorsDefaultParams = TypedDict('TwitchChannelCollaboratorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelCollaboratorsTextResponseParams = TypedDict('TwitchChannelCollaboratorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelCollaboratorsStreamParams = TypedDict('TwitchChannelCollaboratorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelDropsDefaultParams = TypedDict('TwitchChannelDropsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelDropsTextResponseParams = TypedDict('TwitchChannelDropsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelDropsStreamParams = TypedDict('TwitchChannelDropsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelGoalsDefaultParams = TypedDict('TwitchChannelGoalsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelGoalsTextResponseParams = TypedDict('TwitchChannelGoalsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelGoalsStreamParams = TypedDict('TwitchChannelGoalsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelGuestsDefaultParams = TypedDict('TwitchChannelGuestsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelGuestsTextResponseParams = TypedDict('TwitchChannelGuestsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelGuestsStreamParams = TypedDict('TwitchChannelGuestsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelHomeCarouselDefaultParams = TypedDict('TwitchChannelHomeCarouselDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelHomeCarouselTextResponseParams = TypedDict('TwitchChannelHomeCarouselTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelHomeCarouselStreamParams = TypedDict('TwitchChannelHomeCarouselStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelLeaderboardsDefaultParams = TypedDict('TwitchChannelLeaderboardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelLeaderboardsTextResponseParams = TypedDict('TwitchChannelLeaderboardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelLeaderboardsStreamParams = TypedDict('TwitchChannelLeaderboardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelPanelsDefaultParams = TypedDict('TwitchChannelPanelsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelPanelsTextResponseParams = TypedDict('TwitchChannelPanelsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelPanelsStreamParams = TypedDict('TwitchChannelPanelsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelShellDefaultParams = TypedDict('TwitchChannelShellDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelShellTextResponseParams = TypedDict('TwitchChannelShellTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelShellStreamParams = TypedDict('TwitchChannelShellStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchChannelSupportButtonsDefaultParams = TypedDict('TwitchChannelSupportButtonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
}, total=False)

TwitchChannelSupportButtonsTextResponseParams = TypedDict('TwitchChannelSupportButtonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
}, total=False)

TwitchChannelSupportButtonsStreamParams = TypedDict('TwitchChannelSupportButtonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
}, total=False)

TwitchClipsDefaultParams = TypedDict('TwitchClipsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
    'limit': NotRequired[int],
    'filter': NotRequired[Literal['last_day', 'last_week', 'last_month', 'all_time']],
}, total=False)

TwitchClipsTextResponseParams = TypedDict('TwitchClipsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
    'limit': NotRequired[int],
    'filter': NotRequired[Literal['last_day', 'last_week', 'last_month', 'all_time']],
}, total=False)

TwitchClipsStreamParams = TypedDict('TwitchClipsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
    'limit': NotRequired[int],
    'filter': NotRequired[Literal['last_day', 'last_week', 'last_month', 'all_time']],
}, total=False)

TwitchScheduleDefaultParams = TypedDict('TwitchScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'channel': Required[str],
    'weeks': NotRequired[int],
}, total=False)

TwitchScheduleTextResponseParams = TypedDict('TwitchScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'channel': Required[str],
    'weeks': NotRequired[int],
}, total=False)

TwitchScheduleStreamParams = TypedDict('TwitchScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'channel': Required[str],
    'weeks': NotRequired[int],
}, total=False)

TwitchSearchDefaultParams = TypedDict('TwitchSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchSearchTextResponseParams = TypedDict('TwitchSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchSearchStreamParams = TypedDict('TwitchSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchStreamsDefaultParams = TypedDict('TwitchStreamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchStreamsTextResponseParams = TypedDict('TwitchStreamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchStreamsStreamParams = TypedDict('TwitchStreamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchTeamDefaultParams = TypedDict('TwitchTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team': Required[str],
}, total=False)

TwitchTeamTextResponseParams = TypedDict('TwitchTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team': Required[str],
}, total=False)

TwitchTeamStreamParams = TypedDict('TwitchTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team': Required[str],
}, total=False)

TwitchTopGamesDefaultParams = TypedDict('TwitchTopGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

TwitchTopGamesTextResponseParams = TypedDict('TwitchTopGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

TwitchTopGamesStreamParams = TypedDict('TwitchTopGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)

TwitchVideosDefaultParams = TypedDict('TwitchVideosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'login': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchVideosTextResponseParams = TypedDict('TwitchVideosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'login': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchVideosStreamParams = TypedDict('TwitchVideosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'login': Required[str],
    'limit': NotRequired[int],
}, total=False)

TwitchVodCommentsDefaultParams = TypedDict('TwitchVodCommentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'video': Required[str],
    'offset': NotRequired[int],
}, total=False)

TwitchVodCommentsTextResponseParams = TypedDict('TwitchVodCommentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'video': Required[str],
    'offset': NotRequired[int],
}, total=False)

TwitchVodCommentsStreamParams = TypedDict('TwitchVodCommentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'video': Required[str],
    'offset': NotRequired[int],
}, total=False)

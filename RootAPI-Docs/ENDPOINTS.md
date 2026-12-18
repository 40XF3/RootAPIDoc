# Root API — Full endpoint catalog

Every service and method, with its request (`I`) and response (`O`) protobuf
message type. Call as `POST /<service>/<Method>` (see [ROOT_API.md](ROOT_API.md)).
Auth service methods are on `connect.rootapp.com`; everything else on `api.rootapp.com`.

### `connect.ConnectService`  — auth/session (host: `connect.rootapp.com`)

| Method | Notes |
|---|---|
| `PasswordSignIn` | username + password + device info + Turnstile token → access token (+ refresh token in `X-Root-Refresh-Token` header). Turnstile-gated. |
| `PasswordSignUp` | create account |
| `RefreshToken` | empty body + `x-root-refresh-token` header → `{ client_token }` (new access token) |
| `RevokeSession` | sign out / invalidate a session |
| `ChangePassword` | change password |
| `ForgotPassword` / `ResetPassword` / `ForgotUsername` | account recovery by email code |
| `ExchangeAuthCode` / `ExchangeSignupCode` / `ExchangeRegistrationCode` / `ExchangeReAuthCode` | one-time-code exchanges |
| `BeginReAuthAssertion` / `ReAuthenticate` | step-up re-auth |
| `BeginPasskeyRecovery` / `CompletePasskeyRecovery` / `SetPasswordAfterRecovery` | passkey recovery |
| `ListPasskeys` / `DeletePasskey` / `UpdatePasskeyDisplayName` | passkey management |
| `GetWebApiUrl` | service discovery |

### `root.AccessRuleGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `AccessRuleCreateRequest` | `AccessRuleCreateResponse` |
| `Edit` | `AccessRuleEditRequest` | `AccessRuleEditResponse` |
| `Update` | `AccessRuleUpdateRequest` | `AccessRuleUpdateResponse` |
| `ListByChannelOrChannelGroup` | `AccessRuleListByChannelOrChannelGroupRequest` | `AccessRuleListResponse` |
| `ListByRoleOrMember` | `AccessRuleListByRoleOrMemberRequest` | `AccessRuleListResponse` |
| `Get` | `AccessRuleGetRequest` | `AccessRuleResponse` |
| `Delete` | `AccessRuleDeleteRequest` | `AccessRuleDeleteResponse` |

### `root.AppReviewGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `AppReviewCreateRequest` | `AppReviewCreateResponse` |
| `Get` | `AppReviewGetRequest` | `AppReviewResponse` |
| `List` | `AppReviewListRequest` | `AppReviewListResponse` |
| `ListMine` | `Empty` | `AppReviewListResponse` |
| `Edit` | `AppReviewEditRequest` | `AppReviewEditResponse` |
| `Delete` | `AppReviewDeleteRequest` | `AppReviewDeleteResponse` |

### `root.AppStoreGrpcService`

| Method | Request | Response |
|---|---|---|
| `Get` | `AppStoreGetRequest` | `AppStoreGetResponse` |
| `GetGlobalSettings` | `AppStoreGetGlobalSettingsRequest` | `AppStoreGetGlobalSettingsResponse` |
| `List` | `AppStoreListRequest` | `AppStoreListResponse` |
| `Search` | `AppStoreSearchRequest` | `AppStoreSearchResponse` |
| `ListVersion` | `AppStoreListVersionRequest` | `AppStoreListVersionResponse` |
| `ListShort` | `AppStoreListShortRequest` | `AppStoreListShortResponse` |
| `Flag` | `AppStoreFlagRequest` | `AppStoreFlagResponse` |

### `root.AssetGrpcService`

| Method | Request | Response |
|---|---|---|
| `Get` | `AssetGetRequest` | `AssetGetResponse` |
| `GetUploadTokenStatus` | `AssetUploadTokenStatusRequest` | `AssetUploadTokenStatusResponse` |
| `AppCreate` | `AssetAppCreateRequest` | `AssetAppCreateResponse` |
| `LinkPrefetch` | `AssetLinkPrefetchRequest` | `AssetLinkPrefetchResponse` |

### `root.BillingGrpcService`

| Method | Request | Response |
|---|---|---|
| `ListProducts` | `BillingListProductsRequest` | `BillingListProductsResponse` |
| `UserGetPaymentStatus` | `BillingUserGetPaymentStatusRequest` | `BillingUserGetPaymentStatusResponse` |
| `UserListPayments` | `BillingUserListPaymentsRequest` | `BillingUserListPaymentsResponse` |
| `UserPurchaseCreate` | `BillingUserPurchaseCreateRequest` | `BillingUserPurchaseCreateResponse` |
| `UserSubscriptionCreate` | `BillingUserSubscriptionCreateRequest` | `BillingUserSubscriptionCreateResponse` |
| `UserSubscriptionCancel` | `BillingUserSubscriptionCancelRequest` | `BillingUserSubscriptionCancelResponse` |
| `UserSubscriptionCancelAll` | `BillingUserSubscriptionCancelAllRequest` | `BillingUserSubscriptionCancelAllResponse` |
| `UserSubscriptionList` | `BillingUserSubscriptionListRequest` | `BillingUserSubscriptionListResponse` |
| `UserStoreSubscriptionRegister` | `BillingUserStoreSubscriptionRegisterRequest` | `BillingUserStoreSubscriptionRegisterResponse` |
| `UserPaymentMethodList` | `BillingUserPaymentMethodListRequest` | `BillingUserPaymentMethodListResponse` |
| `UserPaymentMethodCreate` | `BillingUserPaymentMethodCreateRequest` | `BillingUserPaymentMethodCreateResponse` |
| `UserPaymentMethodDelete` | `BillingUserPaymentMethodDeleteRequest` | `BillingUserPaymentMethodDeleteResponse` |
| `UserPaymentMethodSetDefault` | `BillingUserPaymentMethodSetDefaultRequest` | `BillingUserPaymentMethodSetDefaultResponse` |

### `root.ChannelGroupGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `ChannelGroupCreateRequest` | `ChannelGroupCreateResponse` |
| `Get` | `ChannelGroupGetRequest` | `ChannelGroupResponse` |
| `List` | `ChannelGroupListRequest` | `ChannelGroupListResponse` |
| `Edit` | `ChannelGroupEditRequest` | `ChannelGroupEditResponse` |
| `Move` | `ChannelGroupMoveRequest` | `ChannelGroupMoveResponse` |
| `Delete` | `ChannelGroupDeleteRequest` | `ChannelGroupDeleteResponse` |

### `root.ChannelGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `ChannelCreateRequest` | `ChannelCreateResponse` |
| `Get` | `ChannelGetRequest` | `ChannelResponse` |
| `List` | `ChannelListRequest` | `ChannelListResponse` |
| `Move` | `ChannelMoveRequest` | `ChannelMoveResponse` |
| `Edit` | `ChannelEditRequest` | `ChannelEditResponse` |
| `Delete` | `ChannelDeleteRequest` | `ChannelDeleteResponse` |

### `root.CommunityAppGrpcService`

| Method | Request | Response |
|---|---|---|
| `Get` | `CommunityAppGetRequest` | `CommunityAppGetResponse` |
| `List` | `CommunityAppListRequest` | `CommunityAppListResponse` |
| `ListForMember` | `CommunityAppListForMemberRequest` | `CommunityAppListForMemberResponse` |
| `Add` | `CommunityAppAddRequest` | `CommunityAppAddResponse` |
| `Remove` | `CommunityAppRemoveRequest` | `CommunityAppRemoveResponse` |
| `UpdateVersion` | `CommunityAppUpdateVersionRequest` | `CommunityAppUpdateVersionResponse` |
| `SetSettings` | `CommunityAppSetSettingsRequest` | `CommunityAppSetSettingsResponse` |
| `SetButton` | `CommunityAppSetButtonRequest` | `CommunityAppSetButtonResponse` |
| `SetAppOrganizationAccess` | `CommunityAppSetAppOrganizationAccessRequest` | `CommunityAppSetAppOrganizationAccessResponse` |
| `GetSettings` | `CommunityAppGetSettingsRequest` | `CommunityAppGetSettingsResponse` |
| `Initialize` | `CommunityAppInitializeRequest` | `CommunityAppInitializeResponse` |
| `ListChannelGroups` | `CommunityAppListChannelGroupsRequest` | `CommunityAppListChannelGroupsResponse` |
| `ListChannelGroupsForAdd` | `CommunityAppListChannelGroupsForAddRequest` | `CommunityAppListChannelGroupsForAddResponse` |
| `SetDevSettings` | `CommunityAppSetDevSettingsRequest` | `CommunityAppSetDevSettingsResponse` |
| `SendNotification` | `CommunityAppSendNotificationRequest` | `CommunityAppSendNotificationResponse` |
| `SetChannelActivity` | `CommunityAppSetChannelActivityRequest` | `CommunityAppSetChannelActivityResponse` |

### `root.CommunityAppLogGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `CommunityAppLogCreateRequest` | `CommunityAppLogCreateResponse` |
| `Get` | `CommunityAppLogGetRequest` | `CommunityAppLogResponse` |
| `List` | `CommunityAppLogListRequest` | `CommunityAppLogListResponse` |

### `root.CommunityBillingGrpcService`

| Method | Request | Response |
|---|---|---|
| `AssignCore` | `CommunityBillingAssignCoreRequest` | `CommunityBillingAssignCoreResponse` |
| `ListCores` | `CommunityBillingListCoresRequest` | `CommunityBillingListCoresResponse` |
| `ScheduleCoreMove` | `CommunityBillingScheduleCoreMoveRequest` | `CommunityBillingScheduleCoreMoveResponse` |

### `root.CommunityDiscoveryGrpcService`

| Method | Request | Response |
|---|---|---|
| `Search` | `CommunityDiscoverySearchRequest` | `CommunityDiscoverySearchResponse` |
| `Join` | `CommunityDiscoveryJoinRequest` | `CommunityDiscoveryJoinResponse` |

### `root.CommunityEmojiGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `CommunityEmojiCreateRequest` | `CommunityEmojiCreateResponse` |
| `Get` | `CommunityEmojiGetRequest` | `CommunityEmojiResponse` |
| `List` | `CommunityEmojiListRequest` | `CommunityEmojiListResponse` |
| `ListMine` | `CommunityEmojiListMineRequest` | `CommunityEmojiListMineResponse` |
| `Delete` | `CommunityEmojiDeleteRequest` | `CommunityEmojiDeleteResponse` |
| `Resolve` | `CommunityEmojiResolveRequest` | `CommunityEmojiResolveResponse` |

### `root.CommunityGrpcService`

| Method | Request | Response |
|---|---|---|
| `ListMine` | `CommunityListMineRequest` | `CommunityMemberListResponse` |
| `GetExtended` | `CommunityGetExtendedRequest` | `CommunityGetExtendedResponse` |
| `GetForApp` | `CommunityGetForAppRequest` | `CommunityGetForAppResponse` |
| `Get` | `CommunityGetRequest` | `CommunityGetResponse` |
| `Attach` | `CommunityAttachRequest` | `CommunityAttachResponse` |
| `Detach` | `CommunityDetachRequest` | `CommunityDetachResponse` |
| `DetachMany` | `CommunityDetachManyRequest` | `CommunityDetachManyResponse` |
| `Leave` | `CommunityLeaveRequest` | `CommunityLeaveResponse` |
| `Create` | `CommunityCreateRequest` | `CommunityCreateResponse` |
| `Edit` | `CommunityEditRequest` | `CommunityEditResponse` |
| `Delete` | `CommunityDeleteRequest` | `CommunityDeleteResponse` |
| `OwnerEdit` | `CommunityOwnerEditRequest` | `CommunityOwnerEditResponse` |
| `SetDiscoverable` | `CommunitySetDiscoverableRequest` | `CommunitySetDiscoverableResponse` |
| `SetNotificationDefault` | `CommunitySetNotificationDefaultRequest` | `CommunitySetNotificationDefaultResponse` |

### `root.CommunityLogGrpcService`

| Method | Request | Response |
|---|---|---|
| `List` | `CommunityLogListRequest` | `CommunityLogListResponse` |

### `root.CommunityMemberBanGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `CommunityMemberBanCreateRequest` | `CommunityMemberBanResponse` |
| `CreateBulk` | `CommunityMemberBanCreateBulkRequest` | `CommunityMemberBanBulkResponse` |
| `Delete` | `CommunityMemberBanDeleteRequest` | `CommunityMemberBanDeleteResponse` |
| `Kick` | `CommunityMemberBanKickRequest` | `CommunityMemberBanKickResponse` |
| `KickBulk` | `CommunityMemberBanKickBulkRequest` | `CommunityMemberBanKickBulkResponse` |
| `List` | `CommunityMemberBanListRequest` | `CommunityMemberBanListResponse` |
| `Get` | `CommunityMemberBanGetRequest` | `CommunityMemberBanResponse` |

### `root.CommunityMemberGrpcService`

| Method | Request | Response |
|---|---|---|
| `Get` | `CommunityMemberGetRequest` | `CommunityMemberExtendedResponse` |
| `List` | `CommunityMemberListRequest` | `CommunityMemberExtendedListResponse` |
| `ListAll` | `CommunityMemberListAllRequest` | `CommunityMemberExtendedListResponse` |
| `Search` | `CommunityMemberSearchRequest` | `CommunityMemberSearchResponse` |
| `Edit` | `CommunityMemberEditRequest` | `CommunityMemberEditResponse` |
| `Move` | `CommunityMemberMoveRequest` | `CommunityMemberMoveResponse` |
| `SetFavorite` | `CommunityMemberSetFavoriteRequest` | `CommunityMemberSetFavoriteResponse` |
| `SetAgeVerified` | `CommunityMemberSetAgeVerifiedRequest` | `CommunityMemberSetAgeVerifiedResponse` |
| `SetNotificationSetting` | `CommunityMemberSetNotificationSettingRequest` | `CommunityMemberSetNotificationSettingResponse` |

### `root.CommunityMemberInviteGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `CommunityMemberInviteCreateRequest` | `CommunityMemberInviteResponse` |
| `Respond` | `CommunityMemberInviteRespondRequest` | `CommunityMemberInviteRespondResponse` |
| `LinkJoin` | `CommunityMemberInviteLinkJoinRequest` | `CommunityMemberInviteLinkJoinResponse` |
| `Delete` | `CommunityMemberInviteDeleteRequest` | `CommunityMemberInviteDeleteResponse` |
| `Get` | `CommunityMemberInviteGetRequest` | `CommunityMemberInviteResponse` |
| `List` | `CommunityMemberInviteListRequest` | `CommunityMemberInviteListResponse` |

### `root.CommunityMemberRoleGrpcService`

| Method | Request | Response |
|---|---|---|
| `Add` | `CommunityMemberRoleAddRequest` | `CommunityMemberRoleAddResponse` |
| `List` | `CommunityMemberRoleListRequest` | `CommunityMemberRoleListResponse` |
| `Remove` | `CommunityMemberRoleRemoveRequest` | `CommunityMemberRoleRemoveResponse` |
| `SetPrimary` | `CommunityMemberRoleSetPrimaryRequest` | `CommunityMemberRoleSetPrimaryResponse` |
| `AddSelf` | `CommunityMemberRoleAddSelfRequest` | `CommunityMemberRoleAddSelfResponse` |
| `RemoveSelf` | `CommunityMemberRoleRemoveSelfRequest` | `CommunityMemberRoleRemoveSelfResponse` |

### `root.CommunityRoleGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `CommunityRoleCreateRequest` | `CommunityRoleCreateResponse` |
| `Edit` | `CommunityRoleEditRequest` | `CommunityRoleEditResponse` |
| `Move` | `CommunityRoleMoveRequest` | `CommunityRoleMoveResponse` |
| `Delete` | `CommunityRoleDeleteRequest` | `CommunityRoleDeleteResponse` |
| `List` | `CommunityRoleListRequest` | `CommunityRoleListResponse` |
| `Get` | `CommunityRoleGetRequest` | `CommunityRoleResponse` |

### `root.DirectMessageGrpcService`

| Method | Request | Response |
|---|---|---|
| `List` | `DirectMessageListRequest` | `DirectMessageListResponse` |
| `Create` | `DirectMessageCreateRequest` | `DirectMessageCreateResponse` |
| `AddMembers` | `DirectMessageAddMembersRequest` | `DirectMessageAddMembersResponse` |
| `Find` | `DirectMessageFindRequest` | `DirectMessageFindResponse` |
| `RemoveUser` | `DirectMessageDeleteUserRequest` | `DirectMessageDeleteUserResponse` |
| `RingDecline` | `DirectMessageRingDeclineRequest` | `DirectMessageRingDeclineResponse` |
| `SetNotificationSetting` | `DirectMessageSetNotificationSettingRequest` | `DirectMessageSetNotificationSettingResponse` |

### `root.DirectoryGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `DirectoryCreateRequest` | `DirectoryCreateResponse` |
| `Edit` | `DirectoryEditRequest` | `DirectoryEditResponse` |
| `Move` | `DirectoryMoveRequest` | `DirectoryMoveResponse` |
| `Delete` | `DirectoryDeleteRequest` | `DirectoryDeleteResponse` |
| `Get` | `DirectoryGetRequest` | `DirectoryGetResponse` |
| `List` | `DirectoryListRequest` | `DirectoryListResponse` |
| `GetAll` | `DirectoryGetAllRequest` | `DirectoryGetAllResponse` |
| `ListAll` | `DirectoryListAllRequest` | `DirectoryListAllResponse` |

### `root.FileGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `FileCreateRequest` | `FileCreateResponse` |
| `Edit` | `FileEditRequest` | `FileEditResponse` |
| `Move` | `FileMoveRequest` | `FileMoveResponse` |
| `Search` | `FileSearchRequest` | `FileSearchResponse` |
| `SearchCommunity` | `FileSearchCommunityRequest` | `FileSearchCommunityResponse` |
| `Delete` | `FileDeleteRequest` | `FileDeleteResponse` |
| `List` | `FileListRequest` | `FileListResponse` |
| `Get` | `FileGetRequest` | `FileResponse` |
| `Download` | `FileDownloadRequest` | `FileDownloadResponse` |

### `root.FriendshipGroupGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `FriendshipGroupCreateRequest` | `FriendshipGroupCreateResponse` |
| `Delete` | `FriendshipGroupDeleteRequest` | `FriendshipGroupDeleteResponse` |
| `List` | `FriendshipGroupListRequest` | `FriendshipGroupListResponse` |
| `Edit` | `FriendshipGroupEditRequest` | `FriendshipGroupEditResponse` |
| `Move` | `FriendshipGroupMoveRequest` | `FriendshipGroupMoveResponse` |

### `root.FriendshipGrpcService`

| Method | Request | Response |
|---|---|---|
| `Delete` | `FriendshipDeleteRequest` | `FriendshipDeleteResponse` |
| `Move` | `FriendshipMoveRequest` | `FriendshipMoveResponse` |

### `root.FriendshipInviteGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `FriendshipInviteCreateRequest` | `FriendshipInviteCreateResponse` |
| `Respond` | `FriendshipInviteRespondRequest` | `FriendshipInviteRespondResponse` |

### `root.LinkGrpcService`

| Method | Request | Response |
|---|---|---|
| `CommunityInviteLinkCreate` | `CommunityInviteLinkCreateRequest` | `CommunityInviteLinkCreateResponse` |
| `CommunityInviteLinkGet` | `CommunityInviteLinkGetRequest` | `CommunityInviteLinkResponse` |
| `CommunityInviteLinkGetInfo` | `CommunityInviteLinkGetInfoRequest` | `CommunityInviteLinkGetInfoResponse` |
| `CommunityInviteLinkCodeExists` | `CommunityInviteLinkCodeExistsRequest` | `CommunityInviteLinkCodeExistsResponse` |
| `CommunityInviteLinkDelete` | `CommunityInviteLinkDeleteRequest` | `CommunityInviteLinkDeleteResponse` |
| `CommunityInviteLinkList` | `CommunityInviteLinkListRequest` | `CommunityInviteLinkListResponse` |
| `CommunityInviteLinkListMine` | `CommunityInviteLinkListMineRequest` | `CommunityInviteLinkListMineResponse` |
| `CommunityChannelCreate` | `LinkCommunityChannelCreateRequest` | `LinkCommunityChannelCreateResponse` |
| `CommunityMessageCreate` | `LinkCommunityMessageCreateRequest` | `LinkCommunityMessageCreateResponse` |
| `CommunityAppCreate` | `LinkCommunityAppCreateRequest` | `LinkCommunityAppCreateResponse` |
| `AppCreate` | `LinkAppCreateRequest` | `LinkAppCreateResponse` |

### `root.NotificationGrpcService`

| Method | Request | Response |
|---|---|---|
| `List` | `NotificationRequest` | `NotificationListResponse` |
| `CountUnviewed` | `NotificationCountUnviewedRequest` | `NotificationCountListResponse` |
| `SetViewed` | `NotificationSetViewedRequest` | `NotificationSetViewedResponse` |
| `SetContainerViewed` | `NotificationSetContainerViewedRequest` | `NotificationSetContainerViewedResponse` |
| `SetAllViewed` | `NotificationSetAllViewedRequest` | `NotificationSetAllViewedResponse` |
| `Delete` | `NotificationDeleteRequest` | `NotificationDeleteResponse` |
| `DeleteAll` | `NotificationDeleteAllRequest` | `NotificationDeleteAllResponse` |

### `root.SupportGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `SupportCreateRequest` | `SupportCreateResponse` |

### `root.UserCosmeticGrpcService`

| Method | Request | Response |
|---|---|---|
| `List` | `UserCosmeticListRequest` | `UserCosmeticListResponse` |
| `ListByUser` | `UserCosmeticListByUserRequest` | `UserCosmeticListByUserResponse` |
| `Claim` | `UserCosmeticClaimRequest` | `UserCosmeticClaimResponse` |
| `Sync` | `UserCosmeticSyncRequest` | `UserCosmeticSyncResponse` |
| `SetActive` | `UserCosmeticSetActiveRequest` | `UserCosmeticSetActiveResponse` |
| `SetFavorite` | `UserCosmeticSetFavoriteRequest` | `UserCosmeticSetFavoriteResponse` |
| `SetProfileBackground` | `UserCosmeticSetProfileBackgroundRequest` | `UserCosmeticSetProfileBackgroundResponse` |
| `GetBundle` | `UserCosmeticGetBundleRequest` | `UserCosmeticGetBundleResponse` |
| `GetBundlesByIds` | `UserCosmeticGetBundlesByIdsRequest` | `UserCosmeticGetBundlesByIdsResponse` |

### `root.UserFavoriteGifGrpcService`

| Method | Request | Response |
|---|---|---|
| `List` | `UserFavoriteGifListRequest` | `UserFavoriteGifListResponse` |
| `Create` | `UserFavoriteGifCreateRequest` | `UserFavoriteGifCreateResponse` |
| `Delete` | `UserFavoriteGifDeleteRequest` | `UserFavoriteGifDeleteResponse` |

### `root.UserGrpcService`

| Method | Request | Response |
|---|---|---|
| `GetSelf` | `UserGetSelfRequest` | `UserSelfResponse` |
| `Get` | `UserGetRequest` | `UserGetResponse` |
| `GetExtendedUsersById` | `UserGetExtendedUsersByIdRequest` | `UserListResponse` |
| `GetExtendedUsersByUsername` | `UserGetExtendedUsersByUsernameRequest` | `UserListResponse` |
| `SignIn` | `UserSignInRequest` | `UserTokenResponse` |
| `SetMaxOnlineStatus` | `UserSetMaxOnlineStatusRequest` | `UserSetMaxOnlineStatusResponse` |
| `SetDeviceOnlineStatus` | `UserSetDeviceOnlineStatusRequest` | `UserSetDeviceOnlineStatusResponse` |
| `GetNewHubserverEndpoint` | `UserGetNewHubserverRequest` | `HubServerEndpointResponse` |
| `SignUp` | `UserSignUpRequest` | `UserSignUpResponse` |
| `SignUpPasswordless` | `UserSignUpPasswordlessRequest` | `UserSignUpPasswordlessResponse` |
| `SignOut` | `UserSignOutRequest` | `UserSignOutResponse` |
| `SetPassword` | `UserSetPasswordRequest` | `UserSetPasswordResponse` |
| `ForgotPassword` | `UserForgotPasswordRequest` | `UserForgotPasswordResponse` |
| `ForgotUsername` | `UserForgotUsernameRequest` | `UserForgotUsernameResponse` |
| `ResetPassword` | `UserResetPasswordRequest` | `UserResetPasswordResponse` |
| `SetEmailVerificationCode` | `UserSetEmailVerificationCodeRequest` | `UserSetEmailVerificationCodeResponse` |
| `ResendEmailVerificationCode` | `UserResendEmailVerificationCodeRequest` | `UserResendEmailVerificationCodeResponse` |
| `SetUsername` | `UserSetUsernameRequest` | `UserSetUsernameResponse` |
| `SetProfilePicture` | `UserSetProfilePictureRequest` | `UserSetProfilePictureResponse` |
| `SetDescription` | `UserSetDescriptionRequest` | `UserSetDescriptionResponse` |
| `SetBanner` | `UserSetBannerRequest` | `UserSetBannerResponse` |
| `SetUserDefinedStatus` | `UserSetUserDefinedStatusRequest` | `UserSetUserDefinedStatusResponse` |
| `SendEmailChangeCode` | `UserSendEmailChangeCodeRequest` | `UserSendEmailChangeCodeResponse` |
| `SetEmailChangeCode` | `UserSetEmailChangeCodeRequest` | `UserSetEmailChangeCodeResponse` |
| `SetCommunityInviteRequirement` | `UserSetCommunityInviteRequirementRequest` | `UserSetCommunityInviteRequirementResponse` |
| `SetDirectMessageInviteRequirement` | `UserSetDirectMessageInviteRequirementRequest` | `UserSetDirectMessageInviteRequirementResponse` |
| `SetFriendshipInviteRequirement` | `UserSetFriendshipInviteRequirementRequest` | `UserSetFriendshipInviteRequirementResponse` |
| `FindByUsername` | `UserFindByUsernameRequest` | `UserShortListResponse` |
| `GetConnectionBetween` | `UserConnectionBetweenRequest` | `UserConnectionResponse` |
| `GetUserNote` | `UserGetNoteRequest` | `UserNoteResponse` |
| `SetUserNote` | `UserSetNoteRequest` | `UserSetNoteResponse` |
| `SetMobileNotificationToken` | `UserSetMobileNotificationTokenRequest` | `UserSetMobileNotificationTokenResponse` |
| `Delete` | `UserDeleteRequest` | `UserDeleteResponse` |
| `BlockList` | `UserBlockListRequest` | `UserBlockListResponse` |
| `BlockCreate` | `UserBlockCreateRequest` | `UserBlockCreateResponse` |
| `BlockDelete` | `UserBlockDeleteRequest` | `UserBlockDeleteResponse` |
| `Flag` | `UserFlagRequest` | `UserFlagResponse` |
| `RefreshToken` | `UserRefreshTokenRequest` | `UserRefreshTokenResponse` |

### `root.UserThemeGrpcService`

| Method | Request | Response |
|---|---|---|
| `List` | `UserThemeListRequest` | `UserThemeListResponse` |
| `Save` | `UserThemeSaveRequest` | `UserThemeSaveResponse` |
| `Delete` | `UserThemeDeleteRequest` | `UserThemeDeleteResponse` |
| `SetActive` | `UserThemeSetActiveRequest` | `UserThemeSetActiveResponse` |

### `root.WebRtcGrpcService`

| Method | Request | Response |
|---|---|---|
| `SetMuteAndDeafen` | `WebRtcSetMuteAndDeafenRequest` | `WebRtcSetMuteAndDeafenResponse` |
| `SetPause` | `WebRtcSetPauseRequest` | `WebRtcSetPauseResponse` |
| `SetMuteAndDeafenOther` | `WebRtcSetMuteAndDeafenOtherRequest` | `WebRtcSetMuteAndDeafenOtherResponse` |
| `GetIceInfo` | `WebRtcGetIceInfoRequest` | `WebRtcGetIceInfoResponse` |
| `SessionCreate` | `WebRtcSessionCreateRequest` | `WebRtcSessionCreateResponse` |
| `Renegotiate` | `WebRtcRenegotiateRequest` | `WebRtcRenegotiateResponse` |
| `TracksCreate` | `WebRtcTracksCreateRequest` | `WebRtcTracksCreateResponse` |
| `DataChannelsCreate` | `WebRtcDataChannelsCreateRequest` | `WebRtcDataChannelsCreateResponse` |
| `TracksClose` | `WebRtcTracksCloseRequest` | `WebRtcTracksCloseResponse` |
| `Detach` | `WebRtcDetachRequest` | `WebRtcDetachResponse` |
| `Kick` | `WebRtcKickRequest` | `WebRtcKickResponse` |
| `List` | `WebRtcListRequest` | `WebRtcListResponse` |
| `ListMine` | `WebRtcListMineRequest` | `WebRtcListMineResponse` |
| `ListTracksForSession` | `WebRtcListTracksForSessionRequest` | `WebRtcListTracksForSessionResponse` |

### `root.v2.MessageGrpcService`

| Method | Request | Response |
|---|---|---|
| `Create` | `MessageCreateRequest` | `MessageCreateResponse` |
| `Delete` | `MessageDeleteRequest` | `MessageDeleteResponse` |
| `Edit` | `MessageEditRequest` | `MessageEditResponse` |
| `Get` | `MessageGetRequest` | `MessageGetResponse` |
| `List` | `MessageListRequest` | `MessageListResponse` |
| `Flag` | `MessageFlagRequest` | `MessageFlagResponse` |
| `PinCreate` | `MessagePinCreateRequest` | `MessagePinCreateResponse` |
| `PinDelete` | `MessagePinDeleteRequest` | `MessagePinDeleteResponse` |
| `PinList` | `MessagePinListRequest` | `MessagePinListResponse` |
| `ReactionCreate` | `MessageReactionCreateRequest` | `MessageReactionCreateResponse` |
| `ReactionDelete` | `MessageReactionDeleteRequest` | `MessageReactionDeleteResponse` |
| `ReactionDeleteFull` | `MessageReactionDeleteFullRequest` | `MessageReactionDeleteFullResponse` |
| `Search` | `MessageSearchRequest` | `MessageSearchResponse` |
| `SearchContainer` | `MessageSearchContainersRequest` | `MessageSearchContainersResponse` |
| `SetTypingIndicator` | `MessageSetTypingIndicatorRequest` | `MessageSetTypingIndicatorResponse` |
| `SetViewTime` | `MessageSetViewTimeRequest` | `MessageSetViewTimeResponse` |

---

_35 services, 264 methods total (excludes auth service methods listed in ROOT_API.md §2)._

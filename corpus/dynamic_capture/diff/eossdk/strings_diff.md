# eossdk string-table drift

## eossdk#00_c65abd47aa78 -> eossdk#01_7c3310271c39
Added (5478):
  +  !"#$%bcdefghi23456789@ABCDEFGHIJKLMNO`a
  +  !SupportedH264DecoderCodecs
  +  &-6>JVeu
  +  - Body: %s
  +  Actual: 
  +  HandleLoginStatusChanged should transition Revoked->Inactive first
  +  InvalidAuth (deployment/token binding failure, not a lease loss).
  +  InvalidAuth (not a lease loss).
  +  RenewalHttp401Plain (transient).
  +  RenewalHttp404 (last-wins).
  +  RenewalHttp409 (newer lease exists; last-wins).
  +  ServiceUnavailable.
  +  Vp9FrameBuffers are still referenced during ~LibvpxVp9Decoder.
  +  Vp9FrameBuffers have been allocated by a Vp9FrameBufferPool (exceeding what is considered reasonable, 
  +  anyof 
  +  broadcasting to 
  +  empty
  +  encoder. Use fallback encoder.
  +  encoders.
  +  error code: 
  +  frames. Old offset: 
  +  image to 
  +  image to I420. Can't encode frame.
  +  noneof 
  +  not divisible by 
  +  num_temporal_layers: 
  +  passthrough %s (body: %s).
  +  passthrough %s.
  +  refered buffers 
  +  sinks.
  +  size 
  +  subsetof 
  +  success).
  +  that wasn't requested.
  +  to position 
  +  updated buffers 
  + !#),26<@FKPW[cgps~
  + !%(,037;?CGKOSX\`dimrvz
  + !%)-159=AEIMQUY]aeimquy}
  + !%)-159=BFJNRVZ^bfjnrvz~AEIMQUY]aeimquy}
  + !'1<EUdt
  + !(1:HYiy
  + !*1=JVdu
  + !.;HUbo|
  + !M4Decoder::iFrame(): Stuffing not supported!
  + !pending_frames_.empty()
  + "+4=IYhx
  + "/:HWfx
  + #'+/37;?CGKOSW[_cgkosw{
  + #(.3;DNXakz
  + #)/9ERap
  + #,6@KWcp~
  + $3BQ`paRC4%
  + %%PPBB
  + %4CRap
  + %5ASgw
  + %5DTccr
  + %s Connection to Epic Connect is disconnected. Waiting for the connection to re-subscribe. LocalUserId: %s
  + %s Connection to Epic Connect subscription is ready. LocalUserId: %s, Epic Connect Coordinates: %s
  + %s Failed - No connection to EpicConnect. LocalUserId: %s
  + %s Failed - No subscription to EpicConnect. LocalUserId: %s
  + %s Failed to register to Epic Connect subscribe completion handler. LocalUserId: %s
  + %s Failed to subscribe to the Epic Connect connection. LocalUserId: %s
  + %s State Changed from %s -> %s
  + %s received before Join response; failing the in-flight join from Epic Connect message. TicketId = %s, Result = %s
  + %s received before Join response; finalizing join from Epic Connect message. TicketId = %s
  + %s received before Register response; finalizing register from Epic Connect message. SessionId = %s, ServerId = %s
  + %s stale presence update: service timestamp is older than the cached state. LocalUserId=[%s] PresenceUserId=[%s] Namespace=[%s] Channel=[%s] Kind=[%s] IncomingSentAtMs=[%llu] CachedSentAtMs=[%llu] StaleByMs=[%lld] IncomingReceivedAtMs=[%llu] CachedReceivedAtMs=[%llu] CorrelationId=[%s] Policy=[%s]
  + %s: Result=%s HTTP code=%d.
  + %s: Result=[%s] HTTP code=%d.
  + %s_FMFTVideoEncoder_
  + &-4;BIP'.5<CJQX/6=DKRY`7>ELSZah?FMT[bipGNU\cjqxOV]dkry
  + &-4;BIP'.5<CJQX/6=DKRY`7>ELSZah?FMT[bipGNU\cjqxOV]dkryW^elsz_fmt{gnu|ov}w~
  + &0;DUcs
  + &5DSbq
  + &6EdsUds
  + '5DTfu
  + '6ETcr
  + 'ActivateObjects[Index]->ActivateObject(IID_PPV_ARGS(Encoder.GetInitReference()))' failed
  + 'Attributes->SetUINT32(CODECAPI_AVLowLatencyMode, 1)' failed
  + 'Attributes->SetUINT32(MF_TRANSFORM_ASYNC_UNLOCK, 1)' failed
  + 'Buffer->Lock(&BufferData, &BufferMaxLen, &BufferCurrentLen)' failed
  + 'Buffer->Unlock()' failed
  + 'CodecAPI->SetValue(&CODECAPI_AVEncMPVGOPSize, &Value)' failed
  + 'DXGIDevice->GetAdapter(DXGIAdapter.GetInitReference())' failed
  + 'DXGIResource->GetSharedHandle(&SharedHandle)' failed
  + 'Device->CreateTexture2D(&TextureDesc, NULL, InFrame.OutputTexture.GetInitReference())' failed
  + 'Device->QueryInterface(IID_PPV_ARGS(VideoDevice.GetInitReference()))' failed
  + 'Encoder->GetAttributes(Attributes.GetInitReference())' failed
  + 'Encoder->ProcessInput(EncoderInputStreamID, Sample, 0)' failed
  + 'Encoder->ProcessMessage(MFT_MESSAGE_COMMAND_DRAIN, EncoderOutputStreamID)' failed
  + 'Encoder->ProcessMessage(MFT_MESSAGE_COMMAND_FLUSH, EncoderInputStreamID)' failed
  + 'Encoder->ProcessMessage(MFT_MESSAGE_NOTIFY_BEGIN_STREAMING, EncoderInputStreamID)' failed
  + 'Encoder->ProcessMessage(MFT_MESSAGE_NOTIFY_START_OF_STREAM, EncoderInputStreamID)' failed
  + 'Encoder->ProcessMessage(MFT_MESSAGE_SET_D3D_MANAGER, reinterpret_cast<ULONG_PTR>(SharedResource->DXGIDeviceManager.GetReference()))' failed
  + 'Encoder->SetInputType(EncoderInputStreamID, InputType, 0)' failed
  + 'Encoder->SetOutputType(EncoderOutputStreamID, OutputType, 0)' failed
  + 'InEncoder->QueryInterface(IID_PPV_ARGS(CodecAPI.GetInitReference()))' failed
  + 'InInputTexture->GetDevice(IID_PPV_ARGS(OwnerDevice.GetInitReference()))' failed
  + 'InInputTexture->QueryInterface(IID_PPV_ARGS(DXGIResource.GetInitReference()))' failed
  + 'InputType->SetGUID(MF_MT_MAJOR_TYPE, MFMediaType_Video)' failed
  + 'InputType->SetGUID(MF_MT_SUBTYPE, EncoderInputFormat)' failed
  + 'InputType->SetUINT32(MF_MT_INTERLACE_MODE, MFVideoInterlace_Progressive)' failed
  + 'MFCreateDXGISurfaceBuffer(__uuidof(ID3D11Texture2D), InFrame.OutputTexture, 0, 0, InFrame.MediaBuffer.GetInitReference())' failed
  + 'MFCreateMediaType(InputType.GetInitReference())' failed
  + 'MFCreateMediaType(OutputType.GetInitReference())' failed
  + 'MFCreateSample(Sample.GetInitReference())' failed
  + 'MFSetAttributeRatio(InputType, MF_MT_FRAME_RATE, InputFPS, 1)' failed
  + 'MFSetAttributeRatio(OutputType, MF_MT_FRAME_RATE, InputFPS, 1)' failed
  + 'MFSetAttributeSize(InputType, MF_MT_FRAME_SIZE, OutputResolution.X, OutputResolution.Y)' failed
  + 'MFSetAttributeSize(OutputType, MF_MT_FRAME_SIZE, OutputResolution.X, OutputResolution.Y)' failed
  + 'MFTEnumEx(MFT_CATEGORY_VIDEO_ENCODER, EnumFlags, &InputInfo, &OutputInfo, &ActivateObjects, &ActivateObjectsCount)' failed
  + 'OutputBuffer.pSample->GetBufferByIndex(BufferIndex, Buffer.GetInitReference())' failed
  + 'OutputBuffer.pSample->GetBufferCount(&BufferCount)' failed
  + 'OutputBuffer.pSample->GetSampleTime(&SampleTime)' failed
  + 'OutputType->SetGUID(MF_MT_MAJOR_TYPE, MFMediaType_Video)' failed
  + 'OutputType->SetGUID(MF_MT_SUBTYPE, EncoderOutputFormat)' failed
  + 'OutputType->SetUINT32(MF_MT_ALL_SAMPLES_INDEPENDENT, 1)' failed
  + 'OutputType->SetUINT32(MF_MT_AVG_BITRATE, EncoderAverageBitrate)' failed
  + 'OutputType->SetUINT32(MF_MT_INTERLACE_MODE, MFVideoInterlace_Progressive)' failed
  + 'OwnerDevice->CreateSharedHandle(InInputTexture, NULL, GENERIC_ALL, *(SharedResource->SharedHandleNamePrefix + FString::FromInt(SharedResource->SharedHandleCount.Increment())), &Frame->SharedHandle)' failed
  + 'Result' failed
  + 'Sample->AddBuffer(InputBuffer)' failed
  + 'Sample->SetSampleTime(Frame.TimeStamp * 10)' failed
  + 'SharedResource->D3DDevice->OpenSharedResource(SharedHandle, IID_PPV_ARGS(Frame->InputTexture.GetInitReference()))' failed
  + 'SharedResource->D3DDeviceContext->QueryInterface(IID_PPV_ARGS(VideoContext.GetInitReference()))' failed
  + 'SharedResource->D3DDevice_1->OpenSharedResource1(Frame->SharedHandle, IID_PPV_ARGS(Frame->InputTexture.GetInitReference()))' failed
  + 'UE4DxDevice->QueryInterface(IID_PPV_ARGS(DXGIDevice.GetInitReference()))' failed
  + 'VideoContext->VideoProcessorBlt(VideoProcessor, InFrame.OutputView, 0, 1, &Stream)' failed
  + 'VideoDevice->CreateVideoProcessor(VideoProcessorEnumerator, 0, VideoProcessor.GetInitReference())' failed
  + 'VideoDevice->CreateVideoProcessorEnumerator(&ContentDesc, VideoProcessorEnumerator.GetInitReference())' failed
  + 'VideoDevice->CreateVideoProcessorInputView(InFrame.InputTexture, VideoProcessorEnumerator, &InputViewDesc, InFrame.InputView.GetInitReference())' failed
  + 'VideoDevice->CreateVideoProcessorOutputView(InFrame.OutputTexture, VideoProcessorEnumerator, &OutputViewDesc, InFrame.OutputView.GetInitReference())' failed
  + '}DwYr
  + ((77qqcc
  + (7FUds
  + (7FWgv
  + (State = %s)
  + (codec=
  + (is_forced=
  + ))88GGss
  + )6CSct
  + )7CPar
  + )8GVet
  + *** M4BitstreamParser::parseMPEG4ES: unknown start_code: 0x%x
  + *8HZhx
  + *9HWfu
  + *:..\lsp\third_party\opus\src\src\opus_decoder.c
  + ++EOSSDK+EOS-FN-43.10
  + +:IXgv
  + , Simulcast: {
  + , Singlecast: {
  + , active
  + , active_streams_count: 
  + , base_layer_speed = 
  + , but sync was at 
  + , capture frame features
  + , deblock_mode = 
  + , details: 
  + , high_layer_speed = 
  + , inactive
  + , interval (us) = 
  + , max_payload_size: 
  + , new offset: 
  + , separate_encoders_needed: 
  + , settings={number_of_cores: 
  + , the image was unexpectedly converted to 
  + ,,xxZZii
  + ,;JYhw
  + ,Video
  + -9GUdr
  + -<KZix
  + . Can't encode frame.
  + . Falling back to multi-encoder mode.
  + ..\lsp\api\video\i010_buffer.cc
  + ..\lsp\api\video\i422_buffer.cc
  + ..\lsp\api\video\i444_buffer.cc
  + ..\lsp\api\video_codecs\sdp_video_format.cc
  + ..\lsp\api\video_codecs\video_encoder_software_fallback_wrapper.cc
  + ..\lsp\common_video\video_frame_buffer_pool.cc
  + ..\lsp\media\engine\internal_decoder_factory.cc
  + ..\lsp\media\engine\simulcast_encoder_adapter.cc
  + ..\lsp\modules\video_coding\codecs\av1\dav1d_decoder.cc
  + ..\lsp\modules\video_coding\codecs\vp8\default_temporal_layers.cc
  + ..\lsp\modules\video_coding\codecs\vp8\libvpx_vp8_encoder.cc
  + ..\lsp\modules\video_coding\codecs\vp8\screenshare_layers.cc
  + ..\lsp\modules\video_coding\codecs\vp8\temporal_layers_checker.cc
  + ..\lsp\modules\video_coding\codecs\vp9\libvpx_vp9_decoder.cc
  + ..\lsp\modules\video_coding\codecs\vp9\libvpx_vp9_encoder.cc
  + ..\lsp\modules\video_coding\codecs\vp9\vp9_frame_buffer_pool.cc
  + ..\lsp\modules\video_coding\svc\simulcast_to_svc_converter.cc
  + ..\lsp\rtc_base\experiments\rate_control_settings.cc
  + ..\lsp\rtc_base\timestamp_aligner.cc
  + .?AV<lambda_0>@?0??Decode@Dav1dDecoder@?A0x4BE3F1E5@webrtc@@UEAAHAEBVEncodedImage@3@_J@Z@
  + .?AV<lambda_0>@?0??ReturnFrame@LibvpxVp9Decoder@webrtc@@AEAAHPEBUvpx_image@@IHPEBVColorSpace@3@@Z@
  + .?AV<lambda_1>@?0??Decode@Dav1dDecoder@?A0x4BE3F1E5@webrtc@@UEAAHAEBVEncodedImage@3@_J@Z@
  + .?AV<lambda_1>@?0??ReturnFrame@LibvpxVp9Decoder@webrtc@@AEAAHPEBUvpx_image@@IHPEBVColorSpace@3@@Z@
  + .?AV<lambda_2>@?0??ReturnFrame@LibvpxVp9Decoder@webrtc@@AEAAHPEBUvpx_image@@IHPEBVColorSpace@3@@Z@
  + .?AV<lambda_3>@?0??ReturnFrame@LibvpxVp9Decoder@webrtc@@AEAAHPEBUvpx_image@@IHPEBVColorSpace@3@@Z@
  + .?AV<lambda_4>@?0??ReturnFrame@LibvpxVp9Decoder@webrtc@@AEAAHPEBUvpx_image@@IHPEBVColorSpace@3@@Z@
  + .?AV<lambda_5>@?0??ReturnFrame@LibvpxVp9Decoder@webrtc@@AEAAHPEBUvpx_image@@IHPEBVColorSpace@3@@Z@
  + .?AV?$TFunction@$$A6APEB_WAEBVFString@@@Z@@
  + .BackendEnvironmentConfig.
  + .PendingSessionAssignments
  + .PendingTicketAssignments
  + .RemainingPlaytimeLimits
  + .SerializerConfig
  + .SessionConfig
  + .TicketConfig
  + .WorldInventory
  + .didat$6
  + .rodata
  + /GameClips
  + /api/lease/{deploymentId}
  + /api/v1/{namespace}/gallery/{ownerId}/media
  + /api/v1/{namespace}/gallery/{ownerId}/media/{mediaId}/complete
  + /app_installation/status
  + /v1/admin/{namespace}/conversations
  + /v1/admin/{namespace}/conversations/{conversationId}
  + /v1/admin/{namespace}/conversations/{conversationId}/members
  + /v1/epic-settings/public/users/{userId}
  + /v1/epic-settings/public/users/{userId}/create-pin
  + /v1/epic-settings/public/users/{userId}/request-consent
  + /v1/epic-settings/public/users/{userId}/values
  + /v1/epic-settings/public/users/{userId}/verify-pin
  + /v1/playtime/account/{accountId}/product/{productId}
  + /v1/playtime/account/{accountId}/product/{productId}/grant
  + /v1/playtime/account/{accountId}/product/{productId}/heartbeat
  + /v1/playtime/account/{accountId}/product/{productId}/request
  + /v1/public/{namespace}/conversations
  + /v1/public/{namespace}/conversations/dm/{fromAccountId}/{toAccountId}
  + /v1/public/{namespace}/conversations/{conversationId}
  + /v1/public/{namespace}/conversations/{conversationId}/friends/{accountId}
  + /v1/public/{namespace}/conversations/{conversationId}/invites/{accountId}
  + /v1/public/{namespace}/conversations/{conversationId}/members
  + /v1/public/{namespace}/conversations/{conversationId}/members/{accountId}
  + /v1/public/{namespace}/conversations/{conversationId}/messages
  + /v1/public/{namespace}/conversations/{conversationId}/reportable-messages
  + /v1/public/{namespace}/dm/{fromAccountId}/{toAccountId}
  + /v1/public/{namespace}/tts/synthesize
  + /v1/public/{namespace}/tts/synthesize/async
  + /v1/public/{namespace}/tts/{id}
  + /v1/public/{namespace}/users/{accountId}/conversations
  + /v1/public/{namespace}/users/{accountId}/conversations/dm/{toAccountId}
  + /v1/public/{namespace}/users/{accountId}/conversations/{conversationId}
  + /v1/public/{namespace}/users/{accountId}/summary
  + /v1/public/{namespace}/whisper/{fromAccountId}/{toAccountId}
  + /v1/session/{sessionId}
  + /v1/{deployment}/definitions/leaderboards/{leaderboardName}
  + /v1/{deployment}/leaderboards/{leaderboardName}/{playerId}
  + /v2/groups/{groupId}/parties/current/join
  + /v2/parties
  + /v2/parties/{partyId}
  + /v2/parties/{partyId}/members/{accountId}/conferences/connection
  + /v2/parties/{partyId}/members/{accountId}/disconnect
  + /v2/parties/{partyId}/members/{accountId}/join
  + /v2/parties/{partyId}/members/{accountId}/keep-alive
  + /v2/parties/{partyId}/members/{accountId}/meta
  + /v2/parties/{partyId}/members/{leaverId}
  + /v2/parties/{partyId}/members/{newLeadId}/promote
  + /v2/users/{accountId}
  + /v2/users/{inviteeId}/invites/incoming
  + /v2/users/{inviteeId}/invites/{inviterId}
  + /v2/users/{inviteeId}/invites/{sourceId}
  + /v2/users/{requesteeId}/joinRequests/{requesterId}
  + /v2/{deploymentId}/lobby
  + /v2/{deploymentId}/lobby/{lobbyId}/member/{playerId}/kick
  + /v2/{deploymentId}/lobby/{lobbyId}/start
  + /v2/{deploymentId}/parties/{partyId}/members/{accountId}/connect
  + /v2/{deploymentId}/parties/{partyId}/members/{accountId}/disconnect
  + /v2/{deploymentId}/parties/{partyId}/members/{accountId}/leadership/yield
  + /v2/{deploymentId}/session/backfill/register
  + /v2/{deploymentId}/session/backfill/{sessionId}
  + /v2/{deploymentId}/session/register
  + /v2/{deploymentId}/session/{sessionId}/assignment/acknowledge
  + /v2/{deploymentId}/session/{sessionId}/deregister
  + /v2/{deploymentId}/session/{sessionId}/heartbeat
  + /v2/{deploymentId}/ticket/join
  + /v2/{deploymentId}/ticket/{ticketId}/close
  + /v2/{deploymentId}/ticket/{ticketId}/heartbeat
  + /v2/{deploymentId}/ticket/{ticketId}/pauseQueue
  + /v2/{deploymentId}/ticket/{ticketId}/popQueue
  + /v2/{deploymentId}/ticket/{ticketId}/resumeQueue
  + /v2/{deploymentId}/users/{accountId}
  + /v3/{deployment}/locks/{sessionLockId}
  + /v3/{deployment}/players
  + /v3/{deployment}/players/lock/{sessionLockId}
  + /v3/{deployment}/players/{playerId}/metadata/{inventoryName}/versions
  + /v3/{deployment}/players/{playerId}/versions/{versionId}/{inventoryName}
  + /v3/{deployment}/players/{playerId}/{inventoryName}
  + /v3/{deployment}/players/{playerId}/{inventoryName}/lock/{sessionLockId}
  + /v3/{deployment}/transactions/{transactionId}
  + /v3/{deployment}/worlds
  + /v3/{deployment}/worlds/{worldId}/metadata/layers/{layerId}/versions
  + /v3/{deployment}/worlds/{worldId}/metadata/players/{playerId}/inventories/{inventoryName}/versions
  + /v3/{deployment}/worlds/{worldId}/players/{playerId}/inventories/{inventoryName}
  + /v3/{deployment}/worlds/{worldId}/versions/{versionId}/layers/{layerId}
  + /v3/{deployment}/worlds/{worldId}/versions/{versionId}/players/{playerId}/inventories/{inventoryName}
  + /v3/{deployment}/worlds/{worldId}/versions/{versionId}/tiles/{tileId}/layers/{layerId}
  + /v4/{deployment}/players
  + /v4/{deployment}/transactions
  + /v4/{deployment}/transactions/{transactionId}
  + 0 == libyuv::I420Rotate( src.DataY(), src.StrideY(), src.DataU(), src.StrideU(), src.DataV(), src.StrideV(), buffer->MutableDataY(), buffer->StrideY(), buffer->MutableDataU(), buffer->StrideU(), buffer->MutableDataV(), buffer->StrideV(), src.width(), src.height(), static_cast<libyuv::RotationMode>(rotation))
  + 0BvBvBvBvBvBvBvBv
  + 12569:=>ABEFIJMNabefijmnQRUVYZ]^qruvyz}~
  + 3pwpwpwpwpwpwpwpw
  + 4:2:0 color format requires profile 0 or 2
  + 4:2:0 color not supported in profile 1 or 3
  + 4:4:4 color not supported in profile 0 or 2
  + 4<CMZdx
  + 4IntegratedSteam
  + 4wLgmX
  + 6AudioAdminDisabled
  + 7yQUSG|3''i
  + < EMPTY >
  + <>@B`bDFdfHJhjLNlnPRprTVtvXZxz\^|~
  + <invalid interface>
  + <redacted>
  + == [Http Request for Task: %s, %s] ==
  + == [Http Response for Task: %s, %s] ==
  + =>ABabEFefIJijMNmnQRqrUVuvYZyz]^}~
  + >?@ABCDEFGHI
  + >FLXes
  + ????ZZZZ
  + ??_7?$basic_ostream@DU?$char_traits@D@std@@@std@@6B@
  + ?GMXbl{
  + ?num_temporal_layers == 3
  + @A@A@A@AABABBCBCBCBCDEDECDCDFGFGDEDEHIHIEFEFJKJKFGFGLMLMGHGHNONO@A@A
  + @AABBCCDDEEFFGGHHIIJJKKLLMMNNOOP
  + @ABCDEFGHIJKLMNO
  + @ffffff
  + A lease-protected service rejected the request (%s) for user %p (state %d); renewal cannot fix this, so no action is taken.
  + A stream must start with a complete key frame
  + A>;;;:?ADIORU\beiovwy~
  + AAAAAAAAAAAAAAAA
  + ABEFIJMN
  + ABI version mismatch
  + ACCEPT
  + ACEGIKMO
  + AGE_VERIFICATION
  + APPP#2
  + ASSIGNMENT_CONFIRMATION_PENDING
  + ASSIGNMENT_FINISHED
  + ASSIGNMENT_FINISHED_BACKFILL_SESSION_REQUEUED
  + AccessTokenRefreshThreshold %s: %.1fs -> %.1fs
  + AchievementsQueryDefinitionsTask
  + AchievementsQueryPlayerAchievementsTask
  + AchievementsUnlockAchievementsTask
  + AcknowledgeAssignment
  + AcquireBackoffJitterMax
  + AcquireBackoffJitterMin
  + AcquireLease callback: context expired (logout/release), discarding result for user %p
  + AcquireLease: HTTP 403 authorization_failed for user %p (check deployment/identity/token/scope binding); failing open and pausing retries until the Connect token, login or configuration changes.
  + AcquireLease: LeaseConflict (409) for user %p
  + AcquireLease: LocalUserId is null
  + AcquireLease: acquire already in-flight for user %p (exp=%lld), no-op
  + AcquireLease: failed with result %d for user %p
  + AcquireLease: lease acquisition is not enabled for this deployment (user %p); continuing without a lease
  + AcquireLease: platform expired, cannot dispatch task for user %p
  + AcquireLease: user %p already Active, no-op
  + AcquireLease: user %p has no lease state, no-op
  + AcquireLease: user %p holds a stale lease and is retrying renewal, no-op
  + AcquireLease: user %p is Disabled, no-op
  + AcquireLease: user %p is Revoked 
  + AcquireLease: user %p renewal in flight, no-op
  + AcquireLeaseConflict
  + AcquirePollIntervalSeconds
  + Acquired
  + Acquiring
  + AddConversationMembersFN
  + AddConversationMembersTaskFN
  + AddGroupConversationMembers
  + AddNotifyLobbyMemberRemoved: Unrecognized removal reason. LobbyId = %s, Reason = %s
  + AddNotifyTicketStatusChanged: Unrecognized ticket status stage. TicketId = %s, Stage = %s
  + Adding weblinks subscription [%i] for [%s]
  + AdminAddConversationMembers
  + AdminAddConversationMembersTaskFN
  + AdminCreateConversation
  + AdminCreateConversationTaskFN
  + AdminDeleteConversation
  + AdminDeleteConversationTaskFN
  + AdminRemoveConversationMembers
  + AdminRemoveConversationMembersTaskFN
  + All inventories locked
  + Altret buffer not referenced, but present in search order.
  + Application video decoder allocation interface returned %d for GetD3DDevice()
  + Arf buffer was not updated during pattern cycle.
  + AssignmentDecision
  + AssignmentRecievedToResponseTime
  + AssignmentResponseSentToFinalizedTime
  + Attaching CTC to purchase-token request: type=[%s], catalogRegion=[%s], externalPurchaseToken=[%s]
  + Attempting to open an inventory that was already open. Please close the previous instance and try again.
  + Attempting to open an inventory that was already open. Please close the previous instance and try again. InventoryName = %s
  + Attempting to open an inventory whose previous open is still in flight. Please wait for the previous EOS_Inventory_Open to complete. InventoryName = %s
  + Attempting to read from audio ringbuffer for segment that was already flushed.
  + AttributeData.Value.AtUtf8Array[%d]
  + Audio buffer underrun - inserted %lld frames, skipped %lld frames.
  + AudioConcealedMsWorstInterval
  + AudioConcealmentObservedSeconds
  + AudioConcealmentSecondsAtOrAbove5Pct
  ... +5078 more
Removed (534):
  - %s::CompletionCallback
  - ++EOSSDK+EOS-FN-43.00
  - ..\lsp\third_party\opus\src\src\opus_decoder.c
  - 0Enull
  - 6Playing
  - ??1?$basic_ostream@DU?$char_traits@D@std@@@std@@UEAA@XZ
  - ?_Pninc@?$basic_streambuf@DU?$char_traits@D@std@@@std@@IEAAPEADXZ
  - AddUser
  - AecMode
  - AudioAdminDisabled
  - BeginLoad
  - BeginSession
  - BlockParticipant
  - CUpdateAEC
  - CUpdateAGC
  - CancelPendingRequests %d requests Reason: %s
  - ChangeAudioMuteState
  - CryptMsgGetParam
  - D@previous_sequence_index >= 0
  - DPoP-Nonce
  - DUMPREQ
  - DpopIssuedAtOffsetSeconds
  - ECommerce
  - EOS_AntiCheatClient_Reserved01
  - EOS_AntiCheatClient_Reserved01 - One or more parameters are null
  - EOS_Auth_AddNotifyAccessTokenOverrideRequested
  - EOS_Auth_AddNotifyAccessTokenOverrideRequested - One or more parameters are null
  - EOS_Auth_ConfigureDpop
  - EOS_Auth_ConfigureDpop - One or more parameters are null
  - EOS_Auth_InvalidDpopNonce
  - EOS_Auth_InvalidDpopProof
  - EOS_Auth_RemoveNotifyAccessTokenOverrideRequested
  - EOS_Auth_RemoveNotifyAccessTokenOverrideRequested - One or more parameters are null
  - EOS_Auth_SetAccessTokenOverride
  - EOS_Auth_SetAccessTokenOverride - One or more parameters are null
  - EOS_Auth_UnconfigureDpop
  - EOS_Auth_UnconfigureDpop - One or more parameters are null
  - EOS_PartyFeature_AddNotifyAudioOutputStateChanged
  - EOS_PartyFeature_AddNotifyAudioOutputStateChanged - One or more parameters are null
  - EOS_PartyFeature_AddNotifyLeaveAnalytics
  - EOS_PartyFeature_AddNotifyLeaveAnalytics - One or more parameters are null
  - EOS_PartyFeature_AddNotifyParticipantStatusChanged
  - EOS_PartyFeature_AddNotifyParticipantStatusChanged - One or more parameters are null
  - EOS_PartyFeature_AddNotifySendingUpdated
  - EOS_PartyFeature_AddNotifySendingUpdated - One or more parameters are null
  - EOS_PartyFeature_BlockParticipant
  - EOS_PartyFeature_BlockParticipant - One or more parameters are null
  - EOS_PartyFeature_GetAudioState
  - EOS_PartyFeature_GetAudioState - One or more parameters are null
  - EOS_PartyFeature_LeaveRoom
  - EOS_PartyFeature_LeaveRoom - One or more parameters are null
  - EOS_PartyFeature_RemoveNotifyAudioOutputStateChanged
  - EOS_PartyFeature_RemoveNotifyAudioOutputStateChanged - One or more parameters are null
  - EOS_PartyFeature_RemoveNotifyLeaveAnalytics
  - EOS_PartyFeature_RemoveNotifyLeaveAnalytics - One or more parameters are null
  - EOS_PartyFeature_RemoveNotifyParticipantStatusChanged
  - EOS_PartyFeature_RemoveNotifyParticipantStatusChanged - One or more parameters are null
  - EOS_PartyFeature_RemoveNotifySendingUpdated
  - EOS_PartyFeature_RemoveNotifySendingUpdated - One or more parameters are null
  - EOS_PartyFeature_RestartAudioInputDevice
  - EOS_PartyFeature_RestartAudioInputDevice - One or more parameters are null
  - EOS_PartyFeature_ResumeRecording
  - EOS_PartyFeature_ResumeRecording - One or more parameters are null
  - EOS_PartyFeature_SuspendRecording
  - EOS_PartyFeature_SuspendRecording - One or more parameters are null
  - EOS_PartyFeature_UpdateSending
  - EOS_PartyFeature_UpdateSending - One or more parameters are null
  - EOS_Platform_GetPartyFeatureInterface
  - EOS_Platform_GetPartyFeatureInterface - One or more parameters are null
  - EOS_UI_AddNotifyAudioChimeRequested
  - EOS_UI_AddNotifyAudioChimeRequested - One or more parameters are null
  - EOS_UI_AddNotifyBadgeCountUpdated
  - EOS_UI_AddNotifyBadgeCountUpdated - One or more parameters are null
  - EOS_UI_AddNotifyLoadSettingsRequested
  - EOS_UI_AddNotifyNotificationReceived
  - EOS_UI_AddNotifyNotificationReceived - One or more parameters are null
  - EOS_UI_RemoveNotifyAudioChimeRequested
  - EOS_UI_RemoveNotifyAudioChimeRequested - One or more parameters are null
  - EOS_UI_RemoveNotifyBadgeCountUpdated
  - EOS_UI_RemoveNotifyBadgeCountUpdated - One or more parameters are null
  - EOS_UI_RemoveNotifyNotificationReceived
  - EOS_UI_RemoveNotifyNotificationReceived - One or more parameters are null
  - EOS_UI_SendNotification
  - EOS_UI_SendNotification - One or more parameters are null
  - EcomCachedDataTTL
  - EcomMaxNamesPerEntitlementsQuery
  - EnableHighpassFilter
  - Epic Connect Messaging: Received Epic Connect Message. MessageType=[%s], SubscriptionId=[%s]
  - Epic Connect Messaging: Received EpicConnect Stomp Message. MessageType=[%s], CorrelationId=[%s], SubscriptionId=[%s], Message=[%s]
  - Epic::OnlineServices::FPartyFeatureClient::Init
  - Epic::OnlineServices::FPartyFeatureClient::PreShutdown
  - Epic::OnlineServices::FPartyFeatureClient::Shutdown
  - Epic::OnlineServices::FPartyFeatureClient::Tick
  - Epic::OnlineServices::FTelemetryClient::Init
  - Epic::OnlineServices::FTelemetryClient::PreShutdown
  - Epic::OnlineServices::FTelemetryClient::Tick
  - FAchievementsQueryDefinitionsTask
  - FAchievementsQueryPlayerAchievementsTask
  - FAchievementsUnlockAchievementsTask
  - FCerberusConnectTask
  - FCerberusSendMessageTask
  - FClientMessageTask
  - FConnectCreateDeviceIdTask
  - FConnectCreateUserTask
  - FConnectDeleteDeviceIdTask
  - FConnectFetchPublicKeysTask
  - FConnectGenerateClientAuthTask
  - FConnectLinkUserTask
  - FConnectLoginTask
  - FConnectQueryUserTask
  - FConnectTokenExchangeTask
  - FConnectTransferDeviceIdAccountTask
  - FConnectUnlinkUserTask
  - FConnectUserFromExternalMappingTask
  - FCreatePlayerSanctionAppealTask
  - FCreatePlayerSessionTask
  - FCustomInvitesSendCustomInviteTask
  - FCustomInvitesSendSignalTask
  - FFindLobbyByIdTask
  - FFlushTelemetryTask
  - FGameStartupNotificationTask
  - FGameStatusTask
  - FGetActivePlayerSanctionsTask
  - FLeaderboardsQueryLeaderboardDefinitionsTask
  - FLeaderboardsQueryRanksTask
  - FPartyLeaveAnalyticsCollector::FeedRoomStatistics. Failed to parse room statistics JSON (length=%d); skipping sample
  - FPartyLeaveAnalyticsCollector::FeedRoomStatistics. Parsed sample: stats=%u | accumulated ids Inbound=%d Outbound=%d RemoteInbound=%d CandidatePair=%d
  - FPartyLeaveAnalyticsCollector::FeedRoomStatistics. Room statistics JSON was not an array; skipping sample
  - FPartyLeaveAnalyticsCollector::FeedRoomStatistics. Stream counter reset detected (backend migration); banking prior segment
  - FPlayerBehaviorReportTask
  - FPlayerDataStorageHashFile
  - FPlayerDataStorageTaskDeleteFile
  - FPlayerDataStorageTaskDownloadFile
  - FPlayerDataStorageTaskDuplicateFile
  - FPlayerDataStorageTaskQueryFileMetadata
  - FPlayerDataStorageTaskReadFile
  - FPlayerDataStorageTaskUploadFile
  - FPlayerDataStorageTaskWriteFile
  - FQueryUserInfoByDisplayNameTask
  - FQueryUserInfoByExternalAccountTask
  - FRefreshPlayerSessionsTask
  - FRequestEpicAccountSessionTask Failed to get parse url for dpop
  - FRequestEpicAccountSessionTask Failed to get url for dpop
  - FRequestEpicAccountSessionTask GenerateDpop failed
  - FRequestEpicAccountSessionTask Replay with dpop nonce failed because nonce is missing from the response headers
  - FRequestEpicAccountSessionTask Replay with dpop nonce initialize failed with %s
  - FRequestEpicAccountSessionTask Replay with dpop nonce requested
  - FRequestEpicAccountSessionTask using dpop as it has been configured for use with refresh token
  - FSDKConfigPlatformUpdateTask
  - FSDKConfigProductUpdateTask
  - FSanitizeStringsTaskSteam
  - FStatsIngestTask
  - FStatsQueryBulkStatsTask
  - FStatsQueryStatsTask
  - FTitleStorageHashFile
  - FTitleStorageTaskQueryFileMetadata
  - FTitleStorageTaskQueryTags
  - FTitleStorageTaskReadFile
  - FWebSocketConnectTask
  - GenerateDpop failed because SignDpopCallback returned a signature length of 0
  - GenerateDpop failed because SignDpopCallback returned false when requesting signature
  - GenerateDpop failed because SignDpopCallback returned false when requesting signature length
  - GenerateDpop failed to parse public key
  - GetDesktopCrossplayStatus: Service not installed.
  - GetUserLastSetPresence - Dropping internal presence write (e.g. session/lobby decoration) for namespace [%s]: the game has not explicitly set presence in this namespace and automatic product-presence is disabled. Call EOS_Presence_SetPresence to opt in. LocalUserId=[%s]
  - HandleBlockParticipantIntent
  - HandleDisconnectVoiceRoomIntent
  - HandlePresenceMessage - Received presence update. LocalUserId=[%s] PresenceUserId=[%s] OuterStatus=[%s] InnerStatus=[%s] RichText=[%s]
  - HandleSetParticipantAudioIntent
  - HandleUpdateSessionInfoIntent
  - HeartbeatIntervalSec
  - Ignoring header fields for heartbeat frame.
  - IntegratedSteam
  - IntentRtcRoomSettings
  - Internal
  - Invalid Exchange Token Handle passed!
  - Invalid multihome IP address %s
  - Invalid parameter EOS_Auth_ConfigureDpopOptions.Algorithm reason: Must be valid
  - Invalid parameter EOS_Auth_ConfigureDpopOptions.PublicKey reason: Must be valid
  - Invalid parameter EOS_Auth_ConfigureDpopOptions.SignDpopCallback reason: Must be valid
  - Invalid parameter EOS_Auth_SetAccessTokenOverrideOptions.LocalUserId reason: Must be valid
  - Invalid parameter EOS_PartyFeature_AddNotifyAudioOutputStateChangedOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_AddNotifyLeaveAnalyticsOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_AddNotifyParticipantStatusChangedOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_AddNotifySendingUpdatedOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_BlockParticipantOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_BlockParticipantOptions.ParticipantId reason: must be a valid Epic Account Id
  - Invalid parameter EOS_PartyFeature_GetAudioStateOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_LeaveRoomOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_RestartAudioInputDeviceOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_ResumeRecordingOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_SuspendRecordingOptions.LocalUserId reason: must be the ID for a logged in user
  - Invalid parameter EOS_PartyFeature_UpdateSendingOptions.AudioStatus reason: must be EOS_RTCAS_Enabled, EOS_RTCAS_Disabled, or EOS_RTCAS_NotListeningDisabled
  - Invalid parameter EOS_PartyFeature_UpdateSendingOptions.LocalUserId reason: must be the ID for a logged in user
  - InvokedOnSignaling
  - IsDebuggerPresent
  - IsProcessorFeaturePresent
  - JIKQR@
  - LocalAlloc
  - LogEOSRTCParties
  - OverwriteAec
  - OverwriteInputDevice
  - Parallel Tasks
  - PartyFeature: RTC room setting '%s' overridden by %s: '%s' -> '%s'
  - PartyFeature::%s. Cannot %s local user
  - PartyFeature::%s. LocalUserId=[%s] ParticipantId=[%s] bBlocked=[%s]
  - PartyFeature::%s. Multiple local users is not supported
  - PartyFeature::%s. No active room connection
  - PartyFeature::%s. RtcClient does not exist
  - PartyFeature::ActivatePushToTalk. Failed to update FVoiceRoomState. Error=[%s]
  - PartyFeature::ActivatePushToTalk. UpdateState. IsActivated=[%s]
  - PartyFeature::ApplyParticipantBlock. BlockParticipantInternal(%s) failed. TargetUserId=[%s] Error=[%s]
  - PartyFeature::ApplyParticipantBlock. RTCClient does not exist
  - PartyFeature::AudioOutputStateChanged. Status=[%s] LocalUserId=[%s] RoomName=[%s]
  - PartyFeature::ChangeVoiceRecordingState. %s failed. Error=[%s]
  - PartyFeature::ChangeVoiceRecordingState. %s. PartyFeature was already deleted
  - PartyFeature::ChangeVoiceRecordingState. LocalUserId=[%s] NewState=[%s]
  - PartyFeature::ChangeVoiceRecordingState. No moderation record yet, the request is applied on the next voice room connect. LocalUserId=[%s]
  - PartyFeature::ChangeVoiceRecordingState. Voice recording %s. LocalUserId=[%s] Result=[%s]
  - PartyFeature::CleanupVoiceRoomConnection. Cleanup voice room connection
  - PartyFeature::CleanupVoiceRoomConnection. Emitting audio output Idle on teardown. LocalUserId=[%s]
  - PartyFeature::ConfigureVoiceModeration. PartyFeature was already deleted
  - PartyFeature::ConfigureVoiceModeration. RecordId is not available after voice moderation is configured
  - PartyFeature::ConfigureVoiceModeration. ResumePrivate failed. Error=[%s]
  - PartyFeature::ConfigureVoiceModeration. The account was released while the record was being created, the result is discarded. LocalUserId=[%s]
  - PartyFeature::ConfigureVoiceModeration. Voice moderation configured. LocalUserId=[%s] PendingSuspend=[%s]
  - PartyFeature::ConnectPartyConference. Connect failed. Result=[%s]
  - PartyFeature::CreatePartyConference. Internal error, VoiceModerationHelper is not configured
  - PartyFeature::CreatePartyConference. RTCClient does not exist
  - PartyFeature::CreatePartyConference. RoomConnectionStatusChanged when PartyConferenceState was already deleted. IsNowConnected=[%s] ResultCode=[%s]
  - PartyFeature::CreatePartyConference. RoomConnectionStatusChanged when PartyFeature was already deleted. IsNowConnected=[%s] ResultCode=[%s]
  - PartyFeature::DisconnectPartyConference. Async disconnect completed.
  - PartyFeature::DisconnectPartyConference. Disconnect current room
  - PartyFeature::DisconnectPartyConference. Failed to disconnect from voice room
  - PartyFeature::GetOverwriteAecConfigOption. '%s' is set. Value=[%s]
  - PartyFeature::GetOverwriteAecConfigOption. Ignoring unknown '%s' value. Value=[%s]
  - PartyFeature::GetOverwriteInputDeviceConfigOption. '%s' is set. Value=[%s]
  - PartyFeature::GetOverwriteInputDeviceConfigOption. Ignoring empty '%s' value.
  - PartyFeature::HandleBlockParticipantIntent. Cannot %s local user
  - PartyFeature::HandleBlockParticipantIntent. Handling the intent to %s participant
  - PartyFeature::HandleConnectVoiceRoomIntent. Connection to multiple rooms is not supported
  - PartyFeature::HandleConnectVoiceRoomIntent. Handling the intent to connect to the voice room. VoiceModerationHelper.IsValid=[%s]
  - PartyFeature::HandleConnectVoiceRoomIntent. Ignoring unsupported value type for room setting '%s'
  - PartyFeature::HandleConnectVoiceRoomIntent. Multiple local users is not supported
  - PartyFeature::HandleConnectVoiceRoomIntent. PartyFeature was already deleted
  - PartyFeature::HandleConnectVoiceRoomIntent. PartyFeature was already deleted before async completion
  - PartyFeature::HandleConnectVoiceRoomIntent. RTCClient does not exist
  - PartyFeature::HandleConnectVoiceRoomIntent. Unable to create conference (invalid state)
  - PartyFeature::HandleConnectVoiceRoomIntent. Voice moderation configuration deferred until the previous record is removed. LocalUserId=[%s] DeferredCount=[%d]
  - PartyFeature::HandleDisconnectVoiceRoomIntent. Handling the intent to disconnect from the voice room
  - PartyFeature::HandlePauseVoiceRecordingIntent. Handling the intent to pause voice recording
  - PartyFeature::HandlePauseVoiceRecordingIntent. No moderation record yet, the request is applied on the next voice room connect
  - PartyFeature::HandlePauseVoiceRecordingIntent. PartyFeature was already deleted
  - PartyFeature::HandlePauseVoiceRecordingIntent. SuspendPrivate failed. Error=[%s]
  - PartyFeature::HandlePauseVoiceRecordingIntent. Voice recording paused. LocalUserId=[%s] Result=[%s]
  - PartyFeature::HandleQueryRecordedParticipantsIntent. CopyRecordInformationInternal failed. Error=[%s]
  - PartyFeature::HandleQueryRecordedParticipantsIntent. Handling the intent to query recorded participants
  - PartyFeature::HandleQueryRecordedParticipantsIntent. PartyFeature was already deleted
  - PartyFeature::HandleQueryRecordedParticipantsIntent. Queried %d recorded participant(s). LocalUserId=[%s]
  - PartyFeature::HandleQueryRecordedParticipantsIntent. QueryRecordInformationPrivate failed. Error=[%s]
  - PartyFeature::HandleQueryRecordedParticipantsIntent. RecordId is not available, connect to a voice room first
  - PartyFeature::HandleQueryRecordedParticipantsIntent. VoiceModerationHelper is not initialized, connect to a voice room first
  - PartyFeature::HandleSetBlockedParticipantsIntent. Replacing the blocked-participants set with [%d] entries
  - PartyFeature::HandleSetParticipantAudioIntent. Handling the intent to set audio settings for participant
  - PartyFeature::HandleSetParticipantAudioIntent. UpdateParticipantVolumeInternal failed. Error=[%s]
  - PartyFeature::HandleSetParticipantAudioIntent. UpdateReceivingInternal failed. Error=[%s]
  - PartyFeature::HandleSetParticipantAudioIntent. Volume has invalid value
  - PartyFeature::HandleStartVoiceRecordingIntent. Handling the intent to start voice recording
  - PartyFeature::HandleStartVoiceRecordingIntent. No moderation record yet, the request is applied on the next voice room connect
  - PartyFeature::HandleStartVoiceRecordingIntent. PartyFeature was already deleted
  - PartyFeature::HandleStartVoiceRecordingIntent. ResumePrivate failed. Error=[%s]
  - PartyFeature::HandleStartVoiceRecordingIntent. Voice recording started. LocalUserId=[%s] Result=[%s]
  - PartyFeature::HandleSubmitVoiceReportIntent. Handling the intent to submit a voice report
  - PartyFeature::HandleSubmitVoiceReportIntent. No recorded audio to report. LocalUserId=[%s]
  - PartyFeature::HandleSubmitVoiceReportIntent. PartyFeature was already deleted
  - PartyFeature::HandleSubmitVoiceReportIntent. RecordId is not available, connect to a voice room first
  - PartyFeature::HandleSubmitVoiceReportIntent. Voice report upload failed. Error=[%s]
  - PartyFeature::HandleSubmitVoiceReportIntent. Voice report uploaded. LocalUserId=[%s]
  - PartyFeature::HandleSubmitVoiceReportIntent. VoiceModerationHelper is not initialized, connect to a voice room first
  - PartyFeature::HandleUpdateSending. LocalUserId=[%s] AudioStatus=[%s]
  - PartyFeature::HandleUpdateSessionInfoIntent. Argument is empty
  - PartyFeature::HandleUpdateSessionInfoIntent. Handling the intent to update session info
  - PartyFeature::HandleUpdateSessionInfoIntent. Update session info failed, request callback is not available
  - PartyFeature::HandleUpdateVoiceSettingsIntent. Handling the intent to change voice settings. LocalUserId=[%s] InputDevice=[%s] OutputDevice=[%s] InputVolume=[%s] OutputVolume=[%s] InputMuted=[%s] AudioEnabled=[%s] PttEnabled=[%s] AecMode=[%s]
  - PartyFeature::HandleUpdateVoiceSettingsIntent. Input or/and output volume has invalid value
  - PartyFeature::HandleUpdateVoiceSettingsIntent. Mic-on + deafen is not representable on the wire; peers see NotListeningDisabled.
  - PartyFeature::HandleUpdateVoiceSettingsIntent. RTCClient does not exist
  - PartyFeature::Init
  - PartyFeature::Init. 'party' feature disabled by overlay
  - PartyFeature::Init. CurrentReadyStatus transitioned to Ready.
  - PartyFeature::InitializeAccount. FirstUserId=[%s] LocalUserId=[%s]
  - PartyFeature::InitializeAccount. FirstUserId=[%s] LocalUserId=[%s] CurrentReadyStatus=[%d]
  - PartyFeature::InitializeAccount. Skipped, feature not ready. LocalUserId=[%s] ReadyStatus=[%d]
  - PartyFeature::LeaveRoom. LocalUserId=[%s]
  - PartyFeature::LeaveRoom. Multiple local users is not supported. LocalUserId=[%s]
  - PartyFeature::LeaveRoom. RtcRoomHelper is NULL (internal error). LocalUserId=[%s]
  - PartyFeature::OnParticipantStatusChanged. LocalUserId=[%s] ParticipantId=[%s] Status=[%d]
  - PartyFeature::OnRoomConnectionStatusChanged. Failed to emit FPartyLeaveAnalyticsState. Error=[%s]
  - PartyFeature::OnRoomConnectionStatusChanged. RtcRoomHelper is NULL (internal error)
  - PartyFeature::OnRoomConnectionStatusChanged. VoiceRoomStatus=[%s] RoomName=[%s] LocalUserId=[%s] ResultCode=[%s] bIsNowConnected=[%s] RoomHelperState=[%s]
  - PartyFeature::OnSessionInfoRequest. Request new session. LocalUserId=[%s] RoomName=[%s] RequestUniqueIndex=[%d]
  - PartyFeature::OnSessionInfoRequest. Update FRequestSessionInfoState failed. Error=[%s]
  - PartyFeature::OnUpdateParticipantStatus. Update participants status. LocalUserId=[%s] ParticipantsNumber=[%d]
  - PartyFeature::PreReleaseAccount. LocalUserId=[%s] HasCurrentRoom=[%d]
  - PartyFeature::ResolvePendingConfigureVoiceModeration. LocalUserId=[%s] DeferredCount=[%d] Result=[%s]
  - PartyFeature::RestartAudioInputDevice. Failed. LocalUserId=[%s] RoomName=[%s] Error=[%s]
  - PartyFeature::RestartAudioInputDevice. LocalUserId=[%s]
  - PartyFeature::RestartAudioInputDevice. Multiple local users is not supported. LocalUserId=[%s]
  - PartyFeature::RestartAudioInputDevice. No active room connection. LocalUserId=[%s]
  - PartyFeature::RestartAudioInputDevice. RtcRoomHelper is NULL (internal error). LocalUserId=[%s]
  - PartyFeature::RunPendingConfigureVoiceModeration. Starting the deferred configuration. LocalUserId=[%s] DeferredCount=[%d]
  - PartyFeature::Shutdown. CurrentReadyStatus transitioning to Disabled.
  - PartyFeature::StartVoiceModerationRecordRemoval. RemoveVoiceModerationRecord did not start, the record and its buffer stay resident until the platform is released
  - PartyFeature::StartVoiceModerationRecordRemoval. Removing the voice moderation record and its buffer
  - PartyFeature::StartVoiceModerationRecordRemoval. Removing the voice moderation record failed. Error=[%s]
  - PartyFeature::Tick. The voice moderation record removal did not complete within [%.0f]s, configuring a new record anyway
  - PartyFeature::UpdateAudioReceiving. Failed to update audio receiving (sending step). Result=[%s]
  - PartyFeature::UpdateAudioReceiving. Failed to update audio receiving. RTCClient does not exist
  - PartyFeature::UpdateAudioReceiving. Failed to update audio receiving. Result=[%s] LocalUserId=[%s] RoomName=[%s] AudioEnable=[%s]
  - PartyFeature::UpdateAudioReceiving. Successfully updated. LocalUserId=[%s] RoomName=[%s] AudioEnable=[%s]
  - PartyFeature::UpdateAudioSending. Failed to update audio sending. Result=[%s] LocalUserId=[%s] RoomName=[%s] AudioStatus=[%s]
  - PartyFeature::UpdateAudioSending. RTCClient does not exist
  - PartyFeature::UpdateAudioSending. Successfully updated. LocalUserId=[%s] RoomName=[%s] AudioStatus=[%s]
  - PartyFeature::UpdateConfiguration. IniSectionName=[%s]
  - PartyFeature::UpdateParticipantsState. Failed to update FVoiceRoomState. Error=[%s]
  - PartyFeature::UpdateParticipantsState. VoiceRoomState is missing
  - PartyFeature::UpdatePartyConferenceOptions. Internal error, VoiceModerationHelper is not configured
  - PartyFeature::UpdateReceivingVolume. RTCClient does not exist
  - PartyFeature::UpdateReceivingVolume. UpdateReceivingVolumeInternal failed. Error=[%s]
  - PartyFeature::UpdateRecordedParticipants. FVoiceModerationState is not set, cannot update recorded participants. LocalUserId=[%s]
  - PartyFeature::UpdateSendingVolume. RTCClient does not exist
  - PartyFeature::UpdateSendingVolume. UpdateSendingVolumeInternal failed. Error=[%s]
  - PartyFeature::UpdateVoiceModerationState. FVoiceModerationState is not set, cannot update Recording flag. LocalUserId=[%s]
  - PartyFeature::UpdateVoiceReportProgress. FVoiceModerationState is not set, cannot update report progress. LocalUserId=[%s]
  - PartyFeature::UpdateVoiceReportStatus. FVoiceModerationState is not set, cannot update report status. LocalUserId=[%s]
  - PartyFeature::UpdateVoiceRoomState. Failed to update FVoiceRoomState. Error=[%s]
  - PartyFeatureClient
  - PartyFeatureClientPtr
  - PartyLeaveAnalytics stats: Inbound=%d Outbound=%d RemoteInbound=%d CandidatePair=%d | inLost=%.0f inRecv=%.0f outSent=%.0f outLost=%.0f rtt=%.0f/%.0f jb=%.3f/%.0f
  - Purchase complete: reason(%s)
  - Purchase failed: reason(%s)
  - QueryEntitlementTokenTask
  - RSDSI^
  - RTCAdminClient
  - RTCAudio Audio_DestroyOutputStream failed. ResultCode=[%s] %s
  - RTCAudio Failed to register the participant sigining algorithm. ParticipantId=[%s] Result=[%s] SigningAlgorithmType=[%s] %s
  - RTCAudio InputAudioDevicesChanged. %s
  - RTCAudio StartRendering manually. Channels=[%u] SampleRate=[%u] %s
  - RTCAudio Too long failed output stream receiving frames has been detected. %s
  - RTCAudio UpdateInputDevice. DeviceId=[%s] %s
  - RegisterPlatformUser failed. ResultCode=[%s]
  - Request timed out
  - RequestExchangeTokenLambda: Replacing existing exchange token. ExchangeTokenHandle = %x
  - Resume
  - ResumePrivate
  - RoomSettings.
  - RtApi::openStream: input and output StreamParameters structures are both NULL!
  - RtcDeviceStateManager::ApplyPreferredInputDeviceInRtc. Input device changed. DeviceId=[%s]
  - RtcDeviceStateManager::ApplyPreferredInputDeviceInRtc. RTCClient does not exist
  - RtcDeviceStateManager::ApplyPreferredInputDeviceInRtc. Unable to change input device. Result=[%s] DeviceId=[%s]
  - RtcDeviceStateManager::ApplyPreferredOutputDeviceInRtc. Output device changed. DeviceId=[%s]
  - RtcDeviceStateManager::ApplyPreferredOutputDeviceInRtc. RTCClient does not exist
  - RtcDeviceStateManager::ApplyPreferredOutputDeviceInRtc. Unable to change output device. Result=[%s] DeviceId=[%s]
  - RtcDeviceStateManager::ChangePreferredInputDevice. InputDeviceState is missing
  - RtcDeviceStateManager::ChangePreferredInputDevice. LocalUserId=[%s] RequestedDeviceId=[%s]
  - RtcDeviceStateManager::ChangePreferredInputDevice. Skipped, requested device already preferred. DeviceId=[%s]
  - RtcDeviceStateManager::ChangePreferredInputDevice. The requested input device is not available, the choice is stored for later. DeviceId=[%s]
  - RtcDeviceStateManager::ChangePreferredOutputDevice. LocalUserId=[%s] RequestedDeviceId=[%s]
  - RtcDeviceStateManager::ChangePreferredOutputDevice. OutputDeviceState is missing
  - RtcDeviceStateManager::ChangePreferredOutputDevice. Skipped, requested device already preferred. DeviceId=[%s]
  - RtcDeviceStateManager::ChangePreferredOutputDevice. The requested output device is not available, the choice is stored for later. DeviceId=[%s]
  - RtcDeviceStateManager::InitializeAccount. RtcClient is absent initial audio device state would be empty
  - RtcDeviceStateManager::InitializeAccount. The account already exists - idempotent no-op
  - RtcDeviceStateManager::InitializeAccount. Unable to query/initialize devices. Result=[%s]
  - RtcDeviceStateManager::QueryInputDevices. CallbackInfo is empty
  - RtcDeviceStateManager::QueryInputDevices. Failed to copy device info by index. Result=[%s]
  - RtcDeviceStateManager::QueryInputDevices. Failed to query input devices information. ResultCode=[%s]
  - RtcDeviceStateManager::QueryInputDevices. RTCClient does not exist
  - RtcDeviceStateManager::QueryInputDevices. RTCClient does not exist (in the callback)
  - RtcDeviceStateManager::QueryOutputDevices. CallbackInfo is empty
  - RtcDeviceStateManager::QueryOutputDevices. Failed to copy device info by index. Result=[%s]
  - RtcDeviceStateManager::QueryOutputDevices. Failed to query output devices information. ResultCode=[%s]
  - RtcDeviceStateManager::QueryOutputDevices. RTCClient does not exist
  - RtcDeviceStateManager::QueryOutputDevices. RTCClient does not exist (in the callback)
  - RtcDeviceStateManager::SubscribeToAudioDeviceChangeEvent. AudioDevicesChanged event cannot be processed because the object has been destroyed
  - RtcDeviceStateManager::UpdateAvailableInputDevicesStateFor. LocalUserId=[%s] AudioDevicesInfoNum=[%d]
  - RtcDeviceStateManager::UpdateAvailableInputDevicesStateFor. The preferred input device is available again, applying it in RTC. DeviceId=[%s]
  - RtcDeviceStateManager::UpdateAvailableInputDevicesStateFor. Update FInputDeviceState failed. Result=[%s]
  - RtcDeviceStateManager::UpdateAvailableOutputDevicesStateFor. LocalUserId=[%s] AudioDevicesInfoNum=[%d]
  - RtcDeviceStateManager::UpdateAvailableOutputDevicesStateFor. The preferred output device is available again, applying it in RTC. DeviceId=[%s]
  - RtcDeviceStateManager::UpdateAvailableOutputDevicesStateFor. Update FOutputDeviceState failed. Result=[%s]
  - RtcDeviceStateManager::UpdatePreferredInputDeviceStateFor. Current input device has changed. Id=[%s] Name=[%s] PreferredDeviceId=[%s]
  - RtcDeviceStateManager::UpdatePreferredInputDeviceStateFor. InputDeviceState is missing
  - RtcDeviceStateManager::UpdatePreferredInputDeviceStateFor. No preferred or default device found. PreferredDeviceId=[%s]
  - RtcDeviceStateManager::UpdatePreferredInputDeviceStateFor. Preferred device not found, system default device will be used
  - RtcDeviceStateManager::UpdatePreferredOutputDeviceStateFor. Current output device has changed. Id=[%s] Name=[%s] PreferredDeviceId=[%s]
  - RtcDeviceStateManager::UpdatePreferredOutputDeviceStateFor. No preferred or default device found. PreferredDeviceId=[%s]
  - RtcDeviceStateManager::UpdatePreferredOutputDeviceStateFor. OutputDeviceState is missing
  - RtcDeviceStateManager::UpdatePreferredOutputDeviceStateFor. Preferred device not found, system default device will be used
  - RtcParticipantStatusProvider::AddParticipantStatusNotification. ParticipantAudioUpdated can't be processed FRtcParticipantStatusProvider was removed
  ... -134 more

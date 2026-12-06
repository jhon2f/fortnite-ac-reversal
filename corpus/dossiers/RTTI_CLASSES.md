# EAC Every C++ RTTI Class Name

Generated: 2026-11-23 15:10:35

Byte-grep MSVC-mangled RTTI type-info names (`.?AV` class, `.?AU` struct) across every PE.

| binary | unique RTTI names |
|---|---:|
| driver | 0 |
| bdll | 0 |
| adll | 0 |
| eossdk | 12 |
| launcher | 22 |
| svc | 73 |

## eossdk — 12 RTTI names

- `.?AV?$TFunction@$$A6APEB_WAEBVFString@@@Z@@`
- `.?AV?$_Front_binder@P8DcSctpSocket@dcsctp@@EAA?AVTimeDelta@webrtc@@XZPEAV12@@std@@`
- `.?AV?$_Front_binder@P8DcSctpSocket@dcsctp@@EAAXV?$ArrayView@$$CBE$0?BCGH@@webrtc@@W4SendPacketStatus@2@@ZPEAV12@@std@@`
- `.?AV?$_Front_binder@P8HeartbeatHandler@dcsctp@@EAA?AVTimeDelta@webrtc@@XZPEAV12@@std@@`
- `.?AV?$_Front_binder@P8PacketRouter@webrtc@@EAAXV?$vector@V?$unique_ptr@VRtcpPacket@rtcp@webrtc@@U?$default_delete@VRtcpPacket@rtcp@webrtc@@@std@@@std@@V?$allocator@V?$unique_ptr@VRtcpPacket@rtcp@webrtc@@`
- `.?AV?$_Front_binder@P8PacketRouter@webrtc@@EAAX_JV?$vector@IV?$allocator@I@std@@@std@@@ZPEAV12@@std@@`
- `.?AV?$_Front_binder@P8StreamResetHandler@dcsctp@@EAA?AVTimeDelta@webrtc@@XZPEAV12@@std@@`
- `.?AV?$_Front_binder@P8TransmissionControlBlock@dcsctp@@EAA?AVTimeDelta@webrtc@@XZPEAV12@@std@@`
- `.?AV?$_Front_binder@P8TransmissionControlBlock@dcsctp@@EAAXVTimeDelta@webrtc@@@ZPEAV12@@std@@`
- `.?AV?$_Front_binder@P8VideoStreamBufferController@webrtc@@EAAXVTimeDelta@2@@ZPEAV12@@std@@`
- `.?AV?$function@$$A6APEAVRtpTransportInternal@webrtc@@V?$basic_string_view@DU?$char_traits@D@std@@@std@@@Z@std@@`
- `.?AVtype_info@@` → `type_info`

## launcher — 22 RTTI names

- `.?AU_Crt_new_delete@std@@` → `std::_Crt_new_delete`
- `.?AV_Facet_base@std@@` → `std::_Facet_base`
- `.?AV_Generic_error_category@std@@` → `std::_Generic_error_category`
- `.?AV_Locimp@locale@std@@` → `std::locale::_Locimp`
- `.?AV_System_error@std@@` → `std::_System_error`
- `.?AVbad_alloc@std@@` → `std::bad_alloc`
- `.?AVbad_array_new_length@std@@` → `std::bad_array_new_length`
- `.?AVbad_cast@std@@` → `std::bad_cast`
- `.?AVbad_exception@std@@` → `std::bad_exception`
- `.?AVbad_function_call@std@@` → `std::bad_function_call`
- `.?AVerror_category@std@@` → `std::error_category`
- `.?AVexception@std@@` → `std::exception`
- `.?AVfacet@locale@std@@` → `std::locale::facet`
- `.?AVfailure@ios_base@std@@` → `std::ios_base::failure`
- `.?AVinvalid_argument@std@@` → `std::invalid_argument`
- `.?AVlength_error@std@@` → `std::length_error`
- `.?AVlogic_error@std@@` → `std::logic_error`
- `.?AVout_of_range@std@@` → `std::out_of_range`
- `.?AVregex_error@std@@` → `std::regex_error`
- `.?AVruntime_error@std@@` → `std::runtime_error`
- `.?AVsystem_error@std@@` → `std::system_error`
- `.?AVtype_info@@` → `type_info`

## svc — 73 RTTI names

- `.?AU_Crt_new_delete@std@@` → `std::_Crt_new_delete`
- `.?AUctype_base@std@@` → `std::ctype_base`
- `.?AUmessages_base@std@@` → `std::messages_base`
- `.?AUmoney_base@std@@` → `std::money_base`
- `.?AUtime_base@std@@` → `std::time_base`
- `.?AV?$_Iosb@H@std@@`
- `.?AV?$_Mpunct@D@std@@`
- `.?AV?$_Mpunct@G@std@@`
- `.?AV?$_Mpunct@_W@std@@`
- `.?AV?$basic_filebuf@DU?$char_traits@D@std@@@std@@`
- `.?AV?$basic_ios@DU?$char_traits@D@std@@@std@@`
- `.?AV?$basic_ostream@DU?$char_traits@D@std@@@std@@`
- `.?AV?$basic_streambuf@DU?$char_traits@D@std@@@std@@`
- `.?AV?$codecvt@DDU_Mbstatet@@@std@@`
- `.?AV?$codecvt@GDU_Mbstatet@@@std@@`
- `.?AV?$codecvt@_WDU_Mbstatet@@@std@@`
- `.?AV?$collate@D@std@@`
- `.?AV?$collate@G@std@@`
- `.?AV?$collate@_W@std@@`
- `.?AV?$ctype@D@std@@`
- `.?AV?$ctype@G@std@@`
- `.?AV?$ctype@_W@std@@`
- `.?AV?$messages@D@std@@`
- `.?AV?$messages@G@std@@`
- `.?AV?$messages@_W@std@@`
- `.?AV?$money_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@`
- `.?AV?$money_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@`
- `.?AV?$money_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@`
- `.?AV?$money_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@`
- `.?AV?$money_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@`
- `.?AV?$money_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@`
- `.?AV?$moneypunct@D$00@std@@`
- `.?AV?$moneypunct@D$0A@@std@@`
- `.?AV?$moneypunct@G$00@std@@`
- `.?AV?$moneypunct@G$0A@@std@@`
- `.?AV?$moneypunct@_W$00@std@@`
- `.?AV?$moneypunct@_W$0A@@std@@`
- `.?AV?$num_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@`
- `.?AV?$num_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@`
- `.?AV?$num_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@`
- `.?AV?$num_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@`
- `.?AV?$num_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@`
- `.?AV?$num_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@`
- `.?AV?$numpunct@D@std@@`
- `.?AV?$numpunct@G@std@@`
- `.?AV?$numpunct@_W@std@@`
- `.?AV?$time_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@`
- `.?AV?$time_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@`
- `.?AV?$time_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@`
- `.?AV?$time_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@`
- `.?AV?$time_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@`
- `.?AV?$time_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@`
- `.?AV_Facet_base@std@@` → `std::_Facet_base`
- `.?AV_Iostream_error_category2@std@@` → `std::_Iostream_error_category2`
- `.?AV_Locimp@locale@std@@` → `std::locale::_Locimp`
- `.?AV_System_error@std@@` → `std::_System_error`
- `.?AVbad_alloc@std@@` → `std::bad_alloc`
- `.?AVbad_array_new_length@std@@` → `std::bad_array_new_length`
- `.?AVbad_cast@std@@` → `std::bad_cast`
- `.?AVbad_exception@std@@` → `std::bad_exception`
- `.?AVcodecvt_base@std@@` → `std::codecvt_base`
- `.?AVerror_category@std@@` → `std::error_category`
- `.?AVexception@std@@` → `std::exception`
- `.?AVfacet@locale@std@@` → `std::locale::facet`
- `.?AVfailure@ios_base@std@@` → `std::ios_base::failure`
- `.?AVios_base@std@@` → `std::ios_base`
- `.?AVlength_error@std@@` → `std::length_error`
- `.?AVlogic_error@std@@` → `std::logic_error`
- `.?AVout_of_range@std@@` → `std::out_of_range`
- `.?AVrange_error@std@@` → `std::range_error`
- `.?AVruntime_error@std@@` → `std::runtime_error`
- `.?AVsystem_error@std@@` → `std::system_error`
- `.?AVtype_info@@` → `type_info`


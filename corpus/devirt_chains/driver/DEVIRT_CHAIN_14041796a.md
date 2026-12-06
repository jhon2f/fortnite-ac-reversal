# Devirtualized pseudocode — chain driver_14041796a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041796a` |
| seed | `0x3e254dde73b94234` |
| insns_emulated | `2174` |
| expected_insns | `2113` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140486d3f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1891 |
| raw mem_writes | 2583 |
| stmts after lifting | 4474 |
| constant-only writes before fold | 2686 |
| constant-only writes after fold  | 2686 |
| byte-stores coalesced | 279 |
| stmts killed by DCE | 1849 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff100
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3004 ^ v3002)
    t2 = (v3006 * v3002)
    t3 = (v3017 >> 0x3c)
    t4 = (v3026 >> 0x20)
    t5 = (v3028 >> (zext<64>(extract<7:0>(v3019)) & 0x3f))
    t6 = (v3035 ^ v3013)
    t7 = (v3053 ^ v3051)
    t8 = (v3055 * v3051)
    t9 = (v3066 >> 0x3c)
   t10 = (v3075 >> 0x20)
   t11 = (v3077 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t12 = (v3049 * v3002)
   t13 = (v3084 ^ v3062)
   t14 = (v3095 * v3051)
   t15 = (v3102 ^ v3091)
   t16 = (v3113 ^ v3106)
   t17 = concat(0x0, ((v3127 == 0) ? 0x1 : 0x0))
   t18 = (v3155 ^ v3142)
   t19 = (v3157 * v3142)
   t20 = (v3168 >> 0x3c)
   t21 = (v3177 >> 0x20)
   t22 = (v3179 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t23 = (v3186 ^ v3164)
   t24 = (v3193 * v3142)
   t25 = (v3200 ^ v3091)
   t26 = (v3222 ^ v3204)
   t27 = concat(0x0, ((v3236 == 0) ? 0x1 : 0x0))
   t28 = (v3253 ^ v3251)
   t29 = (v3255 * v3251)
   t30 = (v3266 >> 0x3c)
   t31 = (v3275 >> 0x20)
   t32 = (v3277 >> (zext<64>(extract<7:0>(v3268)) & 0x3f))
   t33 = (v3284 ^ v3262)
   t34 = (v3291 * v3251)
   t35 = (v3298 ^ v3091)
   t36 = concat(0x0, ((v3331 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3331 == 0) ? 0x1 : 0x0))
   t38 = (v3363 ^ v3350)
   t39 = (v3365 * v3350)
   t40 = (v3376 >> 0x3c)
   t41 = (v3385 >> 0x20)
   t42 = (v3387 >> (zext<64>(extract<7:0>(v3378)) & 0x3f))
   t43 = (v3394 ^ v3372)
   t44 = (v3401 * v3350)
   t45 = (v3414 ^ v3412)
   t46 = (v3416 * v3412)
   t47 = (v3427 >> 0x3c)
   t48 = (v3436 >> 0x20)
   t49 = (v3438 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t50 = (v3445 ^ v3423)
   t51 = (v3452 * v3412)
   t52 = (v3408 ^ v3459)
   t53 = (v3470 ^ v3463)
   t54 = (v3481 ^ v3479)
   t55 = (v3494 * v3479)
   t56 = (v3505 >> 0x3c)
   t57 = (v3514 >> 0x20)
   t58 = (v3516 >> (zext<64>(extract<7:0>(v3507)) & 0x3f))
   t59 = (v3523 ^ v3501)
   t60 = (v3530 * v3479)
   t61 = (v3537 ^ v3459)
   t62 = (v3348 ^ v3559)
   t63 = (v3561 * v3559)
   t64 = (v3572 >> 0x3c)
   t65 = (v3581 >> 0x20)
   t66 = (v3583 >> (zext<64>(extract<7:0>(v3574)) & 0x3f))
   t67 = (v3597 ^ v3541)
   t68 = (v3599 | v3472)
   t69 = (v3590 ^ v3568)
   t70 = (v3613 * v3559)
   t71 = (v3620 ^ v3459)
   t72 = (v3631 ^ v3624)
   t73 = (v3633 | v3606)
   t74 = concat(0x0, ((v3663 == 1) ? 0x1 : 0x0))
   t75 = (v3140 | v2959)
   t76 = (v3249 | v3667)
   t77 = (v3346 | v3674)
   t78 = (v3744 * v3737)
   t79 = (v3750 + v3746)
   t80 = (v3752 * v2055)
   t81 = (v4491 * v3896)
   t82 = (v6265 | v3122)
   t83 = concat(0x0, ((v6272 == 1) ? 0x1 : 0x0))
   t84 = (v6285 ^ v6283)
   t85 = (v6287 * v6283)
   t86 = (v6298 >> 0x3c)
   t87 = (v6307 >> 0x20)
   t88 = (v6309 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
   t89 = (v6316 ^ v6294)
   t90 = (v6345 * v6283)
   t91 = (v6352 ^ v3091)
   t92 = (v6394 ^ v6392)
   t93 = (v6396 * v6392)
   t94 = (v6407 >> 0x3c)
   t95 = (v6416 >> 0x20)
   t96 = (v6418 >> (zext<64>(extract<7:0>(v6409)) & 0x3f))
   t97 = (v6432 + v6384)
   t98 = (v6425 ^ v6403)
   t99 = (v6442 * v6392)
  t100 = (v6449 ^ v3459)
  t101 = (v6571 + v6453)
  t102 = (v6655 + v6647)
  t103 = (v6818 - v6814)
  t104 = (v6834 + v6826)
  t105 = (v6786 - v6814)
  t106 = (v6936 - v6917)
  t107 = (v6938 + v6946)
  t108 = (v6973 - v6969)
  t109 = (v6981 + v6946)
  t110 = (v6997 - v6735)
  t111 = (v7018 + v7010)
  t112 = (v7045 - v7030)
  t113 = (v7061 + v7053)
  t114 = (v7137 - v7104)
  t115 = (v7139 + v7114)
  t116 = (v7176 - v7186)
  t117 = (v7198 + v7190)
  t118 = (v6356 + v6484)
  t119 = (v7229 + v7221)
  t120 = (v7381 * v7383)
  t121 = (v6969 + v6917)
  t122 = (v7629 + v7621)
  t123 = (v7020 - v7767)
  t124 = (v7767 + v6735)
  t125 = (v7805 + v7803)
  t126 = (v7186 + v7858)
  t127 = (v8243 + v8235)
  t128 = zext<?>(v8493)
  t129 = zext<?>(v8704)
  t130 = zext<?>(v8765)
  t131 = zext<?>(v9096)
  t132 = zext<?>(v9187)
  t133 = (v9748 & v9746)
  t134 = (v9757 & v9746)
  t135 = (v9766 >> 0x1e)
  t136 = (v9770 & v9746)
  t137 = (v9784 >> 0x1e)
  t138 = (v9786 & v9746)
  t139 = (v9800 & v9362)
  t140 = (v9820 >> 0x3c)
  t141 = zext<?>(v9840)
  t142 = (v9759 * v9750)
  t143 = (v9845 * v9777)
  t144 = (v9866 << 0x1e)
  t145 = (v9868 + v9847)
  t146 = (v9750 * v9793)
  t147 = (v9887 << 0x1e)
  t148 = (v9889 + v9875)
  t149 = (v9875 & v9904)
  t150 = (v9904 & v9896)
  t151 = (v9896 + v9558)
  t152 = (v9920 & v9939)
  t153 = zext<?>(v9948)
  t154 = (v9744 >> 0x3c)
  t155 = zext<?>(v9960)
  t156 = zext<?>(v9963)
  t157 = (v9968 * v9664)
  t158 = (v9558 >> 0x26)
  t159 = (v10060 >> 0x26)
  t160 = (v9851 >> 0x1e)
  t161 = (v9883 >> 0x1e)
  t162 = concat(0x0, (((~(v10092) & ~(v10096)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v10100)
  t164 = zext<?>(v10109)
  t165 = zext<?>(v10118)
  t166 = zext<?>(v10135)
  t167 = zext<?>(v10144)
  t168 = zext<?>(v10153)
  t169 = zext<?>(v10171)
  t170 = zext<?>(v10180)
  t171 = (v10181 << 0x26)
  t172 = (v10189 | v9941)
  t173 = (v10205 ^ v10203)
  t174 = (v10209 * v10203)
  t175 = (v10220 >> 0x3c)
  t176 = (v10229 >> 0x20)
  t177 = (v10231 >> (zext<64>(extract<7:0>(v10222)) & 0x3f))
  t178 = (v10238 ^ v10216)
  t179 = (v10254 ^ v10252)
  t180 = (v10258 * v10252)
  t181 = (v10269 >> 0x3c)
  t182 = (v10278 >> 0x20)
  t183 = (v10280 >> (zext<64>(extract<7:0>(v10271)) & 0x3f))
  t184 = (v10245 * v10203)
  t185 = (v10287 ^ v10265)
  t186 = (v10298 * v10252)
  t187 = (v10305 ^ v10294)
  t188 = (v10318 ^ v10316)
  t189 = (v10331 * v10316)
  t190 = (v10342 >> 0x3c)
  t191 = (v10351 >> 0x20)
  t192 = (v10353 >> (zext<64>(extract<7:0>(v10344)) & 0x3f))
  t193 = (v10367 ^ v10309)
  t194 = (v10360 ^ v10338)
  t195 = (v10389 * v10316)
  t196 = (v10396 ^ v10294)
  t197 = (v10407 ^ v10400)
  t198 = (v10409 | v10376)
  t199 = concat(0x0, ((v10439 == 1) ? 0x1 : 0x0))
  t200 = (v10445 ^ v10443)
  t201 = (v10447 * v10443)
  t202 = (v10458 >> 0x3c)
  t203 = (v10467 >> 0x20)
  t204 = (v10469 >> (zext<64>(extract<7:0>(v10460)) & 0x3f))
  t205 = (v10476 ^ v10454)
  t206 = (v10483 * v10443)
  t207 = (v10490 ^ v10294)
  t208 = (v10501 ^ v10494)
  t209 = concat(0x0, ((v10508 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v10525)
  t211 = (v10535 * v10526)
  t212 = (v10555 - v10537)
  t213 = (v10573 + v10537)
  t214 = (v10581 + v10591)
  t215 = (v10645 * v10541)
  t216 = (v10651 - v10647)
  t217 = (v10667 + v10647)
  t218 = (v10675 + v10683)
  t219 = (v10738 * v10541)
  t220 = (v10755 - v10740)
  t221 = (v10775 + v10740)
  t222 = (v10783 + v10771)
  t223 = (v10799 * v9625)
  t224 = (v10848 * v10541)
  t225 = (v10875 + v10883)
  t226 = (v10901 - v10897)
  t227 = (v10917 + v10909)
  t228 = (v10927 + v10897)
  t229 = (v10935 + v10943)
  t230 = (v11889 ^ v11887)
  t231 = (v11891 * v11887)
  t232 = (v11902 >> 0x3c)
  t233 = (v11911 >> 0x20)
  t234 = (v11913 >> (zext<64>(extract<7:0>(v11904)) & 0x3f))
  t235 = (v11920 ^ v11898)
  t236 = (v11935 * v11887)
  t237 = (v11942 ^ v10294)
  t238 = (v11964 - v11927)
  t239 = (v11974 + v11966)
  t240 = zext<?>(v12028)
  t241 = (v11976 * v12029)
  t242 = (v12053 - v12047)
  t243 = (v12390 - v12047)
  t244 = (v12398 - v12305)
  t245 = (v12414 + v12406)
  t246 = (v12424 + v12047)
  t247 = (v12432 + v12305)
  t248 = (v12448 + v12440)
  t249 = (v12509 & v12505)
  t250 = (v12518 | v12511)
  t251 = (v12547 | v12554)
  t252 = (v12507 - v12520)
  t253 = (v12563 * v12556)
  t254 = (v12571 + v12520)
  t255 = (v12554 | v12594)
  t256 = (v12737 * v12556)
  t257 = (v12802 | v10409)
  t258 = (v12804 | v10369)
  t259 = concat(0x0, ((v12816 == 0) ? 0x1 : 0x0))
  t260 = zext<?>(v12887)
  t261 = (v12897 * v9625)
  t262 = (v12910 + v10801)
  t263 = (v13086 + v9970)
  t264 = (v13106 * v13108)
  t265 = (v13114 * v13108)
  t266 = (v13110 + v13102)
  t267 = (v13116 - v13102)
  t268 = (v13136 - v13102)
  t269 = (v13128 * v13146)
  t270 = (v13120 + v13148)
  t271 = (v13138 - v13148)
  t272 = (v13168 + v13152)
  t273 = (v13326 * v13146)
  t274 = (v13318 + v13342)
  t275 = (v13334 - v13342)
  t276 = (v13362 + v13346)
  t277 = (v13418 ^ v13414)
  t278 = (v13420 * v13414)
  t279 = (v13431 >> 0x3c)
  t280 = (v13440 >> 0x20)
  t281 = (v13442 >> (zext<64>(extract<7:0>(v13433)) & 0x3f))
  t282 = zext<?>(v13456)
  t283 = (v13464 * v13416)
  t284 = (v13470 * v13416)
  t285 = (v13416 ^ v13476)
  t286 = (v13478 * v13476)
  t287 = (v13489 >> 0x3c)
  t288 = (v13498 >> 0x20)
  t289 = (v13500 >> (zext<64>(extract<7:0>(v13491)) & 0x3f))
  t290 = zext<?>(v13514)
  t291 = zext<?>(v13519)
  t292 = zext<?>(v13527)
  t293 = zext<?>(v13532)
  t294 = concat(extract<63:8>(v13533), (extract<7:0>(v13532) ^ 0x88))
  t295 = concat(extract<63:8>(v13533), ((extract<7:0>(v13532) ^ 0x88) + 0xe1))
  t296 = zext<?>(v13630)
  t297 = (v13640 * v13633)
  t298 = (v13700 * v13708)
  t299 = -(v13710)
  t300 = (v13730 + v13714)
  t301 = (v13753 - v13550)
  t302 = -(v13773)
  t303 = (v13789 * v13708)
  t304 = (v13781 + v13797)
  t305 = (v13797 + v13773)
  t306 = -(v13811)
  t307 = (v13827 + v13803)
  t308 = (v13854 * v12556)
  t309 = (v13909 + v13901)
  t310 = (v13911 * v13801)
  t311 = (v13929 + v13937)
  t312 = (v13998 * v13801)
  t313 = (v13988 - v14006)
  t314 = (v14018 + v14010)
  t315 = (v14048 + v14006)
  t316 = (v14056 + v14028)
  t317 = (v14072 + v14064)
  t318 = (v14074 + v12462)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2403)
  t383 = extract<55:48>(v2403)
  t384 = extract<47:40>(v2403)
  t385 = extract<39:32>(v2403)
  t386 = extract<31:24>(v2403)
  t387 = extract<23:16>(v2403)
  t388 = extract<15:8>(v2403)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = extract<63:56>(v3122)
  t404 = extract<55:48>(v3122)
  t405 = extract<47:40>(v3122)
  t406 = extract<39:32>(v3122)
  t407 = extract<31:24>(v3122)
  t408 = extract<23:16>(v3122)
  t409 = extract<15:8>(v3122)
  t410 = extract<63:56>(v2794)
  t411 = extract<55:48>(v2794)
  t412 = extract<47:40>(v2794)
  t413 = extract<39:32>(v2794)
  t414 = extract<31:24>(v2794)
  t415 = extract<23:16>(v2794)
  t416 = extract<15:8>(v2794)
  t417 = extract<63:56>(v3091)
  t418 = extract<55:48>(v3091)
  t419 = extract<47:40>(v3091)
  t420 = extract<39:32>(v3091)
  t421 = extract<31:24>(v3091)
  t422 = extract<23:16>(v3091)
  t423 = extract<15:8>(v3091)
  t424 = extract<63:56>(v3231)
  t425 = extract<55:48>(v3231)
  t426 = extract<47:40>(v3231)
  t427 = extract<39:32>(v3231)
  t428 = extract<31:24>(v3231)
  t429 = extract<23:16>(v3231)
  t430 = extract<15:8>(v3231)
  t431 = (v3302 - v3309)
  t432 = extract<63:56>(v3348)
  t433 = extract<55:48>(v3348)
  t434 = extract<47:40>(v3348)
  t435 = extract<39:32>(v3348)
  t436 = extract<31:24>(v3348)
  t437 = extract<23:16>(v3348)
  t438 = extract<15:8>(v3348)
  t439 = extract<63:56>(v3459)
  t440 = extract<55:48>(v3459)
  t441 = extract<47:40>(v3459)
  t442 = extract<39:32>(v3459)
  t443 = extract<31:24>(v3459)
  t444 = extract<23:16>(v3459)
  t445 = extract<15:8>(v3459)
  t446 = extract<63:56>(v3762)
  t447 = extract<55:48>(v3762)
  t448 = extract<47:40>(v3762)
  t449 = extract<39:32>(v3762)
  t450 = extract<31:24>(v3762)
  t451 = extract<23:16>(v3762)
  t452 = extract<15:8>(v3762)
  t453 = extract<63:56>(v3790)
  t454 = extract<55:48>(v3790)
  t455 = extract<47:40>(v3790)
  t456 = extract<39:32>(v3790)
  t457 = extract<31:24>(v3790)
  t458 = extract<23:16>(v3790)
  t459 = extract<15:8>(v3790)
  t460 = extract<63:56>(v3816)
  t461 = extract<55:48>(v3816)
  t462 = extract<47:40>(v3816)
  t463 = extract<39:32>(v3816)
  t464 = extract<31:24>(v3816)
  t465 = extract<23:16>(v3816)
  t466 = extract<15:8>(v3816)
  t467 = extract<63:56>(v3829)
  t468 = extract<55:48>(v3829)
  t469 = extract<47:40>(v3829)
  t470 = extract<39:32>(v3829)
  t471 = extract<31:24>(v3829)
  t472 = extract<23:16>(v3829)
  t473 = extract<15:8>(v3829)
  t474 = extract<63:56>(v3844)
  t475 = extract<55:48>(v3844)
  t476 = extract<47:40>(v3844)
  t477 = extract<39:32>(v3844)
  t478 = extract<31:24>(v3844)
  t479 = extract<23:16>(v3844)
  t480 = extract<15:8>(v3844)
  t481 = extract<63:56>(v3870)
  t482 = extract<55:48>(v3870)
  t483 = extract<47:40>(v3870)
  t484 = extract<39:32>(v3870)
  t485 = extract<31:24>(v3870)
  t486 = extract<23:16>(v3870)
  t487 = extract<15:8>(v3870)
  t488 = extract<63:56>(v3883)
  t489 = extract<55:48>(v3883)
  t490 = extract<47:40>(v3883)
  t491 = extract<39:32>(v3883)
  t492 = extract<31:24>(v3883)
  t493 = extract<23:16>(v3883)
  t494 = extract<15:8>(v3883)
  t495 = extract<63:56>(v3896)
  t496 = extract<55:48>(v3896)
  t497 = extract<47:40>(v3896)
  t498 = extract<39:32>(v3896)
  t499 = extract<31:24>(v3896)
  t500 = extract<23:16>(v3896)
  t501 = extract<15:8>(v3896)
  t502 = extract<63:56>(v3909)
  t503 = extract<55:48>(v3909)
  t504 = extract<47:40>(v3909)
  t505 = extract<39:32>(v3909)
  t506 = extract<31:24>(v3909)
  t507 = extract<23:16>(v3909)
  t508 = extract<15:8>(v3909)
  t509 = extract<63:56>(v4493)
  t510 = extract<55:48>(v4493)
  t511 = extract<47:40>(v4493)
  t512 = extract<39:32>(v4493)
  t513 = extract<31:24>(v4493)
  t514 = extract<23:16>(v4493)
  t515 = extract<15:8>(v4493)
  t516 = extract<63:56>(v6356)
  t517 = extract<55:48>(v6356)
  t518 = extract<47:40>(v6356)
  t519 = extract<39:32>(v6356)
  t520 = extract<31:24>(v6356)
  t521 = extract<23:16>(v6356)
  t522 = extract<15:8>(v6356)
  t523 = extract<63:56>((v6356 + v6484))
  t524 = extract<55:48>((v6356 + v6484))
  t525 = extract<47:40>((v6356 + v6484))
  t526 = extract<39:32>((v6356 + v6484))
  t527 = extract<31:24>((v6356 + v6484))
  t528 = extract<23:16>((v6356 + v6484))
  t529 = extract<15:8>((v6356 + v6484))
  t530 = extract<63:56>(v6600)
  t531 = extract<55:48>(v6600)
  t532 = extract<47:40>(v6600)
  t533 = extract<39:32>(v6600)
  t534 = extract<31:24>(v6600)
  t535 = extract<23:16>(v6600)
  t536 = extract<15:8>(v6600)
  t537 = extract<63:56>(v6860)
  t538 = extract<55:48>(v6860)
  t539 = extract<47:40>(v6860)
  t540 = extract<39:32>(v6860)
  t541 = extract<31:24>(v6860)
  t542 = extract<23:16>(v6860)
  t543 = extract<15:8>(v6860)
  t544 = extract<63:56>(v6879)
  t545 = extract<55:48>(v6879)
  t546 = extract<47:40>(v6879)
  t547 = extract<39:32>(v6879)
  t548 = extract<31:24>(v6879)
  t549 = extract<23:16>(v6879)
  t550 = extract<15:8>(v6879)
  t551 = extract<63:56>(v6948)
  t552 = extract<55:48>(v6948)
  t553 = extract<47:40>(v6948)
  t554 = extract<39:32>(v6948)
  t555 = extract<31:24>(v6948)
  t556 = extract<23:16>(v6948)
  t557 = extract<15:8>(v6948)
  t558 = extract<63:56>(v7030)
  t559 = extract<55:48>(v7030)
  t560 = extract<47:40>(v7030)
  t561 = extract<39:32>(v7030)
  t562 = extract<31:24>(v7030)
  t563 = extract<23:16>(v7030)
  t564 = extract<15:8>(v7030)
  t565 = extract<63:56>(v7147)
  t566 = extract<55:48>(v7147)
  t567 = extract<47:40>(v7147)
  t568 = extract<39:32>(v7147)
  t569 = extract<31:24>(v7147)
  t570 = extract<23:16>(v7147)
  t571 = extract<15:8>(v7147)
  t572 = extract<63:56>(v7200)
  t573 = extract<55:48>(v7200)
  t574 = extract<47:40>(v7200)
  t575 = extract<39:32>(v7200)
  t576 = extract<31:24>(v7200)
  t577 = extract<23:16>(v7200)
  t578 = extract<15:8>(v7200)
  t579 = extract<63:56>(v7231)
  t580 = extract<55:48>(v7231)
  t581 = extract<47:40>(v7231)
  t582 = extract<39:32>(v7231)
  t583 = extract<31:24>(v7231)
  t584 = extract<23:16>(v7231)
  t585 = extract<15:8>(v7231)
  t586 = extract<63:56>(v7567)
  t587 = extract<55:48>(v7567)
  t588 = extract<47:40>(v7567)
  t589 = extract<39:32>(v7567)
  t590 = extract<31:24>(v7567)
  t591 = extract<23:16>(v7567)
  t592 = extract<15:8>(v7567)
  t593 = extract<63:56>(v7643)
  t594 = extract<55:48>(v7643)
  t595 = extract<47:40>(v7643)
  t596 = extract<39:32>(v7643)
  t597 = extract<31:24>(v7643)
  t598 = extract<23:16>(v7643)
  t599 = extract<15:8>(v7643)
  t600 = extract<63:56>(v7819)
  t601 = extract<55:48>(v7819)
  t602 = extract<47:40>(v7819)
  t603 = extract<39:32>(v7819)
  t604 = extract<31:24>(v7819)
  t605 = extract<23:16>(v7819)
  t606 = extract<15:8>(v7819)
  t607 = extract<63:56>(v7934)
  t608 = extract<55:48>(v7934)
  t609 = extract<47:40>(v7934)
  t610 = extract<39:32>(v7934)
  t611 = extract<31:24>(v7934)
  t612 = extract<23:16>(v7934)
  t613 = extract<15:8>(v7934)
  t614 = extract<63:56>(v8143)
  t615 = extract<55:48>(v8143)
  t616 = extract<47:40>(v8143)
  t617 = extract<39:32>(v8143)
  t618 = extract<31:24>(v8143)
  t619 = extract<23:16>(v8143)
  t620 = extract<15:8>(v8143)
  t621 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8152, v8153, v8154, v8155, v8156, v8157, v8158, v8159)
  t622 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v7937, v7938, v7939, v7940, v7941, v7942, v7943, v7944)
  t623 = concat(v7828, v7829, v7830, v7831, v7832, v7833, v7834, v7835, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t624 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7652, v7653, v7654, v7655, v7656, v7657, v7658, v7659)
  t625 = concat(v7585, v7586, v7587, v7588, v7589, v7590, v7591, v7592, v7574, v7575, v7576, v7577, v7578, v7579, v7580, v7581)
  t626 = extract<63:56>(v8403)
  t627 = extract<55:48>(v8403)
  t628 = extract<47:40>(v8403)
  t629 = extract<39:32>(v8403)
  t630 = extract<31:24>(v8403)
  t631 = extract<23:16>(v8403)
  t632 = extract<15:8>(v8403)
  t633 = extract<63:56>(v9545)
  t634 = extract<55:48>(v9545)
  t635 = extract<47:40>(v9545)
  t636 = extract<39:32>(v9545)
  t637 = extract<31:24>(v9545)
  t638 = extract<23:16>(v9545)
  t639 = extract<15:8>(v9545)
  t640 = extract<63:56>(v9625)
  t641 = extract<55:48>(v9625)
  t642 = extract<47:40>(v9625)
  t643 = extract<39:32>(v9625)
  t644 = extract<31:24>(v9625)
  t645 = extract<23:16>(v9625)
  t646 = extract<15:8>(v9625)
  t647 = extract<63:56>(v9664)
  t648 = extract<55:48>(v9664)
  t649 = extract<47:40>(v9664)
  t650 = extract<39:32>(v9664)
  t651 = extract<31:24>(v9664)
  t652 = extract<23:16>(v9664)
  t653 = extract<15:8>(v9664)
  t654 = extract<63:56>(v9802)
  t655 = extract<55:48>(v9802)
  t656 = extract<47:40>(v9802)
  t657 = extract<39:32>(v9802)
  t658 = extract<31:24>(v9802)
  t659 = extract<23:16>(v9802)
  t660 = extract<15:8>(v9802)
  t661 = extract<63:56>(v9768)
  t662 = extract<55:48>(v9768)
  t663 = extract<47:40>(v9768)
  t664 = extract<39:32>(v9768)
  t665 = extract<31:24>(v9768)
  t666 = extract<23:16>(v9768)
  t667 = extract<15:8>(v9768)
  t668 = (extract<31:0>(v9833) * extract<31:0>(v9759))
  t669 = extract<63:56>(v9558)
  t670 = extract<55:48>(v9558)
  t671 = extract<47:40>(v9558)
  t672 = extract<39:32>(v9558)
  t673 = extract<31:24>(v9558)
  t674 = extract<23:16>(v9558)
  t675 = extract<15:8>(v9558)
  t676 = (extract<31:0>(v9777) * extract<31:0>(v9793))
  t677 = extract<31:0>(v9768)
  t678 = (v9960 * extract<31:0>(v9953))
  t679 = extract<63:56>(v9970)
  t680 = extract<55:48>(v9970)
  t681 = extract<47:40>(v9970)
  t682 = extract<39:32>(v9970)
  t683 = extract<31:24>(v9970)
  t684 = extract<23:16>(v9970)
  t685 = extract<15:8>(v9970)
  t686 = (v9906 - v9913)
  t687 = (v9840 + v9948)
  t688 = (extract<31:0>(v10069) + v10100)
  t689 = (extract<31:0>(v10076) + v10109)
  t690 = (v9906 - v9847)
  t691 = ((v10118 + v9963) + zext<?>(v10129))
  t692 = (extract<31:0>(v10098) + v10135)
  t693 = (v10144 << 0x16)
  t694 = (v9941 - v9802)
  t695 = ((extract<31:0>(v10169) + extract<31:0>(v10053)) + zext<?>(v10163))
  t696 = (v10171 + v10153)
  t697 = extract<63:56>(v10256)
  t698 = extract<55:48>(v10256)
  t699 = extract<47:40>(v10256)
  t700 = extract<39:32>(v10256)
  t701 = extract<31:24>(v10256)
  t702 = extract<23:16>(v10256)
  t703 = extract<15:8>(v10256)
  t704 = extract<63:56>(v10369)
  t705 = extract<55:48>(v10369)
  t706 = extract<47:40>(v10369)
  t707 = extract<39:32>(v10369)
  t708 = extract<31:24>(v10369)
  t709 = extract<23:16>(v10369)
  t710 = extract<15:8>(v10369)
  t711 = extract<63:56>(v10409)
  t712 = extract<55:48>(v10409)
  t713 = extract<47:40>(v10409)
  t714 = extract<39:32>(v10409)
  t715 = extract<31:24>(v10409)
  t716 = extract<23:16>(v10409)
  t717 = extract<15:8>(v10409)
  t718 = extract<63:56>(v10503)
  t719 = extract<55:48>(v10503)
  t720 = extract<47:40>(v10503)
  t721 = extract<39:32>(v10503)
  t722 = extract<31:24>(v10503)
  t723 = extract<23:16>(v10503)
  t724 = extract<15:8>(v10503)
  t725 = (extract<31:0>(v10523) & extract<31:0>(v10441))
  t726 = extract<63:56>(v10541)
  t727 = extract<55:48>(v10541)
  t728 = extract<47:40>(v10541)
  t729 = extract<39:32>(v10541)
  t730 = extract<31:24>(v10525)
  t731 = extract<23:16>(v10525)
  t732 = extract<15:8>(v10525)
  t733 = extract<63:56>(v10801)
  t734 = extract<55:48>(v10801)
  t735 = extract<47:40>(v10801)
  t736 = extract<39:32>(v10801)
  t737 = extract<31:24>(v10801)
  t738 = extract<23:16>(v10801)
  t739 = extract<15:8>(v10801)
  t740 = extract<63:56>(v11946)
  t741 = extract<55:48>(v11946)
  t742 = extract<47:40>(v11946)
  t743 = extract<39:32>(v11946)
  t744 = extract<31:24>(v11946)
  t745 = extract<23:16>(v11946)
  t746 = extract<15:8>(v11946)
  t747 = (v10525 & 0x1)
  t748 = extract<63:56>(v12029)
  t749 = extract<55:48>(v12029)
  t750 = extract<47:40>(v12029)
  t751 = extract<39:32>(v12029)
  t752 = extract<31:24>(v12028)
  t753 = extract<23:16>(v12028)
  t754 = extract<15:8>(v12028)
  t755 = extract<63:56>(v12462)
  t756 = extract<55:48>(v12462)
  t757 = extract<47:40>(v12462)
  t758 = extract<39:32>(v12462)
  t759 = extract<31:24>(v12462)
  t760 = extract<23:16>(v12462)
  t761 = extract<15:8>(v12462)
  t762 = extract<63:56>(v12556)
  t763 = extract<55:48>(v12556)
  t764 = extract<47:40>(v12556)
  t765 = extract<39:32>(v12556)
  t766 = extract<31:24>(v12556)
  t767 = extract<23:16>(v12556)
  t768 = extract<15:8>(v12556)
  t769 = extract<63:56>(v12820)
  t770 = extract<55:48>(v12820)
  t771 = extract<47:40>(v12820)
  t772 = extract<39:32>(v12820)
  t773 = extract<31:24>(v12820)
  t774 = extract<23:16>(v12820)
  t775 = extract<15:8>(v12820)
  t776 = extract<63:56>(v12757)
  t777 = extract<55:48>(v12757)
  t778 = extract<47:40>(v12757)
  t779 = extract<39:32>(v12757)
  t780 = extract<31:24>(v12757)
  t781 = extract<23:16>(v12757)
  t782 = extract<15:8>(v12757)
  t783 = extract<63:56>(v12586)
  t784 = extract<55:48>(v12586)
  t785 = extract<47:40>(v12586)
  t786 = extract<39:32>(v12586)
  t787 = extract<31:24>(v12586)
  t788 = extract<23:16>(v12586)
  t789 = extract<15:8>(v12586)
  t790 = ((v12816 == 0) ? 0x1 : 0x0)
  t791 = zext<?>(v12886)
  t792 = extract<63:56>(v12914)
  t793 = extract<55:48>(v12914)
  t794 = extract<47:40>(v12914)
  t795 = extract<39:32>(v12914)
  t796 = extract<31:24>(v12914)
  t797 = extract<23:16>(v12914)
  t798 = extract<15:8>(v12914)
  t799 = extract<63:56>(v13172)
  t800 = extract<55:48>(v13172)
  t801 = extract<47:40>(v13172)
  t802 = extract<39:32>(v13172)
  t803 = extract<31:24>(v13172)
  t804 = extract<23:16>(v13172)
  t805 = extract<15:8>(v13172)
  t806 = extract<63:56>(v13366)
  t807 = extract<55:48>(v13366)
  t808 = extract<47:40>(v13366)
  t809 = extract<39:32>(v13366)
  t810 = extract<31:24>(v13366)
  t811 = extract<23:16>(v13366)
  t812 = extract<15:8>(v13366)
  t813 = (extract<31:0>(v13427) ^ extract<31:0>(v13449))
  t814 = (0xe3a755c7 * v13456)
  t815 = (extract<31:0>(v13485) ^ extract<31:0>(v13507))
  t816 = (0xb6d189c7 * v13519)
  t817 = (v13527 ^ v13514)
  t818 = ((extract<7:0>(v13532) ^ 0x88) + 0xe1)
  t819 = zext<?>(v13629)
  t820 = extract<63:56>(v13734)
  t821 = extract<55:48>(v13734)
  t822 = extract<47:40>(v13734)
  t823 = extract<39:32>(v13734)
  t824 = extract<31:24>(v13734)
  t825 = extract<23:16>(v13734)
  t826 = extract<15:8>(v13734)
  t827 = extract<63:56>(v13831)
  t828 = extract<55:48>(v13831)
  t829 = extract<47:40>(v13831)
  t830 = extract<39:32>(v13831)
  t831 = extract<31:24>(v13831)
  t832 = extract<23:16>(v13831)
  t833 = extract<15:8>(v13831)
  t834 = extract<63:56>(v13866)
  t835 = extract<55:48>(v13866)
  t836 = extract<47:40>(v13866)
  t837 = extract<39:32>(v13866)
  t838 = extract<31:24>(v13866)
  t839 = extract<23:16>(v13866)
  t840 = extract<15:8>(v13866)
  t841 = extract<63:56>(v13941)
  t842 = extract<55:48>(v13941)
  t843 = extract<47:40>(v13941)
  t844 = extract<39:32>(v13941)
  t845 = extract<31:24>(v13941)
  t846 = extract<23:16>(v13941)
  t847 = extract<15:8>(v13941)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c7fc64: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420e05ed: mov rbp, rsp
    rbp = v2770;

    // 0x1420e05f7: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1420e05ff: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1420e0607: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1420e063f: mov rdx, rcx
    rdx = v2838;

    // 0x1420e0668: add rbx, rcx
    rbx = v2896;

    // 0x1420e06bf: mov rdx, rsi
    rdx = v2794;

    // 0x1420e06c2: xor rdx, rax
    rdx = t1;

    // 0x1420e06c5: imul rdx, rax
    rdx = t2;

    // 0x1420e06c9: mov rcx, rdx
    rcx = v3013;

    // 0x1420e06cc: shr rcx, 0x3c
    rcx = t3;

    // 0x1420e06d0: mov rdi, rdx
    rdi = v3013;

    // 0x1420e06d3: shr rdi, 0x20
    rdi = t4;

    // 0x1420e06d7: shr rdi, cl
    rdi = t5;

    // 0x1420e06da: xor rdi, rdx
    rdi = t6;

    // 0x1420e06dd: mov r8, rdi
    r8 = v3042;

    // 0x1420e06ea: mov rdi, rsi
    rdi = v2794;

    // 0x1420e06ed: xor rdi, rdx
    rdi = t7;

    // 0x1420e06f0: imul rdi, rdx
    rdi = t8;

    // 0x1420e06f4: mov rcx, rdi
    rcx = v3062;

    // 0x1420e06f7: shr rcx, 0x3c
    rcx = t9;

    // 0x1420e06fb: mov r10, rdi
    r10 = v3062;

    // 0x1420e06fe: shr r10, 0x20
    r10 = t10;

    // 0x1420e0702: shr r10, cl
    r10 = t11;

    // 0x1420e0705: imul r8, rax
    r8 = t12;

    // 0x1420e0709: xor r10, rdi
    r10 = t13;

    // 0x1420e070c: imul r10, rdx
    r10 = t14;

    // 0x1420e0710: xor r10, r8
    r10 = t15;

    // 0x1420e0720: xor rax, r10
    rax = t16;

    // 0x1420e0727: setne r11b
    r11 = t17;

    // 0x1420e073c: mov rdx, rsi
    rdx = v2794;

    // 0x1420e073f: xor rdx, rax
    rdx = t18;

    // 0x1420e0742: imul rdx, rax
    rdx = t19;

    // 0x1420e0746: mov rcx, rdx
    rcx = v3164;

    // 0x1420e0749: shr rcx, 0x3c
    rcx = t20;

    // 0x1420e074d: mov r10, rdx
    r10 = v3164;

    // 0x1420e0750: shr r10, 0x20
    r10 = t21;

    // 0x1420e0754: shr r10, cl
    r10 = t22;

    // 0x1420e0757: xor r10, rdx
    r10 = t23;

    // 0x1420e075a: imul r10, rax
    r10 = t24;

    // 0x1420e075e: xor r10, r8
    r10 = t25;

    // 0x1420e0772: xor rax, r10
    rax = t26;

    // 0x1420e0779: setne r13b
    r13 = t27;

    // 0x1420e0787: mov rdx, rsi
    rdx = v2794;

    // 0x1420e078a: xor rdx, rax
    rdx = t28;

    // 0x1420e078d: imul rdx, rax
    rdx = t29;

    // 0x1420e0791: mov rcx, rdx
    rcx = v3262;

    // 0x1420e0794: shr rcx, 0x3c
    rcx = t30;

    // 0x1420e0798: mov r10, rdx
    r10 = v3262;

    // 0x1420e079b: shr r10, 0x20
    r10 = t31;

    // 0x1420e079f: shr r10, cl
    r10 = t32;

    // 0x1420e07a2: xor r10, rdx
    r10 = t33;

    // 0x1420e07a5: imul r10, rax
    r10 = t34;

    // 0x1420e07a9: xor r10, r8
    r10 = t35;

    // 0x1420e07bd: sete cl
    rcx = t36;

    // 0x1420e07c7: setne sil
    rsi = t37;

    // 0x1420e07cb: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1420e07e1: mov r12, rdi
    r12 = v3348;

    // 0x1420e07e4: xor r12, r10
    r12 = t38;

    // 0x1420e07e7: imul r12, r10
    r12 = t39;

    // 0x1420e07eb: mov rcx, r12
    rcx = v3372;

    // 0x1420e07ee: shr rcx, 0x3c
    rcx = t40;

    // 0x1420e07f2: mov rax, r12
    rax = v3372;

    // 0x1420e07f5: shr rax, 0x20
    rax = t41;

    // 0x1420e07f9: shr rax, cl
    rax = t42;

    // 0x1420e07fc: xor rax, r12
    rax = t43;

    // 0x1420e07ff: imul rax, r10
    rax = t44;

    // 0x1420e080d: mov r10, rdi
    r10 = v3348;

    // 0x1420e0810: xor r10, r12
    r10 = t45;

    // 0x1420e0813: imul r10, r12
    r10 = t46;

    // 0x1420e0817: mov rcx, r10
    rcx = v3423;

    // 0x1420e081a: shr rcx, 0x3c
    rcx = t47;

    // 0x1420e081e: mov r8, r10
    r8 = v3423;

    // 0x1420e0821: shr r8, 0x20
    r8 = t48;

    // 0x1420e0825: shr r8, cl
    r8 = t49;

    // 0x1420e0828: xor r8, r10
    r8 = t50;

    // 0x1420e082b: imul r8, r12
    r8 = t51;

    // 0x1420e082f: xor rax, r8
    rax = t52;

    // 0x1420e083c: xor r12, rax
    r12 = t53;

    // 0x1420e0849: mov rdx, rdi
    rdx = v3348;

    // 0x1420e0850: xor rdx, r10
    rdx = t54;

    // 0x1420e0853: imul rdx, r10
    rdx = t55;

    // 0x1420e0857: mov rcx, rdx
    rcx = v3501;

    // 0x1420e085a: shr rcx, 0x3c
    rcx = t56;

    // 0x1420e085e: mov rax, rdx
    rax = v3501;

    // 0x1420e0861: shr rax, 0x20
    rax = t57;

    // 0x1420e0865: shr rax, cl
    rax = t58;

    // 0x1420e0868: xor rax, rdx
    rax = t59;

    // 0x1420e086b: imul rax, r10
    rax = t60;

    // 0x1420e086f: xor rax, r8
    rax = t61;

    // 0x1420e0880: xor rdi, r9
    rdi = t62;

    // 0x1420e0883: imul rdi, r9
    rdi = t63;

    // 0x1420e0887: mov rcx, rdi
    rcx = v3568;

    // 0x1420e088a: shr rcx, 0x3c
    rcx = t64;

    // 0x1420e088e: mov r10, rdi
    r10 = v3568;

    // 0x1420e0891: shr r10, 0x20
    r10 = t65;

    // 0x1420e0895: shr r10, cl
    r10 = t66;

    // 0x1420e08a2: xor rcx, rax
    rcx = t67;

    // 0x1420e08a5: or rcx, r12
    rcx = t68;

    // 0x1420e08a8: xor r10, rdi
    r10 = t69;

    // 0x1420e08ab: imul r10, r9
    r10 = t70;

    // 0x1420e08af: xor r10, r8
    r10 = t71;

    // 0x1420e08bc: xor rdx, r10
    rdx = t72;

    // 0x1420e08bf: mov r8, qword ptr [rbp - 8]
    r8 = v2989;

    // 0x1420e08cb: or rdx, rcx
    rdx = t73;

    // 0x1420e08ce: sete dil
    rdi = t74;

    // 0x1420e08d2: or r11, qword ptr [rbp - 0x30]
    r11 = t75;

    // 0x1420e08d6: or r13, r11
    r13 = t76;

    // 0x1420e08d9: or rsi, r13
    rsi = t77;

    // 0x1420e08f0: or rdi, rcx
    rdi = v3706;

    // 0x1420e08fa: or rsi, rdi
    rsi = v3681;

    // 0x1420e0907: imul rax, rsi
    rax = t78;

    // 0x1420e0915: add rcx, rax
    rcx = t79;

    // 0x1420e0918: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x1420e091f: imul rcx, qword ptr [rax + 0x100]
    rcx = t80;

    // 0x1420e092e: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1420e0935: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1420e094b: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1420e0956: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1420e0964: mov r13, qword ptr [rax + 0xc0]
    r13 = v2390;

    // 0x1420e096b: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1420e0979: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x1420e0984: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1420e0992: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x1420e09a0: mov r9, qword ptr [rax + 0x150]
    r9 = v2403;

    // 0x1420e09ae: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1420e09c6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2923;

    // 0x1420e09db: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2855;

    // 0x1420e09df: mov rcx, rbx
    rcx = v3946;

    // 0x1420e09f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v2838;

    // 0x1420e09fd: add rax, rdx
    rax = v3974;

    // 0x1420e0a22: mov rcx, rbx
    rcx = v3946;

    // 0x1420e0a3c: add rax, rdx
    rax = v4038;

    // 0x1420e0a61: mov rcx, rbx
    rcx = v3946;

    // 0x1420e0a7b: add rax, rdx
    rax = v4102;

    // 0x1420e0aa0: mov rcx, rbx
    rcx = v3946;

    // 0x1420e0aba: add rax, rdx
    rax = v4166;

    // 0x1420e0adf: mov rcx, rbx
    rcx = v3946;

    // 0x1420e0af9: add rax, rdx
    rax = v4230;

    // 0x1420e0b1e: mov rcx, rbx
    rcx = v3946;

    // 0x1420e0b38: add rax, rdx
    rax = v4294;

    // 0x1420e0b5d: mov rax, rbx
    rax = v3946;

    // 0x1420e0b77: add rcx, rdx
    rcx = v4358;

    // 0x1420e0b8b: mov rdx, r11
    rdx = v4383;

    // 0x1420e0bd3: imul rsi, rcx
    rsi = v4405;

    // 0x1420e0bd7: mov rdi, rcx
    rdi = v4456;

    // 0x1420e0bee: imul rsi, r9
    rsi = t81;

    // 0x1420e0c11: mov rcx, r13
    rcx = v3842;

    // 0x1420e0c37: mov rdx, r10
    rdx = v3968;

    // 0x1420e0c3e: mov rcx, rbx
    rcx = v3946;

    // 0x1420e0c44: sub rcx, rsi
    rcx = v4576;

    // 0x1420e0c57: add rax, rsi
    rax = v4602;

    // 0x1420e0c5e: add rax, r8
    rax = v4610;

    // 0x1420e0c83: mov rcx, rbx
    rcx = v3946;

    // 0x1420e0c96: imul rsi, rdi
    rsi = v4666;

    // 0x1420e0cc8: mov r9, r14
    r9 = v2792;

    // 0x1420e0ccb: mov r10, r14
    r10 = v2792;

    // 0x1420e0d11: sub rsi, rcx
    rsi = v4800;

    // 0x1420e0d25: add rax, rcx
    rax = v4776;

    // 0x1420e0d45: mov r11, rsi
    r11 = v4834;

    // 0x1420e0d55: lea rcx, [rax + rbp]
    rcx = v2782;

    // 0x1420e0d60: mov rdi, qword ptr [rbp - 8]
    rdi = v2989;

    // 0x1420e0d79: mov r14, r11
    r14 = v4858;

    // 0x1420e0d80: add rsi, r8
    rsi = v4900;

    // 0x1420e0dbf: sub rsi, rcx
    rsi = v4991;

    // 0x1420e0dd3: add rax, rcx
    rax = v4978;

    // 0x1420e0df7: lea rdx, [rax + rbp]
    rdx = v2782;

    // 0x1420e0e2d: add r11, r8
    r11 = v4900;

    // 0x1420e0e41: mov rdx, rbx
    rdx = v3946;

    // 0x1420e0e54: imul rcx, qword ptr [rbp - 0x50]
    rcx = v5186;

    // 0x1420e0ea8: mov r14, qword ptr [rbp - 0x18]
    r14 = v2838;

    // 0x1420e0eb0: sub rsi, rcx
    rsi = v5276;

    // 0x1420e0ec4: add rax, rcx
    rax = v5286;

    // 0x1420e0ec7: lea rcx, [rax + rbp]
    rcx = v2782;

    // 0x1420e0f14: add rdi, r8
    rdi = v5388;

    // 0x1420e0f25: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4120;

    // 0x1420e0f2c: mov rsi, r8
    rsi = v5421;

    // 0x1420e0f2f: xor rsi, rdi
    rsi = v5419;

    // 0x1420e0f36: mov rcx, rsi
    rcx = v5432;

    // 0x1420e0f3d: mov rax, rsi
    rax = v5432;

    // 0x1420e0f54: mov r9, r8
    r9 = v5421;

    // 0x1420e0f57: mov r10, r8
    r10 = v5421;

    // 0x1420e0f5a: xor r9, rsi
    r9 = v5468;

    // 0x1420e0f61: mov rcx, r9
    rcx = v5481;

    // 0x1420e0f68: mov r8, r9
    r8 = v5481;

    // 0x1420e0f8a: mov r9, r10
    r9 = v5472;

    // 0x1420e0f8d: mov r11, r10
    r11 = v5472;

    // 0x1420e0f90: xor r9, rsi
    r9 = v5532;

    // 0x1420e0f97: mov rcx, r9
    rcx = v5545;

    // 0x1420e0f9e: mov r10, r9
    r10 = v5545;

    // 0x1420e0fd6: mov r9, r11
    r9 = v5536;

    // 0x1420e0fd9: xor r9, r8
    r9 = v5611;

    // 0x1420e0fe0: mov rcx, r9
    rcx = v5622;

    // 0x1420e0fe7: mov r10, r9
    r10 = v5622;

    // 0x1420e101a: mov r8, r11
    r8 = v5536;

    // 0x1420e101d: xor r8, rsi
    r8 = v5694;

    // 0x1420e1024: mov rcx, r8
    rcx = v5705;

    // 0x1420e102b: mov r9, r8
    r9 = v5705;

    // 0x1420e105a: mov rdx, rax
    rdx = v5773;

    // 0x1420e1067: mov rax, qword ptr [rbp - 0xc8]
    rax = v3803;

    // 0x1420e106e: mov r9, rax
    r9 = v5781;

    // 0x1420e1078: mov rcx, r9
    rcx = v5792;

    // 0x1420e107f: mov r8, r9
    r8 = v5792;

    // 0x1420e1093: mov r10, rax
    r10 = v5781;

    // 0x1420e1096: mov r11, rax
    r11 = v5781;

    // 0x1420e10a0: mov rcx, r10
    rcx = v5834;

    // 0x1420e10a7: mov rax, r10
    rax = v5834;

    // 0x1420e10d9: mov r8, r11
    r8 = v5825;

    // 0x1420e10e3: mov rcx, r8
    rcx = v5912;

    // 0x1420e10ea: mov r9, r8
    r9 = v5912;

    // 0x1420e1115: mov r9, r11
    r9 = v5825;

    // 0x1420e111f: mov rcx, r9
    rcx = v5979;

    // 0x1420e1126: mov r10, r9
    r10 = v5979;

    // 0x1420e114d: mov r10, r14
    r10 = v5284;

    // 0x1420e1165: sub rdi, rdx
    rdi = v6064;

    // 0x1420e117c: mov rbx, rsi
    rbx = v6111;

    // 0x1420e1189: mov r8, r11
    r8 = v5825;

    // 0x1420e1193: mov rcx, r8
    rcx = v6126;

    // 0x1420e119a: mov r9, r8
    r9 = v6126;

    // 0x1420e11b5: add rdi, rdx
    rdi = v5777;

    // 0x1420e11b8: sub r9, rdi
    r9 = v6184;

    // 0x1420e11cc: add rax, rdi
    rax = v6191;

    // 0x1420e11df: sub r9, rax
    r9 = v6238;

    // 0x1420e11f0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3231;

    // 0x1420e11f4: or rcx, qword ptr [rbp - 0x38]
    rcx = t82;

    // 0x1420e11f8: sete bl
    rbx = t83;

    // 0x1420e1208: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2794;

    // 0x1420e120f: xor rdi, rsi
    rdi = t84;

    // 0x1420e1212: imul rdi, rsi
    rdi = t85;

    // 0x1420e1216: mov rcx, rdi
    rcx = v6294;

    // 0x1420e1219: shr rcx, 0x3c
    rcx = t86;

    // 0x1420e121d: mov rdx, rdi
    rdx = v6294;

    // 0x1420e1220: shr rdx, 0x20
    rdx = t87;

    // 0x1420e1224: shr rdx, cl
    rdx = t88;

    // 0x1420e122a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3333;

    // 0x1420e123b: xor rdx, rdi
    rdx = t89;

    // 0x1420e123e: imul rdx, rsi
    rdx = t90;

    // 0x1420e1242: xor rdx, qword ptr [rbp - 0x10]
    rdx = t91;

    // 0x1420e124a: mov rdi, rdx
    rdi = v6356;

    // 0x1420e124d: sub rdi, rax
    rdi = v6374;

    // 0x1420e1250: sub rdi, r9
    rdi = v6376;

    // 0x1420e125d: mov r8, qword ptr [rbp - 0x40]
    r8 = v3348;

    // 0x1420e1261: xor r8, rsi
    r8 = t92;

    // 0x1420e1264: imul r8, rsi
    r8 = t93;

    // 0x1420e1268: mov rcx, r8
    rcx = v6403;

    // 0x1420e126b: shr rcx, 0x3c
    rcx = t94;

    // 0x1420e126f: mov r14, r8
    r14 = v6403;

    // 0x1420e1272: shr r14, 0x20
    r14 = t95;

    // 0x1420e1276: shr r14, cl
    r14 = t96;

    // 0x1420e1283: add rdx, rdi
    rdx = t97;

    // 0x1420e1286: xor r14, r8
    r14 = t98;

    // 0x1420e1289: imul r14, rsi
    r14 = t99;

    // 0x1420e128d: xor r14, qword ptr [rbp - 0x68]
    r14 = t100;

    // 0x1420e1299: add r10, rax
    r10 = v6221;

    // 0x1420e12a6: sub rcx, r10
    rcx = v6474;

    // 0x1420e12a9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3777;

    // 0x1420e12ad: add r10, rsi
    r10 = v6484;

    // 0x1420e12f7: add rsi, r14
    rsi = t101;

    // 0x1420e12fe: sub r14, rax
    r14 = v6453;

    // 0x1420e1301: sub r14, r9
    r14 = v6619;

    // 0x1420e1304: sub r14, rdx
    r14 = v6627;

    // 0x1420e130f: sub r14, rcx
    r14 = v6635;

    // 0x1420e131c: add rax, r14
    rax = t102;

    // 0x1420e131f: add r10, rcx
    r10 = v6486;

    // 0x1420e1337: add rcx, rax
    rcx = v6675;

    // 0x1420e139b: mov r10, qword ptr [rbp - 0x40]
    r10 = v3348;

    // 0x1420e139f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4632;

    // 0x1420e13a6: sub r10, rdx
    r10 = v6782;

    // 0x1420e13b1: mov rbx, qword ptr [rbp - 8]
    rbx = v6155;

    // 0x1420e13b5: or r14, rbx
    r14 = v6796;

    // 0x1420e13b8: mov r8, r10
    r8 = v6786;

    // 0x1420e13bb: imul r8, r14
    r8 = v6812;

    // 0x1420e13bf: sub rax, rdx
    rax = v6708;

    // 0x1420e13c2: sub rax, r8
    rax = t103;

    // 0x1420e13cf: add r9, rax
    r9 = t104;

    // 0x1420e13d2: sub r10, r8
    r10 = t105;

    // 0x1420e13d5: lea rax, [r8 + rdx]
    rax = v6814;

    // 0x1420e13d9: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6248;

    // 0x1420e13e4: add rax, r9
    rax = v6852;

    // 0x1420e13ee: sub r10, r9
    r10 = v6844;

    // 0x1420e1406: mov rax, r11
    rax = v6717;

    // 0x1420e1413: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3790;

    // 0x1420e141a: sub r8, rax
    r8 = t106;

    // 0x1420e1427: add r8, rdi
    r8 = t107;

    // 0x1420e1431: mov r11, r14
    r11 = v6805;

    // 0x1420e1434: imul r11, r8
    r11 = v6948;

    // 0x1420e143b: sub rdx, r11
    rdx = t108;

    // 0x1420e143e: add rdx, rdi
    rdx = t109;

    // 0x1420e1441: mov rax, qword ptr [rbp - 0x90]
    rax = v3844;

    // 0x1420e144f: sub rax, r12
    rax = t110;

    // 0x1420e145c: add r15, rax
    r15 = t111;

    // 0x1420e145f: mov rax, r14
    rax = v6805;

    // 0x1420e1462: imul rax, r15
    rax = v7020;

    // 0x1420e146d: sub rcx, rax
    rcx = t112;

    // 0x1420e147a: add r8, rcx
    r8 = t113;

    // 0x1420e147d: mov r13, rsi
    r13 = v6854;

    // 0x1420e1480: mov r9, rsi
    r9 = v6854;

    // 0x1420e1483: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6046;

    // 0x1420e1487: or r13, rcx
    r13 = v7075;

    // 0x1420e148a: mov rax, rbx
    rax = v6803;

    // 0x1420e148d: or r13, rbx
    r13 = v6803;

    // 0x1420e1490: or rax, rcx
    rax = v7075;

    // 0x1420e1493: mov rbx, rax
    rbx = v7093;

    // 0x1420e1496: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3857;

    // 0x1420e149a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4858;

    // 0x1420e14ae: mov r10, rcx
    r10 = v7116;

    // 0x1420e14b5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3909;

    // 0x1420e14bc: sub rcx, rsi
    rcx = t114;

    // 0x1420e14bf: add rcx, rdi
    rcx = t115;

    // 0x1420e14c9: mov rax, qword ptr [rbp - 0x88]
    rax = v4782;

    // 0x1420e14da: mov rdi, r14
    rdi = v6805;

    // 0x1420e14dd: imul r14, rcx
    r14 = v7147;

    // 0x1420e14e1: sub rax, r14
    rax = t116;

    // 0x1420e14ee: add rcx, rax
    rcx = t117;

    // 0x1420e14f5: mov rax, qword ptr [rbp - 0x10]
    rax = t118;

    // 0x1420e14f9: sub rax, qword ptr [rbp - 0xb0]
    rax = v7219;

    // 0x1420e150a: add rcx, rax
    rcx = t119;

    // 0x1420e1511: mov rax, qword ptr [rbp - 0x28]
    rax = v4493;

    // 0x1420e1515: sub rax, qword ptr [rbp - 0xf0]
    rax = v7250;

    // 0x1420e1548: mov rcx, r9
    rcx = v7073;

    // 0x1420e154f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3719;

    // 0x1420e1556: mov rbx, r12
    rbx = v7315;

    // 0x1420e1559: or rbx, r13
    rbx = v7086;

    // 0x1420e155c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6327;

    // 0x1420e1563: or rbx, r9
    rbx = v7326;

    // 0x1420e156e: imul rdi, r10
    rdi = v7124;

    // 0x1420e1572: mov rax, qword ptr [rbp - 0xa8]
    rax = v5123;

    // 0x1420e1587: mov r10, rcx
    r10 = v7309;

    // 0x1420e1594: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3883;

    // 0x1420e159b: imul r8, rsi
    r8 = t120;

    // 0x1420e159f: mov rax, qword ptr [rbp - 0xd8]
    rax = v4056;

    // 0x1420e15a6: sub rsi, rax
    rsi = v7383;

    // 0x1420e15ad: sub r8, rax
    r8 = v7385;

    // 0x1420e15b0: sub r8, r13
    r8 = v7403;

    // 0x1420e15b7: mov rax, qword ptr [rbp - 0x18]
    rax = v7200;

    // 0x1420e15cd: mov rcx, qword ptr [rbp - 8]
    rcx = v7294;

    // 0x1420e15d1: add rax, rcx
    rax = v7440;

    // 0x1420e15df: or r10, r9
    r10 = v7326;

    // 0x1420e15e9: mov r10, qword ptr [rbp - 0x20]
    r10 = v7231;

    // 0x1420e15f5: sub rcx, rax
    rcx = v7442;

    // 0x1420e1606: add rax, rcx
    rax = v7521;

    // 0x1420e1614: or r9, r12
    r9 = v7315;

    // 0x1420e1617: mov rax, qword ptr [rbp - 0x40]
    rax = v6879;

    // 0x1420e161f: add rax, qword ptr [rbp - 0x118]
    rax = v6860;

    // 0x1420e1626: mov rcx, rax
    rcx = v7559;

    // 0x1420e1629: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1420e1630: mov rax, qword ptr [rbp - 0x38]
    rax = v6687;

    // 0x1420e163d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6948;

    // 0x1420e1647: add r11, qword ptr [rbp - 0x110]
    r11 = t121;

    // 0x1420e164e: sub rcx, rdx
    rcx = v7597;

    // 0x1420e1651: add r11, rdx
    r11 = v7605;

    // 0x1420e165e: add rax, r11
    rax = t122;

    // 0x1420e1665: add rax, rcx
    rax = v7631;

    // 0x1420e166d: mov rax, qword ptr [rbp - 0xc8]
    rax = v3803;

    // 0x1420e1674: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4248;

    // 0x1420e167b: sub rax, rdx
    rax = v7662;

    // 0x1420e1682: add rax, rdx
    rax = v7664;

    // 0x1420e168a: mov rax, qword ptr [rbp - 0x180]
    rax = v3816;

    // 0x1420e1691: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4434;

    // 0x1420e1698: sub rax, rdx
    rax = v7697;

    // 0x1420e169f: add rax, rdx
    rax = v7699;

    // 0x1420e16a7: mov rax, qword ptr [rbp - 0x188]
    rax = v3829;

    // 0x1420e16ae: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4184;

    // 0x1420e16b5: sub rax, rdx
    rax = v7732;

    // 0x1420e16bc: add rax, rdx
    rax = v7734;

    // 0x1420e16c7: mov rax, qword ptr [rbp - 0x70]
    rax = v7030;

    // 0x1420e16cb: sub r15, rax
    r15 = t123;

    // 0x1420e16ce: add rax, qword ptr [rbp - 0x120]
    rax = t124;

    // 0x1420e16d5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7335;

    // 0x1420e16d9: sub r15, rcx
    r15 = v7769;

    // 0x1420e16dc: add rax, rcx
    rax = v7777;

    // 0x1420e16df: mov rcx, rax
    rcx = v7795;

    // 0x1420e16ec: add rax, rcx
    rax = t125;

    // 0x1420e16f3: add rax, r15
    rax = v7807;

    // 0x1420e16fe: mov rax, qword ptr [rbp - 0x30]
    rax = v7116;

    // 0x1420e1705: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7364;

    // 0x1420e170c: sub rax, rcx
    rax = v7840;

    // 0x1420e170f: mov r10, qword ptr [rbp - 0x150]
    r10 = v4900;

    // 0x1420e1719: add rdi, rcx
    rdi = v7848;

    // 0x1420e1720: add rdi, rax
    rdi = v7876;

    // 0x1420e172b: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3870;

    // 0x1420e1732: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4312;

    // 0x1420e1739: sub rdi, rdx
    rdi = v7899;

    // 0x1420e1740: add rdi, rdx
    rdi = v7901;

    // 0x1420e174b: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3762;

    // 0x1420e175a: mov rax, qword ptr [rbp - 0xd8]
    rax = v4056;

    // 0x1420e1761: add rax, r13
    rax = v7399;

    // 0x1420e1764: sub rsi, r13
    rsi = v7391;

    // 0x1420e1767: add rax, r8
    rax = v7419;

    // 0x1420e176a: sub rsi, r8
    rsi = v7957;

    // 0x1420e176d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3719;

    // 0x1420e1778: add rsi, rax
    rsi = v7965;

    // 0x1420e1783: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3896;

    // 0x1420e178a: mov rax, qword ptr [rbp - 0xf0]
    rax = v3992;

    // 0x1420e1791: sub rcx, rax
    rcx = v8006;

    // 0x1420e1794: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7260;

    // 0x1420e1798: add rax, rsi
    rax = v8018;

    // 0x1420e179b: sub rcx, rsi
    rcx = v8010;

    // 0x1420e179e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7467;

    // 0x1420e17a5: or rsi, rdx
    rsi = v7981;

    // 0x1420e17ac: add rcx, rax
    rcx = v8020;

    // 0x1420e17b7: mov rax, qword ptr [rbp - 0x108]
    rax = v2794;

    // 0x1420e17be: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4120;

    // 0x1420e17c5: sub rax, rcx
    rax = v8068;

    // 0x1420e17cc: add rax, rcx
    rax = v8070;

    // 0x1420e17d7: mov rax, qword ptr [rbp - 0xc0]
    rax = v7147;

    // 0x1420e17e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7425;

    // 0x1420e17e5: sub rax, rcx
    rax = v8105;

    // 0x1420e17ec: add r14, r10
    r14 = t126;

    // 0x1420e17ef: add r14, rcx
    r14 = v8127;

    // 0x1420e17f2: add r14, rax
    r14 = v8135;

    // 0x1420e17fd: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6753;

    // 0x1420e1804: mov rax, qword ptr [rbp - 0xb0]
    rax = v4632;

    // 0x1420e180b: sub rcx, rax
    rcx = v8162;

    // 0x1420e180e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7487;

    // 0x1420e1812: add rax, rsi
    rax = v8174;

    // 0x1420e1815: sub rcx, rsi
    rcx = v8166;

    // 0x1420e1818: mov rsi, rcx
    rsi = v8184;

    // 0x1420e182c: add rcx, rax
    rcx = v8176;

    // 0x1420e1837: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6581;

    // 0x1420e1846: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6600;

    // 0x1420e184a: sub rsi, rcx
    rsi = v8233;

    // 0x1420e1857: add rax, rsi
    rax = t127;

    // 0x1420e1862: add rcx, qword ptr [rbp - 0x68]
    rcx = v6513;

    // 0x1420e1866: mov rsi, rcx
    rsi = v8257;

    // 0x1420e1876: add rcx, rax
    rcx = v8269;

    // 0x1420e1881: mov rax, qword ptr [rbp - 0x80]
    rax = v6552;

    // 0x1420e1885: add rax, qword ptr [rbp - 0x58]
    rax = v8296;

    // 0x1420e1891: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7531;

    // 0x1420e1898: mov rcx, qword ptr [rbp - 8]
    rcx = v7502;

    // 0x1420e189c: sub rcx, rsi
    rcx = v8319;

    // 0x1420e18a9: add rax, rcx
    rax = v8329;

    // 0x1420e18b0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7277;

    // 0x1420e18b4: add rcx, qword ptr [rbp - 0x130]
    rcx = v3842;

    // 0x1420e18bb: add rcx, qword ptr [rbp - 0x98]
    rcx = v8345;

    // 0x1420e18c2: add rcx, rsi
    rcx = v8353;

    // 0x1420e18c5: add rcx, rax
    rcx = v8361;

    // 0x1420e18e0: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8277;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8298;

    // 0x14038d65a: mov rsp, r12
    rsp = v7569;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t128;
    zmm0 = t129;
    zmm0 = t130;
    zmm0 = t131;
    zmm0 = t132;

    // 0x14038d691: mov r12, rsp
    r12 = v9210;

    // 0x140f24870: mov rbp, rsp
    rbp = v9302;

    // 0x140f2487a: mov rax, qword ptr [r12]
    rax = v9242;

    // 0x140f2489d: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v9263;

    // 0x140f248c1: mov rax, rdi
    rax = v9358;

    // 0x140f248dc: or rdi, rcx
    rdi = v9375;

    // 0x140f2493b: imul rax, rcx
    rax = v9533;

    // 0x140f2493f: mov rcx, qword ptr [r12 + 8]
    rcx = v7567;

    // 0x140f2494b: mov r8, qword ptr [r12 + 0x30]
    r8 = v7643;

    // 0x140f2498f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7819;

    // 0x140f249b6: mov rcx, qword ptr [r12 + 0x100]
    rcx = v7934;

    // 0x140f249fb: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8143;

    // 0x140f24a0f: mov r14, qword ptr [rax + rdi]
    r14 = v6600;

    // 0x140f24a18: mov r10, rdx
    r10 = v9729;

    // 0x140f24a1b: and r10, rcx
    r10 = t133;

    // 0x140f24a1e: mov rbx, r14
    rbx = v9744;

    // 0x140f24a21: and rbx, rcx
    rbx = t134;

    // 0x140f24a24: mov r11, rdx
    r11 = v9729;

    // 0x140f24a27: mov rsi, rdx
    rsi = v9729;

    // 0x140f24a2a: shr r11, 0x1e
    r11 = t135;

    // 0x140f24a2e: and r11, rcx
    r11 = t136;

    // 0x140f24a31: mov rdx, r14
    rdx = v9744;

    // 0x140f24a34: shr rdx, 0x1e
    rdx = t137;

    // 0x140f24a38: and rdx, rcx
    rdx = t138;

    // 0x140f24a3b: mov rcx, r8
    rcx = v9558;

    // 0x140f24a3e: and rcx, r9
    rcx = t139;

    // 0x140f24a45: mov rcx, rsi
    rcx = v9768;

    // 0x140f24a4f: shr rcx, 0x3c
    rcx = t140;

    // 0x140f24a53: imul ecx, ebx
    rcx = t141;

    // 0x140f24a56: mov r9, rbx
    r9 = v9759;

    // 0x140f24a59: imul rbx, r10
    rbx = t142;

    // 0x140f24a5d: imul r9, r11
    r9 = t143;

    // 0x140f24a68: mov r12, r9
    r12 = v9851;

    // 0x140f24a6b: shl r12, 0x1e
    r12 = t144;

    // 0x140f24a6f: add r12, rbx
    r12 = t145;

    // 0x140f24a72: imul r10, rdx
    r10 = t146;

    // 0x140f24a76: mov r13, r10
    r13 = v9883;

    // 0x140f24a79: shl r13, 0x1e
    r13 = t147;

    // 0x140f24a7d: add r13, r12
    r13 = t148;

    // 0x140f24a8a: and r12, r15
    r12 = t149;

    // 0x140f24a8d: and r15, r13
    r15 = t150;

    // 0x140f24a90: add r13, r8
    r13 = t151;

    // 0x140f24aa4: and r13, rax
    r13 = t152;

    // 0x140f24aa7: imul r11d, edx
    r11 = t153;

    // 0x140f24aab: shr r14, 0x3c
    r14 = t154;

    // 0x140f24aaf: mov edi, esi
    rdi = t155;

    // 0x140f24ab1: imul edi, r14d
    rdi = t156;

    // 0x140f24abf: imul rax, qword ptr [rbp - 0x78]
    rax = t157;

    // 0x140f24afd: shr r8, 0x26
    r8 = t158;

    // 0x140f24b01: mov rdx, r15
    rdx = v9913;

    // 0x140f24b04: shr rdx, 0x26
    rdx = t159;

    // 0x140f24b08: shr r9, 0x1e
    r9 = t160;

    // 0x140f24b0c: shr r10, 0x1e
    r10 = t161;

    // 0x140f24b15: seta al
    rax = t162;

    // 0x140f24b18: add ecx, r11d
    rcx = t163;

    // 0x140f24b1b: add r9d, ecx
    r9 = t164;

    // 0x140f24b1e: add r10d, r9d
    r10 = t165;

    // 0x140f24b24: adc r10d, edi
    r10 = t166;

    // 0x140f24b27: add eax, r10d
    rax = t167;

    // 0x140f24b2a: shl eax, 0x16
    rax = t168;

    // 0x140f24b31: mov rcx, rdx
    rcx = v10062;

    // 0x140f24b34: adc ecx, r8d
    rcx = t169;

    // 0x140f24b37: add ecx, eax
    rcx = t170;

    // 0x140f24b39: shl rcx, 0x26
    rcx = t171;

    // 0x140f24b3d: or rcx, r13
    rcx = t172;

    // 0x140f24b4a: mov rdx, rcx
    rdx = v10196;

    // 0x140f24b4d: mov rsi, rcx
    rsi = v10196;

    // 0x140f24b50: xor rdx, rax
    rdx = t173;

    // 0x140f24b53: imul rdx, rax
    rdx = t174;

    // 0x140f24b57: mov rcx, rdx
    rcx = v10216;

    // 0x140f24b5a: shr rcx, 0x3c
    rcx = t175;

    // 0x140f24b5e: mov r12, rdx
    r12 = v10216;

    // 0x140f24b61: shr r12, 0x20
    r12 = t176;

    // 0x140f24b65: shr r12, cl
    r12 = t177;

    // 0x140f24b68: xor r12, rdx
    r12 = t178;

    // 0x140f24b75: mov rdi, rsi
    rdi = v10207;

    // 0x140f24b78: mov r8, rsi
    r8 = v10207;

    // 0x140f24b7b: xor rdi, rdx
    rdi = t179;

    // 0x140f24b7e: imul rdi, rdx
    rdi = t180;

    // 0x140f24b82: mov rcx, rdi
    rcx = v10265;

    // 0x140f24b85: shr rcx, 0x3c
    rcx = t181;

    // 0x140f24b89: mov rsi, rdi
    rsi = v10265;

    // 0x140f24b8c: shr rsi, 0x20
    rsi = t182;

    // 0x140f24b90: shr rsi, cl
    rsi = t183;

    // 0x140f24b93: imul r12, rax
    r12 = t184;

    // 0x140f24b97: xor rsi, rdi
    rsi = t185;

    // 0x140f24b9a: imul rsi, rdx
    rsi = t186;

    // 0x140f24b9e: xor rsi, r12
    rsi = t187;

    // 0x140f24bab: mov rdx, r8
    rdx = v10256;

    // 0x140f24bb2: xor rdx, rax
    rdx = t188;

    // 0x140f24bb5: imul rdx, rax
    rdx = t189;

    // 0x140f24bb9: mov rcx, rdx
    rcx = v10338;

    // 0x140f24bbc: shr rcx, 0x3c
    rcx = t190;

    // 0x140f24bc0: mov rdi, rdx
    rdi = v10338;

    // 0x140f24bc3: shr rdi, 0x20
    rdi = t191;

    // 0x140f24bc7: shr rdi, cl
    rdi = t192;

    // 0x140f24bd4: xor rcx, rsi
    rcx = t193;

    // 0x140f24bd7: mov rsi, rcx
    rsi = v10369;

    // 0x140f24be1: xor rdi, rdx
    rdi = t194;

    // 0x140f24be4: imul rdi, rax
    rdi = t195;

    // 0x140f24be8: xor rdi, r12
    rdi = t196;

    // 0x140f24bf5: xor rcx, rdi
    rcx = t197;

    // 0x140f24c01: or rcx, rsi
    rcx = t198;

    // 0x140f24c04: sete al
    rax = t199;

    // 0x140f24c11: mov rsi, r8
    rsi = v10256;

    // 0x140f24c14: xor rsi, rdx
    rsi = t200;

    // 0x140f24c17: imul rsi, rdx
    rsi = t201;

    // 0x140f24c1b: mov rcx, rsi
    rcx = v10454;

    // 0x140f24c1e: shr rcx, 0x3c
    rcx = t202;

    // 0x140f24c22: mov rdi, rsi
    rdi = v10454;

    // 0x140f24c25: shr rdi, 0x20
    rdi = t203;

    // 0x140f24c29: shr rdi, cl
    rdi = t204;

    // 0x140f24c2c: xor rdi, rsi
    rdi = t205;

    // 0x140f24c2f: imul rdi, rdx
    rdi = t206;

    // 0x140f24c33: xor rdi, r12
    rdi = t207;

    // 0x140f24c40: xor rcx, rdi
    rcx = t208;

    // 0x140f24c4f: sete cl
    rcx = t209;

    // 0x140f24c52: and ecx, eax
    rcx = t210;

    // 0x140f24c54: mov r11, qword ptr [rbp - 0x40]
    r11 = v10024;

    // 0x140f24c5c: imul rax, rcx
    rax = t211;

    // 0x140f24c60: mov r8, rcx
    r8 = v10526;

    // 0x140f24c6a: mov r9, qword ptr [rbp - 0x10]
    r9 = v9599;

    // 0x140f24c74: sub r14, rax
    r14 = t212;

    // 0x140f24c77: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10004;

    // 0x140f24c7e: add rcx, rax
    rcx = t213;

    // 0x140f24c81: mov r10, qword ptr [rbp - 0x30]
    r10 = v9518;

    // 0x140f24c85: imul r14, r10
    r14 = v10563;

    // 0x140f24c89: add rcx, r14
    rcx = t214;

    // 0x140f24ca4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9352;

    // 0x140f24cbc: imul rdx, r8
    rdx = t215;

    // 0x140f24cc3: sub rcx, rdx
    rcx = t216;

    // 0x140f24cc9: add rax, rdx
    rax = t217;

    // 0x140f24ccc: imul rcx, r10
    rcx = v10659;

    // 0x140f24cd0: add rax, rcx
    rax = t218;

    // 0x140f24d0d: imul rdx, r8
    rdx = t219;

    // 0x140f24d18: sub rcx, rdx
    rcx = t220;

    // 0x140f24d1b: imul rcx, r10
    rcx = v10763;

    // 0x140f24d22: add rax, rdx
    rax = t221;

    // 0x140f24d25: add rax, rcx
    rax = t222;

    // 0x140f24d32: imul rdx, qword ptr [rbp - 0x70]
    rdx = t223;

    // 0x140f24d86: imul rcx, r8
    rcx = t224;

    // 0x140f24d8a: add rdx, rcx
    rdx = t225;

    // 0x140f24d8d: mov r8, qword ptr [rbp - 0x28]
    r8 = v9477;

    // 0x140f24d91: imul rdx, r8
    rdx = v10887;

    // 0x140f24d98: sub rdi, rdx
    rdi = t226;

    // 0x140f24da5: add rax, rdi
    rax = t227;

    // 0x140f24dab: add r10, rdx
    r10 = t228;

    // 0x140f24dae: imul rax, qword ptr [rbp - 0x18]
    rax = v10919;

    // 0x140f24db3: add r10, rax
    r10 = t229;

    // 0x140f24dfa: imul rdx, r8
    rdx = v10999;

    // 0x140f24e1a: mov rax, rcx
    rax = v11031;

    // 0x140f24e1d: mov r9, rcx
    r9 = v11031;

    // 0x140f24e20: xor rax, rdi
    rax = v11035;

    // 0x140f24e27: mov rcx, rax
    rcx = v11048;

    // 0x140f24e2e: mov rdx, rax
    rdx = v11048;

    // 0x140f24e45: mov r11, r9
    r11 = v11039;

    // 0x140f24e48: xor r11, r8
    r11 = v11084;

    // 0x140f24e4f: mov rcx, r11
    rcx = v11095;

    // 0x140f24e56: mov rax, r11
    rax = v11095;

    // 0x140f24e78: mov r11, r9
    r11 = v11039;

    // 0x140f24e7b: xor r11, r8
    r11 = v11146;

    // 0x140f24e82: mov rcx, r11
    rcx = v11157;

    // 0x140f24e89: mov r14, r11
    r14 = v11157;

    // 0x140f24ec1: mov r11, r9
    r11 = v11039;

    // 0x140f24ecb: xor r11, r8
    r11 = v11223;

    // 0x140f24ed2: mov rcx, r11
    rcx = v11245;

    // 0x140f24ed9: mov r14, r11
    r14 = v11245;

    // 0x140f24f0e: mov r11, r9
    r11 = v11039;

    // 0x140f24f11: xor r11, rdx
    r11 = v11317;

    // 0x140f24f18: mov rcx, r11
    rcx = v11328;

    // 0x140f24f1f: mov r14, r11
    r14 = v11328;

    // 0x140f24f60: mov r14, r11
    r14 = v11396;

    // 0x140f24f63: xor r14, rax
    r14 = v11400;

    // 0x140f24f6a: mov rcx, r14
    rcx = v11411;

    // 0x140f24f71: mov rdx, r14
    rdx = v11411;

    // 0x140f24f93: mov r8, r11
    r8 = v11396;

    // 0x140f24f96: xor r8, rax
    r8 = v11469;

    // 0x140f24f9d: mov rcx, r8
    rcx = v11480;

    // 0x140f24fa4: mov r14, r8
    r14 = v11480;

    // 0x140f24fd6: mov r14, r11
    r14 = v11396;

    // 0x140f24fd9: xor r14, r8
    r14 = v11547;

    // 0x140f24fe0: mov rcx, r14
    rcx = v11558;

    // 0x140f24fe7: mov rax, r14
    rax = v11558;

    // 0x140f25005: mov r14, r11
    r14 = v11396;

    // 0x140f25008: xor r14, r8
    r14 = v11605;

    // 0x140f2500f: mov rcx, r14
    rcx = v11616;

    // 0x140f25016: mov r15, r14
    r15 = v11616;

    // 0x140f2504f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9352;

    // 0x140f25053: mov r9, qword ptr [rbp - 0x28]
    r9 = v9477;

    // 0x140f25068: sub rax, rbx
    rax = v11718;

    // 0x140f2506b: imul rax, rcx
    rax = v11720;

    // 0x140f25085: xor r11, r14
    r11 = v11755;

    // 0x140f2508c: mov rcx, r11
    rcx = v11764;

    // 0x140f25093: mov r15, r11
    r15 = v11764;

    // 0x140f250bc: add rax, rbx
    rax = v11728;

    // 0x140f250bf: mov rcx, r15
    rcx = v11817;

    // 0x140f250d9: mov r10, r9
    r10 = v11698;

    // 0x140f250ea: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10256;

    // 0x140f250ee: xor rdi, rdx
    rdi = t230;

    // 0x140f250f1: imul rdi, rdx
    rdi = t231;

    // 0x140f250f5: mov rcx, rdi
    rcx = v11898;

    // 0x140f250f8: shr rcx, 0x3c
    rcx = t232;

    // 0x140f250fc: mov rsi, rdi
    rsi = v11898;

    // 0x140f250ff: shr rsi, 0x20
    rsi = t233;

    // 0x140f25103: shr rsi, cl
    rsi = t234;

    // 0x140f25106: add r11, rax
    r11 = v11835;

    // 0x140f25109: xor rsi, rdi
    rsi = t235;

    // 0x140f2510c: imul rsi, rdx
    rsi = t236;

    // 0x140f25110: xor rsi, r12
    rsi = t237;

    // 0x140f2511a: mov rax, rsi
    rax = v11946;

    // 0x140f2511d: sub rax, r11
    rax = t238;

    // 0x140f2512a: add rdi, rax
    rdi = t239;

    // 0x140f25137: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9651;

    // 0x140f2513b: mov rdx, rsi
    rdx = v11986;

    // 0x140f2513e: xor rdx, rax
    rdx = v11984;

    // 0x140f25145: mov rcx, rdx
    rcx = v11997;

    // 0x140f2514c: mov r9, rdx
    r9 = v11997;

    // 0x140f25156: mov rcx, qword ptr [rbp - 8]
    rcx = v10541;

    // 0x140f2515a: and ecx, r10d
    rcx = t240;

    // 0x140f25161: imul rdi, rcx
    rdi = t241;

    // 0x140f25172: sub r10, rdi
    r10 = t242;

    // 0x140f25186: mov r14, rsi
    r14 = v11986;

    // 0x140f25189: xor r14, rax
    r14 = v12080;

    // 0x140f25190: mov rcx, r14
    rcx = v12091;

    // 0x140f25197: mov rdx, r14
    rdx = v12091;

    // 0x140f251c2: mov r15, rsi
    r15 = v11986;

    // 0x140f251c5: xor r15, r14
    r15 = v12147;

    // 0x140f251cc: mov rcx, r15
    rcx = v12158;

    // 0x140f251d3: mov r9, r15
    r9 = v12158;

    // 0x140f251f1: mov r15, rsi
    r15 = v11986;

    // 0x140f251f4: mov rbx, rsi
    rbx = v11986;

    // 0x140f251f7: xor r15, r14
    r15 = v12205;

    // 0x140f251fe: mov rcx, r15
    rcx = v12218;

    // 0x140f25205: mov r12, r15
    r12 = v12218;

    // 0x140f25236: mov r13, qword ptr [rbp - 0x38]
    r13 = v9352;

    // 0x140f2523d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9447;

    // 0x140f25247: imul r10, rax
    r10 = v12061;

    // 0x140f25262: mov r15, rbx
    r15 = v12209;

    // 0x140f25265: xor r15, r9
    r15 = v12332;

    // 0x140f2526c: mov rcx, r15
    rcx = v12343;

    // 0x140f25273: mov r12, r15
    r12 = v12343;

    // 0x140f2528a: sub r12, rdi
    r12 = t243;

    // 0x140f2528d: sub r12, r10
    r12 = t244;

    // 0x140f2529a: add rcx, r12
    rcx = t245;

    // 0x140f252a4: add r11, rdi
    r11 = t246;

    // 0x140f252a7: add r11, r10
    r11 = t247;

    // 0x140f252b4: add rdx, r11
    rdx = t248;

    // 0x140f252bb: add rdx, rcx
    rdx = v12450;

    // 0x140f252c2: or r14, rax
    r14 = v12303;

    // 0x140f252d3: mov r10, qword ptr [rbp - 0xe0]
    r10 = v9558;

    // 0x140f252da: mov rcx, r10
    rcx = v12507;

    // 0x140f252dd: and rcx, rdx
    rcx = t249;

    // 0x140f252e3: or rdx, rcx
    rdx = t250;

    // 0x140f252e6: mov rsi, r14
    rsi = v12481;

    // 0x140f252e9: mov rax, qword ptr [rbp - 0x20]
    rax = v11700;

    // 0x140f252f0: or rsi, qword ptr [rbp - 0x30]
    rsi = v12531;

    // 0x140f252f4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11863;

    // 0x140f252f8: or rsi, rdi
    rsi = v12538;

    // 0x140f252fb: mov r11, qword ptr [rbp - 8]
    r11 = v12029;

    // 0x140f252ff: or rsi, r11
    rsi = t251;

    // 0x140f25302: sub r10, rdx
    r10 = t252;

    // 0x140f25305: imul r10, rsi
    r10 = t253;

    // 0x140f2530d: add r10, rdx
    r10 = t254;

    // 0x140f25310: or rdi, rax
    rdi = v12529;

    // 0x140f25313: or r11, rdi
    r11 = t255;

    // 0x140f25316: mov rdx, r11
    rdx = v12601;

    // 0x140f25319: mov rax, qword ptr [rbp - 0x60]
    rax = v9560;

    // 0x140f2532f: add r9, qword ptr [rbp - 0xa8]
    r9 = v11039;

    // 0x140f25352: add rcx, rbx
    rcx = v12632;

    // 0x140f25359: add rcx, r9
    rcx = v12622;

    // 0x140f25366: mov rax, qword ptr [rbp - 0xf0]
    rax = v9573;

    // 0x140f25371: mov r9, r11
    r9 = v12601;

    // 0x140f25386: add rbx, rdx
    rbx = v12666;

    // 0x140f253a5: add rdx, r15
    rdx = v12692;

    // 0x140f253ac: add rdx, rbx
    rdx = v12682;

    // 0x140f253bb: mov r12, qword ptr [rbp - 0x110]
    r12 = v9337;

    // 0x140f253c2: mov rax, qword ptr [rbp - 0x100]
    rax = v9545;

    // 0x140f253c9: sub rax, r12
    rax = v12735;

    // 0x140f253cc: imul rax, rsi
    rax = t256;

    // 0x140f253d0: add rax, r12
    rax = v12745;

    // 0x140f253d3: mov r15, rax
    r15 = v12749;

    // 0x140f253d6: mov rsi, r12
    rsi = v12733;

    // 0x140f253f5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10503;

    // 0x140f253fc: or r8, qword ptr [rbp - 0xd0]
    r8 = t257;

    // 0x140f25403: or r8, qword ptr [rbp - 0xd8]
    r8 = t258;

    // 0x140f2540a: mov r12, qword ptr [rbp - 0xe8]
    r12 = v9219;

    // 0x140f25411: mov r8, qword ptr [rbp - 0x18]
    r8 = v12462;

    // 0x140f2542d: setne cl
    rcx = t259;

    // 0x140f25430: or al, cl
    rax = t259;

    // 0x140f25432: movzx ecx, al
    rcx = t260;

    // 0x140f25442: imul rdx, qword ptr [rbp - 0x70]
    rdx = t261;

    // 0x140f25447: or rcx, r14
    rcx = v12481;

    // 0x140f2544a: imul rdx, rcx
    rdx = v12899;

    // 0x140f2544e: add rdx, qword ptr [rbp - 0xb8]
    rdx = t262;

    // 0x140f25467: mov rax, qword ptr [rbp - 0x108]
    rax = v9638;

    // 0x140f25472: mov r8, r11
    r8 = v12601;

    // 0x140f25487: add r9, rdx
    r9 = v12937;

    // 0x140f254a6: add rbx, rdx
    rbx = v12963;

    // 0x140f254ad: add rbx, r9
    rbx = v12953;

    // 0x140f254c2: mov rax, qword ptr [rbp - 0x48]
    rax = v9651;

    // 0x140f254dc: add r8, rdx
    r8 = v13008;

    // 0x140f254fb: add r9, rdx
    r9 = v13032;

    // 0x140f25502: add r9, r8
    r9 = v13022;

    // 0x140f25517: mov r9, r13
    r9 = v12290;

    // 0x140f2552a: add r8, qword ptr [rbp - 0xf8]
    r8 = t263;

    // 0x140f25531: imul r8, rdi
    r8 = v13094;

    // 0x140f2553f: mov rax, qword ptr [rbp - 0x78]
    rax = v9664;

    // 0x140f25543: imul rdx, rax
    rdx = t264;

    // 0x140f25551: imul rdi, rax
    rdi = t265;

    // 0x140f25555: add rdx, r8
    rdx = t266;

    // 0x140f25558: sub rdi, r8
    rdi = t267;

    // 0x140f2555b: mov rax, qword ptr [rbp - 0x68]
    rax = v9970;

    // 0x140f2555f: sub rax, r8
    rax = t268;

    // 0x140f25562: mov r13, qword ptr [rbp - 8]
    r13 = v12029;

    // 0x140f25566: imul rdi, r13
    rdi = t269;

    // 0x140f2556a: add rdx, rdi
    rdx = t270;

    // 0x140f2556d: sub rax, rdi
    rax = t271;

    // 0x140f25570: imul rax, r14
    rax = v13160;

    // 0x140f25574: add rax, rdx
    rax = t272;

    // 0x140f25589: imul rdx, rcx
    rdx = v13191;

    // 0x140f255c1: mov rax, qword ptr [rbp - 0x120]
    rax = v9690;

    // 0x140f255c8: mov r8, rax
    r8 = v13233;

    // 0x140f255d9: add r9, r8
    r9 = v13241;

    // 0x140f255dc: add rdi, r8
    rdi = v13224;

    // 0x140f255df: mov r10, qword ptr [rbp - 0x20]
    r10 = v11700;

    // 0x140f255e3: imul r9, r10
    r9 = v13243;

    // 0x140f255fc: add r8, r9
    r8 = v13261;

    // 0x140f25622: add rdi, r8
    rdi = v13287;

    // 0x140f2562b: imul r9, r13
    r9 = t273;

    // 0x140f2562f: add rdi, r9
    rdi = t274;

    // 0x140f25632: sub rdx, r9
    rdx = t275;

    // 0x140f25635: imul rdx, r14
    rdx = v13354;

    // 0x140f25639: add rdx, rdi
    rdx = t276;

    // 0x140f25657: add rdx, qword ptr [rbp - 0x40]
    rdx = v10966;

    // 0x140f2566d: mov r9, qword ptr [rbp - 0x58]
    r9 = v10256;

    // 0x140f25671: mov r11, r9
    r11 = v13416;

    // 0x140f25674: xor r11, r8
    r11 = t277;

    // 0x140f25677: imul r11, r8
    r11 = t278;

    // 0x140f2567b: mov rcx, r11
    rcx = v13427;

    // 0x140f2567e: shr rcx, 0x3c
    rcx = t279;

    // 0x140f25682: mov rdx, r11
    rdx = v13427;

    // 0x140f25685: shr rdx, 0x20
    rdx = t280;

    // 0x140f25689: shr rdx, cl
    rdx = t281;

    // 0x140f2568c: xor r11d, edx
    r11 = t282;

    // 0x140f25699: imul rdx, r9
    rdx = t283;

    // 0x140f256a7: imul rdi, r9
    rdi = t284;

    // 0x140f256b5: xor r9, rbx
    r9 = t285;

    // 0x140f256b8: imul r9, rbx
    r9 = t286;

    // 0x140f256bc: mov rcx, r9
    rcx = v13485;

    // 0x140f256bf: shr rcx, 0x3c
    rcx = t287;

    // 0x140f256c3: mov r15, r9
    r15 = v13485;

    // 0x140f256c6: shr r15, 0x20
    r15 = t288;

    // 0x140f256ca: shr r15, cl
    r15 = t289;

    // 0x140f256cd: imul r8d, r11d
    r8 = t290;

    // 0x140f256d1: xor r9d, r15d
    r9 = t291;

    // 0x140f256d4: imul ebx, r9d
    rbx = t292;

    // 0x140f256d8: xor ebx, r8d
    rbx = t293;

    // 0x140f256db: sub rdx, rsi
    rdx = v13466;

    // 0x140f256de: mov r11, r10
    r11 = v13259;

    // 0x140f256e1: imul rdx, r10
    rdx = v13540;

    // 0x140f256ef: mov r10, qword ptr [rbp - 0x30]
    r10 = v11440;

    // 0x140f25701: add rcx, r8
    rcx = v13562;

    // 0x140f25704: imul rcx, r11
    rcx = v13564;

    // 0x140f25708: mov rax, qword ptr [rbp - 0x130]
    rax = v9716;

    // 0x140f25740: xor bl, 0x88
    rbx = t294;

    // 0x140f25743: add bl, 0xe1
    rbx = t295;

    // 0x140f25746: movzx ebx, bl
    rbx = t296;

    // 0x140f25749: or rbx, r15
    rbx = v13631;

    // 0x140f25756: imul r15, rbx
    r15 = t297;

    // 0x140f2575a: add r11, rax
    r11 = v13576;

    // 0x140f2576b: add rbx, r9
    rbx = v13584;

    // 0x140f2576e: mov r13, qword ptr [rbp - 0x10]
    r13 = v11863;

    // 0x140f25776: add r11, rbx
    r11 = v13670;

    // 0x140f25779: sub r9, rbx
    r9 = v13584;

    // 0x140f2577c: mov rbx, r9
    rbx = v13682;

    // 0x140f2577f: sub rbx, rax
    rbx = v13690;

    // 0x140f25782: add rbx, r15
    rbx = v13642;

    // 0x140f25785: mov rax, qword ptr [rbp - 8]
    rax = v12029;

    // 0x140f25789: imul rbx, rax
    rbx = t298;

    // 0x140f2578d: add r11, rbx
    r11 = v13710;

    // 0x140f25790: sub r9, rbx
    r9 = t299;

    // 0x140f25793: imul r9, r14
    r9 = v13722;

    // 0x140f25797: add r9, r11
    r9 = t300;

    // 0x140f257a2: sub rdi, rsi
    rdi = v13472;

    // 0x140f257a5: sub rdi, rdx
    rdi = t301;

    // 0x140f257ac: add rdi, rdx
    rdi = v13550;

    // 0x140f257af: lea rdx, [rdi + rsi]
    rdx = v13773;

    // 0x140f257c1: sub rsi, rdi
    rsi = t302;

    // 0x140f257c4: imul rsi, rax
    rsi = t303;

    // 0x140f257c8: mov r11, rax
    r11 = v13708;

    // 0x140f257cb: add rdx, rsi
    rdx = t304;

    // 0x140f257ce: add rsi, rdi
    rsi = t305;

    // 0x140f257d1: neg rsi
    rsi = t306;

    // 0x140f257d4: imul rsi, r14
    rsi = v13819;

    // 0x140f257d8: add rsi, rdx
    rsi = t307;

    // 0x140f257e3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v9586;

    // 0x140f257ea: mov rdi, qword ptr [rbp - 0x128]
    rdi = v9768;

    // 0x140f257f1: sub rdi, rdx
    rdi = v13852;

    // 0x140f257f4: imul rdi, qword ptr [rbp - 0x28]
    rdi = t308;

    // 0x140f257f9: add rdi, rdx
    rdi = v13862;

    // 0x140f25819: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11946;

    // 0x140f25820: sub rsi, rax
    rsi = v13899;

    // 0x140f2582d: add rdx, rsi
    rdx = t309;

    // 0x140f25830: add rax, qword ptr [rbp - 0x90]
    rax = v9324;

    // 0x140f25844: imul rdx, r11
    rdx = t310;

    // 0x140f25848: add rsi, rdx
    rsi = t311;

    // 0x140f25875: sub r8, rdx
    r8 = v13966;

    // 0x140f25885: imul rsi, r11
    rsi = t312;

    // 0x140f25889: sub r8, rsi
    r8 = t313;

    // 0x140f25896: add rdi, r8
    rdi = t314;

    // 0x140f25899: imul rdi, r14
    rdi = v14020;

    // 0x140f2589d: add rax, qword ptr [rbp - 0x88]
    rax = v9612;

    // 0x140f258a7: add rax, rdx
    rax = v14040;

    // 0x140f258aa: add rax, rsi
    rax = t315;

    // 0x140f258ad: add rax, rdi
    rax = t316;

    // 0x140f258ba: add rcx, rax
    rcx = t317;

    // 0x140f258bd: add rcx, qword ptr [rbp - 0x18]
    rcx = t318;

    // 0x140f258c8: pop rbp
    rbp = v8403;

    // 0x140486d2f: mov rsp, r12
    rsp = v12818;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12757;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12586;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12654;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12714;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12914;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12985;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13054;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13172;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13207;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13366;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13395;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13734;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13831;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13866;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140486d3f: ret
    rsp = 0x7fff001ff100;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t368;
    *(uint8_t*)0x7fff001fef46 = t369;
    *(uint8_t*)0x7fff001fef45 = t370;
    *(uint8_t*)0x7fff001fef44 = t371;
    *(uint8_t*)0x7fff001fef43 = t372;
    *(uint8_t*)0x7fff001fef42 = t373;
    *(uint8_t*)0x7fff001fef41 = t374;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140417981: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c7fc75: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c7fc86: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420e05ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420e0626: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb7172edc54d16f31;

    // 0x1420e0639: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb7172edc54d16f32;

    // 0x1420e0642: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x1420e064d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2855;

    // 0x1420e0685: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2923;

    // 0x1420e0695: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8ff1e3581456c65f;

    // 0x1420e069b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2959;

    // 0x1420e06ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6d4a96b35dacfafc;

    // 0x1420e06b1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2989;

    // 0x1420e0723: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t403;
    *(uint8_t*)0x7fff001fedfe = t404;
    *(uint8_t*)0x7fff001fedfd = t405;
    *(uint8_t*)0x7fff001fedfc = t406;
    *(uint8_t*)0x7fff001fedfb = t407;
    *(uint8_t*)0x7fff001fedfa = t408;
    *(uint8_t*)0x7fff001fedf9 = t409;
    *(uint64_t*)0x7fff001fedf8 = v3122;

    // 0x1420e0735: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t410;
    *(uint8_t*)0x7fff001fed2e = t411;
    *(uint8_t*)0x7fff001fed2d = t412;
    *(uint8_t*)0x7fff001fed2c = t413;
    *(uint8_t*)0x7fff001fed2b = t414;
    *(uint8_t*)0x7fff001fed2a = t415;
    *(uint8_t*)0x7fff001fed29 = t416;
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x1420e0761: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
    *(uint64_t*)0x7fff001fee20 = v3091;

    // 0x1420e0775: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t424;
    *(uint8_t*)0x7fff001fedb6 = t425;
    *(uint8_t*)0x7fff001fedb5 = t426;
    *(uint8_t*)0x7fff001fedb4 = t427;
    *(uint8_t*)0x7fff001fedb3 = t428;
    *(uint8_t*)0x7fff001fedb2 = t429;
    *(uint8_t*)0x7fff001fedb1 = t430;
    *(uint64_t*)0x7fff001fedb0 = v3231;

    // 0x1420e07ba: cmp r10, rax
    *(bytes<0>*)<sym> = t431;

    // 0x1420e07c0: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3333;

    // 0x1420e07da: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1420e084c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t432;
    *(uint8_t*)0x7fff001fedf6 = t433;
    *(uint8_t*)0x7fff001fedf5 = t434;
    *(uint8_t*)0x7fff001fedf4 = t435;
    *(uint8_t*)0x7fff001fedf3 = t436;
    *(uint8_t*)0x7fff001fedf2 = t437;
    *(uint8_t*)0x7fff001fedf1 = t438;
    *(uint64_t*)0x7fff001fedf0 = v3348;

    // 0x1420e0872: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t439;
    *(uint8_t*)0x7fff001fedce = t440;
    *(uint8_t*)0x7fff001fedcd = t441;
    *(uint8_t*)0x7fff001fedcc = t442;
    *(uint8_t*)0x7fff001fedcb = t443;
    *(uint8_t*)0x7fff001fedca = t444;
    *(uint8_t*)0x7fff001fedc9 = t445;
    *(uint64_t*)0x7fff001fedc8 = v3459;

    // 0x1420e08df: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3688;

    // 0x1420e08e9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3706;

    // 0x1420e08f3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3719;

    // 0x1420e0927: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t446;
    *(uint8_t*)0x7fff001fec9e = t447;
    *(uint8_t*)0x7fff001fec9d = t448;
    *(uint8_t*)0x7fff001fec9c = t449;
    *(uint8_t*)0x7fff001fec9b = t450;
    *(uint8_t*)0x7fff001fec9a = t451;
    *(uint8_t*)0x7fff001fec99 = t452;
    *(uint64_t*)0x7fff001fec98 = v3762;

    // 0x1420e0931: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3777;

    // 0x1420e0939: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t453;
    *(uint8_t*)0x7fff001fed7e = t454;
    *(uint8_t*)0x7fff001fed7d = t455;
    *(uint8_t*)0x7fff001fed7c = t456;
    *(uint8_t*)0x7fff001fed7b = t457;
    *(uint8_t*)0x7fff001fed7a = t458;
    *(uint8_t*)0x7fff001fed79 = t459;
    *(uint64_t*)0x7fff001fed78 = v3790;

    // 0x1420e0944: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3803;

    // 0x1420e094f: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t460;
    *(uint8_t*)0x7fff001fecb6 = t461;
    *(uint8_t*)0x7fff001fecb5 = t462;
    *(uint8_t*)0x7fff001fecb4 = t463;
    *(uint8_t*)0x7fff001fecb3 = t464;
    *(uint8_t*)0x7fff001fecb2 = t465;
    *(uint8_t*)0x7fff001fecb1 = t466;
    *(uint64_t*)0x7fff001fecb0 = v3816;

    // 0x1420e095d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t467;
    *(uint8_t*)0x7fff001fecae = t468;
    *(uint8_t*)0x7fff001fecad = t469;
    *(uint8_t*)0x7fff001fecac = t470;
    *(uint8_t*)0x7fff001fecab = t471;
    *(uint8_t*)0x7fff001fecaa = t472;
    *(uint8_t*)0x7fff001feca9 = t473;
    *(uint64_t*)0x7fff001feca8 = v3829;

    // 0x1420e0972: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t474;
    *(uint8_t*)0x7fff001feda6 = t475;
    *(uint8_t*)0x7fff001feda5 = t476;
    *(uint8_t*)0x7fff001feda4 = t477;
    *(uint8_t*)0x7fff001feda3 = t478;
    *(uint8_t*)0x7fff001feda2 = t479;
    *(uint8_t*)0x7fff001feda1 = t480;
    *(uint64_t*)0x7fff001feda0 = v3844;

    // 0x1420e0980: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3857;

    // 0x1420e098b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t481;
    *(uint8_t*)0x7fff001feca6 = t482;
    *(uint8_t*)0x7fff001feca5 = t483;
    *(uint8_t*)0x7fff001feca4 = t484;
    *(uint8_t*)0x7fff001feca3 = t485;
    *(uint8_t*)0x7fff001feca2 = t486;
    *(uint8_t*)0x7fff001feca1 = t487;
    *(uint64_t*)0x7fff001feca0 = v3870;

    // 0x1420e0999: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t488;
    *(uint8_t*)0x7fff001fed9e = t489;
    *(uint8_t*)0x7fff001fed9d = t490;
    *(uint8_t*)0x7fff001fed9c = t491;
    *(uint8_t*)0x7fff001fed9b = t492;
    *(uint8_t*)0x7fff001fed9a = t493;
    *(uint8_t*)0x7fff001fed99 = t494;
    *(uint64_t*)0x7fff001fed98 = v3883;

    // 0x1420e09a7: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t495;
    *(uint8_t*)0x7fff001fecd6 = t496;
    *(uint8_t*)0x7fff001fecd5 = t497;
    *(uint8_t*)0x7fff001fecd4 = t498;
    *(uint8_t*)0x7fff001fecd3 = t499;
    *(uint8_t*)0x7fff001fecd2 = t500;
    *(uint8_t*)0x7fff001fecd1 = t501;
    *(uint64_t*)0x7fff001fecd0 = v3896;

    // 0x1420e09b5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t502;
    *(uint8_t*)0x7fff001fed76 = t503;
    *(uint8_t*)0x7fff001fed75 = t504;
    *(uint8_t*)0x7fff001fed74 = t505;
    *(uint8_t*)0x7fff001fed73 = t506;
    *(uint8_t*)0x7fff001fed72 = t507;
    *(uint8_t*)0x7fff001fed71 = t508;
    *(uint64_t*)0x7fff001fed70 = v3909;

    // 0x1420e09ca: mov qword ptr [rax + rbx], rcx
    *(uint64_t*)0x7fff001ff0b0 = v3924;

    // 0x1420e0a0e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3992;

    // 0x1420e0a4d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4056;

    // 0x1420e0a8c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4120;

    // 0x1420e0acb: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4184;

    // 0x1420e0b0a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4248;

    // 0x1420e0b49: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4312;

    // 0x1420e0bae: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x8ff1e3581456c660;

    // 0x1420e0bc3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4434;

    // 0x1420e0bda: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4456;

    // 0x1420e0bf2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t509;
    *(uint8_t*)0x7fff001fee0e = t510;
    *(uint8_t*)0x7fff001fee0d = t511;
    *(uint8_t*)0x7fff001fee0c = t512;
    *(uint8_t*)0x7fff001fee0b = t513;
    *(uint8_t*)0x7fff001fee0a = t514;
    *(uint8_t*)0x7fff001fee09 = t515;
    *(uint64_t*)0x7fff001fee08 = v4493;

    // 0x1420e0c6f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4632;

    // 0x1420e0cc4: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fede8 = v4705;

    // 0x1420e0cce: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2792;

    // 0x1420e0d06: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4782;

    // 0x1420e0d7c: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4858;

    // 0x1420e0d83: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x2e;
    *(uint8_t*)0x7fff001fece6 = 0x32;
    *(uint8_t*)0x7fff001fece5 = 0x74;
    *(uint8_t*)0x7fff001fece4 = 0x86;
    *(uint8_t*)0x7fff001fece3 = 0x4e;
    *(uint8_t*)0x7fff001fece2 = 0x68;
    *(uint8_t*)0x7fff001fece1 = 0x5d;
    *(uint64_t*)0x7fff001fece0 = v4900;

    // 0x1420e0d8a: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fede8 = v4921;

    // 0x1420e0df3: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v5048;

    // 0x1420e0e22: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v5123;

    // 0x1420e0e30: mov qword ptr [rax + rdx], r11
    *(uint64_t*)0x7fff001fede8 = v5146;

    // 0x1420e0e78: mov dword ptr [rsi + rax], ecx
    *(uint32_t*)0x7fff001fede8 = 0x2f98ad76;

    // 0x1420e0f17: mov qword ptr [rax + rcx], rdi
    *(uint64_t*)0x7fff001fede8 = v5400;

    // 0x1420e1049: cmp r9, rax
    *(bytes<0>*)<sym> = 0x824ee04d50bd102d;

    // 0x1420e1153: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6046;

    // 0x1420e1161: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5777;

    // 0x1420e11a7: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6155;

    // 0x1420e11e5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6248;

    // 0x1420e1234: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6327;

    // 0x1420e1246: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t516;
    *(uint8_t*)0x7fff001fee26 = t517;
    *(uint8_t*)0x7fff001fee25 = t518;
    *(uint8_t*)0x7fff001fee24 = t519;
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
    *(uint64_t*)0x7fff001fee20 = v6356;

    // 0x1420e12b0: add qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t523;
    *(uint8_t*)0x7fff001fee26 = t524;
    *(uint8_t*)0x7fff001fee25 = t525;
    *(uint8_t*)0x7fff001fee24 = t526;
    *(uint8_t*)0x7fff001fee23 = t527;
    *(uint8_t*)0x7fff001fee22 = t528;
    *(uint8_t*)0x7fff001fee21 = t529;
    *(uint64_t*)0x7fff001fee20 = t118;

    // 0x1420e12c1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x4b;
    *(uint8_t*)0x7fff001fedce = 0x70;
    *(uint8_t*)0x7fff001fedcd = 0x68;
    *(uint8_t*)0x7fff001fedcc = 0x9;
    *(uint8_t*)0x7fff001fedcb = 0x84;
    *(uint8_t*)0x7fff001fedca = 0x79;
    *(uint8_t*)0x7fff001fedc9 = 0x24;
    *(uint64_t*)0x7fff001fedc8 = v6513;

    // 0x1420e12c5: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3842;

    // 0x1420e12dc: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x40;
    *(uint8_t*)0x7fff001fedb1 = 0xbd;
    *(uint64_t*)0x7fff001fedb0 = v6552;

    // 0x1420e12f0: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x3b;
    *(uint8_t*)0x7fff001fecf9 = 0x7a;
    *(uint64_t*)0x7fff001fecf8 = v6581;

    // 0x1420e12fa: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t530;
    *(uint8_t*)0x7fff001fedd6 = t531;
    *(uint8_t*)0x7fff001fedd5 = t532;
    *(uint8_t*)0x7fff001fedd4 = t533;
    *(uint8_t*)0x7fff001fedd3 = t534;
    *(uint8_t*)0x7fff001fedd2 = t535;
    *(uint8_t*)0x7fff001fedd1 = t536;
    *(uint64_t*)0x7fff001fedd0 = v6600;

    // 0x1420e133a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6687;

    // 0x1420e138c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x65;
    *(uint8_t*)0x7fff001fed0e = 0x96;
    *(uint8_t*)0x7fff001fed0d = 0x62;
    *(uint8_t*)0x7fff001fed0c = 0x55;
    *(uint8_t*)0x7fff001fed0b = 0xf2;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0x41;
    *(uint64_t*)0x7fff001fed08 = v6753;

    // 0x1420e13e7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t537;
    *(uint8_t*)0x7fff001fed1e = t538;
    *(uint8_t*)0x7fff001fed1d = t539;
    *(uint8_t*)0x7fff001fed1c = t540;
    *(uint8_t*)0x7fff001fed1b = t541;
    *(uint8_t*)0x7fff001fed1a = t542;
    *(uint8_t*)0x7fff001fed19 = t543;
    *(uint64_t*)0x7fff001fed18 = v6860;

    // 0x1420e13f1: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t544;
    *(uint8_t*)0x7fff001fedf6 = t545;
    *(uint8_t*)0x7fff001fedf5 = t546;
    *(uint8_t*)0x7fff001fedf4 = t547;
    *(uint8_t*)0x7fff001fedf3 = t548;
    *(uint8_t*)0x7fff001fedf2 = t549;
    *(uint8_t*)0x7fff001fedf1 = t550;
    *(uint64_t*)0x7fff001fedf0 = v6879;

    // 0x1420e140c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x6c;
    *(uint8_t*)0x7fff001fed26 = 0xee;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0x4d;
    *(uint8_t*)0x7fff001fed23 = 0x7b;
    *(uint8_t*)0x7fff001fed22 = 0xab;
    *(uint8_t*)0x7fff001fed21 = 0xa1;
    *(uint64_t*)0x7fff001fed20 = v6917;

    // 0x1420e142a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t551;
    *(uint8_t*)0x7fff001fed7e = t552;
    *(uint8_t*)0x7fff001fed7d = t553;
    *(uint8_t*)0x7fff001fed7c = t554;
    *(uint8_t*)0x7fff001fed7b = t555;
    *(uint8_t*)0x7fff001fed7a = t556;
    *(uint8_t*)0x7fff001fed79 = t557;
    *(uint64_t*)0x7fff001fed78 = v6948;

    // 0x1420e1448: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x86;
    *(uint8_t*)0x7fff001fed16 = 0x2a;
    *(uint8_t*)0x7fff001fed15 = 0xc5;
    *(uint8_t*)0x7fff001fed14 = 0xac;
    *(uint8_t*)0x7fff001fed13 = 0x4a;
    *(uint8_t*)0x7fff001fed12 = 0x53;
    *(uint8_t*)0x7fff001fed11 = 0x7b;
    *(uint64_t*)0x7fff001fed10 = v6735;

    // 0x1420e1466: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t558;
    *(uint8_t*)0x7fff001fedc6 = t559;
    *(uint8_t*)0x7fff001fedc5 = t560;
    *(uint8_t*)0x7fff001fedc4 = t561;
    *(uint8_t*)0x7fff001fedc3 = t562;
    *(uint8_t*)0x7fff001fedc2 = t563;
    *(uint8_t*)0x7fff001fedc1 = t564;
    *(uint64_t*)0x7fff001fedc0 = v7030;

    // 0x1420e14b1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7116;

    // 0x1420e14c2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t565;
    *(uint8_t*)0x7fff001fed76 = t566;
    *(uint8_t*)0x7fff001fed75 = t567;
    *(uint8_t*)0x7fff001fed74 = t568;
    *(uint8_t*)0x7fff001fed73 = t569;
    *(uint8_t*)0x7fff001fed72 = t570;
    *(uint8_t*)0x7fff001fed71 = t571;
    *(uint64_t*)0x7fff001fed70 = v7147;

    // 0x1420e14f1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t572;
    *(uint8_t*)0x7fff001fee1e = t573;
    *(uint8_t*)0x7fff001fee1d = t574;
    *(uint8_t*)0x7fff001fee1c = t575;
    *(uint8_t*)0x7fff001fee1b = t576;
    *(uint8_t*)0x7fff001fee1a = t577;
    *(uint8_t*)0x7fff001fee19 = t578;
    *(uint64_t*)0x7fff001fee18 = v7200;

    // 0x1420e150d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t579;
    *(uint8_t*)0x7fff001fee16 = t580;
    *(uint8_t*)0x7fff001fee15 = t581;
    *(uint8_t*)0x7fff001fee14 = t582;
    *(uint8_t*)0x7fff001fee13 = t583;
    *(uint8_t*)0x7fff001fee12 = t584;
    *(uint8_t*)0x7fff001fee11 = t585;
    *(uint64_t*)0x7fff001fee10 = v7231;

    // 0x1420e1520: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7260;

    // 0x1420e1532: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7277;

    // 0x1420e1544: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v7294;

    // 0x1420e156a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7335;

    // 0x1420e1580: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7364;

    // 0x1420e15bf: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7425;

    // 0x1420e15d8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7452;

    // 0x1420e15e2: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7467;

    // 0x1420e15f1: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7487;

    // 0x1420e15f8: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7502;

    // 0x1420e160d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7531;

    // 0x1420e1634: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7571;

    // 0x1420e1638: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t586;
    *(uint8_t*)0x7fff001fee4e = t587;
    *(uint8_t*)0x7fff001fee4d = t588;
    *(uint8_t*)0x7fff001fee4c = t589;
    *(uint8_t*)0x7fff001fee4b = t590;
    *(uint8_t*)0x7fff001fee4a = t591;
    *(uint8_t*)0x7fff001fee49 = t592;
    *(uint64_t*)0x7fff001fee48 = v7567;

    // 0x1420e1668: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t593;
    *(uint8_t*)0x7fff001fee76 = t594;
    *(uint8_t*)0x7fff001fee75 = t595;
    *(uint8_t*)0x7fff001fee74 = t596;
    *(uint8_t*)0x7fff001fee73 = t597;
    *(uint8_t*)0x7fff001fee72 = t598;
    *(uint8_t*)0x7fff001fee71 = t599;
    *(uint64_t*)0x7fff001fee70 = v7643;

    // 0x1420e1685: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v7678;

    // 0x1420e16a2: mov qword ptr [r12 + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v7713;

    // 0x1420e16bf: mov qword ptr [r12 + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v7748;

    // 0x1420e16f6: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t600;
    *(uint8_t*)0x7fff001fef2e = t601;
    *(uint8_t*)0x7fff001fef2d = t602;
    *(uint8_t*)0x7fff001fef2c = t603;
    *(uint8_t*)0x7fff001fef2b = t604;
    *(uint8_t*)0x7fff001fef2a = t605;
    *(uint8_t*)0x7fff001fef29 = t606;
    *(uint64_t*)0x7fff001fef28 = v7819;

    // 0x1420e1723: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v7880;

    // 0x1420e1743: mov qword ptr [r12 + 0xf8], rdi
    *(uint64_t*)0x7fff001fef38 = v7915;

    // 0x1420e1752: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t607;
    *(uint8_t*)0x7fff001fef46 = t608;
    *(uint8_t*)0x7fff001fef45 = t609;
    *(uint8_t*)0x7fff001fef44 = t610;
    *(uint8_t*)0x7fff001fef43 = t611;
    *(uint8_t*)0x7fff001fef42 = t612;
    *(uint8_t*)0x7fff001fef41 = t613;
    *(uint64_t*)0x7fff001fef40 = v7934;

    // 0x1420e177b: mov qword ptr [r12 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v7987;

    // 0x1420e17af: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v8049;

    // 0x1420e17cf: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v8084;

    // 0x1420e17f5: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t614;
    *(uint8_t*)0x7fff001fefb6 = t615;
    *(uint8_t*)0x7fff001fefb5 = t616;
    *(uint8_t*)0x7fff001fefb4 = t617;
    *(uint8_t*)0x7fff001fefb3 = t618;
    *(uint8_t*)0x7fff001fefb2 = t619;
    *(uint8_t*)0x7fff001fefb1 = t620;
    *(uint64_t*)0x7fff001fefb0 = v8143;

    // 0x1420e182f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8208;

    // 0x1420e1879: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8277;

    // 0x1420e1889: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8298;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8407;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t621;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v2644;
    *(uint8_t*)0x7fff001ff0b6 = v2645;
    *(uint8_t*)0x7fff001ff0b5 = v2646;
    *(uint8_t*)0x7fff001ff0b4 = v2647;
    *(uint8_t*)0x7fff001ff0b3 = v2648;
    *(uint8_t*)0x7fff001ff0b2 = v2649;
    *(uint8_t*)0x7fff001ff0b1 = v2650;
    *(uint8_t*)0x7fff001ff0af = v8152;
    *(uint8_t*)0x7fff001ff0ae = v8153;
    *(uint8_t*)0x7fff001ff0ad = v8154;
    *(uint8_t*)0x7fff001ff0ac = v8155;
    *(uint8_t*)0x7fff001ff0ab = v8156;
    *(uint8_t*)0x7fff001ff0aa = v8157;
    *(uint8_t*)0x7fff001ff0a9 = v8158;
    *(uint128_t*)0x7fff001ff0a8 = v8493;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t622;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2494;
    *(uint8_t*)0x7fff001ff046 = v2495;
    *(uint8_t*)0x7fff001ff045 = v2496;
    *(uint8_t*)0x7fff001ff044 = v2497;
    *(uint8_t*)0x7fff001ff043 = v2498;
    *(uint8_t*)0x7fff001ff042 = v2499;
    *(uint8_t*)0x7fff001ff041 = v2500;
    *(uint8_t*)0x7fff001ff03f = v7937;
    *(uint8_t*)0x7fff001ff03e = v7938;
    *(uint8_t*)0x7fff001ff03d = v7939;
    *(uint8_t*)0x7fff001ff03c = v7940;
    *(uint8_t*)0x7fff001ff03b = v7941;
    *(uint8_t*)0x7fff001ff03a = v7942;
    *(uint8_t*)0x7fff001ff039 = v7943;
    *(uint128_t*)0x7fff001ff038 = v8704;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t623;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v7828;
    *(uint8_t*)0x7fff001ff026 = v7829;
    *(uint8_t*)0x7fff001ff025 = v7830;
    *(uint8_t*)0x7fff001ff024 = v7831;
    *(uint8_t*)0x7fff001ff023 = v7832;
    *(uint8_t*)0x7fff001ff022 = v7833;
    *(uint8_t*)0x7fff001ff021 = v7834;
    *(uint8_t*)0x7fff001ff01f = v2431;
    *(uint8_t*)0x7fff001ff01e = v2432;
    *(uint8_t*)0x7fff001ff01d = v2433;
    *(uint8_t*)0x7fff001ff01c = v2434;
    *(uint8_t*)0x7fff001ff01b = v2435;
    *(uint8_t*)0x7fff001ff01a = v2436;
    *(uint8_t*)0x7fff001ff019 = v2437;
    *(uint128_t*)0x7fff001ff018 = v8765;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint128_t*)0x7fff001feff8 = 0x140003dc3;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x2;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t624;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2143;
    *(uint8_t*)0x7fff001fef76 = v2144;
    *(uint8_t*)0x7fff001fef75 = v2145;
    *(uint8_t*)0x7fff001fef74 = v2146;
    *(uint8_t*)0x7fff001fef73 = v2147;
    *(uint8_t*)0x7fff001fef72 = v2148;
    *(uint8_t*)0x7fff001fef71 = v2149;
    *(uint8_t*)0x7fff001fef6f = v7652;
    *(uint8_t*)0x7fff001fef6e = v7653;
    *(uint8_t*)0x7fff001fef6d = v7654;
    *(uint8_t*)0x7fff001fef6c = v7655;
    *(uint8_t*)0x7fff001fef6b = v7656;
    *(uint8_t*)0x7fff001fef6a = v7657;
    *(uint8_t*)0x7fff001fef69 = v7658;
    *(uint128_t*)0x7fff001fef68 = v9096;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t625;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v7585;
    *(uint8_t*)0x7fff001fef46 = v7586;
    *(uint8_t*)0x7fff001fef45 = v7587;
    *(uint8_t*)0x7fff001fef44 = v7588;
    *(uint8_t*)0x7fff001fef43 = v7589;
    *(uint8_t*)0x7fff001fef42 = v7590;
    *(uint8_t*)0x7fff001fef41 = v7591;
    *(uint8_t*)0x7fff001fef3f = v7574;
    *(uint8_t*)0x7fff001fef3e = v7575;
    *(uint8_t*)0x7fff001fef3d = v7576;
    *(uint8_t*)0x7fff001fef3c = v7577;
    *(uint8_t*)0x7fff001fef3b = v7578;
    *(uint8_t*)0x7fff001fef3a = v7579;
    *(uint8_t*)0x7fff001fef39 = v7580;
    *(uint128_t*)0x7fff001fef38 = v9187;

    // 0x14157e711: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef38 = v9242;

    // 0x14157e722: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0df = 0xae;
    *(uint8_t*)0x7fff001ff0de = 0x61;
    *(uint8_t*)0x7fff001ff0dd = 0x2;
    *(uint8_t*)0x7fff001ff0dc = 0xa5;
    *(uint8_t*)0x7fff001ff0db = 0xd2;
    *(uint8_t*)0x7fff001ff0da = 0x37;
    *(uint8_t*)0x7fff001ff0d9 = 0x2d;
    *(uint64_t*)0x7fff001ff0d8 = v9263;

    // 0x140f2486f: push rbp
    *(uint8_t*)0x7fff001fef27 = t626;
    *(uint8_t*)0x7fff001fef26 = t627;
    *(uint8_t*)0x7fff001fef25 = t628;
    *(uint8_t*)0x7fff001fef24 = t629;
    *(uint8_t*)0x7fff001fef23 = t630;
    *(uint8_t*)0x7fff001fef22 = t631;
    *(uint8_t*)0x7fff001fef21 = t632;
    *(uint64_t*)0x7fff001fef20 = v8403;

    // 0x140f2487e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fee97 = 0x46;
    *(uint8_t*)0x7fff001fee96 = 0xd2;
    *(uint8_t*)0x7fff001fee95 = 0x30;
    *(uint8_t*)0x7fff001fee94 = 0x4d;
    *(uint8_t*)0x7fff001fee93 = 0xfc;
    *(uint8_t*)0x7fff001fee92 = 0x90;
    *(uint8_t*)0x7fff001fee91 = 0x91;
    *(uint64_t*)0x7fff001fee90 = v9324;

    // 0x140f2488d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9337;

    // 0x140f248d2: cmp rcx, rax
    *(bytes<0>*)<sym> = v9375;

    // 0x140f248eb: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001feeef = 0xae;
    *(uint8_t*)0x7fff001feeee = 0x61;
    *(uint8_t*)0x7fff001feeed = 0x2;
    *(uint8_t*)0x7fff001feeec = 0xa5;
    *(uint8_t*)0x7fff001feeeb = 0xd2;
    *(uint8_t*)0x7fff001feeea = 0x37;
    *(uint8_t*)0x7fff001feee9 = 0x2d;
    *(uint64_t*)0x7fff001feee8 = v9352;

    // 0x140f248ef: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf7c93cf21a7fd28;

    // 0x140f248f5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fef08 = v9447;

    // 0x140f24905: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x420bae390a1e0432;

    // 0x140f2490c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001feef8 = v9477;

    // 0x140f2491a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x420bae390a1e0431;

    // 0x140f24925: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint32_t*)0x7fff001feed4 = 0x0;

    // 0x140f2492d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001feef0 = v9518;

    // 0x140f24944: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fee27 = t633;
    *(uint8_t*)0x7fff001fee26 = t634;
    *(uint8_t*)0x7fff001fee25 = t635;
    *(uint8_t*)0x7fff001fee24 = t636;
    *(uint8_t*)0x7fff001fee23 = t637;
    *(uint8_t*)0x7fff001fee22 = t638;
    *(uint8_t*)0x7fff001fee21 = t639;
    *(uint64_t*)0x7fff001fee20 = v9545;

    // 0x140f24955: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9560;

    // 0x140f2495e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v9573;

    // 0x140f2496d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9586;

    // 0x140f2497c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fef10 = v9599;

    // 0x140f24988: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x3d;
    *(uint64_t*)0x7fff001fee98 = v9612;

    // 0x140f24997: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001feeb7 = t640;
    *(uint8_t*)0x7fff001feeb6 = t641;
    *(uint8_t*)0x7fff001feeb5 = t642;
    *(uint8_t*)0x7fff001feeb4 = t643;
    *(uint8_t*)0x7fff001feeb3 = t644;
    *(uint8_t*)0x7fff001feeb2 = t645;
    *(uint8_t*)0x7fff001feeb1 = t646;
    *(uint64_t*)0x7fff001feeb0 = v9625;

    // 0x140f249a3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9638;

    // 0x140f249b2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v9651;

    // 0x140f249be: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001feeaf = t647;
    *(uint8_t*)0x7fff001feeae = t648;
    *(uint8_t*)0x7fff001feead = t649;
    *(uint8_t*)0x7fff001feeac = t650;
    *(uint8_t*)0x7fff001feeab = t651;
    *(uint8_t*)0x7fff001feeaa = t652;
    *(uint8_t*)0x7fff001feea9 = t653;
    *(uint64_t*)0x7fff001feea8 = v9664;

    // 0x140f249ca: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9677;

    // 0x140f249d9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9690;

    // 0x140f249e8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v9703;

    // 0x140f249f4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9716;

    // 0x140f24a0b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001feeb8 = v9731;

    // 0x140f24a41: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fef1f = t654;
    *(uint8_t*)0x7fff001fef1e = t655;
    *(uint8_t*)0x7fff001fef1d = t656;
    *(uint8_t*)0x7fff001fef1c = t657;
    *(uint8_t*)0x7fff001fef1b = t658;
    *(uint8_t*)0x7fff001fef1a = t659;
    *(uint8_t*)0x7fff001fef19 = t660;
    *(uint64_t*)0x7fff001fef18 = v9802;

    // 0x140f24a48: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fedff = t661;
    *(uint8_t*)0x7fff001fedfe = t662;
    *(uint8_t*)0x7fff001fedfd = t663;
    *(uint8_t*)0x7fff001fedfc = t664;
    *(uint8_t*)0x7fff001fedfb = t665;
    *(uint8_t*)0x7fff001fedfa = t666;
    *(uint8_t*)0x7fff001fedf9 = t667;
    *(uint64_t*)0x7fff001fedf8 = v9768;

    // 0x140f24a53: imul ecx, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x140f24a61: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x7f;
    *(uint8_t*)0x7fff001fee3c = 0xff;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x1f;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = v9219;

    // 0x140f24a93: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fee47 = t669;
    *(uint8_t*)0x7fff001fee46 = t670;
    *(uint8_t*)0x7fff001fee45 = t671;
    *(uint8_t*)0x7fff001fee44 = t672;
    *(uint8_t*)0x7fff001fee43 = t673;
    *(uint8_t*)0x7fff001fee42 = t674;
    *(uint8_t*)0x7fff001fee41 = t675;
    *(uint64_t*)0x7fff001fee40 = v9558;

    // 0x140f24aa7: imul r11d, edx
    *(bytes<0>*)<sym> = t676;

    // 0x140f24aaf: mov edi, esi
    *(bytes<0>*)<sym> = t677;

    // 0x140f24ab1: imul edi, r14d
    *(bytes<0>*)<sym> = t678;

    // 0x140f24ac4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fee2f = t679;
    *(uint8_t*)0x7fff001fee2e = t680;
    *(uint8_t*)0x7fff001fee2d = t681;
    *(uint8_t*)0x7fff001fee2c = t682;
    *(uint8_t*)0x7fff001fee2b = t683;
    *(uint8_t*)0x7fff001fee2a = t684;
    *(uint8_t*)0x7fff001fee29 = t685;
    *(uint64_t*)0x7fff001fee28 = v9970;

    // 0x140f24acb: add qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001feebf = t679;
    *(uint8_t*)0x7fff001feebe = t680;
    *(uint8_t*)0x7fff001feebd = t681;
    *(uint8_t*)0x7fff001feebc = t682;
    *(uint8_t*)0x7fff001feebb = t683;
    *(uint8_t*)0x7fff001feeba = t684;
    *(uint8_t*)0x7fff001feeb9 = t685;
    *(uint64_t*)0x7fff001feeb8 = v9970;

    // 0x140f24add: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fef00 = v10004;

    // 0x140f24aec: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001feee0 = v10024;

    // 0x140f24b12: cmp r12, r15
    *(bytes<0>*)<sym> = t686;

    // 0x140f24b18: add ecx, r11d
    *(bytes<0>*)<sym> = t687;

    // 0x140f24b1b: add r9d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x140f24b1e: add r10d, r9d
    *(bytes<0>*)<sym> = t689;

    // 0x140f24b21: cmp r12, rbx
    *(bytes<0>*)<sym> = t690;

    // 0x140f24b24: adc r10d, edi
    *(bytes<0>*)<sym> = t691;

    // 0x140f24b27: add eax, r10d
    *(bytes<0>*)<sym> = t692;

    // 0x140f24b2a: shl eax, 0x16
    *(bytes<0>*)<sym> = t693;

    // 0x140f24b2d: cmp r13, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t694;

    // 0x140f24b34: adc ecx, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x140f24b37: add ecx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x140f24bae: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feecf = t697;
    *(uint8_t*)0x7fff001feece = t698;
    *(uint8_t*)0x7fff001feecd = t699;
    *(uint8_t*)0x7fff001feecc = t700;
    *(uint8_t*)0x7fff001feecb = t701;
    *(uint8_t*)0x7fff001feeca = t702;
    *(uint8_t*)0x7fff001feec9 = t703;
    *(uint64_t*)0x7fff001feec8 = v10256;

    // 0x140f24bda: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fee4f = t704;
    *(uint8_t*)0x7fff001fee4e = t705;
    *(uint8_t*)0x7fff001fee4d = t706;
    *(uint8_t*)0x7fff001fee4c = t707;
    *(uint8_t*)0x7fff001fee4b = t708;
    *(uint8_t*)0x7fff001fee4a = t709;
    *(uint8_t*)0x7fff001fee49 = t710;
    *(uint64_t*)0x7fff001fee48 = v10369;

    // 0x140f24bf8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fee57 = t711;
    *(uint8_t*)0x7fff001fee56 = t712;
    *(uint8_t*)0x7fff001fee55 = t713;
    *(uint8_t*)0x7fff001fee54 = t714;
    *(uint8_t*)0x7fff001fee53 = t715;
    *(uint8_t*)0x7fff001fee52 = t716;
    *(uint8_t*)0x7fff001fee51 = t717;
    *(uint64_t*)0x7fff001fee50 = v10409;

    // 0x140f24c43: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fee67 = t718;
    *(uint8_t*)0x7fff001fee66 = t719;
    *(uint8_t*)0x7fff001fee65 = t720;
    *(uint8_t*)0x7fff001fee64 = t721;
    *(uint8_t*)0x7fff001fee63 = t722;
    *(uint8_t*)0x7fff001fee62 = t723;
    *(uint8_t*)0x7fff001fee61 = t724;
    *(uint64_t*)0x7fff001fee60 = v10503;

    // 0x140f24c52: and ecx, eax
    *(bytes<0>*)<sym> = t725;

    // 0x140f24c96: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x140f24ceb: mov word ptr [rdx + rax], cx
    *(uint16_t*)0x7fff001fedd0 = 0x11e2;

    // 0x140f24d11: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fef1f = t726;
    *(uint8_t*)0x7fff001fef1e = t727;
    *(uint8_t*)0x7fff001fef1d = t728;
    *(uint8_t*)0x7fff001fef1c = t729;
    *(uint8_t*)0x7fff001fef1b = t730;
    *(uint8_t*)0x7fff001fef1a = t731;
    *(uint8_t*)0x7fff001fef19 = t732;
    *(uint64_t*)0x7fff001fef18 = v10541;

    // 0x140f24d37: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fee6f = t733;
    *(uint8_t*)0x7fff001fee6e = t734;
    *(uint8_t*)0x7fff001fee6d = t735;
    *(uint8_t*)0x7fff001fee6c = t736;
    *(uint8_t*)0x7fff001fee6b = t737;
    *(uint8_t*)0x7fff001fee6a = t738;
    *(uint8_t*)0x7fff001fee69 = t739;
    *(uint64_t*)0x7fff001fee68 = v10801;

    // 0x140f24d48: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedd7 = t733;
    *(uint8_t*)0x7fff001fedd6 = t734;
    *(uint8_t*)0x7fff001fedd5 = t735;
    *(uint8_t*)0x7fff001fedd4 = t736;
    *(uint8_t*)0x7fff001fedd3 = t737;
    *(uint8_t*)0x7fff001fedd2 = t738;
    *(uint8_t*)0x7fff001fedd1 = t739;
    *(uint64_t*)0x7fff001fedd0 = v10801;

    // 0x140f24dd2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v10966;

    // 0x140f24ec4: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v11039;

    // 0x140f24f40: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe248c13694265607;

    // 0x140f24f7e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v11440;

    // 0x140f24fc5: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fee8f = 0xe8;
    *(uint8_t*)0x7fff001fee8e = 0x92;
    *(uint8_t*)0x7fff001fee8d = 0xd1;
    *(uint8_t*)0x7fff001fee8c = 0x32;
    *(uint8_t*)0x7fff001fee8b = 0x50;
    *(uint8_t*)0x7fff001fee8a = 0xee;
    *(uint8_t*)0x7fff001fee89 = 0xc4;
    *(uint64_t*)0x7fff001fee88 = v11529;

    // 0x140f2502d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fee87 = 0x39;
    *(uint8_t*)0x7fff001fee86 = 0x3;
    *(uint8_t*)0x7fff001fee85 = 0xd0;
    *(uint8_t*)0x7fff001fee84 = 0x9e;
    *(uint8_t*)0x7fff001fee83 = 0xfe;
    *(uint8_t*)0x7fff001fee82 = 0x54;
    *(uint8_t*)0x7fff001fee81 = 0xdd;
    *(uint64_t*)0x7fff001fee80 = v11647;

    // 0x140f2505a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v11700;

    // 0x140f250a7: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11021;

    // 0x140f250b5: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fee5f = 0xeb;
    *(uint8_t*)0x7fff001fee5e = 0x5;
    *(uint8_t*)0x7fff001fee5d = 0xf9;
    *(uint8_t*)0x7fff001fee5c = 0x49;
    *(uint8_t*)0x7fff001fee5b = 0x45;
    *(uint8_t*)0x7fff001fee5a = 0xc4;
    *(uint8_t*)0x7fff001fee59 = 0x2d;
    *(uint64_t*)0x7fff001fee58 = v11817;

    // 0x140f250d5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v11863;

    // 0x140f25113: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fee77 = t740;
    *(uint8_t*)0x7fff001fee76 = t741;
    *(uint8_t*)0x7fff001fee75 = t742;
    *(uint8_t*)0x7fff001fee74 = t743;
    *(uint8_t*)0x7fff001fee73 = t744;
    *(uint8_t*)0x7fff001fee72 = t745;
    *(uint8_t*)0x7fff001fee71 = t746;
    *(uint64_t*)0x7fff001fee70 = v11946;

    // 0x140f2515a: and ecx, r10d
    *(bytes<0>*)<sym> = t747;

    // 0x140f2515d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fef1f = t748;
    *(uint8_t*)0x7fff001fef1e = t749;
    *(uint8_t*)0x7fff001fef1d = t750;
    *(uint8_t*)0x7fff001fef1c = t751;
    *(uint8_t*)0x7fff001fef1b = t752;
    *(uint8_t*)0x7fff001fef1a = t753;
    *(uint8_t*)0x7fff001fef19 = t754;
    *(uint64_t*)0x7fff001fef18 = v12029;

    // 0x140f252be: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fef0f = t755;
    *(uint8_t*)0x7fff001fef0e = t756;
    *(uint8_t*)0x7fff001fef0d = t757;
    *(uint8_t*)0x7fff001fef0c = t758;
    *(uint8_t*)0x7fff001fef0b = t759;
    *(uint8_t*)0x7fff001fef0a = t760;
    *(uint8_t*)0x7fff001fef09 = t761;
    *(uint64_t*)0x7fff001fef08 = v12462;

    // 0x140f25309: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001feeff = t762;
    *(uint8_t*)0x7fff001feefe = t763;
    *(uint8_t*)0x7fff001feefd = t764;
    *(uint8_t*)0x7fff001feefc = t765;
    *(uint8_t*)0x7fff001feefb = t766;
    *(uint8_t*)0x7fff001feefa = t767;
    *(uint8_t*)0x7fff001feef9 = t768;
    *(uint64_t*)0x7fff001feef8 = v12556;

    // 0x140f25415: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fef3f = t769;
    *(uint8_t*)0x7fff001fef3e = t770;
    *(uint8_t*)0x7fff001fef3d = t771;
    *(uint8_t*)0x7fff001fef3c = t772;
    *(uint8_t*)0x7fff001fef3b = t773;
    *(uint8_t*)0x7fff001fef3a = t774;
    *(uint8_t*)0x7fff001fef39 = t775;
    *(uint64_t*)0x7fff001fef38 = v12820;

    // 0x140f25419: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fef47 = t776;
    *(uint8_t*)0x7fff001fef46 = t777;
    *(uint8_t*)0x7fff001fef45 = t778;
    *(uint8_t*)0x7fff001fef44 = t779;
    *(uint8_t*)0x7fff001fef43 = t780;
    *(uint8_t*)0x7fff001fef42 = t781;
    *(uint8_t*)0x7fff001fef41 = t782;
    *(uint64_t*)0x7fff001fef40 = v12757;

    // 0x140f2541e: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fef6f = t783;
    *(uint8_t*)0x7fff001fef6e = t784;
    *(uint8_t*)0x7fff001fef6d = t785;
    *(uint8_t*)0x7fff001fef6c = t786;
    *(uint8_t*)0x7fff001fef6b = t787;
    *(uint8_t*)0x7fff001fef6a = t788;
    *(uint8_t*)0x7fff001fef69 = t789;
    *(uint64_t*)0x7fff001fef68 = v12586;

    // 0x140f25423: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v12654;

    // 0x140f25428: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v12714;

    // 0x140f25432: movzx ecx, al
    *(bytes<0>*)<sym> = t790;
    *(bytes<0>*)<sym> = t791;

    // 0x140f25455: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001ff027 = t792;
    *(uint8_t*)0x7fff001ff026 = t793;
    *(uint8_t*)0x7fff001ff025 = t794;
    *(uint8_t*)0x7fff001ff024 = t795;
    *(uint8_t*)0x7fff001ff023 = t796;
    *(uint8_t*)0x7fff001ff022 = t797;
    *(uint8_t*)0x7fff001ff021 = t798;
    *(uint64_t*)0x7fff001ff020 = v12914;

    // 0x140f254b0: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v12985;

    // 0x140f25505: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v13054;

    // 0x140f25577: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001ff03f = t799;
    *(uint8_t*)0x7fff001ff03e = t800;
    *(uint8_t*)0x7fff001ff03d = t801;
    *(uint8_t*)0x7fff001ff03c = t802;
    *(uint8_t*)0x7fff001ff03b = t803;
    *(uint8_t*)0x7fff001ff03a = t804;
    *(uint8_t*)0x7fff001ff039 = t805;
    *(uint64_t*)0x7fff001ff038 = v13172;

    // 0x140f255a2: mov qword ptr [r12 + 0x108], rdi
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v13207;

    // 0x140f2563c: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001ff05f = t806;
    *(uint8_t*)0x7fff001ff05e = t807;
    *(uint8_t*)0x7fff001ff05d = t808;
    *(uint8_t*)0x7fff001ff05c = t809;
    *(uint8_t*)0x7fff001ff05b = t810;
    *(uint8_t*)0x7fff001ff05a = t811;
    *(uint8_t*)0x7fff001ff059 = t812;
    *(uint64_t*)0x7fff001ff058 = v13366;

    // 0x140f2565b: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v13395;

    // 0x140f2568c: xor r11d, edx
    *(bytes<0>*)<sym> = t813;

    // 0x140f256cd: imul r8d, r11d
    *(bytes<0>*)<sym> = t814;

    // 0x140f256d1: xor r9d, r15d
    *(bytes<0>*)<sym> = t815;

    // 0x140f256d4: imul ebx, r9d
    *(bytes<0>*)<sym> = t816;

    // 0x140f256d8: xor ebx, r8d
    *(bytes<0>*)<sym> = t817;

    // 0x140f25746: movzx ebx, bl
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x140f2579a: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001ff08f = t820;
    *(uint8_t*)0x7fff001ff08e = t821;
    *(uint8_t*)0x7fff001ff08d = t822;
    *(uint8_t*)0x7fff001ff08c = t823;
    *(uint8_t*)0x7fff001ff08b = t824;
    *(uint8_t*)0x7fff001ff08a = t825;
    *(uint8_t*)0x7fff001ff089 = t826;
    *(uint64_t*)0x7fff001ff088 = v13734;

    // 0x140f257db: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001ff097 = t827;
    *(uint8_t*)0x7fff001ff096 = t828;
    *(uint8_t*)0x7fff001ff095 = t829;
    *(uint8_t*)0x7fff001ff094 = t830;
    *(uint8_t*)0x7fff001ff093 = t831;
    *(uint8_t*)0x7fff001ff092 = t832;
    *(uint8_t*)0x7fff001ff091 = t833;
    *(uint64_t*)0x7fff001ff090 = v13831;

    // 0x140f257fc: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001ff0af = t834;
    *(uint8_t*)0x7fff001ff0ae = t835;
    *(uint8_t*)0x7fff001ff0ad = t836;
    *(uint8_t*)0x7fff001ff0ac = t837;
    *(uint8_t*)0x7fff001ff0ab = t838;
    *(uint8_t*)0x7fff001ff0aa = t839;
    *(uint8_t*)0x7fff001ff0a9 = t840;
    *(uint64_t*)0x7fff001ff0a8 = v13866;

    // 0x140f2584b: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff0d7 = t841;
    *(uint8_t*)0x7fff001ff0d6 = t842;
    *(uint8_t*)0x7fff001ff0d5 = t843;
    *(uint8_t*)0x7fff001ff0d4 = t844;
    *(uint8_t*)0x7fff001ff0d3 = t845;
    *(uint8_t*)0x7fff001ff0d2 = t846;
    *(uint8_t*)0x7fff001ff0d1 = t847;
    *(uint64_t*)0x7fff001ff0d0 = v13941;

    // 0x140486d32: call 0x14038d18e
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x40;
    *(uint8_t*)0x7fff001fef32 = 0x48;
    *(uint8_t*)0x7fff001fef31 = 0x6d;
    *(uint64_t*)0x7fff001fef30 = 0x140486d37;
```

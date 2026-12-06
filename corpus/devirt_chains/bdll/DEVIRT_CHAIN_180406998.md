# Devirtualized pseudocode — chain bdll_180406998

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180406998` |
| seed | `0x784bea938ac4f1ea` |
| insns_emulated | `4000` |
| expected_insns | `3324` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dc742` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3035 |
| raw mem_writes | 4037 |
| stmts after lifting | 6024 |
| constant-only writes before fold | 3825 |
| constant-only writes after fold  | 3825 |
| byte-stores coalesced | 314 |
| stmts killed by DCE | 2903 |
| CSE duplicate RHS avoided | 126 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.86 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dc744
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v3516 - v3623)
    t3 = (v3666 + v3645)
    t4 = (v3689 + v3681)
    t5 = (v6593 >> 0x2)
    t6 = zext<?>(v6602)
    t7 = (v6585 * v6603)
    t8 = zext<?>(v6631)
    t9 = zext<?>(v6676)
   t10 = zext<?>(v6679)
   t11 = zext<?>(v6716)
   t12 = zext<?>(v6774)
   t13 = zext<?>(v6777)
   t14 = zext<?>(v6792)
   t15 = zext<?>(v6802)
   t16 = zext<?>(v6812)
   t17 = zext<?>(v6820)
   t18 = zext<?>(v6829)
   t19 = zext<?>(v6832)
   t20 = zext<?>(v6840)
   t21 = concat(extract<63:16>(v6857), (extract<15:0>(v6679) + zext<?>(v6851)))
   t22 = zext<?>(v6867)
   t23 = zext<?>(v6876)
   t24 = zext<?>(v6887)
   t25 = zext<?>(v6911)
   t26 = zext<?>(v6914)
   t27 = zext<?>(v6922)
   t28 = concat(extract<63:16>(v6915), (extract<15:0>(v6914) + zext<?>(v6943)))
   t29 = concat(extract<63:16>(v6857), ((extract<15:0>(v6679) + zext<?>(v6851)) + zext<?>(v6970)))
   t30 = zext<?>(v6984)
   t31 = (v7006 - v7008)
   t32 = (v7010 + v6997)
   t33 = (v7026 + v7018)
   t34 = zext<?>(v7036)
   t35 = (v7210 + v7004)
   t36 = (v7225 - v7217)
   t37 = (v7235 + v7227)
   t38 = (v7245 + v7217)
   t39 = (v7277 - v3516)
   t40 = (v7279 - v7270)
   t41 = (v7306 + v7298)
   t42 = (v7270 + v3645)
   t43 = (v7324 + v7316)
   t44 = zext<?>(v7644)
   t45 = zext<?>(v7780)
   t46 = zext<?>(v7790)
   t47 = zext<?>(v7799)
   t48 = zext<?>(v7810)
   t49 = zext<?>(v8064)
   t50 = zext<?>(v8079)
   t51 = zext<?>(v8094)
   t52 = zext<?>(v8113)
   t53 = zext<?>(v8128)
   t54 = concat(extract<63:16>(v9228), extract<15:0>(v6679))
   t55 = zext<?>(v9415)
   t56 = zext<?>(v9434)
   t57 = zext<?>(v9442)
   t58 = zext<?>(v9464)
   t59 = zext<?>(v9485)
   t60 = concat(0x0, (((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v9520)
   t62 = concat(extract<63:16>(v9452), (extract<15:0>(v6679) + zext<?>(v9514)))
   t63 = zext<?>(v9531)
   t64 = (v9551 - v9544)
   t65 = (v9561 + v9553)
   t66 = (v9544 + v3645)
   t67 = (v9579 + v9571)
   t68 = concat(extract<63:8>(v9571), 0xbe)
   t69 = zext<?>(v9676)
   t70 = zext<?>(v10531)
   t71 = (v11576 - v11517)
   t72 = (v11586 + v11517)
   t73 = (v11622 - v11624)
   t74 = (v11652 + v11624)
   t75 = (v11685 - v11656)
   t76 = (v11675 + v11687)
   t77 = (v11835 + v11683)
   t78 = (v11858 & v11849)
   t79 = (v11683 >> 0x21)
   t80 = zext<?>(v11889)
   t81 = (v11890 << 0x21)
   t82 = (v11860 - v11656)
   t83 = (v11905 + v11898)
   t84 = (v11955 - v11962)
   t85 = (v11972 + v11964)
   t86 = (v11986 * v11962)
   t87 = (v11992 - v11962)
   t88 = (v12110 >> 0x14)
   t89 = (v12108 - v12112)
   t90 = (v12129 + v12112)
   t91 = zext<?>(v12152)
   t92 = zext<?>(v12202)
   t93 = (v12203 + v12203)
   t94 = (v12177 + v12220)
   t95 = (v12222 - v12210)
   t96 = (v12218 & v12240)
   t97 = (v12230 & v12240)
   t98 = concat(0x0, ((v12265 == 1) ? 0x1 : 0x0))
   t99 = (v12232 & v12240)
  t100 = concat(0x0, (((~(v12289) & ~(v12293)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v12305)
  t102 = zext<?>(v12326)
  t103 = zext<?>(v12329)
  t104 = (v12330 << 0x21)
  t105 = (v12338 | v12273)
  t106 = (v12352 - v12345)
  t107 = (v12362 + v12345)
  t108 = (v12387 & 0xffffffffffff0000)
  t109 = (v12378 | v12389)
  t110 = (v12385 - v12396)
  t111 = (v12425 + v12396)
  t112 = (0x10 + v15778)
  t113 = (v15782 & v15780)
  t114 = (v15821 >> 0x25)
  t115 = zext<?>(v15840)
  t116 = (v15841 << 0x25)
  t117 = (v15849 | v15784)
  t118 = (v15856 - v15164)
  t119 = (v15913 - zext<?>(v15907))
  t120 = (v15931 + v15164)
  t121 = (v15941 + zext<?>(v15935))
  t122 = (v15887 - v15927)
  t123 = (v15897 - (v15923 + zext<?>(v15955)))
  t124 = (v15953 + v15458)
  t125 = (v15961 + zext<?>(v15971))
  t126 = (v15945 + zext<?>(v15995))
  t127 = (v16033 ^ v16031)
  t128 = (v16035 * v16031)
  t129 = (v16046 >> 0x3c)
  t130 = (v16074 >> 0x34)
  t131 = zext<?>(v16085)
  t132 = (v16078 >> (zext<64>(extract<7:0>(v16048)) & 0x3f))
  t133 = (v16097 ^ v16095)
  t134 = (v16101 * v16095)
  t135 = (v16112 >> 0x3c)
  t136 = (v16121 >> 0x34)
  t137 = zext<?>(v16132)
  t138 = (v16125 >> (zext<64>(extract<7:0>(v16114)) & 0x3f))
  t139 = (v16088 ^ v16042)
  t140 = (v16142 * v16031)
  t141 = (v16135 ^ v16108)
  t142 = (v16153 * v16095)
  t143 = (v16149 ^ v16160)
  t144 = (v16173 ^ v16171)
  t145 = (v16175 * v16171)
  t146 = (v16186 >> 0x3c)
  t147 = (v16195 >> 0x34)
  t148 = zext<?>(v16206)
  t149 = (v16199 >> (zext<64>(extract<7:0>(v16188)) & 0x3f))
  t150 = (v16216 + v16164)
  t151 = (v16209 ^ v16182)
  t152 = (v16226 * v16171)
  t153 = (v16233 ^ v16160)
  t154 = (v16255 ^ v16257)
  t155 = (v16259 * v16257)
  t156 = (v16270 >> 0x3c)
  t157 = (v16279 >> 0x34)
  t158 = zext<?>(v16290)
  t159 = (v16283 >> (zext<64>(extract<7:0>(v16272)) & 0x3f))
  t160 = (v16300 ^ v16237)
  t161 = (v16293 ^ v16266)
  t162 = (v16309 * v16257)
  t163 = (v16316 ^ v16160)
  t164 = (v16327 ^ v16320)
  t165 = (v16329 | v16302)
  t166 = concat(0x0, ((v16348 == 1) ? 0x1 : 0x0))
  t167 = (v16354 ^ v16352)
  t168 = (v16356 * v16352)
  t169 = (v16367 >> 0x3c)
  t170 = (v16376 >> 0x34)
  t171 = zext<?>(v16387)
  t172 = (v16380 >> (zext<64>(extract<7:0>(v16369)) & 0x3f))
  t173 = (v16390 ^ v16363)
  t174 = (v16397 * v16352)
  t175 = (v16404 ^ v16160)
  t176 = concat(0x0, ((v16430 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v16480)
  t178 = (v16218 * v16481)
  t179 = (v16591 - v16565)
  t180 = (v16614 + v16565)
  t181 = (v17072 - v17079)
  t182 = (v17095 + v17087)
  t183 = (v17370 - v17196)
  t184 = (v17616 - v17196)
  t185 = (v17631 - v17393)
  t186 = (v17706 + v17652)
  t187 = (v17810 + v17618)
  t188 = (v17820 - v17812)
  t189 = (v18186 - v17196)
  t190 = (v18188 - v17393)
  t191 = (v18220 + v18212)
  t192 = (v17812 + v16711)
  t193 = (v18246 + v18238)
  t194 = (v18310 - v18308)
  t195 = zext<?>(v18343)
  t196 = zext<?>(v18346)
  t197 = (v18421 - v18428)
  t198 = (v18438 + v18430)
  t199 = (v18428 + v18468)
  t200 = (v18474 - v18481)
  t201 = (v18491 + v18483)
  t202 = (v18505 * v18428)
  t203 = (v18468 + v18501)
  t204 = (v18507 - v18511)
  t205 = -(v18511)
  t206 = (v18535 - v18428)
  t207 = (v18537 + v18547)
  t208 = (v18574 + v18566)
  t209 = (v18501 + v18481)
  t210 = (v18664 - v18666)
  t211 = (v18666 + v18874)
  t212 = ((v18898 + v18662) + zext<?>(v18892))
  t213 = (v18856 - v18912)
  t214 = (v18866 - (v18908 + zext<?>(v18918)))
  t215 = (v18874 - v18912)
  t216 = (v18882 - (v18908 + zext<?>(v18957)))
  t217 = (v18955 + v15458)
  t218 = (v18963 + zext<?>(v18973))
  t219 = (v18979 - zext<?>(v18989))
  t220 = (v18924 - zext<?>(v19051))
  t221 = (v19057 - zext<?>(v19067))
  t222 = (v18908 + zext<?>(v19102))
  t223 = zext<?>(v19116)
  t224 = (v19100 + v18850)
  t225 = (v19108 + zext<?>(v19144))
  t226 = (v19150 + zext<?>(v19160))
  t227 = (v19166 + zext<?>(v19204))
  t228 = (v19210 + zext<?>(v19231))
  t229 = -(zext<?>(v19480))
  t230 = (v19488 - zext<?>(v19518))
  t231 = (v19534 + zext<?>(v19544))
  t232 = -(v19538)
  t233 = -((v19534 + zext<?>(v19573)))
  t234 = (v19550 + zext<?>(v19618))
  t235 = (v19602 + zext<?>(v19645))
  t236 = (v19651 - zext<?>(v19661))
  t237 = (v19624 + zext<?>(v19687))
  t238 = (v19720 - zext<?>(v19714))
  t239 = (v19722 - zext<?>(v19732))
  t240 = (v19693 + zext<?>(v19758))
  t241 = (v19871 * v19873)
  t242 = (v19879 * v19873)
  t243 = (v19885 + v19881)
  t244 = (v19881 - v19895)
  t245 = (v19907 + v19899)
  t246 = (v19929 + v19921)
  t247 = (v19921 - v19939)
  t248 = (v19951 + v19943)
  t249 = (v19973 + v19965)
  t250 = (v19995 + v19987)
  t251 = (v19875 + v14412)
  t252 = (v20009 + v19895)
  t253 = (v20025 + v19939)
  t254 = (v20065 + v20057)
  t255 = (v20067 + v18260)
  t256 = zext<?>(v20157)
  t257 = zext<?>(v20168)
  t258 = (v20275 * v20273)
  t259 = (v20281 >> 0x20)
  t260 = (v20290 >> 0x3c)
  t261 = (v20283 >> (zext<64>(extract<7:0>(v20292)) & 0x3f))
  t262 = (v20299 ^ v20277)
  t263 = (v20306 * v20273)
  t264 = (v20313 ^ v20271)
  t265 = (v20324 * v20317)
  t266 = -(v20326)
  t267 = (v20342 * v20317)
  t268 = -(v20344)
  t269 = (v20360 * v20317)
  t270 = -(v20362)
  t271 = (v20378 * v20317)
  t272 = -(v20380)
  t273 = (v20396 * v20317)
  t274 = (v20402 ^ v20271)
  t275 = (v20404 ^ v20398)
  t276 = (v20418 * v20317)
  t277 = (v20424 - v20420)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2050)
  t286 = extract<55:48>(v2050)
  t287 = extract<47:40>(v2050)
  t288 = extract<39:32>(v2050)
  t289 = extract<31:24>(v2050)
  t290 = extract<23:16>(v2050)
  t291 = extract<15:8>(v2050)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2054)
  t321 = extract<55:48>(v2054)
  t322 = extract<47:40>(v2054)
  t323 = extract<39:32>(v2054)
  t324 = extract<31:24>(v2054)
  t325 = extract<23:16>(v2054)
  t326 = extract<15:8>(v2054)
  t327 = extract<63:56>(v2051)
  t328 = extract<55:48>(v2051)
  t329 = extract<47:40>(v2051)
  t330 = extract<39:32>(v2051)
  t331 = extract<31:24>(v2051)
  t332 = extract<23:16>(v2051)
  t333 = extract<15:8>(v2051)
  t334 = extract<63:56>(v2247)
  t335 = extract<55:48>(v2247)
  t336 = extract<47:40>(v2247)
  t337 = extract<39:32>(v2247)
  t338 = extract<31:24>(v2247)
  t339 = extract<23:16>(v2247)
  t340 = extract<15:8>(v2247)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2053)
  t349 = extract<55:48>(v2053)
  t350 = extract<47:40>(v2053)
  t351 = extract<39:32>(v2053)
  t352 = extract<31:24>(v2053)
  t353 = extract<23:16>(v2053)
  t354 = extract<15:8>(v2053)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v3451)
  t363 = extract<55:48>(v3451)
  t364 = extract<47:40>(v3451)
  t365 = extract<39:32>(v3451)
  t366 = extract<31:24>(v3451)
  t367 = extract<23:16>(v3451)
  t368 = extract<15:8>(v3451)
  t369 = extract<63:56>(v3464)
  t370 = extract<55:48>(v3464)
  t371 = extract<47:40>(v3464)
  t372 = extract<39:32>(v3464)
  t373 = extract<31:24>(v3464)
  t374 = extract<23:16>(v3464)
  t375 = extract<15:8>(v3464)
  t376 = extract<63:56>(v3477)
  t377 = extract<55:48>(v3477)
  t378 = extract<47:40>(v3477)
  t379 = extract<39:32>(v3477)
  t380 = extract<31:24>(v3477)
  t381 = extract<23:16>(v3477)
  t382 = extract<15:8>(v3477)
  t383 = extract<63:56>(v3490)
  t384 = extract<55:48>(v3490)
  t385 = extract<47:40>(v3490)
  t386 = extract<39:32>(v3490)
  t387 = extract<31:24>(v3490)
  t388 = extract<23:16>(v3490)
  t389 = extract<15:8>(v3490)
  t390 = extract<63:56>(v3503)
  t391 = extract<55:48>(v3503)
  t392 = extract<47:40>(v3503)
  t393 = extract<39:32>(v3503)
  t394 = extract<31:24>(v3503)
  t395 = extract<23:16>(v3503)
  t396 = extract<15:8>(v3503)
  t397 = extract<63:56>(v3516)
  t398 = extract<55:48>(v3516)
  t399 = extract<47:40>(v3516)
  t400 = extract<39:32>(v3516)
  t401 = extract<31:24>(v3516)
  t402 = extract<23:16>(v3516)
  t403 = extract<15:8>(v3516)
  t404 = extract<63:56>(v3529)
  t405 = extract<55:48>(v3529)
  t406 = extract<47:40>(v3529)
  t407 = extract<39:32>(v3529)
  t408 = extract<31:24>(v3529)
  t409 = extract<23:16>(v3529)
  t410 = extract<15:8>(v3529)
  t411 = extract<63:56>(v3542)
  t412 = extract<55:48>(v3542)
  t413 = extract<47:40>(v3542)
  t414 = extract<39:32>(v3542)
  t415 = extract<31:24>(v3542)
  t416 = extract<23:16>(v3542)
  t417 = extract<15:8>(v3542)
  t418 = extract<63:56>(v3555)
  t419 = extract<55:48>(v3555)
  t420 = extract<47:40>(v3555)
  t421 = extract<39:32>(v3555)
  t422 = extract<31:24>(v3555)
  t423 = extract<23:16>(v3555)
  t424 = extract<15:8>(v3555)
  t425 = extract<63:56>(v3568)
  t426 = extract<55:48>(v3568)
  t427 = extract<47:40>(v3568)
  t428 = extract<39:32>(v3568)
  t429 = extract<31:24>(v3568)
  t430 = extract<23:16>(v3568)
  t431 = extract<15:8>(v3568)
  t432 = extract<63:56>(v3645)
  t433 = extract<55:48>(v3645)
  t434 = extract<47:40>(v3645)
  t435 = extract<39:32>(v3645)
  t436 = extract<31:24>(v3645)
  t437 = extract<23:16>(v3645)
  t438 = extract<15:8>(v3645)
  t439 = extract<31:0>(v6595)
  t440 = extract<31:0>(v6605)
  t441 = extract<31:0>(v6674)
  t442 = (v6676 >> 0x15)
  t443 = extract<63:56>(v6605)
  t444 = extract<55:48>(v6605)
  t445 = extract<47:40>(v6605)
  t446 = extract<39:32>(v6605)
  t447 = extract<31:24>(v6605)
  t448 = extract<23:16>(v6605)
  t449 = extract<15:8>(v6605)
  t450 = (extract<31:0>(v6605) >> 0x14)
  t451 = extract<31:24>(v6716)
  t452 = extract<23:16>(v6716)
  t453 = extract<15:8>(v6716)
  t454 = extract<7:0>(v6716)
  t455 = extract<31:0>(v6703)
  t456 = (v6774 & 0x1fffff)
  t457 = extract<31:24>(v6777)
  t458 = extract<23:16>(v6777)
  t459 = extract<15:8>(v6777)
  t460 = (v6631 & 0x1fffff)
  t461 = (v6631 & 0xd00f7)
  t462 = (v6812 + v6812)
  t463 = extract<31:0>((0x1d00f7 + v6646))
  t464 = (v6829 & 0x1fffff)
  t465 = -(v6820)
  t466 = (v6840 + v6631)
  t467 = (v6867 + 0x1d00f7)
  t468 = (v6802 >> 0x14)
  t469 = extract<31:0>((v6888 + (v6903 * 0x2)))
  t470 = (v6911 & 0x783)
  t471 = (v6876 & 0x1fffff)
  t472 = extract<63:56>(v6923)
  t473 = extract<55:48>(v6923)
  t474 = extract<47:40>(v6923)
  t475 = extract<39:32>(v6923)
  t476 = extract<31:24>(v6922)
  t477 = extract<23:16>(v6922)
  t478 = extract<15:8>(v6922)
  t479 = (v6832 - v6922)
  t480 = (v6832 - v6802)
  t481 = (extract<31:0>(v6976) - extract<31:0>(v6949))
  t482 = (v6984 << 0x15)
  t483 = extract<63:56>(v7037)
  t484 = extract<55:48>(v7037)
  t485 = extract<47:40>(v7037)
  t486 = extract<39:32>(v7037)
  t487 = extract<31:24>(v7036)
  t488 = extract<23:16>(v7036)
  t489 = extract<15:8>(v7036)
  t490 = extract<63:56>(v7249)
  t491 = extract<55:48>(v7249)
  t492 = extract<47:40>(v7249)
  t493 = extract<39:32>(v7249)
  t494 = extract<31:24>(v7249)
  t495 = extract<23:16>(v7249)
  t496 = extract<15:8>(v7249)
  t497 = extract<63:56>(v7279)
  t498 = extract<55:48>(v7279)
  t499 = extract<47:40>(v7279)
  t500 = extract<39:32>(v7279)
  t501 = extract<31:24>(v7279)
  t502 = extract<23:16>(v7279)
  t503 = extract<15:8>(v7279)
  t504 = extract<63:56>(v7338)
  t505 = extract<55:48>(v7338)
  t506 = extract<47:40>(v7338)
  t507 = extract<39:32>(v7338)
  t508 = extract<31:24>(v7338)
  t509 = extract<23:16>(v7338)
  t510 = extract<15:8>(v7338)
  t511 = extract<31:0>(v7642)
  t512 = (v7644 & 0x74b5c)
  t513 = (v7644 + 0x74b5c)
  t514 = (v7780 + v7780)
  t515 = (v7790 - v7799)
  t516 = extract<63:56>(v7811)
  t517 = extract<55:48>(v7811)
  t518 = extract<47:40>(v7811)
  t519 = extract<39:32>(v7811)
  t520 = extract<31:24>(v7810)
  t521 = extract<23:16>(v7810)
  t522 = extract<15:8>(v7810)
  t523 = (v7644 & 0x1fffff)
  t524 = extract<31:24>(v8064)
  t525 = extract<23:16>(v8064)
  t526 = extract<15:8>(v8064)
  t527 = extract<7:0>(v8064)
  t528 = extract<31:24>(v8079)
  t529 = extract<23:16>(v8079)
  t530 = extract<15:8>(v8079)
  t531 = extract<7:0>(v8079)
  t532 = extract<63:56>(v8095)
  t533 = extract<55:48>(v8095)
  t534 = extract<47:40>(v8095)
  t535 = extract<39:32>(v8095)
  t536 = extract<31:24>(v8094)
  t537 = extract<23:16>(v8094)
  t538 = extract<15:8>(v8094)
  t539 = extract<31:24>(v8113)
  t540 = extract<23:16>(v8113)
  t541 = extract<15:8>(v8113)
  t542 = extract<7:0>(v8113)
  t543 = (v7790 & 0x1fffff)
  t544 = extract<31:24>(v8128)
  t545 = extract<23:16>(v8128)
  t546 = extract<15:8>(v8128)
  t547 = extract<31:0>(v9282)
  t548 = (v8094 >> 0x14)
  t549 = extract<31:0>((v9435 + (v9424 * 0x2)))
  t550 = (v7810 & 0x1fffff)
  t551 = extract<63:56>(v9465)
  t552 = extract<55:48>(v9465)
  t553 = extract<47:40>(v9465)
  t554 = extract<39:32>(v9465)
  t555 = extract<31:24>(v9464)
  t556 = extract<23:16>(v9464)
  t557 = extract<15:8>(v9464)
  t558 = (v9415 & 0xe1)
  t559 = (v9464 - v8128)
  t560 = (v8128 - v8113)
  t561 = extract<31:0>((v9510 + (v9486 * 0x2)))
  t562 = (extract<31:0>(v9523) - v9520)
  t563 = (v9531 << 0x15)
  t564 = extract<63:56>(v9677)
  t565 = extract<55:48>(v9677)
  t566 = extract<47:40>(v9677)
  t567 = extract<39:32>(v9677)
  t568 = extract<31:24>(v9676)
  t569 = extract<23:16>(v9676)
  t570 = extract<15:8>(v9676)
  t571 = extract<31:0>((0xfffffffff8200000 + (v10529 + v10527)))
  t572 = extract<31:24>((0xfffffffff8200000 + (v10529 + v10527)))
  t573 = extract<23:16>((0xfffffffff8200000 + (v10529 + v10527)))
  t574 = extract<15:8>((0xfffffffff8200000 + (v10529 + v10527)))
  t575 = extract<63:56>(v11590)
  t576 = extract<55:48>(v11590)
  t577 = extract<47:40>(v11590)
  t578 = extract<39:32>(v11590)
  t579 = extract<31:24>(v11590)
  t580 = extract<23:16>(v11590)
  t581 = extract<15:8>(v11590)
  t582 = (v11860 - v11851)
  t583 = ((0x1a789ae3 + extract<31:0>(v11867)) + zext<?>(v11883))
  t584 = extract<63:56>(v12070)
  t585 = extract<55:48>(v12070)
  t586 = extract<47:40>(v12070)
  t587 = extract<39:32>(v12070)
  t588 = extract<31:24>(v12070)
  t589 = extract<23:16>(v12070)
  t590 = extract<15:8>(v12070)
  t591 = extract<63:56>(v12133)
  t592 = extract<55:48>(v12133)
  t593 = extract<47:40>(v12133)
  t594 = extract<39:32>(v12133)
  t595 = extract<31:24>(v12133)
  t596 = extract<23:16>(v12133)
  t597 = extract<15:8>(v12133)
  t598 = (0x91dd2c65 & v12152)
  t599 = (v12249 - v12220)
  t600 = (v12273 - v12249)
  t601 = (v12157 - v12153)
  t602 = (extract<31:0>(v12271) + zext<?>(v12299))
  t603 = (v12157 - v12242)
  t604 = extract<31:0>((0xffffffff9c200000 + (v12324 + v12322)))
  t605 = (v12305 - (extract<31:0>(v12295) + zext<?>(v12316)))
  t606 = extract<31:24>((0xffffffff9c200000 + (v12324 + v12322)))
  t607 = extract<23:16>((0xffffffff9c200000 + (v12324 + v12322)))
  t608 = extract<15:8>((0xffffffff9c200000 + (v12324 + v12322)))
  t609 = extract<63:56>(v12641)
  t610 = extract<55:48>(v12641)
  t611 = extract<47:40>(v12641)
  t612 = extract<39:32>(v12641)
  t613 = extract<31:24>(v12641)
  t614 = extract<23:16>(v12641)
  t615 = extract<15:8>(v12641)
  t616 = extract<63:56>(v11943)
  t617 = extract<55:48>(v11943)
  t618 = extract<47:40>(v11943)
  t619 = extract<39:32>(v11943)
  t620 = extract<31:24>(v11943)
  t621 = extract<23:16>(v11943)
  t622 = extract<15:8>(v11943)
  t623 = extract<63:56>(v12665)
  t624 = extract<55:48>(v12665)
  t625 = extract<47:40>(v12665)
  t626 = extract<39:32>(v12665)
  t627 = extract<31:24>(v12665)
  t628 = extract<23:16>(v12665)
  t629 = extract<15:8>(v12665)
  t630 = extract<63:56>(v12678)
  t631 = extract<55:48>(v12678)
  t632 = extract<47:40>(v12678)
  t633 = extract<39:32>(v12678)
  t634 = extract<31:24>(v12678)
  t635 = extract<23:16>(v12678)
  t636 = extract<15:8>(v12678)
  t637 = extract<63:56>(v12366)
  t638 = extract<55:48>(v12366)
  t639 = extract<47:40>(v12366)
  t640 = extract<39:32>(v12366)
  t641 = extract<31:24>(v12366)
  t642 = extract<23:16>(v12366)
  t643 = extract<15:8>(v12366)
  t644 = extract<63:56>(v12429)
  t645 = extract<55:48>(v12429)
  t646 = extract<47:40>(v12429)
  t647 = extract<39:32>(v12429)
  t648 = extract<31:24>(v12429)
  t649 = extract<23:16>(v12429)
  t650 = extract<15:8>(v12429)
  t651 = extract<63:56>(v13057)
  t652 = extract<55:48>(v13057)
  t653 = extract<47:40>(v13057)
  t654 = extract<39:32>(v13057)
  t655 = extract<31:24>(v13057)
  t656 = extract<23:16>(v13057)
  t657 = extract<15:8>(v13057)
  t658 = (v15784 - 0x10)
  t659 = (extract<31:0>(v15825) + zext<?>(v15834))
  t660 = extract<63:56>(v15856)
  t661 = extract<55:48>(v15856)
  t662 = extract<47:40>(v15856)
  t663 = extract<39:32>(v15856)
  t664 = extract<31:24>(v15856)
  t665 = extract<23:16>(v15856)
  t666 = extract<15:8>(v15856)
  t667 = extract<63:56>(v15993)
  t668 = extract<55:48>(v15993)
  t669 = extract<47:40>(v15993)
  t670 = extract<39:32>(v15993)
  t671 = extract<31:24>(v15993)
  t672 = extract<23:16>(v15993)
  t673 = extract<15:8>(v15993)
  t674 = extract<63:56>(v16012)
  t675 = extract<55:48>(v16012)
  t676 = extract<47:40>(v16012)
  t677 = extract<39:32>(v16012)
  t678 = extract<31:24>(v16012)
  t679 = extract<23:16>(v16012)
  t680 = extract<15:8>(v16012)
  t681 = extract<31:0>(v16048)
  t682 = extract<31:0>(v16114)
  t683 = extract<31:0>(v16188)
  t684 = extract<63:56>(v16099)
  t685 = extract<55:48>(v16099)
  t686 = extract<47:40>(v16099)
  t687 = extract<39:32>(v16099)
  t688 = extract<31:24>(v16099)
  t689 = extract<23:16>(v16099)
  t690 = extract<15:8>(v16099)
  t691 = extract<31:0>(v16272)
  t692 = extract<31:0>(v16369)
  t693 = (v16408 - v16415)
  t694 = (extract<31:0>(v16432) & extract<31:0>(v16350))
  t695 = extract<63:56>(v16481)
  t696 = extract<55:48>(v16481)
  t697 = extract<47:40>(v16481)
  t698 = extract<39:32>(v16481)
  t699 = extract<31:24>(v16480)
  t700 = extract<23:16>(v16480)
  t701 = extract<15:8>(v16480)
  t702 = extract<63:56>(v16565)
  t703 = extract<55:48>(v16565)
  t704 = extract<47:40>(v16565)
  t705 = extract<39:32>(v16565)
  t706 = extract<31:24>(v16565)
  t707 = extract<23:16>(v16565)
  t708 = extract<15:8>(v16565)
  t709 = extract<63:56>(v16724)
  t710 = extract<55:48>(v16724)
  t711 = extract<47:40>(v16724)
  t712 = extract<39:32>(v16724)
  t713 = extract<31:24>(v16724)
  t714 = extract<23:16>(v16724)
  t715 = extract<15:8>(v16724)
  t716 = extract<63:56>(v16737)
  t717 = extract<55:48>(v16737)
  t718 = extract<47:40>(v16737)
  t719 = extract<39:32>(v16737)
  t720 = extract<31:24>(v16737)
  t721 = extract<23:16>(v16737)
  t722 = extract<15:8>(v16737)
  t723 = extract<63:56>(v16750)
  t724 = extract<55:48>(v16750)
  t725 = extract<47:40>(v16750)
  t726 = extract<39:32>(v16750)
  t727 = extract<31:24>(v16750)
  t728 = extract<23:16>(v16750)
  t729 = extract<15:8>(v16750)
  t730 = extract<63:56>(v16789)
  t731 = extract<55:48>(v16789)
  t732 = extract<47:40>(v16789)
  t733 = extract<39:32>(v16789)
  t734 = extract<31:24>(v16789)
  t735 = extract<23:16>(v16789)
  t736 = extract<15:8>(v16789)
  t737 = extract<63:56>(v17196)
  t738 = extract<55:48>(v17196)
  t739 = extract<47:40>(v17196)
  t740 = extract<39:32>(v17196)
  t741 = extract<31:24>(v17196)
  t742 = extract<23:16>(v17196)
  t743 = extract<15:8>(v17196)
  t744 = extract<63:56>(v17393)
  t745 = extract<55:48>(v17393)
  t746 = extract<47:40>(v17393)
  t747 = extract<39:32>(v17393)
  t748 = extract<31:24>(v17393)
  t749 = extract<23:16>(v17393)
  t750 = extract<15:8>(v17393)
  t751 = extract<63:56>(v18260)
  t752 = extract<55:48>(v18260)
  t753 = extract<47:40>(v18260)
  t754 = extract<39:32>(v18260)
  t755 = extract<31:24>(v18260)
  t756 = extract<23:16>(v18260)
  t757 = extract<15:8>(v18260)
  t758 = concat(0x0, v16012)
  t759 = concat(0x0, v15993)
  t760 = extract<63:56>(v18398)
  t761 = extract<55:48>(v18398)
  t762 = extract<47:40>(v18398)
  t763 = extract<39:32>(v18398)
  t764 = extract<31:24>(v18398)
  t765 = extract<23:16>(v18398)
  t766 = extract<15:8>(v18398)
  t767 = extract<63:56>(v18703)
  t768 = extract<55:48>(v18703)
  t769 = extract<47:40>(v18703)
  t770 = extract<39:32>(v18703)
  t771 = extract<31:24>(v18703)
  t772 = extract<23:16>(v18703)
  t773 = extract<15:8>(v18703)
  t774 = concat(v16012, v15993)
  t775 = extract<7:0>(v16012)
  t776 = extract<63:56>(v19176)
  t777 = extract<55:48>(v19176)
  t778 = extract<47:40>(v19176)
  t779 = extract<39:32>(v19176)
  t780 = extract<31:24>(v19176)
  t781 = extract<23:16>(v19176)
  t782 = extract<15:8>(v19176)
  t783 = extract<63:56>(v19189)
  t784 = extract<55:48>(v19189)
  t785 = extract<47:40>(v19189)
  t786 = extract<39:32>(v19189)
  t787 = extract<31:24>(v19189)
  t788 = extract<23:16>(v19189)
  t789 = extract<15:8>(v19189)
  t790 = extract<63:56>(v18645)
  t791 = extract<55:48>(v18645)
  t792 = extract<47:40>(v18645)
  t793 = extract<39:32>(v18645)
  t794 = extract<31:24>(v18645)
  t795 = extract<23:16>(v18645)
  t796 = extract<15:8>(v18645)
  t797 = extract<63:56>(v19558)
  t798 = extract<55:48>(v19558)
  t799 = extract<47:40>(v19558)
  t800 = extract<39:32>(v19558)
  t801 = extract<31:24>(v19558)
  t802 = extract<23:16>(v19558)
  t803 = extract<15:8>(v19558)
  t804 = extract<63:56>(v19237)
  t805 = extract<55:48>(v19237)
  t806 = extract<47:40>(v19237)
  t807 = extract<39:32>(v19237)
  t808 = extract<31:24>(v19237)
  t809 = extract<23:16>(v19237)
  t810 = extract<15:8>(v19237)
  t811 = extract<63:56>(v19229)
  t812 = extract<55:48>(v19229)
  t813 = extract<47:40>(v19229)
  t814 = extract<39:32>(v19229)
  t815 = extract<31:24>(v19229)
  t816 = extract<23:16>(v19229)
  t817 = extract<15:8>(v19229)
  t818 = extract<63:56>(v19764)
  t819 = extract<55:48>(v19764)
  t820 = extract<47:40>(v19764)
  t821 = extract<39:32>(v19764)
  t822 = extract<31:24>(v19764)
  t823 = extract<23:16>(v19764)
  t824 = extract<15:8>(v19764)
  t825 = extract<63:56>(v19756)
  t826 = extract<55:48>(v19756)
  t827 = extract<47:40>(v19756)
  t828 = extract<39:32>(v19756)
  t829 = extract<31:24>(v19756)
  t830 = extract<23:16>(v19756)
  t831 = extract<15:8>(v19756)
  t832 = concat(v19590, v19591, v19592, v19593, v19594, v19595, v19596, v19597, v19633, v19634, v19635, v19636, v19637, v19638, v19639, v19640)
  t833 = concat(v19773, v19774, v19775, v19776, v19777, v19778, v19779, v19780, v19784, v19785, v19786, v19787, v19788, v19789, v19790, v19791)
  t834 = extract<63:56>(v20131)
  t835 = extract<55:48>(v20131)
  t836 = extract<47:40>(v20131)
  t837 = extract<39:32>(v20131)
  t838 = extract<31:24>(v20131)
  t839 = extract<23:16>(v20131)
  t840 = extract<15:8>(v20131)
  t841 = extract<63:56>(v20135)
  t842 = extract<55:48>(v20135)
  t843 = extract<47:40>(v20135)
  t844 = extract<39:32>(v20135)
  t845 = extract<31:24>(v20135)
  t846 = extract<23:16>(v20135)
  t847 = extract<15:8>(v20135)
  t848 = extract<63:56>(v20151)
  t849 = extract<55:48>(v20151)
  t850 = extract<47:40>(v20151)
  t851 = extract<39:32>(v20151)
  t852 = extract<31:24>(v20151)
  t853 = extract<23:16>(v20151)
  t854 = extract<15:8>(v20151)
  t855 = extract<63:56>(v20109)
  t856 = extract<55:48>(v20109)
  t857 = extract<47:40>(v20109)
  t858 = extract<39:32>(v20109)
  t859 = extract<31:24>(v20109)
  t860 = extract<23:16>(v20109)
  t861 = extract<15:8>(v20109)
  t862 = extract<63:56>(v20143)
  t863 = extract<55:48>(v20143)
  t864 = extract<47:40>(v20143)
  t865 = extract<39:32>(v20143)
  t866 = extract<31:24>(v20143)
  t867 = extract<23:16>(v20143)
  t868 = extract<15:8>(v20143)
  t869 = extract<7:0>(v20420)
  t870 = (0x2 * extract<7:0>(v20420))
  t871 = (0x3 * extract<7:0>(v20420))
  t872 = (0x4 * extract<7:0>(v20420))
  t873 = (0x5 * extract<7:0>(v20420))
  t874 = (0x6 * extract<7:0>(v20420))
  t875 = (0x7 * extract<7:0>(v20420))
  t876 = (0x8 * extract<7:0>(v20420))
  t877 = (0x9 * extract<7:0>(v20420))
  t878 = (0xa * extract<7:0>(v20420))
  t879 = (0xb * extract<7:0>(v20420))
  t880 = (0xc * extract<7:0>(v20420))
  t881 = (0xd * extract<7:0>(v20420))
  t882 = (0xe * extract<7:0>(v20420))
  t883 = (0xf * extract<7:0>(v20420))
  t884 = (0x10 * extract<7:0>(v20420))
  t885 = (0x11 * extract<7:0>(v20420))
  t886 = (0x12 * extract<7:0>(v20420))
  t887 = (0x13 * extract<7:0>(v20420))
  t888 = (0x14 * extract<7:0>(v20420))
  t889 = (0x15 * extract<7:0>(v20420))
  t890 = (0x16 * extract<7:0>(v20420))
  t891 = (0x17 * extract<7:0>(v20420))
  t892 = (0x18 * extract<7:0>(v20420))
  t893 = (0x19 * extract<7:0>(v20420))
  t894 = (0x1a * extract<7:0>(v20420))
  t895 = (0x1b * extract<7:0>(v20420))
  t896 = (0x1c * extract<7:0>(v20420))
  t897 = (0x1d * extract<7:0>(v20420))
  t898 = (0x1e * extract<7:0>(v20420))
  t899 = (0x1f * extract<7:0>(v20420))
  t900 = (0x20 * extract<7:0>(v20420))
  t901 = (0x21 * extract<7:0>(v20420))
  t902 = (0x22 * extract<7:0>(v20420))
  t903 = (0x23 * extract<7:0>(v20420))
  t904 = (0x24 * extract<7:0>(v20420))
  t905 = (0x25 * extract<7:0>(v20420))
  t906 = (0x26 * extract<7:0>(v20420))
  t907 = (0x27 * extract<7:0>(v20420))
  t908 = (0x28 * extract<7:0>(v20420))
  t909 = (0x29 * extract<7:0>(v20420))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b091dc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805aa91f: mov rbp, rsp
    rbp = v2770;

    // 0x1805aa929: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1805aa931: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1805aa940: sub r10, rsi
    r10 = v2796;

    // 0x1805aa996: setb bl
    rbx = t1;

    // 0x1805aa9a6: mov rdi, rsi
    rdi = v2792;

    // 0x1805aa9a9: xor rdi, rdx
    rdi = v2901;

    // 0x1805aa9b0: mov rax, rdi
    rax = v2912;

    // 0x1805aa9c2: mov r8, rdi
    r8 = v2912;

    // 0x1805aa9d0: xor r8, rdi
    r8 = v2912;

    // 0x1805aa9d7: mov r9, r8
    r9 = v2969;

    // 0x1805aa9e4: mov rdi, rsi
    rdi = v2792;

    // 0x1805aa9e7: xor rdi, rdx
    rdi = v2975;

    // 0x1805aa9ee: mov rax, rdi
    rax = v2986;

    // 0x1805aa9f5: mov r8, rdi
    r8 = v2986;

    // 0x1805aaa03: xor r8, rdi
    r8 = v2986;

    // 0x1805aaa0d: mov r11, r9
    r11 = v2973;

    // 0x1805aaa27: mov r8, rsi
    r8 = v2792;

    // 0x1805aaa2a: xor r8, rdx
    r8 = v3048;

    // 0x1805aaa31: mov rax, r8
    rax = v3059;

    // 0x1805aaa38: mov r9, r8
    r9 = v3059;

    // 0x1805aaa4a: xor r9, r8
    r9 = v3059;

    // 0x1805aaa7e: imul r10, rcx
    r10 = v2798;

    // 0x1805aaa94: mov r8, rsi
    r8 = v2792;

    // 0x1805aaa97: xor r8, rdi
    r8 = v3187;

    // 0x1805aaa9e: mov rax, r8
    rax = v3198;

    // 0x1805aaaa5: mov r9, r8
    r9 = v3198;

    // 0x1805aaab3: xor r9, r8
    r9 = v3198;

    // 0x1805aaae9: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805aab03: mov rax, rsi
    rax = v2792;

    // 0x1805aab06: mov r11, rsi
    r11 = v2792;

    // 0x1805aab23: or rcx, rdi
    rcx = v3319;

    // 0x1805aab29: mov rax, rsi
    rax = v2792;

    // 0x1805aab45: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1805aab50: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x1805aab5c: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x1805aab68: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x1805aab74: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x1805aab83: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1805aab92: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1805aaba1: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1805aabb0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1805aabbc: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1805aabcb: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1805aac0b: add rcx, rsi
    rcx = v3625;

    // 0x1805aac16: sub rdi, rax
    rdi = t2;

    // 0x1805aac2d: add rsi, rdi
    rsi = t3;

    // 0x1805aac30: sub rsi, rcx
    rsi = v3673;

    // 0x1805aac3d: add r9, rsi
    r9 = t4;

    // 0x1805aac40: add rcx, rax
    rcx = v3623;

    // 0x1805aac47: mov rdx, r11
    rdx = v3328;

    // 0x1805aac58: mov r8, r13
    r8 = v2794;

    // 0x1805aac65: mov rcx, r13
    rcx = v3735;

    // 0x1805aac82: mov r14, r11
    r14 = v3328;

    // 0x1805aac85: xor r14, rbx
    r14 = v3757;

    // 0x1805aac8c: mov rsi, r14
    rsi = v3768;

    // 0x1805aac9a: mov r11, r14
    r11 = v3768;

    // 0x1805aacb4: mov r15, rdx
    r15 = v3711;

    // 0x1805aacb7: xor r15, r14
    r15 = v3825;

    // 0x1805aacbe: mov rsi, r15
    rsi = v3836;

    // 0x1805aacc5: mov rdi, r15
    rdi = v3836;

    // 0x1805aacea: mov r14, rdx
    r14 = v3711;

    // 0x1805aacf1: xor r14, rbx
    r14 = v3891;

    // 0x1805aacf8: mov rsi, r14
    rsi = v3913;

    // 0x1805aacff: mov r15, r14
    r15 = v3913;

    // 0x1805aad4c: xor rdx, r11
    rdx = v4013;

    // 0x1805aad53: mov rsi, rdx
    rsi = v4022;

    // 0x1805aad5a: mov r15, rdx
    r15 = v4022;

    // 0x1805aada4: add rcx, r10
    rcx = v4106;

    // 0x1805aadb4: mov rsi, r13
    rsi = v3735;

    // 0x1805aadca: mov rsi, rax
    rsi = v4094;

    // 0x1805aadde: add rax, r10
    rax = v4167;

    // 0x1805aadee: mov r9, r13
    r9 = v3735;

    // 0x1805aae15: add r9, r11
    r9 = v4226;

    // 0x1805aae25: mov r10, r13
    r10 = v3735;

    // 0x1805aae4c: add r10, rbx
    r10 = v4285;

    // 0x1805aae60: mov r11, r13
    r11 = v3735;

    // 0x1805aae87: add r11, r14
    r11 = v4355;

    // 0x1805aaebf: add rbx, r15
    rbx = v4412;

    // 0x1805aaec2: mov r8, qword ptr [rbp - 0x90]
    r8 = v2853;

    // 0x1805aaee1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3711;

    // 0x1805aaf03: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3330;

    // 0x1805aaf0b: mov r13, r12
    r13 = v4512;

    // 0x1805aaf12: or r14, r13
    r14 = v4475;

    // 0x1805aaf46: add r14, r15
    r14 = v4574;

    // 0x1805aaf51: mov r15, rsi
    r15 = v4469;

    // 0x1805aaf5e: sub r12, rsi
    r12 = v4604;

    // 0x1805aaf65: sub r15, r14
    r15 = v4596;

    // 0x1805aaf68: add r15, r12
    r15 = v4618;

    // 0x1805aaf75: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3726;

    // 0x1805aaf7c: sub r12, rsi
    r12 = v4638;

    // 0x1805aaf8c: mov r12, rdx
    r12 = v4572;

    // 0x1805aafce: add r14, rdx
    r14 = v4572;

    // 0x1805aafd9: mov rbx, r8
    rbx = v4443;

    // 0x1805aafdc: add r13, rsi
    r13 = v4469;

    // 0x1805aaff8: mov rax, qword ptr [rbp - 0x40]
    rax = v3330;

    // 0x1805aaffe: mov rdx, rax
    rdx = v4810;

    // 0x1805ab005: or r8, rdx
    r8 = v4784;

    // 0x1805ab029: or r8, rax
    r8 = v4860;

    // 0x1805ab033: mov rax, r12
    rax = v4663;

    // 0x1805ab039: imul rax, qword ptr [rbp - 0xb0]
    rax = v4896;

    // 0x1805ab045: mov r10, rdi
    r10 = v4636;

    // 0x1805ab066: mov rax, rsi
    rax = v4469;

    // 0x1805ab070: mov r14, rsi
    r14 = v4469;

    // 0x1805ab07b: mov r9, rsi
    r9 = v4469;

    // 0x1805ab08f: or rcx, rax
    rcx = v4984;

    // 0x1805ab099: mov rax, rsi
    rax = v5023;

    // 0x1805ab0a2: mov r13, qword ptr [rbp - 0x68]
    r13 = v4087;

    // 0x1805ab0aa: add rax, rcx
    rax = v5035;

    // 0x1805ab0de: or rcx, rax
    rcx = v5098;

    // 0x1805ab0e1: mov rax, rsi
    rax = v5023;

    // 0x1805ab0ee: add rax, rcx
    rax = v5158;

    // 0x1805ab0f1: mov rsi, rax
    rsi = v5170;

    // 0x1805ab0f4: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4678;

    // 0x1805ab0fe: mov rax, qword ptr [rbp - 0x128]
    rax = v4665;

    // 0x1805ab112: mov rdx, rcx
    rdx = v5180;

    // 0x1805ab115: mov r10, rax
    r10 = v5184;

    // 0x1805ab133: mov r9, rdx
    r9 = v5206;

    // 0x1805ab1ed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3711;

    // 0x1805ab210: or rcx, rax
    rcx = v5552;

    // 0x1805ab22b: add rax, rcx
    rax = v5603;

    // 0x1805ab22e: mov r8, rax
    r8 = v5615;

    // 0x1805ab231: mov rax, rsi
    rax = v5546;

    // 0x1805ab24d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3726;

    // 0x1805ab269: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4691;

    // 0x1805ab282: mov r14, qword ptr [rbp - 0x90]
    r14 = v2853;

    // 0x1805ab296: mov r9, rdx
    r9 = v5713;

    // 0x1805ab34d: mov r8, qword ptr [rbp - 0x30]
    r8 = v3711;

    // 0x1805ab362: mov r13, qword ptr [rbp - 8]
    r13 = v4953;

    // 0x1805ab369: mov r10, qword ptr [rbp - 0x40]
    r10 = v4973;

    // 0x1805ab377: or rcx, rax
    rcx = v6080;

    // 0x1805ab393: add rax, rcx
    rax = v6135;

    // 0x1805ab396: mov r9, rax
    r9 = v6147;

    // 0x1805ab399: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4717;

    // 0x1805ab3a2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4704;

    // 0x1805ab3b0: mov rbx, rsi
    rbx = v6157;

    // 0x1805ab3b3: mov rdi, rcx
    rdi = v6161;

    // 0x1805ab3c6: mov r11, rdx
    r11 = v6205;

    // 0x1805ab48c: or rcx, rax
    rcx = v6499;

    // 0x1805ab4a8: add rax, rcx
    rax = v6550;

    // 0x1805ab4ab: mov rbx, rax
    rbx = v6562;

    // 0x1805ab4b8: mov r13, qword ptr [rbp - 0x60]
    r13 = v3726;

    // 0x1805ab4cc: mov rax, qword ptr [rbp - 0x100]
    rax = v3503;

    // 0x1805ab4d3: shr rax, 2
    rax = t5;

    // 0x1805ab4d7: mov eax, eax
    rax = t6;

    // 0x1805ab4d9: imul rcx, rax
    rcx = t7;

    // 0x1805ab4dd: mov rax, qword ptr [rbp - 0x120]
    rax = v4730;

    // 0x1805ab4ef: lea edx, [rax + rcx]
    rdx = t8;

    // 0x1805ab4f2: mov r9, rax
    r9 = v6609;

    // 0x1805ab4f5: mov r11d, edx
    r11 = t8;

    // 0x1805ab4f8: sub edx, edi
    rdx = t8;

    // 0x1805ab4fa: sub edx, edi
    rdx = t8;

    // 0x1805ab509: mov rax, rcx
    rax = v6605;

    // 0x1805ab50c: mov r10d, eax
    r10 = t9;

    // 0x1805ab50f: shr r10d, 0x15
    r10 = t10;

    // 0x1805ab51e: mov rdi, rcx
    rdi = v6605;

    // 0x1805ab528: shr ecx, 0x14
    rcx = t11;

    // 0x1805ab536: lea ecx, [rsi + r10]
    rcx = t10;

    // 0x1805ab53a: sub ecx, eax
    rcx = t10;

    // 0x1805ab54d: mov eax, edi
    rax = t12;

    // 0x1805ab54f: and eax, r12d
    rax = t13;

    // 0x1805ab558: and r11d, r12d
    r11 = t14;

    // 0x1805ab55b: mov eax, edx
    rax = t8;

    // 0x1805ab55d: and eax, r12d
    rax = t15;

    // 0x1805ab560: mov r9d, edx
    r9 = t8;

    // 0x1805ab563: and r9d, 0xd00f7
    r9 = t16;

    // 0x1805ab56a: add r9d, r9d
    r9 = t17;

    // 0x1805ab56d: lea r14d, [rdx + 0x1d00f7]
    r14 = t18;

    // 0x1805ab574: and r14d, r12d
    r14 = t19;

    // 0x1805ab577: neg r9d
    r9 = t20;

    // 0x1805ab57d: mov rdi, rcx
    rdi = v6742;

    // 0x1805ab580: adc di, 0
    rdi = t21;

    // 0x1805ab584: add r9d, edx
    r9 = t22;

    // 0x1805ab587: add r9d, 0x1d00f7
    r9 = t23;

    // 0x1805ab58e: mov edx, eax
    rdx = t15;

    // 0x1805ab590: shr edx, 0x14
    rdx = t24;

    // 0x1805ab596: sbb di, 0
    rdi = t21;

    // 0x1805ab59a: lea ecx, [rdx + rdi*2]
    rcx = t25;

    // 0x1805ab59d: and ecx, 0x783
    rcx = t26;

    // 0x1805ab5a3: and r9d, r12d
    r9 = t27;

    // 0x1805ab5b0: adc cx, 0
    rcx = t28;

    // 0x1805ab5b4: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4930;

    // 0x1805ab5bb: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4876;

    // 0x1805ab5c2: mov r8, qword ptr [rbp - 0x18]
    r8 = v4904;

    // 0x1805ab5ce: adc di, 0
    rdi = t29;

    // 0x1805ab5d2: sub edi, ecx
    rdi = t30;

    // 0x1805ab5d4: mov rdx, rdi
    rdx = v6985;

    // 0x1805ab5e4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3542;

    // 0x1805ab5e8: mov rcx, rdi
    rcx = v7004;

    // 0x1805ab5f2: sub rcx, r12
    rcx = t31;

    // 0x1805ab5f5: add rcx, rax
    rcx = t32;

    // 0x1805ab602: add rax, rcx
    rax = t33;

    // 0x1805ab605: shl edx, 0x15
    rdx = t34;

    // 0x1805ab617: add rax, r12
    rax = v7008;

    // 0x1805ab61a: mov rdx, rax
    rdx = v7059;

    // 0x1805ab624: mov r8, qword ptr [rbp - 0x30]
    r8 = v3711;

    // 0x1805ab63d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4973;

    // 0x1805ab648: or rcx, rax
    rcx = v7086;

    // 0x1805ab652: mov rax, r9
    rax = v7125;

    // 0x1805ab65b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4087;

    // 0x1805ab663: add rax, rcx
    rax = v7137;

    // 0x1805ab677: sub rax, r8
    rax = v7172;

    // 0x1805ab69b: add rax, rdi
    rax = t35;

    // 0x1805ab69e: mov rcx, r12
    rcx = v7008;

    // 0x1805ab6a1: sub rcx, rax
    rcx = t36;

    // 0x1805ab6ae: add rdx, rcx
    rdx = t37;

    // 0x1805ab6b1: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v7237;

    // 0x1805ab6b9: add rdx, rax
    rdx = t38;

    // 0x1805ab6d0: mov rcx, r9
    rcx = v7125;

    // 0x1805ab6d3: sub rcx, qword ptr [rbp - 0x1a0]
    rcx = t39;

    // 0x1805ab6e1: sub rcx, rax
    rcx = t40;

    // 0x1805ab6ee: add rdx, rcx
    rdx = t41;

    // 0x1805ab6f1: add rax, qword ptr [rbp - 0x190]
    rax = t42;

    // 0x1805ab702: add rcx, rax
    rcx = t43;

    // 0x1805ab709: add rcx, rdx
    rcx = v7326;

    // 0x1805ab713: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4691;

    // 0x1805ab71a: mov r9, qword ptr [rbp - 0x130]
    r9 = v4678;

    // 0x1805ab725: mov r12, qword ptr [rbp - 0x128]
    r12 = v4665;

    // 0x1805ab72c: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4717;

    // 0x1805ab739: mov r8, qword ptr [rbp - 0x120]
    r8 = v4730;

    // 0x1805ab740: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4704;

    // 0x1805ab756: mov rax, r9
    rax = v7359;

    // 0x1805ab792: mov rdx, r12
    rdx = v7363;

    // 0x1805ab7c9: mov rsi, qword ptr [rbp - 0x188]
    rsi = v6605;

    // 0x1805ab7d0: lea edx, [rcx + rsi]
    rdx = t44;

    // 0x1805ab7d5: sub edx, ebx
    rdx = t44;

    // 0x1805ab7d9: sub edx, eax
    rdx = t44;

    // 0x1805ab7e7: sub edx, r12d
    rdx = t44;

    // 0x1805ab7f1: mov rax, qword ptr [rbp - 0x180]
    rax = v5703;

    // 0x1805ab7f8: lea esi, [rdx + rax]
    rsi = t44;

    // 0x1805ab7fb: sub esi, ecx
    rsi = t44;

    // 0x1805ab7fd: mov r12d, edx
    r12 = t44;

    // 0x1805ab800: sub edx, ecx
    rdx = t44;

    // 0x1805ab802: mov r14d, edx
    r14 = t44;

    // 0x1805ab809: mov r9d, esi
    r9 = t44;

    // 0x1805ab80c: sub esi, edx
    rsi = t44;

    // 0x1805ab813: mov ecx, esi
    rcx = t44;

    // 0x1805ab815: and ecx, eax
    rcx = t45;

    // 0x1805ab817: mov edx, esi
    rdx = t44;

    // 0x1805ab819: add esi, eax
    rsi = t46;

    // 0x1805ab81b: add ecx, ecx
    rcx = t47;

    // 0x1805ab81d: mov edi, esi
    rdi = t46;

    // 0x1805ab81f: sub esi, ecx
    rsi = t48;

    // 0x1805ab830: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6656;

    // 0x1805ab83d: mov rax, qword ptr [rbp - 0x90]
    rax = v2853;

    // 0x1805ab844: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7151;

    // 0x1805ab850: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7189;

    // 0x1805ab85b: add rcx, qword ptr [rbp - 0x30]
    rcx = v3711;

    // 0x1805ab866: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7338;

    // 0x1805ab887: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7437;

    // 0x1805ab899: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7482;

    // 0x1805ab8a6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7579;

    // 0x1805ab8b3: mov rcx, qword ptr [rbp - 8]
    rcx = v7622;

    // 0x1805ab8cd: and r9d, eax
    r9 = t49;

    // 0x1805ab8d7: and r12d, eax
    r12 = t50;

    // 0x1805ab8e1: and r14d, eax
    r14 = t51;

    // 0x1805ab8eb: and edx, eax
    rdx = t52;

    // 0x1805ab8f0: and edi, eax
    rdi = t53;

    // 0x1805ab8f8: mov rax, qword ptr [rbp - 0x38]
    rax = v5852;

    // 0x1805ab902: mov rdx, rbx
    rdx = v7841;

    // 0x1805ab905: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6205;

    // 0x1805ab93d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5057;

    // 0x1805ab947: add r10d, ebx
    r10 = t10;

    // 0x1805ab94a: add r10d, r15d
    r10 = t10;

    // 0x1805ab94d: add r10d, ecx
    r10 = t10;

    // 0x1805ab952: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7923;

    // 0x1805ab975: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5467;

    // 0x1805ab97c: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v5528;

    // 0x1805ab9a5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7952;

    // 0x1805ab9ca: mov r14, qword ptr [rbp - 0x78]
    r14 = v7984;

    // 0x1805ab9da: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8145;

    // 0x1805aba09: mov rsi, qword ptr [rbp - 8]
    rsi = v8016;

    // 0x1805aba28: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v5228;

    // 0x1805aba39: mov rdi, r14
    rdi = v8457;

    // 0x1805aba44: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8168;

    // 0x1805aba7f: mov r14d, dword ptr [rbp - 0x14c]
    r14 = t50;

    // 0x1805abaa3: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5359;

    // 0x1805abaaf: mov rax, qword ptr [rbp - 8]
    rax = v8016;

    // 0x1805abb09: mov rax, qword ptr [rbp - 0xf0]
    rax = v8046;

    // 0x1805abb61: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5883;

    // 0x1805abb6a: add edx, r10d
    rdx = t10;

    // 0x1805abb6d: add edx, r11d
    rdx = t10;

    // 0x1805abb70: sub edx, edi
    rdx = t10;

    // 0x1805abb72: add edx, r9d
    rdx = t10;

    // 0x1805abb7c: sub edx, r9d
    rdx = t10;

    // 0x1805abb7f: sub edx, r13d
    rdx = t10;

    // 0x1805abb82: sub edx, ebx
    rdx = t10;

    // 0x1805abb84: add edx, esi
    rdx = t10;

    // 0x1805abb8b: sub edx, ecx
    rdx = t10;

    // 0x1805abb8d: sub edx, r14d
    rdx = t10;

    // 0x1805abb93: add edx, edi
    rdx = t10;

    // 0x1805abb95: sub edx, r8d
    rdx = t10;

    // 0x1805abb98: sub edx, r12d
    rdx = t10;

    // 0x1805abb9e: mov r15, rdx
    r15 = v9218;

    // 0x1805abba1: mov eax, dword ptr [rbp - 0x94]
    rax = t49;

    // 0x1805abba7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8095;

    // 0x1805abbb0: mov r8, rdx
    r8 = v9232;

    // 0x1805abbb3: adc r15w, 0
    r15 = t54;

    // 0x1805abbb8: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v5998;

    // 0x1805abbbf: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v6056;

    // 0x1805abbd5: sbb r15w, ax
    r15 = t54;

    // 0x1805abbd9: mov r13, qword ptr [rbp - 0x1e0]
    r13 = v5755;

    // 0x1805abbec: sub r10d, dword ptr [rbp - 0x44]
    r10 = t10;

    // 0x1805abbf0: add r10d, r11d
    r10 = t10;

    // 0x1805abbf3: sub r10d, dword ptr [rbp - 0x70]
    r10 = t10;

    // 0x1805abbf7: add r10d, dword ptr [rbp - 0x4c]
    r10 = t10;

    // 0x1805abbfb: sub r10d, r9d
    r10 = t10;

    // 0x1805abbfe: sub r10d, dword ptr [rbp - 0x18]
    r10 = t10;

    // 0x1805abc02: sub r10d, dword ptr [rbp - 0x38]
    r10 = t10;

    // 0x1805abc06: add r10d, ebx
    r10 = t10;

    // 0x1805abc09: sub r10d, ecx
    r10 = t10;

    // 0x1805abc0c: sub r10d, r14d
    r10 = t10;

    // 0x1805abc0f: add r10d, edi
    r10 = t10;

    // 0x1805abc12: sub r10d, dword ptr [rbp - 0x28]
    r10 = t10;

    // 0x1805abc16: sub r10d, esi
    r10 = t10;

    // 0x1805abc19: sub r10d, eax
    r10 = t10;

    // 0x1805abc1f: sub r15d, eax
    r15 = t55;

    // 0x1805abc22: sub r10d, eax
    r10 = t10;

    // 0x1805abc25: mov rax, r8
    rax = v9242;

    // 0x1805abc28: shr eax, 0x14
    rax = t56;

    // 0x1805abc2b: lea eax, [rax + r10*2]
    rax = t57;

    // 0x1805abc35: sub r15d, eax
    r15 = t55;

    // 0x1805abc38: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7811;

    // 0x1805abc44: and edx, eax
    rdx = t58;

    // 0x1805abc4d: mov eax, r15d
    rax = t55;

    // 0x1805abc50: and eax, 0xe1
    rax = t59;

    // 0x1805abc57: mov esi, dword ptr [rbp - 0x98]
    rsi = t53;

    // 0x1805abc5f: seta cl
    rcx = t60;

    // 0x1805abc65: lea eax, [rcx + rax*2]
    rax = t61;

    // 0x1805abc68: adc r15w, 0
    r15 = t62;

    // 0x1805abc6d: sub r15d, eax
    r15 = t63;

    // 0x1805abc7a: mov r10, qword ptr [rbp - 0x60]
    r10 = v3726;

    // 0x1805abc81: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v7279;

    // 0x1805abc88: sub rdx, rcx
    rdx = t64;

    // 0x1805abc95: add rax, rdx
    rax = t65;

    // 0x1805abc98: add rcx, qword ptr [rbp - 0x190]
    rcx = t66;

    // 0x1805abca9: add r9, rcx
    r9 = t67;

    // 0x1805abcb6: mov r12, qword ptr [rbp - 0x30]
    r12 = v3711;

    // 0x1805abcba: mov rdi, r12
    rdi = v9591;

    // 0x1805abcbd: xor rdi, rdx
    rdi = v9589;

    // 0x1805abcc4: mov rsi, rdi
    rsi = v9602;

    // 0x1805abccb: mov r8, rdi
    r8 = v9602;

    // 0x1805abcce: mov cl, byte ptr [rbp - 9]
    rcx = t68;

    // 0x1805abcde: add r9, rax
    r9 = v9581;

    // 0x1805abce1: xor r8, rdi
    r8 = v9602;

    // 0x1805abcf3: shl r15d, 0x15
    r15 = t69;

    // 0x1805abd0a: mov rdx, r10
    rdx = v9542;

    // 0x1805abd40: mov rcx, r10
    rcx = v9542;

    // 0x1805abd51: mov r8, r12
    r8 = v9591;

    // 0x1805abd54: xor r8, r10
    r8 = v9771;

    // 0x1805abd5b: mov rsi, r8
    rsi = v9782;

    // 0x1805abd64: mov r14, rcx
    r14 = v9767;

    // 0x1805abd6d: mov r9, r8
    r9 = v9782;

    // 0x1805abd87: mov rbx, r12
    rbx = v9591;

    // 0x1805abd8a: xor rbx, r11
    rbx = v9841;

    // 0x1805abd91: mov rsi, rbx
    rsi = v9852;

    // 0x1805abd98: mov r8, rbx
    r8 = v9852;

    // 0x1805abdbd: mov r11, r12
    r11 = v9591;

    // 0x1805abdc0: xor r11, r10
    r11 = v9907;

    // 0x1805abdc7: mov rsi, r11
    rsi = v9918;

    // 0x1805abdce: mov rbx, r11
    rbx = v9918;

    // 0x1805abe13: sub r11, rax
    r11 = v10007;

    // 0x1805abe16: imul r11, r8
    r11 = v10009;

    // 0x1805abe2a: mov r10, r12
    r10 = v9591;

    // 0x1805abe2d: xor r10, r8
    r10 = v10030;

    // 0x1805abe34: mov rsi, r10
    rsi = v10041;

    // 0x1805abe3b: mov r14, r10
    r14 = v10041;

    // 0x1805abe48: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v6419;

    // 0x1805abe4f: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v6477;

    // 0x1805abe65: mov rsi, qword ptr [rbp - 0x208]
    rsi = v6274;

    // 0x1805abe99: mov r14, rsi
    r14 = v10146;

    // 0x1805abeaa: mov r8, r12
    r8 = v9591;

    // 0x1805abead: xor r8, rdi
    r8 = v10166;

    // 0x1805abeb4: mov rsi, r8
    rsi = v10177;

    // 0x1805abebb: mov rbx, r8
    rbx = v10177;

    // 0x1805abed2: add r11, rax
    r11 = v10017;

    // 0x1805abeef: mov r9, r12
    r9 = v9591;

    // 0x1805abef2: xor r9, r8
    r9 = v10254;

    // 0x1805abef9: mov rsi, r9
    rsi = v10265;

    // 0x1805abf00: mov r10, qword ptr [rbp - 0x60]
    r10 = v3726;

    // 0x1805abf0d: mov rdi, r9
    rdi = v10265;

    // 0x1805abf1e: add r15, r11
    r15 = v10228;

    // 0x1805abf32: mov r9, r12
    r9 = v9591;

    // 0x1805abf35: xor r9, r8
    r9 = v10340;

    // 0x1805abf3c: mov rsi, r9
    rsi = v10351;

    // 0x1805abf43: mov rbx, r9
    rbx = v10351;

    // 0x1805abf71: mov r9, r12
    r9 = v9591;

    // 0x1805abf74: xor r9, rdi
    r9 = v10411;

    // 0x1805abf7b: mov rsi, r9
    rsi = v10422;

    // 0x1805abf82: mov r11, r9
    r11 = v10422;

    // 0x1805abfa6: mov rax, qword ptr [rbp - 0x88]
    rax = v2872;

    // 0x1805abfce: mov rcx, qword ptr [rbp - 0x200]
    rcx = v6923;

    // 0x1805abfd5: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v7037;

    // 0x1805abfdc: lea r8d, [rsi + rcx - 0x7e00000]
    r8 = t70;

    // 0x1805abff2: mov rdi, r12
    rdi = v9591;

    // 0x1805abff5: mov r11, r12
    r11 = v9591;

    // 0x1805abff8: xor r11, r9
    r11 = v10536;

    // 0x1805abfff: mov rsi, r11
    rsi = v10549;

    // 0x1805ac006: mov r12, r11
    r12 = v10549;

    // 0x1805ac013: mov rcx, qword ptr [rbp - 0x210]
    rcx = v6750;

    // 0x1805ac047: mov r12, rdi
    r12 = v10538;

    // 0x1805ac04a: xor r12, r8
    r12 = v10635;

    // 0x1805ac051: mov rsi, r12
    rsi = v10646;

    // 0x1805ac058: mov rdi, r12
    rdi = v10646;

    // 0x1805ac06b: mov r11, rax
    r11 = v10681;

    // 0x1805ac083: mov r8, rdi
    r8 = v10712;

    // 0x1805ac089: sub r8, r10
    r8 = v10732;

    // 0x1805ac096: mov rax, qword ptr [rbp - 0x110]
    rax = v4704;

    // 0x1805ac09d: mov r12, rax
    r12 = v10750;

    // 0x1805ac0a0: xor r12, rdi
    r12 = v10748;

    // 0x1805ac0a7: mov rdx, r12
    rdx = v10761;

    // 0x1805ac0ae: mov rbx, r12
    rbx = v10761;

    // 0x1805ac0d7: mov rdx, rax
    rdx = v10750;

    // 0x1805ac0da: xor rdx, r13
    rdx = v10806;

    // 0x1805ac0e1: mov r14, rdx
    r14 = v10817;

    // 0x1805ac0e8: mov r8, rdx
    r8 = v10817;

    // 0x1805ac112: mov r14, rax
    r14 = v10750;

    // 0x1805ac115: xor r14, rdi
    r14 = v10879;

    // 0x1805ac11c: mov rdx, r14
    rdx = v10890;

    // 0x1805ac123: mov r12, r14
    r12 = v10890;

    // 0x1805ac16c: mov rcx, rax
    rcx = v10750;

    // 0x1805ac16f: xor rcx, rdi
    rcx = v10983;

    // 0x1805ac176: mov rdx, rcx
    rdx = v10994;

    // 0x1805ac17d: mov rax, rcx
    rax = v10994;

    // 0x1805ac180: mov r12, rcx
    r12 = v10994;

    // 0x1805ac18e: mov rcx, qword ptr [rbp - 0x218]
    rcx = v7059;

    // 0x1805ac195: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7853;

    // 0x1805ac199: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7874;

    // 0x1805ac1c6: mov rax, qword ptr [rbp - 0x90]
    rax = v2853;

    // 0x1805ac1cf: mov r13, qword ptr [rbp - 0x68]
    r13 = v4087;

    // 0x1805ac1e0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3711;

    // 0x1805ac1e4: xor rdi, rax
    rdi = v11114;

    // 0x1805ac1eb: mov rdx, rdi
    rdx = v11125;

    // 0x1805ac1f2: mov r14, rdi
    r14 = v11125;

    // 0x1805ac212: add rax, r15
    rax = v10321;

    // 0x1805ac218: sub r14, r10
    r14 = v11186;

    // 0x1805ac21b: sub r14, rsi
    r14 = v11194;

    // 0x1805ac22f: sub r14, rcx
    r14 = v11202;

    // 0x1805ac246: add rax, rcx
    rax = v11242;

    // 0x1805ac25e: add rcx, rdx
    rcx = v11260;

    // 0x1805ac268: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5703;

    // 0x1805ac26f: mov r11, qword ptr [rbp - 0x118]
    r11 = v4691;

    // 0x1805ac276: add rcx, r11
    rcx = v11304;

    // 0x1805ac279: mov rdx, qword ptr [rbp - 0x230]
    rdx = v5715;

    // 0x1805ac280: add rdx, rdx
    rdx = v11314;

    // 0x1805ac283: mov rax, rcx
    rax = v11306;

    // 0x1805ac286: mov r14, rcx
    r14 = v11306;

    // 0x1805ac289: sub rax, rdx
    rax = v11324;

    // 0x1805ac28c: mov r15, qword ptr [rbp - 0x60]
    r15 = v3726;

    // 0x1805ac2a1: add rcx, rcx
    rcx = v11355;

    // 0x1805ac2a7: add rcx, rax
    rcx = v11328;

    // 0x1805ac2b8: mov rdi, rax
    rdi = v11328;

    // 0x1805ac2ea: mov rsi, qword ptr [rbp - 0x220]
    rsi = v7249;

    // 0x1805ac305: or rax, rcx
    rax = v11431;

    // 0x1805ac310: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10970;

    // 0x1805ac316: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2823;

    // 0x1805ac31d: or rsi, r13
    rsi = v11549;

    // 0x1805ac320: or rsi, rdx
    rsi = v11551;

    // 0x1805ac32a: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3464;

    // 0x1805ac331: sub rcx, rax
    rcx = t71;

    // 0x1805ac334: imul rcx, rsi
    rcx = v11578;

    // 0x1805ac338: add rcx, rax
    rcx = t72;

    // 0x1805ac342: mov rdx, r15
    rdx = v11336;

    // 0x1805ac34c: mov r13, qword ptr [rbp - 0x260]
    r13 = v3477;

    // 0x1805ac353: mov rcx, qword ptr [rbp - 0x258]
    rcx = v3555;

    // 0x1805ac35a: sub r13, rcx
    r13 = t73;

    // 0x1805ac365: mov rax, qword ptr [rbp - 0x88]
    rax = v10681;

    // 0x1805ac36c: or r11, rax
    r11 = v11636;

    // 0x1805ac36f: imul r13, r11
    r13 = v11626;

    // 0x1805ac373: add r13, rcx
    r13 = t74;

    // 0x1805ac390: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3516;

    // 0x1805ac397: mov r10, rsi
    r10 = v11683;

    // 0x1805ac39a: sub r10, r13
    r10 = t75;

    // 0x1805ac3a7: mov r12, qword ptr [rbp - 0x30]
    r12 = v3711;

    // 0x1805ac3ab: mov r15, r12
    r15 = v11697;

    // 0x1805ac3ae: xor r15, rdi
    r15 = v11695;

    // 0x1805ac3b5: mov rdx, r15
    rdx = v11708;

    // 0x1805ac3bc: mov r8, r15
    r8 = v11708;

    // 0x1805ac3ca: add r14, r10
    r14 = t76;

    // 0x1805ac3da: mov rcx, r12
    rcx = v11697;

    // 0x1805ac3dd: xor rcx, r10
    rcx = v11756;

    // 0x1805ac3e4: mov rdx, rcx
    rdx = v11767;

    // 0x1805ac3eb: mov r15, rcx
    r15 = v11767;

    // 0x1805ac3ee: mov r12, rcx
    r12 = v11767;

    // 0x1805ac428: mov rcx, rdx
    rcx = v11835;

    // 0x1805ac438: lea rdi, [rdx + rsi]
    rdi = t77;

    // 0x1805ac43c: and rdi, r9
    rdi = t78;

    // 0x1805ac43f: shr rsi, 0x21
    rsi = t79;

    // 0x1805ac44a: adc edx, esi
    rdx = t80;

    // 0x1805ac44c: shl rdx, 0x21
    rdx = t81;

    // 0x1805ac450: sub rdi, r13
    rdi = t82;

    // 0x1805ac453: add rdi, rdx
    rdi = t83;

    // 0x1805ac456: sub rdi, r14
    rdi = v11913;

    // 0x1805ac459: mov r9, qword ptr [rbp - 0x68]
    r9 = v11107;

    // 0x1805ac461: add rdi, r13
    rdi = v11656;

    // 0x1805ac464: add rdi, r14
    rdi = v11935;

    // 0x1805ac471: mov r10, qword ptr [rbp - 0x60]
    r10 = v3726;

    // 0x1805ac478: mov r8, qword ptr [rbp - 0x268]
    r8 = v3490;

    // 0x1805ac47f: sub rcx, r8
    rcx = t84;

    // 0x1805ac48c: add rdx, rcx
    rdx = t85;

    // 0x1805ac49e: imul rcx, r8
    rcx = t86;

    // 0x1805ac4a2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3451;

    // 0x1805ac4a9: sub rsi, r8
    rsi = t87;

    // 0x1805ac4ac: add r8, rdx
    r8 = v11962;

    // 0x1805ac4af: sub rcx, rdx
    rcx = v11988;

    // 0x1805ac4b2: sub rsi, rdx
    rsi = v11994;

    // 0x1805ac4b9: add r8, rcx
    r8 = v12002;

    // 0x1805ac4bc: sub rsi, rcx
    rsi = v12018;

    // 0x1805ac4bf: mov rax, rbx
    rax = v11098;

    // 0x1805ac4c2: or rax, r9
    rax = v11929;

    // 0x1805ac4cd: add rsi, r8
    rsi = v12030;

    // 0x1805ac4d7: mov rax, r10
    rax = v11953;

    // 0x1805ac4e2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3503;

    // 0x1805ac4e9: mov r8, rsi
    r8 = v12108;

    // 0x1805ac4ec: shr r8, cl
    r8 = t88;

    // 0x1805ac4ef: sub rsi, r8
    rsi = t89;

    // 0x1805ac4f2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v11558;

    // 0x1805ac4f9: imul rsi, rdx
    rsi = v12119;

    // 0x1805ac4fd: add rsi, r8
    rsi = t90;

    // 0x1805ac507: mov ecx, dword ptr [rbp - 0x188]
    rcx = t91;

    // 0x1805ac50d: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4730;

    // 0x1805ac514: add rsi, rcx
    rsi = v12153;

    // 0x1805ac517: mov r8, qword ptr [rbp - 0x228]
    r8 = v6613;

    // 0x1805ac51e: add r8, r8
    r8 = v12165;

    // 0x1805ac521: mov r14, rsi
    r14 = v12157;

    // 0x1805ac524: sub r14, r8
    r14 = v12175;

    // 0x1805ac538: and r8d, r14d
    r8 = t92;

    // 0x1805ac53b: add r8, r8
    r8 = t93;

    // 0x1805ac53e: mov r10, r14
    r10 = v12177;

    // 0x1805ac547: add r14, r15
    r14 = t94;

    // 0x1805ac54a: mov r12, r14
    r12 = v12222;

    // 0x1805ac54d: sub r14, r8
    r14 = t95;

    // 0x1805ac55a: and r10, r13
    r10 = t96;

    // 0x1805ac55d: and r12, r13
    r12 = t97;

    // 0x1805ac566: setb r8b
    r8 = t98;

    // 0x1805ac56a: and r14, r13
    r14 = t99;

    // 0x1805ac573: seta r15b
    r15 = t100;

    // 0x1805ac57a: adc r8d, 0
    r8 = t101;

    // 0x1805ac581: mov rax, qword ptr [rbp - 0xa8]
    rax = v9465;

    // 0x1805ac588: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9677;

    // 0x1805ac58f: lea ecx, [rcx + rax - 0x63e00000]
    rcx = t102;

    // 0x1805ac596: sbb r8d, r15d
    r8 = t103;

    // 0x1805ac599: shl r8, 0x21
    r8 = t104;

    // 0x1805ac59d: or r8, r14
    r8 = t105;

    // 0x1805ac5a0: mov r12, qword ptr [rbp - 0x270]
    r12 = v3529;

    // 0x1805ac5a7: sub r12, r8
    r12 = t106;

    // 0x1805ac5aa: imul r12, rdx
    r12 = v12354;

    // 0x1805ac5ae: add r12, r8
    r12 = t107;

    // 0x1805ac5b1: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4930;

    // 0x1805ac5c1: mov r10, qword ptr [rbp - 0x278]
    r10 = v3568;

    // 0x1805ac5c8: mov r8, r10
    r8 = v12385;

    // 0x1805ac5cb: and r8, 0xffffffffffff0000
    r8 = t108;

    // 0x1805ac5d2: or rsi, r8
    rsi = t109;

    // 0x1805ac5d5: or r11, r9
    r11 = v11645;

    // 0x1805ac5d8: or r11, rbx
    r11 = v12403;

    // 0x1805ac5db: sub r10, rsi
    r10 = t110;

    // 0x1805ac5de: imul r11, r10
    r11 = v12417;

    // 0x1805ac5e2: add r11, rsi
    r11 = t111;

    // 0x1805ac5e5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4665;

    // 0x1805ac5ec: mov rax, qword ptr [rbp - 0x130]
    rax = v4678;

    // 0x1805ac5f3: add rsi, rax
    rsi = v12439;

    // 0x1805ac5f6: mov r9, qword ptr [rbp - 0x248]
    r9 = v5186;

    // 0x1805ac5fd: add r9, r9
    r9 = v12449;

    // 0x1805ac600: mov r8, rsi
    r8 = v12441;

    // 0x1805ac603: sub r8, r9
    r8 = v12459;

    // 0x1805ac606: mov r10, qword ptr [rbp - 0x60]
    r10 = v3726;

    // 0x1805ac61b: add r10, r10
    r10 = v12486;

    // 0x1805ac632: lea r15, [r8 + r10]
    r15 = v12519;

    // 0x1805ac664: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7895;

    // 0x1805ac676: mov rax, qword ptr [rbp - 0x80]
    rax = v9695;

    // 0x1805ac684: mov rcx, qword ptr [rbp - 0x250]
    rcx = v2673;

    // 0x1805ac68b: mov r15, qword ptr [rbp - 0x90]
    r15 = v11283;

    // 0x1805ac695: mov rax, qword ptr [rbp - 0x138]
    rax = v11590;

    // 0x1805ac6a4: mov rax, qword ptr [rbp - 0x140]
    rax = v12070;

    // 0x1805ac6b2: mov rax, qword ptr [rbp - 0x100]
    rax = v12133;

    // 0x1805ac6ce: mov r12, rcx
    r12 = v12626;

    // 0x1805ac6d8: or r14, rbx
    r14 = v12556;

    // 0x1805ac6db: mov rax, qword ptr [rbp - 0x280]
    rax = v3581;

    // 0x1805ac6e5: imul rax, rdx
    rax = v12739;

    // 0x1805ac701: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3263;

    // 0x1805ac716: sub rcx, rax
    rcx = v12786;

    // 0x1805ac719: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9989;

    // 0x1805ac71d: imul rcx, rsi
    rcx = v12788;

    // 0x1805ac721: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10712;

    // 0x1805ac725: sub rdi, rax
    rdi = v12802;

    // 0x1805ac72b: mov r9, rdi
    r9 = v12812;

    // 0x1805ac73b: add rax, qword ptr [rbp - 0x1a8]
    rax = v3438;

    // 0x1805ac752: mov r9, qword ptr [rbp - 0x88]
    r9 = v10681;

    // 0x1805ac75d: add rcx, rdi
    rcx = v12850;

    // 0x1805ac780: add rax, rcx
    rax = v12889;

    // 0x1805ac783: imul rax, rsi
    rax = v12891;

    // 0x1805ac79c: sub rcx, rdi
    rcx = v12903;

    // 0x1805ac7b1: sub rcx, r8
    rcx = v12925;

    // 0x1805ac7c5: sub rcx, r10
    rcx = v12947;

    // 0x1805ac7e1: add rax, rdi
    rax = v12991;

    // 0x1805ac7e4: add rax, r8
    rax = v12999;

    // 0x1805ac7e7: add rax, r10
    rax = v13007;

    // 0x1805ac7ea: add rax, r9
    rax = v13015;

    // 0x1805ac804: pop rbp
    rbp = v2057;

    // 0x180ab9504: mov rbp, rsp
    rbp = v13062;

    // 0x180ab950e: mov rax, r12
    rax = v12713;

    // 0x180ab9511: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180ab9519: mov rcx, rax
    rcx = v13084;

    // 0x180ab952d: mov rdx, r12
    rdx = v13086;

    // 0x180ab953f: mov rax, r12
    rax = v13086;

    // 0x180ab954b: mov rbx, rax
    rbx = v13134;

    // 0x180ab955f: mov r10, r12
    r10 = v13086;

    // 0x180ab9562: xor r10, r9
    r10 = v13168;

    // 0x180ab9569: mov rax, r10
    rax = v13179;

    // 0x180ab9570: mov r8, qword ptr [rcx + 0x198]
    r8 = v12864;

    // 0x180ab9585: mov rdi, r10
    rdi = v13179;

    // 0x180ab9593: or rsi, r11
    rsi = v13125;

    // 0x180ab95a0: mov r14, r12
    r14 = v13086;

    // 0x180ab95a3: xor r14, rdx
    r14 = v13243;

    // 0x180ab95aa: mov rax, r14
    rax = v13254;

    // 0x180ab95b1: mov r11, r14
    r11 = v13254;

    // 0x180ab95da: mov r9, r12
    r9 = v13086;

    // 0x180ab95dd: xor r9, r14
    r9 = v13316;

    // 0x180ab95e4: mov rax, r9
    rax = v13327;

    // 0x180ab95eb: mov r10, r9
    r10 = v13327;

    // 0x180ab9642: mov r11, r12
    r11 = v13086;

    // 0x180ab9645: xor r11, r9
    r11 = v13431;

    // 0x180ab964c: mov rax, r11
    rax = v13442;

    // 0x180ab9653: mov r15, r11
    r15 = v13442;

    // 0x180ab96b0: mov rdx, rcx
    rdx = v13560;

    // 0x180ab96e6: add r14, rsi
    r14 = v13236;

    // 0x180ab96fc: imul rcx, rax
    rcx = v13638;

    // 0x180ab9737: mov rax, r12
    rax = v13086;

    // 0x180ab974b: mov rcx, r12
    rcx = v13086;

    // 0x180ab976d: or r9, rax
    r9 = v13753;

    // 0x180ab9772: mov rdx, r12
    rdx = v13086;

    // 0x180ab9790: mov r11, r12
    r11 = v13086;

    // 0x180ab9793: xor r11, rsi
    r11 = v13882;

    // 0x180ab979a: mov rax, r11
    rax = v13893;

    // 0x180ab97a9: mov r15, r11
    r15 = v13893;

    // 0x180ab97c4: or r9, rdx
    r9 = v13943;

    // 0x180ab97d8: mov rdx, r12
    rdx = v13086;

    // 0x180ab97db: xor rdx, rsi
    rdx = v13968;

    // 0x180ab97e2: mov rax, rdx
    rax = v13979;

    // 0x180ab97e9: mov r11, rdx
    r11 = v13979;

    // 0x180ab9818: mov rax, r12
    rax = v13086;

    // 0x180ab981b: xor rax, rdi
    rax = v14039;

    // 0x180ab9822: mov rsi, rax
    rsi = v14050;

    // 0x180ab9829: mov r15, rax
    r15 = v14050;

    // 0x180ab986f: mov rax, r12
    rax = v13086;

    // 0x180ab9872: xor rax, r10
    rax = v14140;

    // 0x180ab9879: mov rdx, rax
    rdx = v14151;

    // 0x180ab9880: mov rdi, rax
    rdi = v14151;

    // 0x180ab98b6: mov rax, qword ptr [rbp - 0x20]
    rax = v13659;

    // 0x180ab98bd: add r9, r15
    r9 = v14242;

    // 0x180ab98ce: mov rsi, rcx
    rsi = v14277;

    // 0x180ab98d1: sub rsi, r12
    rsi = v14279;

    // 0x180ab98d4: mov r10, qword ptr [rbp - 0x38]
    r10 = v13507;

    // 0x180ab98d8: mov rax, r10
    rax = v14289;

    // 0x180ab98e6: mov rdx, r14
    rdx = v14297;

    // 0x180ab98e9: sub rdx, r12
    rdx = v14299;

    // 0x180ab98ec: sub rdx, rax
    rdx = v14301;

    // 0x180ab98f3: sub rsi, rax
    rsi = v14317;

    // 0x180ab98f6: add rax, r12
    rax = v13086;

    // 0x180ab98f9: mov r11, qword ptr [rbp - 8]
    r11 = v13646;

    // 0x180ab98fd: imul rdx, r11
    rdx = v14309;

    // 0x180ab9901: add rax, rdx
    rax = v14339;

    // 0x180ab990e: mov r8, rsi
    r8 = v14362;

    // 0x180ab991b: mov r15, qword ptr [rbp - 0x10]
    r15 = v13192;

    // 0x180ab993f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13084;

    // 0x180ab9946: mov rdx, qword ptr [rdx + 0x50]
    rdx = v2234;

    // 0x180ab9961: mov rax, qword ptr [rbp - 0x18]
    rax = v13716;

    // 0x180ab9969: add rdx, rsi
    rdx = v14435;

    // 0x180ab999f: mov rdi, rbx
    rdi = v13151;

    // 0x180ab99af: or rdx, rax
    rdx = v14502;

    // 0x180ab99b2: mov rax, rcx
    rax = v14277;

    // 0x180ab99bc: mov rcx, r10
    rcx = v14289;

    // 0x180ab99bf: add rax, rdx
    rax = v14547;

    // 0x180ab99c2: mov rdx, r14
    rdx = v14297;

    // 0x180ab99c8: imul rdx, r11
    rdx = v14580;

    // 0x180ab99cc: mov r8, rdx
    r8 = v14588;

    // 0x180ab99e4: mov r14, qword ptr [rbp - 0x30]
    r14 = v13762;

    // 0x180ab99f4: or r11, rdx
    r11 = v14598;

    // 0x180ab99ff: mov r10, qword ptr [rbp - 0x28]
    r10 = v13841;

    // 0x180ab9a1a: or r11, rdx
    r11 = v14681;

    // 0x180ab9a31: add r11, rdx
    r11 = v14717;

    // 0x180ab9a43: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13196;

    // 0x180ab9a4b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13716;

    // 0x180ab9a7f: or rsi, rdx
    rsi = v14813;

    // 0x180ab9a90: add r15, rsi
    r15 = v14845;

    // 0x180ab9a9d: imul rdi, qword ptr [rbp - 8]
    rdi = v14876;

    // 0x180ab9abe: or r8, rdx
    r8 = v14892;

    // 0x180ab9adc: or r8, rdx
    r8 = v14967;

    // 0x180ab9ae6: mov rdx, rcx
    rdx = v14981;

    // 0x180ab9af6: add r8, rdx
    r8 = v15005;

    // 0x180ab9b03: mov rax, qword ptr [rbp - 0x18]
    rax = v13716;

    // 0x180ab9b12: mov r14, qword ptr [rbp - 0x10]
    r14 = v13192;

    // 0x180ab9b57: mov r10, qword ptr [rbp - 0x58]
    r10 = v13151;

    // 0x180ab9b65: or rsi, rdx
    rsi = v15123;

    // 0x180ab9b68: mov r15, rsi
    r15 = v15157;

    // 0x180ab9b82: mov rdi, qword ptr [rbp - 0x140]
    rdi = v14412;

    // 0x180ab9b9e: mov rsi, rcx
    rsi = v14981;

    // 0x180ab9ba4: mov rax, qword ptr [rbp - 0x38]
    rax = v13507;

    // 0x180ab9bb3: mov r9, r8
    r9 = v15231;

    // 0x180ab9bb9: sub r9, rsi
    r9 = v15235;

    // 0x180ab9bbc: add rsi, r15
    rsi = v15164;

    // 0x180ab9bc6: mov rsi, qword ptr [rbp - 8]
    rsi = v13646;

    // 0x180ab9bca: imul r9, rsi
    r9 = v15243;

    // 0x180ab9bd9: mov r9, r10
    r9 = v15138;

    // 0x180ab9be4: or r9, rdx
    r9 = v15208;

    // 0x180ab9be7: mov r10, rcx
    r10 = v14981;

    // 0x180ab9bf1: add r10, r9
    r10 = v15312;

    // 0x180ab9bf4: mov rdx, r8
    rdx = v15231;

    // 0x180ab9bfa: imul rdx, rsi
    rdx = v15343;

    // 0x180ab9bfe: mov r9, rdx
    r9 = v15351;

    // 0x180ab9c15: mov rax, qword ptr [rbp - 0x30]
    rax = v13762;

    // 0x180ab9c1b: mov rsi, rax
    rsi = v15387;

    // 0x180ab9c22: or rbx, rsi
    rbx = v15361;

    // 0x180ab9c46: or rbx, rsi
    rbx = v15444;

    // 0x180ab9c49: mov rax, rcx
    rax = v14981;

    // 0x180ab9c53: mov rcx, rbx
    rcx = v15458;

    // 0x180ab9c60: add rcx, rax
    rcx = v15500;

    // 0x180ab9c63: mov r13, rcx
    r13 = v15508;

    // 0x180ab9c87: mov r9, r14
    r9 = v15057;

    // 0x180ab9caa: mov r14, qword ptr [rbp - 0x18]
    r14 = v13716;

    // 0x180ab9cb2: add rax, rsi
    rax = v15585;

    // 0x180ab9cc6: mov rax, r9
    rax = v15555;

    // 0x180ab9ccc: mov r9, qword ptr [rbp - 0x88]
    r9 = v13084;

    // 0x180ab9cd3: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2398;

    // 0x180ab9ced: imul rsi, qword ptr [rbp - 0x108]
    rsi = v15651;

    // 0x180ab9d25: mov rcx, r8
    rcx = v15231;

    // 0x180ab9d2e: mov r8, qword ptr [rbp - 0x40]
    r8 = v13560;

    // 0x180ab9d32: imul rdi, r8
    rdi = v15690;

    // 0x180ab9d50: mov rdi, rcx
    rdi = v15768;

    // 0x180ab9d53: mov rsi, qword ptr [r9 + 0xb8]
    rsi = v2054;

    // 0x180ab9d5a: lea rcx, [rsi + 0x10]
    rcx = t112;

    // 0x180ab9d68: and rdx, rcx
    rdx = t113;

    // 0x180ab9d81: mov rcx, rsi
    rcx = v15778;

    // 0x180ab9d84: mov r9, rsi
    r9 = v15778;

    // 0x180ab9d87: shr rcx, 0x25
    rcx = t114;

    // 0x180ab9d8f: adc ecx, 0
    rcx = t115;

    // 0x180ab9d92: shl rcx, 0x25
    rcx = t116;

    // 0x180ab9d96: or rcx, rdx
    rcx = t117;

    // 0x180ab9da4: mov rax, r15
    rax = v15164;

    // 0x180ab9db3: sub rcx, r15
    rcx = t118;

    // 0x180ab9db6: mov rdx, rsi
    rdx = v15778;

    // 0x180ab9db9: sbb rdx, r12
    rdx = t119;

    // 0x180ab9dbc: imul rdx, r8
    rdx = v15915;

    // 0x180ab9dc0: imul rcx, r8
    rcx = v15905;

    // 0x180ab9dc4: mov rsi, rcx
    rsi = v15927;

    // 0x180ab9dc7: add rsi, r15
    rsi = t120;

    // 0x180ab9dca: mov rdi, rdx
    rdi = v15923;

    // 0x180ab9dcd: mov r8, r12
    r8 = v13086;

    // 0x180ab9dd0: adc rdi, r12
    rdi = t121;

    // 0x180ab9dd3: sub rax, rcx
    rax = t122;

    // 0x180ab9dd6: sbb r10, rdx
    r10 = t123;

    // 0x180ab9dd9: add rax, rbx
    rax = t124;

    // 0x180ab9ddc: adc r10, r12
    r10 = t125;

    // 0x180ab9de7: add rax, rsi
    rax = v15933;

    // 0x180ab9df1: adc r10, rdi
    r10 = t126;

    // 0x180ab9e05: mov r15, r9
    r15 = v15823;

    // 0x180ab9e08: xor r15, rdx
    r15 = t127;

    // 0x180ab9e0b: imul r15, rdx
    r15 = t128;

    // 0x180ab9e0f: mov rdi, r15
    rdi = v16042;

    // 0x180ab9e12: shr rdi, 0x3c
    rdi = t129;

    // 0x180ab9e16: mov rax, qword ptr [rbp - 0x10]
    rax = v13192;

    // 0x180ab9e22: mov r10, r15
    r10 = v16042;

    // 0x180ab9e27: shr r10, cl
    r10 = t130;

    // 0x180ab9e2a: mov ecx, edi
    rcx = t131;

    // 0x180ab9e2c: shr r10, cl
    r10 = t132;

    // 0x180ab9e39: mov r13, r9
    r13 = v15823;

    // 0x180ab9e3c: mov r14, r9
    r14 = v15823;

    // 0x180ab9e3f: xor r13, rsi
    r13 = t133;

    // 0x180ab9e42: imul r13, rsi
    r13 = t134;

    // 0x180ab9e46: mov rdi, r13
    rdi = v16108;

    // 0x180ab9e49: shr rdi, 0x3c
    rdi = t135;

    // 0x180ab9e4d: mov r9, r13
    r9 = v16108;

    // 0x180ab9e52: shr r9, cl
    r9 = t136;

    // 0x180ab9e55: mov ecx, edi
    rcx = t137;

    // 0x180ab9e57: shr r9, cl
    r9 = t138;

    // 0x180ab9e5a: xor r10, r15
    r10 = t139;

    // 0x180ab9e5d: imul r10, rdx
    r10 = t140;

    // 0x180ab9e61: xor r9, r13
    r9 = t141;

    // 0x180ab9e64: imul r9, rsi
    r9 = t142;

    // 0x180ab9e68: xor r10, r9
    r10 = t143;

    // 0x180ab9e75: mov r13, r14
    r13 = v16099;

    // 0x180ab9e78: xor r13, rsi
    r13 = t144;

    // 0x180ab9e7b: imul r13, rsi
    r13 = t145;

    // 0x180ab9e7f: mov rdi, r13
    rdi = v16182;

    // 0x180ab9e82: shr rdi, 0x3c
    rdi = t146;

    // 0x180ab9e86: mov r15, r13
    r15 = v16182;

    // 0x180ab9e8b: shr r15, cl
    r15 = t147;

    // 0x180ab9e8e: mov ecx, edi
    rcx = t148;

    // 0x180ab9e90: shr r15, cl
    r15 = t149;

    // 0x180ab9e9d: add rdx, r10
    rdx = t150;

    // 0x180ab9ea0: xor r15, r13
    r15 = t151;

    // 0x180ab9ea3: imul r15, rsi
    r15 = t152;

    // 0x180ab9ea7: xor r15, r9
    r15 = t153;

    // 0x180ab9eae: mov rsi, r14
    rsi = v16099;

    // 0x180ab9ebb: xor rsi, rax
    rsi = t154;

    // 0x180ab9ebe: imul rsi, rax
    rsi = t155;

    // 0x180ab9ec2: mov rdi, rsi
    rdi = v16266;

    // 0x180ab9ec5: shr rdi, 0x3c
    rdi = t156;

    // 0x180ab9ec9: mov r10, rsi
    r10 = v16266;

    // 0x180ab9ece: shr r10, cl
    r10 = t157;

    // 0x180ab9ed1: mov ecx, edi
    rcx = t158;

    // 0x180ab9ed3: shr r10, cl
    r10 = t159;

    // 0x180ab9ee0: xor rcx, r15
    rcx = t160;

    // 0x180ab9ee3: xor r10, rsi
    r10 = t161;

    // 0x180ab9ee6: imul r10, rax
    r10 = t162;

    // 0x180ab9eea: xor r10, r9
    r10 = t163;

    // 0x180ab9ef7: xor rsi, r10
    rsi = t164;

    // 0x180ab9efd: or rsi, rcx
    rsi = t165;

    // 0x180ab9f00: sete r10b
    r10 = t166;

    // 0x180ab9f0e: mov r15, r14
    r15 = v16099;

    // 0x180ab9f11: xor r15, rsi
    r15 = t167;

    // 0x180ab9f14: imul r15, rsi
    r15 = t168;

    // 0x180ab9f18: mov rdi, r15
    rdi = v16363;

    // 0x180ab9f1b: shr rdi, 0x3c
    rdi = t169;

    // 0x180ab9f1f: mov r13, r15
    r13 = v16363;

    // 0x180ab9f24: shr r13, cl
    r13 = t170;

    // 0x180ab9f27: mov ecx, edi
    rcx = t171;

    // 0x180ab9f29: shr r13, cl
    r13 = t172;

    // 0x180ab9f2c: xor r13, r15
    r13 = t173;

    // 0x180ab9f2f: imul r13, rsi
    r13 = t174;

    // 0x180ab9f33: xor r13, r9
    r13 = t175;

    // 0x180ab9f45: sete sil
    rsi = t176;

    // 0x180ab9f53: mov r15, r12
    r15 = v13086;

    // 0x180ab9f56: xor r15, rax
    r15 = v16434;

    // 0x180ab9f5d: mov rdi, r15
    rdi = v16445;

    // 0x180ab9f64: mov rbx, r15
    rbx = v16445;

    // 0x180ab9f76: and esi, r10d
    rsi = t177;

    // 0x180ab9f87: mov r13, r8
    r13 = v15943;

    // 0x180ab9f8a: xor r13, r9
    r13 = v16499;

    // 0x180ab9f91: mov rdi, r13
    rdi = v16510;

    // 0x180ab9f98: mov r10, r13
    r10 = v16510;

    // 0x180ab9fb4: imul rdx, rsi
    rdx = t178;

    // 0x180ab9fbc: mov r13, qword ptr [rbp - 0x108]
    r13 = v13592;

    // 0x180ab9fd3: sub r9, rdx
    r9 = t179;

    // 0x180ab9fdd: imul r9, rax
    r9 = v16593;

    // 0x180aba00b: mov rbx, r8
    rbx = v15943;

    // 0x180aba00e: xor rbx, rsi
    rbx = v16665;

    // 0x180aba015: mov rdi, rbx
    rdi = v16676;

    // 0x180aba01c: mov r15, rbx
    r15 = v16676;

    // 0x180aba02a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v13084;

    // 0x180aba031: mov rax, qword ptr [rdi]
    rax = v12628;

    // 0x180aba038: mov rax, qword ptr [rdi + 0x78]
    rax = v11943;

    // 0x180aba043: mov rax, qword ptr [rdi + 0x80]
    rax = v12665;

    // 0x180aba051: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x180aba07b: mov rcx, qword ptr [rdi + 0x178]
    rcx = v12429;

    // 0x180aba09e: mov rax, qword ptr [rbp - 0x20]
    rax = v14258;

    // 0x180aba0a2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v14468;

    // 0x180aba0ad: mov rax, qword ptr [rbp - 0xd0]
    rax = v14343;

    // 0x180aba0b4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v14449;

    // 0x180aba0bb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v14483;

    // 0x180aba0f7: mov rbx, r8
    rbx = v15943;

    // 0x180aba0fa: xor rbx, rsi
    rbx = v16893;

    // 0x180aba101: mov rdi, rbx
    rdi = v16904;

    // 0x180aba108: mov r14, rbx
    r14 = v16904;

    // 0x180aba152: mov r14, r8
    r14 = v15943;

    // 0x180aba155: xor r14, rsi
    r14 = v17009;

    // 0x180aba15c: mov rdi, r14
    rdi = v17020;

    // 0x180aba163: mov r15, r14
    r15 = v17020;

    // 0x180aba171: mov rax, qword ptr [rbp - 0xb0]
    rax = v14733;

    // 0x180aba18c: add r9, qword ptr [rbp - 8]
    r9 = t180;

    // 0x180aba190: sub r15, r9
    r15 = t181;

    // 0x180aba19d: add rdi, r15
    rdi = t182;

    // 0x180aba1a5: mov rbx, rax
    rbx = v17107;

    // 0x180aba1b6: mov r14, r8
    r14 = v15943;

    // 0x180aba1b9: mov r11, r8
    r11 = v15943;

    // 0x180aba1bc: xor r11, r10
    r11 = v17127;

    // 0x180aba1c3: mov rsi, r11
    rsi = v17140;

    // 0x180aba1ca: mov r8, qword ptr [rbp - 0x10]
    r8 = v13192;

    // 0x180aba1d5: mov rdx, r11
    rdx = v17140;

    // 0x180aba1e6: add rdi, r9
    rdi = v17079;

    // 0x180aba1fa: mov r10, r14
    r10 = v17129;

    // 0x180aba1fd: xor r10, r9
    r10 = v17215;

    // 0x180aba204: mov rsi, r10
    rsi = v17226;

    // 0x180aba20b: mov r11, r10
    r11 = v17226;

    // 0x180aba239: mov r11, r14
    r11 = v17129;

    // 0x180aba23c: mov r13, r14
    r13 = v17129;

    // 0x180aba23f: xor r11, r10
    r11 = v17286;

    // 0x180aba246: mov rsi, r11
    rsi = v17299;

    // 0x180aba24d: mov rbx, r11
    rbx = v17299;

    // 0x180aba271: mov rbx, qword ptr [rbp - 0x40]
    rbx = v13560;

    // 0x180aba284: sub r12, rdi
    r12 = t183;

    // 0x180aba28f: imul r12, rsi
    r12 = v17372;

    // 0x180aba296: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v15061;

    // 0x180aba29d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v15104;

    // 0x180aba2ba: xor r14, r11
    r14 = v17412;

    // 0x180aba2c1: mov rsi, r14
    rsi = v17421;

    // 0x180aba2c8: mov r15, r14
    r15 = v17421;

    // 0x180aba2d5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v15021;

    // 0x180aba2dc: mov rsi, qword ptr [rbp - 0x178]
    rsi = v15042;

    // 0x180aba2e7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v15187;

    // 0x180aba2ee: mov rsi, qword ptr [rbp - 0x188]
    rsi = v15251;

    // 0x180aba2f5: mov r8, qword ptr [rbp - 0x180]
    r8 = v15272;

    // 0x180aba329: mov r11, rsi
    r11 = v17523;

    // 0x180aba33a: mov r9, r13
    r9 = v17290;

    // 0x180aba33d: xor r9, r8
    r9 = v17543;

    // 0x180aba344: mov rsi, r9
    rsi = v17554;

    // 0x180aba34b: mov r10, r9
    r10 = v17554;

    // 0x180aba369: mov rdx, r10
    rdx = v17598;

    // 0x180aba36c: mov rsi, rdi
    rsi = v17196;

    // 0x180aba376: sub rdx, rdi
    rdx = t184;

    // 0x180aba379: mov r14, r12
    r14 = v17393;

    // 0x180aba383: sub rdx, r12
    rdx = t185;

    // 0x180aba390: mov r10, r13
    r10 = v17290;

    // 0x180aba393: xor r10, r9
    r10 = v17660;

    // 0x180aba39a: mov rax, r10
    rax = v17671;

    // 0x180aba3a1: mov r8, r10
    r8 = v17671;

    // 0x180aba3bb: add rdi, rdx
    rdi = t186;

    // 0x180aba3cf: mov r9, r13
    r9 = v17290;

    // 0x180aba3d2: xor r9, rdx
    r9 = v17727;

    // 0x180aba3d9: mov rax, r9
    rax = v17738;

    // 0x180aba3e0: mov r10, r9
    r10 = v17738;

    // 0x180aba3f8: mov rax, qword ptr [rbp - 0x10]
    rax = v13192;

    // 0x180aba407: mov r12, qword ptr [rbp - 0x18]
    r12 = v13716;

    // 0x180aba40e: lea r9, [r14 + rdi]
    r9 = v17639;

    // 0x180aba412: add r9, rsi
    r9 = t187;

    // 0x180aba41f: sub r11, r9
    r11 = t188;

    // 0x180aba453: mov r14, r13
    r14 = v17290;

    // 0x180aba456: xor r14, rdx
    r14 = v17880;

    // 0x180aba45d: mov rax, r14
    rax = v17891;

    // 0x180aba464: mov r15, r14
    r15 = v17891;

    // 0x180aba4a3: mov r15, r13
    r15 = v17290;

    // 0x180aba4a6: mov rdx, r13
    rdx = v17290;

    // 0x180aba4b0: xor r15, r14
    r15 = v17977;

    // 0x180aba4b7: mov rax, r15
    rax = v18001;

    // 0x180aba4be: mov r13, r15
    r13 = v18001;

    // 0x180aba4cb: mov rax, qword ptr [rbp - 0x48]
    rax = v15518;

    // 0x180aba4cf: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v15599;

    // 0x180aba4d6: mov r12, qword ptr [rbp - 0xc0]
    r12 = v15791;

    // 0x180aba510: xor rdx, r14
    rdx = v18097;

    // 0x180aba517: mov rax, rdx
    rax = v18106;

    // 0x180aba51e: mov r13, rdx
    r13 = v18106;

    // 0x180aba533: mov r12, rax
    r12 = v18148;

    // 0x180aba547: mov rax, r13
    rax = v18168;

    // 0x180aba54a: sub rax, qword ptr [rbp - 0x90]
    rax = t189;

    // 0x180aba551: sub rax, qword ptr [rbp - 0xb0]
    rax = t190;

    // 0x180aba558: sub rax, rdi
    rax = v18196;

    // 0x180aba55b: sub rax, r11
    rax = v18204;

    // 0x180aba568: add rcx, rax
    rcx = t191;

    // 0x180aba56b: add r9, qword ptr [rbp - 0x68]
    r9 = t192;

    // 0x180aba56f: add r9, r11
    r9 = v18230;

    // 0x180aba57c: add rax, r9
    rax = t193;

    // 0x180aba583: add rax, rcx
    rax = v18248;

    // 0x180aba58a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v16980;

    // 0x180aba5b0: mov rdi, qword ptr [rbp - 0x158]
    rdi = v16750;

    // 0x180aba5b7: mov r8, qword ptr [rbp - 0x160]
    r8 = v16724;

    // 0x180aba5be: sub r8, rdi
    r8 = t194;

    // 0x180aba5d2: movsd xmm0, qword ptr [rbp - 0x190]
    zmm0 = t195;

    // 0x180aba5da: movsd xmm1, qword ptr [rbp - 0x198]
    zmm1 = t196;

    // 0x180aba5ec: mov r13, qword ptr [rbp - 0x20]
    r13 = v17523;

    // 0x180aba603: add rax, rdi
    rax = v18308;

    // 0x180aba617: mov r15, qword ptr [rbp - 0x10]
    r15 = v13192;

    // 0x180aba61e: mov r9, qword ptr [rbp - 0x170]
    r9 = v16737;

    // 0x180aba625: sub rcx, r9
    rcx = t197;

    // 0x180aba632: add rax, rcx
    rax = t198;

    // 0x180aba635: mov rcx, qword ptr [rbp - 0x60]
    rcx = v17107;

    // 0x180aba639: or rcx, qword ptr [rbp - 0x78]
    rcx = v16601;

    // 0x180aba644: imul rax, rcx
    rax = v18440;

    // 0x180aba655: lea rcx, [r9 + rax]
    rcx = t199;

    // 0x180aba659: sub rsi, rcx
    rsi = t200;

    // 0x180aba666: add r8, rsi
    r8 = t201;

    // 0x180aba669: imul r8, qword ptr [rbp - 8]
    r8 = v18493;

    // 0x180aba678: imul rsi, r9
    rsi = t202;

    // 0x180aba67c: add rax, r8
    rax = t203;

    // 0x180aba67f: sub rsi, rax
    rsi = t204;

    // 0x180aba682: neg rax
    rax = t205;

    // 0x180aba685: mov rdi, rax
    rdi = v18527;

    // 0x180aba688: sub rdi, r9
    rdi = t206;

    // 0x180aba698: add rdi, r9
    rdi = t207;

    // 0x180aba69f: sub rdi, rsi
    rdi = v18554;

    // 0x180aba6ac: add r9, rdi
    r9 = t208;

    // 0x180aba6af: add r8, rcx
    r8 = t209;

    // 0x180aba6b2: sub rax, rsi
    rax = v18527;

    // 0x180aba6b5: add r8, rsi
    r8 = v18584;

    // 0x180aba6b8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v17830;

    // 0x180aba6c0: sub rax, r9
    rax = v18592;

    // 0x180aba6c3: add r8, r9
    r8 = v18600;

    // 0x180aba6ce: add r8, rax
    r8 = v18622;

    // 0x180aba6d5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v16099;

    // 0x180aba6d9: mov rcx, rdi
    rcx = v18662;

    // 0x180aba6dc: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v15856;

    // 0x180aba6e3: sub rcx, r14
    rcx = t210;

    // 0x180aba6ec: or rax, r12
    rax = v18155;

    // 0x180aba6ef: or rax, r13
    rax = v18367;

    // 0x180aba6f6: add rax, r14
    rax = v18666;

    // 0x180aba700: mov rax, qword ptr [rbp - 0x130]
    rax = v16776;

    // 0x180aba707: mov r10, rax
    r10 = v18722;

    // 0x180aba712: mov rcx, qword ptr [rbp - 0x138]
    rcx = v16763;

    // 0x180aba719: sbb rdx, rcx
    rdx = v18734;

    // 0x180aba71c: mov r9, qword ptr [rbp - 0x80]
    r9 = v15164;

    // 0x180aba720: sub r9, rax
    r9 = v18746;

    // 0x180aba723: mov r13, qword ptr [rbp - 0x128]
    r13 = v17290;

    // 0x180aba72a: mov rbx, r13
    rbx = v18756;

    // 0x180aba72d: sbb rbx, rcx
    rbx = v18758;

    // 0x180aba73c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v13592;

    // 0x180aba748: mov rsi, qword ptr [rbp - 0x30]
    rsi = v16652;

    // 0x180aba759: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13560;

    // 0x180aba764: mov r12, r15
    r12 = v18419;

    // 0x180aba76b: imul r9, rsi
    r9 = v18748;

    // 0x180aba76f: mov r11, r9
    r11 = v18850;

    // 0x180aba783: add r14, r10
    r14 = t211;

    // 0x180aba786: mov rsi, rdx
    rsi = v18882;

    // 0x180aba789: adc rsi, rdi
    rsi = t212;

    // 0x180aba78c: imul rsi, rcx
    rsi = v18900;

    // 0x180aba790: imul r14, rcx
    r14 = v18890;

    // 0x180aba794: sub r11, r14
    r11 = t213;

    // 0x180aba797: sbb rax, rsi
    rax = t214;

    // 0x180aba79a: mov r15, qword ptr [rbp - 0x18]
    r15 = v13716;

    // 0x180aba7a1: mov rdi, rax
    rdi = v18924;

    // 0x180aba7a4: mov r12, qword ptr [rbp - 0x20]
    r12 = v17523;

    // 0x180aba7ac: mov rcx, r11
    rcx = v18916;

    // 0x180aba7b3: sub r10, r14
    r10 = t215;

    // 0x180aba7b6: sbb rdx, rsi
    rdx = t216;

    // 0x180aba7b9: add r10, qword ptr [rbp - 0x38]
    r10 = t217;

    // 0x180aba7bd: adc rdx, r13
    rdx = t218;

    // 0x180aba7c0: sub r10, rcx
    r10 = v18971;

    // 0x180aba7c3: sbb rdx, rdi
    rdx = t219;

    // 0x180aba7f2: sub r11, rcx
    r11 = v18916;

    // 0x180aba7f5: sbb rax, rdi
    rax = t220;

    // 0x180aba7f8: sub r11, r10
    r11 = v19049;

    // 0x180aba7fb: sbb rax, rdx
    rax = t221;

    // 0x180aba80a: add r14, qword ptr [rbp - 0x130]
    r14 = v18912;

    // 0x180aba811: adc rsi, qword ptr [rbp - 0x138]
    rsi = t222;

    // 0x180aba818: movlhps xmm1, xmm0
    zmm1 = t223;

    // 0x180aba81b: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v15739;

    // 0x180aba822: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v15806;

    // 0x180aba82e: add r14, r9
    r14 = t224;

    // 0x180aba831: adc rsi, rbx
    rsi = t225;

    // 0x180aba834: add r14, rcx
    r14 = v19142;

    // 0x180aba837: adc rsi, rdi
    rsi = t226;

    // 0x180aba83a: mov r12, qword ptr [rbp - 0x88]
    r12 = v13084;

    // 0x180aba841: mov rcx, qword ptr [rbp - 0x50]
    rcx = v18260;

    // 0x180aba849: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v18398;

    // 0x180aba855: add r14, r10
    r14 = v19158;

    // 0x180aba858: adc rsi, rdx
    rsi = t227;

    // 0x180aba863: add r14, r11
    r14 = v19202;

    // 0x180aba866: adc rsi, rax
    rsi = t228;

    // 0x180aba877: mov r15, qword ptr [rbp - 0x128]
    r15 = v17290;

    // 0x180aba882: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16481;

    // 0x180aba894: mov rax, rcx
    rax = v19257;

    // 0x180aba89b: add rax, rdi
    rax = v19251;

    // 0x180aba8aa: add rdx, rcx
    rdx = v19277;

    // 0x180aba8ad: mov rdi, qword ptr [rbp - 0x80]
    rdi = v15164;

    // 0x180aba8b1: add rdi, rdx
    rdi = v19295;

    // 0x180aba8b4: imul rdi, qword ptr [rbp - 0x100]
    rdi = v19297;

    // 0x180aba8c3: add rcx, r8
    rcx = v19313;

    // 0x180aba8c6: add rdx, qword ptr [rbp - 0x38]
    rdx = v15458;

    // 0x180aba8ca: add rax, rdi
    rax = v19305;

    // 0x180aba8d0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v17523;

    // 0x180aba8d4: or rdi, qword ptr [rbp - 8]
    rdi = v17380;

    // 0x180aba8d8: imul rdi, rcx
    rdi = v19321;

    // 0x180aba8ea: add rax, rdx
    rax = v19390;

    // 0x180aba8ed: sub rcx, rdx
    rcx = v19382;

    // 0x180aba8f5: add rcx, rax
    rcx = v19394;

    // 0x180aba8f8: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v16804;

    // 0x180aba8ff: sub r15, r10
    r15 = v19249;

    // 0x180aba907: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v16791;

    // 0x180aba90e: sbb rdi, r9
    rdi = v19432;

    // 0x180aba911: mov rbx, qword ptr [rbp - 0x30]
    rbx = v18806;

    // 0x180aba915: mov r8, rbx
    r8 = v19444;

    // 0x180aba920: mov rax, rbx
    rax = v19452;

    // 0x180aba923: add rax, r10
    rax = v19422;

    // 0x180aba926: mov rdx, r8
    rdx = v19448;

    // 0x180aba92c: mov r11, qword ptr [rbp - 0x58]
    r11 = v16099;

    // 0x180aba930: sub r11, r10
    r11 = v19476;

    // 0x180aba939: sbb r10, r9
    r10 = t229;

    // 0x180aba93c: mov r9, rbx
    r9 = v19452;

    // 0x180aba948: sbb r13, r8
    r13 = v19506;

    // 0x180aba94b: sub r11, rbx
    r11 = v19478;

    // 0x180aba94e: sbb r10, r8
    r10 = t230;

    // 0x180aba951: mov r8, qword ptr [rbp - 0x40]
    r8 = v18826;

    // 0x180aba955: imul r10, r8
    r10 = v19524;

    // 0x180aba959: imul r11, r8
    r11 = v19516;

    // 0x180aba95d: add rax, r11
    rax = v19538;

    // 0x180aba960: adc rdx, r10
    rdx = t231;

    // 0x180aba963: mov r8, qword ptr [rbp - 0xf8]
    r8 = v18703;

    // 0x180aba972: sub r9, r11
    r9 = t232;

    // 0x180aba975: mov r8, r13
    r8 = v19508;

    // 0x180aba978: sbb r8, r10
    r8 = t233;

    // 0x180aba983: mov rsi, r8
    rsi = v19581;

    // 0x180aba986: mov r10, r8
    r10 = v19581;

    // 0x180aba989: mov rbx, qword ptr [rbp - 0x20]
    rbx = v17523;

    // 0x180aba991: mov r8, r9
    r8 = v19571;

    // 0x180aba998: add rax, r8
    rax = v19542;

    // 0x180aba99b: adc rdx, rsi
    rdx = t234;

    // 0x180aba9a6: add r15, r9
    r15 = v19571;

    // 0x180aba9a9: adc rdi, r10
    rdi = t235;

    // 0x180aba9ac: sub r15, r8
    r15 = v19643;

    // 0x180aba9af: sbb rdi, rsi
    rdi = t236;

    // 0x180aba9b2: mov r14, qword ptr [rbp - 0x10]
    r14 = v18934;

    // 0x180aba9be: add rax, r15
    rax = v19616;

    // 0x180aba9c1: adc rdx, rdi
    rdx = t237;

    // 0x180aba9cc: sub r9, r8
    r9 = v19571;

    // 0x180aba9cf: mov rcx, r10
    rcx = v19602;

    // 0x180aba9d2: sbb rcx, rsi
    rcx = t238;

    // 0x180aba9d5: sub r9, r15
    r9 = v19712;

    // 0x180aba9d8: sbb rcx, rdi
    rcx = t239;

    // 0x180aba9db: mov rsi, qword ptr [rbp - 0x18]
    rsi = v19023;

    // 0x180aba9e7: add r9, rax
    r9 = v19685;

    // 0x180aba9ea: adc rcx, rdx
    rcx = t240;

    // 0x180abaa12: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v18168;

    // 0x180abaa19: sub rdx, rax
    rdx = v19808;

    // 0x180abaa29: add rax, qword ptr [rbp - 0x68]
    rax = v16711;

    // 0x180abaa3a: mov r11, qword ptr [rbp - 0x48]
    r11 = v18155;

    // 0x180abaa42: add rdx, rcx
    rdx = v19838;

    // 0x180abaa57: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16481;

    // 0x180abaa5b: imul rax, rcx
    rax = t241;

    // 0x180abaa69: imul rdx, rcx
    rdx = t242;

    // 0x180abaa77: add rcx, rdx
    rcx = t243;

    // 0x180abaa7a: imul rcx, qword ptr [rbp - 0x78]
    rcx = v19887;

    // 0x180abaa7f: sub rdx, rcx
    rdx = t244;

    // 0x180abaa8c: add rsi, rdx
    rsi = t245;

    // 0x180abaa94: sub rdx, rsi
    rdx = v19899;

    // 0x180abaaa1: add rdi, rdx
    rdi = t246;

    // 0x180abaaa4: imul rdi, qword ptr [rbp - 8]
    rdi = v19931;

    // 0x180abaaa9: sub rdx, rdi
    rdx = t247;

    // 0x180abaab6: add r8, rdx
    r8 = t248;

    // 0x180abaabd: sub rdx, r8
    rdx = v19943;

    // 0x180abaaca: add r9, rdx
    r9 = t249;

    // 0x180abaad2: sub rdx, r9
    rdx = v19965;

    // 0x180abaadf: add r10, rdx
    r10 = t250;

    // 0x180abaae6: add rax, qword ptr [rbp - 0x140]
    rax = t251;

    // 0x180abaaed: add rax, rcx
    rax = t252;

    // 0x180abaaf0: add rax, rsi
    rax = v20017;

    // 0x180abaaf3: add rax, rdi
    rax = t253;

    // 0x180abaaf6: add rax, r8
    rax = v20033;

    // 0x180abaaf9: add rax, r9
    rax = v20041;

    // 0x180abaafc: add rax, r10
    rax = v20049;

    // 0x180abab09: add rcx, rax
    rcx = t254;

    // 0x180abab0c: add rcx, qword ptr [rbp - 0x50]
    rcx = t255;

    // 0x180abab17: pop rbp
    rbp = v13057;

    // 0x1803f9c37: mov rsp, r12
    rsp = v19174;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12641;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19189;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18645;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12678;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v19558;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12366;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t256;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v19414;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12429;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t257;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12751;

    // 0x180185a9d: mov rsi, rdx
    rsi = v20125;

    // 0x180185aa0: mov rbx, rcx
    rbx = v20123;

    // 0x180185aad: mov rdx, rcx
    rdx = v20123;

    // 0x180185ab0: imul rdx, rax
    rdx = t258;

    // 0x180185ab4: mov r15, rdx
    r15 = v20277;

    // 0x180185ab7: shr r15, 0x20
    r15 = t259;

    // 0x180185abb: mov rcx, rdx
    rcx = v20277;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t260;

    // 0x180185ac2: shr r15, cl
    r15 = t261;

    // 0x180185ac5: xor r15, rdx
    r15 = t262;

    // 0x180185ac8: imul r15, rax
    r15 = t263;

    // 0x180185acc: xor r15, rbx
    r15 = t264;

    // 0x180185ad9: imul rax, r15
    rax = t265;

    // 0x180185ae4: neg rax
    rax = t266;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t267;

    // 0x180185b00: neg rax
    rax = t268;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t269;

    // 0x180185b1c: neg rax
    rax = t270;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t271;

    // 0x180185b38: neg rax
    rax = t272;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t273;

    // 0x180185b57: xor r8, rbx
    r8 = t274;

    // 0x180185b5a: xor r8, rax
    r8 = t275;

    // 0x180185b67: imul rax, r15
    rax = t276;

    // 0x180185b72: sub r9, rax
    r9 = t277;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t285;
    *(uint8_t*)0x7fff001fee7e = t286;
    *(uint8_t*)0x7fff001fee7d = t287;
    *(uint8_t*)0x7fff001fee7c = t288;
    *(uint8_t*)0x7fff001fee7b = t289;
    *(uint8_t*)0x7fff001fee7a = t290;
    *(uint8_t*)0x7fff001fee79 = t291;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t299;
    *(uint8_t*)0x7fff001feebe = t300;
    *(uint8_t*)0x7fff001feebd = t301;
    *(uint8_t*)0x7fff001feebc = t302;
    *(uint8_t*)0x7fff001feebb = t303;
    *(uint8_t*)0x7fff001feeba = t304;
    *(uint8_t*)0x7fff001feeb9 = t305;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t306;
    *(uint8_t*)0x7fff001feec6 = t307;
    *(uint8_t*)0x7fff001feec5 = t308;
    *(uint8_t*)0x7fff001feec4 = t309;
    *(uint8_t*)0x7fff001feec3 = t310;
    *(uint8_t*)0x7fff001feec2 = t311;
    *(uint8_t*)0x7fff001feec1 = t312;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t313;
    *(uint8_t*)0x7fff001feee6 = t314;
    *(uint8_t*)0x7fff001feee5 = t315;
    *(uint8_t*)0x7fff001feee4 = t316;
    *(uint8_t*)0x7fff001feee3 = t317;
    *(uint8_t*)0x7fff001feee2 = t318;
    *(uint8_t*)0x7fff001feee1 = t319;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t320;
    *(uint8_t*)0x7fff001feefe = t321;
    *(uint8_t*)0x7fff001feefd = t322;
    *(uint8_t*)0x7fff001feefc = t323;
    *(uint8_t*)0x7fff001feefb = t324;
    *(uint8_t*)0x7fff001feefa = t325;
    *(uint8_t*)0x7fff001feef9 = t326;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t327;
    *(uint8_t*)0x7fff001fef0e = t328;
    *(uint8_t*)0x7fff001fef0d = t329;
    *(uint8_t*)0x7fff001fef0c = t330;
    *(uint8_t*)0x7fff001fef0b = t331;
    *(uint8_t*)0x7fff001fef0a = t332;
    *(uint8_t*)0x7fff001fef09 = t333;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t334;
    *(uint8_t*)0x7fff001fef36 = t335;
    *(uint8_t*)0x7fff001fef35 = t336;
    *(uint8_t*)0x7fff001fef34 = t337;
    *(uint8_t*)0x7fff001fef33 = t338;
    *(uint8_t*)0x7fff001fef32 = t339;
    *(uint8_t*)0x7fff001fef31 = t340;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t348;
    *(uint8_t*)0x7fff001fef7e = t349;
    *(uint8_t*)0x7fff001fef7d = t350;
    *(uint8_t*)0x7fff001fef7c = t351;
    *(uint8_t*)0x7fff001fef7b = t352;
    *(uint8_t*)0x7fff001fef7a = t353;
    *(uint8_t*)0x7fff001fef79 = t354;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t355;
    *(uint8_t*)0x7fff001fefbe = t356;
    *(uint8_t*)0x7fff001fefbd = t357;
    *(uint8_t*)0x7fff001fefbc = t358;
    *(uint8_t*)0x7fff001fefbb = t359;
    *(uint8_t*)0x7fff001fefba = t360;
    *(uint8_t*)0x7fff001fefb9 = t361;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804069af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b091ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b091fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805aa91e: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805aa94f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb6ca473780b9b39f;

    // 0x1805aa955: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v2823;

    // 0x1805aa969: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb6ca473780b9b3a0;

    // 0x1805aa97c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf527432fb111a058;

    // 0x1805aa982: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2872;

    // 0x1805aa993: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf527432fb111a057;

    // 0x1805aaa54: mov qword ptr [rbp - 0x238], r11
    *(uint8_t*)0x7fff001febff = 0xd6;
    *(uint8_t*)0x7fff001febfe = 0xfb;
    *(uint8_t*)0x7fff001febfd = 0xec;
    *(uint8_t*)0x7fff001febfc = 0x40;
    *(uint8_t*)0x7fff001febfb = 0x88;
    *(uint8_t*)0x7fff001febfa = 0x77;
    *(uint8_t*)0x7fff001febf9 = 0x41;
    *(uint64_t*)0x7fff001febf8 = v3037;

    // 0x1805aaa6b: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v2853;

    // 0x1805aaa77: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3154;

    // 0x1805aaac7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3279364075d0146d;

    // 0x1805aaad4: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v3263;

    // 0x1805aaaee: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x1;
    *(uint8_t*)0x7fff001febab = 0x7f;
    *(uint8_t*)0x7fff001febaa = 0xff;
    *(uint8_t*)0x7fff001feba9 = 0xb6;
    *(uint64_t*)0x7fff001feba8 = v3287;

    // 0x1805aab0d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3330;

    // 0x1805aab15: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1805aab30: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3400;

    // 0x1805aab34: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aab49: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v3438;

    // 0x1805aab55: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t362;
    *(uint8_t*)0x7fff001fecf6 = t363;
    *(uint8_t*)0x7fff001fecf5 = t364;
    *(uint8_t*)0x7fff001fecf4 = t365;
    *(uint8_t*)0x7fff001fecf3 = t366;
    *(uint8_t*)0x7fff001fecf2 = t367;
    *(uint8_t*)0x7fff001fecf1 = t368;
    *(uint64_t*)0x7fff001fecf0 = v3451;

    // 0x1805aab61: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t369;
    *(uint8_t*)0x7fff001fecfe = t370;
    *(uint8_t*)0x7fff001fecfd = t371;
    *(uint8_t*)0x7fff001fecfc = t372;
    *(uint8_t*)0x7fff001fecfb = t373;
    *(uint8_t*)0x7fff001fecfa = t374;
    *(uint8_t*)0x7fff001fecf9 = t375;
    *(uint64_t*)0x7fff001fecf8 = v3464;

    // 0x1805aab6d: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febd7 = t376;
    *(uint8_t*)0x7fff001febd6 = t377;
    *(uint8_t*)0x7fff001febd5 = t378;
    *(uint8_t*)0x7fff001febd4 = t379;
    *(uint8_t*)0x7fff001febd3 = t380;
    *(uint8_t*)0x7fff001febd2 = t381;
    *(uint8_t*)0x7fff001febd1 = t382;
    *(uint64_t*)0x7fff001febd0 = v3477;

    // 0x1805aab7c: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = t383;
    *(uint8_t*)0x7fff001febce = t384;
    *(uint8_t*)0x7fff001febcd = t385;
    *(uint8_t*)0x7fff001febcc = t386;
    *(uint8_t*)0x7fff001febcb = t387;
    *(uint8_t*)0x7fff001febca = t388;
    *(uint8_t*)0x7fff001febc9 = t389;
    *(uint64_t*)0x7fff001febc8 = v3490;

    // 0x1805aab8b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t390;
    *(uint8_t*)0x7fff001fed36 = t391;
    *(uint8_t*)0x7fff001fed35 = t392;
    *(uint8_t*)0x7fff001fed34 = t393;
    *(uint8_t*)0x7fff001fed33 = t394;
    *(uint8_t*)0x7fff001fed32 = t395;
    *(uint8_t*)0x7fff001fed31 = t396;
    *(uint64_t*)0x7fff001fed30 = v3503;

    // 0x1805aab9a: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t397;
    *(uint8_t*)0x7fff001fec96 = t398;
    *(uint8_t*)0x7fff001fec95 = t399;
    *(uint8_t*)0x7fff001fec94 = t400;
    *(uint8_t*)0x7fff001fec93 = t401;
    *(uint8_t*)0x7fff001fec92 = t402;
    *(uint8_t*)0x7fff001fec91 = t403;
    *(uint64_t*)0x7fff001fec90 = v3516;

    // 0x1805aaba9: mov qword ptr [rbp - 0x270], r8
    *(uint8_t*)0x7fff001febc7 = t404;
    *(uint8_t*)0x7fff001febc6 = t405;
    *(uint8_t*)0x7fff001febc5 = t406;
    *(uint8_t*)0x7fff001febc4 = t407;
    *(uint8_t*)0x7fff001febc3 = t408;
    *(uint8_t*)0x7fff001febc2 = t409;
    *(uint8_t*)0x7fff001febc1 = t410;
    *(uint64_t*)0x7fff001febc0 = v3529;

    // 0x1805aabb8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t411;
    *(uint8_t*)0x7fff001fee0e = t412;
    *(uint8_t*)0x7fff001fee0d = t413;
    *(uint8_t*)0x7fff001fee0c = t414;
    *(uint8_t*)0x7fff001fee0b = t415;
    *(uint8_t*)0x7fff001fee0a = t416;
    *(uint8_t*)0x7fff001fee09 = t417;
    *(uint64_t*)0x7fff001fee08 = v3542;

    // 0x1805aabc4: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = t418;
    *(uint8_t*)0x7fff001febde = t419;
    *(uint8_t*)0x7fff001febdd = t420;
    *(uint8_t*)0x7fff001febdc = t421;
    *(uint8_t*)0x7fff001febdb = t422;
    *(uint8_t*)0x7fff001febda = t423;
    *(uint8_t*)0x7fff001febd9 = t424;
    *(uint64_t*)0x7fff001febd8 = v3555;

    // 0x1805aabd3: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = t425;
    *(uint8_t*)0x7fff001febbe = t426;
    *(uint8_t*)0x7fff001febbd = t427;
    *(uint8_t*)0x7fff001febbc = t428;
    *(uint8_t*)0x7fff001febbb = t429;
    *(uint8_t*)0x7fff001febba = t430;
    *(uint8_t*)0x7fff001febb9 = t431;
    *(uint64_t*)0x7fff001febb8 = v3568;

    // 0x1805aabe2: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3581;

    // 0x1805aabe9: mov qword ptr [r10 + rsi], rsi
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1805aac19: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t432;
    *(uint8_t*)0x7fff001feca6 = t433;
    *(uint8_t*)0x7fff001feca5 = t434;
    *(uint8_t*)0x7fff001feca4 = t435;
    *(uint8_t*)0x7fff001feca3 = t436;
    *(uint8_t*)0x7fff001feca2 = t437;
    *(uint8_t*)0x7fff001feca1 = t438;
    *(uint64_t*)0x7fff001feca0 = v3645;

    // 0x1805aac4a: mov qword ptr [r9 + rcx], r11
    *(uint64_t*)0x7fff001fed60 = v3328;

    // 0x1805aaced: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3711;

    // 0x1805aad26: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0xca;
    *(uint8_t*)0x7fff001febf6 = 0x86;
    *(uint8_t*)0x7fff001febf5 = 0xfb;
    *(uint8_t*)0x7fff001febf4 = 0xbc;
    *(uint8_t*)0x7fff001febf3 = 0x87;
    *(uint8_t*)0x7fff001febf2 = 0xb1;
    *(uint8_t*)0x7fff001febf1 = 0x24;
    *(uint64_t*)0x7fff001febf0 = v3880;

    // 0x1805aad7b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x72b65c3bd4ed78ca;

    // 0x1805aae59: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3726;

    // 0x1805aaebb: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4087;

    // 0x1805aaef4: cmp r14d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aaefc: mov qword ptr [rbp - 0x250], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xee;
    *(uint64_t*)0x7fff001febe0 = v2673;

    // 0x1805aaf15: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aaf92: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4665;

    // 0x1805aaf9c: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v4678;

    // 0x1805aafa7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4691;

    // 0x1805aafb2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4704;

    // 0x1805aafbd: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4717;

    // 0x1805aafc7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4730;

    // 0x1805aafdf: mov qword ptr [r15 + r14], r13
    *(uint64_t*)0x7fff001fed60 = v4761;

    // 0x1805aaff1: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab008: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab02c: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v4876;

    // 0x1805ab041: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4904;

    // 0x1805ab055: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v4930;

    // 0x1805ab06c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4953;

    // 0x1805ab081: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab0b1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5057;

    // 0x1805ab0cc: cmp rax, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab0d3: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4973;

    // 0x1805ab108: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5186;

    // 0x1805ab124: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5228;

    // 0x1805ab145: mov dword ptr [rbp - 0x164], eax
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x1805ab178: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1805ab184: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v5359;

    // 0x1805ab19b: mov dword ptr [rbp - 0x168], r9d
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1805ab1a5: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab1ab: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab1c4: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v5467;

    // 0x1805ab1cd: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab1d4: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab1e6: mov qword ptr [rbp - 0x1c0], r9
    *(uint64_t*)0x7fff001fec70 = v5528;

    // 0x1805ab202: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v5552;

    // 0x1805ab272: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v5715;

    // 0x1805ab28d: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5755;

    // 0x1805ab2d2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5852;

    // 0x1805ab2d6: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v5703;

    // 0x1805ab2e4: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v5883;

    // 0x1805ab2f2: mov dword ptr [rbp - 0x15c], r8d
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x1805ab2fe: mov dword ptr [rbp - 0x16c], ebx
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1805ab307: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab30d: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab329: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x19;
    *(uint8_t*)0x7fff001fec61 = 0xdf;
    *(uint64_t*)0x7fff001fec60 = v5998;

    // 0x1805ab330: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab337: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab346: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6056;

    // 0x1805ab366: cmp rax, r13
    *(bytes<0>*)<sym> = v6080;

    // 0x1805ab3c9: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6205;

    // 0x1805ab3d2: mov dword ptr [rbp - 0x158], esi
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1805ab3dd: mov dword ptr [rbp - 0x160], edx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1805ab3ef: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6274;

    // 0x1805ab425: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab433: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab44e: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x14;
    *(uint8_t*)0x7fff001fec39 = 0xe4;
    *(uint64_t*)0x7fff001fec38 = v6419;

    // 0x1805ab455: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab45b: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab467: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6477;

    // 0x1805ab47f: cmp rax, r13
    *(bytes<0>*)<sym> = v6499;

    // 0x1805ab4d7: mov eax, eax
    *(bytes<0>*)<sym> = t439;

    // 0x1805ab4e8: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v6613;

    // 0x1805ab4ef: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t440;

    // 0x1805ab502: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v6656;

    // 0x1805ab50c: mov r10d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x1805ab50f: shr r10d, 0x15
    *(bytes<0>*)<sym> = t442;

    // 0x1805ab521: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t443;
    *(uint8_t*)0x7fff001fecae = t444;
    *(uint8_t*)0x7fff001fecad = t445;
    *(uint8_t*)0x7fff001fecac = t446;
    *(uint8_t*)0x7fff001fecab = t447;
    *(uint8_t*)0x7fff001fecaa = t448;
    *(uint8_t*)0x7fff001feca9 = t449;
    *(uint64_t*)0x7fff001feca8 = v6605;

    // 0x1805ab528: shr ecx, 0x14
    *(bytes<0>*)<sym> = t450;

    // 0x1805ab52b: mov dword ptr [rbp - 0x154], ecx
    *(uint8_t*)0x7fff001fecdf = t451;
    *(uint8_t*)0x7fff001fecde = t452;
    *(uint8_t*)0x7fff001fecdd = t453;
    *(uint8_t*)0x7fff001fecdc = t454;
    *(uint32_t*)0x7fff001fecdc = v6716;

    // 0x1805ab540: mov qword ptr [rbp - 0x210], rbx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6750;

    // 0x1805ab54d: mov eax, edi
    *(bytes<0>*)<sym> = t455;

    // 0x1805ab54f: and eax, r12d
    *(bytes<0>*)<sym> = t456;

    // 0x1805ab552: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = t457;
    *(uint8_t*)0x7fff001fece2 = t458;
    *(uint8_t*)0x7fff001fece1 = t459;
    *(uint32_t*)0x7fff001fece0 = v6777;

    // 0x1805ab558: and r11d, r12d
    *(bytes<0>*)<sym> = t460;

    // 0x1805ab55d: and eax, r12d
    *(bytes<0>*)<sym> = t460;

    // 0x1805ab563: and r9d, 0xd00f7
    *(bytes<0>*)<sym> = t461;

    // 0x1805ab56a: add r9d, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x1805ab56d: lea r14d, [rdx + 0x1d00f7]
    *(bytes<0>*)<sym> = t463;

    // 0x1805ab574: and r14d, r12d
    *(bytes<0>*)<sym> = t464;

    // 0x1805ab577: neg r9d
    *(bytes<0>*)<sym> = t465;

    // 0x1805ab57a: cmp r11d, ebx
    *(bytes<0>*)<sym> = v6792;

    // 0x1805ab584: add r9d, edx
    *(bytes<0>*)<sym> = t466;

    // 0x1805ab587: add r9d, 0x1d00f7
    *(bytes<0>*)<sym> = t467;

    // 0x1805ab590: shr edx, 0x14
    *(bytes<0>*)<sym> = t468;

    // 0x1805ab593: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab59a: lea ecx, [rdx + rdi*2]
    *(bytes<0>*)<sym> = t469;

    // 0x1805ab59d: and ecx, 0x783
    *(bytes<0>*)<sym> = t470;

    // 0x1805ab5a3: and r9d, r12d
    *(bytes<0>*)<sym> = t471;

    // 0x1805ab5a6: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = t472;
    *(uint8_t*)0x7fff001fec36 = t473;
    *(uint8_t*)0x7fff001fec35 = t474;
    *(uint8_t*)0x7fff001fec34 = t475;
    *(uint8_t*)0x7fff001fec33 = t476;
    *(uint8_t*)0x7fff001fec32 = t477;
    *(uint8_t*)0x7fff001fec31 = t478;
    *(uint64_t*)0x7fff001fec30 = v6923;

    // 0x1805ab5ad: cmp r14d, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x1805ab5c6: mov word ptr [r8 + rsi], dx
    *(uint16_t*)0x7fff001fed60 = 0x68d7;

    // 0x1805ab5cb: cmp r14d, eax
    *(bytes<0>*)<sym> = t480;

    // 0x1805ab5d2: sub edi, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1805ab605: shl edx, 0x15
    *(bytes<0>*)<sym> = t482;

    // 0x1805ab608: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t483;
    *(uint8_t*)0x7fff001fec4e = t484;
    *(uint8_t*)0x7fff001fec4d = t485;
    *(uint8_t*)0x7fff001fec4c = t486;
    *(uint8_t*)0x7fff001fec4b = t487;
    *(uint8_t*)0x7fff001fec4a = t488;
    *(uint8_t*)0x7fff001fec49 = t489;
    *(uint64_t*)0x7fff001fec48 = v7037;

    // 0x1805ab61d: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xed;
    *(uint64_t*)0x7fff001fec18 = v7059;

    // 0x1805ab639: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v7086;

    // 0x1805ab666: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7151;

    // 0x1805ab687: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v7189;

    // 0x1805ab6bc: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = t490;
    *(uint8_t*)0x7fff001fec16 = t491;
    *(uint8_t*)0x7fff001fec15 = t492;
    *(uint8_t*)0x7fff001fec14 = t493;
    *(uint8_t*)0x7fff001fec13 = t494;
    *(uint8_t*)0x7fff001fec12 = t495;
    *(uint8_t*)0x7fff001fec11 = t496;
    *(uint64_t*)0x7fff001fec10 = v7249;

    // 0x1805ab6da: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t497;
    *(uint8_t*)0x7fff001fec7e = t498;
    *(uint8_t*)0x7fff001fec7d = t499;
    *(uint8_t*)0x7fff001fec7c = t500;
    *(uint8_t*)0x7fff001fec7b = t501;
    *(uint8_t*)0x7fff001fec7a = t502;
    *(uint8_t*)0x7fff001fec79 = t503;
    *(uint64_t*)0x7fff001fec78 = v7279;

    // 0x1805ab70c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t504;
    *(uint8_t*)0x7fff001fed86 = t505;
    *(uint8_t*)0x7fff001fed85 = t506;
    *(uint8_t*)0x7fff001fed84 = t507;
    *(uint8_t*)0x7fff001fed83 = t508;
    *(uint8_t*)0x7fff001fed82 = t509;
    *(uint8_t*)0x7fff001fed81 = t510;
    *(uint64_t*)0x7fff001fed80 = v7338;

    // 0x1805ab76f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7437;

    // 0x1805ab787: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7482;

    // 0x1805ab7b0: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7579;

    // 0x1805ab7c2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7622;

    // 0x1805ab7d0: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t511;

    // 0x1805ab815: and ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1805ab819: add esi, eax
    *(bytes<0>*)<sym> = t513;

    // 0x1805ab81b: add ecx, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1805ab81f: sub esi, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x1805ab821: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t516;
    *(uint8_t*)0x7fff001fed8e = t517;
    *(uint8_t*)0x7fff001fed8d = t518;
    *(uint8_t*)0x7fff001fed8c = t519;
    *(uint8_t*)0x7fff001fed8b = t520;
    *(uint8_t*)0x7fff001fed8a = t521;
    *(uint8_t*)0x7fff001fed89 = t522;
    *(uint64_t*)0x7fff001fed88 = v7811;

    // 0x1805ab84c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7853;

    // 0x1805ab85f: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v7874;

    // 0x1805ab871: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7895;

    // 0x1805ab88d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7923;

    // 0x1805ab89f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7952;

    // 0x1805ab8ac: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7984;

    // 0x1805ab8b9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8016;

    // 0x1805ab8bd: and dword ptr [rbp - 0xdc], eax
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1805ab8c6: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v8046;

    // 0x1805ab8cd: and r9d, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1805ab8d0: mov dword ptr [rbp - 0x94], r9d
    *(uint8_t*)0x7fff001fed9f = t524;
    *(uint8_t*)0x7fff001fed9e = t525;
    *(uint8_t*)0x7fff001fed9d = t526;
    *(uint8_t*)0x7fff001fed9c = t527;
    *(uint32_t*)0x7fff001fed9c = v8064;

    // 0x1805ab8d7: and r12d, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1805ab8da: mov dword ptr [rbp - 0x14c], r12d
    *(uint8_t*)0x7fff001fece7 = t528;
    *(uint8_t*)0x7fff001fece6 = t529;
    *(uint8_t*)0x7fff001fece5 = t530;
    *(uint8_t*)0x7fff001fece4 = t531;
    *(uint32_t*)0x7fff001fece4 = v8079;

    // 0x1805ab8e1: and r14d, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1805ab8e4: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t532;
    *(uint8_t*)0x7fff001fed3e = t533;
    *(uint8_t*)0x7fff001fed3d = t534;
    *(uint8_t*)0x7fff001fed3c = t535;
    *(uint8_t*)0x7fff001fed3b = t536;
    *(uint8_t*)0x7fff001fed3a = t537;
    *(uint8_t*)0x7fff001fed39 = t538;
    *(uint64_t*)0x7fff001fed38 = v8095;

    // 0x1805ab8eb: and edx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1805ab8ed: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = t539;
    *(uint8_t*)0x7fff001fedde = t540;
    *(uint8_t*)0x7fff001feddd = t541;
    *(uint8_t*)0x7fff001feddc = t542;
    *(uint32_t*)0x7fff001feddc = v8113;

    // 0x1805ab8f0: and edi, eax
    *(bytes<0>*)<sym> = t543;

    // 0x1805ab8f2: mov dword ptr [rbp - 0x98], edi
    *(uint8_t*)0x7fff001fed9b = t544;
    *(uint8_t*)0x7fff001fed9a = t545;
    *(uint8_t*)0x7fff001fed99 = t546;
    *(uint32_t*)0x7fff001fed98 = v8128;

    // 0x1805ab8fe: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8145;

    // 0x1805ab90b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8168;

    // 0x1805ab921: cmp dword ptr [rbp - 0x48], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab92a: cmp dword ptr [rbp - 0x44], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab933: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1805ab956: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab965: cmp dword ptr [rbp - 0x9c], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab96f: mov dword ptr [rbp - 0x9c], eax
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1805ab9a9: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab9bb: cmp dword ptr [rbp - 0x164], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab9c5: mov dword ptr [rbp - 0x4c], ecx
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1805ab9ce: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab9d4: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1805ab9f4: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1805aba04: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1805aba14: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aba1a: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1805aba1f: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aba25: mov dword ptr [rbp - 0x1c], edx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1805aba4f: mov dword ptr [rbp - 0x44], r9d
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1805aba86: cmp dword ptr [rbp - 0x150], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aba91: mov dword ptr [rbp - 0x78], edi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1805aba96: cmp dword ptr [rbp - 0xf0], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805abaa0: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1805abaf6: cmp dword ptr [rbp - 0xf8], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805abb00: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1805abb5e: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1805abbae: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805abbcf: cmp eax, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805abc1f: sub r15d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x1805abc28: shr eax, 0x14
    *(bytes<0>*)<sym> = t548;

    // 0x1805abc2b: lea eax, [rax + r10*2]
    *(bytes<0>*)<sym> = t549;

    // 0x1805abc44: and edx, eax
    *(bytes<0>*)<sym> = t550;

    // 0x1805abc46: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t551;
    *(uint8_t*)0x7fff001fed8e = t552;
    *(uint8_t*)0x7fff001fed8d = t553;
    *(uint8_t*)0x7fff001fed8c = t554;
    *(uint8_t*)0x7fff001fed8b = t555;
    *(uint8_t*)0x7fff001fed8a = t556;
    *(uint8_t*)0x7fff001fed89 = t557;
    *(uint64_t*)0x7fff001fed88 = v9465;

    // 0x1805abc50: and eax, 0xe1
    *(bytes<0>*)<sym> = t558;

    // 0x1805abc5d: cmp edx, esi
    *(bytes<0>*)<sym> = t559;

    // 0x1805abc62: cmp esi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t560;

    // 0x1805abc65: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t561;

    // 0x1805abc6d: sub r15d, eax
    *(bytes<0>*)<sym> = t562;

    // 0x1805abcef: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v9658;

    // 0x1805abcf3: shl r15d, 0x15
    *(bytes<0>*)<sym> = t563;

    // 0x1805abcf7: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t564;
    *(uint8_t*)0x7fff001fed2e = t565;
    *(uint8_t*)0x7fff001fed2d = t566;
    *(uint8_t*)0x7fff001fed2c = t567;
    *(uint8_t*)0x7fff001fed2b = t568;
    *(uint8_t*)0x7fff001fed2a = t569;
    *(uint8_t*)0x7fff001fed29 = t570;
    *(uint64_t*)0x7fff001fed28 = v9677;

    // 0x1805abd06: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v9695;

    // 0x1805abd19: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x69a02512;

    // 0x1805abd3d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x394752173c368366;

    // 0x1805abe05: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9989;

    // 0x1805abe87: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x450c4b5528d9029d;

    // 0x1805abe9c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10146;

    // 0x1805abfc3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10503;

    // 0x1805abfdc: lea r8d, [rsi + rcx - 0x7e00000]
    *(bytes<0>*)<sym> = t571;

    // 0x1805ac01a: mov dword ptr [rcx + r13], r8d
    *(uint8_t*)0x7fff001fed63 = t572;
    *(uint8_t*)0x7fff001fed62 = t573;
    *(uint8_t*)0x7fff001fed61 = t574;
    *(uint32_t*)0x7fff001fed60 = v10531;

    // 0x1805ac037: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x88979bd548dcc853;

    // 0x1805ac06e: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10681;

    // 0x1805ac07f: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v10712;

    // 0x1805ac15e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10970;

    // 0x1805ac1a0: mov qword ptr [rdx + rcx], r11
    *(uint64_t*)0x7fff001fed60 = v11033;

    // 0x1805ac25a: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v11107;

    // 0x1805ac261: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v11283;

    // 0x1805ac2cd: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffffffff86c620c7;

    // 0x1805ac2d9: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ac2f1: movups xmmword ptr [rdx + rsi], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x1805ac2f5: cmp r14, r11
    *(bytes<0>*)<sym> = v11326;

    // 0x1805ac2fb: cmp r14, rdi
    *(bytes<0>*)<sym> = v11326;

    // 0x1805ac30a: test r12, r12
    *(bytes<0>*)<sym> = v11073;

    // 0x1805ac323: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11558;

    // 0x1805ac33b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t575;
    *(uint8_t*)0x7fff001fecfe = t576;
    *(uint8_t*)0x7fff001fecfd = t577;
    *(uint8_t*)0x7fff001fecfc = t578;
    *(uint8_t*)0x7fff001fecfb = t579;
    *(uint8_t*)0x7fff001fecfa = t580;
    *(uint8_t*)0x7fff001fecf9 = t581;
    *(uint64_t*)0x7fff001fecf8 = v11590;

    // 0x1805ac447: cmp rdi, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x1805ac44a: adc edx, esi
    *(bytes<0>*)<sym> = t583;

    // 0x1805ac4c5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12048;

    // 0x1805ac4d0: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t584;
    *(uint8_t*)0x7fff001fecf6 = t585;
    *(uint8_t*)0x7fff001fecf5 = t586;
    *(uint8_t*)0x7fff001fecf4 = t587;
    *(uint8_t*)0x7fff001fecf3 = t588;
    *(uint8_t*)0x7fff001fecf2 = t589;
    *(uint8_t*)0x7fff001fecf1 = t590;
    *(uint64_t*)0x7fff001fecf0 = v12070;

    // 0x1805ac500: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t591;
    *(uint8_t*)0x7fff001fed36 = t592;
    *(uint8_t*)0x7fff001fed35 = t593;
    *(uint8_t*)0x7fff001fed34 = t594;
    *(uint8_t*)0x7fff001fed33 = t595;
    *(uint8_t*)0x7fff001fed32 = t596;
    *(uint8_t*)0x7fff001fed31 = t597;
    *(uint64_t*)0x7fff001fed30 = v12133;

    // 0x1805ac507: mov ecx, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t440;

    // 0x1805ac538: and r8d, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x1805ac563: cmp r12, r15
    *(bytes<0>*)<sym> = t599;

    // 0x1805ac570: cmp r14, r12
    *(bytes<0>*)<sym> = t600;

    // 0x1805ac577: cmp rsi, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x1805ac57a: adc r8d, 0
    *(bytes<0>*)<sym> = t602;

    // 0x1805ac57e: cmp rsi, r10
    *(bytes<0>*)<sym> = t603;

    // 0x1805ac58f: lea ecx, [rcx + rax - 0x63e00000]
    *(bytes<0>*)<sym> = t604;

    // 0x1805ac596: sbb r8d, r15d
    *(bytes<0>*)<sym> = t605;

    // 0x1805ac649: cmp r15, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ac656: cmp rbx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ac66b: mov dword ptr [r15 + r9], ecx
    *(uint8_t*)0x7fff001fed63 = t606;
    *(uint8_t*)0x7fff001fed62 = t607;
    *(uint8_t*)0x7fff001fed61 = t608;
    *(uint32_t*)0x7fff001fed60 = v12326;

    // 0x1805ac66f: cmp rsi, rax
    *(bytes<0>*)<sym> = v12441;

    // 0x1805ac67d: mov dword ptr [rax + r9], ecx
    *(uint32_t*)0x7fff001fed60 = 0x69a02512;

    // 0x1805ac681: cmp rsi, r8
    *(bytes<0>*)<sym> = v12441;

    // 0x1805ac692: mov qword ptr [rcx], r15
    *(uint64_t*)0x7fff001fee40 = v12628;

    // 0x1805ac69c: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t609;
    *(uint8_t*)0x7fff001fee7e = t610;
    *(uint8_t*)0x7fff001fee7d = t611;
    *(uint8_t*)0x7fff001fee7c = t612;
    *(uint8_t*)0x7fff001fee7b = t613;
    *(uint8_t*)0x7fff001fee7a = t614;
    *(uint8_t*)0x7fff001fee79 = t615;
    *(uint64_t*)0x7fff001fee78 = v12641;

    // 0x1805ac6a0: mov qword ptr [rcx + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t616;
    *(uint8_t*)0x7fff001feebe = t617;
    *(uint8_t*)0x7fff001feebd = t618;
    *(uint8_t*)0x7fff001feebc = t619;
    *(uint8_t*)0x7fff001feebb = t620;
    *(uint8_t*)0x7fff001feeba = t621;
    *(uint8_t*)0x7fff001feeb9 = t622;
    *(uint64_t*)0x7fff001feeb8 = v11943;

    // 0x1805ac6ab: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t623;
    *(uint8_t*)0x7fff001feec6 = t624;
    *(uint8_t*)0x7fff001feec5 = t625;
    *(uint8_t*)0x7fff001feec4 = t626;
    *(uint8_t*)0x7fff001feec3 = t627;
    *(uint8_t*)0x7fff001feec2 = t628;
    *(uint8_t*)0x7fff001feec1 = t629;
    *(uint64_t*)0x7fff001feec0 = v12665;

    // 0x1805ac6b9: mov qword ptr [rcx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t630;
    *(uint8_t*)0x7fff001feee6 = t631;
    *(uint8_t*)0x7fff001feee5 = t632;
    *(uint8_t*)0x7fff001feee4 = t633;
    *(uint8_t*)0x7fff001feee3 = t634;
    *(uint8_t*)0x7fff001feee2 = t635;
    *(uint8_t*)0x7fff001feee1 = t636;
    *(uint64_t*)0x7fff001feee0 = v12678;

    // 0x1805ac6c0: mov qword ptr [rcx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t637;
    *(uint8_t*)0x7fff001fef0e = t638;
    *(uint8_t*)0x7fff001fef0d = t639;
    *(uint8_t*)0x7fff001fef0c = t640;
    *(uint8_t*)0x7fff001fef0b = t641;
    *(uint8_t*)0x7fff001fef0a = t642;
    *(uint8_t*)0x7fff001fef09 = t643;
    *(uint64_t*)0x7fff001fef08 = v12366;

    // 0x1805ac6c7: mov qword ptr [rcx + 0x178], r11
    *(uint8_t*)0x7fff001fefbf = t644;
    *(uint8_t*)0x7fff001fefbe = t645;
    *(uint8_t*)0x7fff001fefbd = t646;
    *(uint8_t*)0x7fff001fefbc = t647;
    *(uint8_t*)0x7fff001fefbb = t648;
    *(uint8_t*)0x7fff001fefba = t649;
    *(uint8_t*)0x7fff001fefb9 = t650;
    *(uint64_t*)0x7fff001fefb8 = v12429;

    // 0x1805ac6ec: mov qword ptr [rcx + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v12751;

    // 0x1805ac760: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12864;

    // 0x180ab9503: push rbp
    *(uint8_t*)0x7fff001fee37 = t651;
    *(uint8_t*)0x7fff001fee36 = t652;
    *(uint8_t*)0x7fff001fee35 = t653;
    *(uint8_t*)0x7fff001fee34 = t654;
    *(uint8_t*)0x7fff001fee33 = t655;
    *(uint8_t*)0x7fff001fee32 = t656;
    *(uint8_t*)0x7fff001fee31 = t657;
    *(uint64_t*)0x7fff001fee30 = v13057;

    // 0x180ab951c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v13084;

    // 0x180ab9533: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v13105;

    // 0x180ab9546: cmp r11, rdx
    *(bytes<0>*)<sym> = v13125;

    // 0x180ab957d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v13196;

    // 0x180ab95f4: mov dword ptr [rbp - 0x60], r15d
    *(uint32_t*)0x7fff001fedd0 = 0xc1a39444;

    // 0x180ab9674: cmp r15, rax
    *(bytes<0>*)<sym> = 0xccbe5ef2e2fafd33;

    // 0x180ab9682: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v13507;

    // 0x180ab9694: cmp r8, rax
    *(bytes<0>*)<sym> = 0x12b0e7a8c55afbf3;

    // 0x180ab96aa: cmp r8, rax
    *(bytes<0>*)<sym> = 0x12b0e7a8c55afbf4;

    // 0x180ab96b3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13560;

    // 0x180ab96c3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa2e4205d78769dd4;

    // 0x180ab96c9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13592;

    // 0x180ab96da: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa2e4205d78769dd3;

    // 0x180ab96f8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13646;

    // 0x180ab9700: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13659;

    // 0x180ab970e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfff7b230c31ea141;

    // 0x180ab9724: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfff7b230c31ea142;

    // 0x180ab9727: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v13192;

    // 0x180ab972e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13716;

    // 0x180ab9740: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180ab9752: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13762;

    // 0x180ab975c: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180ab975f: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x180ab9779: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v13841;

    // 0x180ab977d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab98a5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x23487bc7c045b3de;

    // 0x180ab98c3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14258;

    // 0x180ab9904: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xec;
    *(uint64_t*)0x7fff001fed60 = v14343;

    // 0x180ab994a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v14412;

    // 0x180ab996c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x98;
    *(uint8_t*)0x7fff001fed8e = 0x85;
    *(uint8_t*)0x7fff001fed8d = 0x29;
    *(uint8_t*)0x7fff001fed8c = 0xa2;
    *(uint64_t*)0x7fff001fed88 = v14449;

    // 0x180ab9977: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v14468;

    // 0x180ab9982: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v14483;

    // 0x180ab999b: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab99a2: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v13151;

    // 0x180ab99e1: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180ab99fd: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9a37: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v14733;

    // 0x180ab9a72: cmp rdx, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = v14813;

    // 0x180ab9aaf: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180ab9ac3: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9afc: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v15021;

    // 0x180ab9b0b: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v15042;

    // 0x180ab9b1f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v15061;

    // 0x180ab9b3a: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15104;

    // 0x180ab9b53: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9b8f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x5d;
    *(uint8_t*)0x7fff001fed7e = 0x7d;
    *(uint8_t*)0x7fff001fed7d = 0x24;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0x73;
    *(uint8_t*)0x7fff001fed7a = 0xc5;
    *(uint8_t*)0x7fff001fed79 = 0x22;
    *(uint64_t*)0x7fff001fed78 = v15187;

    // 0x180ab9bbf: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v15251;

    // 0x180ab9bce: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xec;
    *(uint64_t*)0x7fff001fecb0 = v15272;

    // 0x180ab9bd5: cmp rdx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c0f: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c27: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c56: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15458;

    // 0x180ab9c69: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v15518;

    // 0x180ab9cb5: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v15599;

    // 0x180ab9d39: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf2;
    *(uint64_t*)0x7fff001fec70 = v15739;

    // 0x180ab9d6f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15791;

    // 0x180ab9d7a: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v15806;

    // 0x180ab9d8b: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t658;

    // 0x180ab9d8f: adc ecx, 0
    *(bytes<0>*)<sym> = t659;

    // 0x180ab9d99: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t660;
    *(uint8_t*)0x7fff001fec86 = t661;
    *(uint8_t*)0x7fff001fec85 = t662;
    *(uint8_t*)0x7fff001fec84 = t663;
    *(uint8_t*)0x7fff001fec83 = t664;
    *(uint8_t*)0x7fff001fec82 = t665;
    *(uint8_t*)0x7fff001fec81 = t666;
    *(uint64_t*)0x7fff001fec80 = v15856;

    // 0x180ab9da0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v15164;

    // 0x180ab9dea: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t667;
    *(uint8_t*)0x7fff001fec9e = t668;
    *(uint8_t*)0x7fff001fec9d = t669;
    *(uint8_t*)0x7fff001fec9c = t670;
    *(uint8_t*)0x7fff001fec9b = t671;
    *(uint8_t*)0x7fff001fec9a = t672;
    *(uint8_t*)0x7fff001fec99 = t673;
    *(uint64_t*)0x7fff001fec98 = v15993;

    // 0x180ab9df4: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t674;
    *(uint8_t*)0x7fff001feca6 = t675;
    *(uint8_t*)0x7fff001feca5 = t676;
    *(uint8_t*)0x7fff001feca4 = t677;
    *(uint8_t*)0x7fff001feca3 = t678;
    *(uint8_t*)0x7fff001feca2 = t679;
    *(uint8_t*)0x7fff001feca1 = t680;
    *(uint64_t*)0x7fff001feca0 = v16012;

    // 0x180ab9e2a: mov ecx, edi
    *(bytes<0>*)<sym> = t681;

    // 0x180ab9e55: mov ecx, edi
    *(bytes<0>*)<sym> = t682;

    // 0x180ab9e8e: mov ecx, edi
    *(bytes<0>*)<sym> = t683;

    // 0x180ab9eaa: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t684;
    *(uint8_t*)0x7fff001fedde = t685;
    *(uint8_t*)0x7fff001feddd = t686;
    *(uint8_t*)0x7fff001feddc = t687;
    *(uint8_t*)0x7fff001feddb = t688;
    *(uint8_t*)0x7fff001fedda = t689;
    *(uint8_t*)0x7fff001fedd9 = t690;
    *(uint64_t*)0x7fff001fedd8 = v16099;

    // 0x180ab9ed1: mov ecx, edi
    *(bytes<0>*)<sym> = t691;

    // 0x180ab9f27: mov ecx, edi
    *(bytes<0>*)<sym> = t692;

    // 0x180ab9f42: cmp r13, rcx
    *(bytes<0>*)<sym> = t693;

    // 0x180ab9f76: and esi, r10d
    *(bytes<0>*)<sym> = t694;

    // 0x180ab9f79: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t695;
    *(uint8_t*)0x7fff001fedc6 = t696;
    *(uint8_t*)0x7fff001fedc5 = t697;
    *(uint8_t*)0x7fff001fedc4 = t698;
    *(uint8_t*)0x7fff001fedc3 = t699;
    *(uint8_t*)0x7fff001fedc2 = t700;
    *(uint8_t*)0x7fff001fedc1 = t701;
    *(uint64_t*)0x7fff001fedc0 = v16481;

    // 0x180ab9fb8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t702;
    *(uint8_t*)0x7fff001fee2e = t703;
    *(uint8_t*)0x7fff001fee2d = t704;
    *(uint8_t*)0x7fff001fee2c = t705;
    *(uint8_t*)0x7fff001fee2b = t706;
    *(uint8_t*)0x7fff001fee2a = t707;
    *(uint8_t*)0x7fff001fee29 = t708;
    *(uint64_t*)0x7fff001fee28 = v16565;

    // 0x180ab9fd9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16601;

    // 0x180ab9ff3: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xcc;
    *(uint8_t*)0x7fff001fecce = 0x39;
    *(uint8_t*)0x7fff001feccd = 0x30;
    *(uint8_t*)0x7fff001feccc = 0xbb;
    *(uint8_t*)0x7fff001feccb = 0xc;
    *(uint8_t*)0x7fff001fecca = 0x70;
    *(uint8_t*)0x7fff001fecc9 = 0x12;
    *(uint64_t*)0x7fff001fecc8 = v16634;

    // 0x180ab9ffd: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v16652;

    // 0x180aba034: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x76;
    *(uint8_t*)0x7fff001fedce = 0x89;
    *(uint8_t*)0x7fff001fedcd = 0xc4;
    *(uint8_t*)0x7fff001fedcc = 0x1a;
    *(uint8_t*)0x7fff001fedcb = 0x48;
    *(uint8_t*)0x7fff001fedca = 0xb;
    *(uint8_t*)0x7fff001fedc9 = 0x47;
    *(uint64_t*)0x7fff001fedc8 = v16711;

    // 0x180aba03c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t709;
    *(uint8_t*)0x7fff001fecd6 = t710;
    *(uint8_t*)0x7fff001fecd5 = t711;
    *(uint8_t*)0x7fff001fecd4 = t712;
    *(uint8_t*)0x7fff001fecd3 = t713;
    *(uint8_t*)0x7fff001fecd2 = t714;
    *(uint8_t*)0x7fff001fecd1 = t715;
    *(uint64_t*)0x7fff001fecd0 = v16724;

    // 0x180aba04a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t716;
    *(uint8_t*)0x7fff001fecc6 = t717;
    *(uint8_t*)0x7fff001fecc5 = t718;
    *(uint8_t*)0x7fff001fecc4 = t719;
    *(uint8_t*)0x7fff001fecc3 = t720;
    *(uint8_t*)0x7fff001fecc2 = t721;
    *(uint8_t*)0x7fff001fecc1 = t722;
    *(uint64_t*)0x7fff001fecc0 = v16737;

    // 0x180aba058: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t723;
    *(uint8_t*)0x7fff001fecde = t724;
    *(uint8_t*)0x7fff001fecdd = t725;
    *(uint8_t*)0x7fff001fecdc = t726;
    *(uint8_t*)0x7fff001fecdb = t727;
    *(uint8_t*)0x7fff001fecda = t728;
    *(uint8_t*)0x7fff001fecd9 = t729;
    *(uint64_t*)0x7fff001fecd8 = v16750;

    // 0x180aba066: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16763;

    // 0x180aba074: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16776;

    // 0x180aba089: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v16791;

    // 0x180aba097: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16804;

    // 0x180aba0a9: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t730;
    *(uint8_t*)0x7fff001fece6 = t731;
    *(uint8_t*)0x7fff001fece5 = t732;
    *(uint8_t*)0x7fff001fece4 = t733;
    *(uint8_t*)0x7fff001fece3 = t734;
    *(uint8_t*)0x7fff001fece2 = t735;
    *(uint8_t*)0x7fff001fece1 = t736;
    *(uint64_t*)0x7fff001fece0 = v16789;

    // 0x180aba0c2: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v16834;

    // 0x180aba0dd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x1c;
    *(uint8_t*)0x7fff001fed96 = 0xad;
    *(uint8_t*)0x7fff001fed95 = 0x59;
    *(uint8_t*)0x7fff001fed94 = 0xd;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0xe;
    *(uint8_t*)0x7fff001fed91 = 0x28;
    *(uint64_t*)0x7fff001fed90 = v16869;

    // 0x180aba136: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xb4;
    *(uint8_t*)0x7fff001fed9e = 0x1f;
    *(uint8_t*)0x7fff001fed9d = 0xd8;
    *(uint8_t*)0x7fff001fed9c = 0x69;
    *(uint8_t*)0x7fff001fed9b = 0x50;
    *(uint8_t*)0x7fff001fed9a = 0x8b;
    *(uint8_t*)0x7fff001fed99 = 0x82;
    *(uint64_t*)0x7fff001fed98 = v16980;

    // 0x180aba142: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180aba1a8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17107;

    // 0x180aba28b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v17380;

    // 0x180aba2e3: mov dword ptr [rsi + rcx], r10d
    *(uint32_t*)0x7fff001fece0 = 0x4f6cb8fb;

    // 0x180aba2fc: mov qword ptr [r8 + rsi], rcx
    *(uint64_t*)0x7fff001fece0 = v17465;

    // 0x180aba317: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6101ceef59f9afce;

    // 0x180aba32c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17523;

    // 0x180aba362: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xb6;
    *(uint8_t*)0x7fff001fed56 = 0x57;
    *(uint8_t*)0x7fff001fed55 = 0x5f;
    *(uint8_t*)0x7fff001fed54 = 0x4;
    *(uint8_t*)0x7fff001fed53 = 0x43;
    *(uint8_t*)0x7fff001fed52 = 0xda;
    *(uint8_t*)0x7fff001fed51 = 0xf;
    *(uint64_t*)0x7fff001fed50 = v17598;

    // 0x180aba36f: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t737;
    *(uint8_t*)0x7fff001feda6 = t738;
    *(uint8_t*)0x7fff001feda5 = t739;
    *(uint8_t*)0x7fff001feda4 = t740;
    *(uint8_t*)0x7fff001feda3 = t741;
    *(uint8_t*)0x7fff001feda2 = t742;
    *(uint8_t*)0x7fff001feda1 = t743;
    *(uint64_t*)0x7fff001feda0 = v17196;

    // 0x180aba37c: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t744;
    *(uint8_t*)0x7fff001fed86 = t745;
    *(uint8_t*)0x7fff001fed85 = t746;
    *(uint8_t*)0x7fff001fed84 = t747;
    *(uint8_t*)0x7fff001fed83 = t748;
    *(uint8_t*)0x7fff001fed82 = t749;
    *(uint8_t*)0x7fff001fed81 = t750;
    *(uint64_t*)0x7fff001fed80 = v17393;

    // 0x180aba425: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17830;

    // 0x180aba43c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x97f414b8a371195d;

    // 0x180aba443: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180aba48a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb5e1a643f4b82e95;

    // 0x180aba493: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180aba4a9: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v17290;

    // 0x180aba4dd: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0x7fff001fece7 = 0xe5;
    *(uint8_t*)0x7fff001fece6 = 0x85;
    *(uint8_t*)0x7fff001fece5 = 0x29;
    *(uint8_t*)0x7fff001fece4 = 0xa0;
    *(uint8_t*)0x7fff001fece3 = 0x32;
    *(uint8_t*)0x7fff001fece2 = 0x72;
    *(uint8_t*)0x7fff001fece1 = 0xa8;
    *(uint64_t*)0x7fff001fece0 = v18036;

    // 0x180aba4f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbb29a57778a33e5;

    // 0x180aba500: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180aba540: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x40;
    *(uint8_t*)0x7fff001fed4e = 0xe3;
    *(uint8_t*)0x7fff001fed4d = 0x4f;
    *(uint8_t*)0x7fff001fed4c = 0x4e;
    *(uint8_t*)0x7fff001fed4b = 0xa8;
    *(uint8_t*)0x7fff001fed4a = 0x41;
    *(uint8_t*)0x7fff001fed49 = 0x4e;
    *(uint64_t*)0x7fff001fed48 = v18168;

    // 0x180aba586: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t751;
    *(uint8_t*)0x7fff001fede6 = t752;
    *(uint8_t*)0x7fff001fede5 = t753;
    *(uint8_t*)0x7fff001fede4 = t754;
    *(uint8_t*)0x7fff001fede3 = t755;
    *(uint8_t*)0x7fff001fede2 = t756;
    *(uint8_t*)0x7fff001fede1 = t757;
    *(uint64_t*)0x7fff001fede0 = v18260;

    // 0x180aba5d2: movsd xmm0, qword ptr [rbp - 0x190]
    *(bytes<0>*)<sym> = t758;

    // 0x180aba5da: movsd xmm1, qword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t759;

    // 0x180aba606: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t760;
    *(uint8_t*)0x7fff001fed46 = t761;
    *(uint8_t*)0x7fff001fed45 = t762;
    *(uint8_t*)0x7fff001fed44 = t763;
    *(uint8_t*)0x7fff001fed43 = t764;
    *(uint8_t*)0x7fff001fed42 = t765;
    *(uint8_t*)0x7fff001fed41 = t766;
    *(uint64_t*)0x7fff001fed40 = v18398;

    // 0x180aba63d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18450;

    // 0x180aba6c6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18155;

    // 0x180aba6f9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t767;
    *(uint8_t*)0x7fff001fed3e = t768;
    *(uint8_t*)0x7fff001fed3d = t769;
    *(uint8_t*)0x7fff001fed3c = t770;
    *(uint8_t*)0x7fff001fed3b = t771;
    *(uint8_t*)0x7fff001fed3a = t772;
    *(uint8_t*)0x7fff001fed39 = t773;
    *(uint64_t*)0x7fff001fed38 = v18703;

    // 0x180aba755: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18806;

    // 0x180aba760: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18826;

    // 0x180aba7e6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v18934;

    // 0x180aba7fe: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19023;

    // 0x180aba818: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t774;

    // 0x180aba829: movups xmmword ptr [r12 + r13], xmm1
    *(uint8_t*)0x7fff001ff21f = t674;
    *(uint8_t*)0x7fff001ff21e = t675;
    *(uint8_t*)0x7fff001ff21d = t676;
    *(uint8_t*)0x7fff001ff21c = t677;
    *(uint8_t*)0x7fff001ff21b = t678;
    *(uint8_t*)0x7fff001ff21a = t679;
    *(uint8_t*)0x7fff001ff219 = t680;
    *(uint8_t*)0x7fff001ff218 = t775;
    *(uint8_t*)0x7fff001ff217 = t667;
    *(uint8_t*)0x7fff001ff216 = t668;
    *(uint8_t*)0x7fff001ff215 = t669;
    *(uint8_t*)0x7fff001ff214 = t670;
    *(uint8_t*)0x7fff001ff213 = t671;
    *(uint8_t*)0x7fff001ff212 = t672;
    *(uint8_t*)0x7fff001ff211 = t673;
    *(uint128_t*)0x7fff001ff210 = v19116;

    // 0x180aba845: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t776;
    *(uint8_t*)0x7fff001fee46 = t777;
    *(uint8_t*)0x7fff001fee45 = t778;
    *(uint8_t*)0x7fff001fee44 = t779;
    *(uint8_t*)0x7fff001fee43 = t780;
    *(uint8_t*)0x7fff001fee42 = t781;
    *(uint8_t*)0x7fff001fee41 = t782;
    *(uint64_t*)0x7fff001fee40 = v19176;

    // 0x180aba850: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t783;
    *(uint8_t*)0x7fff001feebe = t784;
    *(uint8_t*)0x7fff001feebd = t785;
    *(uint8_t*)0x7fff001feebc = t786;
    *(uint8_t*)0x7fff001feebb = t787;
    *(uint8_t*)0x7fff001feeba = t788;
    *(uint8_t*)0x7fff001feeb9 = t789;
    *(uint64_t*)0x7fff001feeb8 = v19189;

    // 0x180aba85b: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t790;
    *(uint8_t*)0x7fff001feec6 = t791;
    *(uint8_t*)0x7fff001feec5 = t792;
    *(uint8_t*)0x7fff001feec4 = t793;
    *(uint8_t*)0x7fff001feec3 = t794;
    *(uint8_t*)0x7fff001feec2 = t795;
    *(uint8_t*)0x7fff001feec1 = t796;
    *(uint64_t*)0x7fff001feec0 = v18645;

    // 0x180aba96a: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t797;
    *(uint8_t*)0x7fff001feefe = t798;
    *(uint8_t*)0x7fff001feefd = t799;
    *(uint8_t*)0x7fff001feefc = t800;
    *(uint8_t*)0x7fff001feefb = t801;
    *(uint8_t*)0x7fff001feefa = t802;
    *(uint8_t*)0x7fff001feef9 = t803;
    *(uint64_t*)0x7fff001feef8 = v19558;

    // 0x180aba97b: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = t804;
    *(uint8_t*)0x7fff001fef8e = t805;
    *(uint8_t*)0x7fff001fef8d = t806;
    *(uint8_t*)0x7fff001fef8c = t807;
    *(uint8_t*)0x7fff001fef8b = t808;
    *(uint8_t*)0x7fff001fef8a = t809;
    *(uint8_t*)0x7fff001fef89 = t810;
    *(uint64_t*)0x7fff001fef88 = v19237;

    // 0x180aba99e: mov qword ptr [r12 + 0x140], r14
    *(uint8_t*)0x7fff001fef87 = t811;
    *(uint8_t*)0x7fff001fef86 = t812;
    *(uint8_t*)0x7fff001fef85 = t813;
    *(uint8_t*)0x7fff001fef84 = t814;
    *(uint8_t*)0x7fff001fef83 = t815;
    *(uint8_t*)0x7fff001fef82 = t816;
    *(uint8_t*)0x7fff001fef81 = t817;
    *(uint64_t*)0x7fff001fef80 = v19229;

    // 0x180aba9c4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19414;

    // 0x180aba9ed: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t818;
    *(uint8_t*)0x7fff001fefce = t819;
    *(uint8_t*)0x7fff001fefcd = t820;
    *(uint8_t*)0x7fff001fefcc = t821;
    *(uint8_t*)0x7fff001fefcb = t822;
    *(uint8_t*)0x7fff001fefca = t823;
    *(uint8_t*)0x7fff001fefc9 = t824;
    *(uint64_t*)0x7fff001fefc8 = v19764;

    // 0x180aba9f5: mov qword ptr [r12 + 0x180], r9
    *(uint8_t*)0x7fff001fefc7 = t825;
    *(uint8_t*)0x7fff001fefc6 = t826;
    *(uint8_t*)0x7fff001fefc5 = t827;
    *(uint8_t*)0x7fff001fefc4 = t828;
    *(uint8_t*)0x7fff001fefc3 = t829;
    *(uint8_t*)0x7fff001fefc2 = t830;
    *(uint8_t*)0x7fff001fefc1 = t831;
    *(uint64_t*)0x7fff001fefc0 = v19756;

    // 0x180abaa45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v19852;

    // 0x1803f9c3a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x1803f9c3f;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t832;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t833;

    // 0x1803f9c47: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x1803f9c4c;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t834;
    *(uint8_t*)0x7fff001feff6 = t835;
    *(uint8_t*)0x7fff001feff5 = t836;
    *(uint8_t*)0x7fff001feff4 = t837;
    *(uint8_t*)0x7fff001feff3 = t838;
    *(uint8_t*)0x7fff001feff2 = t839;
    *(uint8_t*)0x7fff001feff1 = t840;
    *(uint64_t*)0x7fff001feff0 = v20131;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t841;
    *(uint8_t*)0x7fff001fefee = t842;
    *(uint8_t*)0x7fff001fefed = t843;
    *(uint8_t*)0x7fff001fefec = t844;
    *(uint8_t*)0x7fff001fefeb = t845;
    *(uint8_t*)0x7fff001fefea = t846;
    *(uint8_t*)0x7fff001fefe9 = t847;
    *(uint64_t*)0x7fff001fefe8 = v20135;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v20145;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t848;
    *(uint8_t*)0x7fff001fefde = t849;
    *(uint8_t*)0x7fff001fefdd = t850;
    *(uint8_t*)0x7fff001fefdc = t851;
    *(uint8_t*)0x7fff001fefdb = t852;
    *(uint8_t*)0x7fff001fefda = t853;
    *(uint8_t*)0x7fff001fefd9 = t854;
    *(uint64_t*)0x7fff001fefd8 = v20151;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t855;
    *(uint8_t*)0x7fff001fefd6 = t856;
    *(uint8_t*)0x7fff001fefd5 = t857;
    *(uint8_t*)0x7fff001fefd4 = t858;
    *(uint8_t*)0x7fff001fefd3 = t859;
    *(uint8_t*)0x7fff001fefd2 = t860;
    *(uint8_t*)0x7fff001fefd1 = t861;
    *(uint64_t*)0x7fff001fefd0 = v20109;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t862;
    *(uint8_t*)0x7fff001fefce = t863;
    *(uint8_t*)0x7fff001fefcd = t864;
    *(uint8_t*)0x7fff001fefcc = t865;
    *(uint8_t*)0x7fff001fefcb = t866;
    *(uint8_t*)0x7fff001fefca = t867;
    *(uint8_t*)0x7fff001fefc9 = t868;
    *(uint64_t*)0x7fff001fefc8 = v20143;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;
```

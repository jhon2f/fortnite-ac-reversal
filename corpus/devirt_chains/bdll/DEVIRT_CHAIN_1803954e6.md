# Devirtualized pseudocode — chain bdll_1803954e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803954e6` |
| seed | `0x1c493320daf7cd81` |
| insns_emulated | `7296` |
| expected_insns | `4862` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 4337 |
| raw mem_writes | 8648 |
| stmts after lifting | 8421 |
| constant-only writes before fold | 6009 |
| constant-only writes after fold  | 6009 |
| byte-stores coalesced | 437 |
| stmts killed by DCE | 4904 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd500
```

## CSE common sub-expressions

```
    t1 = -(v10049)
    t2 = (v10120 + v10049)
    t3 = -(v10145)
    t4 = (v10864 * v10848)
    t5 = (v10195 + v10872)
    t6 = (v10840 - v10872)
    t7 = (v10856 - v10872)
    t8 = -(v10872)
    t9 = (v10900 + v10866)
   t10 = (v10876 + v10925)
   t11 = (v10892 - v10925)
   t12 = (v10908 - v10925)
   t13 = (v10931 + v10957)
   t14 = (v10947 - v10957)
   t15 = (v11001 + v10961)
   t16 = -(v11026)
   t17 = (v11070 * v11026)
   t18 = -(v11094)
   t19 = (v11104 + v11100)
   t20 = (v11062 - v11094)
   t21 = (v11078 - v11094)
   t22 = (v11120 + v11094)
   t23 = (v11136 - v11152)
   t24 = (v11112 - v11152)
   t25 = (v11144 + v11152)
   t26 = (v11164 - v11182)
   t27 = (v11172 + v11182)
   t28 = (v11194 + v11202)
   t29 = -(v11466)
   t30 = (v11478 + v11466)
   t31 = -(v11503)
   t32 = (v11547 * v11503)
   t33 = -(v11573)
   t34 = (v11581 + v11577)
   t35 = (v11539 - v11573)
   t36 = (v11555 - v11573)
   t37 = (v11609 - v11605)
   t38 = (v11589 - v11605)
   t39 = (v11629 - v11625)
   t40 = (v11649 + v11573)
   t41 = (v11657 + v11605)
   t42 = (v11665 + v11625)
   t43 = (v11673 + v11645)
   t44 = -(v11702)
   t45 = (v11712 + v11702)
   t46 = (v23842 ^ v23838)
   t47 = (v23844 * v23838)
   t48 = (v23873 >> 0x32)
   t49 = (v23884 >> 0x20)
   t50 = zext<?>(v23893)
   t51 = (v23886 >> (zext<64>(extract<7:0>(v23877)) & 0x3f))
   t52 = (v23905 ^ v23903)
   t53 = (v23909 * v23903)
   t54 = (v23920 >> 0x32)
   t55 = (v23896 ^ v23851)
   t56 = (v23938 >> 0x20)
   t57 = zext<?>(v23947)
   t58 = (v23940 >> (zext<64>(extract<7:0>(v23924)) & 0x3f))
   t59 = (v23931 * v23838)
   t60 = (v23950 ^ v23916)
   t61 = (v23961 * v23903)
   t62 = (v23957 ^ v23968)
   t63 = (v24037 ^ v24030)
   t64 = concat(0x0, ((v24051 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v24066)
   t66 = (v24078 ^ v24076)
   t67 = (v24080 * v24076)
   t68 = (v24091 >> 0x32)
   t69 = (v24102 >> 0x20)
   t70 = zext<?>(v24111)
   t71 = (v24104 >> (zext<64>(extract<7:0>(v24095)) & 0x3f))
   t72 = (v24114 ^ v24087)
   t73 = (v24127 * v24076)
   t74 = zext<?>(v24140)
   t75 = (v24134 ^ v23968)
   t76 = (v24155 ^ v24148)
   t77 = concat(0x0, ((v24169 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v24184)
   t79 = (v24196 ^ v24194)
   t80 = (v24198 * v24194)
   t81 = (v24209 >> 0x32)
   t82 = (v24237 >> 0x20)
   t83 = zext<?>(v24246)
   t84 = (v24239 >> (zext<64>(extract<7:0>(v24213)) & 0x3f))
   t85 = (v24249 ^ v24205)
   t86 = (v24256 * v24194)
   t87 = (v24263 ^ v23968)
   t88 = (v24274 ^ v24267)
   t89 = concat(0x0, ((v24288 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v24303)
   t91 = (v24315 ^ v24313)
   t92 = (v24317 * v24313)
   t93 = (v24328 >> 0x32)
   t94 = (v24354 >> 0x20)
   t95 = zext<?>(v24363)
   t96 = (v24356 >> (zext<64>(extract<7:0>(v24332)) & 0x3f))
   t97 = zext<?>(v24375)
   t98 = zext<?>(v24383)
   t99 = (v24366 ^ v24324)
  t100 = (v24402 * v24313)
  t101 = (v24409 ^ v23968)
  t102 = concat(extract<63:8>(v24185), 0x68)
  t103 = zext<?>(v24462)
  t104 = (v24420 - v24433)
  t105 = zext<?>(v24515)
  t106 = (v24525 + v24472)
  t107 = zext<?>(v24588)
  t108 = zext<?>(v24680)
  t109 = (v24527 * v24384)
  t110 = (v24742 + v24433)
  t111 = (v24765 - v24757)
  t112 = (v24757 + v24795)
  t113 = (v24832 - v24830)
  t114 = (v24869 ^ v24865)
  t115 = (v24871 * v24865)
  t116 = (v24901 >> 0x3c)
  t117 = (v24912 - v24857)
  t118 = (v24922 >> 0x20)
  t119 = zext<?>(v24931)
  t120 = (v24924 >> (zext<64>(extract<7:0>(v24905)) & 0x3f))
  t121 = (v24943 ^ v24941)
  t122 = (v24945 * v24941)
  t123 = (v24956 >> 0x3c)
  t124 = (v24934 ^ v24878)
  t125 = (v24967 * v24865)
  t126 = (v24978 >> 0x20)
  t127 = zext<?>(v24987)
  t128 = (v24980 >> (zext<64>(extract<7:0>(v24960)) & 0x3f))
  t129 = (v24990 ^ v24952)
  t130 = (v24997 * v24941)
  t131 = (v25004 ^ v24974)
  t132 = concat(0x0, ((v25069 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v25073)
  t134 = (v25078 ^ v25076)
  t135 = (v25080 * v25076)
  t136 = (v25091 >> 0x3c)
  t137 = (v25112 >> 0x20)
  t138 = zext<?>(v25121)
  t139 = (v25114 >> (zext<64>(extract<7:0>(v25095)) & 0x3f))
  t140 = (v25124 ^ v25087)
  t141 = (v25131 * v25076)
  t142 = (v25138 ^ v24974)
  t143 = concat(0x0, ((v25164 == 1) ? 0x1 : 0x0))
  t144 = (v25181 ^ v25179)
  t145 = (v25185 * v25179)
  t146 = (v25196 >> 0x3c)
  t147 = (v25230 >> 0x20)
  t148 = zext<?>(v25239)
  t149 = (v25232 >> (zext<64>(extract<7:0>(v25200)) & 0x3f))
  t150 = (v25242 ^ v25192)
  t151 = (v25272 * v25179)
  t152 = zext<?>(v25287)
  t153 = (v25279 ^ v24974)
  t154 = concat(0x0, ((v25317 == 1) ? 0x1 : 0x0))
  t155 = -(v25340)
  t156 = (v25405 ^ v25403)
  t157 = (v25407 * v25403)
  t158 = (v25418 >> 0x3c)
  t159 = zext<?>(v25431)
  t160 = zext<?>(v25434)
  t161 = (v25442 >> 0x20)
  t162 = zext<?>(v25451)
  t163 = (v25444 >> (zext<64>(extract<7:0>(v25422)) & 0x3f))
  t164 = zext<?>(v25461)
  t165 = (v25454 ^ v25414)
  t166 = (v25480 * v25403)
  t167 = (v25487 ^ v24974)
  t168 = (v25509 - v24757)
  t169 = (v25511 - v25519)
  t170 = (v25531 - v25539)
  t171 = (v25549 + v25541)
  t172 = (v24757 + v15379)
  t173 = (v25559 + v25519)
  t174 = (v25575 + v25539)
  t175 = (v25591 + v25583)
  t176 = (v25551 * v25462)
  t177 = (v25593 + v25601)
  t178 = zext<?>(v25626)
  t179 = zext<?>(v25634)
  t180 = zext<?>(v25642)
  t181 = zext<?>(v25666)
  t182 = (v25685 | v23998)
  t183 = (v25687 | v25705)
  t184 = zext<?>(v25723)
  t185 = (v25724 | v25731)
  t186 = (v25742 | v25707)
  t187 = (v25758 * v25760)
  t188 = (v25766 | v25768)
  t189 = (v25777 * v25760)
  t190 = (v25785 * v25783)
  t191 = (v25787 + v25762)
  t192 = (v25779 * v25756)
  t193 = (v25803 * v25760)
  t194 = (v25805 + v25799)
  t195 = (v25783 * v25760)
  t196 = (v25817 + v25799)
  t197 = (v25851 | v25019)
  t198 = (v25843 * v25853)
  t199 = (v25860 + v25835)
  t200 = (v25885 | v25733)
  t201 = zext<?>(v25901)
  t202 = concat(extract<63:8>(v25902), (((v24051 == 1) ? 0x1 : 0x0) & 0x1))
  t203 = zext<?>(v25911)
  t204 = concat(extract<63:8>(v25912), (((v24288 == 1) ? 0x1 : 0x0) & (((v24051 == 1) ? 0x1 : 0x0) & 0x1)))
  t205 = zext<?>(v25942)
  t206 = zext<?>(v25945)
  t207 = (v25946 | v25768)
  t208 = (v25987 | v25899)
  t209 = (v26001 * v25994)
  t210 = (v25994 * v26007)
  t211 = extract<127:64>((zext<?>(v25994) * 0x7a97e4fb63601edc))
  t212 = (v26010 + v26003)
  t213 = (v26009 + v26022)
  t214 = ((v26032 + v26014) + zext<?>(v26026))
  t215 = (v26097 * v26099)
  t216 = (v26101 * v25853)
  t217 = (v26105 + v26099)
  t218 = (v26128 - v26130)
  t219 = (v26146 * v26130)
  t220 = (v26148 - v26140)
  t221 = (v26140 + v26130)
  t222 = -(v26176)
  t223 = (v26186 - v26130)
  t224 = (v26202 * v26130)
  t225 = (v26204 - v26176)
  t226 = (v26168 + v26220)
  t227 = (v26208 - v26220)
  t228 = (v26232 * v26240)
  t229 = (v26242 + v26224)
  t230 = (v26260 + v26270)
  t231 = -(v26270)
  t232 = (v26284 * v26240)
  t233 = (v26292 + v26274)
  t234 = (v26337 | v26144)
  t235 = (v26348 | v25749)
  t236 = (v26362 * v26355)
  t237 = (v26368 + v26364)
  t238 = (v26370 * v15580)
  t239 = (v26395 * v26397)
  t240 = (v26403 * v26397)
  t241 = (v26411 * v26409)
  t242 = (v26413 + v26399)
  t243 = (v26405 * v26393)
  t244 = (v26429 * v26397)
  t245 = (v26397 * v26409)
  t246 = (v26431 + v26425)
  t247 = (v26435 + v26425)
  t248 = (v26467 * v26323)
  t249 = (v26475 + v26459)
  t250 = (v26498 * v26500)
  t251 = (v26502 * v26323)
  t252 = (v26506 + v26500)
  t253 = (v26518 * v26355)
  t254 = (v26524 + v26520)
  t255 = (v26526 * v15621)
  t256 = (v26656 * v26355)
  t257 = (v26662 + v26658)
  t258 = (v26664 * v15636)
  t259 = (v26726 | v24046)
  t260 = zext<?>(v26737)
  t261 = (v26728 | v24283)
  t262 = concat(0x7fff001fee, ((v26761 == 0) ? 0x1 : 0x0))
  t263 = concat(0x7fff001fee, (((v26761 == 0) ? 0x1 : 0x0) & 0xe4))
  t264 = zext<?>(v26943)
  t265 = (v26944 | v26738)
  t266 = (v26718 * v26953)
  t267 = (v26953 * v26695)
  t268 = extract<127:64>((zext<?>(v26953) * 0xffffffffb5ff2656))
  t269 = (v26965 + v26960)
  t270 = (v26964 + v26687)
  t271 = (v26969 + zext<?>(v26979))
  t272 = (v27213 * v27221)
  t273 = -(v27223)
  t274 = (v27235 + v27227)
  t275 = (v27245 | v27221)
  t276 = (v27281 * v27272)
  t277 = (v27197 + v27283)
  t278 = (v27293 - v27283)
  t279 = (v27309 * v25853)
  t280 = (v27317 + v27301)
  t281 = zext<?>(v27378)
  t282 = zext<?>(v27381)
  t283 = zext<?>(v27389)
  t284 = zext<?>(v27392)
  t285 = zext<?>(v27400)
  t286 = (v27514 + v24413)
  t287 = zext<?>(v27554)
  t288 = zext<?>(v27557)
  t289 = zext<?>(v27566)
  t290 = (v27522 >> 0x20)
  t291 = zext<?>(v27585)
  t292 = zext<?>(v27594)
  t293 = zext<?>(v27599)
  t294 = zext<?>(v27609)
  t295 = zext<?>(v27618)
  t296 = (v27486 + v25491)
  t297 = zext<?>(v27671)
  t298 = zext<?>(v27674)
  t299 = zext<?>(v27683)
  t300 = zext<?>(v27692)
  t301 = zext<?>(v27701)
  t302 = zext<?>(v27732)
  t303 = zext<?>(v27737)
  t304 = zext<?>(v27770)
  t305 = (v27653 >> 0x20)
  t306 = zext<?>(v27790)
  t307 = zext<?>(v27799)
  t308 = zext<?>(v27808)
  t309 = zext<?>(v27833)
  t310 = zext<?>(v27838)
  t311 = zext<?>(v27854)
  t312 = (v27227 - v27247)
  t313 = (v27884 + v27876)
  t314 = (v27906 + v27898)
  t315 = (v27898 - v27916)
  t316 = (v27928 + v27920)
  t317 = (v27930 * v27730)
  t318 = (v27942 + v27223)
  t319 = (v27950 + v27247)
  t320 = (v27966 + v27916)
  t321 = (v27974 + v27938)
  t322 = (v27990 + v27982)
  t323 = (v27992 + v25605)
  t324 = zext<?>(v28094)
  t325 = (v28201 * v28199)
  t326 = (v28207 >> 0x20)
  t327 = (v28216 >> 0x3c)
  t328 = (v28209 >> (zext<64>(extract<7:0>(v28218)) & 0x3f))
  t329 = (v28225 ^ v28203)
  t330 = (v28232 * v28199)
  t331 = (v28239 ^ v28197)
  t332 = (v28250 * v28243)
  t333 = -(v28252)
  t334 = (v28268 * v28243)
  t335 = -(v28270)
  t336 = (v28286 * v28243)
  t337 = -(v28288)
  t338 = (v28304 * v28243)
  t339 = -(v28306)
  t340 = (v28322 * v28243)
  t341 = (v28328 ^ v28197)
  t342 = (v28330 ^ v28324)
  t343 = (v28344 * v28243)
  t344 = (v28350 - v28346)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2050)
  t353 = extract<55:48>(v2050)
  t354 = extract<47:40>(v2050)
  t355 = extract<39:32>(v2050)
  t356 = extract<31:24>(v2050)
  t357 = extract<23:16>(v2050)
  t358 = extract<15:8>(v2050)
  t359 = extract<63:56>(v2056)
  t360 = extract<55:48>(v2056)
  t361 = extract<47:40>(v2056)
  t362 = extract<39:32>(v2056)
  t363 = extract<31:24>(v2056)
  t364 = extract<23:16>(v2056)
  t365 = extract<15:8>(v2056)
  t366 = extract<63:56>(v2048)
  t367 = extract<55:48>(v2048)
  t368 = extract<47:40>(v2048)
  t369 = extract<39:32>(v2048)
  t370 = extract<31:24>(v2048)
  t371 = extract<23:16>(v2048)
  t372 = extract<15:8>(v2048)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<63:56>(v2055)
  t381 = extract<55:48>(v2055)
  t382 = extract<47:40>(v2055)
  t383 = extract<39:32>(v2055)
  t384 = extract<31:24>(v2055)
  t385 = extract<23:16>(v2055)
  t386 = extract<15:8>(v2055)
  t387 = extract<63:56>(v2054)
  t388 = extract<55:48>(v2054)
  t389 = extract<47:40>(v2054)
  t390 = extract<39:32>(v2054)
  t391 = extract<31:24>(v2054)
  t392 = extract<23:16>(v2054)
  t393 = extract<15:8>(v2054)
  t394 = extract<63:56>(v2051)
  t395 = extract<55:48>(v2051)
  t396 = extract<47:40>(v2051)
  t397 = extract<39:32>(v2051)
  t398 = extract<31:24>(v2051)
  t399 = extract<23:16>(v2051)
  t400 = extract<15:8>(v2051)
  t401 = extract<63:56>(v2247)
  t402 = extract<55:48>(v2247)
  t403 = extract<47:40>(v2247)
  t404 = extract<39:32>(v2247)
  t405 = extract<31:24>(v2247)
  t406 = extract<23:16>(v2247)
  t407 = extract<15:8>(v2247)
  t408 = extract<63:56>(v2058)
  t409 = extract<55:48>(v2058)
  t410 = extract<47:40>(v2058)
  t411 = extract<39:32>(v2058)
  t412 = extract<31:24>(v2058)
  t413 = extract<23:16>(v2058)
  t414 = extract<15:8>(v2058)
  t415 = extract<63:56>(v2053)
  t416 = extract<55:48>(v2053)
  t417 = extract<47:40>(v2053)
  t418 = extract<39:32>(v2053)
  t419 = extract<31:24>(v2053)
  t420 = extract<23:16>(v2053)
  t421 = extract<15:8>(v2053)
  t422 = extract<63:56>(v2057)
  t423 = extract<55:48>(v2057)
  t424 = extract<47:40>(v2057)
  t425 = extract<39:32>(v2057)
  t426 = extract<31:24>(v2057)
  t427 = extract<23:16>(v2057)
  t428 = extract<15:8>(v2057)
  t429 = extract<63:56>(v3606)
  t430 = extract<55:48>(v3606)
  t431 = extract<47:40>(v3606)
  t432 = extract<39:32>(v3606)
  t433 = extract<31:24>(v3606)
  t434 = extract<23:16>(v3606)
  t435 = extract<15:8>(v3606)
  t436 = extract<63:56>(v3619)
  t437 = extract<55:48>(v3619)
  t438 = extract<47:40>(v3619)
  t439 = extract<39:32>(v3619)
  t440 = extract<31:24>(v3619)
  t441 = extract<23:16>(v3619)
  t442 = extract<15:8>(v3619)
  t443 = extract<63:56>(v3645)
  t444 = extract<55:48>(v3645)
  t445 = extract<47:40>(v3645)
  t446 = extract<39:32>(v3645)
  t447 = extract<31:24>(v3645)
  t448 = extract<23:16>(v3645)
  t449 = extract<15:8>(v3645)
  t450 = extract<63:56>(v3658)
  t451 = extract<55:48>(v3658)
  t452 = extract<47:40>(v3658)
  t453 = extract<39:32>(v3658)
  t454 = extract<31:24>(v3658)
  t455 = extract<23:16>(v3658)
  t456 = extract<15:8>(v3658)
  t457 = extract<63:56>(v3684)
  t458 = extract<55:48>(v3684)
  t459 = extract<47:40>(v3684)
  t460 = extract<39:32>(v3684)
  t461 = extract<31:24>(v3684)
  t462 = extract<23:16>(v3684)
  t463 = extract<15:8>(v3684)
  t464 = extract<63:56>(v3697)
  t465 = extract<55:48>(v3697)
  t466 = extract<47:40>(v3697)
  t467 = extract<39:32>(v3697)
  t468 = extract<31:24>(v3697)
  t469 = extract<23:16>(v3697)
  t470 = extract<15:8>(v3697)
  t471 = extract<63:56>(v3710)
  t472 = extract<55:48>(v3710)
  t473 = extract<47:40>(v3710)
  t474 = extract<39:32>(v3710)
  t475 = extract<31:24>(v3710)
  t476 = extract<23:16>(v3710)
  t477 = extract<15:8>(v3710)
  t478 = extract<63:56>(v3723)
  t479 = extract<55:48>(v3723)
  t480 = extract<47:40>(v3723)
  t481 = extract<39:32>(v3723)
  t482 = extract<31:24>(v3723)
  t483 = extract<23:16>(v3723)
  t484 = extract<15:8>(v3723)
  t485 = extract<63:56>(v10124)
  t486 = extract<55:48>(v10124)
  t487 = extract<47:40>(v10124)
  t488 = extract<39:32>(v10124)
  t489 = extract<31:24>(v10124)
  t490 = extract<23:16>(v10124)
  t491 = extract<15:8>(v10124)
  t492 = extract<63:56>(v11005)
  t493 = extract<55:48>(v11005)
  t494 = extract<47:40>(v11005)
  t495 = extract<39:32>(v11005)
  t496 = extract<31:24>(v11005)
  t497 = extract<23:16>(v11005)
  t498 = extract<15:8>(v11005)
  t499 = extract<63:56>(v11208)
  t500 = extract<55:48>(v11208)
  t501 = extract<47:40>(v11208)
  t502 = extract<39:32>(v11208)
  t503 = extract<31:24>(v11208)
  t504 = extract<23:16>(v11208)
  t505 = extract<15:8>(v11208)
  t506 = extract<63:56>(v11296)
  t507 = extract<55:48>(v11296)
  t508 = extract<47:40>(v11296)
  t509 = extract<39:32>(v11296)
  t510 = extract<31:24>(v11296)
  t511 = extract<23:16>(v11296)
  t512 = extract<15:8>(v11296)
  t513 = extract<63:56>(v11482)
  t514 = extract<55:48>(v11482)
  t515 = extract<47:40>(v11482)
  t516 = extract<39:32>(v11482)
  t517 = extract<31:24>(v11482)
  t518 = extract<23:16>(v11482)
  t519 = extract<15:8>(v11482)
  t520 = extract<63:56>(v11681)
  t521 = extract<55:48>(v11681)
  t522 = extract<47:40>(v11681)
  t523 = extract<39:32>(v11681)
  t524 = extract<31:24>(v11681)
  t525 = extract<23:16>(v11681)
  t526 = extract<15:8>(v11681)
  t527 = extract<63:56>(v11716)
  t528 = extract<55:48>(v11716)
  t529 = extract<47:40>(v11716)
  t530 = extract<39:32>(v11716)
  t531 = extract<31:24>(v11716)
  t532 = extract<23:16>(v11716)
  t533 = extract<15:8>(v11716)
  t534 = extract<63:56>(v11812)
  t535 = extract<55:48>(v11812)
  t536 = extract<47:40>(v11812)
  t537 = extract<39:32>(v11812)
  t538 = extract<31:24>(v11812)
  t539 = extract<23:16>(v11812)
  t540 = extract<15:8>(v11812)
  t541 = extract<63:56>(v14114)
  t542 = extract<55:48>(v14114)
  t543 = extract<47:40>(v14114)
  t544 = extract<39:32>(v14114)
  t545 = extract<31:24>(v14114)
  t546 = extract<23:16>(v14114)
  t547 = extract<15:8>(v14114)
  t548 = extract<63:56>(v14127)
  t549 = extract<55:48>(v14127)
  t550 = extract<47:40>(v14127)
  t551 = extract<39:32>(v14127)
  t552 = extract<31:24>(v14127)
  t553 = extract<23:16>(v14127)
  t554 = extract<15:8>(v14127)
  t555 = extract<63:56>(v14140)
  t556 = extract<55:48>(v14140)
  t557 = extract<47:40>(v14140)
  t558 = extract<39:32>(v14140)
  t559 = extract<31:24>(v14140)
  t560 = extract<23:16>(v14140)
  t561 = extract<15:8>(v14140)
  t562 = extract<63:56>(v14153)
  t563 = extract<55:48>(v14153)
  t564 = extract<47:40>(v14153)
  t565 = extract<39:32>(v14153)
  t566 = extract<31:24>(v14153)
  t567 = extract<23:16>(v14153)
  t568 = extract<15:8>(v14153)
  t569 = extract<63:56>(v14179)
  t570 = extract<55:48>(v14179)
  t571 = extract<47:40>(v14179)
  t572 = extract<39:32>(v14179)
  t573 = extract<31:24>(v14179)
  t574 = extract<23:16>(v14179)
  t575 = extract<15:8>(v14179)
  t576 = extract<63:56>(v14192)
  t577 = extract<55:48>(v14192)
  t578 = extract<47:40>(v14192)
  t579 = extract<39:32>(v14192)
  t580 = extract<31:24>(v14192)
  t581 = extract<23:16>(v14192)
  t582 = extract<15:8>(v14192)
  t583 = extract<63:56>(v14205)
  t584 = extract<55:48>(v14205)
  t585 = extract<47:40>(v14205)
  t586 = extract<39:32>(v14205)
  t587 = extract<31:24>(v14205)
  t588 = extract<23:16>(v14205)
  t589 = extract<15:8>(v14205)
  t590 = extract<63:56>(v14218)
  t591 = extract<55:48>(v14218)
  t592 = extract<47:40>(v14218)
  t593 = extract<39:32>(v14218)
  t594 = extract<31:24>(v14218)
  t595 = extract<23:16>(v14218)
  t596 = extract<15:8>(v14218)
  t597 = extract<63:56>(v15352)
  t598 = extract<55:48>(v15352)
  t599 = extract<47:40>(v15352)
  t600 = extract<39:32>(v15352)
  t601 = extract<31:24>(v15352)
  t602 = extract<23:16>(v15352)
  t603 = extract<15:8>(v15352)
  t604 = extract<63:56>(v15392)
  t605 = extract<55:48>(v15392)
  t606 = extract<47:40>(v15392)
  t607 = extract<39:32>(v15392)
  t608 = extract<31:24>(v15392)
  t609 = extract<23:16>(v15392)
  t610 = extract<15:8>(v15392)
  t611 = extract<63:56>(v15431)
  t612 = extract<55:48>(v15431)
  t613 = extract<47:40>(v15431)
  t614 = extract<39:32>(v15431)
  t615 = extract<31:24>(v15431)
  t616 = extract<23:16>(v15431)
  t617 = extract<15:8>(v15431)
  t618 = extract<63:56>(v15539)
  t619 = extract<55:48>(v15539)
  t620 = extract<47:40>(v15539)
  t621 = extract<39:32>(v15539)
  t622 = extract<31:24>(v15539)
  t623 = extract<23:16>(v15539)
  t624 = extract<15:8>(v15539)
  t625 = extract<63:56>(v15554)
  t626 = extract<55:48>(v15554)
  t627 = extract<47:40>(v15554)
  t628 = extract<39:32>(v15554)
  t629 = extract<31:24>(v15554)
  t630 = extract<23:16>(v15554)
  t631 = extract<15:8>(v15554)
  t632 = extract<63:56>(v15580)
  t633 = extract<55:48>(v15580)
  t634 = extract<47:40>(v15580)
  t635 = extract<39:32>(v15580)
  t636 = extract<31:24>(v15580)
  t637 = extract<23:16>(v15580)
  t638 = extract<15:8>(v15580)
  t639 = extract<63:56>(v15593)
  t640 = extract<55:48>(v15593)
  t641 = extract<47:40>(v15593)
  t642 = extract<39:32>(v15593)
  t643 = extract<31:24>(v15593)
  t644 = extract<23:16>(v15593)
  t645 = extract<15:8>(v15593)
  t646 = extract<63:56>(v15608)
  t647 = extract<55:48>(v15608)
  t648 = extract<47:40>(v15608)
  t649 = extract<39:32>(v15608)
  t650 = extract<31:24>(v15608)
  t651 = extract<23:16>(v15608)
  t652 = extract<15:8>(v15608)
  t653 = extract<63:56>(v15621)
  t654 = extract<55:48>(v15621)
  t655 = extract<47:40>(v15621)
  t656 = extract<39:32>(v15621)
  t657 = extract<31:24>(v15621)
  t658 = extract<23:16>(v15621)
  t659 = extract<15:8>(v15621)
  t660 = extract<63:56>(v15636)
  t661 = extract<55:48>(v15636)
  t662 = extract<47:40>(v15636)
  t663 = extract<39:32>(v15636)
  t664 = extract<31:24>(v15636)
  t665 = extract<23:16>(v15636)
  t666 = extract<15:8>(v15636)
  t667 = extract<31:0>(v23877)
  t668 = extract<31:0>(v23924)
  t669 = extract<63:56>(v24046)
  t670 = extract<55:48>(v24046)
  t671 = extract<47:40>(v24046)
  t672 = extract<39:32>(v24046)
  t673 = extract<31:24>(v24046)
  t674 = extract<23:16>(v24046)
  t675 = extract<15:8>(v24046)
  t676 = extract<31:0>(v24064)
  t677 = extract<31:0>(v24095)
  t678 = (v24066 & 0x1)
  t679 = extract<63:56>(v24164)
  t680 = extract<55:48>(v24164)
  t681 = extract<47:40>(v24164)
  t682 = extract<39:32>(v24164)
  t683 = extract<31:24>(v24164)
  t684 = extract<23:16>(v24164)
  t685 = extract<15:8>(v24164)
  t686 = extract<31:0>(v24182)
  t687 = extract<31:0>(v24213)
  t688 = extract<63:56>(v24283)
  t689 = extract<55:48>(v24283)
  t690 = extract<47:40>(v24283)
  t691 = extract<39:32>(v24283)
  t692 = extract<31:24>(v24283)
  t693 = extract<23:16>(v24283)
  t694 = extract<15:8>(v24283)
  t695 = extract<31:0>(v24301)
  t696 = extract<31:0>(v24332)
  t697 = (v24184 & v24303)
  t698 = (v24375 & v24140)
  t699 = extract<63:56>(v24384)
  t700 = extract<55:48>(v24384)
  t701 = extract<47:40>(v24384)
  t702 = extract<39:32>(v24384)
  t703 = extract<31:24>(v24383)
  t704 = extract<23:16>(v24383)
  t705 = extract<15:8>(v24383)
  t706 = extract<63:56>(v24413)
  t707 = extract<55:48>(v24413)
  t708 = extract<47:40>(v24413)
  t709 = extract<39:32>(v24413)
  t710 = extract<31:24>(v24413)
  t711 = extract<23:16>(v24413)
  t712 = extract<15:8>(v24413)
  t713 = extract<31:0>(v24460)
  t714 = extract<63:56>(v24795)
  t715 = extract<55:48>(v24795)
  t716 = extract<47:40>(v24795)
  t717 = extract<39:32>(v24795)
  t718 = extract<31:24>(v24795)
  t719 = extract<23:16>(v24795)
  t720 = extract<15:8>(v24795)
  t721 = extract<31:0>(v24905)
  t722 = extract<31:0>(v24960)
  t723 = extract<63:56>(v25032)
  t724 = extract<55:48>(v25032)
  t725 = extract<47:40>(v25032)
  t726 = extract<39:32>(v25032)
  t727 = extract<31:24>(v25032)
  t728 = extract<23:16>(v25032)
  t729 = extract<15:8>(v25032)
  t730 = (v25047 - v25054)
  t731 = extract<31:0>(v25071)
  t732 = extract<31:0>(v25095)
  t733 = (v25142 - v25149)
  t734 = extract<31:0>(v25200)
  t735 = (v25073 & 0x1)
  t736 = (v25295 - v25302)
  t737 = extract<63:56>(v25384)
  t738 = extract<55:48>(v25384)
  t739 = extract<47:40>(v25384)
  t740 = extract<39:32>(v25384)
  t741 = extract<31:24>(v25384)
  t742 = extract<23:16>(v25384)
  t743 = extract<15:8>(v25384)
  t744 = extract<31:0>(v25429)
  t745 = (v25431 & extract<31:0>(v25336))
  t746 = extract<31:0>(v25422)
  t747 = (v25434 & v25287)
  t748 = extract<63:56>(v25462)
  t749 = extract<55:48>(v25462)
  t750 = extract<47:40>(v25462)
  t751 = extract<39:32>(v25462)
  t752 = extract<31:24>(v25461)
  t753 = extract<23:16>(v25461)
  t754 = extract<15:8>(v25461)
  t755 = extract<63:56>(v25491)
  t756 = extract<55:48>(v25491)
  t757 = extract<47:40>(v25491)
  t758 = extract<39:32>(v25491)
  t759 = extract<31:24>(v25491)
  t760 = extract<23:16>(v25491)
  t761 = extract<15:8>(v25491)
  t762 = extract<63:56>(v25605)
  t763 = extract<55:48>(v25605)
  t764 = extract<47:40>(v25605)
  t765 = extract<39:32>(v25605)
  t766 = extract<31:24>(v25605)
  t767 = extract<23:16>(v25605)
  t768 = extract<15:8>(v25605)
  t769 = (extract<31:0>(v25624) & v25073)
  t770 = (extract<31:0>(v25336) & 0x1)
  t771 = (v25626 & v25634)
  t772 = (v25642 | 0x1)
  t773 = extract<63:56>(v25667)
  t774 = extract<55:48>(v25667)
  t775 = extract<47:40>(v25667)
  t776 = extract<39:32>(v25667)
  t777 = extract<31:24>(v25666)
  t778 = extract<23:16>(v25666)
  t779 = extract<15:8>(v25666)
  t780 = extract<63:56>(v25687)
  t781 = extract<55:48>(v25687)
  t782 = extract<47:40>(v25687)
  t783 = extract<39:32>(v25687)
  t784 = extract<31:24>(v25687)
  t785 = extract<23:16>(v25687)
  t786 = extract<15:8>(v25687)
  t787 = (0x1 | v25666)
  t788 = extract<63:56>(v25853)
  t789 = extract<55:48>(v25853)
  t790 = extract<47:40>(v25853)
  t791 = extract<39:32>(v25853)
  t792 = extract<31:24>(v25853)
  t793 = extract<23:16>(v25853)
  t794 = extract<15:8>(v25853)
  t795 = (((v24288 == 1) ? 0x1 : 0x0) & (((v24051 == 1) ? 0x1 : 0x0) & 0x1))
  t796 = zext<?>(v25941)
  t797 = (v25942 & extract<31:0>(v24182))
  t798 = extract<63:56>(v26109)
  t799 = extract<55:48>(v26109)
  t800 = extract<47:40>(v26109)
  t801 = extract<39:32>(v26109)
  t802 = extract<31:24>(v26109)
  t803 = extract<23:16>(v26109)
  t804 = extract<15:8>(v26109)
  t805 = extract<63:56>(v26296)
  t806 = extract<55:48>(v26296)
  t807 = extract<47:40>(v26296)
  t808 = extract<39:32>(v26296)
  t809 = extract<31:24>(v26296)
  t810 = extract<23:16>(v26296)
  t811 = extract<15:8>(v26296)
  t812 = extract<63:56>(v26378)
  t813 = extract<55:48>(v26378)
  t814 = extract<47:40>(v26378)
  t815 = extract<39:32>(v26378)
  t816 = extract<31:24>(v26378)
  t817 = extract<23:16>(v26378)
  t818 = extract<15:8>(v26378)
  t819 = extract<63:56>(v26479)
  t820 = extract<55:48>(v26479)
  t821 = extract<47:40>(v26479)
  t822 = extract<39:32>(v26479)
  t823 = extract<31:24>(v26479)
  t824 = extract<23:16>(v26479)
  t825 = extract<15:8>(v26479)
  t826 = (v25666 | 0x1)
  t827 = extract<63:56>(v26765)
  t828 = extract<55:48>(v26765)
  t829 = extract<47:40>(v26765)
  t830 = extract<39:32>(v26765)
  t831 = extract<31:24>(v26765)
  t832 = extract<23:16>(v26765)
  t833 = extract<15:8>(v26765)
  t834 = extract<63:56>(v25875)
  t835 = extract<55:48>(v25875)
  t836 = extract<47:40>(v25875)
  t837 = extract<39:32>(v25875)
  t838 = extract<31:24>(v25875)
  t839 = extract<23:16>(v25875)
  t840 = extract<15:8>(v25875)
  t841 = extract<63:56>(v26815)
  t842 = extract<55:48>(v26815)
  t843 = extract<47:40>(v26815)
  t844 = extract<39:32>(v26815)
  t845 = extract<31:24>(v26815)
  t846 = extract<23:16>(v26815)
  t847 = extract<15:8>(v26815)
  t848 = extract<63:56>(v26246)
  t849 = extract<55:48>(v26246)
  t850 = extract<47:40>(v26246)
  t851 = extract<39:32>(v26246)
  t852 = extract<31:24>(v26246)
  t853 = extract<23:16>(v26246)
  t854 = extract<15:8>(v26246)
  t855 = extract<63:56>(v26839)
  t856 = extract<55:48>(v26839)
  t857 = extract<47:40>(v26839)
  t858 = extract<39:32>(v26839)
  t859 = extract<31:24>(v26839)
  t860 = extract<23:16>(v26839)
  t861 = extract<15:8>(v26839)
  t862 = extract<63:56>(v26863)
  t863 = extract<55:48>(v26863)
  t864 = extract<47:40>(v26863)
  t865 = extract<39:32>(v26863)
  t866 = extract<31:24>(v26863)
  t867 = extract<23:16>(v26863)
  t868 = extract<15:8>(v26863)
  t869 = extract<63:56>(v26876)
  t870 = extract<55:48>(v26876)
  t871 = extract<47:40>(v26876)
  t872 = extract<39:32>(v26876)
  t873 = extract<31:24>(v26876)
  t874 = extract<23:16>(v26876)
  t875 = extract<15:8>(v26876)
  t876 = extract<63:56>(v26510)
  t877 = extract<55:48>(v26510)
  t878 = extract<47:40>(v26510)
  t879 = extract<39:32>(v26510)
  t880 = extract<31:24>(v26510)
  t881 = extract<23:16>(v26510)
  t882 = extract<15:8>(v26510)
  t883 = extract<63:56>(v26534)
  t884 = extract<55:48>(v26534)
  t885 = extract<47:40>(v26534)
  t886 = extract<39:32>(v26534)
  t887 = extract<31:24>(v26534)
  t888 = extract<23:16>(v26534)
  t889 = extract<15:8>(v26534)
  t890 = (((v26761 == 0) ? 0x1 : 0x0) & 0xe4)
  t891 = zext<?>(v26942)
  t892 = extract<63:56>(v26672)
  t893 = extract<55:48>(v26672)
  t894 = extract<47:40>(v26672)
  t895 = extract<39:32>(v26672)
  t896 = extract<31:24>(v26672)
  t897 = extract<23:16>(v26672)
  t898 = extract<15:8>(v26672)
  t899 = extract<63:56>(v26985)
  t900 = extract<55:48>(v26985)
  t901 = extract<47:40>(v26985)
  t902 = extract<39:32>(v26985)
  t903 = extract<31:24>(v26985)
  t904 = extract<23:16>(v26985)
  t905 = extract<15:8>(v26985)
  t906 = extract<63:56>(v26977)
  t907 = extract<55:48>(v26977)
  t908 = extract<47:40>(v26977)
  t909 = extract<39:32>(v26977)
  t910 = extract<31:24>(v26977)
  t911 = extract<23:16>(v26977)
  t912 = extract<15:8>(v26977)
  t913 = extract<63:56>(v27321)
  t914 = extract<55:48>(v27321)
  t915 = extract<47:40>(v27321)
  t916 = extract<39:32>(v27321)
  t917 = extract<31:24>(v27321)
  t918 = extract<23:16>(v27321)
  t919 = extract<15:8>(v27321)
  t920 = (v27378 & 0x1)
  t921 = (v27389 & extract<31:0>(v24301))
  t922 = (v27392 & v27381)
  t923 = extract<31:0>(v27522)
  t924 = (v27554 - 0x8039b794)
  t925 = (v27557 * v27400)
  t926 = (extract<31:0>(v27578) - 0x1)
  t927 = (v27585 * v27400)
  t928 = (v27400 | 0x1)
  t929 = (extract<31:0>(v27607) - 0x10fcd59d)
  t930 = (v27609 * v27599)
  t931 = extract<31:0>(v27653)
  t932 = (v27671 - 0x10fcd59d)
  t933 = (0x10fcd59d + v27618)
  t934 = (0xc4121398 - v27618)
  t935 = (v27674 - v27618)
  t936 = (v27701 * v25461)
  t937 = (v27732 + v27683)
  t938 = extract<31:24>(v27737)
  t939 = extract<23:16>(v27737)
  t940 = extract<15:8>(v27737)
  t941 = (0xe646ed4b - v27566)
  t942 = (extract<31:0>(v27783) - 0x8039b794)
  t943 = (v27790 - v27566)
  t944 = (v27566 + 0x8039b794)
  t945 = (v27799 * v25461)
  t946 = (v27808 + v27833)
  t947 = extract<31:24>(v27838)
  t948 = extract<23:16>(v27838)
  t949 = extract<15:8>(v27838)
  t950 = extract<7:0>(v27838)
  t951 = (v27594 + 0x1)
  t952 = extract<31:24>(v27854)
  t953 = extract<23:16>(v27854)
  t954 = extract<15:8>(v27854)
  t955 = concat(v27005, v27006, v27007, v27008, v27009, v27010, v27011, v27012, v27016, v27017, v27018, v27019, v27020, v27021, v27022, v27023)
  t956 = extract<63:56>(v28058)
  t957 = extract<55:48>(v28058)
  t958 = extract<47:40>(v28058)
  t959 = extract<39:32>(v28058)
  t960 = extract<31:24>(v28058)
  t961 = extract<23:16>(v28058)
  t962 = extract<15:8>(v28058)
  t963 = extract<63:56>(v28062)
  t964 = extract<55:48>(v28062)
  t965 = extract<47:40>(v28062)
  t966 = extract<39:32>(v28062)
  t967 = extract<31:24>(v28062)
  t968 = extract<23:16>(v28062)
  t969 = extract<15:8>(v28062)
  t970 = extract<63:56>(v28078)
  t971 = extract<55:48>(v28078)
  t972 = extract<47:40>(v28078)
  t973 = extract<39:32>(v28078)
  t974 = extract<31:24>(v28078)
  t975 = extract<23:16>(v28078)
  t976 = extract<15:8>(v28078)
  t977 = extract<63:56>(v28036)
  t978 = extract<55:48>(v28036)
  t979 = extract<47:40>(v28036)
  t980 = extract<39:32>(v28036)
  t981 = extract<31:24>(v28036)
  t982 = extract<23:16>(v28036)
  t983 = extract<15:8>(v28036)
  t984 = extract<63:56>(v28070)
  t985 = extract<55:48>(v28070)
  t986 = extract<47:40>(v28070)
  t987 = extract<39:32>(v28070)
  t988 = extract<31:24>(v28070)
  t989 = extract<23:16>(v28070)
  t990 = extract<15:8>(v28070)
  t991 = extract<7:0>(v28346)
  t992 = (0x2 * extract<7:0>(v28346))
  t993 = (0x3 * extract<7:0>(v28346))
  t994 = (0x4 * extract<7:0>(v28346))
  t995 = (0x5 * extract<7:0>(v28346))
  t996 = (0x6 * extract<7:0>(v28346))
  t997 = (0x7 * extract<7:0>(v28346))
  t998 = (0x8 * extract<7:0>(v28346))
  t999 = (0x9 * extract<7:0>(v28346))
  t1000 = (0xa * extract<7:0>(v28346))
  t1001 = (0xb * extract<7:0>(v28346))
  t1002 = (0xc * extract<7:0>(v28346))
  t1003 = (0xd * extract<7:0>(v28346))
  t1004 = (0xe * extract<7:0>(v28346))
  t1005 = (0xf * extract<7:0>(v28346))
  t1006 = (0x10 * extract<7:0>(v28346))
  t1007 = (0x11 * extract<7:0>(v28346))
  t1008 = (0x12 * extract<7:0>(v28346))
  t1009 = (0x13 * extract<7:0>(v28346))
  t1010 = (0x14 * extract<7:0>(v28346))
  t1011 = (0x15 * extract<7:0>(v28346))
  t1012 = (0x16 * extract<7:0>(v28346))
  t1013 = (0x17 * extract<7:0>(v28346))
  t1014 = (0x18 * extract<7:0>(v28346))
  t1015 = (0x19 * extract<7:0>(v28346))
  t1016 = (0x1a * extract<7:0>(v28346))
  t1017 = (0x1b * extract<7:0>(v28346))
  t1018 = (0x1c * extract<7:0>(v28346))
  t1019 = (0x1d * extract<7:0>(v28346))
  t1020 = (0x1e * extract<7:0>(v28346))
  t1021 = (0x1f * extract<7:0>(v28346))
  t1022 = (0x20 * extract<7:0>(v28346))
  t1023 = (0x21 * extract<7:0>(v28346))
  t1024 = (0x22 * extract<7:0>(v28346))
  t1025 = (0x23 * extract<7:0>(v28346))
  t1026 = (0x24 * extract<7:0>(v28346))
  t1027 = (0x25 * extract<7:0>(v28346))
  t1028 = (0x26 * extract<7:0>(v28346))
  t1029 = (0x27 * extract<7:0>(v28346))
  t1030 = (0x28 * extract<7:0>(v28346))
  t1031 = (0x29 * extract<7:0>(v28346))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18017b7b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181655149: mov rbp, rsp
    rbp = v2770;

    // 0x181655153: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x18165515b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18165518f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816551b9: mov r10, rdx
    r10 = v2871;

    // 0x181655216: mov r15, r8
    r15 = v2987;

    // 0x181655219: xor r15, rsi
    r15 = v2989;

    // 0x181655229: mov rax, r15
    rax = v3000;

    // 0x181655238: mov r12, r10
    r12 = v2879;

    // 0x18165523e: mov r10, r15
    r10 = v3000;

    // 0x181655254: mov rax, r8
    rax = v2987;

    // 0x181655257: xor rax, r13
    rax = v3071;

    // 0x18165525e: mov r14, rax
    r14 = v3082;

    // 0x181655273: mov r12, rax
    r12 = v3082;

    // 0x181655295: imul rdx, rdi
    rdx = v2921;

    // 0x18165529d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2948;

    // 0x1816552a1: imul r13, rdi
    r13 = v3173;

    // 0x1816552cd: mov r14, r8
    r14 = v2987;

    // 0x1816552d0: xor r14, rsi
    r14 = v3214;

    // 0x1816552d7: mov rax, r14
    rax = v3225;

    // 0x1816552e2: mov r15, r14
    r15 = v3225;

    // 0x18165531d: xor r8, rsi
    r8 = v3308;

    // 0x181655324: mov rax, r8
    rax = v3317;

    // 0x18165532c: mov r14, r8
    r14 = v3317;

    // 0x181655361: mov r8, qword ptr [rbp - 0x20]
    r8 = v2892;

    // 0x18165537a: imul r9, rcx
    r9 = v3099;

    // 0x18165537e: mov rdi, rcx
    rdi = v3425;

    // 0x181655392: mov r10, qword ptr [rbp - 0x38]
    r10 = v2794;

    // 0x181655399: mov r9, qword ptr [rbp - 0x28]
    r9 = v2871;

    // 0x18165539d: mov rcx, r9
    rcx = v3468;

    // 0x1816553c0: imul rsi, rdi
    rsi = v3482;

    // 0x1816553d1: mov rdi, r10
    rdi = v3459;

    // 0x1816553e7: mov r8, rdx
    r8 = v3541;

    // 0x1816553f7: mov rsi, r9
    rsi = v3468;

    // 0x18165540e: mov rdx, qword ptr [rbp - 0x258]
    rdx = v2673;

    // 0x181655415: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x18165541f: mov rsi, qword ptr [rdx + 8]
    rsi = v2059;

    // 0x18165542a: mov rsi, qword ptr [rdx + 0x38]
    rsi = v2050;

    // 0x181655435: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2234;

    // 0x181655440: mov rsi, qword ptr [rdx + 0x78]
    rsi = v2048;

    // 0x18165544b: mov rsi, qword ptr [rdx + 0x80]
    rsi = v2049;

    // 0x181655467: mov rsi, qword ptr [rdx + 0xb8]
    rsi = v2054;

    // 0x181655475: mov rsi, qword ptr [rdx + 0xc8]
    rsi = v2051;

    // 0x181655483: mov rsi, qword ptr [rdx + 0xf0]
    rsi = v2247;

    // 0x181655491: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2058;

    // 0x1816554b1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3158;

    // 0x1816554cc: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2843;

    // 0x1816554d3: imul rax, rdx
    rax = v3449;

    // 0x1816554db: imul rcx, rdx
    rcx = v3512;

    // 0x1816554e2: imul r8, rdx
    r8 = v3549;

    // 0x1816554f3: mov r8, rsi
    r8 = v3791;

    // 0x18165550f: mov rcx, rax
    rcx = v3858;

    // 0x181655527: mov rdi, rcx
    rdi = v3865;

    // 0x18165554c: mov r14, r11
    r14 = v3891;

    // 0x1816555f1: mov rsi, rdx
    rsi = v4205;

    // 0x1816555f4: xor rsi, r15
    rsi = v4212;

    // 0x1816555fb: mov rax, rsi
    rax = v4223;

    // 0x181655607: mov r14, rsi
    r14 = v4223;

    // 0x18165561d: mov r11, rdx
    r11 = v4205;

    // 0x181655620: xor r11, r13
    r11 = v4258;

    // 0x181655627: mov rax, r11
    rax = v4269;

    // 0x181655632: mov r12, r11
    r12 = v4269;

    // 0x181655680: mov r8, qword ptr [rbp - 0x10]
    r8 = v3425;

    // 0x181655684: or r8, rax
    r8 = v4415;

    // 0x1816556aa: mov r11, rdx
    r11 = v4205;

    // 0x1816556ad: xor r11, rsi
    r11 = v4461;

    // 0x1816556b4: mov rax, r11
    rax = v4472;

    // 0x1816556bf: mov r15, r11
    r15 = v4472;

    // 0x1816556f2: xor rdx, rsi
    rdx = v4544;

    // 0x1816556f9: mov rax, rdx
    rax = v4553;

    // 0x181655702: mov r11, rdx
    r11 = v4553;

    // 0x181655735: mov r9, qword ptr [rbp - 0x20]
    r9 = v2892;

    // 0x181655749: mov rcx, rdi
    rcx = v4630;

    // 0x18165574f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3572;

    // 0x181655753: imul rdx, rcx
    rdx = v4677;

    // 0x181655757: mov r8, rcx
    r8 = v4670;

    // 0x18165576e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x181655775: mov r10, qword ptr [rbp - 0x28]
    r10 = v2871;

    // 0x181655779: mov rdx, r10
    rdx = v4715;

    // 0x18165579c: imul rsi, r8
    rsi = v4729;

    // 0x1816557b0: mov rcx, r10
    rcx = v4715;

    // 0x1816557cb: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3793;

    // 0x1816557da: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2843;

    // 0x1816557e1: imul rax, rcx
    rax = v4696;

    // 0x1816557e8: imul rdx, rcx
    rdx = v4759;

    // 0x181655830: mov r15, rdx
    r15 = v4836;

    // 0x181655863: mov r11, rsi
    r11 = v4985;

    // 0x181655937: mov r15, r11
    r15 = v5273;

    // 0x18165593a: xor r15, r14
    r15 = v5346;

    // 0x181655941: mov rax, r15
    rax = v5357;

    // 0x18165595f: or rdx, qword ptr [rbp - 0x10]
    rdx = v4417;

    // 0x181655963: mov rbx, r15
    rbx = v5357;

    // 0x18165596c: shr rbx, cl
    rbx = v5410;

    // 0x181655979: mov rdi, r11
    rdi = v5273;

    // 0x18165597c: xor rdi, rsi
    rdi = v5426;

    // 0x181655983: mov rax, rdi
    rax = v5437;

    // 0x181655993: mov r8, rdi
    r8 = v5437;

    // 0x18165599c: shr r8, cl
    r8 = v5465;

    // 0x1816559b3: mov rdi, r11
    rdi = v5273;

    // 0x1816559b6: xor rdi, rsi
    rdi = v5499;

    // 0x1816559bd: mov rax, rdi
    rax = v5510;

    // 0x1816559d3: mov rbx, rdi
    rbx = v5510;

    // 0x1816559f8: or rax, r14
    rax = v5527;

    // 0x181655a10: xor r11, rsi
    r11 = v5604;

    // 0x181655a17: mov rax, r11
    rax = v5613;

    // 0x181655a20: mov rdi, r11
    rdi = v5613;

    // 0x181655a68: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2892;

    // 0x181655a7c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4788;

    // 0x181655a80: imul rcx, r9
    rcx = v5741;

    // 0x181655a91: mov r8, qword ptr [rbp - 0x38]
    r8 = v2794;

    // 0x181655a98: mov r10, qword ptr [rbp - 0x28]
    r10 = v2871;

    // 0x181655a9c: mov rdx, r10
    rdx = v5766;

    // 0x181655abf: imul rsi, r9
    rsi = v5780;

    // 0x181655ad3: mov rcx, r10
    rcx = v5766;

    // 0x181655ae6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2843;

    // 0x181655aed: imul rax, rsi
    rax = v5747;

    // 0x181655af9: imul rdx, rsi
    rdx = v5810;

    // 0x181655b4d: mov rdx, rcx
    rdx = v5949;

    // 0x181655b76: mov r14, rcx
    r14 = v6030;

    // 0x181655c1e: mov rsi, r10
    rsi = v6288;

    // 0x181655c21: xor rsi, rdx
    rsi = v6295;

    // 0x181655c28: mov rax, rsi
    rax = v6306;

    // 0x181655c35: mov rbx, rsi
    rbx = v6306;

    // 0x181655c4e: mov rdi, r10
    rdi = v6288;

    // 0x181655c51: xor rdi, rsi
    rdi = v6348;

    // 0x181655c58: mov rax, rdi
    rax = v6359;

    // 0x181655c65: mov rdx, rdi
    rdx = v6359;

    // 0x181655c85: mov rdi, r10
    rdi = v6288;

    // 0x181655c88: xor rdi, rsi
    rdi = v6414;

    // 0x181655c8f: mov rax, rdi
    rax = v6425;

    // 0x181655ca5: mov rbx, rdi
    rbx = v6425;

    // 0x181655cdd: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5861;

    // 0x181655cfc: or rax, r14
    rax = v6442;

    // 0x181655d15: xor r10, rsi
    r10 = v6601;

    // 0x181655d1c: mov rax, r10
    rax = v6610;

    // 0x181655d25: mov rdi, r10
    rdi = v6610;

    // 0x181655d5e: mov r15, r10
    r15 = v6687;

    // 0x181655d61: or r15, r9
    r15 = v5714;

    // 0x181655d64: mov r9, qword ptr [rbp - 0x20]
    r9 = v2892;

    // 0x181655d87: imul r13, r15
    r13 = v5839;

    // 0x181655d98: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x181655d9f: mov r8, qword ptr [rbp - 0x28]
    r8 = v2871;

    // 0x181655da3: mov rcx, r8
    rcx = v6779;

    // 0x181655dc6: imul rsi, r15
    rsi = v6793;

    // 0x181655dda: mov rsi, r8
    rsi = v6779;

    // 0x181655df4: mov rsi, r9
    rsi = v6709;

    // 0x181655e1e: mov rdi, rsi
    rdi = v6911;

    // 0x181655e21: mov rsi, r8
    rsi = v6779;

    // 0x181655e34: mov r11, rdx
    r11 = v6933;

    // 0x181655e48: mov rbx, rdx
    rbx = v6956;

    // 0x181655e4f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2843;

    // 0x181655e56: imul rax, rdx
    rax = v6760;

    // 0x181655e61: imul rcx, rdx
    rcx = v6823;

    // 0x181655e68: mov r13, r15
    r13 = v6749;

    // 0x181655e6f: mov rcx, r15
    rcx = v6749;

    // 0x181655e72: imul rcx, r10
    rcx = v6852;

    // 0x181655e79: imul rcx, rdx
    rcx = v7012;

    // 0x181655e7d: imul r13, r11
    r13 = v6941;

    // 0x181655e84: imul r13, rdx
    r13 = v7028;

    // 0x181655f2a: mov r10, rax
    r10 = v6991;

    // 0x181655f60: mov rbx, r8
    rbx = v7362;

    // 0x181655f63: xor rbx, r11
    rbx = v7369;

    // 0x181655f6a: mov rax, rbx
    rax = v7380;

    // 0x181655f7d: mov r9, rbx
    r9 = v7380;

    // 0x181655f9c: mov r14, r8
    r14 = v7362;

    // 0x181655f9f: xor r14, rbx
    r14 = v7450;

    // 0x181655fa6: mov rax, r14
    rax = v7461;

    // 0x181655fb3: mov rdi, r14
    rdi = v7461;

    // 0x181655fd3: mov rbx, r8
    rbx = v7362;

    // 0x181655fd6: xor rbx, r11
    rbx = v7516;

    // 0x181655fdd: mov rax, rbx
    rax = v7527;

    // 0x181655ff3: mov r9, rbx
    r9 = v7527;

    // 0x18165601b: or rax, r14
    rax = v7544;

    // 0x181656033: xor r8, rdx
    r8 = v7628;

    // 0x18165603a: mov rax, r8
    rax = v7637;

    // 0x181656043: mov r9, r8
    r9 = v7637;

    // 0x18165604c: shr r9, cl
    r9 = v7654;

    // 0x181656088: or rcx, qword ptr [rbp - 0x80]
    rcx = v6749;

    // 0x18165609e: mov rax, rcx
    rax = v7758;

    // 0x1816560a1: imul rax, qword ptr [rbp - 0x48]
    rax = v6933;

    // 0x1816560aa: imul rax, qword ptr [rbp - 0x88]
    rax = v7782;

    // 0x1816560c2: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5855;

    // 0x1816560fe: mov rax, qword ptr [rbp - 0x190]
    rax = v5911;

    // 0x181656132: mov rax, qword ptr [rbp - 0x178]
    rax = v3983;

    // 0x181656222: mov rcx, r14
    rcx = v8188;

    // 0x181656245: mov rdi, rcx
    rdi = v8346;

    // 0x181656248: mov r10, rcx
    r10 = v8346;

    // 0x18165624b: xor rdi, rdx
    rdi = v8353;

    // 0x181656252: mov rax, rdi
    rax = v8366;

    // 0x18165625f: mov rsi, rdi
    rsi = v8366;

    // 0x181656275: mov r9, r10
    r9 = v8357;

    // 0x181656278: xor r9, r8
    r9 = v8401;

    // 0x18165627f: mov rax, r9
    rax = v8412;

    // 0x18165628f: mov rdx, r9
    rdx = v8412;

    // 0x1816562c9: mov rdi, r10
    rdi = v8357;

    // 0x1816562d0: xor rdi, rsi
    rdi = v8502;

    // 0x1816562d7: mov rax, rdi
    rax = v8524;

    // 0x1816562e0: mov r8, rdi
    r8 = v8524;

    // 0x18165631b: mov rdi, r10
    rdi = v8357;

    // 0x18165631e: xor rdi, rsi
    rdi = v8603;

    // 0x181656325: mov rax, rdi
    rax = v8614;

    // 0x18165632e: mov r8, rdi
    r8 = v8614;

    // 0x181656337: shr r8, cl
    r8 = v8631;

    // 0x18165636d: mov r9, qword ptr [rbp - 0x80]
    r9 = v7758;

    // 0x181656374: mov r12, qword ptr [rbp - 0x48]
    r12 = v6933;

    // 0x181656378: imul r12, r9
    r12 = v8724;

    // 0x181656380: imul r9, qword ptr [rbp - 0x120]
    r9 = v6852;

    // 0x181656392: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2845;

    // 0x181656399: mov rdi, r15
    rdi = v8744;

    // 0x18165639c: xor rdi, r13
    rdi = v8742;

    // 0x1816563a3: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x1816563ab: mov rsi, rdi
    rsi = v8755;

    // 0x1816563ba: mov r14, rdi
    r14 = v8755;

    // 0x1816563d0: mov r10, r15
    r10 = v8744;

    // 0x1816563d3: xor r10, r8
    r10 = v8813;

    // 0x1816563da: mov rsi, r10
    rsi = v8824;

    // 0x1816563e5: mov rdi, r10
    rdi = v8824;

    // 0x1816563fb: mov rbx, r15
    rbx = v8744;

    // 0x1816563fe: xor rbx, r11
    rbx = v8864;

    // 0x181656405: mov rsi, rbx
    rsi = v8875;

    // 0x181656411: xor rdi, r10
    rdi = v8824;

    // 0x181656414: mov r10, rbx
    r10 = v8875;

    // 0x18165642b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2843;

    // 0x181656432: imul r12, rcx
    r12 = v8730;

    // 0x18165643a: imul r9, rcx
    r9 = v8787;

    // 0x181656442: mov r12, rcx
    r12 = v8934;

    // 0x181656492: mov r10, r15
    r10 = v8744;

    // 0x181656495: xor r10, r9
    r10 = v9051;

    // 0x18165649c: mov rsi, r10
    rsi = v9062;

    // 0x1816564a4: mov r11, r10
    r11 = v9062;

    // 0x1816564b0: xor r11, r10
    r11 = v9062;

    // 0x1816564ee: xor r15, r9
    r15 = v9161;

    // 0x1816564f5: mov rsi, r15
    rsi = v9170;

    // 0x1816564fd: mov rax, r15
    rax = v9170;

    // 0x181656509: xor rax, r15
    rax = v9170;

    // 0x18165654a: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x18165654e: mov rbx, r12
    rbx = v8966;

    // 0x181656561: sub rsi, r8
    rsi = v9315;

    // 0x181656564: imul rsi, rax
    rsi = v9317;

    // 0x181656572: mov r9, qword ptr [rbp - 0x40]
    r9 = v8357;

    // 0x181656576: xor r9, rdi
    r9 = v9329;

    // 0x18165657d: mov rax, r9
    rax = v9340;

    // 0x18165658a: add rsi, r8
    rsi = v9325;

    // 0x18165658d: mov r8, r9
    r8 = v9340;

    // 0x1816565a3: mov r10, r8
    r10 = v9394;

    // 0x1816565b7: mov r15, qword ptr [rbp - 0x118]
    r15 = v6991;

    // 0x1816565be: mov r9, r15
    r9 = v9416;

    // 0x1816565c1: xor r9, r8
    r9 = v9414;

    // 0x1816565c8: mov rax, r9
    rax = v9427;

    // 0x1816565d4: mov rdi, r9
    rdi = v9427;

    // 0x1816565ea: mov r14, r15
    r14 = v9416;

    // 0x1816565ed: xor r14, r11
    r14 = v9468;

    // 0x1816565f4: mov rax, r14
    rax = v9479;

    // 0x18165660a: mov r10, r14
    r10 = v9479;

    // 0x181656624: mov r13, qword ptr [rbp - 0x10]
    r13 = v8697;

    // 0x18165662b: mov r14, rbx
    r14 = v9295;

    // 0x18165662e: imul rdx, r13
    rdx = v9496;

    // 0x18165665d: mov r9, r15
    r9 = v9416;

    // 0x181656660: xor r9, r8
    r9 = v9605;

    // 0x181656667: mov rax, r9
    rax = v9616;

    // 0x181656670: mov r10, r9
    r10 = v9616;

    // 0x1816566ab: mov rcx, r15
    rcx = v9416;

    // 0x1816566ae: xor rcx, r8
    rcx = v9695;

    // 0x1816566b5: mov rax, rcx
    rax = v9706;

    // 0x1816566b8: mov r11, rcx
    r11 = v9706;

    // 0x1816566c4: mov r9, r11
    r9 = v9712;

    // 0x18165670f: mov r8, r14
    r8 = v9553;

    // 0x181656726: mov r11, rcx
    r11 = v9824;

    // 0x18165673d: sub rsi, rax
    rsi = v9860;

    // 0x181656747: add rdx, rax
    rdx = v9876;

    // 0x181656757: mov rdi, rax
    rdi = v9894;

    // 0x18165675a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5687;

    // 0x181656764: mov rax, r14
    rax = v9553;

    // 0x181656769: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6731;

    // 0x181656778: mov r9, rcx
    r9 = v9931;

    // 0x18165677b: mov r8, rcx
    r8 = v9931;

    // 0x18165678f: mov r10, rdx
    r10 = v9915;

    // 0x181656796: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4670;

    // 0x1816567a6: mov rax, r9
    rax = v9953;

    // 0x1816567b3: imul rsi, rax
    rsi = v9868;

    // 0x1816567c1: mov rax, qword ptr [rbp - 0x180]
    rax = v3753;

    // 0x1816567c8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3606;

    // 0x1816567cf: sub rax, rdx
    rax = t1;

    // 0x1816567d2: mov rsi, rcx
    rsi = v9986;

    // 0x1816567d5: or rsi, r11
    rsi = v10059;

    // 0x1816567dc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9297;

    // 0x1816567e0: or rcx, r10
    rcx = v10079;

    // 0x1816567e9: or rcx, r13
    rcx = v10095;

    // 0x1816567f3: imul rax, rcx
    rax = v10051;

    // 0x1816567f7: add rax, rdx
    rax = t2;

    // 0x181656801: mov rax, qword ptr [rbp - 0x20]
    rax = v9271;

    // 0x181656805: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3619;

    // 0x181656830: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8936;

    // 0x18165684b: add rsi, rcx
    rsi = v10145;

    // 0x18165684e: mov r10, r12
    r10 = v10159;

    // 0x181656851: sub r10, rcx
    r10 = t3;

    // 0x1816568eb: mov r13, rax
    r13 = v10405;

    // 0x1816568ee: xor r13, r11
    r13 = v10426;

    // 0x1816568f5: mov r8, r13
    r8 = v10437;

    // 0x181656911: mov r15, r13
    r15 = v10437;

    // 0x18165691b: shr r15, cl
    r15 = v10474;

    // 0x181656931: mov r8, rax
    r8 = v10405;

    // 0x181656934: xor r8, r13
    r8 = v10511;

    // 0x18165693b: mov rdx, r8
    rdx = v10522;

    // 0x181656949: mov r11, r8
    r11 = v10522;

    // 0x181656986: mov r14, rax
    r14 = v10405;

    // 0x181656989: xor r14, r8
    r14 = v10609;

    // 0x181656990: mov rdx, r14
    rdx = v10620;

    // 0x181656998: mov r15, r14
    r15 = v10620;

    // 0x1816569d0: xor rax, r8
    rax = v10687;

    // 0x1816569d7: mov rdx, rax
    rdx = v10696;

    // 0x1816569df: mov r14, rax
    r14 = v10696;

    // 0x181656a0b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8951;

    // 0x181656a36: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5861;

    // 0x181656a3c: add rax, r10
    rax = v10205;

    // 0x181656a4d: mov r8, rdx
    r8 = v10814;

    // 0x181656a50: add rcx, r10
    rcx = v10205;

    // 0x181656a65: add r9, r10
    r9 = v10205;

    // 0x181656a68: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3619;

    // 0x181656a6f: imul r10, rdx
    r10 = t4;

    // 0x181656a73: mov r8, qword ptr [rbp - 0x28]
    r8 = v9297;

    // 0x181656a77: imul rax, r8
    rax = v10824;

    // 0x181656a7b: add rsi, rax
    rsi = t5;

    // 0x181656a7e: sub rcx, rax
    rcx = t6;

    // 0x181656a81: sub r9, rax
    r9 = t7;

    // 0x181656a84: sub r12, rax
    r12 = t8;

    // 0x181656a87: add r12, r10
    r12 = t9;

    // 0x181656a8a: mov rax, qword ptr [rbp - 0xb8]
    rax = v9824;

    // 0x181656a95: imul rcx, rax
    rcx = v10884;

    // 0x181656a99: mov r15, rax
    r15 = v10918;

    // 0x181656a9c: add rsi, rcx
    rsi = t10;

    // 0x181656a9f: sub r9, rcx
    r9 = t11;

    // 0x181656aa2: sub r12, rcx
    r12 = t12;

    // 0x181656aa5: mov r14, qword ptr [rbp - 0x100]
    r14 = v9931;

    // 0x181656aac: imul r9, r14
    r9 = v10939;

    // 0x181656ab0: add rsi, r9
    rsi = t13;

    // 0x181656ab3: sub r12, r9
    r12 = t14;

    // 0x181656ab6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9915;

    // 0x181656aba: mov rax, rbx
    rax = v10977;

    // 0x181656abd: mov r13, qword ptr [rbp - 0xc8]
    r13 = v9986;

    // 0x181656acb: imul r12, rax
    r12 = v10969;

    // 0x181656acf: add r12, rsi
    r12 = t15;

    // 0x181656ad9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9271;

    // 0x181656add: mov r11, qword ptr [rbp - 0x140]
    r11 = v3645;

    // 0x181656b04: mov rsi, rax
    rsi = v11040;

    // 0x181656b07: sub rsi, r11
    rsi = t16;

    // 0x181656b14: mov r10, qword ptr [rbp - 0x188]
    r10 = v3824;

    // 0x181656b1f: add rcx, rsi
    rcx = v11046;

    // 0x181656b34: add rdx, rsi
    rdx = v11046;

    // 0x181656b37: add rsi, r10
    rsi = v11046;

    // 0x181656b3a: imul rsi, r8
    rsi = v11086;

    // 0x181656b3e: mov r10, r8
    r10 = v10870;

    // 0x181656b41: imul r9, r11
    r9 = t17;

    // 0x181656b45: sub rax, rsi
    rax = t18;

    // 0x181656b48: add rax, r9
    rax = t19;

    // 0x181656b4b: add rdi, r11
    rdi = v11026;

    // 0x181656b4e: sub rcx, rsi
    rcx = t20;

    // 0x181656b51: sub rdx, rsi
    rdx = t21;

    // 0x181656b54: add rdi, rsi
    rdi = t22;

    // 0x181656b57: imul rcx, r15
    rcx = v11128;

    // 0x181656b5b: sub rdx, rcx
    rdx = t23;

    // 0x181656b5e: sub rax, rcx
    rax = t24;

    // 0x181656b61: add rdi, rcx
    rdi = t25;

    // 0x181656b64: mov r8, qword ptr [rbp - 0x268]
    r8 = v9953;

    // 0x181656b6b: imul rdx, r8
    rdx = v11156;

    // 0x181656b6f: sub rax, rdx
    rax = t26;

    // 0x181656b72: add rdi, rdx
    rdi = t27;

    // 0x181656b75: imul rax, r13
    rax = v11186;

    // 0x181656b79: mov r9, r13
    r9 = v10981;

    // 0x181656b7c: add rdi, rax
    rdi = t28;

    // 0x181656b90: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x181656b9f: or rcx, qword ptr [rbp - 0x168]
    rcx = v2813;

    // 0x181656ba6: mov rax, qword ptr [rbp - 0x2a0]
    rax = v3658;

    // 0x181656bad: sub rax, qword ptr [rbp - 0x40]
    rax = v11256;

    // 0x181656bb1: or rcx, rbx
    rcx = v10977;

    // 0x181656bb4: mov r13, r14
    r13 = v10955;

    // 0x181656bbe: or rcx, qword ptr [rbp - 0x10]
    rcx = v11282;

    // 0x181656bc2: imul rcx, rax
    rcx = v11258;

    // 0x181656bca: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3671;

    // 0x181656bd1: mov rdx, qword ptr [rbp - 0x270]
    rdx = v10167;

    // 0x181656bd8: sub rdx, rdi
    rdx = v11313;

    // 0x181656be9: mov r10, qword ptr [rbp - 0x218]
    r10 = v4830;

    // 0x181656bf8: sub rax, rcx
    rax = v11331;

    // 0x181656bfb: mov r14, r15
    r14 = v10929;

    // 0x181656c1e: sub rsi, rcx
    rsi = v11375;

    // 0x181656c21: add rcx, rax
    rcx = v11358;

    // 0x181656c24: sub rsi, rax
    rsi = v11379;

    // 0x181656c27: add rax, rdx
    rax = v11323;

    // 0x181656c2a: sub rdi, rax
    rdi = v11364;

    // 0x181656c31: add rcx, rsi
    rcx = v11419;

    // 0x181656c34: sub rdi, rsi
    rdi = v11411;

    // 0x181656c37: mov rbx, r9
    rbx = v11206;

    // 0x181656c3e: add rdi, rcx
    rdi = v11423;

    // 0x181656c48: mov rax, qword ptr [rbp - 0x198]
    rax = v4811;

    // 0x181656c4f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3684;

    // 0x181656c56: sub rax, rcx
    rax = t29;

    // 0x181656c59: mov r15, qword ptr [rbp - 0x278]
    r15 = v10102;

    // 0x181656c60: imul rax, r15
    rax = v11468;

    // 0x181656c64: add rax, rcx
    rax = t30;

    // 0x181656c6e: mov rax, qword ptr [rbp - 0x20]
    rax = v9271;

    // 0x181656c72: mov r10, qword ptr [rbp - 0x150]
    r10 = v3697;

    // 0x181656c99: mov rax, rcx
    rax = v11517;

    // 0x181656c9c: sub rax, r10
    rax = t31;

    // 0x181656ca9: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4935;

    // 0x181656cb4: add rsi, rax
    rsi = v11523;

    // 0x181656cc9: add r9, rax
    r9 = v11523;

    // 0x181656ccc: add rax, r11
    rax = v11523;

    // 0x181656ccf: mov r11, qword ptr [rbp - 0x28]
    r11 = v9297;

    // 0x181656cd3: imul rax, r11
    rax = v11563;

    // 0x181656cd7: imul rdi, r10
    rdi = t32;

    // 0x181656cdb: sub rcx, rax
    rcx = t33;

    // 0x181656cde: add rcx, rdi
    rcx = t34;

    // 0x181656ce1: sub rsi, rax
    rsi = t35;

    // 0x181656ce4: imul rsi, r14
    rsi = v11597;

    // 0x181656ce8: sub r9, rax
    r9 = t36;

    // 0x181656ceb: sub r9, rsi
    r9 = t37;

    // 0x181656cee: imul r9, r8
    r9 = v11617;

    // 0x181656cf2: sub rcx, rsi
    rcx = t38;

    // 0x181656cf5: sub rcx, r9
    rcx = t39;

    // 0x181656cf8: imul rcx, rbx
    rcx = v11637;

    // 0x181656cfc: add rdx, r10
    rdx = v11503;

    // 0x181656cff: add rdx, rax
    rdx = t40;

    // 0x181656d02: add rdx, rsi
    rdx = t41;

    // 0x181656d05: add rdx, r9
    rdx = t42;

    // 0x181656d08: add rdx, rcx
    rdx = t43;

    // 0x181656d12: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3766;

    // 0x181656d19: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3710;

    // 0x181656d20: sub rax, rcx
    rax = t44;

    // 0x181656d23: imul rax, r15
    rax = v11704;

    // 0x181656d27: add rax, rcx
    rax = t45;

    // 0x181656d31: mov r14, qword ptr [rbp - 0x280]
    r14 = v9247;

    // 0x181656d3f: mov rax, qword ptr [rbp - 0x288]
    rax = v9137;

    // 0x181656d46: or rax, r11
    rax = v11744;

    // 0x181656d4c: mov rax, qword ptr [rbp - 0x50]
    rax = v9915;

    // 0x181656d56: mov r15, qword ptr [rbp - 0x68]
    r15 = v10061;

    // 0x181656d5d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9546;

    // 0x181656d64: mov rcx, rax
    rcx = v11787;

    // 0x181656d71: imul rax, rcx
    rax = v11796;

    // 0x181656d82: imul rcx, qword ptr [rbp - 0x160]
    rcx = v3723;

    // 0x181656d9f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2845;

    // 0x181656dc0: add rsi, rcx
    rsi = v11833;

    // 0x181656dc7: mov r10, r9
    r10 = v11857;

    // 0x181656dd8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8357;

    // 0x181656ddc: mov r9, rbx
    r9 = v11869;

    // 0x181656ddf: xor r9, rdi
    r9 = v11867;

    // 0x181656de6: mov rax, r9
    rax = v11880;

    // 0x181656df3: add r14, r10
    r14 = v11861;

    // 0x181656dfa: mov r10, r9
    r10 = v11880;

    // 0x181656e10: xor rbx, r11
    rbx = v11940;

    // 0x181656e17: mov rax, rbx
    rax = v11949;

    // 0x181656e27: mov rdi, rbx
    rdi = v11949;

    // 0x181656e30: shr rdi, cl
    rdi = v11977;

    // 0x181656e62: add rax, r14
    rax = v12026;

    // 0x181656e6f: add r12, r14
    r12 = v11231;

    // 0x181656e72: add rsi, rax
    rsi = v12044;

    // 0x181656e75: sub r12, rax
    r12 = v12055;

    // 0x181656e89: add rax, rsi
    rax = v12063;

    // 0x181656e90: mov rax, qword ptr [rbp - 0x20]
    rax = v9271;

    // 0x181656e94: mov rcx, qword ptr [rbp - 0x238]
    rcx = v3736;

    // 0x181656ed9: add rdx, rcx
    rdx = v12114;

    // 0x181656ee3: sub rsi, rcx
    rsi = v12128;

    // 0x181656ef0: mov rax, qword ptr [rbp - 0x170]
    rax = v5855;

    // 0x181656f2f: mov rsi, qword ptr [rbp - 0x190]
    rsi = v5911;

    // 0x181657037: mov r12, qword ptr [rbp - 0x218]
    r12 = v4830;

    // 0x181657047: mov rax, qword ptr [rbp - 0x178]
    rax = v3983;

    // 0x18165704e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4985;

    // 0x1816570dd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5054;

    // 0x18165710e: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4935;

    // 0x18165719c: mov r9, rdx
    r9 = v13228;

    // 0x18165719f: xor r9, rdi
    r9 = v13235;

    // 0x1816571a6: mov r8, r9
    r8 = v13246;

    // 0x1816571b8: mov rsi, r9
    rsi = v13246;

    // 0x1816571cf: mov rbx, rdx
    rbx = v13228;

    // 0x1816571d2: xor rbx, r10
    rbx = v13290;

    // 0x1816571d9: mov r8, rbx
    r8 = v13301;

    // 0x1816571e9: mov rdi, rbx
    rdi = v13301;

    // 0x18165722e: mov r9, rdx
    r9 = v13228;

    // 0x181657231: xor r9, rdi
    r9 = v13395;

    // 0x181657238: mov r8, r9
    r8 = v13406;

    // 0x181657241: mov r10, r9
    r10 = v13406;

    // 0x181657273: xor rdx, rdi
    rdx = v13469;

    // 0x18165727a: mov r8, rdx
    r8 = v13478;

    // 0x181657283: mov r9, rdx
    r9 = v13478;

    // 0x1816572da: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12752;

    // 0x1816573c7: mov r11, qword ptr [rbp - 0x48]
    r11 = v12658;

    // 0x181657429: mov rax, qword ptr [rbp - 0x58]
    rax = v13622;

    // 0x18165743a: mov rdi, rax
    rdi = v14068;

    // 0x181657458: mov r12, qword ptr [rbp - 0x258]
    r12 = v2673;

    // 0x18165745f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10028;

    // 0x18165746a: mov rdi, qword ptr [rbp - 0x180]
    rdi = v10124;

    // 0x181657476: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v11005;

    // 0x181657482: mov rdi, qword ptr [rbp - 0x140]
    rdi = v11208;

    // 0x18165748e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11296;

    // 0x18165749a: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v11445;

    // 0x1816574a9: mov rdi, qword ptr [rbp - 0x198]
    rdi = v11482;

    // 0x1816574b8: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11681;

    // 0x1816574c7: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v11716;

    // 0x1816574d6: mov rdi, qword ptr [rbp - 0x168]
    rdi = v11812;

    // 0x1816574e5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v12093;

    // 0x18165755f: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5855;

    // 0x18165757c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v12190;

    // 0x181657583: add rcx, rdi
    rcx = v14435;

    // 0x181657586: add rdx, rdi
    rdx = v14435;

    // 0x181657589: add rdi, rax
    rdi = v14412;

    // 0x181657591: sub rcx, rdi
    rcx = v14437;

    // 0x18165759c: sub rdx, rdi
    rdx = v14445;

    // 0x18165759f: sub rdx, rcx
    rdx = v14477;

    // 0x1816575aa: mov r9, qword ptr [rbp - 0x238]
    r9 = v3736;

    // 0x1816575b5: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v12171;

    // 0x1816575bc: add rsi, rdi
    rsi = v14461;

    // 0x1816575bf: mov r8, qword ptr [rbp - 0x40]
    r8 = v12128;

    // 0x1816575c3: sub r8, rdi
    r8 = v14513;

    // 0x1816575c6: add r8, r9
    r8 = v14499;

    // 0x1816575c9: add rsi, rcx
    rsi = v14473;

    // 0x1816575cc: sub r8, rcx
    r8 = v14523;

    // 0x1816575cf: add rsi, rdx
    rsi = v14493;

    // 0x1816575d2: sub r8, rdx
    r8 = v14539;

    // 0x1816575da: add r8, rsi
    r8 = v14547;

    // 0x181657604: mov r14, qword ptr [rbp - 0x260]
    r14 = v3593;

    // 0x181657629: mov r9, qword ptr [rbp - 0x88]
    r9 = v2843;

    // 0x1816576d3: mov rdi, r9
    rdi = v14633;

    // 0x1816576ef: mov r10, qword ptr [rbp - 0x28]
    r10 = v9297;

    // 0x181657758: mov r13, qword ptr [rbp - 0x2b8]
    r13 = v3632;

    // 0x181657801: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9271;

    // 0x181657821: add rdx, rcx
    rdx = v15236;

    // 0x181657824: imul rdx, r10
    rdx = v15238;

    // 0x181657838: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v15260;

    // 0x181657850: imul rdi, qword ptr [rbp - 0x128]
    rdi = v15282;

    // 0x181657858: add rax, r13
    rax = v14982;

    // 0x18165787f: pop rbp
    rbp = v2057;

    // 0x1815a47c7: mov rbp, rsp
    rbp = v15357;

    // 0x1815a47d1: mov rax, qword ptr [r12]
    rax = v14101;

    // 0x1815a47dc: mov rax, qword ptr [r12 + 8]
    rax = v14114;

    // 0x1815a4800: mov rax, qword ptr [r12 + 0x38]
    rax = v14127;

    // 0x1815a480c: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v15203;

    // 0x1815a4844: mov rsi, rdx
    rsi = v15486;

    // 0x1815a484e: mov rcx, rdx
    rcx = v15490;

    // 0x1815a4851: mov r11, rdx
    r11 = v15490;

    // 0x1815a4864: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1815a4870: imul rdx, rsi
    rdx = v15506;

    // 0x1815a4877: mov rax, qword ptr [r12 + 0x78]
    rax = v14140;

    // 0x1815a488c: mov rax, qword ptr [r12 + 0x80]
    rax = v14153;

    // 0x1815a489b: mov rax, qword ptr [r12 + 0x88]
    rax = v14166;

    // 0x1815a48aa: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1815a48b9: mov rax, qword ptr [r12 + 0xb8]
    rax = v14179;

    // 0x1815a48c8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1815a48d0: mov rax, qword ptr [r12 + 0xc8]
    rax = v14192;

    // 0x1815a48df: mov rax, qword ptr [r12 + 0x120]
    rax = v14218;

    // 0x1815a48ee: mov rdi, qword ptr [r12 + 0x170]
    rdi = v14231;

    // 0x1815a48f6: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1815a4923: mov rax, qword ptr [r12 + 0x190]
    rax = v14567;

    // 0x1815a495c: mov rcx, r11
    rcx = v15494;

    // 0x1815a496f: imul rdx, rsi
    rdx = v15726;

    // 0x1815a4991: mov rcx, r11
    rcx = v15494;

    // 0x1815a49a4: imul rdx, rsi
    rdx = v15771;

    // 0x1815a49c9: mov rcx, r11
    rcx = v15494;

    // 0x1815a49dc: imul rdx, rsi
    rdx = v15827;

    // 0x1815a4a01: mov rcx, r11
    rcx = v15494;

    // 0x1815a4a14: imul rdx, rsi
    rdx = v15883;

    // 0x1815a4a39: mov rcx, r11
    rcx = v15494;

    // 0x1815a4a4c: imul rdx, rsi
    rdx = v15939;

    // 0x1815a4a71: mov rcx, r11
    rcx = v15494;

    // 0x1815a4a95: imul rdx, rsi
    rdx = v16025;

    // 0x1815a4aca: mov rax, r11
    rax = v15494;

    // 0x1815a4acd: sub rax, rdi
    rax = v16087;

    // 0x1815a4ad0: imul rax, rsi
    rax = v16089;

    // 0x1815a4ae2: mov rax, rdi
    rax = v15634;

    // 0x1815a4ae8: mov r13, rax
    r13 = v16116;

    // 0x1815a4af2: mov rdx, rdi
    rdx = v15634;

    // 0x1815a4afd: mov r14, rdi
    r14 = v15634;

    // 0x1815a4b0a: mov rdi, rcx
    rdi = v16112;

    // 0x1815a4b13: mov r9, rdx
    r9 = v16138;

    // 0x1815a4b21: or rcx, rax
    rcx = v16160;

    // 0x1815a4b24: mov rax, r11
    rax = v15494;

    // 0x1815a4b27: mov r15, r11
    r15 = v15494;

    // 0x1815a4b2d: imul rax, rsi
    rax = v16218;

    // 0x1815a4b31: mov r11, rsi
    r11 = v15488;

    // 0x1815a4b65: or rax, rcx
    rax = v16280;

    // 0x1815a4b6d: mov rsi, r8
    rsi = v15748;

    // 0x1815a4baa: mov r9, rcx
    r9 = v16408;

    // 0x1815a4bba: mov r8, rcx
    r8 = v16430;

    // 0x1815a4be0: mov r9, r15
    r9 = v16216;

    // 0x1815a4be6: imul r9, r11
    r9 = v16507;

    // 0x1815a4c67: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v15634;

    // 0x1815a4c82: mov rbx, qword ptr [rbp - 0x40]
    rbx = v16138;

    // 0x1815a4c8f: or rdx, rax
    rdx = v16715;

    // 0x1815a4c92: mov r11, rdx
    r11 = v16749;

    // 0x1815a4ca9: mov r13, rcx
    r13 = v16709;

    // 0x1815a4cd0: add rcx, rsi
    rcx = v16798;

    // 0x1815a4cd3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15793;

    // 0x1815a4cd9: mov rsi, rcx
    rsi = v16813;

    // 0x1815a4ce5: mov r9, rsi
    r9 = v16825;

    // 0x1815a4cef: mov r10, rdx
    r10 = v16821;

    // 0x1815a4cfc: mov rsi, rcx
    rsi = v16865;

    // 0x1815a4d06: mov rcx, r9
    rcx = v16838;

    // 0x1815a4d0d: mov r8, rcx
    r8 = v16887;

    // 0x1815a4d23: mov rdx, r9
    rdx = v16838;

    // 0x1815a4d44: mov r11, qword ptr [rbp - 0xe8]
    r11 = v15488;

    // 0x1815a4d4b: imul rcx, r11
    rcx = v16962;

    // 0x1815a4df2: or r9, rax
    r9 = v17179;

    // 0x1815a4df5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15905;

    // 0x1815a4dfb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15849;

    // 0x1815a4e01: mov rsi, r14
    rsi = v16354;

    // 0x1815a4e2a: imul r10, r11
    r10 = v17271;

    // 0x1815a4ed7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v16749;

    // 0x1815a4ede: mov rdx, qword ptr [rbp - 0x50]
    rdx = v16972;

    // 0x1815a4f1c: mov r12, qword ptr [rbp - 0x68]
    r12 = v15444;

    // 0x1815a4f34: mov r8, qword ptr [rbp - 0x130]
    r8 = v15606;

    // 0x1815a4f3b: mov rcx, r8
    rcx = v17628;

    // 0x1815a4f5f: imul rcx, r15
    rcx = v17663;

    // 0x1815a4f63: mov r9, qword ptr [rbp - 0xb0]
    r9 = v15634;

    // 0x1815a4f7b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v15996;

    // 0x1815a4f92: mov r10, qword ptr [rbp - 0xe8]
    r10 = v15488;

    // 0x1815a4f99: imul rdx, r10
    rdx = v17702;

    // 0x1815a4fc0: mov rbx, r8
    rbx = v17628;

    // 0x1815a4fc6: imul rdi, r15
    rdi = v17743;

    // 0x1815a4ff0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16138;

    // 0x1815a4ffb: or rcx, rax
    rcx = v17789;

    // 0x1815a4ffe: mov rax, rsi
    rax = v17632;

    // 0x1815a500b: imul rax, r10
    rax = v17830;

    // 0x1815a500f: mov rdx, rax
    rdx = v17849;

    // 0x1815a5029: mov r9, rbx
    r9 = v17759;

    // 0x1815a503f: mov rdi, rcx
    rdi = v17903;

    // 0x1815a5045: mov r11, qword ptr [rbp - 0x30]
    r11 = v15961;

    // 0x1815a504c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16354;

    // 0x1815a505e: imul rdi, r15
    rdi = v17911;

    // 0x1815a50cd: mov r8, qword ptr [rbp - 0xb0]
    r8 = v15634;

    // 0x1815a50e9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v16138;

    // 0x1815a50f6: or rcx, rax
    rcx = v18141;

    // 0x1815a510a: imul rax, r10
    rax = v18184;

    // 0x1815a510e: mov rdx, rax
    rdx = v18203;

    // 0x1815a513b: mov r9, rcx
    r9 = v18255;

    // 0x1815a517c: imul rdx, r15
    rdx = v18293;

    // 0x1815a518a: imul r9, r15
    r9 = v18263;

    // 0x1815a51a3: mov rcx, rsi
    rcx = v18156;

    // 0x1815a51ad: or rcx, rax
    rcx = v18362;

    // 0x1815a51b4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16055;

    // 0x1815a51b8: mov r15, qword ptr [rbp - 0x10]
    r15 = v15793;

    // 0x1815a51cd: mov r13, rcx
    r13 = v18412;

    // 0x1815a51d3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v16354;

    // 0x1815a51ea: mov r12, qword ptr [rbp - 0x38]
    r12 = v15849;

    // 0x1815a5235: mov rax, qword ptr [rbp - 0x128]
    rax = v15748;

    // 0x1815a524f: mov r9, rax
    r9 = v18606;

    // 0x1815a5260: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15905;

    // 0x1815a5273: mov rbx, rsi
    rbx = v18681;

    // 0x1815a528e: mov rdx, qword ptr [rbp - 0x178]
    rdx = v15703;

    // 0x1815a529b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v16825;

    // 0x1815a52ed: mov rdi, rdx
    rdi = v18903;

    // 0x1815a5301: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v16339;

    // 0x1815a534b: mov r14, rbx
    r14 = v18896;

    // 0x1815a535a: mov rax, rdi
    rax = v19088;

    // 0x1815a5366: mov rdx, rax
    rdx = v19156;

    // 0x1815a53a5: mov rcx, rdx
    rcx = v19269;

    // 0x1815a53b0: mov rax, qword ptr [rbp - 0xb8]
    rax = v16825;

    // 0x1815a5400: imul rax, qword ptr [rbp - 0xe8]
    rax = v19463;

    // 0x1815a540f: mov rax, qword ptr [rbp - 0x28]
    rax = v16055;

    // 0x1815a5430: mov rcx, qword ptr [rbp - 0x88]
    rcx = v18517;

    // 0x1815a5446: mov rcx, qword ptr [rbp - 0x90]
    rcx = v18553;

    // 0x1815a5459: mov rcx, qword ptr [rbp - 0x80]
    rcx = v18640;

    // 0x1815a5469: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18707;

    // 0x1815a5479: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v18754;

    // 0x1815a5495: mov rcx, qword ptr [rbp - 0x78]
    rcx = v18805;

    // 0x1815a549f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v18834;

    // 0x1815a55e2: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v18834;

    // 0x1815a55ee: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v16354;

    // 0x1815a5607: mov rsi, qword ptr [rbp - 0x28]
    rsi = v16055;

    // 0x1815a5616: mov r8, rsi
    r8 = v20290;

    // 0x1815a564a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v16408;

    // 0x1815a5651: mov r15, qword ptr [rbp - 0x120]
    r15 = v16865;

    // 0x1815a5664: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v17401;

    // 0x1815a56ad: mov r8, qword ptr [rbp - 0x60]
    r8 = v16430;

    // 0x1815a56b8: mov rdi, qword ptr [rbp - 0x148]
    rdi = v16887;

    // 0x1815a56c5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v19524;

    // 0x1815a56db: mov r10, qword ptr [rbp - 0x90]
    r10 = v19556;

    // 0x1815a5700: mov r11, rdx
    r11 = v20639;

    // 0x1815a5723: mov r13, qword ptr [rbp - 0x80]
    r13 = v19588;

    // 0x1815a57a6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v16865;

    // 0x1815a57b6: mov r9, qword ptr [rbp - 0x28]
    r9 = v20290;

    // 0x1815a580a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v19652;

    // 0x1815a5840: mov rdx, qword ptr [rbp - 0x58]
    rdx = v19620;

    // 0x1815a5878: mov r10, qword ptr [rbp - 0x78]
    r10 = v19696;

    // 0x1815a589a: mov r12, qword ptr [rbp - 0xd8]
    r12 = v20507;

    // 0x1815a58fb: mov r13, qword ptr [rbp - 0x60]
    r13 = v20528;

    // 0x1815a5944: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v20260;

    // 0x1815a5957: mov rsi, rdx
    rsi = v21592;

    // 0x1815a5993: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v18834;

    // 0x1815a599f: mov r11, qword ptr [rbp - 0xa8]
    r11 = v16354;

    // 0x1815a5a5b: mov rdx, rcx
    rdx = v21945;

    // 0x1815a5aed: mov r8, r11
    r8 = v21720;

    // 0x1815a5b74: mov rdi, rsi
    rdi = v22358;

    // 0x1815a5bb5: mov rax, qword ptr [rbp - 0xb0]
    rax = v15634;

    // 0x1815a5bc9: mov rdi, r8
    rdi = v22602;

    // 0x1815a5bcc: xor rdi, rsi
    rdi = v22604;

    // 0x1815a5bd3: mov r12, qword ptr [rbp - 0x68]
    r12 = v15444;

    // 0x1815a5be2: mov rdx, rdi
    rdx = v22615;

    // 0x1815a5beb: mov r10, rdi
    r10 = v22615;

    // 0x1815a5c01: mov r11, r8
    r11 = v22602;

    // 0x1815a5c04: xor r11, r9
    r11 = v22667;

    // 0x1815a5c0b: mov rdx, r11
    rdx = v22678;

    // 0x1815a5c17: mov r14, r11
    r14 = v22678;

    // 0x1815a5c50: mov r12, qword ptr [rbp - 0x130]
    r12 = v15606;

    // 0x1815a5c98: mov rbx, r8
    rbx = v22602;

    // 0x1815a5c9b: xor rbx, r11
    rbx = v22845;

    // 0x1815a5ca2: mov rdx, rbx
    rdx = v22856;

    // 0x1815a5caf: mov r14, rbx
    r14 = v22856;

    // 0x1815a5cbb: xor r14, rbx
    r14 = v22856;

    // 0x1815a5cea: xor r8, r11
    r8 = v22939;

    // 0x1815a5cf1: mov rdx, r8
    rdx = v22948;

    // 0x1815a5cfa: mov rbx, r8
    rbx = v22948;

    // 0x1815a5d3c: mov r10, rdx
    r10 = v23036;

    // 0x1815a5d4f: mov r8, qword ptr [rbp - 0x68]
    r8 = v15444;

    // 0x1815a5d70: mov rax, qword ptr [rbp - 0x138]
    rax = v15996;

    // 0x1815a5d7a: sub r9, rcx
    r9 = v23104;

    // 0x1815a5d80: add r15, rcx
    r15 = v23120;

    // 0x1815a5d8c: imul r9, rcx
    r9 = v23112;

    // 0x1815a5dbb: sub rdx, rsi
    rdx = v23195;

    // 0x1815a5dbe: imul rdx, rcx
    rdx = v23207;

    // 0x1815a5dc5: add r9, rsi
    r9 = v23219;

    // 0x1815a5ddc: mov rax, qword ptr [rbp - 0x170]
    rax = v17634;

    // 0x1815a5e0d: mov rdi, qword ptr [rbp - 0x128]
    rdi = v15748;

    // 0x1815a5e14: mov r14, rdi
    r14 = v23302;

    // 0x1815a5e17: xor r14, r13
    r14 = v23300;

    // 0x1815a5e27: mov rsi, r14
    rsi = v23313;

    // 0x1815a5e3c: mov r9, r14
    r9 = v23313;

    // 0x1815a5e52: mov rbx, rdi
    rbx = v23302;

    // 0x1815a5e55: xor rbx, r11
    rbx = v23373;

    // 0x1815a5e5c: mov rsi, rbx
    rsi = v23384;

    // 0x1815a5e67: mov r12, rbx
    r12 = v23384;

    // 0x1815a5e7d: mov r15, rdi
    r15 = v23302;

    // 0x1815a5e80: xor r15, r14
    r15 = v23424;

    // 0x1815a5e87: mov rsi, r15
    rsi = v23435;

    // 0x1815a5e96: mov rbx, r15
    rbx = v23435;

    // 0x1815a5ea6: xor rbx, r15
    rbx = v23435;

    // 0x1815a5ead: mov rax, qword ptr [rbp - 0xc0]
    rax = v17617;

    // 0x1815a5eb4: imul r10, rax
    r10 = v23275;

    // 0x1815a5ebf: imul r8, rax
    r8 = v23347;

    // 0x1815a5f13: mov rbx, rdi
    rbx = v23302;

    // 0x1815a5f16: xor rbx, r11
    rbx = v23609;

    // 0x1815a5f1d: mov rsi, rbx
    rsi = v23620;

    // 0x1815a5f25: mov r14, rbx
    r14 = v23620;

    // 0x1815a5f6c: mov rax, rdi
    rax = v23302;

    // 0x1815a5f6f: xor rax, r11
    rax = v23719;

    // 0x1815a5f76: mov rsi, rax
    rsi = v23730;

    // 0x1815a5f7e: mov rdx, rax
    rdx = v23730;

    // 0x1815a5f8a: xor rdx, rax
    rdx = v23730;

    // 0x1815a5fcb: mov rax, qword ptr [rbp - 0x100]
    rax = v15593;

    // 0x1815a5fd2: mov r9, rax
    r9 = v23840;

    // 0x1815a5fd5: xor r9, r11
    r9 = t46;

    // 0x1815a5fd8: imul r9, r11
    r9 = t47;

    // 0x1815a5fdc: mov r12, qword ptr [rbp - 0x68]
    r12 = v15444;

    // 0x1815a5fe8: mov rsi, r9
    rsi = v23851;

    // 0x1815a5fed: shr rsi, cl
    rsi = t48;

    // 0x1815a5ff0: mov rbx, r9
    rbx = v23851;

    // 0x1815a5ff3: shr rbx, 0x20
    rbx = t49;

    // 0x1815a5ff7: mov ecx, esi
    rcx = t50;

    // 0x1815a5ff9: shr rbx, cl
    rbx = t51;

    // 0x1815a6006: mov r15, rax
    r15 = v23840;

    // 0x1815a6009: mov r13, rax
    r13 = v23840;

    // 0x1815a600c: xor r15, r14
    r15 = t52;

    // 0x1815a600f: imul r15, r14
    r15 = t53;

    // 0x1815a6013: mov rsi, r15
    rsi = v23916;

    // 0x1815a6018: shr rsi, cl
    rsi = t54;

    // 0x1815a601b: xor rbx, r9
    rbx = t55;

    // 0x1815a601e: mov r9, r15
    r9 = v23916;

    // 0x1815a6021: shr r9, 0x20
    r9 = t56;

    // 0x1815a6025: mov ecx, esi
    rcx = t57;

    // 0x1815a6027: shr r9, cl
    r9 = t58;

    // 0x1815a602a: imul rbx, r11
    rbx = t59;

    // 0x1815a602e: xor r9, r15
    r9 = t60;

    // 0x1815a6031: imul r9, r14
    r9 = t61;

    // 0x1815a6043: mov rax, qword ptr [rbp - 0xe8]
    rax = v15488;

    // 0x1815a605d: sub r11, r8
    r11 = v24016;

    // 0x1815a6060: imul r11, rcx
    r11 = v24018;

    // 0x1815a6064: xor rbx, r9
    rbx = t62;

    // 0x1815a6073: xor rsi, rbx
    rsi = t63;

    // 0x1815a607d: sete cl
    rcx = t64;

    // 0x1815a6080: mov edi, ecx
    rdi = t65;

    // 0x1815a608f: mov r14, r13
    r14 = v23907;

    // 0x1815a6092: xor r14, rbx
    r14 = t66;

    // 0x1815a6095: imul r14, rbx
    r14 = t67;

    // 0x1815a6099: mov rsi, r14
    rsi = v24087;

    // 0x1815a609e: shr rsi, cl
    rsi = t68;

    // 0x1815a60a1: mov r15, r14
    r15 = v24087;

    // 0x1815a60a4: shr r15, 0x20
    r15 = t69;

    // 0x1815a60a8: mov ecx, esi
    rcx = t70;

    // 0x1815a60aa: shr r15, cl
    r15 = t71;

    // 0x1815a60ad: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v17821;

    // 0x1815a60b4: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v17849;

    // 0x1815a60bf: xor r15, r14
    r15 = t72;

    // 0x1815a60c2: imul r15, rbx
    r15 = t73;

    // 0x1815a60c6: mov ebx, edi
    rbx = t65;

    // 0x1815a60c8: and ebx, eax
    rbx = t74;

    // 0x1815a60ca: xor r15, r9
    r15 = t75;

    // 0x1815a60d9: xor rcx, r15
    rcx = t76;

    // 0x1815a60e3: sete al
    rax = t77;

    // 0x1815a60e6: mov r10d, eax
    r10 = t78;

    // 0x1815a60f9: mov rsi, r13
    rsi = v23907;

    // 0x1815a60fc: xor rsi, r15
    rsi = t79;

    // 0x1815a60ff: imul rsi, r15
    rsi = t80;

    // 0x1815a6103: mov rax, rsi
    rax = v24205;

    // 0x1815a6108: shr rax, cl
    rax = t81;

    // 0x1815a610b: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v17940;

    // 0x1815a611c: mov rcx, qword ptr [rbp - 0x188]
    rcx = v18175;

    // 0x1815a6123: mov rdi, qword ptr [rbp - 0x180]
    rdi = v18203;

    // 0x1815a612e: mov r12, rsi
    r12 = v24205;

    // 0x1815a6131: shr r12, 0x20
    r12 = t82;

    // 0x1815a6135: mov ecx, eax
    rcx = t83;

    // 0x1815a6137: shr r12, cl
    r12 = t84;

    // 0x1815a613a: xor r12, rsi
    r12 = t85;

    // 0x1815a613d: imul r12, r15
    r12 = t86;

    // 0x1815a6141: xor r12, r9
    r12 = t87;

    // 0x1815a6150: xor rcx, r12
    rcx = t88;

    // 0x1815a615a: sete al
    rax = t89;

    // 0x1815a615d: mov edi, eax
    rdi = t90;

    // 0x1815a616f: mov r15, r13
    r15 = v23907;

    // 0x1815a6172: xor r15, rax
    r15 = t91;

    // 0x1815a6175: imul r15, rax
    r15 = t92;

    // 0x1815a6179: mov rsi, r15
    rsi = v24324;

    // 0x1815a617e: shr rsi, cl
    rsi = t93;

    // 0x1815a6181: mov rcx, qword ptr [rbp - 0x198]
    rcx = v18326;

    // 0x1815a6188: mov rdx, qword ptr [rbp - 0x190]
    rdx = v18345;

    // 0x1815a6193: mov rdx, r15
    rdx = v24324;

    // 0x1815a6196: shr rdx, 0x20
    rdx = t94;

    // 0x1815a619a: mov ecx, esi
    rcx = t95;

    // 0x1815a619c: shr rdx, cl
    rdx = t96;

    // 0x1815a619f: mov r13d, r10d
    r13 = t78;

    // 0x1815a61a2: and r13d, edi
    r13 = t97;

    // 0x1815a61a5: and r13d, ebx
    r13 = t98;

    // 0x1815a61ac: xor rdx, r15
    rdx = t99;

    // 0x1815a61af: imul rdx, rax
    rdx = t100;

    // 0x1815a61b3: xor rdx, r9
    rdx = t101;

    // 0x1815a61b6: mov rax, rdx
    rax = v24413;

    // 0x1815a61c0: add r11, r8
    r11 = v24026;

    // 0x1815a61cd: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v15634;

    // 0x1815a61d4: mov rbx, rdi
    rbx = v24443;

    // 0x1815a61d7: xor rbx, r8
    rbx = v24441;

    // 0x1815a61de: mov rdx, rbx
    rdx = v24454;

    // 0x1815a61e1: mov r10b, byte ptr [rbp - 0x10]
    r10 = t102;

    // 0x1815a61e5: mov ecx, r10d
    rcx = t103;

    // 0x1815a61eb: sub rax, r11
    rax = t104;

    // 0x1815a61ee: mov rsi, rbx
    rsi = v24454;

    // 0x1815a6204: mov r12, rdi
    r12 = v24443;

    // 0x1815a6207: xor r12, r14
    r12 = v24498;

    // 0x1815a620e: mov rdx, r12
    rdx = v24509;

    // 0x1815a6211: mov ecx, r10d
    rcx = t105;

    // 0x1815a6221: add r9, rax
    r9 = t106;

    // 0x1815a6224: mov r15, r12
    r15 = v24509;

    // 0x1815a6230: xor rsi, rbx
    rsi = v24454;

    // 0x1815a6237: xor r15, r12
    r15 = v24509;

    // 0x1815a6244: mov r8, rdi
    r8 = v24443;

    // 0x1815a6247: xor r8, rax
    r8 = v24571;

    // 0x1815a624e: mov rdx, r8
    rdx = v24582;

    // 0x1815a6251: mov ecx, r10d
    rcx = t107;

    // 0x1815a625e: mov rbx, r8
    rbx = v24582;

    // 0x1815a6298: mov rbx, rdi
    rbx = v24443;

    // 0x1815a629b: xor rbx, rax
    rbx = v24663;

    // 0x1815a62a2: mov rdx, rbx
    rdx = v24674;

    // 0x1815a62a5: mov ecx, r10d
    rcx = t108;

    // 0x1815a62ae: mov r14, rbx
    r14 = v24674;

    // 0x1815a62ba: xor r14, rbx
    r14 = v24674;

    // 0x1815a62d1: imul r9, r13
    r9 = t109;

    // 0x1815a62e0: add r9, r11
    r9 = t110;

    // 0x1815a62ed: sub rdx, r9
    rdx = t111;

    // 0x1815a62fc: imul rdx, rax
    rdx = v24767;

    // 0x1815a6307: mov rax, qword ptr [rbp - 0x28]
    rax = v23036;

    // 0x1815a6311: lea r15, [r9 + rdx]
    r15 = t112;

    // 0x1815a631f: sub rcx, r15
    rcx = t113;

    // 0x1815a632d: add r15, rcx
    r15 = v24830;

    // 0x1815a633a: mov r11, qword ptr [rbp - 0x100]
    r11 = v15593;

    // 0x1815a6341: mov r14, r11
    r14 = v24867;

    // 0x1815a6344: xor r14, r8
    r14 = t114;

    // 0x1815a6347: imul r14, r8
    r14 = t115;

    // 0x1815a634b: mov r13, qword ptr [rbp - 0x68]
    r13 = v15444;

    // 0x1815a6358: mov rdx, r14
    rdx = v24878;

    // 0x1815a635d: shr rdx, cl
    rdx = t116;

    // 0x1815a636a: sub rdi, r15
    rdi = t117;

    // 0x1815a636d: mov r12, r14
    r12 = v24878;

    // 0x1815a6370: shr r12, 0x20
    r12 = t118;

    // 0x1815a6374: mov ecx, edx
    rcx = t119;

    // 0x1815a6376: shr r12, cl
    r12 = t120;

    // 0x1815a6383: mov rdx, r11
    rdx = v24867;

    // 0x1815a6386: xor rdx, r15
    rdx = t121;

    // 0x1815a6389: imul rdx, r15
    rdx = t122;

    // 0x1815a638d: mov rsi, rdx
    rsi = v24952;

    // 0x1815a6392: shr rsi, cl
    rsi = t123;

    // 0x1815a6395: xor r12, r14
    r12 = t124;

    // 0x1815a6398: imul r12, r8
    r12 = t125;

    // 0x1815a639c: mov r8, rdx
    r8 = v24952;

    // 0x1815a639f: shr r8, 0x20
    r8 = t126;

    // 0x1815a63a3: mov ecx, esi
    rcx = t127;

    // 0x1815a63a5: shr r8, cl
    r8 = t128;

    // 0x1815a63a8: xor r8, rdx
    r8 = t129;

    // 0x1815a63ab: imul r8, r15
    r8 = t130;

    // 0x1815a63af: mov r10, qword ptr [rbp - 0xc0]
    r10 = v17617;

    // 0x1815a63c3: imul rdi, rax
    rdi = v24914;

    // 0x1815a63ce: xor r8, r12
    r8 = t131;

    // 0x1815a63e0: sete al
    rax = t132;

    // 0x1815a63e3: mov r13d, eax
    r13 = t133;

    // 0x1815a63f0: mov r8, r11
    r8 = v24867;

    // 0x1815a63f3: xor r8, rsi
    r8 = t134;

    // 0x1815a63f6: imul r8, rsi
    r8 = t135;

    // 0x1815a63fa: mov rdx, r8
    rdx = v25087;

    // 0x1815a63ff: shr rdx, cl
    rdx = t136;

    // 0x1815a6402: mov rax, qword ptr [rbp - 0x40]
    rax = v18394;

    // 0x1815a6406: mov rcx, qword ptr [rbp - 0x178]
    rcx = v19471;

    // 0x1815a6415: mov r14, r8
    r14 = v25087;

    // 0x1815a6418: shr r14, 0x20
    r14 = t137;

    // 0x1815a641c: mov ecx, edx
    rcx = t138;

    // 0x1815a641e: shr r14, cl
    r14 = t139;

    // 0x1815a6421: xor r14, r8
    r14 = t140;

    // 0x1815a6424: imul r14, rsi
    r14 = t141;

    // 0x1815a6428: xor r14, r12
    r14 = t142;

    // 0x1815a643a: sete al
    rax = t143;

    // 0x1815a644b: mov r14, r11
    r14 = v24867;

    // 0x1815a644e: mov rdi, r11
    rdi = v24867;

    // 0x1815a6451: xor r14, rsi
    r14 = t144;

    // 0x1815a6454: imul r14, rsi
    r14 = t145;

    // 0x1815a6458: mov rdx, r14
    rdx = v25192;

    // 0x1815a645d: shr rdx, cl
    rdx = t146;

    // 0x1815a646a: mov rax, qword ptr [rbp - 0x60]
    rax = v23149;

    // 0x1815a6472: mov r8, r14
    r8 = v25192;

    // 0x1815a6475: shr r8, 0x20
    r8 = t147;

    // 0x1815a6479: mov ecx, edx
    rcx = t148;

    // 0x1815a647b: shr r8, cl
    r8 = t149;

    // 0x1815a6488: mov rax, qword ptr [rbp - 0x78]
    rax = v23235;

    // 0x1815a6490: xor r8, r14
    r8 = t150;

    // 0x1815a6493: imul r8, rsi
    r8 = t151;

    // 0x1815a6497: mov r15d, r13d
    r15 = t133;

    // 0x1815a649a: mov r11d, r13d
    r11 = t133;

    // 0x1815a649d: and r15d, r10d
    r15 = t152;

    // 0x1815a64a0: xor r8, r12
    r8 = t153;

    // 0x1815a64ba: mov rax, qword ptr [rbp - 0x150]
    rax = v23496;

    // 0x1815a64cc: sete r14b
    r14 = t154;

    // 0x1815a64d0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v24812;

    // 0x1815a64d4: mov rax, qword ptr [rbp - 0x1d8]
    rax = v15554;

    // 0x1815a64f8: sub rdx, rax
    rdx = t155;

    // 0x1815a64fb: mov rax, qword ptr [rbp - 0x158]
    rax = v23511;

    // 0x1815a6502: add rdx, qword ptr [rax + rcx]
    rdx = v25374;

    // 0x1815a6517: mov rax, rdi
    rax = v25183;

    // 0x1815a651a: xor rax, r8
    rax = t156;

    // 0x1815a651d: imul rax, r8
    rax = t157;

    // 0x1815a6521: mov r13, rax
    r13 = v25414;

    // 0x1815a6526: shr r13, cl
    r13 = t158;

    // 0x1815a6529: mov rsi, qword ptr [rbp - 0x20]
    rsi = v25166;

    // 0x1815a652d: mov ebx, esi
    rbx = t159;

    // 0x1815a652f: and ebx, r14d
    rbx = t160;

    // 0x1815a6532: mov rdx, rax
    rdx = v25414;

    // 0x1815a6535: shr rdx, 0x20
    rdx = t161;

    // 0x1815a6539: mov ecx, r13d
    rcx = t162;

    // 0x1815a653c: shr rdx, cl
    rdx = t163;

    // 0x1815a653f: and ebx, r15d
    rbx = t164;

    // 0x1815a6546: xor rdx, rax
    rdx = t165;

    // 0x1815a6549: imul rdx, r8
    rdx = t166;

    // 0x1815a654d: xor rdx, r12
    rdx = t167;

    // 0x1815a6557: mov rax, rdx
    rax = v25491;

    // 0x1815a655a: sub rax, r9
    rax = t168;

    // 0x1815a655d: mov rdx, qword ptr [rbp - 0x190]
    rdx = v24795;

    // 0x1815a6564: sub rax, rdx
    rax = t169;

    // 0x1815a6567: mov r8, qword ptr [rbp - 0x188]
    r8 = v24842;

    // 0x1815a656e: sub rax, r8
    rax = v25521;

    // 0x1815a6571: mov rdi, qword ptr [rbp - 0x180]
    rdi = v25032;

    // 0x1815a6578: sub rax, rdi
    rax = t170;

    // 0x1815a6585: add rcx, rax
    rcx = t171;

    // 0x1815a6588: add r9, qword ptr [rbp - 0x238]
    r9 = t172;

    // 0x1815a658f: add r9, rdx
    r9 = t173;

    // 0x1815a6592: add r9, r8
    r9 = v25567;

    // 0x1815a6595: add r9, rdi
    r9 = t174;

    // 0x1815a65a2: add rax, r9
    rax = t175;

    // 0x1815a65a5: imul rcx, rbx
    rcx = t176;

    // 0x1815a65a9: add rax, rcx
    rax = t177;

    // 0x1815a65b0: mov rcx, rsi
    rcx = v25429;

    // 0x1815a65b3: and ecx, r11d
    rcx = t178;

    // 0x1815a65b6: and r14d, r10d
    r14 = t179;

    // 0x1815a65b9: and ecx, r14d
    rcx = t180;

    // 0x1815a65bc: mov r9, qword ptr [rbp - 0x68]
    r9 = v15444;

    // 0x1815a65c7: or ecx, r10d
    rcx = t181;

    // 0x1815a65ce: mov rax, qword ptr [rbp - 0x58]
    rax = v24384;

    // 0x1815a65d2: or rax, qword ptr [rbp - 0x98]
    rax = t182;

    // 0x1815a65dd: mov rsi, qword ptr [rbp - 0x160]
    rsi = v23814;

    // 0x1815a65e4: or rax, rsi
    rax = t183;

    // 0x1815a65e7: mov r11, qword ptr [rbp - 0xe8]
    r11 = v15488;

    // 0x1815a65f1: or r9d, ecx
    r9 = t184;

    // 0x1815a65f4: mov r15, qword ptr [rbp - 0x170]
    r15 = v23585;

    // 0x1815a65fb: or r9, r15
    r9 = t185;

    // 0x1815a65fe: mov rbx, qword ptr [rbp - 0x168]
    rbx = v23695;

    // 0x1815a6605: or r15, rbx
    r15 = v25731;

    // 0x1815a6608: or r15, rax
    r15 = t186;

    // 0x1815a6619: mov rcx, qword ptr [rbp - 0x140]
    rcx = v15392;

    // 0x1815a6620: imul rdx, rcx
    rdx = t187;

    // 0x1815a6624: mov r8, r15
    r8 = v25749;

    // 0x1815a6627: mov r12, qword ptr [rbp - 0x38]
    r12 = v24777;

    // 0x1815a662b: or r8, r12
    r8 = t188;

    // 0x1815a662e: mov rdi, r8
    rdi = v25770;

    // 0x1815a6631: imul rdi, rcx
    rdi = t189;

    // 0x1815a663f: mov r10, rdi
    r10 = v25779;

    // 0x1815a6642: imul r10, r14
    r10 = t190;

    // 0x1815a6646: add r10, rdx
    r10 = t191;

    // 0x1815a6649: imul rdi, rax
    rdi = t192;

    // 0x1815a6657: imul rax, rcx
    rax = t193;

    // 0x1815a665b: add rax, rdi
    rax = t194;

    // 0x1815a665e: imul r14, rcx
    r14 = t195;

    // 0x1815a6662: add r14, rdi
    r14 = t196;

    // 0x1815a6665: mov r13, qword ptr [rbp - 0x28]
    r13 = v24812;

    // 0x1815a666d: add r10, rax
    r10 = v25791;

    // 0x1815a6670: sub r14, rax
    r14 = v25821;

    // 0x1815a6673: mov rcx, qword ptr [rbp - 0x40]
    rcx = v25462;

    // 0x1815a6677: or rcx, qword ptr [rbp - 0x10]
    rcx = t197;

    // 0x1815a667b: imul r14, rcx
    r14 = t198;

    // 0x1815a6683: add r14, r10
    r14 = t199;

    // 0x1815a6686: mov rax, rbx
    rax = v25740;

    // 0x1815a668c: or rax, r9
    rax = t200;

    // 0x1815a668f: mov r9, rax
    r9 = v25892;

    // 0x1815a6692: mov eax, dword ptr [rbp - 0x30]
    rax = t201;

    // 0x1815a6695: and al, r11b
    rax = t202;

    // 0x1815a6698: mov edx, dword ptr [rbp - 0x90]
    rdx = t203;

    // 0x1815a669e: and dl, al
    rdx = t204;

    // 0x1815a66b6: movzx eax, dl
    rax = t205;

    // 0x1815a66b9: and eax, dword ptr [rbp - 0x88]
    rax = t206;

    // 0x1815a66d2: or rax, r12
    rax = t207;

    // 0x1815a66d5: or rax, rdx
    rax = v25980;

    // 0x1815a66d8: or rax, r9
    rax = t208;

    // 0x1815a66e5: imul rdi, rax
    rdi = t209;

    // 0x1815a66f3: mul rdx
    rax = t210;
    rdx = t211;

    // 0x1815a66f6: add rdx, rdi
    rdx = t212;

    // 0x1815a6703: add rax, rdi
    rax = t213;

    // 0x1815a6710: adc rdi, rdx
    rdi = t214;

    // 0x1815a6713: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v15418;

    // 0x1815a671e: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v15405;

    // 0x1815a6733: add rdx, r9
    rdx = v26050;

    // 0x1815a6736: add rdx, rdi
    rdx = v26044;

    // 0x1815a674a: mov rax, qword ptr [rbp - 0x1d0]
    rax = v15431;

    // 0x1815a6751: imul rdx, rax
    rdx = t215;

    // 0x1815a6755: imul rdx, rcx
    rdx = t216;

    // 0x1815a6759: add rdx, rax
    rdx = t217;

    // 0x1815a6763: mov rcx, qword ptr [rbp - 0x140]
    rcx = v15392;

    // 0x1815a676a: mov rdx, qword ptr [rbp - 0x250]
    rdx = v15539;

    // 0x1815a6771: sub rcx, rdx
    rcx = t218;

    // 0x1815a6774: imul rcx, r12
    rcx = v26132;

    // 0x1815a6778: mov rsi, r12
    rsi = v25768;

    // 0x1815a6785: imul rax, rdx
    rax = t219;

    // 0x1815a6789: sub rax, rcx
    rax = t220;

    // 0x1815a678c: mov r9, r13
    r9 = v25829;

    // 0x1815a6793: lea rdi, [rcx + rdx]
    rdi = t221;

    // 0x1815a6797: add rdi, rax
    rdi = v26166;

    // 0x1815a679a: add rax, rcx
    rax = v26140;

    // 0x1815a679d: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v25323;

    // 0x1815a67a4: sub r11, rax
    r11 = t222;

    // 0x1815a67a7: sub r11, rdx
    r11 = t223;

    // 0x1815a67b4: imul rbx, rdx
    rbx = t224;

    // 0x1815a67b8: sub rbx, rax
    rbx = t225;

    // 0x1815a67bb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v25019;

    // 0x1815a67bf: mov rax, r11
    rax = v26194;

    // 0x1815a67c2: imul rax, rcx
    rax = v26218;

    // 0x1815a67c6: add rdi, rax
    rdi = t226;

    // 0x1815a67c9: sub rbx, rax
    rbx = t227;

    // 0x1815a67cc: mov r13, qword ptr [rbp - 0x40]
    r13 = v25462;

    // 0x1815a67d0: imul rbx, r13
    rbx = t228;

    // 0x1815a67d4: add rbx, rdi
    rbx = t229;

    // 0x1815a67e9: add rax, qword ptr [rbp - 0x1d8]
    rax = v15554;

    // 0x1815a67f0: mov rdx, qword ptr [rbp - 0x198]
    rdx = v25384;

    // 0x1815a67f7: imul rdx, rcx
    rdx = v26268;

    // 0x1815a67fb: add rax, rdx
    rax = t230;

    // 0x1815a67fe: mov rcx, qword ptr [rbp - 0x60]
    rcx = v25359;

    // 0x1815a6802: sub rcx, rdx
    rcx = t231;

    // 0x1815a6805: imul rcx, r13
    rcx = t232;

    // 0x1815a6809: add rcx, rax
    rcx = t233;

    // 0x1815a681a: mov rax, qword ptr [rbp - 0x258]
    rax = v15567;

    // 0x1815a6825: mov r13, qword ptr [rbp - 0x68]
    r13 = v25853;

    // 0x1815a682d: add r10, rax
    r10 = v26317;

    // 0x1815a6830: mov r12, r13
    r12 = v26323;

    // 0x1815a6833: or r12, rsi
    r12 = t234;

    // 0x1815a6836: mov rdi, r9
    rdi = v26160;

    // 0x1815a6839: or r12, r9
    r12 = v26339;

    // 0x1815a683c: or r12, r15
    r12 = t235;

    // 0x1815a6849: imul rax, r12
    rax = t236;

    // 0x1815a6857: add rcx, rax
    rcx = t237;

    // 0x1815a685a: imul rcx, qword ptr [rbp - 0x260]
    rcx = t238;

    // 0x1815a6877: mov r9, qword ptr [rbp - 0x100]
    r9 = v15593;

    // 0x1815a687e: imul r15, r9
    r15 = t239;

    // 0x1815a6882: mov rax, r8
    rax = v25770;

    // 0x1815a6885: imul rax, r9
    rax = t240;

    // 0x1815a6893: mov rcx, rax
    rcx = v26405;

    // 0x1815a6896: imul rcx, rdx
    rcx = t241;

    // 0x1815a689a: add rcx, r15
    rcx = t242;

    // 0x1815a689d: imul rax, rsi
    rax = t243;

    // 0x1815a68ab: imul rsi, r9
    rsi = t244;

    // 0x1815a68af: imul r9, rdx
    r9 = t245;

    // 0x1815a68b3: add rsi, rax
    rsi = t246;

    // 0x1815a68b6: add r9, rax
    r9 = t247;

    // 0x1815a68bd: add rcx, rsi
    rcx = v26417;

    // 0x1815a68c0: sub r9, rsi
    r9 = v26447;

    // 0x1815a68c3: imul r9, r13
    r9 = t248;

    // 0x1815a68c7: add r9, rcx
    r9 = t249;

    // 0x1815a68db: mov rax, qword ptr [rbp - 0x268]
    rax = v15608;

    // 0x1815a68e2: imul r15, rax
    r15 = t250;

    // 0x1815a68e6: imul r15, r13
    r15 = t251;

    // 0x1815a68ea: add r15, rax
    r15 = t252;

    // 0x1815a68f7: imul rcx, r12
    rcx = t253;

    // 0x1815a6905: add r9, rcx
    r9 = t254;

    // 0x1815a6908: imul r9, qword ptr [rbp - 0x270]
    r9 = t255;

    // 0x1815a691e: mov rax, qword ptr [rbp - 0xb0]
    rax = v15634;

    // 0x1815a6929: or r8, rdi
    r8 = v25770;

    // 0x1815a693a: mov rsi, r8
    rsi = v26555;

    // 0x1815a6941: add rsi, rdx
    rsi = v26544;

    // 0x1815a694c: add rdx, qword ptr [rbp - 0x248]
    rdx = v17783;

    // 0x1815a695b: add rdx, r8
    rdx = v26589;

    // 0x1815a695e: add rax, r8
    rax = v26589;

    // 0x1815a6966: add rsi, rdx
    rsi = v26613;

    // 0x1815a6969: sub rax, rdx
    rax = v26605;

    // 0x1815a6971: add rax, rsi
    rax = v26617;

    // 0x1815a6985: imul rcx, r12
    rcx = t256;

    // 0x1815a6993: add rsi, rcx
    rsi = t257;

    // 0x1815a6996: imul rsi, qword ptr [rbp - 0x278]
    rsi = t258;

    // 0x1815a69a8: mov rax, qword ptr [rbp - 0x1e8]
    rax = v15662;

    // 0x1815a69b2: add r12, qword ptr [rbp - 0x280]
    r12 = v15688;

    // 0x1815a69c3: mov r11, qword ptr [rbp - 0x288]
    r11 = v15649;

    // 0x1815a69ca: mov rcx, r11
    rcx = v26714;

    // 0x1815a69d0: mov rax, qword ptr [rbp - 0x108]
    rax = v24164;

    // 0x1815a69d7: or rax, qword ptr [rbp - 0x110]
    rax = t259;

    // 0x1815a69de: mov rdi, qword ptr [rbp - 0x20]
    rdi = v25667;

    // 0x1815a69e2: or edi, dword ptr [rbp - 0x38]
    rdi = t260;

    // 0x1815a69f2: or rax, qword ptr [rbp - 0x1b8]
    rax = t261;

    // 0x1815a69f9: mov rax, qword ptr [rbp - 0x228]
    rax = v14099;

    // 0x1815a6a00: mov r13, qword ptr [rbp - 0x78]
    r13 = v25605;

    // 0x1815a6a0b: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v26078;

    // 0x1815a6a16: mov r14, qword ptr [rbp - 0x1c8]
    r14 = v26054;

    // 0x1815a6a21: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v26109;

    // 0x1815a6a30: mov rbx, qword ptr [rbp - 0x60]
    rbx = v26296;

    // 0x1815a6a42: mov r10, qword ptr [rbp - 0x140]
    r10 = v26378;

    // 0x1815a6a50: mov r10, qword ptr [rbp - 0x100]
    r10 = v26479;

    // 0x1815a6a6c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v26637;

    // 0x1815a6a7a: mov r9, rax
    r9 = v26763;

    // 0x1815a6a7d: setne al
    rax = t262;

    // 0x1815a6a80: or al, r8b
    rax = t262;

    // 0x1815a6a83: and al, dl
    rax = t263;

    // 0x1815a6a85: movzx eax, al
    rax = t264;

    // 0x1815a6a88: or rax, rdi
    rax = t265;

    // 0x1815a6a8b: or rax, qword ptr [rbp - 0xc0]
    rax = v26946;

    // 0x1815a6a92: imul rcx, rax
    rcx = t266;

    // 0x1815a6a96: mul qword ptr [rbp - 0x1e8]
    rax = t267;
    rdx = t268;

    // 0x1815a6a9d: add rdx, rcx
    rdx = t269;

    // 0x1815a6aa0: add rax, r12
    rax = t270;

    // 0x1815a6aa3: adc rdx, r11
    rdx = t271;

    // 0x1815a6abb: mov rbx, r9
    rbx = v26924;

    // 0x1815a6abe: mov rax, qword ptr [rbp - 0x120]
    rax = v22343;

    // 0x1815a6ac8: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v22421;

    // 0x1815a6ae3: mov rdx, qword ptr [rbp - 0x118]
    rdx = v22358;

    // 0x1815a6aed: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v16339;

    // 0x1815a6b29: or rdx, rsi
    rdx = v27152;

    // 0x1815a6b48: mov r8, qword ptr [rbp - 0x80]
    r8 = v23972;

    // 0x1815a6b5e: add rax, rsi
    rax = v27175;

    // 0x1815a6b79: add r12, rdi
    r12 = v27211;

    // 0x1815a6b7c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v25687;

    // 0x1815a6b80: imul r12, rsi
    r12 = t272;

    // 0x1815a6b84: sub rdi, r12
    rdi = t273;

    // 0x1815a6b91: add r8, rdi
    r8 = t274;

    // 0x1815a6b94: mov r9, qword ptr [rbp - 0x38]
    r9 = v24777;

    // 0x1815a6b98: imul r8, r9
    r8 = v27237;

    // 0x1815a6b9c: or r9, rsi
    r9 = t275;

    // 0x1815a6bad: add r10, rcx
    r10 = v27181;

    // 0x1815a6bb0: or r9, qword ptr [rbp - 0x28]
    r9 = v27251;

    // 0x1815a6bb4: mov r11, qword ptr [rbp - 0x290]
    r11 = v15675;

    // 0x1815a6bbb: lea rcx, [r10 + r11]
    rcx = v27264;

    // 0x1815a6bbf: imul rcx, r9
    rcx = t276;

    // 0x1815a6bd1: add rdx, r10
    rdx = v27264;

    // 0x1815a6bd4: add rax, rcx
    rax = t277;

    // 0x1815a6bd7: sub rdx, rcx
    rdx = t278;

    // 0x1815a6bda: imul rdx, qword ptr [rbp - 0x68]
    rdx = t279;

    // 0x1815a6bdf: add rdx, rax
    rdx = t280;

    // 0x1815a6bf3: mov r11, qword ptr [rbp - 0x238]
    r11 = v15379;

    // 0x1815a6c15: mov eax, dword ptr [rbp - 0x88]
    rax = t281;

    // 0x1815a6c1b: and eax, dword ptr [rbp - 0xe8]
    rax = t282;

    // 0x1815a6c21: mov r14d, dword ptr [rbp - 0x30]
    r14 = t283;

    // 0x1815a6c25: and r14d, dword ptr [rbp - 0x90]
    r14 = t284;

    // 0x1815a6c2c: and r14d, eax
    r14 = t285;

    // 0x1815a6c93: add r9, qword ptr [rbp - 0xd0]
    r9 = t286;

    // 0x1815a6ca0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v23998;

    // 0x1815a6cae: mov ebx, r9d
    rbx = t287;

    // 0x1815a6cb1: sub ebx, r11d
    rbx = t288;

    // 0x1815a6cb4: imul ebx, r14d
    rbx = t289;

    // 0x1815a6cbc: shr r9, 0x20
    r9 = t290;

    // 0x1815a6cc0: sub r9d, edx
    r9 = t291;

    // 0x1815a6cc3: imul r9d, r14d
    r9 = t292;

    // 0x1815a6cc7: or r14d, esi
    r14 = t293;

    // 0x1815a6cca: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v15554;

    // 0x1815a6cd1: sub r13d, r10d
    r13 = t294;

    // 0x1815a6cd4: imul r13d, r14d
    r13 = t295;

    // 0x1815a6cf3: add rax, qword ptr [rbp - 0x1b0]
    rax = t296;

    // 0x1815a6d00: mov r15d, eax
    r15 = t297;

    // 0x1815a6d03: sub r15d, r10d
    r15 = t298;

    // 0x1815a6d06: add r10d, r13d
    r10 = t299;

    // 0x1815a6d09: sub r14d, r13d
    r14 = t300;

    // 0x1815a6d0c: sub r15d, r13d
    r15 = t301;

    // 0x1815a6d13: add r10d, r14d
    r10 = t299;

    // 0x1815a6d16: sub r15d, r14d
    r15 = t301;

    // 0x1815a6d19: mov r14, qword ptr [rbp - 0x40]
    r14 = v25462;

    // 0x1815a6d1d: imul r15d, r14d
    r15 = t302;

    // 0x1815a6d21: add r15d, r10d
    r15 = t303;

    // 0x1815a6d24: mov r10, qword ptr [rbp - 0x228]
    r10 = v14099;

    // 0x1815a6d39: sub ecx, ebx
    rcx = t304;

    // 0x1815a6d3e: shr rax, 0x20
    rax = t305;

    // 0x1815a6d42: sub eax, r11d
    rax = t306;

    // 0x1815a6d45: sub eax, ebx
    rax = t307;

    // 0x1815a6d47: add ebx, r11d
    rbx = t308;

    // 0x1815a6d4a: sub eax, ecx
    rax = t307;

    // 0x1815a6d4c: add ebx, ecx
    rbx = t308;

    // 0x1815a6d4e: imul eax, r14d
    rax = t309;

    // 0x1815a6d52: add ebx, eax
    rbx = t310;

    // 0x1815a6d5b: add r9d, edx
    r9 = t311;

    // 0x1815a6d74: sub rdi, r8
    rdi = t312;

    // 0x1815a6d81: add rcx, rdi
    rcx = t313;

    // 0x1815a6d89: sub rdi, rcx
    rdi = v27876;

    // 0x1815a6d96: add rdx, rdi
    rdx = t314;

    // 0x1815a6d99: imul rdx, qword ptr [rbp - 0x10]
    rdx = v27908;

    // 0x1815a6d9e: sub rdi, rdx
    rdi = t315;

    // 0x1815a6dab: add r9, rdi
    r9 = t316;

    // 0x1815a6dae: imul r9, r14
    r9 = t317;

    // 0x1815a6db2: add rax, qword ptr [rbp - 0x230]
    rax = v15514;

    // 0x1815a6db9: add rax, r12
    rax = t318;

    // 0x1815a6dbc: add rax, r8
    rax = t319;

    // 0x1815a6dbf: add rax, rcx
    rax = v27958;

    // 0x1815a6dc2: add rax, rdx
    rax = t320;

    // 0x1815a6dc5: add rax, r9
    rax = t321;

    // 0x1815a6dd2: add rcx, rax
    rcx = t322;

    // 0x1815a6dd5: add rcx, qword ptr [rbp - 0x78]
    rcx = t323;

    // 0x1815a6dd9: mov r12, r10
    r12 = v27746;

    // 0x1815a6de3: pop rbp
    rbp = v15352;

    // 0x1803c8dcd: mov rsp, r12
    rsp = v28008;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v25875;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v26815;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v26246;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v26839;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v26329;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v26863;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v26876;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v26510;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14205;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v26534;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v26911;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v26672;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t324;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v27321;

    // 0x180185a9d: mov rsi, rdx
    rsi = v28052;

    // 0x180185aa0: mov rbx, rcx
    rbx = v28050;

    // 0x180185aad: mov rdx, rcx
    rdx = v28050;

    // 0x180185ab0: imul rdx, rax
    rdx = t325;

    // 0x180185ab4: mov r15, rdx
    r15 = v28203;

    // 0x180185ab7: shr r15, 0x20
    r15 = t326;

    // 0x180185abb: mov rcx, rdx
    rcx = v28203;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t327;

    // 0x180185ac2: shr r15, cl
    r15 = t328;

    // 0x180185ac5: xor r15, rdx
    r15 = t329;

    // 0x180185ac8: imul r15, rax
    r15 = t330;

    // 0x180185acc: xor r15, rbx
    r15 = t331;

    // 0x180185ad9: imul rax, r15
    rax = t332;

    // 0x180185ae4: neg rax
    rax = t333;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t334;

    // 0x180185b00: neg rax
    rax = t335;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t336;

    // 0x180185b1c: neg rax
    rax = t337;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t338;

    // 0x180185b38: neg rax
    rax = t339;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t340;

    // 0x180185b57: xor r8, rbx
    r8 = t341;

    // 0x180185b5a: xor r8, rax
    r8 = t342;

    // 0x180185b67: imul rax, r15
    rax = t343;

    // 0x180185b72: sub r9, rax
    r9 = t344;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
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
    *(uint8_t*)0x7fff001fee7f = t352;
    *(uint8_t*)0x7fff001fee7e = t353;
    *(uint8_t*)0x7fff001fee7d = t354;
    *(uint8_t*)0x7fff001fee7c = t355;
    *(uint8_t*)0x7fff001fee7b = t356;
    *(uint8_t*)0x7fff001fee7a = t357;
    *(uint8_t*)0x7fff001fee79 = t358;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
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
    *(uint8_t*)0x7fff001feebf = t366;
    *(uint8_t*)0x7fff001feebe = t367;
    *(uint8_t*)0x7fff001feebd = t368;
    *(uint8_t*)0x7fff001feebc = t369;
    *(uint8_t*)0x7fff001feebb = t370;
    *(uint8_t*)0x7fff001feeba = t371;
    *(uint8_t*)0x7fff001feeb9 = t372;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t373;
    *(uint8_t*)0x7fff001feec6 = t374;
    *(uint8_t*)0x7fff001feec5 = t375;
    *(uint8_t*)0x7fff001feec4 = t376;
    *(uint8_t*)0x7fff001feec3 = t377;
    *(uint8_t*)0x7fff001feec2 = t378;
    *(uint8_t*)0x7fff001feec1 = t379;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t380;
    *(uint8_t*)0x7fff001feee6 = t381;
    *(uint8_t*)0x7fff001feee5 = t382;
    *(uint8_t*)0x7fff001feee4 = t383;
    *(uint8_t*)0x7fff001feee3 = t384;
    *(uint8_t*)0x7fff001feee2 = t385;
    *(uint8_t*)0x7fff001feee1 = t386;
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
    *(uint8_t*)0x7fff001feeff = t387;
    *(uint8_t*)0x7fff001feefe = t388;
    *(uint8_t*)0x7fff001feefd = t389;
    *(uint8_t*)0x7fff001feefc = t390;
    *(uint8_t*)0x7fff001feefb = t391;
    *(uint8_t*)0x7fff001feefa = t392;
    *(uint8_t*)0x7fff001feef9 = t393;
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
    *(uint8_t*)0x7fff001fef0f = t394;
    *(uint8_t*)0x7fff001fef0e = t395;
    *(uint8_t*)0x7fff001fef0d = t396;
    *(uint8_t*)0x7fff001fef0c = t397;
    *(uint8_t*)0x7fff001fef0b = t398;
    *(uint8_t*)0x7fff001fef0a = t399;
    *(uint8_t*)0x7fff001fef09 = t400;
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
    *(uint8_t*)0x7fff001fef37 = t401;
    *(uint8_t*)0x7fff001fef36 = t402;
    *(uint8_t*)0x7fff001fef35 = t403;
    *(uint8_t*)0x7fff001fef34 = t404;
    *(uint8_t*)0x7fff001fef33 = t405;
    *(uint8_t*)0x7fff001fef32 = t406;
    *(uint8_t*)0x7fff001fef31 = t407;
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
    *(uint8_t*)0x7fff001fef67 = t408;
    *(uint8_t*)0x7fff001fef66 = t409;
    *(uint8_t*)0x7fff001fef65 = t410;
    *(uint8_t*)0x7fff001fef64 = t411;
    *(uint8_t*)0x7fff001fef63 = t412;
    *(uint8_t*)0x7fff001fef62 = t413;
    *(uint8_t*)0x7fff001fef61 = t414;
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
    *(uint8_t*)0x7fff001fef7f = t415;
    *(uint8_t*)0x7fff001fef7e = t416;
    *(uint8_t*)0x7fff001fef7d = t417;
    *(uint8_t*)0x7fff001fef7c = t418;
    *(uint8_t*)0x7fff001fef7b = t419;
    *(uint8_t*)0x7fff001fef7a = t420;
    *(uint8_t*)0x7fff001fef79 = t421;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t422;
    *(uint8_t*)0x7fff001fefbe = t423;
    *(uint8_t*)0x7fff001fefbd = t424;
    *(uint8_t*)0x7fff001fefbc = t425;
    *(uint8_t*)0x7fff001fefbb = t426;
    *(uint8_t*)0x7fff001fefba = t427;
    *(uint8_t*)0x7fff001fefb9 = t428;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803954fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18017b7c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18017b7d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181655148: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18165516f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7e44fa6cb76f041;

    // 0x181655175: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v2813;

    // 0x181655188: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7e44fa6cb76f042;

    // 0x181655197: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v2845;

    // 0x1816551bc: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2871;

    // 0x1816551c3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2892;

    // 0x1816551f4: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2948;

    // 0x181655202: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x181655231: mov qword ptr [rbp - 0x258], r12
    *(uint64_t*)0x7fff001febd8 = v2673;

    // 0x18165528e: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2843;

    // 0x181655299: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3158;

    // 0x1816552b4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816552bd: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x1;
    *(uint32_t*)0x7fff001fec28 = 0x1;

    // 0x181655304: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165530d: mov dword ptr [rbp - 0x20c], ecx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint32_t*)0x7fff001fec24 = 0x1;

    // 0x181655354: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655381: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3425;

    // 0x18165540a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3572;

    // 0x181655418: mov qword ptr [rbp - 0x260], rsi
    *(uint64_t*)0x7fff001febd0 = v3593;

    // 0x181655423: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t429;
    *(uint8_t*)0x7fff001fecfe = t430;
    *(uint8_t*)0x7fff001fecfd = t431;
    *(uint8_t*)0x7fff001fecfc = t432;
    *(uint8_t*)0x7fff001fecfb = t433;
    *(uint8_t*)0x7fff001fecfa = t434;
    *(uint8_t*)0x7fff001fecf9 = t435;
    *(uint64_t*)0x7fff001fecf8 = v3606;

    // 0x18165542e: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t436;
    *(uint8_t*)0x7fff001fed46 = t437;
    *(uint8_t*)0x7fff001fed45 = t438;
    *(uint8_t*)0x7fff001fed44 = t439;
    *(uint8_t*)0x7fff001fed43 = t440;
    *(uint8_t*)0x7fff001fed42 = t441;
    *(uint8_t*)0x7fff001fed41 = t442;
    *(uint64_t*)0x7fff001fed40 = v3619;

    // 0x181655439: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x1;
    *(uint8_t*)0x7fff001feb7b = 0x7f;
    *(uint8_t*)0x7fff001feb7a = 0xff;
    *(uint8_t*)0x7fff001feb79 = 0xb6;
    *(uint64_t*)0x7fff001feb78 = v3632;

    // 0x181655444: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t443;
    *(uint8_t*)0x7fff001fecf6 = t444;
    *(uint8_t*)0x7fff001fecf5 = t445;
    *(uint8_t*)0x7fff001fecf4 = t446;
    *(uint8_t*)0x7fff001fecf3 = t447;
    *(uint8_t*)0x7fff001fecf2 = t448;
    *(uint8_t*)0x7fff001fecf1 = t449;
    *(uint64_t*)0x7fff001fecf0 = v3645;

    // 0x181655452: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = t450;
    *(uint8_t*)0x7fff001feb96 = t451;
    *(uint8_t*)0x7fff001feb95 = t452;
    *(uint8_t*)0x7fff001feb94 = t453;
    *(uint8_t*)0x7fff001feb93 = t454;
    *(uint8_t*)0x7fff001feb92 = t455;
    *(uint8_t*)0x7fff001feb91 = t456;
    *(uint64_t*)0x7fff001feb90 = v3658;

    // 0x181655460: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v3671;

    // 0x18165546e: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t457;
    *(uint8_t*)0x7fff001fecee = t458;
    *(uint8_t*)0x7fff001feced = t459;
    *(uint8_t*)0x7fff001fecec = t460;
    *(uint8_t*)0x7fff001feceb = t461;
    *(uint8_t*)0x7fff001fecea = t462;
    *(uint8_t*)0x7fff001fece9 = t463;
    *(uint64_t*)0x7fff001fece8 = v3684;

    // 0x18165547c: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t464;
    *(uint8_t*)0x7fff001fece6 = t465;
    *(uint8_t*)0x7fff001fece5 = t466;
    *(uint8_t*)0x7fff001fece4 = t467;
    *(uint8_t*)0x7fff001fece3 = t468;
    *(uint8_t*)0x7fff001fece2 = t469;
    *(uint8_t*)0x7fff001fece1 = t470;
    *(uint64_t*)0x7fff001fece0 = v3697;

    // 0x18165548a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t471;
    *(uint8_t*)0x7fff001fecde = t472;
    *(uint8_t*)0x7fff001fecdd = t473;
    *(uint8_t*)0x7fff001fecdc = t474;
    *(uint8_t*)0x7fff001fecdb = t475;
    *(uint8_t*)0x7fff001fecda = t476;
    *(uint8_t*)0x7fff001fecd9 = t477;
    *(uint64_t*)0x7fff001fecd8 = v3710;

    // 0x181655498: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t478;
    *(uint8_t*)0x7fff001fecd6 = t479;
    *(uint8_t*)0x7fff001fecd5 = t480;
    *(uint8_t*)0x7fff001fecd4 = t481;
    *(uint8_t*)0x7fff001fecd3 = t482;
    *(uint8_t*)0x7fff001fecd2 = t483;
    *(uint8_t*)0x7fff001fecd1 = t484;
    *(uint64_t*)0x7fff001fecd0 = v3723;

    // 0x1816554a6: mov qword ptr [rbp - 0x238], rdx
    *(uint64_t*)0x7fff001febf8 = v3736;

    // 0x1816554b9: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v3753;

    // 0x1816554c5: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v3766;

    // 0x1816554e6: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3793;

    // 0x1816554f0: mov dword ptr [rbp - 0x5c], eax
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x18165551a: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165552a: mov qword ptr [rbp - 0x250], rcx
    *(uint64_t*)0x7fff001febe0 = v3865;

    // 0x18165553e: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165554f: mov qword ptr [rbp - 0x2a8], r11
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v3891;

    // 0x181655567: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3983;

    // 0x181655596: mov qword ptr [rbp - 0x188], r8
    *(uint64_t*)0x7fff001feca8 = v3824;

    // 0x1816555a5: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816555b4: cmp si, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816555c1: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655679: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v4402;

    // 0x181655687: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4417;

    // 0x18165569a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816556e1: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655724: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165572e: mov qword ptr [rbp - 0x240], rdi
    *(uint64_t*)0x7fff001febf0 = v4630;

    // 0x18165575a: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4670;

    // 0x1816557c3: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4788;

    // 0x1816557d3: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v4811;

    // 0x181655814: mov dword ptr [rbp - 0x1d8], eax
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x18165581e: mov dword ptr [rbp - 0x1e8], eax
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x18165583d: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165584b: mov qword ptr [rbp - 0x218], rdi
    *(uint64_t*)0x7fff001fec18 = v4830;

    // 0x18165585a: mov dword ptr [rbp - 0x1d4], edx
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x181655866: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4985;

    // 0x18165586a: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165587a: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v4935;

    // 0x181655888: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v5054;

    // 0x181655892: mov dword ptr [rbp - 0x1dc], esi
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x18165589a: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816558c5: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816558cd: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816558e5: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5218;

    // 0x181655912: mov dword ptr [rbp - 0x1d0], ecx
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x181655958: mov qword ptr [rbp - 0x248], rdx
    *(uint64_t*)0x7fff001febe8 = v5388;

    // 0x181655a40: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655a57: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v5687;

    // 0x181655b27: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v5911;

    // 0x181655b50: mov qword ptr [rbp - 0x228], rcx
    *(uint64_t*)0x7fff001fec08 = v5949;

    // 0x181655b5a: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5861;

    // 0x181655b88: mov qword ptr [rbp - 0x170], r12
    *(uint64_t*)0x7fff001fecc0 = v5855;

    // 0x181655b91: mov dword ptr [rbp - 0x1c4], eax
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x181655ba2: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655bb1: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655bbb: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v6042;

    // 0x181655bcb: mov dword ptr [rbp - 0x94], esi
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x181655bd1: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655be3: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655cd7: mov dword ptr [rbp - 0x1bc], edi
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x181655d05: mov dword ptr [rbp - 0x1e4], ecx
    *(uint32_t*)0x7fff001fec4c = 0x1;

    // 0x181655d47: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655d4d: mov dword ptr [rbp - 0x1e0], ecx
    *(uint32_t*)0x7fff001fec50 = 0x1;

    // 0x181655d57: mov qword ptr [rbp - 0x230], r10
    *(uint64_t*)0x7fff001fec00 = v6687;

    // 0x181655d7d: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v6731;

    // 0x181655ded: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v6852;

    // 0x181655e07: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v6883;

    // 0x181655e37: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6933;

    // 0x181655e4b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6956;

    // 0x181655e6b: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v6749;

    // 0x181655ea1: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655eb2: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655ee7: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655f03: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655f12: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181655f2d: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v6991;

    // 0x181656023: mov dword ptr [rbp - 0x1cc], ecx
    *(uint32_t*)0x7fff001fec64 = 0x1;

    // 0x181656063: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165606a: mov dword ptr [r13 + rdx], r10d
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x181656073: mov qword ptr [rbp - 0x220], rcx
    *(uint64_t*)0x7fff001fec10 = v7707;

    // 0x181656082: mov dword ptr [rbp - 0x1c8], eax
    *(uint32_t*)0x7fff001fec68 = 0x1;

    // 0x181656090: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v7740;

    // 0x18165609a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7758;

    // 0x1816560d7: cmp word ptr [rbp - 0xc0], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816560e3: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816560f4: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7882;

    // 0x18165611c: mov dword ptr [rbp - 0x28], r10d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18165612a: cmp word ptr [rbp - 0x40], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165617e: mov dword ptr [rbp - 0x40], r14d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18165618d: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656194: mov dword ptr [rbp - 0x68], r14d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18165619b: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816561a2: cmp word ptr [rbp - 0xb8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816561b2: test r13d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816561e3: cmp word ptr [rbp - 0x10], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816561eb: test dword ptr [rbp - 0xc0], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816561fc: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816562b1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816562b9: mov dword ptr [rbp - 0x9c], ecx
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1816562cc: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v8357;

    // 0x181656302: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165630b: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x181656353: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165635e: mov dword ptr [rbp - 0x1c0], ecx
    *(uint32_t*)0x7fff001fec70 = 0x1;

    // 0x181656369: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8697;

    // 0x181656436: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v8936;

    // 0x18165643e: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v8951;

    // 0x181656448: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v8968;

    // 0x18165646e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaa138906132bce21;

    // 0x181656475: mov qword ptr [rbp - 0x290], r9
    *(uint64_t*)0x7fff001feba0 = v9027;

    // 0x181656482: mov dword ptr [rbp - 0x1b8], esi
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1816564c9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd1c0fdedc7f27b6e;

    // 0x1816564d0: mov qword ptr [rbp - 0x288], r9
    *(uint64_t*)0x7fff001feba8 = v9137;

    // 0x1816564de: mov dword ptr [rbp - 0x120], esi
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x181656524: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5a22b1ffbd3b0116;

    // 0x18165652b: mov qword ptr [rbp - 0x280], rdi
    *(uint64_t*)0x7fff001febb0 = v9247;

    // 0x18165653a: mov dword ptr [rbp - 0x1b4], eax
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x181656542: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9271;

    // 0x181656553: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9297;

    // 0x1816565a6: mov qword ptr [rbp - 0x298], r8
    *(uint8_t*)0x7fff001feb9f = 0x80;
    *(uint8_t*)0x7fff001feb9e = 0x2b;
    *(uint8_t*)0x7fff001feb9d = 0x5e;
    *(uint8_t*)0x7fff001feb9c = 0x3e;
    *(uint8_t*)0x7fff001feb9b = 0xbc;
    *(uint8_t*)0x7fff001feb9a = 0x84;
    *(uint8_t*)0x7fff001feb99 = 0x49;
    *(uint64_t*)0x7fff001feb98 = v9394;

    // 0x181656632: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v9546;

    // 0x181656645: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf7c286285b4b8234;

    // 0x18165664d: mov dword ptr [rbp - 0x1b0], ecx
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x181656692: cmp r10, rax
    *(bytes<0>*)<sym> = 0xcb33de6fbe3b1f32;

    // 0x18165669b: mov dword ptr [rbp - 0x1ac], ecx
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x1816566e9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x193d5ecdcdc4861e;

    // 0x181656729: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9824;

    // 0x18165677e: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v9931;

    // 0x181656788: mov qword ptr [rbp - 0x268], r9
    *(uint64_t*)0x7fff001febc8 = v9953;

    // 0x181656792: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9915;

    // 0x18165679f: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v9986;

    // 0x1816567ac: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v10006;

    // 0x1816567ba: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v10028;

    // 0x1816567d8: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v10061;

    // 0x1816567ec: mov qword ptr [rbp - 0x278], rcx
    *(uint64_t*)0x7fff001febb8 = v10102;

    // 0x1816567fa: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t485;
    *(uint8_t*)0x7fff001fecb6 = t486;
    *(uint8_t*)0x7fff001fecb5 = t487;
    *(uint8_t*)0x7fff001fecb4 = t488;
    *(uint8_t*)0x7fff001fecb3 = t489;
    *(uint8_t*)0x7fff001fecb2 = t490;
    *(uint8_t*)0x7fff001fecb1 = t491;
    *(uint64_t*)0x7fff001fecb0 = v10124;

    // 0x181656845: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x181656865: cmp word ptr [rbp - 0x98], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656871: mov qword ptr [rbp - 0x270], rdi
    *(uint64_t*)0x7fff001febc0 = v10167;

    // 0x18165687f: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656890: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v10287;

    // 0x1816568a8: cmp word ptr [rbp - 0x94], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656970: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816569b8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656a04: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656a12: mov dword ptr [rbp - 0x8c], ecx
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x181656ac7: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10983;

    // 0x181656ad2: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t492;
    *(uint8_t*)0x7fff001fed46 = t493;
    *(uint8_t*)0x7fff001fed45 = t494;
    *(uint8_t*)0x7fff001fed44 = t495;
    *(uint8_t*)0x7fff001fed43 = t496;
    *(uint8_t*)0x7fff001fed42 = t497;
    *(uint8_t*)0x7fff001fed41 = t498;
    *(uint64_t*)0x7fff001fed40 = v11005;

    // 0x181656b7f: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t499;
    *(uint8_t*)0x7fff001fecf6 = t500;
    *(uint8_t*)0x7fff001fecf5 = t501;
    *(uint8_t*)0x7fff001fecf4 = t502;
    *(uint8_t*)0x7fff001fecf3 = t503;
    *(uint8_t*)0x7fff001fecf2 = t504;
    *(uint8_t*)0x7fff001fecf1 = t505;
    *(uint64_t*)0x7fff001fecf0 = v11208;

    // 0x181656bc6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v11296;

    // 0x181656bfe: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v10929;

    // 0x181656c41: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v11445;

    // 0x181656c67: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t513;
    *(uint8_t*)0x7fff001fec9e = t514;
    *(uint8_t*)0x7fff001fec9d = t515;
    *(uint8_t*)0x7fff001fec9c = t516;
    *(uint8_t*)0x7fff001fec9b = t517;
    *(uint8_t*)0x7fff001fec9a = t518;
    *(uint8_t*)0x7fff001fec99 = t519;
    *(uint64_t*)0x7fff001fec98 = v11482;

    // 0x181656d0b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t520;
    *(uint8_t*)0x7fff001fed6e = t521;
    *(uint8_t*)0x7fff001fed6d = t522;
    *(uint8_t*)0x7fff001fed6c = t523;
    *(uint8_t*)0x7fff001fed6b = t524;
    *(uint8_t*)0x7fff001fed6a = t525;
    *(uint8_t*)0x7fff001fed69 = t526;
    *(uint64_t*)0x7fff001fed68 = v11681;

    // 0x181656d2a: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t527;
    *(uint8_t*)0x7fff001fec8e = t528;
    *(uint8_t*)0x7fff001fec8d = t529;
    *(uint8_t*)0x7fff001fec8c = t530;
    *(uint8_t*)0x7fff001fec8b = t531;
    *(uint8_t*)0x7fff001fec8a = t532;
    *(uint8_t*)0x7fff001fec89 = t533;
    *(uint64_t*)0x7fff001fec88 = v11716;

    // 0x181656d8a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t534;
    *(uint8_t*)0x7fff001fecce = t535;
    *(uint8_t*)0x7fff001feccd = t536;
    *(uint8_t*)0x7fff001feccc = t537;
    *(uint8_t*)0x7fff001feccb = t538;
    *(uint8_t*)0x7fff001fecca = t539;
    *(uint8_t*)0x7fff001fecc9 = t540;
    *(uint64_t*)0x7fff001fecc8 = v11812;

    // 0x181656df6: add qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v11296;

    // 0x181656e8c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v12093;

    // 0x181656ebb: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v12128;

    // 0x181656ed3: mov dword ptr [rbp - 0x160], eax
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x181656edc: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v12171;

    // 0x181656ee6: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v12190;

    // 0x181656f12: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656f23: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656f3b: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656f52: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656f5a: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656fe7: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181656ff0: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x181656ff5: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165700b: mov dword ptr [rbp - 0xa4], r8d
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x181657015: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v12658;

    // 0x181657054: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v12752;

    // 0x18165705a: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657067: cmp word ptr [rbp - 0x1d8], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657076: cmp word ptr [rbp - 0x1d4], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657089: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657098: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816570ea: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v12983;

    // 0x181657124: cmp word ptr [rbp - 0x1e8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657136: cmp word ptr [rbp - 0x1dc], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165714b: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657204: mov dword ptr [rbp - 0xac], r13d
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x181657218: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657262: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816572a9: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816572d0: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1816572e2: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v13622;

    // 0x1816572f1: cmp r12w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657302: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657333: mov dword ptr [rbp - 0xb0], r15d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181657370: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x181657383: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657388: mov dword ptr [rbp - 0x2c], eax
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x1816573bf: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816573d2: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816573e7: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657410: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657451: cmp di, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657466: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v14101;

    // 0x181657471: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v14114;

    // 0x18165747d: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t548;
    *(uint8_t*)0x7fff001fee7e = t549;
    *(uint8_t*)0x7fff001fee7d = t550;
    *(uint8_t*)0x7fff001fee7c = t551;
    *(uint8_t*)0x7fff001fee7b = t552;
    *(uint8_t*)0x7fff001fee7a = t553;
    *(uint8_t*)0x7fff001fee79 = t554;
    *(uint64_t*)0x7fff001fee78 = v14127;

    // 0x181657489: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t555;
    *(uint8_t*)0x7fff001feebe = t556;
    *(uint8_t*)0x7fff001feebd = t557;
    *(uint8_t*)0x7fff001feebc = t558;
    *(uint8_t*)0x7fff001feebb = t559;
    *(uint8_t*)0x7fff001feeba = t560;
    *(uint8_t*)0x7fff001feeb9 = t561;
    *(uint64_t*)0x7fff001feeb8 = v14140;

    // 0x181657492: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t562;
    *(uint8_t*)0x7fff001feec6 = t563;
    *(uint8_t*)0x7fff001feec5 = t564;
    *(uint8_t*)0x7fff001feec4 = t565;
    *(uint8_t*)0x7fff001feec3 = t566;
    *(uint8_t*)0x7fff001feec2 = t567;
    *(uint8_t*)0x7fff001feec1 = t568;
    *(uint64_t*)0x7fff001feec0 = v14153;

    // 0x1816574a1: mov qword ptr [r12 + 0x88], rdi
    *(uint64_t*)0x7fff001feec8 = v14166;

    // 0x1816574b0: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t569;
    *(uint8_t*)0x7fff001feefe = t570;
    *(uint8_t*)0x7fff001feefd = t571;
    *(uint8_t*)0x7fff001feefc = t572;
    *(uint8_t*)0x7fff001feefb = t573;
    *(uint8_t*)0x7fff001feefa = t574;
    *(uint8_t*)0x7fff001feef9 = t575;
    *(uint64_t*)0x7fff001feef8 = v14179;

    // 0x1816574bf: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t576;
    *(uint8_t*)0x7fff001fef0e = t577;
    *(uint8_t*)0x7fff001fef0d = t578;
    *(uint8_t*)0x7fff001fef0c = t579;
    *(uint8_t*)0x7fff001fef0b = t580;
    *(uint8_t*)0x7fff001fef0a = t581;
    *(uint8_t*)0x7fff001fef09 = t582;
    *(uint64_t*)0x7fff001fef08 = v14192;

    // 0x1816574ce: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t583;
    *(uint8_t*)0x7fff001fef36 = t584;
    *(uint8_t*)0x7fff001fef35 = t585;
    *(uint8_t*)0x7fff001fef34 = t586;
    *(uint8_t*)0x7fff001fef33 = t587;
    *(uint8_t*)0x7fff001fef32 = t588;
    *(uint8_t*)0x7fff001fef31 = t589;
    *(uint64_t*)0x7fff001fef30 = v14205;

    // 0x1816574dd: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t590;
    *(uint8_t*)0x7fff001fef66 = t591;
    *(uint8_t*)0x7fff001fef65 = t592;
    *(uint8_t*)0x7fff001fef64 = t593;
    *(uint8_t*)0x7fff001fef63 = t594;
    *(uint8_t*)0x7fff001fef62 = t595;
    *(uint8_t*)0x7fff001fef61 = t596;
    *(uint64_t*)0x7fff001fef60 = v14218;

    // 0x1816574e9: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v14231;

    // 0x181657501: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181657512: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816575dd: mov qword ptr [r12 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v14567;

    // 0x1816577d6: mov dword ptr [r12 + 0x1a4], 0x3fe195a9
    *(uint32_t*)0x7fff001fefe4 = 0x3fe195a9;

    // 0x1816577ef: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v15203;

    // 0x1815a47c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t597;
    *(uint8_t*)0x7fff001fee36 = t598;
    *(uint8_t*)0x7fff001fee35 = t599;
    *(uint8_t*)0x7fff001fee34 = t600;
    *(uint8_t*)0x7fff001fee33 = t601;
    *(uint8_t*)0x7fff001fee32 = t602;
    *(uint8_t*)0x7fff001fee31 = t603;
    *(uint64_t*)0x7fff001fee30 = v15352;

    // 0x1815a47d5: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0xa9;
    *(uint8_t*)0x7fff001febfe = 0xad;
    *(uint8_t*)0x7fff001febfd = 0xc2;
    *(uint8_t*)0x7fff001febfc = 0x2e;
    *(uint8_t*)0x7fff001febfb = 0xf6;
    *(uint8_t*)0x7fff001febfa = 0x2d;
    *(uint8_t*)0x7fff001febf9 = 0x75;
    *(uint64_t*)0x7fff001febf8 = v15379;

    // 0x1815a47e1: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t604;
    *(uint8_t*)0x7fff001fecf6 = t605;
    *(uint8_t*)0x7fff001fecf5 = t606;
    *(uint8_t*)0x7fff001fecf4 = t607;
    *(uint8_t*)0x7fff001fecf3 = t608;
    *(uint8_t*)0x7fff001fecf2 = t609;
    *(uint8_t*)0x7fff001fecf1 = t610;
    *(uint64_t*)0x7fff001fecf0 = v15392;

    // 0x1815a47ed: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v15405;

    // 0x1815a47f9: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v15418;

    // 0x1815a4805: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t611;
    *(uint8_t*)0x7fff001fec66 = t612;
    *(uint8_t*)0x7fff001fec65 = t613;
    *(uint8_t*)0x7fff001fec64 = t614;
    *(uint8_t*)0x7fff001fec63 = t615;
    *(uint8_t*)0x7fff001fec62 = t616;
    *(uint8_t*)0x7fff001fec61 = t617;
    *(uint64_t*)0x7fff001fec60 = v15431;

    // 0x1815a482b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x97ccd3fa02ce5f2f;

    // 0x1815a482e: setb byte ptr [rbp - 0x15]
    *(uint8_t*)0x7fff001fee1b = 0x0;

    // 0x1815a483e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x97ccd3fa02ce5f30;

    // 0x1815a4869: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint8_t*)0x7fff001fec03 = 0x7f;
    *(uint8_t*)0x7fff001fec02 = 0xff;
    *(uint8_t*)0x7fff001fec01 = 0xb6;
    *(uint64_t*)0x7fff001fec00 = v15514;

    // 0x1815a487c: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = t618;
    *(uint8_t*)0x7fff001febe6 = t619;
    *(uint8_t*)0x7fff001febe5 = t620;
    *(uint8_t*)0x7fff001febe4 = t621;
    *(uint8_t*)0x7fff001febe3 = t622;
    *(uint8_t*)0x7fff001febe2 = t623;
    *(uint8_t*)0x7fff001febe1 = t624;
    *(uint64_t*)0x7fff001febe0 = v15539;

    // 0x1815a4894: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t625;
    *(uint8_t*)0x7fff001fec5e = t626;
    *(uint8_t*)0x7fff001fec5d = t627;
    *(uint8_t*)0x7fff001fec5c = t628;
    *(uint8_t*)0x7fff001fec5b = t629;
    *(uint8_t*)0x7fff001fec5a = t630;
    *(uint8_t*)0x7fff001fec59 = t631;
    *(uint64_t*)0x7fff001fec58 = v15554;

    // 0x1815a48a3: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v15567;

    // 0x1815a48b2: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t632;
    *(uint8_t*)0x7fff001febd6 = t633;
    *(uint8_t*)0x7fff001febd5 = t634;
    *(uint8_t*)0x7fff001febd4 = t635;
    *(uint8_t*)0x7fff001febd3 = t636;
    *(uint8_t*)0x7fff001febd2 = t637;
    *(uint8_t*)0x7fff001febd1 = t638;
    *(uint64_t*)0x7fff001febd0 = v15580;

    // 0x1815a48c1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t639;
    *(uint8_t*)0x7fff001fed36 = t640;
    *(uint8_t*)0x7fff001fed35 = t641;
    *(uint8_t*)0x7fff001fed34 = t642;
    *(uint8_t*)0x7fff001fed33 = t643;
    *(uint8_t*)0x7fff001fed32 = t644;
    *(uint8_t*)0x7fff001fed31 = t645;
    *(uint64_t*)0x7fff001fed30 = v15593;

    // 0x1815a48d8: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = t646;
    *(uint8_t*)0x7fff001febce = t647;
    *(uint8_t*)0x7fff001febcd = t648;
    *(uint8_t*)0x7fff001febcc = t649;
    *(uint8_t*)0x7fff001febcb = t650;
    *(uint8_t*)0x7fff001febca = t651;
    *(uint8_t*)0x7fff001febc9 = t652;
    *(uint64_t*)0x7fff001febc8 = v15608;

    // 0x1815a48e7: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t653;
    *(uint8_t*)0x7fff001febc6 = t654;
    *(uint8_t*)0x7fff001febc5 = t655;
    *(uint8_t*)0x7fff001febc4 = t656;
    *(uint8_t*)0x7fff001febc3 = t657;
    *(uint8_t*)0x7fff001febc2 = t658;
    *(uint8_t*)0x7fff001febc1 = t659;
    *(uint64_t*)0x7fff001febc0 = v15621;

    // 0x1815a48fe: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t660;
    *(uint8_t*)0x7fff001febbe = t661;
    *(uint8_t*)0x7fff001febbd = t662;
    *(uint8_t*)0x7fff001febbc = t663;
    *(uint8_t*)0x7fff001febbb = t664;
    *(uint8_t*)0x7fff001febba = t665;
    *(uint8_t*)0x7fff001febb9 = t666;
    *(uint64_t*)0x7fff001febb8 = v15636;

    // 0x1815a490d: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v15649;

    // 0x1815a491c: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v15662;

    // 0x1815a492b: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v15675;

    // 0x1815a493a: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x4a;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0xd9;
    *(uint64_t*)0x7fff001febb0 = v15688;

    // 0x1815a49b8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15793;

    // 0x1815a49f0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15849;

    // 0x1815a4a28: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15905;

    // 0x1815a4a60: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15961;

    // 0x1815a4a74: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v15606;

    // 0x1815a4a7e: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v15996;

    // 0x1815a4aac: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v16055;

    // 0x1815a4ad4: mov qword ptr [rax + rdi], rcx
    *(uint64_t*)0x7fff001fec10 = v16079;

    // 0x1815a4aeb: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v16116;

    // 0x1815a4b00: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v15634;

    // 0x1815a4b0d: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4b16: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v16138;

    // 0x1815a4b34: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15488;

    // 0x1815a4b3b: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v15444;

    // 0x1815a4b57: cmp rcx, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4b78: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v16339;

    // 0x1815a4b8e: mov qword ptr [rbp - 0x178], r10
    *(uint64_t*)0x7fff001fecb8 = v15703;

    // 0x1815a4b99: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1815a4b9e: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15748;

    // 0x1815a4bad: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v16408;

    // 0x1815a4bbd: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v16430;

    // 0x1815a4bc7: mov dword ptr [rbp - 0x168], edx
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1815a4bd2: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1815a4c1a: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4c26: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4c43: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4c4a: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4c7f: cmp rax, r13
    *(bytes<0>*)<sym> = v16715;

    // 0x1815a4c95: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v16749;

    // 0x1815a4ce8: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v16825;

    // 0x1815a4cff: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v16865;

    // 0x1815a4d10: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16887;

    // 0x1815a4d2a: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v16925;

    // 0x1815a4d4f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v16972;

    // 0x1815a4d86: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4d92: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4dae: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4db5: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4de3: cmp rax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4e04: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16354;

    // 0x1815a4e13: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xee;
    *(uint64_t*)0x7fff001fec08 = v14099;

    // 0x1815a4e3f: mov dword ptr [rbp - 0x204], r13d
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x1815a4e82: mov dword ptr [rbp - 0x1fc], ebx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1815a4e8f: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v17401;

    // 0x1815a4e9b: mov dword ptr [rbp - 0x200], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1815a4ea6: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1815a4eae: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4eb5: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4ed0: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4ef0: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a4f0b: mov dword ptr [r10 + r9], eax
    *(uint32_t*)0x7fff001fec10 = 0xe8b07da6;

    // 0x1815a4f20: cmp r12, rax
    *(bytes<0>*)<sym> = 0x32ec797162af4b4e;

    // 0x1815a4f48: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v17634;

    // 0x1815a4f6a: mov byte ptr [rcx + rsi], r9b
    *(uint8_t*)0x7fff001ff172 = 0x0;

    // 0x1815a4fec: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5004: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v17821;

    // 0x1815a5012: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v17849;

    // 0x1815a5062: mov qword ptr [rbp - 0x1b8], rdi
    *(uint64_t*)0x7fff001fec78 = v17940;

    // 0x1815a508a: mov qword ptr [rbp - 0x248], r8
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v17783;

    // 0x1815a509a: mov dword ptr [rbp - 0x1f8], esi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x1815a50a9: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a50af: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a50c7: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1815a50e5: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5103: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v18175;

    // 0x1815a5111: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v18203;

    // 0x1815a5175: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v17617;

    // 0x1815a5183: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v18326;

    // 0x1815a518e: mov qword ptr [rbp - 0x190], r9
    *(uint64_t*)0x7fff001feca0 = v18345;

    // 0x1815a519c: cmp rax, qword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = v18362;

    // 0x1815a51b0: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v18394;

    // 0x1815a51e0: mov dword ptr [rbp - 0xf0], esi
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1815a5207: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v18517;

    // 0x1815a521b: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v18553;

    // 0x1815a5248: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v18640;

    // 0x1815a526d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v18707;

    // 0x1815a5287: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v18754;

    // 0x1815a52b5: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v18805;

    // 0x1815a52c8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v18834;

    // 0x1815a52d3: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v18853;

    // 0x1815a5316: mov dword ptr [rbp - 0x1ec], ecx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x1815a534e: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v18896;

    // 0x1815a535d: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18871;

    // 0x1815a5369: mov byte ptr [rbp - 0x12], cl
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x1815a5378: mov byte ptr [rbp - 0x13], bl
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x1815a5389: mov byte ptr [rbp - 0x11], dl
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x1815a538c: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v18921;

    // 0x1815a53c3: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v19355;

    // 0x1815a53d5: mov byte ptr [rbp - 0x14], sil
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x1815a5408: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xeb;
    *(uint64_t*)0x7fff001fecb8 = v19471;

    // 0x1815a541c: mov dword ptr [rbp - 0x1f4], ecx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x1815a542a: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x1815a5439: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19524;

    // 0x1815a544f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19556;

    // 0x1815a545f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v19588;

    // 0x1815a5463: and dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1815a546f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v19620;

    // 0x1815a5473: and dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1815a5482: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19652;

    // 0x1815a5489: and dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1815a548f: and dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1815a549b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v19696;

    // 0x1815a54a8: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1815a54e3: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815a5513: cmp byte ptr [rbp - 0x48], r9b
    *(bytes<0>*)<sym> = v18893;

    // 0x1815a551b: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5523: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5528: cmp byte ptr [rbp - 0x30], r12b
    *(bytes<0>*)<sym> = v19145;

    // 0x1815a5530: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a553a: cmp byte ptr [rbp - 0x10], r13b
    *(bytes<0>*)<sym> = v18868;

    // 0x1815a5542: cmp byte ptr [rbp - 1], r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5549: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a554f: cmp r12b, byte ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5556: cmp r13b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a555b: cmp r11b, byte ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5562: cmp r8b, byte ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a556f: cmp bl, byte ptr [rbp - 0x240]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a557e: cmp dl, 7
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1815a5585: cmp bl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a558a: cmp r10b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5590: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815a55b9: test cl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815a55c2: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815a55cf: test al, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1815a55d6: cmp dil, r9b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1815a5600: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1;
    *(uint8_t*)0x7fff001fed41 = 0xc1;
    *(uint64_t*)0x7fff001fed40 = v20260;

    // 0x1815a5619: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v20290;

    // 0x1815a562b: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x3;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint32_t*)0x7fff001fede8 = 0x3ff03;

    // 0x1815a5636: mov dword ptr [rbp - 0xc8], edi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1;
    *(uint8_t*)0x7fff001fed69 = 0xc1;
    *(uint32_t*)0x7fff001fed68 = 0x1c144;

    // 0x1815a565d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v20400;

    // 0x1815a5678: cmp dword ptr [rbp - 0x1f4], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5682: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1815a568f: cmp dword ptr [rbp - 0xc4], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a56a6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v20507;

    // 0x1815a56b4: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v20528;

    // 0x1815a56cc: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a56e5: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a56ec: mov dword ptr [rbp - 0x38], r8d
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1815a56f6: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a572d: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5734: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1815a573e: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a574e: mov dword ptr [rbp - 0xc4], r9d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1815a578a: cmp dword ptr [rbp - 0x204], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a579e: cmp dword ptr [rbp - 0x58], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a57c8: mov dword ptr [rbp - 0x148], ebx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1815a57db: mov dword ptr [rbp - 0xd0], r14d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1815a5811: cmp r13d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5822: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a582b: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1815a5883: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a588c: cmp r10d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a58f0: cmp r15d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5955: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5978: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x1c144;

    // 0x1815a59ea: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a59f1: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xb828;

    // 0x1815a5a0b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xffff0000;

    // 0x1815a5a11: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xb828;

    // 0x1815a5a62: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x142ec;

    // 0x1815a5ac4: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xfffd20c2;

    // 0x1815a5acb: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xffff9e61;

    // 0x1815a5b12: cmp edi, esi
    *(bytes<0>*)<sym> = 0x30e98;

    // 0x1815a5b1c: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5b31: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x7e;
    *(uint8_t*)0x7fff001fed12 = 0xe4;
    *(uint8_t*)0x7fff001fed11 = 0xb2;
    *(uint64_t*)0x7fff001fed10 = v22343;

    // 0x1815a5b5b: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0xb2;
    *(uint32_t*)0x7fff001fed38 = 0xb2ff;

    // 0x1815a5b63: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x12;
    *(uint64_t*)0x7fff001fed78 = v22421;

    // 0x1815a5b77: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x7e;
    *(uint8_t*)0x7fff001fed1a = 0xe8;
    *(uint8_t*)0x7fff001fed19 = 0x12;
    *(uint64_t*)0x7fff001fed18 = v22358;

    // 0x1815a5b87: cmp dl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815a5b93: cmp dl, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1815a5baa: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5bb0: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a5c38: mov dword ptr [rbp - 0x20], r15d
    *(uint32_t*)0x7fff001fee10 = 0xfdd023c;

    // 0x1815a5c6e: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1815a5c80: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x900786ea00426df1;

    // 0x1815a5c88: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1815a5cd1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xba5cfd9778923c1b;

    // 0x1815a5cda: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1815a5d1f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1d36d34bb1472dd2;

    // 0x1815a5d2a: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1815a5d3f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v23036;

    // 0x1815a5d53: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x8601b636b495a518;

    // 0x1815a5d5a: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1815a5d6a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x8601b636b495a517;

    // 0x1815a5d93: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v23149;

    // 0x1815a5dcb: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v23235;

    // 0x1815a5eb8: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x6;
    *(uint64_t*)0x7fff001fece0 = v23496;

    // 0x1815a5ec3: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x6;
    *(uint64_t*)0x7fff001fecd8 = v23511;

    // 0x1815a5ecd: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x86;
    *(uint8_t*)0x7fff001fecfe = 0x58;
    *(uint8_t*)0x7fff001fecfd = 0x91;
    *(uint8_t*)0x7fff001fecfc = 0x36;
    *(uint8_t*)0x7fff001fecfb = 0xaa;
    *(uint8_t*)0x7fff001fecfa = 0xf6;
    *(uint8_t*)0x7fff001fecf9 = 0xc3;
    *(uint64_t*)0x7fff001fecf8 = v23526;

    // 0x1815a5ef2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x77bece04e545a91f;

    // 0x1815a5ef9: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v23585;

    // 0x1815a5f06: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1815a5f49: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6db8d33342849e31;

    // 0x1815a5f50: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v23695;

    // 0x1815a5f5c: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1815a5fa7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x663acdee9e37a4c6;

    // 0x1815a5fae: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v23814;

    // 0x1815a5fbb: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1815a5ff7: mov ecx, esi
    *(bytes<0>*)<sym> = t667;

    // 0x1815a6025: mov ecx, esi
    *(bytes<0>*)<sym> = t668;

    // 0x1815a6038: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23972;

    // 0x1815a604c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v23998;

    // 0x1815a6076: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t669;
    *(uint8_t*)0x7fff001fed26 = t670;
    *(uint8_t*)0x7fff001fed25 = t671;
    *(uint8_t*)0x7fff001fed24 = t672;
    *(uint8_t*)0x7fff001fed23 = t673;
    *(uint8_t*)0x7fff001fed22 = t674;
    *(uint8_t*)0x7fff001fed21 = t675;
    *(uint64_t*)0x7fff001fed20 = v24046;

    // 0x1815a6080: mov edi, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x1815a6082: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t676;

    // 0x1815a60a8: mov ecx, esi
    *(bytes<0>*)<sym> = t677;

    // 0x1815a60c8: and ebx, eax
    *(bytes<0>*)<sym> = t678;

    // 0x1815a60dc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t679;
    *(uint8_t*)0x7fff001fed2e = t680;
    *(uint8_t*)0x7fff001fed2d = t681;
    *(uint8_t*)0x7fff001fed2c = t682;
    *(uint8_t*)0x7fff001fed2b = t683;
    *(uint8_t*)0x7fff001fed2a = t684;
    *(uint8_t*)0x7fff001fed29 = t685;
    *(uint64_t*)0x7fff001fed28 = v24164;

    // 0x1815a60e6: mov r10d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x1815a60e9: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = t686;

    // 0x1815a6118: mov dword ptr [rcx + r12], edi
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint32_t*)0x7fff001ff173 = 0x0;

    // 0x1815a6135: mov ecx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x1815a6153: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t688;
    *(uint8_t*)0x7fff001fec7e = t689;
    *(uint8_t*)0x7fff001fec7d = t690;
    *(uint8_t*)0x7fff001fec7c = t691;
    *(uint8_t*)0x7fff001fec7b = t692;
    *(uint8_t*)0x7fff001fec7a = t693;
    *(uint8_t*)0x7fff001fec79 = t694;
    *(uint64_t*)0x7fff001fec78 = v24283;

    // 0x1815a615d: mov edi, eax
    *(bytes<0>*)<sym> = t695;

    // 0x1815a615f: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = t695;

    // 0x1815a618f: mov qword ptr [rdx + r14], rcx
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v24339;

    // 0x1815a619a: mov ecx, esi
    *(bytes<0>*)<sym> = t696;

    // 0x1815a61a2: and r13d, edi
    *(bytes<0>*)<sym> = t697;

    // 0x1815a61a5: and r13d, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x1815a61a8: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t699;
    *(uint8_t*)0x7fff001fedde = t700;
    *(uint8_t*)0x7fff001feddd = t701;
    *(uint8_t*)0x7fff001feddc = t702;
    *(uint8_t*)0x7fff001feddb = t703;
    *(uint8_t*)0x7fff001fedda = t704;
    *(uint8_t*)0x7fff001fedd9 = t705;
    *(uint64_t*)0x7fff001fedd8 = v24384;

    // 0x1815a61b9: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t706;
    *(uint8_t*)0x7fff001fed66 = t707;
    *(uint8_t*)0x7fff001fed65 = t708;
    *(uint8_t*)0x7fff001fed64 = t709;
    *(uint8_t*)0x7fff001fed63 = t710;
    *(uint8_t*)0x7fff001fed62 = t711;
    *(uint8_t*)0x7fff001fed61 = t712;
    *(uint64_t*)0x7fff001fed60 = v24413;

    // 0x1815a61e5: mov ecx, r10d
    *(bytes<0>*)<sym> = t713;

    // 0x1815a6211: mov ecx, r10d
    *(bytes<0>*)<sym> = t713;

    // 0x1815a6251: mov ecx, r10d
    *(bytes<0>*)<sym> = t713;

    // 0x1815a62a5: mov ecx, r10d
    *(bytes<0>*)<sym> = t713;

    // 0x1815a62f8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v24777;

    // 0x1815a6300: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t714;
    *(uint8_t*)0x7fff001feca6 = t715;
    *(uint8_t*)0x7fff001feca5 = t716;
    *(uint8_t*)0x7fff001feca4 = t717;
    *(uint8_t*)0x7fff001feca3 = t718;
    *(uint8_t*)0x7fff001feca2 = t719;
    *(uint8_t*)0x7fff001feca1 = t720;
    *(uint64_t*)0x7fff001feca0 = v24795;

    // 0x1815a630d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v24812;

    // 0x1815a6326: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v24842;

    // 0x1815a6374: mov ecx, edx
    *(bytes<0>*)<sym> = t721;

    // 0x1815a63a3: mov ecx, esi
    *(bytes<0>*)<sym> = t722;

    // 0x1815a63bf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v25019;

    // 0x1815a63c7: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t723;
    *(uint8_t*)0x7fff001fecb6 = t724;
    *(uint8_t*)0x7fff001fecb5 = t725;
    *(uint8_t*)0x7fff001fecb4 = t726;
    *(uint8_t*)0x7fff001fecb3 = t727;
    *(uint8_t*)0x7fff001fecb2 = t728;
    *(uint8_t*)0x7fff001fecb1 = t729;
    *(uint64_t*)0x7fff001fecb0 = v25032;

    // 0x1815a63dd: cmp r8, rcx
    *(bytes<0>*)<sym> = t730;

    // 0x1815a63e3: mov r13d, eax
    *(bytes<0>*)<sym> = t731;

    // 0x1815a641c: mov ecx, edx
    *(bytes<0>*)<sym> = t732;

    // 0x1815a6437: cmp r14, rcx
    *(bytes<0>*)<sym> = t733;

    // 0x1815a643d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v25166;

    // 0x1815a6479: mov ecx, edx
    *(bytes<0>*)<sym> = t734;

    // 0x1815a648c: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint128_t*)0x7fff001fec10 = 0x0;

    // 0x1815a649d: and r15d, r10d
    *(bytes<0>*)<sym> = t735;

    // 0x1815a64b0: cmp r8, rcx
    *(bytes<0>*)<sym> = t736;

    // 0x1815a64c5: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v25323;

    // 0x1815a64df: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v25342;

    // 0x1815a64f4: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v25359;

    // 0x1815a6506: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t737;
    *(uint8_t*)0x7fff001fec9e = t738;
    *(uint8_t*)0x7fff001fec9d = t739;
    *(uint8_t*)0x7fff001fec9c = t740;
    *(uint8_t*)0x7fff001fec9b = t741;
    *(uint8_t*)0x7fff001fec9a = t742;
    *(uint8_t*)0x7fff001fec99 = t743;
    *(uint64_t*)0x7fff001fec98 = v25384;

    // 0x1815a652d: mov ebx, esi
    *(bytes<0>*)<sym> = t744;

    // 0x1815a652f: and ebx, r14d
    *(bytes<0>*)<sym> = t745;

    // 0x1815a6539: mov ecx, r13d
    *(bytes<0>*)<sym> = t746;

    // 0x1815a653f: and ebx, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x1815a6542: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t748;
    *(uint8_t*)0x7fff001fedf6 = t749;
    *(uint8_t*)0x7fff001fedf5 = t750;
    *(uint8_t*)0x7fff001fedf4 = t751;
    *(uint8_t*)0x7fff001fedf3 = t752;
    *(uint8_t*)0x7fff001fedf2 = t753;
    *(uint8_t*)0x7fff001fedf1 = t754;
    *(uint64_t*)0x7fff001fedf0 = v25462;

    // 0x1815a6550: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t755;
    *(uint8_t*)0x7fff001fec86 = t756;
    *(uint8_t*)0x7fff001fec85 = t757;
    *(uint8_t*)0x7fff001fec84 = t758;
    *(uint8_t*)0x7fff001fec83 = t759;
    *(uint8_t*)0x7fff001fec82 = t760;
    *(uint8_t*)0x7fff001fec81 = t761;
    *(uint64_t*)0x7fff001fec80 = v25491;

    // 0x1815a65ac: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t762;
    *(uint8_t*)0x7fff001fedbe = t763;
    *(uint8_t*)0x7fff001fedbd = t764;
    *(uint8_t*)0x7fff001fedbc = t765;
    *(uint8_t*)0x7fff001fedbb = t766;
    *(uint8_t*)0x7fff001fedba = t767;
    *(uint8_t*)0x7fff001fedb9 = t768;
    *(uint64_t*)0x7fff001fedb8 = v25605;

    // 0x1815a65b3: and ecx, r11d
    *(bytes<0>*)<sym> = t769;

    // 0x1815a65b6: and r14d, r10d
    *(bytes<0>*)<sym> = t770;

    // 0x1815a65b9: and ecx, r14d
    *(bytes<0>*)<sym> = t771;

    // 0x1815a65c7: or ecx, r10d
    *(bytes<0>*)<sym> = t772;

    // 0x1815a65ca: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t773;
    *(uint8_t*)0x7fff001fee16 = t774;
    *(uint8_t*)0x7fff001fee15 = t775;
    *(uint8_t*)0x7fff001fee14 = t776;
    *(uint8_t*)0x7fff001fee13 = t777;
    *(uint8_t*)0x7fff001fee12 = t778;
    *(uint8_t*)0x7fff001fee11 = t779;
    *(uint64_t*)0x7fff001fee10 = v25667;

    // 0x1815a65d9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t780;
    *(uint8_t*)0x7fff001fedde = t781;
    *(uint8_t*)0x7fff001feddd = t782;
    *(uint8_t*)0x7fff001feddc = t783;
    *(uint8_t*)0x7fff001feddb = t784;
    *(uint8_t*)0x7fff001fedda = t785;
    *(uint8_t*)0x7fff001fedd9 = t786;
    *(uint64_t*)0x7fff001fedd8 = v25687;

    // 0x1815a65f1: or r9d, ecx
    *(bytes<0>*)<sym> = t787;

    // 0x1815a667f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t788;
    *(uint8_t*)0x7fff001fedce = t789;
    *(uint8_t*)0x7fff001fedcd = t790;
    *(uint8_t*)0x7fff001fedcc = t791;
    *(uint8_t*)0x7fff001fedcb = t792;
    *(uint8_t*)0x7fff001fedca = t793;
    *(uint8_t*)0x7fff001fedc9 = t794;
    *(uint64_t*)0x7fff001fedc8 = v25853;

    // 0x1815a6692: mov eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t676;

    // 0x1815a6698: mov edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t695;

    // 0x1815a66b6: movzx eax, dl
    *(bytes<0>*)<sym> = t795;
    *(bytes<0>*)<sym> = t796;

    // 0x1815a66b9: and eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t797;

    // 0x1815a66cb: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v25962;

    // 0x1815a672c: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v26054;

    // 0x1815a6739: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v26078;

    // 0x1815a675c: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t798;
    *(uint8_t*)0x7fff001fec66 = t799;
    *(uint8_t*)0x7fff001fec65 = t800;
    *(uint8_t*)0x7fff001fec64 = t801;
    *(uint8_t*)0x7fff001fec63 = t802;
    *(uint8_t*)0x7fff001fec62 = t803;
    *(uint8_t*)0x7fff001fec61 = t804;
    *(uint64_t*)0x7fff001fec60 = v26109;

    // 0x1815a680c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t805;
    *(uint8_t*)0x7fff001fedd6 = t806;
    *(uint8_t*)0x7fff001fedd5 = t807;
    *(uint8_t*)0x7fff001fedd4 = t808;
    *(uint8_t*)0x7fff001fedd3 = t809;
    *(uint8_t*)0x7fff001fedd2 = t810;
    *(uint8_t*)0x7fff001fedd1 = t811;
    *(uint64_t*)0x7fff001fedd0 = v26296;

    // 0x1815a6862: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t812;
    *(uint8_t*)0x7fff001fecf6 = t813;
    *(uint8_t*)0x7fff001fecf5 = t814;
    *(uint8_t*)0x7fff001fecf4 = t815;
    *(uint8_t*)0x7fff001fecf3 = t816;
    *(uint8_t*)0x7fff001fecf2 = t817;
    *(uint8_t*)0x7fff001fecf1 = t818;
    *(uint64_t*)0x7fff001fecf0 = v26378;

    // 0x1815a68ca: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t819;
    *(uint8_t*)0x7fff001fed36 = t820;
    *(uint8_t*)0x7fff001fed35 = t821;
    *(uint8_t*)0x7fff001fed34 = t822;
    *(uint8_t*)0x7fff001fed33 = t823;
    *(uint8_t*)0x7fff001fed32 = t824;
    *(uint8_t*)0x7fff001fed31 = t825;
    *(uint64_t*)0x7fff001fed30 = v26479;

    // 0x1815a6974: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v26637;

    // 0x1815a69bc: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0xff;
    *(uint8_t*)0x7fff001fec4e = 0xff;
    *(uint8_t*)0x7fff001fec4d = 0xff;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0xb5;
    *(uint8_t*)0x7fff001fec4a = 0xff;
    *(uint8_t*)0x7fff001fec49 = 0x26;
    *(uint64_t*)0x7fff001fec48 = v26695;

    // 0x1815a69e2: or edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t826;

    // 0x1815a6a04: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t827;
    *(uint8_t*)0x7fff001fee46 = t828;
    *(uint8_t*)0x7fff001fee45 = t829;
    *(uint8_t*)0x7fff001fee44 = t830;
    *(uint8_t*)0x7fff001fee43 = t831;
    *(uint8_t*)0x7fff001fee42 = t832;
    *(uint8_t*)0x7fff001fee41 = t833;
    *(uint64_t*)0x7fff001fee40 = v26765;

    // 0x1815a6a07: mov qword ptr [rax + 8], r14
    *(uint8_t*)0x7fff001fee4f = t834;
    *(uint8_t*)0x7fff001fee4e = t835;
    *(uint8_t*)0x7fff001fee4d = t836;
    *(uint8_t*)0x7fff001fee4c = t837;
    *(uint8_t*)0x7fff001fee4b = t838;
    *(uint8_t*)0x7fff001fee4a = t839;
    *(uint8_t*)0x7fff001fee49 = t840;
    *(uint64_t*)0x7fff001fee48 = v25875;

    // 0x1815a6a12: mov qword ptr [rax + 0x20], r14
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v26789;

    // 0x1815a6a1d: mov qword ptr [rax + 0x18], r14
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v26802;

    // 0x1815a6a28: mov qword ptr [rax + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t841;
    *(uint8_t*)0x7fff001fee7e = t842;
    *(uint8_t*)0x7fff001fee7d = t843;
    *(uint8_t*)0x7fff001fee7c = t844;
    *(uint8_t*)0x7fff001fee7b = t845;
    *(uint8_t*)0x7fff001fee7a = t846;
    *(uint8_t*)0x7fff001fee79 = t847;
    *(uint64_t*)0x7fff001fee78 = v26815;

    // 0x1815a6a2c: mov qword ptr [rax + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t848;
    *(uint8_t*)0x7fff001feebe = t849;
    *(uint8_t*)0x7fff001feebd = t850;
    *(uint8_t*)0x7fff001feebc = t851;
    *(uint8_t*)0x7fff001feebb = t852;
    *(uint8_t*)0x7fff001feeba = t853;
    *(uint8_t*)0x7fff001feeb9 = t854;
    *(uint64_t*)0x7fff001feeb8 = v26246;

    // 0x1815a6a34: mov qword ptr [rax + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t855;
    *(uint8_t*)0x7fff001feec6 = t856;
    *(uint8_t*)0x7fff001feec5 = t857;
    *(uint8_t*)0x7fff001feec4 = t858;
    *(uint8_t*)0x7fff001feec3 = t859;
    *(uint8_t*)0x7fff001feec2 = t860;
    *(uint8_t*)0x7fff001feec1 = t861;
    *(uint64_t*)0x7fff001feec0 = v26839;

    // 0x1815a6a3b: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v26329;

    // 0x1815a6a49: mov qword ptr [rax + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t862;
    *(uint8_t*)0x7fff001feee6 = t863;
    *(uint8_t*)0x7fff001feee5 = t864;
    *(uint8_t*)0x7fff001feee4 = t865;
    *(uint8_t*)0x7fff001feee3 = t866;
    *(uint8_t*)0x7fff001feee2 = t867;
    *(uint8_t*)0x7fff001feee1 = t868;
    *(uint64_t*)0x7fff001feee0 = v26863;

    // 0x1815a6a57: mov qword ptr [rax + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t869;
    *(uint8_t*)0x7fff001feefe = t870;
    *(uint8_t*)0x7fff001feefd = t871;
    *(uint8_t*)0x7fff001feefc = t872;
    *(uint8_t*)0x7fff001feefb = t873;
    *(uint8_t*)0x7fff001feefa = t874;
    *(uint8_t*)0x7fff001feef9 = t875;
    *(uint64_t*)0x7fff001feef8 = v26876;

    // 0x1815a6a5e: mov qword ptr [rax + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t876;
    *(uint8_t*)0x7fff001fef0e = t877;
    *(uint8_t*)0x7fff001fef0d = t878;
    *(uint8_t*)0x7fff001fef0c = t879;
    *(uint8_t*)0x7fff001fef0b = t880;
    *(uint8_t*)0x7fff001fef0a = t881;
    *(uint8_t*)0x7fff001fef09 = t882;
    *(uint64_t*)0x7fff001fef08 = v26510;

    // 0x1815a6a65: mov qword ptr [rax + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t883;
    *(uint8_t*)0x7fff001fef66 = t884;
    *(uint8_t*)0x7fff001fef65 = t885;
    *(uint8_t*)0x7fff001fef64 = t886;
    *(uint8_t*)0x7fff001fef63 = t887;
    *(uint8_t*)0x7fff001fef62 = t888;
    *(uint8_t*)0x7fff001fef61 = t889;
    *(uint64_t*)0x7fff001fef60 = v26534;

    // 0x1815a6a73: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v26911;

    // 0x1815a6a85: movzx eax, al
    *(bytes<0>*)<sym> = t890;
    *(bytes<0>*)<sym> = t891;

    // 0x1815a6aa6: mov qword ptr [r9 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t892;
    *(uint8_t*)0x7fff001fefbe = t893;
    *(uint8_t*)0x7fff001fefbd = t894;
    *(uint8_t*)0x7fff001fefbc = t895;
    *(uint8_t*)0x7fff001fefbb = t896;
    *(uint8_t*)0x7fff001fefba = t897;
    *(uint8_t*)0x7fff001fefb9 = t898;
    *(uint64_t*)0x7fff001fefb8 = v26672;

    // 0x1815a6aad: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t899;
    *(uint8_t*)0x7fff001fefce = t900;
    *(uint8_t*)0x7fff001fefcd = t901;
    *(uint8_t*)0x7fff001fefcc = t902;
    *(uint8_t*)0x7fff001fefcb = t903;
    *(uint8_t*)0x7fff001fefca = t904;
    *(uint8_t*)0x7fff001fefc9 = t905;
    *(uint64_t*)0x7fff001fefc8 = v26985;

    // 0x1815a6ab4: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t906;
    *(uint8_t*)0x7fff001fefc6 = t907;
    *(uint8_t*)0x7fff001fefc5 = t908;
    *(uint8_t*)0x7fff001fefc4 = t909;
    *(uint8_t*)0x7fff001fefc3 = t910;
    *(uint8_t*)0x7fff001fefc2 = t911;
    *(uint8_t*)0x7fff001fefc1 = t912;
    *(uint64_t*)0x7fff001fefc0 = v26977;

    // 0x1815a6acf: cmp ecx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0xffff5f3e;

    // 0x1815a6b0b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815a6b12: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1815a6be2: mov qword ptr [rbx + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = t913;
    *(uint8_t*)0x7fff001fefd6 = t914;
    *(uint8_t*)0x7fff001fefd5 = t915;
    *(uint8_t*)0x7fff001fefd4 = t916;
    *(uint8_t*)0x7fff001fefd3 = t917;
    *(uint8_t*)0x7fff001fefd2 = t918;
    *(uint8_t*)0x7fff001fefd1 = t919;
    *(uint64_t*)0x7fff001fefd0 = v27321;

    // 0x1815a6c15: mov eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t686;

    // 0x1815a6c1b: and eax, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t920;

    // 0x1815a6c21: mov r14d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t676;

    // 0x1815a6c25: and r14d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t921;

    // 0x1815a6c2c: and r14d, eax
    *(bytes<0>*)<sym> = t922;

    // 0x1815a6cae: mov ebx, r9d
    *(bytes<0>*)<sym> = t923;

    // 0x1815a6cb1: sub ebx, r11d
    *(bytes<0>*)<sym> = t924;

    // 0x1815a6cb4: imul ebx, r14d
    *(bytes<0>*)<sym> = t925;

    // 0x1815a6cc0: sub r9d, edx
    *(bytes<0>*)<sym> = t926;

    // 0x1815a6cc3: imul r9d, r14d
    *(bytes<0>*)<sym> = t927;

    // 0x1815a6cc7: or r14d, esi
    *(bytes<0>*)<sym> = t928;

    // 0x1815a6cd1: sub r13d, r10d
    *(bytes<0>*)<sym> = t929;

    // 0x1815a6cd4: imul r13d, r14d
    *(bytes<0>*)<sym> = t930;

    // 0x1815a6d00: mov r15d, eax
    *(bytes<0>*)<sym> = t931;

    // 0x1815a6d03: sub r15d, r10d
    *(bytes<0>*)<sym> = t932;

    // 0x1815a6d06: add r10d, r13d
    *(bytes<0>*)<sym> = t933;

    // 0x1815a6d09: sub r14d, r13d
    *(bytes<0>*)<sym> = t934;

    // 0x1815a6d0c: sub r15d, r13d
    *(bytes<0>*)<sym> = t935;

    // 0x1815a6d1d: imul r15d, r14d
    *(bytes<0>*)<sym> = t936;

    // 0x1815a6d21: add r15d, r10d
    *(bytes<0>*)<sym> = t937;

    // 0x1815a6d2b: mov dword ptr [r10 + 0x198], r15d
    *(uint8_t*)0x7fff001fefdb = t938;
    *(uint8_t*)0x7fff001fefda = t939;
    *(uint8_t*)0x7fff001fefd9 = t940;
    *(uint32_t*)0x7fff001fefd8 = v27737;

    // 0x1815a6d39: sub ecx, ebx
    *(bytes<0>*)<sym> = t941;

    // 0x1815a6d42: sub eax, r11d
    *(bytes<0>*)<sym> = t942;

    // 0x1815a6d45: sub eax, ebx
    *(bytes<0>*)<sym> = t943;

    // 0x1815a6d47: add ebx, r11d
    *(bytes<0>*)<sym> = t944;

    // 0x1815a6d4e: imul eax, r14d
    *(bytes<0>*)<sym> = t945;

    // 0x1815a6d52: add ebx, eax
    *(bytes<0>*)<sym> = t946;

    // 0x1815a6d54: mov dword ptr [r10 + 0x19c], ebx
    *(uint8_t*)0x7fff001fefdf = t947;
    *(uint8_t*)0x7fff001fefde = t948;
    *(uint8_t*)0x7fff001fefdd = t949;
    *(uint8_t*)0x7fff001fefdc = t950;
    *(uint32_t*)0x7fff001fefdc = v27838;

    // 0x1815a6d5b: add r9d, edx
    *(bytes<0>*)<sym> = t951;

    // 0x1815a6d5e: mov dword ptr [r10 + 0x1a0], r9d
    *(uint8_t*)0x7fff001fefe3 = t952;
    *(uint8_t*)0x7fff001fefe2 = t953;
    *(uint8_t*)0x7fff001fefe1 = t954;
    *(uint32_t*)0x7fff001fefe0 = v27854;

    // 0x1803c8dd0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c8dd5;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t955;

    // 0x1803c8ddd: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x1803c8de2;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t956;
    *(uint8_t*)0x7fff001feff6 = t957;
    *(uint8_t*)0x7fff001feff5 = t958;
    *(uint8_t*)0x7fff001feff4 = t959;
    *(uint8_t*)0x7fff001feff3 = t960;
    *(uint8_t*)0x7fff001feff2 = t961;
    *(uint8_t*)0x7fff001feff1 = t962;
    *(uint64_t*)0x7fff001feff0 = v28058;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t963;
    *(uint8_t*)0x7fff001fefee = t964;
    *(uint8_t*)0x7fff001fefed = t965;
    *(uint8_t*)0x7fff001fefec = t966;
    *(uint8_t*)0x7fff001fefeb = t967;
    *(uint8_t*)0x7fff001fefea = t968;
    *(uint8_t*)0x7fff001fefe9 = t969;
    *(uint64_t*)0x7fff001fefe8 = v28062;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v28072;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t970;
    *(uint8_t*)0x7fff001fefde = t971;
    *(uint8_t*)0x7fff001fefdd = t972;
    *(uint8_t*)0x7fff001fefdc = t973;
    *(uint8_t*)0x7fff001fefdb = t974;
    *(uint8_t*)0x7fff001fefda = t975;
    *(uint8_t*)0x7fff001fefd9 = t976;
    *(uint64_t*)0x7fff001fefd8 = v28078;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t977;
    *(uint8_t*)0x7fff001fefd6 = t978;
    *(uint8_t*)0x7fff001fefd5 = t979;
    *(uint8_t*)0x7fff001fefd4 = t980;
    *(uint8_t*)0x7fff001fefd3 = t981;
    *(uint8_t*)0x7fff001fefd2 = t982;
    *(uint8_t*)0x7fff001fefd1 = t983;
    *(uint64_t*)0x7fff001fefd0 = v28036;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t984;
    *(uint8_t*)0x7fff001fefce = t985;
    *(uint8_t*)0x7fff001fefcd = t986;
    *(uint8_t*)0x7fff001fefcc = t987;
    *(uint8_t*)0x7fff001fefcb = t988;
    *(uint8_t*)0x7fff001fefca = t989;
    *(uint8_t*)0x7fff001fefc9 = t990;
    *(uint64_t*)0x7fff001fefc8 = v28070;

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
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;
```

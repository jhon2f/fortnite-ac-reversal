# Devirtualized pseudocode — chain driver_140390fbd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140390fbd` |
| seed | `0x821e74354c2651d0` |
| insns_emulated | `4448` |
| expected_insns | `1941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1850 |
| raw mem_writes | 6538 |
| stmts after lifting | 3652 |
| constant-only writes before fold | 1969 |
| constant-only writes after fold  | 1969 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1426 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258e4
```

## CSE common sub-expressions

```
    t1 = (v4525 ^ v4523)
    t2 = (v4527 * v4523)
    t3 = (v4538 >> 0x3c)
    t4 = (v4547 >> 0x20)
    t5 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
    t6 = (v4565 ^ v4563)
    t7 = (v4567 * v4563)
    t8 = (v4578 >> 0x3c)
    t9 = (v4587 >> 0x20)
   t10 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
   t11 = (v4556 ^ v4534)
   t12 = (v4603 * v4523)
   t13 = (v4596 ^ v4574)
   t14 = (v4614 * v4563)
   t15 = (v4621 ^ v4610)
   t16 = (v4632 ^ v4625)
   t17 = (v4643 ^ v4641)
   t18 = (v4645 * v4641)
   t19 = (v4656 >> 0x3c)
   t20 = (v4665 >> 0x20)
   t21 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t22 = (v4674 ^ v4652)
   t23 = (v4681 * v4641)
   t24 = (v4688 ^ v4610)
   t25 = (v4699 ^ v4692)
   t26 = (v4710 ^ v4708)
   t27 = (v4723 * v4708)
   t28 = (v4734 >> 0x3c)
   t29 = (v4743 >> 0x20)
   t30 = (v4745 >> (zext<64>(extract<7:0>(v4736)) & 0x3f))
   t31 = (v4701 | v4634)
   t32 = (v4752 ^ v4730)
   t33 = (v4766 * v4708)
   t34 = (v4773 ^ v4610)
   t35 = (v4784 ^ v4777)
   t36 = (v4786 | v4759)
   t37 = concat(0x0, ((v4840 == 1) ? 0x1 : 0x0))
   t38 = (v4868 ^ v4866)
   t39 = (v4870 * v4866)
   t40 = (v4881 >> 0x3c)
   t41 = (v4890 >> 0x20)
   t42 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
   t43 = (v4899 ^ v4877)
   t44 = (v4906 * v4866)
   t45 = (v4913 ^ v4610)
   t46 = (v4943 - v4935)
   t47 = (v4953 + v4945)
   t48 = -(v5935)
   t49 = (v5967 - v5935)
   t50 = (v5977 * v5935)
   t51 = (v6045 - v6043)
   t52 = (v6168 + v6043)
   t53 = (v6237 & v6247)
   t54 = (v6226 >> 0x21)
   t55 = zext<?>(v6281)
   t56 = zext<?>(v6297)
   t57 = zext<?>(v6321)
   t58 = (v6322 << 0x21)
   t59 = (v6344 * v6346)
   t60 = (v6346 - v6337)
   t61 = (v6348 - v6337)
   t62 = (v6371 - v6367)
   t63 = (v6393 + v6337)
   t64 = (v6690 + v6688)
   t65 = (v6692 + v6684)
   t66 = (v6684 - v6718)
   t67 = (v6702 + v6722)
   t68 = (v6718 + v6678)
   t69 = (v6778 + v6770)
   t70 = (v6925 + v4917)
   t71 = (v7913 >> 0x25)
   t72 = (v7977 & v7975)
   t73 = (v7988 & v7986)
   t74 = (v8093 >> 0x26)
   t75 = (v8060 & v7975)
   t76 = (v8123 >> 0x27)
   t77 = zext<?>(v8140)
   t78 = (v8062 & v7975)
   t79 = (v8164 << 0x27)
   t80 = (v8172 | v8149)
   t81 = (v8237 + v8179)
   t82 = (v8206 - v8264)
   t83 = (v8287 + v8279)
   t84 = (v8314 & v8299)
   t85 = (v8301 >> 0x16)
   t86 = (v8345 & v8299)
   t87 = zext<?>(v8476)
   t88 = zext<?>(v8532)
   t89 = zext<?>(v8535)
   t90 = zext<?>(v8543)
   t91 = zext<?>(v8551)
   t92 = (v8559 >> 0x1e)
   t93 = zext<?>(v8568)
   t94 = zext<?>(v8571)
   t95 = zext<?>(v8603)
   t96 = (v8633 >> 0x2c)
   t97 = (v8941 >> 0x1d)
   t98 = (v8975 << 0x1e)
   t99 = (v8552 | v8985)
  t100 = (v8999 >> 0x3b)
  t101 = zext<?>(v9028)
  t102 = zext<?>(v9044)
  t103 = (v8939 >> 0x3c)
  t104 = concat(0x0, extract<7:0>(v9052))
  t105 = (v9178 & v8992)
  t106 = zext<?>(v9188)
  t107 = (v9189 << 0x3c)
  t108 = (v9180 | v9191)
  t109 = (v9216 - v9218)
  t110 = (v9218 + v8216)
  t111 = (v9220 - v9236)
  t112 = (v9228 + v9236)
  t113 = (v9256 + v9254)
  t114 = (v9238 + v9198)
  t115 = (v9662 ^ v9658)
  t116 = (v9664 * v9658)
  t117 = (v9675 >> 0x3c)
  t118 = (v9684 >> 0x20)
  t119 = (v9686 >> (zext<64>(extract<7:0>(v9677)) & 0x3f))
  t120 = (v9693 ^ v9671)
  t121 = (v9709 ^ v9707)
  t122 = (v9711 * v9707)
  t123 = (v9722 >> 0x3c)
  t124 = (v9731 >> 0x20)
  t125 = (v9733 >> (zext<64>(extract<7:0>(v9724)) & 0x3f))
  t126 = (v9700 * v9658)
  t127 = (v9740 ^ v9718)
  t128 = (v9751 * v9707)
  t129 = (v9747 ^ v9758)
  t130 = (v9771 ^ v9769)
  t131 = (v9775 * v9769)
  t132 = (v9786 >> 0x3c)
  t133 = (v9795 >> 0x20)
  t134 = (v9797 >> (zext<64>(extract<7:0>(v9788)) & 0x3f))
  t135 = (v9811 ^ v9762)
  t136 = (v9804 ^ v9782)
  t137 = (v9820 * v9769)
  t138 = (v9827 ^ v9758)
  t139 = (v9838 ^ v9831)
  t140 = (v9840 | v9813)
  t141 = concat(0x0, ((v9894 == 1) ? 0x1 : 0x0))
  t142 = (v9900 ^ v9898)
  t143 = (v9904 * v9898)
  t144 = (v9915 >> 0x3c)
  t145 = (v9924 >> 0x20)
  t146 = (v9926 >> (zext<64>(extract<7:0>(v9917)) & 0x3f))
  t147 = (v9933 ^ v9911)
  t148 = (v9940 * v9898)
  t149 = concat(0x0, (0x1 & ((v9894 == 1) ? 0x1 : 0x0)))
  t150 = (v9947 ^ v9758)
  t151 = concat(0x0, ((v9982 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v9989)
  t153 = (v9994 ^ v9992)
  t154 = (v9996 * v9992)
  t155 = (v10007 >> 0x3c)
  t156 = (v10016 >> 0x20)
  t157 = (v10018 >> (zext<64>(extract<7:0>(v10009)) & 0x3f))
  t158 = zext<?>(v10032)
  t159 = (v10025 ^ v10003)
  t160 = (v10051 * v9992)
  t161 = (v10058 ^ v9758)
  t162 = (v10088 - v10080)
  t163 = (v10098 + v10090)
  t164 = (v10100 * v10033)
  t165 = (v10108 + v10080)
  t166 = (v10316 - v10112)
  t167 = (v10507 - v10112)
  t168 = (v10514 - v10339)
  t169 = (v10530 + v10522)
  t170 = (v10742 + v10112)
  t171 = (v10752 - v10744)
  t172 = (v10944 - v10112)
  t173 = (v10951 - v10339)
  t174 = (v10983 + v10975)
  t175 = (v10744 + v8714)
  t176 = (v11009 + v11001)
  t177 = (v11155 | v11157)
  t178 = (v11176 * v11159)
  t179 = -(v11184)
  t180 = (v11241 - v11184)
  t181 = (v11249 - v11274)
  t182 = (v11257 + v11274)
  t183 = (v11291 + v11314)
  t184 = (v11347 - v11349)
  t185 = (v11363 - v11349)
  t186 = (v11381 * v11159)
  t187 = (v11373 - v11383)
  t188 = (v11403 + v11387)
  t189 = -(v11387)
  t190 = (v11405 + v11421)
  t191 = (v11395 - v11421)
  t192 = (v11478 & v11476)
  t193 = (v11466 & v11476)
  t194 = (v11494 >> 0x2a)
  t195 = zext<?>(v11514)
  t196 = zext<?>(v11530)
  t197 = zext<?>(v11554)
  t198 = (v11555 << 0x2a)
  t199 = zext<?>(v11609)
  t200 = zext<?>(v11617)
  t201 = (v11638 - v11587)
  t202 = (v11659 | v11153)
  t203 = (v11677 * v11640)
  t204 = zext<?>(v11710)
  t205 = (v11725 >> 0x1a)
  t206 = zext<?>(v11756)
  t207 = zext<?>(v11759)
  t208 = concat(0x0, (((~(v11776) & ~(v11780)) == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, (((~(v11793) & ~(v11797)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v11801)
  t211 = zext<?>(v11812)
  t212 = zext<?>(v11820)
  t213 = zext<?>(v11829)
  t214 = zext<?>(v11838)
  t215 = (v11830 << 0x1a)
  t216 = (v11867 >> 0x34)
  t217 = zext<?>(v11878)
  t218 = concat(0x0, (((~(v11895) & ~(v11899)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v11903)
  t220 = concat(0x0, ((v11924 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v11928)
  t222 = zext<?>(v11936)
  t223 = concat(0x0, (((~(v11953) & ~(v11957)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v12000)
  t225 = zext<?>(v12009)
  t226 = concat(0x0, ((v12030 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v12034)
  t228 = zext<?>(v12042)
  t229 = zext<?>(v12050)
  t230 = zext<?>(v12059)
  t231 = zext<?>(v12068)
  t232 = zext<?>(v12077)
  t233 = (v12086 & v11853)
  t234 = (v12078 << 0x34)
  t235 = (v12088 - v12102)
  t236 = (v12104 - v12112)
  t237 = (v12114 + v12095)
  t238 = (v12130 - v12112)
  t239 = (v12112 + v12102)
  t240 = (v12140 + v12144)
  t241 = (v12132 - v12144)
  t242 = (v12189 * v12191)
  t243 = (v12193 - v12219)
  t244 = (v12227 * v12235)
  t245 = (v12219 + v12237)
  t246 = (v12237 + v12209)
  t247 = -(v12249)
  t248 = (v12265 + v12241)
  t249 = (v12277 - v12269)
  t250 = (v12310 * v12312)
  t251 = (v12314 - v12344)
  t252 = (v12352 * v12235)
  t253 = (v12336 - v12360)
  t254 = (v12364 - v12330)
  t255 = (v12330 + v12360)
  t256 = (v12320 - v12380)
  t257 = (v12360 + v12344)
  t258 = (v12388 - v12404)
  t259 = (v12396 + v12404)
  t260 = (v12481 * v12235)
  t261 = (v12471 - v12489)
  t262 = (v12501 + v12493)
  t263 = (v12517 | v12235)
  t264 = (v12531 - v12102)
  t265 = (v12557 * v12533)
  t266 = (v12564 + v12102)
  t267 = (v12623 * v11159)
  t268 = -(v12635)
  t269 = (v12665 - v12637)
  t270 = (v12641 + v12651)
  t271 = (v12673 - v12651)
  t272 = (v12689 + v12697)
  t273 = (v12732 + v10062)
  t274 = (v12493 - v12513)
  t275 = (v12767 + v12759)
  t276 = (v12789 + v12781)
  t277 = (v12809 + v12803)
  t278 = (v12837 + v12489)
  t279 = (v12845 + v12513)
  t280 = (v12885 + v12877)
  t281 = (v12887 + v11062)
  t282 = (v13071 * v13069)
  t283 = (v13077 >> 0x20)
  t284 = (v13086 >> 0x3c)
  t285 = (v13079 >> (zext<64>(extract<7:0>(v13088)) & 0x3f))
  t286 = (v13095 ^ v13073)
  t287 = (v13104 * v13069)
  t288 = (v13111 ^ v13065)
  t289 = (v13067 << 0x30)
  t290 = (v13122 | v12961)
  t291 = (v13136 * v13115)
  t292 = -(v13138)
  t293 = (v13154 * v13115)
  t294 = (v13160 ^ v13065)
  t295 = (v13162 ^ v13156)
  t296 = (v13176 * v13115)
  t297 = (v13182 - v13178)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<63:56>(v3637)
  t383 = extract<55:48>(v3637)
  t384 = extract<47:40>(v3637)
  t385 = extract<39:32>(v3637)
  t386 = extract<31:24>(v3637)
  t387 = extract<23:16>(v3637)
  t388 = extract<15:8>(v3637)
  t389 = extract<63:56>(v3652)
  t390 = extract<55:48>(v3652)
  t391 = extract<47:40>(v3652)
  t392 = extract<39:32>(v3652)
  t393 = extract<31:24>(v3652)
  t394 = extract<23:16>(v3652)
  t395 = extract<15:8>(v3652)
  t396 = extract<63:56>(v3665)
  t397 = extract<55:48>(v3665)
  t398 = extract<47:40>(v3665)
  t399 = extract<39:32>(v3665)
  t400 = extract<31:24>(v3665)
  t401 = extract<23:16>(v3665)
  t402 = extract<15:8>(v3665)
  t403 = extract<63:56>(v3678)
  t404 = extract<55:48>(v3678)
  t405 = extract<47:40>(v3678)
  t406 = extract<39:32>(v3678)
  t407 = extract<31:24>(v3678)
  t408 = extract<23:16>(v3678)
  t409 = extract<15:8>(v3678)
  t410 = extract<63:56>(v3691)
  t411 = extract<55:48>(v3691)
  t412 = extract<47:40>(v3691)
  t413 = extract<39:32>(v3691)
  t414 = extract<31:24>(v3691)
  t415 = extract<23:16>(v3691)
  t416 = extract<15:8>(v3691)
  t417 = extract<63:56>(v3704)
  t418 = extract<55:48>(v3704)
  t419 = extract<47:40>(v3704)
  t420 = extract<39:32>(v3704)
  t421 = extract<31:24>(v3704)
  t422 = extract<23:16>(v3704)
  t423 = extract<15:8>(v3704)
  t424 = extract<63:56>(v3650)
  t425 = extract<55:48>(v3650)
  t426 = extract<47:40>(v3650)
  t427 = extract<39:32>(v3650)
  t428 = extract<31:24>(v3650)
  t429 = extract<23:16>(v3650)
  t430 = extract<15:8>(v3650)
  t431 = extract<63:56>(v4917)
  t432 = extract<55:48>(v4917)
  t433 = extract<47:40>(v4917)
  t434 = extract<39:32>(v4917)
  t435 = extract<31:24>(v4917)
  t436 = extract<23:16>(v4917)
  t437 = extract<15:8>(v4917)
  t438 = extract<63:56>(v6031)
  t439 = extract<55:48>(v6031)
  t440 = extract<47:40>(v6031)
  t441 = extract<39:32>(v6031)
  t442 = extract<31:24>(v6031)
  t443 = extract<23:16>(v6031)
  t444 = extract<15:8>(v6031)
  t445 = extract<63:56>(v6172)
  t446 = extract<55:48>(v6172)
  t447 = extract<47:40>(v6172)
  t448 = extract<39:32>(v6172)
  t449 = extract<31:24>(v6172)
  t450 = extract<23:16>(v6172)
  t451 = extract<15:8>(v6172)
  t452 = extract<31:0>(v6272)
  t453 = (extract<31:0>(v6272) + zext<?>(v6291))
  t454 = (v6297 - (v6281 + zext<?>(v6315)))
  t455 = extract<63:56>(v6401)
  t456 = extract<55:48>(v6401)
  t457 = extract<47:40>(v6401)
  t458 = extract<39:32>(v6401)
  t459 = extract<31:24>(v6401)
  t460 = extract<23:16>(v6401)
  t461 = extract<15:8>(v6401)
  t462 = extract<63:56>(v6788)
  t463 = extract<55:48>(v6788)
  t464 = extract<47:40>(v6788)
  t465 = extract<39:32>(v6788)
  t466 = extract<31:24>(v6788)
  t467 = extract<23:16>(v6788)
  t468 = extract<15:8>(v6788)
  t469 = extract<63:56>(v6823)
  t470 = extract<55:48>(v6823)
  t471 = extract<47:40>(v6823)
  t472 = extract<39:32>(v6823)
  t473 = extract<31:24>(v6823)
  t474 = extract<23:16>(v6823)
  t475 = extract<15:8>(v6823)
  t476 = extract<63:56>(v7142)
  t477 = extract<55:48>(v7142)
  t478 = extract<47:40>(v7142)
  t479 = extract<39:32>(v7142)
  t480 = extract<31:24>(v7142)
  t481 = extract<23:16>(v7142)
  t482 = extract<15:8>(v7142)
  t483 = (v8116 - v7979)
  t484 = (extract<31:0>(v8125) + zext<?>(v8134))
  t485 = extract<63:56>(v8179)
  t486 = extract<55:48>(v8179)
  t487 = extract<47:40>(v8179)
  t488 = extract<39:32>(v8179)
  t489 = extract<31:24>(v8179)
  t490 = extract<23:16>(v8179)
  t491 = extract<15:8>(v8179)
  t492 = extract<63:56>(v8264)
  t493 = extract<55:48>(v8264)
  t494 = extract<47:40>(v8264)
  t495 = extract<39:32>(v8264)
  t496 = extract<31:24>(v8264)
  t497 = extract<23:16>(v8264)
  t498 = extract<15:8>(v8264)
  t499 = extract<63:56>(v7911)
  t500 = extract<55:48>(v7911)
  t501 = extract<47:40>(v7911)
  t502 = extract<39:32>(v7911)
  t503 = extract<31:24>(v7911)
  t504 = extract<23:16>(v7911)
  t505 = extract<15:8>(v7911)
  t506 = extract<31:0>(v7973)
  t507 = extract<63:56>(v7973)
  t508 = extract<55:48>(v7973)
  t509 = extract<47:40>(v7973)
  t510 = extract<39:32>(v7973)
  t511 = extract<31:24>(v7973)
  t512 = extract<23:16>(v7973)
  t513 = extract<15:8>(v7973)
  t514 = extract<63:56>(v8515)
  t515 = extract<55:48>(v8515)
  t516 = extract<47:40>(v8515)
  t517 = extract<39:32>(v8515)
  t518 = extract<31:24>(v8515)
  t519 = extract<23:16>(v8515)
  t520 = extract<15:8>(v8515)
  t521 = (v8532 & 0x3fffffff)
  t522 = (v8476 & 0x3fffffff)
  t523 = extract<31:0>(v8561)
  t524 = (v8568 & 0x3fffffff)
  t525 = extract<31:24>(v8571)
  t526 = extract<23:16>(v8571)
  t527 = extract<15:8>(v8571)
  t528 = extract<63:56>(v8727)
  t529 = extract<55:48>(v8727)
  t530 = extract<47:40>(v8727)
  t531 = extract<39:32>(v8727)
  t532 = extract<31:24>(v8727)
  t533 = extract<23:16>(v8727)
  t534 = extract<15:8>(v8727)
  t535 = extract<63:56>(v8740)
  t536 = extract<55:48>(v8740)
  t537 = extract<47:40>(v8740)
  t538 = extract<39:32>(v8740)
  t539 = extract<31:24>(v8740)
  t540 = extract<23:16>(v8740)
  t541 = extract<15:8>(v8740)
  t542 = extract<63:56>(v8753)
  t543 = extract<55:48>(v8753)
  t544 = extract<47:40>(v8753)
  t545 = extract<39:32>(v8753)
  t546 = extract<31:24>(v8753)
  t547 = extract<23:16>(v8753)
  t548 = extract<15:8>(v8753)
  t549 = extract<63:56>(v8766)
  t550 = extract<55:48>(v8766)
  t551 = extract<47:40>(v8766)
  t552 = extract<39:32>(v8766)
  t553 = extract<31:24>(v8766)
  t554 = extract<23:16>(v8766)
  t555 = extract<15:8>(v8766)
  t556 = extract<63:56>(v8779)
  t557 = extract<55:48>(v8779)
  t558 = extract<47:40>(v8779)
  t559 = extract<39:32>(v8779)
  t560 = extract<31:24>(v8779)
  t561 = extract<23:16>(v8779)
  t562 = extract<15:8>(v8779)
  t563 = extract<63:56>(v8792)
  t564 = extract<55:48>(v8792)
  t565 = extract<47:40>(v8792)
  t566 = extract<39:32>(v8792)
  t567 = extract<31:24>(v8792)
  t568 = extract<23:16>(v8792)
  t569 = extract<15:8>(v8792)
  t570 = extract<63:56>(v8805)
  t571 = extract<55:48>(v8805)
  t572 = extract<47:40>(v8805)
  t573 = extract<39:32>(v8805)
  t574 = extract<31:24>(v8805)
  t575 = extract<23:16>(v8805)
  t576 = extract<15:8>(v8805)
  t577 = (v8603 & 0x3fffffff)
  t578 = extract<7:0>(v9052)
  t579 = zext<?>(v9187)
  t580 = extract<63:56>(v9198)
  t581 = extract<55:48>(v9198)
  t582 = extract<47:40>(v9198)
  t583 = extract<39:32>(v9198)
  t584 = extract<31:24>(v9198)
  t585 = extract<23:16>(v9198)
  t586 = extract<15:8>(v9198)
  t587 = extract<63:56>(v9278)
  t588 = extract<55:48>(v9278)
  t589 = extract<47:40>(v9278)
  t590 = extract<39:32>(v9278)
  t591 = extract<31:24>(v9278)
  t592 = extract<23:16>(v9278)
  t593 = extract<15:8>(v9278)
  t594 = (v9960 - v9967)
  t595 = (0x1 & ((v9894 == 1) ? 0x1 : 0x0))
  t596 = zext<?>(v9988)
  t597 = (extract<31:0>(v9986) & v9989)
  t598 = extract<63:56>(v10033)
  t599 = extract<55:48>(v10033)
  t600 = extract<47:40>(v10033)
  t601 = extract<39:32>(v10033)
  t602 = extract<31:24>(v10032)
  t603 = extract<23:16>(v10032)
  t604 = extract<15:8>(v10032)
  t605 = extract<63:56>(v10062)
  t606 = extract<55:48>(v10062)
  t607 = extract<47:40>(v10062)
  t608 = extract<39:32>(v10062)
  t609 = extract<31:24>(v10062)
  t610 = extract<23:16>(v10062)
  t611 = extract<15:8>(v10062)
  t612 = extract<63:56>(v11062)
  t613 = extract<55:48>(v11062)
  t614 = extract<47:40>(v11062)
  t615 = extract<39:32>(v11062)
  t616 = extract<31:24>(v11062)
  t617 = extract<23:16>(v11062)
  t618 = extract<15:8>(v11062)
  t619 = extract<63:56>(v11159)
  t620 = extract<55:48>(v11159)
  t621 = extract<47:40>(v11159)
  t622 = extract<39:32>(v11159)
  t623 = extract<31:24>(v11159)
  t624 = extract<23:16>(v11159)
  t625 = extract<15:8>(v11159)
  t626 = extract<31:0>(v11496)
  t627 = (v11487 - v11480)
  t628 = (extract<31:0>(v11496) + zext<?>(v11524))
  t629 = (v11530 - (v11514 + zext<?>(v11548)))
  t630 = extract<63:56>(v11567)
  t631 = extract<55:48>(v11567)
  t632 = extract<47:40>(v11567)
  t633 = extract<39:32>(v11567)
  t634 = extract<31:24>(v11567)
  t635 = extract<23:16>(v11567)
  t636 = extract<15:8>(v11567)
  t637 = extract<63:56>(v11587)
  t638 = extract<55:48>(v11587)
  t639 = extract<47:40>(v11587)
  t640 = extract<39:32>(v11587)
  t641 = extract<31:24>(v11587)
  t642 = extract<23:16>(v11587)
  t643 = extract<15:8>(v11587)
  t644 = extract<31:0>(v11455)
  t645 = extract<63:56>(v11640)
  t646 = extract<55:48>(v11640)
  t647 = extract<47:40>(v11640)
  t648 = extract<39:32>(v11640)
  t649 = extract<31:24>(v11640)
  t650 = extract<23:16>(v11640)
  t651 = extract<15:8>(v11640)
  t652 = extract<63:56>(v11684)
  t653 = extract<55:48>(v11684)
  t654 = extract<47:40>(v11684)
  t655 = extract<39:32>(v11684)
  t656 = extract<31:24>(v11684)
  t657 = extract<23:16>(v11684)
  t658 = extract<15:8>(v11684)
  t659 = (v11617 & 0x3ffffff)
  t660 = extract<31:0>(v11729)
  t661 = -(v11710)
  t662 = (v11756 + extract<31:0>(v11782))
  t663 = (v11801 & 0x3ffffff)
  t664 = (v11801 - v11759)
  t665 = (v11820 - extract<31:0>(v11799))
  t666 = (0x3ffffff & v11829)
  t667 = extract<31:0>(v11869)
  t668 = -(v11812)
  t669 = (extract<31:0>(v11729) + extract<31:0>(v11782))
  t670 = (v11903 & 0x3ffffff)
  t671 = (extract<31:0>(v11926) & extract<31:0>(v11782))
  t672 = (v11928 | extract<31:0>(v11901))
  t673 = (v11838 - v11812)
  t674 = extract<63:56>(v11961)
  t675 = extract<55:48>(v11961)
  t676 = extract<47:40>(v11961)
  t677 = extract<39:32>(v11961)
  t678 = extract<31:24>(v11961)
  t679 = extract<23:16>(v11961)
  t680 = extract<15:8>(v11961)
  t681 = extract<63:56>(v11339)
  t682 = extract<55:48>(v11339)
  t683 = extract<47:40>(v11339)
  t684 = extract<39:32>(v11339)
  t685 = extract<31:24>(v11339)
  t686 = extract<23:16>(v11339)
  t687 = extract<15:8>(v11339)
  t688 = extract<63:56>(v11445)
  t689 = extract<55:48>(v11445)
  t690 = extract<47:40>(v11445)
  t691 = extract<39:32>(v11445)
  t692 = extract<31:24>(v11445)
  t693 = extract<23:16>(v11445)
  t694 = extract<15:8>(v11445)
  t695 = (v11759 + extract<31:0>(v11799))
  t696 = -(v12000)
  t697 = (v12009 & 0x3ffffff)
  t698 = (extract<31:0>(v12032) & extract<31:0>(v11799))
  t699 = (v12034 | extract<31:0>(v11985))
  t700 = (v12042 + v11878)
  t701 = (v12059 + v11936)
  t702 = (v12068 - v12050)
  t703 = extract<63:56>(v12170)
  t704 = extract<55:48>(v12170)
  t705 = extract<47:40>(v12170)
  t706 = extract<39:32>(v12170)
  t707 = extract<31:24>(v12170)
  t708 = extract<23:16>(v12170)
  t709 = extract<15:8>(v12170)
  t710 = extract<63:56>(v12291)
  t711 = extract<55:48>(v12291)
  t712 = extract<47:40>(v12291)
  t713 = extract<39:32>(v12291)
  t714 = extract<31:24>(v12291)
  t715 = extract<23:16>(v12291)
  t716 = extract<15:8>(v12291)
  t717 = extract<63:56>(v12428)
  t718 = extract<55:48>(v12428)
  t719 = extract<47:40>(v12428)
  t720 = extract<39:32>(v12428)
  t721 = extract<31:24>(v12428)
  t722 = extract<23:16>(v12428)
  t723 = extract<15:8>(v12428)
  t724 = extract<63:56>(v12568)
  t725 = extract<55:48>(v12568)
  t726 = extract<47:40>(v12568)
  t727 = extract<39:32>(v12568)
  t728 = extract<31:24>(v12568)
  t729 = extract<23:16>(v12568)
  t730 = extract<15:8>(v12568)
  t731 = extract<63:56>(v12711)
  t732 = extract<55:48>(v12711)
  t733 = extract<47:40>(v12711)
  t734 = extract<39:32>(v12711)
  t735 = extract<31:24>(v12711)
  t736 = extract<23:16>(v12711)
  t737 = extract<15:8>(v12711)
  t738 = extract<63:56>(v12740)
  t739 = extract<55:48>(v12740)
  t740 = extract<47:40>(v12740)
  t741 = extract<39:32>(v12740)
  t742 = extract<31:24>(v12740)
  t743 = extract<23:16>(v12740)
  t744 = extract<15:8>(v12740)
  t745 = extract<63:56>(v12943)
  t746 = extract<55:48>(v12943)
  t747 = extract<47:40>(v12943)
  t748 = extract<39:32>(v12943)
  t749 = extract<31:24>(v12943)
  t750 = extract<23:16>(v12943)
  t751 = extract<15:8>(v12943)
  t752 = extract<63:56>(v12951)
  t753 = extract<55:48>(v12951)
  t754 = extract<47:40>(v12951)
  t755 = extract<39:32>(v12951)
  t756 = extract<31:24>(v12951)
  t757 = extract<23:16>(v12951)
  t758 = extract<15:8>(v12951)
  t759 = extract<63:56>(v12983)
  t760 = extract<55:48>(v12983)
  t761 = extract<47:40>(v12983)
  t762 = extract<39:32>(v12983)
  t763 = extract<31:24>(v12983)
  t764 = extract<23:16>(v12983)
  t765 = extract<15:8>(v12983)
  t766 = extract<63:56>(v12981)
  t767 = extract<55:48>(v12981)
  t768 = extract<47:40>(v12981)
  t769 = extract<39:32>(v12981)
  t770 = extract<31:24>(v12981)
  t771 = extract<23:16>(v12981)
  t772 = extract<15:8>(v12981)
  t773 = extract<7:0>(v13129)
  t774 = (0x2 * extract<7:0>(v13129))
  t775 = (0x3 * extract<7:0>(v13129))
  t776 = (0x4 * extract<7:0>(v13129))
  t777 = (0x5 * extract<7:0>(v13129))
  t778 = (0x6 * extract<7:0>(v13129))
  t779 = (0x7 * extract<7:0>(v13129))
  t780 = (0x8 * extract<7:0>(v13129))
  t781 = (0x9 * extract<7:0>(v13129))
  t782 = (0xa * extract<7:0>(v13129))
  t783 = (0xb * extract<7:0>(v13129))
  t784 = (0xc * extract<7:0>(v13129))
  t785 = (0xd * extract<7:0>(v13129))
  t786 = (0xe * extract<7:0>(v13129))
  t787 = (0xf * extract<7:0>(v13129))
  t788 = (0x10 * extract<7:0>(v13129))
  t789 = (0x11 * extract<7:0>(v13129))
  t790 = (0x12 * extract<7:0>(v13129))
  t791 = (0x13 * extract<7:0>(v13129))
  t792 = (0x14 * extract<7:0>(v13129))
  t793 = (0x15 * extract<7:0>(v13129))
  t794 = (0x16 * extract<7:0>(v13129))
  t795 = (0x17 * extract<7:0>(v13129))
  t796 = (0x18 * extract<7:0>(v13129))
  t797 = (0x19 * extract<7:0>(v13129))
  t798 = (0x1a * extract<7:0>(v13129))
  t799 = (0x1b * extract<7:0>(v13129))
  t800 = (0x1c * extract<7:0>(v13129))
  t801 = (0x1d * extract<7:0>(v13129))
  t802 = (0x1e * extract<7:0>(v13129))
  t803 = (0x1f * extract<7:0>(v13129))
  t804 = (0x20 * extract<7:0>(v13129))
  t805 = (0x21 * extract<7:0>(v13129))
  t806 = (0x22 * extract<7:0>(v13129))
  t807 = (0x23 * extract<7:0>(v13129))
  t808 = (0x24 * extract<7:0>(v13129))
  t809 = (0x25 * extract<7:0>(v13129))
  t810 = (0x26 * extract<7:0>(v13129))
  t811 = (0x27 * extract<7:0>(v13129))
  t812 = (0x28 * extract<7:0>(v13129))
  t813 = (0x29 * extract<7:0>(v13129))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142326e0c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428bc31e: mov rbp, rsp
    rbp = v2783;

    // 0x1428bc328: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1428bc330: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1428bc34c: mov rdi, rcx
    rdi = v2818;

    // 0x1428bc34f: mov rbx, rcx
    rbx = v2818;

    // 0x1428bc355: mov rcx, rax
    rcx = v2805;

    // 0x1428bc358: mov rax, rdi
    rax = v2824;

    // 0x1428bc391: mov r11, r9
    r11 = v2890;

    // 0x1428bc3b0: imul rax, rsi
    rax = v2846;

    // 0x1428bc3f7: mov rdi, rax
    rdi = v3021;

    // 0x1428bc40e: sub r8, rdi
    r8 = v3044;

    // 0x1428bc41e: sub rax, rdi
    rax = v3021;

    // 0x1428bc424: add rsi, rdi
    rsi = v3078;

    // 0x1428bc427: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1428bc43b: sub rax, r9
    rax = v3070;

    // 0x1428bc442: add rsi, r9
    rsi = v3086;

    // 0x1428bc445: add rsi, rax
    rsi = v3134;

    // 0x1428bc480: add rbx, r8
    rbx = v2822;

    // 0x1428bc487: sub rax, r8
    rax = v3205;

    // 0x1428bc497: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1428bc4a4: mov r13, rdx
    r13 = v3254;

    // 0x1428bc4aa: mov rax, rdx
    rax = v3254;

    // 0x1428bc4bf: mov r9, r11
    r9 = v3294;

    // 0x1428bc4d1: mov r12, r14
    r12 = v3307;

    // 0x1428bc4df: add r12, r15
    r12 = v3331;

    // 0x1428bc4e2: mov rcx, r12
    rcx = v3335;

    // 0x1428bc4e5: add r12, r9
    r12 = v3300;

    // 0x1428bc502: mov rdi, r12
    rdi = v3345;

    // 0x1428bc508: mov r10, r12
    r10 = v3345;

    // 0x1428bc50b: add r12, rbx
    r12 = v3369;

    // 0x1428bc50e: add rdi, rdi
    rdi = v3373;

    // 0x1428bc511: mov rbx, r12
    rbx = v3382;

    // 0x1428bc514: sub r12, rdi
    r12 = v3382;

    // 0x1428bc541: mov r14, qword ptr [rbp - 0x20]
    r14 = v2871;

    // 0x1428bc567: mov rdx, r9
    rdx = v3362;

    // 0x1428bc5a7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x1428bc5ab: mov rdi, qword ptr [rcx]
    rdi = v2710;

    // 0x1428bc5b2: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x1428bc5ba: mov r13, qword ptr [rcx + 0x30]
    r13 = v2050;

    // 0x1428bc5be: mov rdi, qword ptr [rcx + 0x88]
    rdi = v2058;

    // 0x1428bc5cc: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x1428bc5da: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x1428bc5e5: mov rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x1428bc5f3: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x1428bc601: mov rdi, qword ptr [rcx + 0x198]
    rdi = v2729;

    // 0x1428bc619: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2953;

    // 0x1428bc674: add rax, rcx
    rax = v3828;

    // 0x1428bc677: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3217;

    // 0x1428bc689: mov r8, rsi
    r8 = v3757;

    // 0x1428bc68c: mov rdx, rsi
    rdx = v3757;

    // 0x1428bc68f: xor rdx, rax
    rdx = v3861;

    // 0x1428bc696: mov rcx, rdx
    rcx = v3874;

    // 0x1428bc69d: mov rsi, rdx
    rsi = v3874;

    // 0x1428bc6aa: mov r10, rsi
    r10 = v3903;

    // 0x1428bc6b7: mov rdi, r8
    rdi = v3863;

    // 0x1428bc6ba: xor rdi, rsi
    rdi = v3912;

    // 0x1428bc6c1: mov rcx, rdi
    rcx = v3923;

    // 0x1428bc6c8: mov rdx, rdi
    rdx = v3923;

    // 0x1428bc6cf: shr rdx, cl
    rdx = v3938;

    // 0x1428bc6e7: mov rsi, r8
    rsi = v3863;

    // 0x1428bc6ea: mov r9, r8
    r9 = v3863;

    // 0x1428bc6ed: xor rsi, rax
    rsi = v3967;

    // 0x1428bc6f4: mov rcx, rsi
    rcx = v3980;

    // 0x1428bc6fb: mov rdi, rsi
    rdi = v3980;

    // 0x1428bc72a: xor r8, rdi
    r8 = v4036;

    // 0x1428bc731: mov rcx, r8
    rcx = v4056;

    // 0x1428bc738: mov rax, r8
    rax = v4056;

    // 0x1428bc756: xor r9, r8
    r9 = v4103;

    // 0x1428bc75d: mov rcx, r9
    rcx = v4112;

    // 0x1428bc764: mov r11, r9
    r11 = v4112;

    // 0x1428bc7ae: mov r15, rcx
    r15 = v4213;

    // 0x1428bc7bb: mov r10, qword ptr [rbp - 0x58]
    r10 = v3254;

    // 0x1428bc7bf: mov r8, r10
    r8 = v4219;

    // 0x1428bc7c2: xor r8, rax
    r8 = v4217;

    // 0x1428bc7c9: mov rcx, r8
    rcx = v4230;

    // 0x1428bc7d0: mov r9, r8
    r9 = v4230;

    // 0x1428bc7e7: mov rbx, r10
    rbx = v4219;

    // 0x1428bc7ea: xor rbx, r11
    rbx = v4266;

    // 0x1428bc7f1: mov rcx, rbx
    rcx = v4277;

    // 0x1428bc7f8: mov r8, rbx
    r8 = v4277;

    // 0x1428bc7ff: shr r8, cl
    r8 = v4292;

    // 0x1428bc81a: mov r11, r10
    r11 = v4219;

    // 0x1428bc81d: xor r11, rax
    r11 = v4328;

    // 0x1428bc824: mov rcx, r11
    rcx = v4339;

    // 0x1428bc82b: mov rbx, r11
    rbx = v4339;

    // 0x1428bc866: mov r11, r10
    r11 = v4219;

    // 0x1428bc869: xor r11, r9
    r11 = v4411;

    // 0x1428bc870: mov rcx, r11
    rcx = v4422;

    // 0x1428bc877: mov rbx, r11
    rbx = v4422;

    // 0x1428bc89e: or rdi, rsi
    rdi = v4029;

    // 0x1428bc8bd: mov rdi, r13
    rdi = v3650;

    // 0x1428bc8c0: xor rdi, rax
    rdi = t1;

    // 0x1428bc8c3: imul rdi, rax
    rdi = t2;

    // 0x1428bc8c7: mov rcx, rdi
    rcx = v4534;

    // 0x1428bc8ca: shr rcx, 0x3c
    rcx = t3;

    // 0x1428bc8ce: mov rsi, rdi
    rsi = v4534;

    // 0x1428bc8d1: shr rsi, 0x20
    rsi = t4;

    // 0x1428bc8d5: shr rsi, cl
    rsi = t5;

    // 0x1428bc8e2: mov r9, r13
    r9 = v3650;

    // 0x1428bc8e5: xor r9, r8
    r9 = t6;

    // 0x1428bc8e8: imul r9, r8
    r9 = t7;

    // 0x1428bc8ec: mov rcx, r9
    rcx = v4574;

    // 0x1428bc8ef: shr rcx, 0x3c
    rcx = t8;

    // 0x1428bc8f3: mov r11, r9
    r11 = v4574;

    // 0x1428bc8f6: shr r11, 0x20
    r11 = t9;

    // 0x1428bc8fa: shr r11, cl
    r11 = t10;

    // 0x1428bc8fd: xor rsi, rdi
    rsi = t11;

    // 0x1428bc900: imul rsi, rax
    rsi = t12;

    // 0x1428bc904: xor r11, r9
    r11 = t13;

    // 0x1428bc907: imul r11, r8
    r11 = t14;

    // 0x1428bc90b: xor r11, rsi
    r11 = t15;

    // 0x1428bc918: xor rax, r11
    rax = t16;

    // 0x1428bc925: mov r8, r13
    r8 = v3650;

    // 0x1428bc928: xor r8, rdi
    r8 = t17;

    // 0x1428bc92b: imul r8, rdi
    r8 = t18;

    // 0x1428bc92f: mov rcx, r8
    rcx = v4652;

    // 0x1428bc932: shr rcx, 0x3c
    rcx = t19;

    // 0x1428bc936: mov r9, r8
    r9 = v4652;

    // 0x1428bc939: shr r9, 0x20
    r9 = t20;

    // 0x1428bc93d: shr r9, cl
    r9 = t21;

    // 0x1428bc940: xor r9, r8
    r9 = t22;

    // 0x1428bc943: imul r9, rdi
    r9 = t23;

    // 0x1428bc947: xor r9, rsi
    r9 = t24;

    // 0x1428bc954: xor r8, r9
    r8 = t25;

    // 0x1428bc961: mov r9, r13
    r9 = v3650;

    // 0x1428bc96b: xor r9, rdi
    r9 = t26;

    // 0x1428bc96e: imul r9, rdi
    r9 = t27;

    // 0x1428bc972: mov rcx, r9
    rcx = v4730;

    // 0x1428bc975: shr rcx, 0x3c
    rcx = t28;

    // 0x1428bc979: mov r11, r9
    r11 = v4730;

    // 0x1428bc97c: shr r11, 0x20
    r11 = t29;

    // 0x1428bc980: shr r11, cl
    r11 = t30;

    // 0x1428bc983: or r8, rax
    r8 = t31;

    // 0x1428bc986: xor r11, r9
    r11 = t32;

    // 0x1428bc989: imul r11, rdi
    r11 = t33;

    // 0x1428bc98d: xor r11, rsi
    r11 = t34;

    // 0x1428bc99a: xor rax, r11
    rax = t35;

    // 0x1428bc99d: imul rdx, r15
    rdx = v4188;

    // 0x1428bc9a1: mov r12, qword ptr [rbp - 0x40]
    r12 = v2807;

    // 0x1428bc9a8: mov rcx, qword ptr [rbp - 8]
    rcx = v2998;

    // 0x1428bc9c7: or rax, r8
    rax = t36;

    // 0x1428bc9cf: sete al
    rax = t37;

    // 0x1428bc9d4: mov r9, rax
    r9 = v4846;

    // 0x1428bc9e8: mov r8, r13
    r8 = v3650;

    // 0x1428bc9eb: xor r8, rax
    r8 = t38;

    // 0x1428bc9ee: imul r8, rax
    r8 = t39;

    // 0x1428bc9f2: mov rcx, r8
    rcx = v4877;

    // 0x1428bc9f5: shr rcx, 0x3c
    rcx = t40;

    // 0x1428bc9f9: mov r11, r8
    r11 = v4877;

    // 0x1428bc9fc: shr r11, 0x20
    r11 = t41;

    // 0x1428bca00: shr r11, cl
    r11 = t42;

    // 0x1428bca03: xor r11, r8
    r11 = t43;

    // 0x1428bca06: imul r11, rax
    r11 = t44;

    // 0x1428bca0a: xor r11, rsi
    r11 = t45;

    // 0x1428bca14: add rdi, rdx
    rdi = v4793;

    // 0x1428bca17: mov rax, r11
    rax = v4917;

    // 0x1428bca1a: sub rax, rdi
    rax = t46;

    // 0x1428bca27: add r14, rax
    r14 = t47;

    // 0x1428bca34: mov rsi, r10
    rsi = v4219;

    // 0x1428bca37: xor rsi, rdx
    rsi = v4963;

    // 0x1428bca3e: mov rcx, rsi
    rcx = v4974;

    // 0x1428bca45: mov rax, rsi
    rax = v4974;

    // 0x1428bca53: add r14, rdi
    r14 = v4935;

    // 0x1428bca67: mov rdi, r10
    rdi = v4219;

    // 0x1428bca6a: xor rdi, rsi
    rdi = v5026;

    // 0x1428bca71: mov rcx, rdi
    rcx = v5037;

    // 0x1428bca78: mov rdx, rdi
    rdx = v5037;

    // 0x1428bca7f: shr rdx, cl
    rdx = v5052;

    // 0x1428bca96: mov rdi, r10
    rdi = v4219;

    // 0x1428bca99: xor rdi, rsi
    rdi = v5084;

    // 0x1428bcaa0: mov rcx, rdi
    rcx = v5095;

    // 0x1428bcaa7: mov r8, rdi
    r8 = v5095;

    // 0x1428bcad8: mov r11, r12
    r11 = v4797;

    // 0x1428bcadb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2892;

    // 0x1428bcb14: mov rdi, r10
    rdi = v4219;

    // 0x1428bcb17: xor rdi, rsi
    rdi = v5227;

    // 0x1428bcb1e: mov rcx, rdi
    rcx = v5238;

    // 0x1428bcb25: mov r9, rdi
    r9 = v5238;

    // 0x1428bcb64: mov rsi, r10
    rsi = v4219;

    // 0x1428bcb67: xor rsi, rdx
    rsi = v5318;

    // 0x1428bcb6e: mov rcx, rsi
    rcx = v5329;

    // 0x1428bcb75: mov rdi, rsi
    rdi = v5329;

    // 0x1428bcb8c: sub rdi, r15
    rdi = v5376;

    // 0x1428bcba6: mov rdi, r10
    rdi = v4219;

    // 0x1428bcba9: xor rdi, rax
    rdi = v5402;

    // 0x1428bcbb0: mov rcx, rdi
    rcx = v5413;

    // 0x1428bcbb7: mov rsi, rdi
    rsi = v5413;

    // 0x1428bcbce: mov r13, r10
    r13 = v4219;

    // 0x1428bcbd1: xor r13, r9
    r13 = v5449;

    // 0x1428bcbd8: mov rcx, r13
    rcx = v5460;

    // 0x1428bcbdf: mov rdi, r13
    rdi = v5460;

    // 0x1428bcc01: mov r9, r10
    r9 = v4219;

    // 0x1428bcc04: xor r9, rax
    r9 = v5511;

    // 0x1428bcc0b: mov rcx, r9
    rcx = v5522;

    // 0x1428bcc12: mov r13, r9
    r13 = v5522;

    // 0x1428bcc4b: mov rax, qword ptr [rbp - 0x20]
    rax = v2871;

    // 0x1428bcc56: add r8, r14
    r8 = v5007;

    // 0x1428bcc82: mov rdx, r10
    rdx = v4219;

    // 0x1428bcc85: xor rdx, r9
    rdx = v5655;

    // 0x1428bcc8c: mov rcx, rdx
    rcx = v5666;

    // 0x1428bcc93: mov rax, rdx
    rax = v5666;

    // 0x1428bcc9a: shr rax, cl
    rax = v5681;

    // 0x1428bccbf: mov r9, rdx
    r9 = v5734;

    // 0x1428bcccc: xor r10, rax
    r10 = v5743;

    // 0x1428bccd3: mov rcx, r10
    rcx = v5752;

    // 0x1428bccda: mov rdi, r10
    rdi = v5752;

    // 0x1428bccf2: mov rax, rdi
    rax = v5792;

    // 0x1428bccf8: sub rax, r15
    rax = v5812;

    // 0x1428bccfb: sub rax, rbx
    rax = v5820;

    // 0x1428bccfe: sub rax, r13
    rax = v5828;

    // 0x1428bcd12: add r8, r13
    r8 = v5854;

    // 0x1428bcd26: add rax, rcx
    rax = v5872;

    // 0x1428bcd29: mov r14, rax
    r14 = v5884;

    // 0x1428bcd30: mov r13, qword ptr [rbp - 0x40]
    r13 = v2807;

    // 0x1428bcd3d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3734;

    // 0x1428bcd44: mov rax, r10
    rax = v5924;

    // 0x1428bcd4a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3637;

    // 0x1428bcd4e: sub rax, rsi
    rax = t48;

    // 0x1428bcd51: or r12, qword ptr [rbp - 8]
    r12 = v5183;

    // 0x1428bcd60: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3678;

    // 0x1428bcd64: sub rcx, rsi
    rcx = t49;

    // 0x1428bcd71: imul rdx, rsi
    rdx = t50;

    // 0x1428bcd75: add rsi, rax
    rsi = v5935;

    // 0x1428bcd78: sub rcx, rax
    rcx = v5969;

    // 0x1428bcd7b: sub rdx, rax
    rdx = v5979;

    // 0x1428bcd82: add rsi, rcx
    rsi = v5983;

    // 0x1428bcd85: sub rdx, rcx
    rdx = v5999;

    // 0x1428bcd8c: add rdx, rsi
    rdx = v6011;

    // 0x1428bcd94: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3652;

    // 0x1428bcd9b: mov r8, qword ptr [rbp - 0x98]
    r8 = v3650;

    // 0x1428bcda2: sub r8, rdi
    r8 = t51;

    // 0x1428bcda5: mov rsi, r9
    rsi = v5741;

    // 0x1428bcda8: or rsi, r11
    rsi = v5633;

    // 0x1428bcdb8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5287;

    // 0x1428bcdc3: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1428bcdda: mov rdx, rax
    rdx = v6144;

    // 0x1428bcddd: or rdx, rsi
    rdx = v6146;

    // 0x1428bcde4: mov rcx, r8
    rcx = v6047;

    // 0x1428bcde7: imul rcx, rdx
    rcx = v6166;

    // 0x1428bcdeb: add rcx, rdi
    rcx = t52;

    // 0x1428bcdfd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3094;

    // 0x1428bce09: mov r14, r9
    r14 = v5741;

    // 0x1428bce0c: add rcx, rdx
    rcx = v6193;

    // 0x1428bce17: mov rcx, r10
    rcx = v5924;

    // 0x1428bce1a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3691;

    // 0x1428bce21: or rcx, r9
    rcx = v6226;

    // 0x1428bce24: lea rdx, [r10 + r9]
    rdx = v6226;

    // 0x1428bce28: mov rsi, rdx
    rsi = v6235;

    // 0x1428bce38: mov r8, r10
    r8 = v5924;

    // 0x1428bce3e: and rsi, rcx
    rsi = t53;

    // 0x1428bce45: shr r9, 0x21
    r9 = t54;

    // 0x1428bce4c: or ebx, r9d
    rbx = t55;

    // 0x1428bce52: adc r10d, r9d
    r10 = t56;

    // 0x1428bce5b: sbb r10d, ebx
    r10 = t57;

    // 0x1428bce5e: shl r10, 0x21
    r10 = t58;

    // 0x1428bce62: or r10, rdx
    r10 = v6330;

    // 0x1428bce6f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3665;

    // 0x1428bce76: imul rcx, rdx
    rcx = t59;

    // 0x1428bce7a: sub rdx, r10
    rdx = t60;

    // 0x1428bce7d: or rax, r11
    rax = v6144;

    // 0x1428bce80: imul rax, rdx
    rax = v6352;

    // 0x1428bce84: sub rcx, r10
    rcx = t61;

    // 0x1428bce87: sub rcx, rax
    rcx = t62;

    // 0x1428bce8e: mov r11, r14
    r11 = v6203;

    // 0x1428bce91: add rcx, rax
    rcx = v6367;

    // 0x1428bce94: add rcx, r10
    rcx = t63;

    // 0x1428bcea9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3863;

    // 0x1428bceb1: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4505;

    // 0x1428bceb8: mov rcx, rbx
    rcx = v6428;

    // 0x1428bcecd: add rdx, rax
    rdx = v6424;

    // 0x1428bceec: add r8, rax
    r8 = v6458;

    // 0x1428bcf0d: imul r10, rbx
    r10 = v6472;

    // 0x1428bcf2f: imul rsi, rbx
    rsi = v6519;

    // 0x1428bcf3d: imul rcx, rbx
    rcx = v6525;

    // 0x1428bcf41: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4846;

    // 0x1428bcf48: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4803;

    // 0x1428bcf4f: or r14, r12
    r14 = v6531;

    // 0x1428bcf52: or rbx, r14
    rbx = v6428;

    // 0x1428bcf6a: or r14, qword ptr [rbp - 8]
    r14 = v5183;

    // 0x1428bcf6e: or r14, qword ptr [rbp - 0x18]
    r14 = v5311;

    // 0x1428bcf72: mov rax, qword ptr [rbp - 0x58]
    rax = v3254;

    // 0x1428bcf8c: sub r8, r13
    r8 = v6462;

    // 0x1428bcf8f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3782;

    // 0x1428bcf96: add rax, r8
    rax = v6603;

    // 0x1428bcf99: add r14, r8
    r14 = v6595;

    // 0x1428bcf9c: add r13, rdx
    r13 = v6442;

    // 0x1428bcfa4: sub r14, rax
    r14 = v6613;

    // 0x1428bcfa7: add r13, rax
    r13 = v6629;

    // 0x1428bcfae: add r13, r14
    r13 = v6649;

    // 0x1428bcfb1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x1428bcfc6: mov rax, qword ptr [rbp - 0x60]
    rax = v3094;

    // 0x1428bcfe6: mov r13, qword ptr [rbp - 0x68]
    r13 = v3678;

    // 0x1428bcfea: add r13, r14
    r13 = t64;

    // 0x1428bcfed: mov rax, qword ptr [rbp - 0xf0]
    rax = v3717;

    // 0x1428bcff7: add r13, r8
    r13 = t65;

    // 0x1428bcffa: imul rbx, r13
    rbx = v6710;

    // 0x1428bcffe: sub r8, rbx
    r8 = t66;

    // 0x1428bd001: add rax, r8
    rax = t67;

    // 0x1428bd00c: sub r13, rax
    r13 = v6710;

    // 0x1428bd017: add rbx, rdx
    rbx = t68;

    // 0x1428bd01a: add rbx, rax
    rbx = v6762;

    // 0x1428bd027: add rdx, rbx
    rdx = t69;

    // 0x1428bd02a: add rdx, r13
    rdx = v6780;

    // 0x1428bd034: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3704;

    // 0x1428bd03b: mov rax, qword ptr [rbp - 0x28]
    rax = v3863;

    // 0x1428bd03f: sub rdx, rax
    rdx = v6807;

    // 0x1428bd042: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6811;

    // 0x1428bd047: add rdx, rax
    rdx = v6819;

    // 0x1428bd051: mov rbx, rdi
    rbx = v6661;

    // 0x1428bd054: mov rax, qword ptr [rbp - 0x78]
    rax = v5792;

    // 0x1428bd05b: sub rax, r15
    rax = v6846;

    // 0x1428bd06b: mov r8, qword ptr [rbp - 0x48]
    r8 = v3624;

    // 0x1428bd072: add r10, r15
    r10 = v6874;

    // 0x1428bd082: mov rax, r11
    rax = v6391;

    // 0x1428bd089: add rdi, rdx
    rdi = v6892;

    // 0x1428bd09d: add rdx, qword ptr [rbp - 0xc0]
    rdx = t70;

    // 0x1428bd0a8: mov r11, qword ptr [rbp - 0x70]
    r11 = v2832;

    // 0x1428bd0bc: add rdi, rdx
    rdi = v6951;

    // 0x1428bd0c6: sub rcx, r9
    rcx = v6527;

    // 0x1428bd0db: sub rcx, rdx
    rcx = v6978;

    // 0x1428bd0f0: sub rcx, rdi
    rcx = v7000;

    // 0x1428bd105: sub rcx, r8
    rcx = v7022;

    // 0x1428bd11c: add rsi, r9
    rsi = v7066;

    // 0x1428bd11f: add rsi, rdx
    rsi = v7074;

    // 0x1428bd122: add rsi, rdi
    rsi = v7082;

    // 0x1428bd125: add rsi, r8
    rsi = v7090;

    // 0x1428bd128: add rsi, r10
    rsi = v7098;

    // 0x1428bd13c: mov r12, rbx
    r12 = v6842;

    // 0x1428bd146: pop rbp
    rbp = v2057;

    // 0x141c96abf: mov rbp, rsp
    rbp = v7147;

    // 0x141c96ac9: mov rax, qword ptr [r12 + 0xa8]
    rax = v6205;

    // 0x141c96ad1: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141c96ad9: mov r11, qword ptr [r12 + 0x198]
    r11 = v6906;

    // 0x141c96b00: mov r9, rdx
    r9 = v7201;

    // 0x141c96b0a: mov rcx, rsi
    rcx = v7205;

    // 0x141c96b10: mov rdx, rcx
    rdx = v7209;

    // 0x141c96b23: imul rdi, r9
    rdi = v7229;

    // 0x141c96b27: mov r15, r9
    r15 = v7203;

    // 0x141c96b2d: mov r9, r8
    r9 = v7171;

    // 0x141c96b7f: mov r14, r10
    r14 = v7343;

    // 0x141c96b95: mov r10, r8
    r10 = v7324;

    // 0x141c96be5: mov rsi, rcx
    rsi = v7209;

    // 0x141c96bf8: mov rsi, rdx
    rsi = v7457;

    // 0x141c96bfb: imul rsi, r15
    rsi = v7465;

    // 0x141c96c2f: imul r8, r14
    r8 = v7498;

    // 0x141c96c39: mov r8, r10
    r8 = v7366;

    // 0x141c96c40: add rbx, rdx
    rbx = v7553;

    // 0x141c96c64: mov rcx, rdx
    rcx = v7605;

    // 0x141c96c67: imul rcx, r15
    rcx = v7613;

    // 0x141c96c8e: mov rsi, r10
    rsi = v7588;

    // 0x141c96c9b: imul rdi, r14
    rdi = v7646;

    // 0x141c96cad: add rsi, rdx
    rsi = v7703;

    // 0x141c96ce1: imul rdi, r15
    rdi = v7773;

    // 0x141c96ce5: mov r13, r15
    r13 = v7241;

    // 0x141c96d0c: imul rdx, r14
    rdx = v7825;

    // 0x141c96d3a: add rdi, rsi
    rdi = v7880;

    // 0x141c96d44: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141c96d4c: mov rax, rdi
    rax = v7911;

    // 0x141c96d4f: shr rax, 0x25
    rax = t71;

    // 0x141c96d53: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6653;

    // 0x141c96d5f: mov rsi, rcx
    rsi = v7922;

    // 0x141c96d62: mov r14, rcx
    r14 = v7922;

    // 0x141c96d6d: add rsi, rax
    rsi = v7924;

    // 0x141c96d7d: mov rbx, r11
    rbx = v7173;

    // 0x141c96d84: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x141c96d93: mov r8, r15
    r8 = v7973;

    // 0x141c96d96: and r8, r10
    r8 = t72;

    // 0x141c96da3: mov rax, rdi
    rax = v7911;

    // 0x141c96da6: and rax, rdx
    rax = t73;

    // 0x141c96daf: mov r9, rsi
    r9 = v7943;

    // 0x141c96dba: add rsi, rax
    rsi = v8004;

    // 0x141c96dc0: mov r11, rsi
    r11 = v8025;

    // 0x141c96dc6: add r11, r11
    r11 = v8043;

    // 0x141c96dc9: lea rax, [rsi + r15]
    rax = v7973;

    // 0x141c96dcd: mov rdx, rax
    rdx = v8058;

    // 0x141c96dd0: sub rax, r11
    rax = v8058;

    // 0x141c96dd7: mov r11, rsi
    r11 = v8025;

    // 0x141c96de1: mov r9, r15
    r9 = v7973;

    // 0x141c96de4: shr r9, 0x26
    r9 = t74;

    // 0x141c96def: and rdx, r10
    rdx = t75;

    // 0x141c96df2: mov r9, r15
    r9 = v7973;

    // 0x141c96df5: shr r9, 0x27
    r9 = t76;

    // 0x141c96dfc: adc r11d, r9d
    r11 = t77;

    // 0x141c96dff: and rax, r10
    rax = t78;

    // 0x141c96e05: sbb r11d, esi
    r11 = t77;

    // 0x141c96e08: shl r11, 0x27
    r11 = t79;

    // 0x141c96e0c: or r11, rax
    r11 = t80;

    // 0x141c96e26: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7251;

    // 0x141c96e48: add rcx, r11
    rcx = t81;

    // 0x141c96e4b: imul rcx, r13
    rcx = v8256;

    // 0x141c96e53: sub rax, rcx
    rax = t82;

    // 0x141c96e60: add rcx, rax
    rcx = t83;

    // 0x141c96e63: mov r10, rcx
    r10 = v8289;

    // 0x141c96e6b: mov r11, rdi
    r11 = v7911;

    // 0x141c96e72: mov rbx, rdi
    rbx = v7911;

    // 0x141c96e75: and rbx, rax
    rbx = t84;

    // 0x141c96e78: mov rcx, r14
    rcx = v7930;

    // 0x141c96e82: mov rdi, r14
    rdi = v7930;

    // 0x141c96e88: shr r11, 0x16
    r11 = t85;

    // 0x141c96e8c: and r11, rax
    r11 = t86;

    // 0x141c96e9d: mov rax, rbx
    rax = v8316;

    // 0x141c96ea8: mov r9, r11
    r9 = v8352;

    // 0x141c96eaf: mov rdx, r9
    rdx = v8403;

    // 0x141c96eb6: mov r8, rbx
    r8 = v8316;

    // 0x141c96ebd: mov rsi, r8
    rsi = v8418;

    // 0x141c96ec4: add rsi, rax
    rsi = v8386;

    // 0x141c96ec7: mov rax, rsi
    rax = v8431;

    // 0x141c96eca: add rsi, rdx
    rsi = v8409;

    // 0x141c96ee4: lea r14d, [rsi + r15]
    r14 = t87;

    // 0x141c96ef1: mov eax, r14d
    rax = t87;

    // 0x141c96ef4: sub r14d, esi
    r14 = t87;

    // 0x141c96ef7: imul r10, qword ptr [rbp - 0x18]
    r10 = v8297;

    // 0x141c96f06: mov edx, r15d
    rdx = t88;

    // 0x141c96f09: and edx, r10d
    rdx = t89;

    // 0x141c96f0c: and eax, r10d
    rax = t90;

    // 0x141c96f0f: and r14d, r10d
    r14 = t91;

    // 0x141c96f12: mov rsi, r15
    rsi = v7973;

    // 0x141c96f15: shr rsi, 0x1e
    rsi = t92;

    // 0x141c96f19: mov r12d, esi
    r12 = t93;

    // 0x141c96f1c: and r12d, r10d
    r12 = t94;

    // 0x141c96f2c: add esi, r15d
    rsi = t95;

    // 0x141c96f3b: mov rax, qword ptr [rbp - 8]
    rax = v7911;

    // 0x141c96f3f: shr rax, 0x2c
    rax = t96;

    // 0x141c96f4a: mov rax, qword ptr [rbp - 0xb8]
    rax = v7930;

    // 0x141c96f58: mov rbx, r13
    rbx = v8469;

    // 0x141c96f69: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8451;

    // 0x141c96f78: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7132;

    // 0x141c96f7f: mov r12, qword ptr [rcx]
    r12 = v5892;

    // 0x141c96f89: mov r12, qword ptr [rcx + 8]
    r12 = v6031;

    // 0x141c96f91: mov r12, qword ptr [rcx + 0x30]
    r12 = v6172;

    // 0x141c96f9c: mov r12, qword ptr [rcx + 0x88]
    r12 = v2058;

    // 0x141c96fa7: mov r12, qword ptr [rcx + 0xe8]
    r12 = v6401;

    // 0x141c96fb2: mov r12, qword ptr [rcx + 0x150]
    r12 = v6788;

    // 0x141c96fc0: mov r12, qword ptr [rcx + 0x158]
    r12 = v2059;

    // 0x141c96fce: mov r12, qword ptr [rcx + 0x170]
    r12 = v6823;

    // 0x141c96fe6: mov r12, qword ptr [rbp - 0x30]
    r12 = v7253;

    // 0x141c97007: mov rax, qword ptr [rbp - 0xe0]
    rax = v7387;

    // 0x141c9700e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7370;

    // 0x141c97012: mov r8, qword ptr [rbp - 0x98]
    r8 = v7417;

    // 0x141c97030: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7973;

    // 0x141c97034: mov rax, rcx
    rax = v8939;

    // 0x141c97037: shr rax, 0x1d
    rax = t97;

    // 0x141c97041: mov eax, esi
    rax = t95;

    // 0x141c97043: sub eax, r13d
    rax = t95;

    // 0x141c97046: add eax, ebx
    rax = t95;

    // 0x141c97048: mov r9d, eax
    r9 = t95;

    // 0x141c9704b: shl rax, 0x1e
    rax = t98;

    // 0x141c9704f: or r14, rax
    r14 = t99;

    // 0x141c97052: mov rax, rcx
    rax = v8939;

    // 0x141c97055: shr rax, 0x3b
    rax = t100;

    // 0x141c97059: mov r10, rax
    r10 = v9001;

    // 0x141c97069: and r9d, edi
    r9 = t101;

    // 0x141c9706c: add esi, ebx
    rsi = t95;

    // 0x141c9706e: and esi, edi
    rsi = t102;

    // 0x141c97070: shr rcx, 0x3c
    rcx = t103;

    // 0x141c970a0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7567;

    // 0x141c970bb: add al, cl
    rax = t104;

    // 0x141c970bd: add al, r15b
    rax = t104;

    // 0x141c970c0: sub al, dl
    rax = t104;

    // 0x141c970cc: and rcx, r14
    rcx = t105;

    // 0x141c970cf: movzx eax, al
    rax = t106;

    // 0x141c970d2: shl rax, 0x3c
    rax = t107;

    // 0x141c970d6: or rcx, rax
    rcx = t108;

    // 0x141c970e0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8237;

    // 0x141c970e4: mov rax, qword ptr [rbp - 0x60]
    rax = v8264;

    // 0x141c970e8: sub rdx, rax
    rdx = t109;

    // 0x141c970eb: add rax, qword ptr [rbp - 0x90]
    rax = t110;

    // 0x141c970f2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8515;

    // 0x141c970f6: sub rdx, rsi
    rdx = t111;

    // 0x141c970f9: add rax, rsi
    rax = t112;

    // 0x141c970fc: mov rsi, rax
    rsi = v9246;

    // 0x141c97109: add rax, rsi
    rax = t113;

    // 0x141c9710c: add rdx, rcx
    rdx = t114;

    // 0x141c97114: add rax, rdx
    rax = v9258;

    // 0x141c97125: mov rsi, r12
    rsi = v9121;

    // 0x141c97128: xor rsi, rax
    rsi = v9297;

    // 0x141c9712f: mov rcx, rsi
    rcx = v9308;

    // 0x141c97136: mov rdx, rsi
    rdx = v9308;

    // 0x141c9714d: mov r8, r12
    r8 = v9121;

    // 0x141c97150: xor r8, rdi
    r8 = v9344;

    // 0x141c97157: mov rcx, r8
    rcx = v9355;

    // 0x141c9715e: mov rsi, r8
    rsi = v9355;

    // 0x141c97180: mov r8, r12
    r8 = v9121;

    // 0x141c97183: xor r8, rdi
    r8 = v9406;

    // 0x141c9718a: mov rcx, r8
    rcx = v9417;

    // 0x141c97191: mov r9, r8
    r9 = v9417;

    // 0x141c971c9: mov r8, r12
    r8 = v9121;

    // 0x141c971cc: xor r8, rsi
    r8 = v9483;

    // 0x141c971d3: mov rcx, r8
    rcx = v9494;

    // 0x141c971da: mov r9, r8
    r9 = v9494;

    // 0x141c9720e: mov r8, r12
    r8 = v9121;

    // 0x141c97211: xor r8, rdi
    r8 = v9566;

    // 0x141c97218: mov rcx, r8
    rcx = v9577;

    // 0x141c9721f: mov r9, r8
    r9 = v9577;

    // 0x141c9724a: mov rbx, rcx
    rbx = v9638;

    // 0x141c9725b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8792;

    // 0x141c97262: mov rdx, r10
    rdx = v9660;

    // 0x141c97265: xor rdx, rdi
    rdx = t115;

    // 0x141c97268: imul rdx, rdi
    rdx = t116;

    // 0x141c9726c: mov rcx, rdx
    rcx = v9671;

    // 0x141c9726f: shr rcx, 0x3c
    rcx = t117;

    // 0x141c97273: mov rsi, rdx
    rsi = v9671;

    // 0x141c97276: shr rsi, 0x20
    rsi = t118;

    // 0x141c9727a: shr rsi, cl
    rsi = t119;

    // 0x141c9727d: xor rsi, rdx
    rsi = t120;

    // 0x141c9728a: mov r9, r10
    r9 = v9660;

    // 0x141c9728d: xor r9, r8
    r9 = t121;

    // 0x141c97290: imul r9, r8
    r9 = t122;

    // 0x141c97294: mov rcx, r9
    rcx = v9718;

    // 0x141c97297: shr rcx, 0x3c
    rcx = t123;

    // 0x141c9729b: mov rdx, r9
    rdx = v9718;

    // 0x141c9729e: shr rdx, 0x20
    rdx = t124;

    // 0x141c972a2: shr rdx, cl
    rdx = t125;

    // 0x141c972a5: imul rsi, rdi
    rsi = t126;

    // 0x141c972a9: xor rdx, r9
    rdx = t127;

    // 0x141c972ac: imul rdx, r8
    rdx = t128;

    // 0x141c972b0: xor rsi, rdx
    rsi = t129;

    // 0x141c972bd: mov r8, r10
    r8 = v9660;

    // 0x141c972c0: mov r11, r10
    r11 = v9660;

    // 0x141c972c3: xor r8, rdi
    r8 = t130;

    // 0x141c972c6: imul r8, rdi
    r8 = t131;

    // 0x141c972ca: mov rcx, r8
    rcx = v9782;

    // 0x141c972cd: shr rcx, 0x3c
    rcx = t132;

    // 0x141c972d1: mov r9, r8
    r9 = v9782;

    // 0x141c972d4: shr r9, 0x20
    r9 = t133;

    // 0x141c972d8: shr r9, cl
    r9 = t134;

    // 0x141c972e5: xor rcx, rsi
    rcx = t135;

    // 0x141c972e8: xor r9, r8
    r9 = t136;

    // 0x141c972eb: imul r9, rdi
    r9 = t137;

    // 0x141c972ef: xor r9, rdx
    r9 = t138;

    // 0x141c972fc: xor rdi, r9
    rdi = t139;

    // 0x141c97303: mov r13, qword ptr [rbp - 0x68]
    r13 = v7173;

    // 0x141c9730a: mov r10, qword ptr [rbp - 0x40]
    r10 = v7241;

    // 0x141c9731f: sub rsi, rax
    rsi = v9875;

    // 0x141c97322: imul rsi, r8
    rsi = v9877;

    // 0x141c97326: or rdi, rcx
    rdi = t140;

    // 0x141c97329: sete bl
    rbx = t141;

    // 0x141c97336: mov r8, r11
    r8 = v9773;

    // 0x141c97339: mov r14, r11
    r14 = v9773;

    // 0x141c9733c: xor r8, rdi
    r8 = t142;

    // 0x141c9733f: imul r8, rdi
    r8 = t143;

    // 0x141c97343: mov rcx, r8
    rcx = v9911;

    // 0x141c97346: shr rcx, 0x3c
    rcx = t144;

    // 0x141c9734a: mov r9, r8
    r9 = v9911;

    // 0x141c9734d: shr r9, 0x20
    r9 = t145;

    // 0x141c97351: shr r9, cl
    r9 = t146;

    // 0x141c97354: xor r9, r8
    r9 = t147;

    // 0x141c97357: imul r9, rdi
    r9 = t148;

    // 0x141c9735b: mov r8, r10
    r8 = v9855;

    // 0x141c9735e: and r8b, bl
    r8 = t149;

    // 0x141c97361: xor r9, rdx
    r9 = t150;

    // 0x141c97373: sete dil
    rdi = t151;

    // 0x141c97377: mov r11, rdi
    r11 = v9984;

    // 0x141c9737a: movzx edi, r8b
    rdi = t152;

    // 0x141c97388: mov r9, r14
    r9 = v9902;

    // 0x141c9738b: xor r9, r8
    r9 = t153;

    // 0x141c9738e: imul r9, r8
    r9 = t154;

    // 0x141c97392: mov rcx, r9
    rcx = v10003;

    // 0x141c97395: shr rcx, 0x3c
    rcx = t155;

    // 0x141c97399: mov r10, r9
    r10 = v10003;

    // 0x141c9739c: shr r10, 0x20
    r10 = t156;

    // 0x141c973a0: shr r10, cl
    r10 = t157;

    // 0x141c973a3: and r11d, edi
    r11 = t158;

    // 0x141c973aa: xor r10, r9
    r10 = t159;

    // 0x141c973ad: imul r10, r8
    r10 = t160;

    // 0x141c973b1: xor r10, rdx
    r10 = t161;

    // 0x141c973bb: add rsi, rax
    rsi = v9885;

    // 0x141c973be: mov rcx, r10
    rcx = v10062;

    // 0x141c973c1: sub rcx, rsi
    rcx = t162;

    // 0x141c973ce: add r15, rcx
    r15 = t163;

    // 0x141c973d1: imul r15, r11
    r15 = t164;

    // 0x141c973d5: add r15, rsi
    r15 = t165;

    // 0x141c973e2: mov rdx, r12
    rdx = v9121;

    // 0x141c973e5: xor rdx, rdi
    rdx = v10120;

    // 0x141c973ec: mov rcx, rdx
    rcx = v10131;

    // 0x141c973f3: mov rsi, rdx
    rsi = v10131;

    // 0x141c9740a: mov r9, r12
    r9 = v9121;

    // 0x141c9740d: xor r9, r8
    r9 = v10167;

    // 0x141c97414: mov rcx, r9
    rcx = v10178;

    // 0x141c9741b: mov rdx, r9
    rdx = v10178;

    // 0x141c9743d: mov r8, r12
    r8 = v9121;

    // 0x141c97440: xor r8, rdi
    r8 = v10229;

    // 0x141c97447: mov rcx, r8
    rcx = v10240;

    // 0x141c9744e: mov r9, r8
    r9 = v10240;

    // 0x141c9747f: mov r8, qword ptr [rbp - 0x18]
    r8 = v7345;

    // 0x141c97490: sub rsi, r15
    rsi = t166;

    // 0x141c9749b: imul rsi, r9
    rsi = v10318;

    // 0x141c974b2: mov r8, r12
    r8 = v9121;

    // 0x141c974b5: xor r8, rdi
    r8 = v10359;

    // 0x141c974bc: mov rcx, r8
    rcx = v10370;

    // 0x141c974c3: mov r9, r8
    r9 = v10370;

    // 0x141c974f5: mov r8, r12
    r8 = v9121;

    // 0x141c974f8: xor r8, rdi
    r8 = v10436;

    // 0x141c974ff: mov rcx, r8
    rcx = v10447;

    // 0x141c97506: mov r9, r8
    r9 = v10447;

    // 0x141c97524: sub r9, r15
    r9 = t167;

    // 0x141c97527: sub r9, rsi
    r9 = t168;

    // 0x141c97534: add rdx, r9
    rdx = t169;

    // 0x141c97541: mov rax, qword ptr [rbp - 0xb8]
    rax = v7930;

    // 0x141c97548: mov r10, rax
    r10 = v10542;

    // 0x141c9754b: xor r10, r8
    r10 = v10540;

    // 0x141c97552: mov rcx, r10
    rcx = v10553;

    // 0x141c97559: mov r9, r10
    r9 = v10553;

    // 0x141c9756d: mov rbx, rax
    rbx = v10542;

    // 0x141c97570: xor rbx, r11
    rbx = v10582;

    // 0x141c97577: mov rcx, rbx
    rcx = v10593;

    // 0x141c9757e: mov rdi, rbx
    rdi = v10593;

    // 0x141c975b0: mov r10, rax
    r10 = v10542;

    // 0x141c975b3: xor r10, r9
    r10 = v10660;

    // 0x141c975ba: mov rcx, r10
    rcx = v10671;

    // 0x141c975c1: mov r11, r10
    r11 = v10671;

    // 0x141c975e6: mov r11, qword ptr [rbp - 0x10]
    r11 = v7561;

    // 0x141c975f0: lea r9, [rsi + rdx]
    r9 = v10339;

    // 0x141c975f4: add r9, r15
    r9 = t170;

    // 0x141c97601: sub r10, r9
    r10 = t171;

    // 0x141c97622: mov r11, rax
    r11 = v10542;

    // 0x141c97625: xor r11, r8
    r11 = v10795;

    // 0x141c9762c: mov rcx, r11
    rcx = v10806;

    // 0x141c97633: mov r14, r11
    r14 = v10806;

    // 0x141c9765e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7726;

    // 0x141c97680: mov r14, r8
    r14 = v10886;

    // 0x141c9768d: xor rax, r8
    rax = v10895;

    // 0x141c97694: mov rcx, rax
    rcx = v10904;

    // 0x141c9769b: mov rbx, rax
    rbx = v10904;

    // 0x141c976af: sub rbx, r15
    rbx = t172;

    // 0x141c976b2: sub rbx, rsi
    rbx = t173;

    // 0x141c976b5: sub rbx, rdx
    rbx = v10959;

    // 0x141c976b8: sub rbx, r10
    rbx = v10967;

    // 0x141c976c5: add rax, rbx
    rax = t174;

    // 0x141c976c8: add r9, qword ptr [rbp - 0xd0]
    r9 = t175;

    // 0x141c976cf: add r9, r10
    r9 = v10993;

    // 0x141c976dc: add rcx, r9
    rcx = t176;

    // 0x141c976df: mov rdi, rcx
    rdi = v11011;

    // 0x141c976eb: mov rdx, r12
    rdx = v9121;

    // 0x141c976f9: add rdi, rax
    rdi = v11019;

    // 0x141c97700: mov rax, qword ptr [rbp - 0x70]
    rax = v8727;

    // 0x141c97704: sub rax, rdx
    rax = v11081;

    // 0x141c97707: mov r11, qword ptr [rbp - 0x30]
    r11 = v9638;

    // 0x141c9770f: add rax, rdx
    rax = v11040;

    // 0x141c97712: mov rdx, rax
    rdx = v11097;

    // 0x141c97722: mov r15, rax
    r15 = v11109;

    // 0x141c97736: mov r8, rcx
    r8 = v11131;

    // 0x141c97740: mov r10, qword ptr [rbp - 0x28]
    r10 = v10033;

    // 0x141c97744: mov rsi, r10
    rsi = v11153;

    // 0x141c97747: mov r13, qword ptr [rbp - 0x38]
    r13 = v9857;

    // 0x141c9774b: or rsi, r13
    rsi = t177;

    // 0x141c9774e: sub r15, rdx
    r15 = v11116;

    // 0x141c9775e: imul r15, rsi
    r15 = t178;

    // 0x141c9776c: mov rax, r12
    rax = v9121;

    // 0x141c97772: sub rax, rdx
    rax = v11216;

    // 0x141c97775: sub rax, r15
    rax = t179;

    // 0x141c97778: mov rcx, r8
    rcx = v11138;

    // 0x141c9777b: sub rcx, rdx
    rcx = v11239;

    // 0x141c9777e: sub rcx, r15
    rcx = t180;

    // 0x141c97781: add r15, rdx
    r15 = v11184;

    // 0x141c97784: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10478;

    // 0x141c97788: or rdx, qword ptr [rbp - 8]
    rdx = v10326;

    // 0x141c9778c: imul rax, rdx
    rax = v11231;

    // 0x141c97790: mov r8, rdx
    r8 = v11267;

    // 0x141c97797: sub rcx, rax
    rcx = t181;

    // 0x141c9779a: add r15, rax
    r15 = t182;

    // 0x141c9779d: or r14, qword ptr [rbp - 0x18]
    r14 = v10762;

    // 0x141c977ab: add rcx, rax
    rcx = t183;

    // 0x141c977b6: add r15, rcx
    r15 = v11299;

    // 0x141c977b9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8740;

    // 0x141c977c0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8753;

    // 0x141c977c4: sub rcx, rdx
    rcx = t184;

    // 0x141c977cb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v8779;

    // 0x141c977d2: sub r9, rdx
    r9 = t185;

    // 0x141c977d5: sub r9, rcx
    r9 = v11365;

    // 0x141c977d8: mov rax, r9
    rax = v11373;

    // 0x141c977db: imul rax, rsi
    rax = t186;

    // 0x141c977df: add rcx, rax
    rcx = v11383;

    // 0x141c977e2: sub r9, rax
    r9 = t187;

    // 0x141c977e5: mov rax, rdx
    rax = v11349;

    // 0x141c977e8: add rax, rcx
    rax = t188;

    // 0x141c977eb: neg rcx
    rcx = t189;

    // 0x141c977ee: imul rcx, r8
    rcx = v11413;

    // 0x141c977f2: add rax, rcx
    rax = t190;

    // 0x141c977f5: sub r9, rcx
    r9 = t191;

    // 0x141c977fc: add r9, rax
    r9 = v11425;

    // 0x141c977ff: mov rcx, r12
    rcx = v9121;

    // 0x141c97802: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8792;

    // 0x141c97809: or rcx, rdi
    rcx = v11455;

    // 0x141c9780c: lea rax, [r12 + rdi]
    rax = v11455;

    // 0x141c97810: mov rdx, rax
    rdx = v11464;

    // 0x141c97820: mov rsi, rdi
    rsi = v11455;

    // 0x141c97823: and rsi, rcx
    rsi = t192;

    // 0x141c97826: and rdx, rcx
    rdx = t193;

    // 0x141c97829: mov r8, rdi
    r8 = v11455;

    // 0x141c9782c: shr r8, 0x2a
    r8 = t194;

    // 0x141c97830: mov r14, r12
    r14 = v9121;

    // 0x141c9783a: or ebx, r8d
    rbx = t195;

    // 0x141c97840: adc r14d, r8d
    r14 = t196;

    // 0x141c97849: sbb r14d, ebx
    r14 = t197;

    // 0x141c97856: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7892;

    // 0x141c9785d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9278;

    // 0x141c97865: shl r14, 0x2a
    r14 = t198;

    // 0x141c97869: or r14, rax
    r14 = v11580;

    // 0x141c97873: mov rcx, r12
    rcx = v9121;

    // 0x141c97878: or eax, edi
    rax = t199;

    // 0x141c9787a: add r12d, edi
    r12 = t200;

    // 0x141c9787d: mov r8, rcx
    r8 = v11605;

    // 0x141c97880: mov esi, r12d
    rsi = t200;

    // 0x141c97886: mov rax, qword ptr [rbp - 0x20]
    rax = v8766;

    // 0x141c9788a: sub rax, r14
    rax = t201;

    // 0x141c97891: or r11, r13
    r11 = v11157;

    // 0x141c9789b: or r11, r10
    r11 = t202;

    // 0x141c9789e: imul r11, rax
    r11 = t203;

    // 0x141c978b0: and esi, edx
    rsi = t204;

    // 0x141c978b5: mov rax, rdi
    rax = v11455;

    // 0x141c978b8: mov rcx, rdi
    rcx = v11455;

    // 0x141c978bb: shr rax, 0x1a
    rax = t205;

    // 0x141c978bf: mov r11, r8
    r11 = v11626;

    // 0x141c978c2: mov r14, r8
    r14 = v11626;

    // 0x141c978cf: lea r8d, [r11 + rax]
    r8 = t206;

    // 0x141c978d3: or r11d, eax
    r11 = t207;

    // 0x141c978da: seta dil
    rdi = t208;

    // 0x141c978e3: seta bl
    rbx = t209;

    // 0x141c978e6: add r8d, edi
    r8 = t210;

    // 0x141c978e9: mov esi, r8d
    rsi = t210;

    // 0x141c978ec: and esi, edx
    rsi = t211;

    // 0x141c978ee: sub r8d, r11d
    r8 = t212;

    // 0x141c978f1: sub r8d, ebx
    r8 = t213;

    // 0x141c978f4: and edx, r8d
    rdx = t214;

    // 0x141c978f7: shl r8, 0x1a
    r8 = t215;

    // 0x141c978fb: or r12, r8
    r12 = v11846;

    // 0x141c97902: mov r8, rcx
    r8 = v11727;

    // 0x141c97905: shr r8, 0x34
    r8 = t216;

    // 0x141c9790c: or r13d, r8d
    r13 = t217;

    // 0x141c97914: seta cl
    rcx = t218;

    // 0x141c97917: add eax, edi
    rax = t219;

    // 0x141c97921: sete r10b
    r10 = t220;

    // 0x141c97925: and r10d, edi
    r10 = t221;

    // 0x141c97928: or r10d, ecx
    r10 = t222;

    // 0x141c9792f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7132;

    // 0x141c97936: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11062;

    // 0x141c97941: seta al
    rax = t223;

    // 0x141c97948: mov r15, rcx
    r15 = v11959;

    // 0x141c9794b: add r11d, ebx
    r11 = t224;

    // 0x141c9794e: neg r11d
    r11 = t225;

    // 0x141c9795a: sete cl
    rcx = t226;

    // 0x141c9795d: and ecx, ebx
    rcx = t227;

    // 0x141c9795f: or ecx, eax
    rcx = t228;

    // 0x141c97961: add ecx, r13d
    rcx = t229;

    // 0x141c97964: add r14d, r8d
    r14 = t230;

    // 0x141c97967: add r14d, r10d
    r14 = t231;

    // 0x141c9796a: sub r14d, ecx
    r14 = t232;

    // 0x141c97977: and rax, r12
    rax = t233;

    // 0x141c9797a: shl r14, 0x34
    r14 = t234;

    // 0x141c9797e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v11587;

    // 0x141c97985: sub rax, rbx
    rax = t235;

    // 0x141c97988: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11684;

    // 0x141c9798c: sub rax, rsi
    rax = t236;

    // 0x141c9798f: add rax, r14
    rax = t237;

    // 0x141c97992: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11640;

    // 0x141c97996: sub rdx, rsi
    rdx = t238;

    // 0x141c97999: lea rcx, [rsi + rbx]
    rcx = t239;

    // 0x141c9799d: mov r12, qword ptr [rbp - 0x50]
    r12 = v11267;

    // 0x141c979a1: imul rax, r12
    rax = v12122;

    // 0x141c979a5: add rcx, rax
    rcx = t240;

    // 0x141c979a8: sub rdx, rax
    rdx = t241;

    // 0x141c979ab: mov r13, qword ptr [rbp - 0x48]
    r13 = v11307;

    // 0x141c979b3: add rdx, rcx
    rdx = v12148;

    // 0x141c979c7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8179;

    // 0x141c979ce: imul rax, rcx
    rax = t242;

    // 0x141c979d2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7930;

    // 0x141c979d9: sub rcx, rsi
    rcx = v12191;

    // 0x141c979dc: mov r10, qword ptr [rbp - 0x38]
    r10 = v9857;

    // 0x141c979e0: imul rcx, r10
    rcx = v12199;

    // 0x141c979f2: add rsi, rcx
    rsi = v12209;

    // 0x141c979f5: sub rax, rsi
    rax = t243;

    // 0x141c979f8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10033;

    // 0x141c979fc: imul rax, rdi
    rax = t244;

    // 0x141c97a00: add rsi, rax
    rsi = t245;

    // 0x141c97a03: add rax, rcx
    rax = t246;

    // 0x141c97a06: sub rdx, rax
    rdx = t247;

    // 0x141c97a09: imul rdx, r12
    rdx = v12257;

    // 0x141c97a0d: add rdx, rsi
    rdx = t248;

    // 0x141c97a10: mov rax, qword ptr [rbp - 0x98]
    rax = v9198;

    // 0x141c97a17: sub rax, rdx
    rax = t249;

    // 0x141c97a1e: add rax, rdx
    rax = v12269;

    // 0x141c97a32: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8779;

    // 0x141c97a39: imul rax, rcx
    rax = t250;

    // 0x141c97a3d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8822;

    // 0x141c97a44: sub rcx, rdx
    rcx = v12312;

    // 0x141c97a47: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11659;

    // 0x141c97a4e: imul r8, rcx
    r8 = v12320;

    // 0x141c97a52: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7387;

    // 0x141c97a59: sub rsi, rdx
    rsi = v12334;

    // 0x141c97a5c: add rdx, r8
    rdx = v12330;

    // 0x141c97a5f: sub rax, rdx
    rax = t251;

    // 0x141c97a62: imul rax, rdi
    rax = t252;

    // 0x141c97a66: sub rsi, rax
    rsi = t253;

    // 0x141c97a69: sub rsi, r8
    rsi = t254;

    // 0x141c97a6c: add r8, rax
    r8 = t255;

    // 0x141c97a6f: sub rcx, r8
    rcx = t256;

    // 0x141c97a72: add rax, rdx
    rax = t257;

    // 0x141c97a75: imul rsi, r12
    rsi = v12372;

    // 0x141c97a79: sub rcx, rsi
    rcx = t258;

    // 0x141c97a7c: add rax, rsi
    rax = t259;

    // 0x141c97a83: add rax, rcx
    rax = v12416;

    // 0x141c97a97: mov r8, qword ptr [rbp - 0x30]
    r8 = v9638;

    // 0x141c97aa9: add r9, rax
    r9 = v12455;

    // 0x141c97aac: mov rsi, r10
    rsi = v12207;

    // 0x141c97aaf: imul r9, r10
    r9 = v12457;

    // 0x141c97ac3: imul r10, rdi
    r10 = t260;

    // 0x141c97ac7: sub rax, r10
    rax = t261;

    // 0x141c97ad4: add rcx, rax
    rcx = t262;

    // 0x141c97ad7: mov rdx, qword ptr [rbp - 8]
    rdx = v10326;

    // 0x141c97adb: imul rcx, rdx
    rcx = v12503;

    // 0x141c97ae2: or rdx, rdi
    rdx = t263;

    // 0x141c97ae5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8792;

    // 0x141c97aec: sub rsi, rbx
    rsi = t264;

    // 0x141c97aef: or rdx, r13
    rdx = v12524;

    // 0x141c97af2: or rdx, r8
    rdx = v12541;

    // 0x141c97af5: mov r11, qword ptr [rbp - 0x40]
    r11 = v10478;

    // 0x141c97af9: or rdx, r11
    rdx = v12548;

    // 0x141c97afc: imul rdx, rsi
    rdx = t265;

    // 0x141c97b00: add rdx, rbx
    rdx = t266;

    // 0x141c97b0a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8805;

    // 0x141c97b11: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v10867;

    // 0x141c97b18: sub rsi, rbx
    rsi = v12587;

    // 0x141c97b1f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11109;

    // 0x141c97b23: sub rdi, rbx
    rdi = v12603;

    // 0x141c97b26: sub rdi, rsi
    rdi = v12605;

    // 0x141c97b36: imul rdi, qword ptr [rbp - 0x68]
    rdi = t267;

    // 0x141c97b3b: lea rdx, [rsi + rdi]
    rdx = v12631;

    // 0x141c97b3f: mov r14, rdi
    r14 = v12631;

    // 0x141c97b42: mov rdi, rsi
    rdi = v12599;

    // 0x141c97b45: lea rsi, [rdx + rbx]
    rsi = v12635;

    // 0x141c97b49: neg rdx
    rdx = t268;

    // 0x141c97b4c: imul rdx, r12
    rdx = v12643;

    // 0x141c97b50: mov r12, qword ptr [rbp - 0x58]
    r12 = v11131;

    // 0x141c97b54: sub r12, rbx
    r12 = v12655;

    // 0x141c97b57: sub r12, rdi
    r12 = v12657;

    // 0x141c97b5a: sub r12, r14
    r12 = t269;

    // 0x141c97b5d: add rsi, rdx
    rsi = t270;

    // 0x141c97b60: sub r12, rdx
    r12 = t271;

    // 0x141c97b6d: add r12, rdx
    r12 = t272;

    // 0x141c97b74: add r12, rsi
    r12 = v12681;

    // 0x141c97b8f: add rdx, qword ptr [rbp - 0x90]
    rdx = t273;

    // 0x141c97b9d: sub rax, rcx
    rax = t274;

    // 0x141c97baa: add rdx, rax
    rdx = t275;

    // 0x141c97bb1: sub rax, rdx
    rax = v12759;

    // 0x141c97bbe: add rsi, rax
    rsi = t276;

    // 0x141c97bd4: sub rax, rsi
    rax = v12781;

    // 0x141c97bd7: add rax, rdi
    rax = t277;

    // 0x141c97bdf: add r8, qword ptr [rbp - 0xd8]
    r8 = v7251;

    // 0x141c97be9: add r8, r10
    r8 = t278;

    // 0x141c97bec: add r8, rcx
    r8 = t279;

    // 0x141c97bef: add r8, rdx
    r8 = v12853;

    // 0x141c97bf2: add r8, rsi
    r8 = v12861;

    // 0x141c97bf5: add r8, rax
    r8 = v12869;

    // 0x141c97c02: add rax, r8
    rax = t280;

    // 0x141c97c05: add rax, qword ptr [rbp - 0x10]
    rax = t281;

    // 0x141c97c09: mov r12, r15
    r12 = v11998;

    // 0x141c97c13: pop rbp
    rbp = v7142;

    // 0x140472908: mov rsp, r12
    rsp = v12903;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11339;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11445;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12170;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12291;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12428;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12568;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12711;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12937;

    // 0x14014ff7b: mov rax, rcx
    rax = v12931;

    // 0x14014ff88: mov r10, rsi
    r10 = v13065;

    // 0x14014ff8b: imul r10, r8
    r10 = t282;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13073;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t283;

    // 0x14014ff96: mov rcx, r10
    rcx = v13073;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t284;

    // 0x14014ff9d: shr rbx, cl
    rbx = t285;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12987;

    // 0x14014ffa3: xor rbx, r10
    rbx = t286;

    // 0x14014ffa6: imul rbx, r8
    rbx = t287;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t288;

    // 0x14014ffad: shl rax, 0x30
    rax = t289;

    // 0x14014ffb1: or rax, r9
    rax = t290;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t291;

    // 0x14014ffc9: neg rcx
    rcx = t292;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t293;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t294;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t295;

    // 0x14014fff8: imul rdx, rbx
    rdx = t296;

    // 0x140150003: sub r9, rdx
    r9 = t297;

    // 0x140150006: mov rdx, rax
    rdx = v13129;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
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
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140390fd4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142326e1d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142326e2b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142326e40: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1428bc31d: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428bc377: cmp r10, rax
    *(bytes<0>*)<sym> = 0x21ff013ee7c10772;

    // 0x1428bc38a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7a6ccaca87c0f872;

    // 0x1428bc39e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7a6ccaca87c0f871;

    // 0x1428bc3a9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2871;

    // 0x1428bc3b7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2832;

    // 0x1428bc3be: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2953;

    // 0x1428bc3dc: cmp r10, rax
    *(bytes<0>*)<sym> = 0xcb0ba81bfdd71780;

    // 0x1428bc3e3: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2998;

    // 0x1428bc42f: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3094;

    // 0x1428bc433: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x1428bc452: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1428bc483: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3217;

    // 0x1428bc4ad: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3254;

    // 0x1428bc4cd: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1428bc571: cmp r15, rcx
    *(bytes<0>*)<sym> = v3331;

    // 0x1428bc578: cmp r9, rcx
    *(bytes<0>*)<sym> = v3362;

    // 0x1428bc589: cmp r12, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428bc5a4: cmp rbx, r10
    *(bytes<0>*)<sym> = v3497;

    // 0x1428bc5ae: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3624;

    // 0x1428bc5b6: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t382;
    *(uint8_t*)0x7fff001fee06 = t383;
    *(uint8_t*)0x7fff001fee05 = t384;
    *(uint8_t*)0x7fff001fee04 = t385;
    *(uint8_t*)0x7fff001fee03 = t386;
    *(uint8_t*)0x7fff001fee02 = t387;
    *(uint8_t*)0x7fff001fee01 = t388;
    *(uint64_t*)0x7fff001fee00 = v3637;

    // 0x1428bc5c5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t389;
    *(uint8_t*)0x7fff001fed6e = t390;
    *(uint8_t*)0x7fff001fed6d = t391;
    *(uint8_t*)0x7fff001fed6c = t392;
    *(uint8_t*)0x7fff001fed6b = t393;
    *(uint8_t*)0x7fff001fed6a = t394;
    *(uint8_t*)0x7fff001fed69 = t395;
    *(uint64_t*)0x7fff001fed68 = v3652;

    // 0x1428bc5d3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t396;
    *(uint8_t*)0x7fff001fed56 = t397;
    *(uint8_t*)0x7fff001fed55 = t398;
    *(uint8_t*)0x7fff001fed54 = t399;
    *(uint8_t*)0x7fff001fed53 = t400;
    *(uint8_t*)0x7fff001fed52 = t401;
    *(uint8_t*)0x7fff001fed51 = t402;
    *(uint64_t*)0x7fff001fed50 = v3665;

    // 0x1428bc5e1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t403;
    *(uint8_t*)0x7fff001fedce = t404;
    *(uint8_t*)0x7fff001fedcd = t405;
    *(uint8_t*)0x7fff001fedcc = t406;
    *(uint8_t*)0x7fff001fedcb = t407;
    *(uint8_t*)0x7fff001fedca = t408;
    *(uint8_t*)0x7fff001fedc9 = t409;
    *(uint64_t*)0x7fff001fedc8 = v3678;

    // 0x1428bc5ec: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t410;
    *(uint8_t*)0x7fff001fed66 = t411;
    *(uint8_t*)0x7fff001fed65 = t412;
    *(uint8_t*)0x7fff001fed64 = t413;
    *(uint8_t*)0x7fff001fed63 = t414;
    *(uint8_t*)0x7fff001fed62 = t415;
    *(uint8_t*)0x7fff001fed61 = t416;
    *(uint64_t*)0x7fff001fed60 = v3691;

    // 0x1428bc5fa: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t417;
    *(uint8_t*)0x7fff001fed3e = t418;
    *(uint8_t*)0x7fff001fed3d = t419;
    *(uint8_t*)0x7fff001fed3c = t420;
    *(uint8_t*)0x7fff001fed3b = t421;
    *(uint8_t*)0x7fff001fed3a = t422;
    *(uint8_t*)0x7fff001fed39 = t423;
    *(uint64_t*)0x7fff001fed38 = v3704;

    // 0x1428bc608: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v3717;

    // 0x1428bc621: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3734;

    // 0x1428bc648: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3782;

    // 0x1428bc67b: mov qword ptr [r8 + rcx], rax
    *(uint64_t*)0x7fff001fed30 = v3840;

    // 0x1428bc726: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3863;

    // 0x1428bc785: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4161;

    // 0x1428bc7a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428bc8ac: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v4505;

    // 0x1428bc964: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t424;
    *(uint8_t*)0x7fff001fed9e = t425;
    *(uint8_t*)0x7fff001fed9d = t426;
    *(uint8_t*)0x7fff001fed9c = t427;
    *(uint8_t*)0x7fff001fed9b = t428;
    *(uint8_t*)0x7fff001fed9a = t429;
    *(uint8_t*)0x7fff001fed99 = t430;
    *(uint64_t*)0x7fff001fed98 = v3650;

    // 0x1428bc9af: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v4803;

    // 0x1428bc9d7: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4846;

    // 0x1428bca0d: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t431;
    *(uint8_t*)0x7fff001fed76 = t432;
    *(uint8_t*)0x7fff001fed75 = t433;
    *(uint8_t*)0x7fff001fed74 = t434;
    *(uint8_t*)0x7fff001fed73 = t435;
    *(uint8_t*)0x7fff001fed72 = t436;
    *(uint8_t*)0x7fff001fed71 = t437;
    *(uint64_t*)0x7fff001fed70 = v4917;

    // 0x1428bcaf2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5183;

    // 0x1428bcafd: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5200;

    // 0x1428bcb46: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5287;

    // 0x1428bcc44: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v5311;

    // 0x1428bccb3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x35aeb300bcdc33c7;

    // 0x1428bccee: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5792;

    // 0x1428bcd2c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5884;

    // 0x1428bcd55: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v5945;

    // 0x1428bcdab: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6057;

    // 0x1428bcdaf: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5633;

    // 0x1428bcdc7: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v5892;

    // 0x1428bcdcb: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v6031;

    // 0x1428bcde0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6148;

    // 0x1428bcdee: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v6172;

    // 0x1428bce0f: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6205;

    // 0x1428bce4c: or ebx, r9d
    *(bytes<0>*)<sym> = t452;

    // 0x1428bce4f: cmp rsi, r8
    *(bytes<0>*)<sym> = v6258;

    // 0x1428bce52: adc r10d, r9d
    *(bytes<0>*)<sym> = t453;

    // 0x1428bce58: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6258;

    // 0x1428bce5b: sbb r10d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x1428bce97: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t455;
    *(uint8_t*)0x7fff001fef2e = t456;
    *(uint8_t*)0x7fff001fef2d = t457;
    *(uint8_t*)0x7fff001fef2c = t458;
    *(uint8_t*)0x7fff001fef2b = t459;
    *(uint8_t*)0x7fff001fef2a = t460;
    *(uint8_t*)0x7fff001fef29 = t461;
    *(uint64_t*)0x7fff001fef28 = v6401;

    // 0x1428bcfb5: mov qword ptr [rdi + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v6653;

    // 0x1428bd02d: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v6788;

    // 0x1428bd04a: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
    *(uint64_t*)0x7fff001fefb0 = v6823;

    // 0x1428bd08c: mov qword ptr [rbx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6906;

    // 0x1428bd0bf: mov qword ptr [rbx + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v6959;

    // 0x141c96abe: push rbp
    *(uint8_t*)0x7fff001fee37 = t476;
    *(uint8_t*)0x7fff001fee36 = t477;
    *(uint8_t*)0x7fff001fee35 = t478;
    *(uint8_t*)0x7fff001fee34 = t479;
    *(uint8_t*)0x7fff001fee33 = t480;
    *(uint8_t*)0x7fff001fee32 = t481;
    *(uint8_t*)0x7fff001fee31 = t482;
    *(uint64_t*)0x7fff001fee30 = v7142;

    // 0x141c96afa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x545248ddd4c5a43e;

    // 0x141c96b33: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v7253;

    // 0x141c96b64: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xeb4849657723ed32;

    // 0x141c96b78: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xe497e6f62ee7fc6;

    // 0x141c96b8c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xe497e6f62ee7fc5;

    // 0x141c96b9f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7370;

    // 0x141c96bb0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v7387;

    // 0x141c96bd1: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v7417;

    // 0x141c96c22: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v7251;

    // 0x141c96c43: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7567;

    // 0x141c96c97: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7345;

    // 0x141c96ca9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7561;

    // 0x141c96cb0: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7726;

    // 0x141c96ce8: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7241;

    // 0x141c96d3d: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v7892;

    // 0x141c96d80: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v7173;

    // 0x141c96df9: cmp rdx, r8
    *(bytes<0>*)<sym> = t483;

    // 0x141c96dfc: adc r11d, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x141c96e02: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96e0f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t485;
    *(uint8_t*)0x7fff001fed3e = t486;
    *(uint8_t*)0x7fff001fed3d = t487;
    *(uint8_t*)0x7fff001fed3c = t488;
    *(uint8_t*)0x7fff001fed3b = t489;
    *(uint8_t*)0x7fff001fed3a = t490;
    *(uint8_t*)0x7fff001fed39 = t491;
    *(uint64_t*)0x7fff001fed38 = v8179;

    // 0x141c96e30: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v8216;

    // 0x141c96e44: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8237;

    // 0x141c96e4f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t492;
    *(uint8_t*)0x7fff001fedd6 = t493;
    *(uint8_t*)0x7fff001fedd5 = t494;
    *(uint8_t*)0x7fff001fedd4 = t495;
    *(uint8_t*)0x7fff001fedd3 = t496;
    *(uint8_t*)0x7fff001fedd2 = t497;
    *(uint8_t*)0x7fff001fedd1 = t498;
    *(uint64_t*)0x7fff001fedd0 = v8264;

    // 0x141c96e6e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t499;
    *(uint8_t*)0x7fff001fee2e = t500;
    *(uint8_t*)0x7fff001fee2d = t501;
    *(uint8_t*)0x7fff001fee2c = t502;
    *(uint8_t*)0x7fff001fee2b = t503;
    *(uint8_t*)0x7fff001fee2a = t504;
    *(uint8_t*)0x7fff001fee29 = t505;
    *(uint64_t*)0x7fff001fee28 = v7911;

    // 0x141c96e7b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7930;

    // 0x141c96e96: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v7132;

    // 0x141c96ea4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8386;

    // 0x141c96eda: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8451;

    // 0x141c96ee4: lea r14d, [rsi + r15]
    *(bytes<0>*)<sym> = t506;

    // 0x141c96eeb: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t507;
    *(uint8_t*)0x7fff001fedee = t508;
    *(uint8_t*)0x7fff001feded = t509;
    *(uint8_t*)0x7fff001fedec = t510;
    *(uint8_t*)0x7fff001fedeb = t511;
    *(uint8_t*)0x7fff001fedea = t512;
    *(uint8_t*)0x7fff001fede9 = t513;
    *(uint64_t*)0x7fff001fede8 = v7973;

    // 0x141c96efc: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t514;
    *(uint8_t*)0x7fff001fedde = t515;
    *(uint8_t*)0x7fff001feddd = t516;
    *(uint8_t*)0x7fff001feddc = t517;
    *(uint8_t*)0x7fff001feddb = t518;
    *(uint8_t*)0x7fff001fedda = t519;
    *(uint8_t*)0x7fff001fedd9 = t520;
    *(uint64_t*)0x7fff001fedd8 = v8515;

    // 0x141c96f06: mov edx, r15d
    *(bytes<0>*)<sym> = t506;

    // 0x141c96f09: and edx, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x141c96f0c: and eax, r10d
    *(bytes<0>*)<sym> = t522;

    // 0x141c96f0f: and r14d, r10d
    *(bytes<0>*)<sym> = t522;

    // 0x141c96f19: mov r12d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x141c96f1c: and r12d, r10d
    *(bytes<0>*)<sym> = t524;

    // 0x141c96f1f: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = t525;
    *(uint8_t*)0x7fff001fede2 = t526;
    *(uint8_t*)0x7fff001fede1 = t527;
    *(uint32_t*)0x7fff001fede0 = v8571;

    // 0x141c96f26: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96f2c: add esi, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x141c96f31: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96f46: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8642;

    // 0x141c96f70: cmp qword ptr [rbp - 0x20], r10
    *(bytes<0>*)<sym> = v8386;

    // 0x141c96f82: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0xc9;
    *(uint8_t*)0x7fff001fed66 = 0x3f;
    *(uint8_t*)0x7fff001fed65 = 0x90;
    *(uint8_t*)0x7fff001fed64 = 0x23;
    *(uint8_t*)0x7fff001fed63 = 0x2c;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0xf8;
    *(uint64_t*)0x7fff001fed60 = v8714;

    // 0x141c96f8d: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t528;
    *(uint8_t*)0x7fff001fedc6 = t529;
    *(uint8_t*)0x7fff001fedc5 = t530;
    *(uint8_t*)0x7fff001fedc4 = t531;
    *(uint8_t*)0x7fff001fedc3 = t532;
    *(uint8_t*)0x7fff001fedc2 = t533;
    *(uint8_t*)0x7fff001fedc1 = t534;
    *(uint64_t*)0x7fff001fedc0 = v8727;

    // 0x141c96f95: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t535;
    *(uint8_t*)0x7fff001fedae = t536;
    *(uint8_t*)0x7fff001fedad = t537;
    *(uint8_t*)0x7fff001fedac = t538;
    *(uint8_t*)0x7fff001fedab = t539;
    *(uint8_t*)0x7fff001fedaa = t540;
    *(uint8_t*)0x7fff001feda9 = t541;
    *(uint64_t*)0x7fff001feda8 = v8740;

    // 0x141c96fa3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t542;
    *(uint8_t*)0x7fff001fedb6 = t543;
    *(uint8_t*)0x7fff001fedb5 = t544;
    *(uint8_t*)0x7fff001fedb4 = t545;
    *(uint8_t*)0x7fff001fedb3 = t546;
    *(uint8_t*)0x7fff001fedb2 = t547;
    *(uint8_t*)0x7fff001fedb1 = t548;
    *(uint64_t*)0x7fff001fedb0 = v8753;

    // 0x141c96fae: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t549;
    *(uint8_t*)0x7fff001fee16 = t550;
    *(uint8_t*)0x7fff001fee15 = t551;
    *(uint8_t*)0x7fff001fee14 = t552;
    *(uint8_t*)0x7fff001fee13 = t553;
    *(uint8_t*)0x7fff001fee12 = t554;
    *(uint8_t*)0x7fff001fee11 = t555;
    *(uint64_t*)0x7fff001fee10 = v8766;

    // 0x141c96fb9: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t556;
    *(uint8_t*)0x7fff001fed6e = t557;
    *(uint8_t*)0x7fff001fed6d = t558;
    *(uint8_t*)0x7fff001fed6c = t559;
    *(uint8_t*)0x7fff001fed6b = t560;
    *(uint8_t*)0x7fff001fed6a = t561;
    *(uint8_t*)0x7fff001fed69 = t562;
    *(uint64_t*)0x7fff001fed68 = v8779;

    // 0x141c96fc7: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t563;
    *(uint8_t*)0x7fff001fed86 = t564;
    *(uint8_t*)0x7fff001fed85 = t565;
    *(uint8_t*)0x7fff001fed84 = t566;
    *(uint8_t*)0x7fff001fed83 = t567;
    *(uint8_t*)0x7fff001fed82 = t568;
    *(uint8_t*)0x7fff001fed81 = t569;
    *(uint64_t*)0x7fff001fed80 = v8792;

    // 0x141c96fd5: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t570;
    *(uint8_t*)0x7fff001fed36 = t571;
    *(uint8_t*)0x7fff001fed35 = t572;
    *(uint8_t*)0x7fff001fed34 = t573;
    *(uint8_t*)0x7fff001fed33 = t574;
    *(uint8_t*)0x7fff001fed32 = t575;
    *(uint8_t*)0x7fff001fed31 = t576;
    *(uint64_t*)0x7fff001fed30 = v8805;

    // 0x141c96fee: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8822;

    // 0x141c97001: cmp r13, r10
    *(bytes<0>*)<sym> = v8469;

    // 0x141c97019: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001ff02f = 0xff;
    *(uint8_t*)0x7fff001ff02e = 0xff;
    *(uint8_t*)0x7fff001ff02d = 0xff;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0xff;
    *(uint8_t*)0x7fff001ff02a = 0x67;
    *(uint8_t*)0x7fff001ff029 = 0x69;
    *(uint64_t*)0x7fff001ff028 = v8887;

    // 0x141c97069: and r9d, edi
    *(bytes<0>*)<sym> = t577;

    // 0x141c9706e: and esi, edi
    *(bytes<0>*)<sym> = t577;

    // 0x141c97077: cmp dword ptr [rbp - 0x50], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97081: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97090: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970a8: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970cf: movzx eax, al
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x141c970d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t580;
    *(uint8_t*)0x7fff001fed9e = t581;
    *(uint8_t*)0x7fff001fed9d = t582;
    *(uint8_t*)0x7fff001fed9c = t583;
    *(uint8_t*)0x7fff001fed9b = t584;
    *(uint8_t*)0x7fff001fed9a = t585;
    *(uint8_t*)0x7fff001fed99 = t586;
    *(uint64_t*)0x7fff001fed98 = v9198;

    // 0x141c97117: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t587;
    *(uint8_t*)0x7fff001fedbe = t588;
    *(uint8_t*)0x7fff001fedbd = t589;
    *(uint8_t*)0x7fff001fedbc = t590;
    *(uint8_t*)0x7fff001fedbb = t591;
    *(uint8_t*)0x7fff001fedba = t592;
    *(uint8_t*)0x7fff001fedb9 = t593;
    *(uint64_t*)0x7fff001fedb8 = v9278;

    // 0x141c9723d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8c843a93de44c8fa;

    // 0x141c9724d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9638;

    // 0x141c97311: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9857;

    // 0x141c97370: cmp r9, rcx
    *(bytes<0>*)<sym> = t594;

    // 0x141c9737a: movzx edi, r8b
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x141c973a3: and r11d, edi
    *(bytes<0>*)<sym> = t597;

    // 0x141c973a6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t598;
    *(uint8_t*)0x7fff001fee0e = t599;
    *(uint8_t*)0x7fff001fee0d = t600;
    *(uint8_t*)0x7fff001fee0c = t601;
    *(uint8_t*)0x7fff001fee0b = t602;
    *(uint8_t*)0x7fff001fee0a = t603;
    *(uint8_t*)0x7fff001fee09 = t604;
    *(uint64_t*)0x7fff001fee08 = v10033;

    // 0x141c973b4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t605;
    *(uint8_t*)0x7fff001feda6 = t606;
    *(uint8_t*)0x7fff001feda5 = t607;
    *(uint8_t*)0x7fff001feda4 = t608;
    *(uint8_t*)0x7fff001feda3 = t609;
    *(uint8_t*)0x7fff001feda2 = t610;
    *(uint8_t*)0x7fff001feda1 = t611;
    *(uint64_t*)0x7fff001feda0 = v10062;

    // 0x141c97497: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10326;

    // 0x141c974e4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x853864279fca2f3d;

    // 0x141c97516: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10478;

    // 0x141c97607: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10762;

    // 0x141c97651: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8ce0a8e94207ddea;

    // 0x141c97669: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10867;

    // 0x141c976f5: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10893;

    // 0x141c976fc: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t612;
    *(uint8_t*)0x7fff001fee26 = t613;
    *(uint8_t*)0x7fff001fee25 = t614;
    *(uint8_t*)0x7fff001fee24 = t615;
    *(uint8_t*)0x7fff001fee23 = t616;
    *(uint8_t*)0x7fff001fee22 = t617;
    *(uint8_t*)0x7fff001fee21 = t618;
    *(uint64_t*)0x7fff001fee20 = v11062;

    // 0x141c97725: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe6;
    *(uint8_t*)0x7fff001fedc6 = 0xe5;
    *(uint8_t*)0x7fff001fedc5 = 0x7d;
    *(uint8_t*)0x7fff001fedc4 = 0xd5;
    *(uint8_t*)0x7fff001fedc3 = 0x7;
    *(uint8_t*)0x7fff001fedc2 = 0xa6;
    *(uint8_t*)0x7fff001fedc1 = 0x56;
    *(uint64_t*)0x7fff001fedc0 = v11109;

    // 0x141c97739: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x4b;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0x4f;
    *(uint8_t*)0x7fff001feddc = 0x1d;
    *(uint8_t*)0x7fff001feddb = 0x43;
    *(uint8_t*)0x7fff001fedda = 0x1c;
    *(uint8_t*)0x7fff001fedd9 = 0xc7;
    *(uint64_t*)0x7fff001fedd8 = v11131;

    // 0x141c97762: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t619;
    *(uint8_t*)0x7fff001fedce = t620;
    *(uint8_t*)0x7fff001fedcd = t621;
    *(uint8_t*)0x7fff001fedcc = t622;
    *(uint8_t*)0x7fff001fedcb = t623;
    *(uint8_t*)0x7fff001fedca = t624;
    *(uint8_t*)0x7fff001fedc9 = t625;
    *(uint64_t*)0x7fff001fedc8 = v11159;

    // 0x141c97793: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11267;

    // 0x141c977b2: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11307;

    // 0x141c9783a: or ebx, r8d
    *(bytes<0>*)<sym> = t626;

    // 0x141c9783d: cmp rdx, rsi
    *(bytes<0>*)<sym> = t627;

    // 0x141c97840: adc r14d, r8d
    *(bytes<0>*)<sym> = t628;

    // 0x141c97846: cmp rdx, rax
    *(bytes<0>*)<sym> = v11487;

    // 0x141c97849: sbb r14d, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x141c97861: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = t630;
    *(uint8_t*)0x7fff001ff00e = t631;
    *(uint8_t*)0x7fff001ff00d = t632;
    *(uint8_t*)0x7fff001ff00c = t633;
    *(uint8_t*)0x7fff001ff00b = t634;
    *(uint8_t*)0x7fff001ff00a = t635;
    *(uint8_t*)0x7fff001ff009 = t636;
    *(uint64_t*)0x7fff001ff008 = v11567;

    // 0x141c9786c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t637;
    *(uint8_t*)0x7fff001fedae = t638;
    *(uint8_t*)0x7fff001fedad = t639;
    *(uint8_t*)0x7fff001fedac = t640;
    *(uint8_t*)0x7fff001fedab = t641;
    *(uint8_t*)0x7fff001fedaa = t642;
    *(uint8_t*)0x7fff001feda9 = t643;
    *(uint64_t*)0x7fff001feda8 = v11587;

    // 0x141c97878: or eax, edi
    *(bytes<0>*)<sym> = t644;

    // 0x141c9787a: add r12d, edi
    *(bytes<0>*)<sym> = t644;

    // 0x141c9788d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t645;
    *(uint8_t*)0x7fff001fee16 = t646;
    *(uint8_t*)0x7fff001fee15 = t647;
    *(uint8_t*)0x7fff001fee14 = t648;
    *(uint8_t*)0x7fff001fee13 = t649;
    *(uint8_t*)0x7fff001fee12 = t650;
    *(uint8_t*)0x7fff001fee11 = t651;
    *(uint64_t*)0x7fff001fee10 = v11640;

    // 0x141c97894: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11659;

    // 0x141c978a2: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t652;
    *(uint8_t*)0x7fff001fedb6 = t653;
    *(uint8_t*)0x7fff001fedb5 = t654;
    *(uint8_t*)0x7fff001fedb4 = t655;
    *(uint8_t*)0x7fff001fedb3 = t656;
    *(uint8_t*)0x7fff001fedb2 = t657;
    *(uint8_t*)0x7fff001fedb1 = t658;
    *(uint64_t*)0x7fff001fedb0 = v11684;

    // 0x141c978b0: and esi, edx
    *(bytes<0>*)<sym> = t659;

    // 0x141c978cf: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t660;

    // 0x141c978d3: or r11d, eax
    *(bytes<0>*)<sym> = t660;

    // 0x141c978d8: cmp ebx, esi
    *(bytes<0>*)<sym> = t661;

    // 0x141c978e0: cmp r12d, esi
    *(bytes<0>*)<sym> = t661;

    // 0x141c978e6: add r8d, edi
    *(bytes<0>*)<sym> = t662;

    // 0x141c978ec: and esi, edx
    *(bytes<0>*)<sym> = t663;

    // 0x141c978ee: sub r8d, r11d
    *(bytes<0>*)<sym> = t664;

    // 0x141c978f1: sub r8d, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x141c978f4: and edx, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x141c9790c: or r13d, r8d
    *(bytes<0>*)<sym> = t667;

    // 0x141c97911: cmp r10d, esi
    *(bytes<0>*)<sym> = t668;

    // 0x141c97917: add eax, edi
    *(bytes<0>*)<sym> = t669;

    // 0x141c9791c: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t670;

    // 0x141c97925: and r10d, edi
    *(bytes<0>*)<sym> = t671;

    // 0x141c97928: or r10d, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x141c9792d: cmp edx, esi
    *(bytes<0>*)<sym> = t673;

    // 0x141c9793a: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v11961;

    // 0x141c9793d: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t681;
    *(uint8_t*)0x7fff001fee4e = t682;
    *(uint8_t*)0x7fff001fee4d = t683;
    *(uint8_t*)0x7fff001fee4c = t684;
    *(uint8_t*)0x7fff001fee4b = t685;
    *(uint8_t*)0x7fff001fee4a = t686;
    *(uint8_t*)0x7fff001fee49 = t687;
    *(uint64_t*)0x7fff001fee48 = v11339;

    // 0x141c97944: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t688;
    *(uint8_t*)0x7fff001fee76 = t689;
    *(uint8_t*)0x7fff001fee75 = t690;
    *(uint8_t*)0x7fff001fee74 = t691;
    *(uint8_t*)0x7fff001fee73 = t692;
    *(uint8_t*)0x7fff001fee72 = t693;
    *(uint8_t*)0x7fff001fee71 = t694;
    *(uint64_t*)0x7fff001fee70 = v11445;

    // 0x141c9794b: add r11d, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x141c9794e: neg r11d
    *(bytes<0>*)<sym> = t696;

    // 0x141c97953: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t697;

    // 0x141c9795d: and ecx, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x141c9795f: or ecx, eax
    *(bytes<0>*)<sym> = t699;

    // 0x141c97961: add ecx, r13d
    *(bytes<0>*)<sym> = t700;

    // 0x141c97964: add r14d, r8d
    *(bytes<0>*)<sym> = t667;

    // 0x141c97967: add r14d, r10d
    *(bytes<0>*)<sym> = t701;

    // 0x141c9796a: sub r14d, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x141c979b6: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t703;
    *(uint8_t*)0x7fff001fef2e = t704;
    *(uint8_t*)0x7fff001fef2d = t705;
    *(uint8_t*)0x7fff001fef2c = t706;
    *(uint8_t*)0x7fff001fef2b = t707;
    *(uint8_t*)0x7fff001fef2a = t708;
    *(uint8_t*)0x7fff001fef29 = t709;
    *(uint64_t*)0x7fff001fef28 = v12170;

    // 0x141c97a21: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t710;
    *(uint8_t*)0x7fff001fef36 = t711;
    *(uint8_t*)0x7fff001fef35 = t712;
    *(uint8_t*)0x7fff001fef34 = t713;
    *(uint8_t*)0x7fff001fef33 = t714;
    *(uint8_t*)0x7fff001fef32 = t715;
    *(uint8_t*)0x7fff001fef31 = t716;
    *(uint64_t*)0x7fff001fef30 = v12291;

    // 0x141c97a86: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t717;
    *(uint8_t*)0x7fff001fef96 = t718;
    *(uint8_t*)0x7fff001fef95 = t719;
    *(uint8_t*)0x7fff001fef94 = t720;
    *(uint8_t*)0x7fff001fef93 = t721;
    *(uint8_t*)0x7fff001fef92 = t722;
    *(uint8_t*)0x7fff001fef91 = t723;
    *(uint64_t*)0x7fff001fef90 = v12428;

    // 0x141c97b03: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t724;
    *(uint8_t*)0x7fff001fef9e = t725;
    *(uint8_t*)0x7fff001fef9d = t726;
    *(uint8_t*)0x7fff001fef9c = t727;
    *(uint8_t*)0x7fff001fef9b = t728;
    *(uint8_t*)0x7fff001fef9a = t729;
    *(uint8_t*)0x7fff001fef99 = t730;
    *(uint64_t*)0x7fff001fef98 = v12568;

    // 0x141c97b77: mov qword ptr [r15 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t731;
    *(uint8_t*)0x7fff001fefb6 = t732;
    *(uint8_t*)0x7fff001fefb5 = t733;
    *(uint8_t*)0x7fff001fefb4 = t734;
    *(uint8_t*)0x7fff001fefb3 = t735;
    *(uint8_t*)0x7fff001fefb2 = t736;
    *(uint8_t*)0x7fff001fefb1 = t737;
    *(uint64_t*)0x7fff001fefb0 = v12711;

    // 0x141c97b96: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint8_t*)0x7fff001fefd9 = t744;
    *(uint64_t*)0x7fff001fefd8 = v12740;

    // 0x14047290b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x140472910;

    // 0x140472918: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x14047291c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t745;
    *(uint8_t*)0x7fff001feff6 = t746;
    *(uint8_t*)0x7fff001feff5 = t747;
    *(uint8_t*)0x7fff001feff4 = t748;
    *(uint8_t*)0x7fff001feff3 = t749;
    *(uint8_t*)0x7fff001feff2 = t750;
    *(uint8_t*)0x7fff001feff1 = t751;
    *(uint64_t*)0x7fff001feff0 = v12943;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t752;
    *(uint8_t*)0x7fff001fefee = t753;
    *(uint8_t*)0x7fff001fefed = t754;
    *(uint8_t*)0x7fff001fefec = t755;
    *(uint8_t*)0x7fff001fefeb = t756;
    *(uint8_t*)0x7fff001fefea = t757;
    *(uint8_t*)0x7fff001fefe9 = t758;
    *(uint64_t*)0x7fff001fefe8 = v12951;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t759;
    *(uint8_t*)0x7fff001fefe6 = t760;
    *(uint8_t*)0x7fff001fefe5 = t761;
    *(uint8_t*)0x7fff001fefe4 = t762;
    *(uint8_t*)0x7fff001fefe3 = t763;
    *(uint8_t*)0x7fff001fefe2 = t764;
    *(uint8_t*)0x7fff001fefe1 = t765;
    *(uint64_t*)0x7fff001fefe0 = v12983;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t766;
    *(uint8_t*)0x7fff001fefde = t767;
    *(uint8_t*)0x7fff001fefdd = t768;
    *(uint8_t*)0x7fff001fefdc = t769;
    *(uint8_t*)0x7fff001fefdb = t770;
    *(uint8_t*)0x7fff001fefda = t771;
    *(uint8_t*)0x7fff001fefd9 = t772;
    *(uint64_t*)0x7fff001fefd8 = v12981;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;
```

# Devirtualized pseudocode — chain driver_140391ab2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140391ab2` |
| seed | `0xc098927c3c2102d9` |
| insns_emulated | `4034` |
| expected_insns | `1541` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xab5bf1bd387514c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1459 |
| raw mem_writes | 6433 |
| stmts after lifting | 3164 |
| constant-only writes before fold | 1611 |
| constant-only writes after fold  | 1611 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 1056 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x16deeda1110273e8
   rcx = 0xd23b26e85f3c07b0
   rdx = 0xab5bf1bd387501f8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xab5bf1bd387514c2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3927)
    t2 = zext<?>(v3930)
    t3 = (v4271 - v4261)
    t4 = (v4281 + v4273)
    t5 = (v4308 >> 0x3a)
    t6 = (v4330 ^ v4328)
    t7 = (v4332 * v4328)
    t8 = (v4343 >> 0x3c)
    t9 = (v4352 >> 0x20)
   t10 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t11 = (v4381 ^ v4368)
   t12 = (v4383 * v4368)
   t13 = (v4394 >> 0x3c)
   t14 = (v4403 >> 0x20)
   t15 = (v4405 >> (zext<64>(extract<7:0>(v4396)) & 0x3f))
   t16 = (v4361 ^ v4339)
   t17 = (v4419 * v4328)
   t18 = (v4412 ^ v4390)
   t19 = (v4430 * v4368)
   t20 = (v4426 ^ v4437)
   t21 = (v4448 ^ v4441)
   t22 = (v4461 ^ v4457)
   t23 = (v4463 * v4457)
   t24 = (v4474 >> 0x3c)
   t25 = (v4483 >> 0x20)
   t26 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t27 = (v4492 ^ v4470)
   t28 = (v4499 * v4457)
   t29 = (v4506 ^ v4437)
   t30 = (v4517 ^ v4510)
   t31 = (v4519 | v4450)
   t32 = concat(0x0, ((v4708 == 1) ? 0x1 : 0x0))
   t33 = (v4714 ^ v4712)
   t34 = (v4716 * v4712)
   t35 = (v4727 >> 0x3c)
   t36 = (v4736 >> 0x20)
   t37 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t38 = (v4745 ^ v4723)
   t39 = (v4767 * v4712)
   t40 = (v4774 ^ v4437)
   t41 = concat(0x0, ((v4800 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4819)
   t43 = (v4820 * v4283)
   t44 = (v4833 + v4827)
   t45 = (v5782 ^ v5778)
   t46 = (v5784 * v5778)
   t47 = (v5795 >> 0x3c)
   t48 = (v5804 >> 0x20)
   t49 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
   t50 = (v5813 ^ v5791)
   t51 = (v5842 * v5778)
   t52 = (v5855 ^ v5853)
   t53 = (v5857 * v5853)
   t54 = (v5868 >> 0x3c)
   t55 = (v5877 >> 0x20)
   t56 = (v5879 >> (zext<64>(extract<7:0>(v5870)) & 0x3f))
   t57 = (v5886 ^ v5864)
   t58 = (v5893 * v5853)
   t59 = (v5849 ^ v5900)
   t60 = (v5913 ^ v5911)
   t61 = (v5917 * v5911)
   t62 = (v5928 >> 0x3c)
   t63 = (v5937 >> 0x20)
   t64 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
   t65 = (v5953 ^ v5904)
   t66 = (v5946 ^ v5924)
   t67 = (v5962 * v5911)
   t68 = (v5969 ^ v5900)
   t69 = (v5980 ^ v5973)
   t70 = (v5982 | v5955)
   t71 = (v5998 ^ v5996)
   t72 = (v6000 * v5996)
   t73 = (v6011 >> 0x3c)
   t74 = (v6020 >> 0x20)
   t75 = (v6022 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
   t76 = (v6029 ^ v6007)
   t77 = (v6036 * v5996)
   t78 = (v6043 ^ v5900)
   t79 = (v6054 ^ v6047)
   t80 = (v6056 | v5989)
   t81 = concat(0x0, ((v6118 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v6124)
   t83 = (v6147 ^ v6145)
   t84 = (v6149 * v6145)
   t85 = (v6160 >> 0x3c)
   t86 = (v6169 >> 0x20)
   t87 = (v6171 >> (zext<64>(extract<7:0>(v6162)) & 0x3f))
   t88 = (v6178 ^ v6156)
   t89 = (v6185 * v6145)
   t90 = (v6192 ^ v5900)
   t91 = (v6222 - v6214)
   t92 = (v6232 + v6224)
   t93 = (v6246 ^ v6242)
   t94 = (v6248 * v6242)
   t95 = (v6259 >> 0x3c)
   t96 = (v6268 >> 0x20)
   t97 = (v6270 >> (zext<64>(extract<7:0>(v6261)) & 0x3f))
   t98 = (v6234 * v6132)
   t99 = (v6284 + v6214)
  t100 = (v6277 ^ v6255)
  t101 = (v6296 * v6242)
  t102 = (v6309 ^ v6307)
  t103 = (v6311 * v6307)
  t104 = (v6322 >> 0x3c)
  t105 = (v6331 >> 0x20)
  t106 = (v6333 >> (zext<64>(extract<7:0>(v6324)) & 0x3f))
  t107 = (v6340 ^ v6318)
  t108 = (v6347 * v6307)
  t109 = (v6303 ^ v6354)
  t110 = (v6367 ^ v6365)
  t111 = (v6371 * v6365)
  t112 = (v6382 >> 0x3c)
  t113 = (v6391 >> 0x20)
  t114 = (v6393 >> (zext<64>(extract<7:0>(v6384)) & 0x3f))
  t115 = (v6407 ^ v6358)
  t116 = (v6400 ^ v6378)
  t117 = (v6416 * v6365)
  t118 = (v6423 ^ v6354)
  t119 = (v6434 ^ v6427)
  t120 = (v6436 | v6409)
  t121 = (v6452 ^ v6450)
  t122 = (v6454 * v6450)
  t123 = (v6465 >> 0x3c)
  t124 = (v6474 >> 0x20)
  t125 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
  t126 = (v6483 ^ v6461)
  t127 = (v6490 * v6450)
  t128 = (v6497 ^ v6354)
  t129 = (v6508 ^ v6501)
  t130 = (v6526 - v6288)
  t131 = (v6510 | v6443)
  t132 = concat(0x0, ((v6565 == 1) ? 0x1 : 0x0))
  t133 = (v6620 ^ v6618)
  t134 = (v6622 * v6618)
  t135 = (v6633 >> 0x3c)
  t136 = (v6642 >> 0x20)
  t137 = (v6644 >> (zext<64>(extract<7:0>(v6635)) & 0x3f))
  t138 = zext<?>(v6673)
  t139 = (v6651 ^ v6629)
  t140 = (v6694 * v6618)
  t141 = (v6701 ^ v6354)
  t142 = (v6723 - v6288)
  t143 = (v6725 - v6549)
  t144 = (v6783 + v6733)
  t145 = (v6785 * v6681)
  t146 = (v6549 + v7014)
  t147 = (v7029 + v6288)
  t148 = (v7039 - v7031)
  t149 = (v7135 - v6288)
  t150 = (v7142 - v6549)
  t151 = (v7150 - v7014)
  t152 = (v7174 + v7166)
  t153 = (v7277 - v6288)
  t154 = (v7295 - v6549)
  t155 = (v7303 - v7014)
  t156 = (v7339 + v7331)
  t157 = (v7031 + v3328)
  t158 = (v7373 + v7365)
  t159 = (v7470 * v3341)
  t160 = (v7472 - v7463)
  t161 = (v7484 + v7463)
  t162 = zext<?>(v7500)
  t163 = zext<?>(v7503)
  t164 = zext<?>(v7511)
  t165 = zext<?>(v7520)
  t166 = zext<?>(v7525)
  t167 = zext<?>(v7533)
  t168 = zext<?>(v7542)
  t169 = zext<?>(v7551)
  t170 = zext<?>(v7560)
  t171 = (v7568 >> 0x19)
  t172 = (v7577 >> 0x18)
  t173 = zext<?>(v7586)
  t174 = concat(0x0, ((v7603 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, (((~(v7620) & ~(v7624)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7628)
  t177 = zext<?>(v7639)
  t178 = zext<?>(v7644)
  t179 = zext<?>(v7653)
  t180 = (v7654 << 0x19)
  t181 = (v7561 | v7664)
  t182 = zext<?>(v7680)
  t183 = zext<?>(v7688)
  t184 = (v7696 >> 0x32)
  t185 = (v7705 >> 0x31)
  t186 = zext<?>(v7714)
  t187 = concat(0x0, ((v7734 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7738)
  t189 = concat(0x0, ((v7755 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7763)
  t191 = concat(0x0, (((~(v7780) & ~(v7784)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7805)
  t193 = zext<?>(v7813)
  t194 = concat(0x0, ((v7834 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7838)
  t196 = zext<?>(v7846)
  t197 = zext<?>(v7854)
  t198 = zext<?>(v7862)
  t199 = zext<?>(v7871)
  t200 = zext<?>(v7880)
  t201 = (v7881 << 0x32)
  t202 = (v7671 & v7896)
  t203 = (v7898 - v7488)
  t204 = (v7905 + v7889)
  t205 = (v7946 - v7488)
  t206 = (v7948 - v7942)
  t207 = (v7964 * v6125)
  t208 = (v7934 ^ v7498)
  t209 = (v7970 - v7488)
  t210 = (v7977 - v7942)
  t211 = (v7985 - v7966)
  t212 = (v7488 + v7942)
  t213 = (v7966 + v8001)
  t214 = (v8005 + v8007)
  t215 = (v7956 - v8007)
  t216 = (v8025 - v7488)
  t217 = (v8027 + v8037)
  t218 = (v8046 - v7942)
  t219 = (v8054 - v7966)
  t220 = (v8062 - v8001)
  t221 = (v8078 * v6674)
  t222 = (v8070 - v8080)
  t223 = (v8092 + v8084)
  t224 = (v8009 + v8080)
  t225 = (v8017 - v8080)
  t226 = (v8271 - v8264)
  t227 = (v8264 + v8292)
  t228 = (v8829 - v8296)
  t229 = (v8851 + v8844)
  t230 = (v8292 + v8869)
  t231 = (v8881 - v8873)
  t232 = (v8891 | v8893)
  t233 = (v8895 | v8902)
  t234 = (v8904 * v8883)
  t235 = (v8917 >> 0x27)
  t236 = zext<?>(v8926)
  t237 = zext<?>(v8929)
  t238 = (0xffffffffffffffff + v8915)
  t239 = (v8937 & v8939)
  t240 = concat(0x0, ((v8961 == 0) ? 0x1 : 0x0))
  t241 = zext<?>(v8965)
  t242 = (v8939 & v8915)
  t243 = zext<?>(v8991)
  t244 = zext<?>(v9000)
  t245 = (v9001 << 0x27)
  t246 = (v8974 - v8296)
  t247 = (v9016 + v9009)
  t248 = (v9024 - v8911)
  t249 = (v9032 - v8869)
  t250 = (v8869 + v8296)
  t251 = (v8883 - v8911)
  t252 = (v9048 + v8911)
  t253 = (v9207 - v9209)
  t254 = (v9211 - v9200)
  t255 = (v9227 + v9219)
  t256 = (v9253 | v8893)
  t257 = (v9271 | v9278)
  t258 = (v9280 * v9229)
  t259 = (v9287 + v9301)
  t260 = (v9375 | v8893)
  t261 = (v9377 | v9278)
  t262 = (v9409 * v9402)
  t263 = (v9415 + v9411)
  t264 = (v9417 * v9209)
  t265 = zext<?>(v9442)
  t266 = zext<?>(v9445)
  t267 = (v9446 + v9446)
  t268 = (v9440 + v9461)
  t269 = (v9463 - v9453)
  t270 = (v9465 & v9475)
  t271 = (v9484 >> 0x21)
  t272 = (v9493 >> 0x20)
  t273 = zext<?>(v9502)
  t274 = zext<?>(v9518)
  t275 = (v9467 & v9475)
  t276 = zext<?>(v9542)
  t277 = zext<?>(v9551)
  t278 = (v9552 << 0x21)
  t279 = (v9560 | v9527)
  t280 = (v9585 ^ v9440)
  t281 = (v9620 - v9618)
  t282 = (v9618 + v9634)
  t283 = (v9301 - v9649)
  t284 = (v9622 - v9634)
  t285 = (v9687 - v9672)
  t286 = (v9739 * v8893)
  t287 = (v9716 + v9747)
  t288 = (v9770 - v9751)
  t289 = (v9780 + v9772)
  t290 = (v9823 * v8893)
  t291 = (v9839 * v8893)
  t292 = (v9862 - v9649)
  t293 = (v9864 - v9672)
  t294 = (v9872 - v9825)
  t295 = (v9829 - v9847)
  t296 = (v9920 + v9928)
  t297 = (v9947 - v9567)
  t298 = (v9888 + v9907)
  t299 = (v9981 - v9968)
  t300 = (v9983 * v9957)
  t301 = (v9782 * v9957)
  t302 = (v9920 - v9932)
  t303 = (v10029 + v10021)
  t304 = (v10031 * v9957)
  t305 = (v9957 | v9796)
  t306 = (v10054 | v10061)
  t307 = (v10063 * v9949)
  t308 = (v9593 - v9567)
  t309 = (v9567 + v10070)
  t310 = (v10074 - v10070)
  t311 = (v9949 - v10070)
  t312 = (v10157 | v10061)
  t313 = (v10219 & v10217)
  t314 = (v10209 | v10221)
  t315 = (v10320 + v3432)
  t316 = (v10338 + v4023)
  t317 = concat(0xbd4f9e9a78008f, (0x12 | extract<7:0>(v10217)))
  t318 = (v10428 & 0xffffffffffffff00)
  t319 = zext<?>(v10438)
  t320 = (v10439 | v10430)
  t321 = (v10217 - v10441)
  t322 = (v10456 + v10441)
  t323 = -(v10481)
  t324 = (v10491 + v10481)
  t325 = (v10514 - v3393)
  t326 = (v10516 - v10524)
  t327 = (v10526 - v9634)
  t328 = (v10534 - v9825)
  t329 = (v10542 - v9903)
  t330 = (v10550 - v10002)
  t331 = (v10572 - v10002)
  t332 = (v10524 + v9649)
  t333 = (v10594 + v9968)
  t334 = (v10602 + v10002)
  t335 = (v10645 - v9751)
  t336 = (v10647 - v10655)
  t337 = (v10667 + v10665)
  t338 = (v9747 + v9718)
  t339 = (v10677 + v10655)
  t340 = (v10693 + v10685)
  t341 = (v10730 + v6196)
  t342 = (v10021 - v10763)
  t343 = (v10773 + v10765)
  t344 = (v10795 + v10787)
  t345 = (v10819 + v10809)
  t346 = (v10841 + v9847)
  t347 = (v10849 + v9932)
  t348 = (v10857 + v10763)
  t349 = (v10897 + v10889)
  t350 = (v10899 + v7387)
  t351 = (v11057 * v11055)
  t352 = (v11063 >> 0x20)
  t353 = (v11072 >> 0x3c)
  t354 = (v11065 >> (zext<64>(extract<7:0>(v11074)) & 0x3f))
  t355 = (v11081 ^ v11059)
  t356 = (v11088 * v11055)
  t357 = (v11095 ^ v11053)
  t358 = concat(extract<63:8>(v10993), 0x0)
  t359 = (v11110 * v11099)
  t360 = (v11116 ^ v11053)
  t361 = (v11118 ^ v11112)
  t362 = (v11132 * v11099)
  t363 = (v11138 - v11134)
  t364 = extract<63:56>(v2048)
  t365 = extract<55:48>(v2048)
  t366 = extract<47:40>(v2048)
  t367 = extract<39:32>(v2048)
  t368 = extract<31:24>(v2048)
  t369 = extract<23:16>(v2048)
  t370 = extract<15:8>(v2048)
  t371 = extract<63:56>(v2050)
  t372 = extract<55:48>(v2050)
  t373 = extract<47:40>(v2050)
  t374 = extract<39:32>(v2050)
  t375 = extract<31:24>(v2050)
  t376 = extract<23:16>(v2050)
  t377 = extract<15:8>(v2050)
  t378 = extract<63:56>(v2054)
  t379 = extract<55:48>(v2054)
  t380 = extract<47:40>(v2054)
  t381 = extract<39:32>(v2054)
  t382 = extract<31:24>(v2054)
  t383 = extract<23:16>(v2054)
  t384 = extract<15:8>(v2054)
  t385 = extract<63:56>(v2058)
  t386 = extract<55:48>(v2058)
  t387 = extract<47:40>(v2058)
  t388 = extract<39:32>(v2058)
  t389 = extract<31:24>(v2058)
  t390 = extract<23:16>(v2058)
  t391 = extract<15:8>(v2058)
  t392 = extract<63:56>(v2056)
  t393 = extract<55:48>(v2056)
  t394 = extract<47:40>(v2056)
  t395 = extract<39:32>(v2056)
  t396 = extract<31:24>(v2056)
  t397 = extract<23:16>(v2056)
  t398 = extract<15:8>(v2056)
  t399 = extract<63:56>(v2051)
  t400 = extract<55:48>(v2051)
  t401 = extract<47:40>(v2051)
  t402 = extract<39:32>(v2051)
  t403 = extract<31:24>(v2051)
  t404 = extract<23:16>(v2051)
  t405 = extract<15:8>(v2051)
  t406 = extract<63:56>(v2053)
  t407 = extract<55:48>(v2053)
  t408 = extract<47:40>(v2053)
  t409 = extract<39:32>(v2053)
  t410 = extract<31:24>(v2053)
  t411 = extract<23:16>(v2053)
  t412 = extract<15:8>(v2053)
  t413 = extract<63:56>(v2055)
  t414 = extract<55:48>(v2055)
  t415 = extract<47:40>(v2055)
  t416 = extract<39:32>(v2055)
  t417 = extract<31:24>(v2055)
  t418 = extract<23:16>(v2055)
  t419 = extract<15:8>(v2055)
  t420 = extract<63:56>(v2057)
  t421 = extract<55:48>(v2057)
  t422 = extract<47:40>(v2057)
  t423 = extract<39:32>(v2057)
  t424 = extract<31:24>(v2057)
  t425 = extract<23:16>(v2057)
  t426 = extract<15:8>(v2057)
  t427 = extract<63:56>(v2403)
  t428 = extract<55:48>(v2403)
  t429 = extract<47:40>(v2403)
  t430 = extract<39:32>(v2403)
  t431 = extract<31:24>(v2403)
  t432 = extract<23:16>(v2403)
  t433 = extract<15:8>(v2403)
  t434 = extract<63:56>(v2059)
  t435 = extract<55:48>(v2059)
  t436 = extract<47:40>(v2059)
  t437 = extract<39:32>(v2059)
  t438 = extract<31:24>(v2059)
  t439 = extract<23:16>(v2059)
  t440 = extract<15:8>(v2059)
  t441 = extract<63:56>(v2049)
  t442 = extract<55:48>(v2049)
  t443 = extract<47:40>(v2049)
  t444 = extract<39:32>(v2049)
  t445 = extract<31:24>(v2049)
  t446 = extract<23:16>(v2049)
  t447 = extract<15:8>(v2049)
  t448 = extract<63:56>(v3341)
  t449 = extract<55:48>(v3341)
  t450 = extract<47:40>(v3341)
  t451 = extract<39:32>(v3341)
  t452 = extract<31:24>(v3341)
  t453 = extract<23:16>(v3341)
  t454 = extract<15:8>(v3341)
  t455 = extract<63:56>(v3354)
  t456 = extract<55:48>(v3354)
  t457 = extract<47:40>(v3354)
  t458 = extract<39:32>(v3354)
  t459 = extract<31:24>(v3354)
  t460 = extract<23:16>(v3354)
  t461 = extract<15:8>(v3354)
  t462 = extract<63:56>(v3380)
  t463 = extract<55:48>(v3380)
  t464 = extract<47:40>(v3380)
  t465 = extract<39:32>(v3380)
  t466 = extract<31:24>(v3380)
  t467 = extract<23:16>(v3380)
  t468 = extract<15:8>(v3380)
  t469 = extract<63:56>(v3393)
  t470 = extract<55:48>(v3393)
  t471 = extract<47:40>(v3393)
  t472 = extract<39:32>(v3393)
  t473 = extract<31:24>(v3393)
  t474 = extract<23:16>(v3393)
  t475 = extract<15:8>(v3393)
  t476 = extract<63:56>(v3419)
  t477 = extract<55:48>(v3419)
  t478 = extract<47:40>(v3419)
  t479 = extract<39:32>(v3419)
  t480 = extract<31:24>(v3419)
  t481 = extract<23:16>(v3419)
  t482 = extract<15:8>(v3419)
  t483 = extract<63:56>(v3432)
  t484 = extract<55:48>(v3432)
  t485 = extract<47:40>(v3432)
  t486 = extract<39:32>(v3432)
  t487 = extract<31:24>(v3432)
  t488 = extract<23:16>(v3432)
  t489 = extract<15:8>(v3432)
  t490 = extract<63:56>(v3458)
  t491 = extract<55:48>(v3458)
  t492 = extract<47:40>(v3458)
  t493 = extract<39:32>(v3458)
  t494 = extract<31:24>(v3458)
  t495 = extract<23:16>(v3458)
  t496 = extract<15:8>(v3458)
  t497 = extract<63:56>(v3484)
  t498 = extract<55:48>(v3484)
  t499 = extract<47:40>(v3484)
  t500 = extract<39:32>(v3484)
  t501 = extract<31:24>(v3484)
  t502 = extract<23:16>(v3484)
  t503 = extract<15:8>(v3484)
  t504 = extract<63:56>(v3497)
  t505 = extract<55:48>(v3497)
  t506 = extract<47:40>(v3497)
  t507 = extract<39:32>(v3497)
  t508 = extract<31:24>(v3497)
  t509 = extract<23:16>(v3497)
  t510 = extract<15:8>(v3497)
  t511 = extract<63:56>(v3510)
  t512 = extract<55:48>(v3510)
  t513 = extract<47:40>(v3510)
  t514 = extract<39:32>(v3510)
  t515 = extract<31:24>(v3510)
  t516 = extract<23:16>(v3510)
  t517 = extract<15:8>(v3510)
  t518 = extract<7:0>(v3458)
  t519 = zext<?>(v3926)
  t520 = (0xb4e72412 | v3927)
  t521 = extract<31:24>(v3930)
  t522 = extract<23:16>(v3930)
  t523 = extract<15:8>(v3930)
  t524 = extract<63:56>(v4310)
  t525 = extract<55:48>(v4310)
  t526 = extract<47:40>(v4310)
  t527 = extract<39:32>(v4310)
  t528 = extract<31:24>(v4310)
  t529 = extract<23:16>(v4310)
  t530 = extract<15:8>(v4310)
  t531 = (v4778 - v4785)
  t532 = (extract<31:0>(v4817) & extract<31:0>(v4710))
  t533 = extract<63:56>(v4841)
  t534 = extract<55:48>(v4841)
  t535 = extract<47:40>(v4841)
  t536 = extract<39:32>(v4841)
  t537 = extract<31:24>(v4841)
  t538 = extract<23:16>(v4841)
  t539 = extract<15:8>(v4841)
  t540 = extract<63:56>(v4459)
  t541 = extract<55:48>(v4459)
  t542 = extract<47:40>(v4459)
  t543 = extract<39:32>(v4459)
  t544 = extract<31:24>(v4459)
  t545 = extract<23:16>(v4459)
  t546 = extract<15:8>(v4459)
  t547 = extract<63:56>(v5093)
  t548 = extract<55:48>(v5093)
  t549 = extract<47:40>(v5093)
  t550 = extract<39:32>(v5093)
  t551 = extract<31:24>(v5093)
  t552 = extract<23:16>(v5093)
  t553 = extract<15:8>(v5093)
  t554 = (extract<31:0>(v6122) & 0x1)
  t555 = extract<63:56>(v6125)
  t556 = extract<55:48>(v6125)
  t557 = extract<47:40>(v6125)
  t558 = extract<39:32>(v6125)
  t559 = extract<31:24>(v6124)
  t560 = extract<23:16>(v6124)
  t561 = extract<15:8>(v6124)
  t562 = extract<63:56>(v6196)
  t563 = extract<55:48>(v6196)
  t564 = extract<47:40>(v6196)
  t565 = extract<39:32>(v6196)
  t566 = extract<31:24>(v6196)
  t567 = extract<23:16>(v6196)
  t568 = extract<15:8>(v6196)
  t569 = extract<63:56>(v6584)
  t570 = extract<55:48>(v6584)
  t571 = extract<47:40>(v6584)
  t572 = extract<39:32>(v6584)
  t573 = extract<31:24>(v6584)
  t574 = extract<23:16>(v6584)
  t575 = extract<15:8>(v6584)
  t576 = extract<63:56>(v6660)
  t577 = extract<55:48>(v6660)
  t578 = extract<47:40>(v6660)
  t579 = extract<39:32>(v6660)
  t580 = extract<31:24>(v6660)
  t581 = extract<23:16>(v6660)
  t582 = extract<15:8>(v6660)
  t583 = (extract<31:0>(v6616) & 0x1)
  t584 = extract<63:56>(v6674)
  t585 = extract<55:48>(v6674)
  t586 = extract<47:40>(v6674)
  t587 = extract<39:32>(v6674)
  t588 = extract<31:24>(v6673)
  t589 = extract<23:16>(v6673)
  t590 = extract<15:8>(v6673)
  t591 = extract<63:56>(v6705)
  t592 = extract<55:48>(v6705)
  t593 = extract<47:40>(v6705)
  t594 = extract<39:32>(v6705)
  t595 = extract<31:24>(v6705)
  t596 = extract<23:16>(v6705)
  t597 = extract<15:8>(v6705)
  t598 = extract<63:56>(v7387)
  t599 = extract<55:48>(v7387)
  t600 = extract<47:40>(v7387)
  t601 = extract<39:32>(v7387)
  t602 = extract<31:24>(v7387)
  t603 = extract<23:16>(v7387)
  t604 = extract<15:8>(v7387)
  t605 = extract<31:0>(v7498)
  t606 = (v7500 & 0xac3270)
  t607 = (v7503 + v7503)
  t608 = extract<31:0>((v7498 + v7496))
  t609 = (v7520 & 0x1ffffff)
  t610 = -(v7511)
  t611 = (v7533 + extract<31:0>(v7498))
  t612 = (v7542 + 0xac3270)
  t613 = (v7551 & 0x1ffffff)
  t614 = (extract<31:0>(v7579) & 0x15aa7ba)
  t615 = (v7525 - 0xac3270)
  t616 = (v7560 - v7525)
  t617 = (extract<31:0>(v7570) + extract<31:0>(v7609))
  t618 = extract<31:0>((v7629 + v7637))
  t619 = (v7639 - v7586)
  t620 = (v7644 - extract<31:0>(v7626))
  t621 = (v7639 & 0x1ffffff)
  t622 = (v7653 & 0x1ffffff)
  t623 = (extract<31:0>(v7707) & 0x2574)
  t624 = (v7628 & 0x1ffffff)
  t625 = (extract<31:0>(v7736) & extract<31:0>(v7609))
  t626 = (v7680 - 0xad53dd)
  t627 = (extract<31:0>(v7761) | v7738)
  t628 = (v7688 - v7680)
  t629 = (v7586 | extract<31:0>(v7626))
  t630 = -(v7805)
  t631 = (v7813 & 0x1ffffff)
  t632 = (extract<31:0>(v7836) & extract<31:0>(v7626))
  t633 = (v7838 | extract<31:0>(v7786))
  t634 = (v7846 | v7714)
  t635 = (v7763 + extract<31:0>(v7698))
  t636 = (v7862 - v7854)
  t637 = (v7871 + 0x32ba)
  t638 = extract<63:56>(v8273)
  t639 = extract<55:48>(v8273)
  t640 = extract<47:40>(v8273)
  t641 = extract<39:32>(v8273)
  t642 = extract<31:24>(v8273)
  t643 = extract<23:16>(v8273)
  t644 = extract<15:8>(v8273)
  t645 = extract<63:56>(v8771)
  t646 = extract<55:48>(v8771)
  t647 = extract<47:40>(v8771)
  t648 = extract<39:32>(v8771)
  t649 = extract<31:24>(v8771)
  t650 = extract<23:16>(v8771)
  t651 = extract<15:8>(v8771)
  t652 = extract<63:56>(v8162)
  t653 = extract<55:48>(v8162)
  t654 = extract<47:40>(v8162)
  t655 = extract<39:32>(v8162)
  t656 = extract<31:24>(v8162)
  t657 = extract<23:16>(v8162)
  t658 = extract<15:8>(v8162)
  t659 = extract<31:0>(v8919)
  t660 = (v8926 | 0x7)
  t661 = (v8941 - v8939)
  t662 = (extract<31:0>(v8963) + extract<31:0>(v8919))
  t663 = (v8941 - v8974)
  t664 = (v8965 - (v8929 + zext<?>(v8985)))
  t665 = (v8991 + 0x7)
  t666 = extract<63:56>(v9100)
  t667 = extract<55:48>(v9100)
  t668 = extract<47:40>(v9100)
  t669 = extract<39:32>(v9100)
  t670 = extract<31:24>(v9100)
  t671 = extract<23:16>(v9100)
  t672 = extract<15:8>(v9100)
  t673 = extract<63:56>(v9309)
  t674 = extract<55:48>(v9309)
  t675 = extract<47:40>(v9309)
  t676 = extract<39:32>(v9309)
  t677 = extract<31:24>(v9309)
  t678 = extract<23:16>(v9309)
  t679 = extract<15:8>(v9309)
  t680 = extract<63:56>(v9377)
  t681 = extract<55:48>(v9377)
  t682 = extract<47:40>(v9377)
  t683 = extract<39:32>(v9377)
  t684 = extract<31:24>(v9377)
  t685 = extract<23:16>(v9377)
  t686 = extract<15:8>(v9377)
  t687 = extract<63:56>(v9425)
  t688 = extract<55:48>(v9425)
  t689 = extract<47:40>(v9425)
  t690 = extract<39:32>(v9425)
  t691 = extract<31:24>(v9425)
  t692 = extract<23:16>(v9425)
  t693 = extract<15:8>(v9425)
  t694 = extract<31:0>(v9440)
  t695 = (v9442 & 0x7eb92)
  t696 = (extract<31:0>(v9495) & 0x311a32b9)
  t697 = (v9477 - v9461)
  t698 = (extract<31:0>(v9486) + zext<?>(v9512))
  t699 = (v9477 - v9527)
  t700 = (v9518 - (v9502 + zext<?>(v9536)))
  t701 = (v9542 + 0x588d195c)
  t702 = extract<63:56>(v9634)
  t703 = extract<55:48>(v9634)
  t704 = extract<47:40>(v9634)
  t705 = extract<39:32>(v9634)
  t706 = extract<31:24>(v9634)
  t707 = extract<23:16>(v9634)
  t708 = extract<15:8>(v9634)
  t709 = extract<63:56>(v9649)
  t710 = extract<55:48>(v9649)
  t711 = extract<47:40>(v9649)
  t712 = extract<39:32>(v9649)
  t713 = extract<31:24>(v9649)
  t714 = extract<23:16>(v9649)
  t715 = extract<15:8>(v9649)
  t716 = extract<63:56>(v9672)
  t717 = extract<55:48>(v9672)
  t718 = extract<47:40>(v9672)
  t719 = extract<39:32>(v9672)
  t720 = extract<31:24>(v9672)
  t721 = extract<23:16>(v9672)
  t722 = extract<15:8>(v9672)
  t723 = extract<63:56>(v9695)
  t724 = extract<55:48>(v9695)
  t725 = extract<47:40>(v9695)
  t726 = extract<39:32>(v9695)
  t727 = extract<31:24>(v9695)
  t728 = extract<23:16>(v9695)
  t729 = extract<15:8>(v9695)
  t730 = extract<63:56>(v9751)
  t731 = extract<55:48>(v9751)
  t732 = extract<47:40>(v9751)
  t733 = extract<39:32>(v9751)
  t734 = extract<31:24>(v9751)
  t735 = extract<23:16>(v9751)
  t736 = extract<15:8>(v9751)
  t737 = extract<63:56>(v9847)
  t738 = extract<55:48>(v9847)
  t739 = extract<47:40>(v9847)
  t740 = extract<39:32>(v9847)
  t741 = extract<31:24>(v9847)
  t742 = extract<23:16>(v9847)
  t743 = extract<15:8>(v9847)
  t744 = extract<63:56>(v9825)
  t745 = extract<55:48>(v9825)
  t746 = extract<47:40>(v9825)
  t747 = extract<39:32>(v9825)
  t748 = extract<31:24>(v9825)
  t749 = extract<23:16>(v9825)
  t750 = extract<15:8>(v9825)
  t751 = extract<63:56>(v9903)
  t752 = extract<55:48>(v9903)
  t753 = extract<47:40>(v9903)
  t754 = extract<39:32>(v9903)
  t755 = extract<31:24>(v9903)
  t756 = extract<23:16>(v9903)
  t757 = extract<15:8>(v9903)
  t758 = extract<63:56>(v9932)
  t759 = extract<55:48>(v9932)
  t760 = extract<47:40>(v9932)
  t761 = extract<39:32>(v9932)
  t762 = extract<31:24>(v9932)
  t763 = extract<23:16>(v9932)
  t764 = extract<15:8>(v9932)
  t765 = extract<63:56>(v9968)
  t766 = extract<55:48>(v9968)
  t767 = extract<47:40>(v9968)
  t768 = extract<39:32>(v9968)
  t769 = extract<31:24>(v9968)
  t770 = extract<23:16>(v9968)
  t771 = extract<15:8>(v9968)
  t772 = extract<63:56>(v9983)
  t773 = extract<55:48>(v9983)
  t774 = extract<47:40>(v9983)
  t775 = extract<39:32>(v9983)
  t776 = extract<31:24>(v9983)
  t777 = extract<23:16>(v9983)
  t778 = extract<15:8>(v9983)
  t779 = extract<63:56>(v10006)
  t780 = extract<55:48>(v10006)
  t781 = extract<47:40>(v10006)
  t782 = extract<39:32>(v10006)
  t783 = extract<31:24>(v10006)
  t784 = extract<23:16>(v10006)
  t785 = extract<15:8>(v10006)
  t786 = extract<63:56>(v10039)
  t787 = extract<55:48>(v10039)
  t788 = extract<47:40>(v10039)
  t789 = extract<39:32>(v10039)
  t790 = extract<31:24>(v10039)
  t791 = extract<23:16>(v10039)
  t792 = extract<15:8>(v10039)
  t793 = extract<63:56>(v10136)
  t794 = extract<55:48>(v10136)
  t795 = extract<47:40>(v10136)
  t796 = extract<39:32>(v10136)
  t797 = extract<31:24>(v10136)
  t798 = extract<23:16>(v10136)
  t799 = extract<15:8>(v10136)
  t800 = extract<63:56>(v10342)
  t801 = extract<55:48>(v10342)
  t802 = extract<47:40>(v10342)
  t803 = extract<39:32>(v10342)
  t804 = extract<31:24>(v10342)
  t805 = extract<23:16>(v10342)
  t806 = extract<15:8>(v10342)
  t807 = (0x12 | extract<7:0>(v10217))
  t808 = zext<?>(v10437)
  t809 = extract<63:56>(v10460)
  t810 = extract<55:48>(v10460)
  t811 = extract<47:40>(v10460)
  t812 = extract<39:32>(v10460)
  t813 = extract<31:24>(v10460)
  t814 = extract<23:16>(v10460)
  t815 = extract<15:8>(v10460)
  t816 = extract<63:56>(v10495)
  t817 = extract<55:48>(v10495)
  t818 = extract<47:40>(v10495)
  t819 = extract<39:32>(v10495)
  t820 = extract<31:24>(v10495)
  t821 = extract<23:16>(v10495)
  t822 = extract<15:8>(v10495)
  t823 = extract<63:56>(v10626)
  t824 = extract<55:48>(v10626)
  t825 = extract<47:40>(v10626)
  t826 = extract<39:32>(v10626)
  t827 = extract<31:24>(v10626)
  t828 = extract<23:16>(v10626)
  t829 = extract<15:8>(v10626)
  t830 = extract<63:56>(v10709)
  t831 = extract<55:48>(v10709)
  t832 = extract<47:40>(v10709)
  t833 = extract<39:32>(v10709)
  t834 = extract<31:24>(v10709)
  t835 = extract<23:16>(v10709)
  t836 = extract<15:8>(v10709)
  t837 = extract<63:56>(v10738)
  t838 = extract<55:48>(v10738)
  t839 = extract<47:40>(v10738)
  t840 = extract<39:32>(v10738)
  t841 = extract<31:24>(v10738)
  t842 = extract<23:16>(v10738)
  t843 = extract<15:8>(v10738)
  t844 = extract<63:56>(v10963)
  t845 = extract<55:48>(v10963)
  t846 = extract<47:40>(v10963)
  t847 = extract<39:32>(v10963)
  t848 = extract<31:24>(v10963)
  t849 = extract<23:16>(v10963)
  t850 = extract<15:8>(v10963)
  t851 = extract<63:56>(v10993)
  t852 = extract<55:48>(v10993)
  t853 = extract<47:40>(v10993)
  t854 = extract<39:32>(v10993)
  t855 = extract<31:24>(v10993)
  t856 = extract<23:16>(v10993)
  t857 = extract<15:8>(v10993)
  t858 = extract<7:0>(v11134)
  t859 = (0x2 * extract<7:0>(v11134))
  t860 = (0x3 * extract<7:0>(v11134))
  t861 = (0x4 * extract<7:0>(v11134))
  t862 = (0x5 * extract<7:0>(v11134))
  t863 = (0x6 * extract<7:0>(v11134))
  t864 = (0x7 * extract<7:0>(v11134))
  t865 = (0x8 * extract<7:0>(v11134))
  t866 = (0x9 * extract<7:0>(v11134))
  t867 = (0xa * extract<7:0>(v11134))
  t868 = (0xb * extract<7:0>(v11134))
  t869 = (0xc * extract<7:0>(v11134))
  t870 = (0xd * extract<7:0>(v11134))
  t871 = (0xe * extract<7:0>(v11134))
  t872 = (0xf * extract<7:0>(v11134))
  t873 = (0x10 * extract<7:0>(v11134))
  t874 = (0x11 * extract<7:0>(v11134))
  t875 = (0x12 * extract<7:0>(v11134))
  t876 = (0x13 * extract<7:0>(v11134))
  t877 = (0x14 * extract<7:0>(v11134))
  t878 = (0x15 * extract<7:0>(v11134))
  t879 = (0x16 * extract<7:0>(v11134))
  t880 = (0x17 * extract<7:0>(v11134))
  t881 = (0x18 * extract<7:0>(v11134))
  t882 = (0x19 * extract<7:0>(v11134))
  t883 = (0x1a * extract<7:0>(v11134))
  t884 = (0x1b * extract<7:0>(v11134))
  t885 = (0x1c * extract<7:0>(v11134))
  t886 = (0x1d * extract<7:0>(v11134))
  t887 = (0x1e * extract<7:0>(v11134))
  t888 = (0x1f * extract<7:0>(v11134))
  t889 = (0x20 * extract<7:0>(v11134))
  t890 = (0x21 * extract<7:0>(v11134))
  t891 = (0x22 * extract<7:0>(v11134))
  t892 = (0x23 * extract<7:0>(v11134))
  t893 = (0x24 * extract<7:0>(v11134))
  t894 = (0x25 * extract<7:0>(v11134))
  t895 = (0x26 * extract<7:0>(v11134))
  t896 = (0x27 * extract<7:0>(v11134))
  t897 = (0x28 * extract<7:0>(v11134))
  t898 = (0x29 * extract<7:0>(v11134))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009509b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404ae8fa: mov rbp, rsp
    rbp = v2770;

    // 0x1404ae904: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1404ae90c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1404ae93f: mov r13, rdx
    r13 = v2843;

    // 0x1404ae942: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1404ae961: mov rsi, r14
    rsi = v2860;

    // 0x1404ae971: mov r8, rdx
    r8 = v2847;

    // 0x1404ae974: mov rbx, rdx
    rbx = v2847;

    // 0x1404ae977: xor r8, rdi
    r8 = v2878;

    // 0x1404ae97e: mov rcx, r8
    rcx = v2891;

    // 0x1404ae985: mov r10, r8
    r10 = v2891;

    // 0x1404ae9ad: mov rdi, rbx
    rdi = v2882;

    // 0x1404ae9b0: mov r15, rbx
    r15 = v2882;

    // 0x1404ae9b3: xor rdi, rsi
    rdi = v2941;

    // 0x1404ae9ba: mov rcx, rdi
    rcx = v2954;

    // 0x1404ae9c1: mov r8, rdi
    r8 = v2954;

    // 0x1404ae9d5: mov rbx, r10
    rbx = v2937;

    // 0x1404ae9ef: mov r8, r15
    r8 = v2945;

    // 0x1404ae9f6: xor r8, rsi
    r8 = v3012;

    // 0x1404ae9fd: mov rcx, r8
    rcx = v3034;

    // 0x1404aea04: mov r10, r8
    r10 = v3034;

    // 0x1404aea2e: or rcx, rdi
    rcx = v3005;

    // 0x1404aea3f: mov r8, r15
    r8 = v2945;

    // 0x1404aea42: xor r8, rdi
    r8 = v3117;

    // 0x1404aea49: mov rcx, r8
    rcx = v3128;

    // 0x1404aea50: mov r10, r8
    r10 = v3128;

    // 0x1404aea57: shr r10, cl
    r10 = v3143;

    // 0x1404aea83: mov rcx, r9
    rcx = v2792;

    // 0x1404aeaa0: imul rdx, rdi
    rdx = v2922;

    // 0x1404aeacb: imul rax, rdi
    rax = v3279;

    // 0x1404aeae3: mov r10, r13
    r10 = v2845;

    // 0x1404aeaee: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1404aeaf9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1404aeb05: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1404aeb17: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1404aeb20: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1404aeb2f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1404aeb3e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1404aeb4d: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1404aeb6b: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x1404aeb89: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1404aeb95: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1404aeba4: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1404aebc9: mov rdx, r14
    rdx = v2860;

    // 0x1404aebec: imul rsi, rdi
    rsi = v3561;

    // 0x1404aec28: mov rdx, r14
    rdx = v2860;

    // 0x1404aec4b: imul rsi, rdi
    rsi = v3661;

    // 0x1404aec5f: mov rdx, r14
    rdx = v2860;

    // 0x1404aec82: imul rsi, rdi
    rsi = v3720;

    // 0x1404aec9a: mov rdx, r14
    rdx = v2860;

    // 0x1404aecbd: imul rsi, rdi
    rsi = v3790;

    // 0x1404aecd5: mov rdx, r14
    rdx = v2860;

    // 0x1404aecf8: imul rsi, rdi
    rsi = v3860;

    // 0x1404aed12: movzx eax, r13b
    rax = t1;

    // 0x1404aed16: or edx, eax
    rdx = t2;

    // 0x1404aed28: mov rdx, r14
    rdx = v2860;

    // 0x1404aed4b: imul rsi, rdi
    rsi = v3966;

    // 0x1404aed70: mov rdx, r14
    rdx = v2860;

    // 0x1404aed93: imul rsi, rdi
    rsi = v4063;

    // 0x1404aedab: mov rdx, r14
    rdx = v2860;

    // 0x1404aedce: imul rsi, rdi
    rsi = v4133;

    // 0x1404aedea: mov rdx, r14
    rdx = v2860;

    // 0x1404aee0d: imul rsi, rdi
    rsi = v4214;

    // 0x1404aee28: mov r8, qword ptr [rbp - 0x118]
    r8 = v3432;

    // 0x1404aee2f: mov rax, r8
    rax = v4269;

    // 0x1404aee32: sub rax, rbx
    rax = t3;

    // 0x1404aee3f: add r13, rax
    r13 = t4;

    // 0x1404aee4b: mov rax, qword ptr [rbp - 0x50]
    rax = v3380;

    // 0x1404aee4f: shr rax, cl
    rax = t5;

    // 0x1404aee63: mov rdx, r8
    rdx = v4269;

    // 0x1404aee66: xor rdx, r9
    rdx = t6;

    // 0x1404aee69: imul rdx, r9
    rdx = t7;

    // 0x1404aee6d: mov rcx, rdx
    rcx = v4339;

    // 0x1404aee70: shr rcx, 0x3c
    rcx = t8;

    // 0x1404aee74: mov rax, rdx
    rax = v4339;

    // 0x1404aee77: shr rax, 0x20
    rax = t9;

    // 0x1404aee7b: shr rax, cl
    rax = t10;

    // 0x1404aee8f: mov r12, r8
    r12 = v4269;

    // 0x1404aee92: xor r12, rdi
    r12 = t11;

    // 0x1404aee95: imul r12, rdi
    r12 = t12;

    // 0x1404aee99: mov rcx, r12
    rcx = v4390;

    // 0x1404aee9c: shr rcx, 0x3c
    rcx = t13;

    // 0x1404aeea0: mov rsi, r12
    rsi = v4390;

    // 0x1404aeea3: shr rsi, 0x20
    rsi = t14;

    // 0x1404aeea7: shr rsi, cl
    rsi = t15;

    // 0x1404aeeaa: xor rax, rdx
    rax = t16;

    // 0x1404aeead: imul rax, r9
    rax = t17;

    // 0x1404aeeb1: xor rsi, r12
    rsi = t18;

    // 0x1404aeeb4: imul rsi, rdi
    rsi = t19;

    // 0x1404aeeb8: xor rax, rsi
    rax = t20;

    // 0x1404aeec5: xor r9, rax
    r9 = t21;

    // 0x1404aeed2: mov r12, r8
    r12 = v4269;

    // 0x1404aeed5: mov rdi, r8
    rdi = v4269;

    // 0x1404aeed8: xor rdi, rax
    rdi = t22;

    // 0x1404aeedb: imul rdi, rax
    rdi = t23;

    // 0x1404aeedf: mov rcx, rdi
    rcx = v4470;

    // 0x1404aeee2: shr rcx, 0x3c
    rcx = t24;

    // 0x1404aeee6: mov r8, rdi
    r8 = v4470;

    // 0x1404aeee9: shr r8, 0x20
    r8 = t25;

    // 0x1404aeeed: shr r8, cl
    r8 = t26;

    // 0x1404aeef0: xor r8, rdi
    r8 = t27;

    // 0x1404aeef3: imul r8, rax
    r8 = t28;

    // 0x1404aeef7: xor r8, rsi
    r8 = t29;

    // 0x1404aef04: xor rcx, r8
    rcx = t30;

    // 0x1404aef07: mov r8, qword ptr [rbp - 0x40]
    r8 = v2845;

    // 0x1404aef0b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3591;

    // 0x1404aef1a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3750;

    // 0x1404aef26: mov rdi, qword ptr [rbp - 8]
    rdi = v3820;

    // 0x1404aef32: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3890;

    // 0x1404aef3e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3996;

    // 0x1404aef4a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4093;

    // 0x1404aef56: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4174;

    // 0x1404aef94: or rcx, r9
    rcx = t31;

    // 0x1404aef97: sete al
    rax = t32;

    // 0x1404aefa4: mov rdi, r12
    rdi = v4459;

    // 0x1404aefa7: xor rdi, r10
    rdi = t33;

    // 0x1404aefaa: imul rdi, r10
    rdi = t34;

    // 0x1404aefae: mov rcx, rdi
    rcx = v4723;

    // 0x1404aefb1: shr rcx, 0x3c
    rcx = t35;

    // 0x1404aefb5: mov r8, rdi
    r8 = v4723;

    // 0x1404aefb8: shr r8, 0x20
    r8 = t36;

    // 0x1404aefbc: shr r8, cl
    r8 = t37;

    // 0x1404aefc6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3621;

    // 0x1404aefd1: xor r8, rdi
    r8 = t38;

    // 0x1404aefd4: imul r8, r10
    r8 = t39;

    // 0x1404aefd8: xor r8, rsi
    r8 = t40;

    // 0x1404aefea: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2945;

    // 0x1404aeff2: mov r15, r9
    r15 = v4752;

    // 0x1404aeff5: sete dl
    rdx = t41;

    // 0x1404aeff8: and edx, eax
    rdx = t42;

    // 0x1404aeffa: imul rdx, r13
    rdx = t43;

    // 0x1404af00b: add rax, rdx
    rax = t44;

    // 0x1404af022: mov rax, r14
    rax = v2860;

    // 0x1404af03a: mov r13, rcx
    r13 = v4802;

    // 0x1404af04a: mov rax, r13
    rax = v4893;

    // 0x1404af04d: xor rax, rsi
    rax = v4900;

    // 0x1404af054: mov rcx, rax
    rcx = v4911;

    // 0x1404af05b: mov rdx, rax
    rdx = v4911;

    // 0x1404af072: mov r10, r13
    r10 = v4893;

    // 0x1404af075: xor r10, r8
    r10 = v4947;

    // 0x1404af07c: mov rcx, r10
    rcx = v4958;

    // 0x1404af083: mov rax, r10
    rax = v4958;

    // 0x1404af0be: mov rsi, r13
    rsi = v4893;

    // 0x1404af0c1: xor rsi, rdx
    rsi = v5038;

    // 0x1404af0c8: mov rcx, rsi
    rcx = v5049;

    // 0x1404af0cf: mov r8, rsi
    r8 = v5049;

    // 0x1404af0d9: mov rcx, r15
    rcx = v4815;

    // 0x1404af0dc: mov r10, qword ptr [rbp - 0x18]
    r10 = v4540;

    // 0x1404af0e4: mov r10, qword ptr [rbp - 0x20]
    r10 = v3484;

    // 0x1404af0e8: mov r15, qword ptr [rbp - 8]
    r15 = v4557;

    // 0x1404af0f0: mov r12, rcx
    r12 = v5078;

    // 0x1404af118: or rcx, rbx
    rcx = v5018;

    // 0x1404af128: mov r8, r13
    r8 = v4893;

    // 0x1404af12b: xor r8, rsi
    r8 = v5173;

    // 0x1404af132: mov rcx, r8
    rcx = v5184;

    // 0x1404af139: mov r10, r8
    r10 = v5184;

    // 0x1404af175: imul rdi, rcx
    rdi = v4881;

    // 0x1404af1c4: imul rcx, rdx
    rcx = v5363;

    // 0x1404af1dc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4574;

    // 0x1404af1e0: mov ebx, dword ptr [rbp - 0x38]
    rbx = t2;

    // 0x1404af224: imul r10, qword ptr [rbp - 0x68]
    r10 = v5459;

    // 0x1404af22f: imul r8, r15
    r8 = v5432;

    // 0x1404af253: mov r10, qword ptr [rbp - 0x40]
    r10 = v2845;

    // 0x1404af25b: add rdi, r9
    rdi = v5533;

    // 0x1404af26f: mov r12, r11
    r12 = v2794;

    // 0x1404af292: imul rcx, rdx
    rcx = v5596;

    // 0x1404af2b6: imul r8, r15
    r8 = v5635;

    // 0x1404af2f5: add rsi, r9
    rsi = v5700;

    // 0x1404af309: xor r13, r9
    r13 = v5731;

    // 0x1404af310: mov rcx, r13
    rcx = v5740;

    // 0x1404af317: mov rsi, r13
    rsi = v5740;

    // 0x1404af324: mov r14, rsi
    r14 = v5769;

    // 0x1404af331: mov r11, qword ptr [rbp - 0x50]
    r11 = v3380;

    // 0x1404af335: mov r10, r11
    r10 = v5780;

    // 0x1404af338: xor r10, rsi
    r10 = t45;

    // 0x1404af33b: imul r10, rsi
    r10 = t46;

    // 0x1404af33f: mov rcx, r10
    rcx = v5791;

    // 0x1404af342: shr rcx, 0x3c
    rcx = t47;

    // 0x1404af346: mov r8, r10
    r8 = v5791;

    // 0x1404af349: shr r8, 0x20
    r8 = t48;

    // 0x1404af34d: shr r8, cl
    r8 = t49;

    // 0x1404af35b: xor r8, r10
    r8 = t50;

    // 0x1404af35e: imul r8, rsi
    r8 = t51;

    // 0x1404af36c: mov r9, r11
    r9 = v5780;

    // 0x1404af36f: xor r9, rsi
    r9 = t52;

    // 0x1404af372: imul r9, rsi
    r9 = t53;

    // 0x1404af376: mov rcx, r9
    rcx = v5864;

    // 0x1404af379: shr rcx, 0x3c
    rcx = t54;

    // 0x1404af37d: mov rax, r9
    rax = v5864;

    // 0x1404af380: shr rax, 0x20
    rax = t55;

    // 0x1404af384: shr rax, cl
    rax = t56;

    // 0x1404af387: xor rax, r9
    rax = t57;

    // 0x1404af38a: imul rax, rsi
    rax = t58;

    // 0x1404af38e: xor r8, rax
    r8 = t59;

    // 0x1404af39b: mov r9, r11
    r9 = v5780;

    // 0x1404af39e: mov rbx, r11
    rbx = v5780;

    // 0x1404af3a1: xor r9, rsi
    r9 = t60;

    // 0x1404af3a4: imul r9, rsi
    r9 = t61;

    // 0x1404af3a8: mov rcx, r9
    rcx = v5924;

    // 0x1404af3ab: shr rcx, 0x3c
    rcx = t62;

    // 0x1404af3af: mov r11, r9
    r11 = v5924;

    // 0x1404af3b2: shr r11, 0x20
    r11 = t63;

    // 0x1404af3b6: shr r11, cl
    r11 = t64;

    // 0x1404af3c3: xor rcx, r8
    rcx = t65;

    // 0x1404af3c6: xor r11, r9
    r11 = t66;

    // 0x1404af3c9: imul r11, rsi
    r11 = t67;

    // 0x1404af3cd: xor r11, rax
    r11 = t68;

    // 0x1404af3da: xor r10, r11
    r10 = t69;

    // 0x1404af3dd: or r10, rcx
    r10 = t70;

    // 0x1404af3ea: mov r8, rbx
    r8 = v5915;

    // 0x1404af3ed: xor r8, rsi
    r8 = t71;

    // 0x1404af3f0: imul r8, rsi
    r8 = t72;

    // 0x1404af3f4: mov rcx, r8
    rcx = v6007;

    // 0x1404af3f7: shr rcx, 0x3c
    rcx = t73;

    // 0x1404af3fb: mov r9, r8
    r9 = v6007;

    // 0x1404af3fe: shr r9, 0x20
    r9 = t74;

    // 0x1404af402: shr r9, cl
    r9 = t75;

    // 0x1404af405: xor r9, r8
    r9 = t76;

    // 0x1404af408: imul r9, rsi
    r9 = t77;

    // 0x1404af40c: xor r9, rax
    r9 = t78;

    // 0x1404af419: xor rcx, r9
    rcx = t79;

    // 0x1404af429: mov r13, qword ptr [rbp - 0x18]
    r13 = v5265;

    // 0x1404af42d: imul r9, r13
    r9 = v6065;

    // 0x1404af447: imul r8, rsi
    r8 = v6101;

    // 0x1404af44b: or rcx, r10
    rcx = t80;

    // 0x1404af453: sete cl
    rcx = t81;

    // 0x1404af456: and ecx, edx
    rcx = t82;

    // 0x1404af458: mov rdi, rcx
    rdi = v6125;

    // 0x1404af469: mov rsi, rbx
    rsi = v5915;

    // 0x1404af46c: xor rsi, rdx
    rsi = t83;

    // 0x1404af46f: imul rsi, rdx
    rsi = t84;

    // 0x1404af473: mov rcx, rsi
    rcx = v6156;

    // 0x1404af476: shr rcx, 0x3c
    rcx = t85;

    // 0x1404af47a: mov r10, rsi
    r10 = v6156;

    // 0x1404af47d: shr r10, 0x20
    r10 = t86;

    // 0x1404af481: shr r10, cl
    r10 = t87;

    // 0x1404af484: xor r10, rsi
    r10 = t88;

    // 0x1404af487: imul r10, rdx
    r10 = t89;

    // 0x1404af48b: xor r10, rax
    r10 = t90;

    // 0x1404af498: mov rcx, r10
    rcx = v6196;

    // 0x1404af49b: sub rcx, r8
    rcx = t91;

    // 0x1404af4a8: add rbx, rcx
    rbx = t92;

    // 0x1404af4b5: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3393;

    // 0x1404af4bc: mov r9, r10
    r9 = v6244;

    // 0x1404af4bf: xor r9, rsi
    r9 = t93;

    // 0x1404af4c2: imul r9, rsi
    r9 = t94;

    // 0x1404af4c6: mov rcx, r9
    rcx = v6255;

    // 0x1404af4c9: shr rcx, 0x3c
    rcx = t95;

    // 0x1404af4cd: mov rdx, r9
    rdx = v6255;

    // 0x1404af4d0: shr rdx, 0x20
    rdx = t96;

    // 0x1404af4d4: shr rdx, cl
    rdx = t97;

    // 0x1404af4d7: imul rbx, rdi
    rbx = t98;

    // 0x1404af4db: add rbx, r8
    rbx = t99;

    // 0x1404af4de: xor rdx, r9
    rdx = t100;

    // 0x1404af4e1: imul rdx, rsi
    rdx = t101;

    // 0x1404af4ef: mov r9, r10
    r9 = v6244;

    // 0x1404af4f2: xor r9, rsi
    r9 = t102;

    // 0x1404af4f5: imul r9, rsi
    r9 = t103;

    // 0x1404af4f9: mov rcx, r9
    rcx = v6318;

    // 0x1404af4fc: shr rcx, 0x3c
    rcx = t104;

    // 0x1404af500: mov r8, r9
    r8 = v6318;

    // 0x1404af503: shr r8, 0x20
    r8 = t105;

    // 0x1404af507: shr r8, cl
    r8 = t106;

    // 0x1404af50a: xor r8, r9
    r8 = t107;

    // 0x1404af50d: imul r8, rsi
    r8 = t108;

    // 0x1404af511: xor rdx, r8
    rdx = t109;

    // 0x1404af51e: mov r9, r10
    r9 = v6244;

    // 0x1404af521: mov r11, r10
    r11 = v6244;

    // 0x1404af524: xor r9, rsi
    r9 = t110;

    // 0x1404af527: imul r9, rsi
    r9 = t111;

    // 0x1404af52b: mov rcx, r9
    rcx = v6378;

    // 0x1404af52e: shr rcx, 0x3c
    rcx = t112;

    // 0x1404af532: mov r10, r9
    r10 = v6378;

    // 0x1404af535: shr r10, 0x20
    r10 = t113;

    // 0x1404af539: shr r10, cl
    r10 = t114;

    // 0x1404af546: xor rcx, rdx
    rcx = t115;

    // 0x1404af549: xor r10, r9
    r10 = t116;

    // 0x1404af54c: imul r10, rsi
    r10 = t117;

    // 0x1404af550: xor r10, r8
    r10 = t118;

    // 0x1404af55d: xor r9, r10
    r9 = t119;

    // 0x1404af560: or r9, rcx
    r9 = t120;

    // 0x1404af56d: mov rsi, r11
    rsi = v6369;

    // 0x1404af570: xor rsi, rdx
    rsi = t121;

    // 0x1404af573: imul rsi, rdx
    rsi = t122;

    // 0x1404af577: mov rcx, rsi
    rcx = v6461;

    // 0x1404af57a: shr rcx, 0x3c
    rcx = t123;

    // 0x1404af57e: mov r10, rsi
    r10 = v6461;

    // 0x1404af581: shr r10, 0x20
    r10 = t124;

    // 0x1404af585: shr r10, cl
    r10 = t125;

    // 0x1404af588: xor r10, rsi
    r10 = t126;

    // 0x1404af58b: imul r10, rdx
    r10 = t127;

    // 0x1404af58f: xor r10, r8
    r10 = t128;

    // 0x1404af59c: xor rcx, r10
    rcx = t129;

    // 0x1404af5af: sub rdx, rbx
    rdx = t130;

    // 0x1404af5ba: imul rdx, rax
    rdx = v6528;

    // 0x1404af5c0: or rcx, r9
    rcx = t131;

    // 0x1404af5c3: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4023;

    // 0x1404af5d1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4591;

    // 0x1404af5d9: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4310;

    // 0x1404af5e0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4608;

    // 0x1404af5e8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4662;

    // 0x1404af5ef: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4625;

    // 0x1404af5f7: sete sil
    rsi = t132;

    // 0x1404af5fb: mov r10, rsi
    r10 = v6614;

    // 0x1404af608: mov r9, r11
    r9 = v6369;

    // 0x1404af60b: xor r9, rsi
    r9 = t133;

    // 0x1404af60e: imul r9, rsi
    r9 = t134;

    // 0x1404af612: mov rcx, r9
    rcx = v6629;

    // 0x1404af615: shr rcx, 0x3c
    rcx = t135;

    // 0x1404af619: mov r11, r9
    r11 = v6629;

    // 0x1404af61c: shr r11, 0x20
    r11 = t136;

    // 0x1404af620: shr r11, cl
    r11 = t137;

    // 0x1404af623: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4681;

    // 0x1404af627: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4841;

    // 0x1404af632: and r10d, r15d
    r10 = t138;

    // 0x1404af635: mov rax, r10
    rax = v6674;

    // 0x1404af63c: xor r11, r9
    r11 = t139;

    // 0x1404af63f: imul r11, rsi
    r11 = t140;

    // 0x1404af643: xor r11, r8
    r11 = t141;

    // 0x1404af64d: mov r9, r11
    r9 = v6705;

    // 0x1404af650: sub r9, rbx
    r9 = t142;

    // 0x1404af653: sub r9, rdx
    r9 = t143;

    // 0x1404af660: mov r10, qword ptr [rbp - 0x78]
    r10 = v3367;

    // 0x1404af664: mov r11, r10
    r11 = v6743;

    // 0x1404af66e: mov rcx, r11
    rcx = v6754;

    // 0x1404af675: mov r8, r11
    r8 = v6754;

    // 0x1404af689: add rdi, r9
    rdi = t144;

    // 0x1404af69d: mov r11, r10
    r11 = v6743;

    // 0x1404af6a7: mov rcx, r11
    rcx = v6815;

    // 0x1404af6ae: mov rsi, r11
    rsi = v6815;

    // 0x1404af6cc: mov r11, r10
    r11 = v6743;

    // 0x1404af6d6: mov rcx, r11
    rcx = v6873;

    // 0x1404af6dd: mov r15, r11
    r15 = v6873;

    // 0x1404af718: mov r15, r10
    r15 = v6743;

    // 0x1404af71b: mov r9, r10
    r9 = v6743;

    // 0x1404af725: mov rcx, r9
    rcx = v6958;

    // 0x1404af72c: mov r11, r9
    r11 = v6958;

    // 0x1404af74d: imul rdi, rax
    rdi = t145;

    // 0x1404af751: mov r10, qword ptr [rbp - 0x40]
    r10 = v2845;

    // 0x1404af75b: lea r9, [rdx + rdi]
    r9 = t146;

    // 0x1404af75f: add r9, rbx
    r9 = t147;

    // 0x1404af76c: sub r11, r9
    r11 = t148;

    // 0x1404af784: mov rax, rsi
    rax = v7080;

    // 0x1404af791: mov r14, r15
    r14 = v6947;

    // 0x1404af79b: mov rcx, r14
    rcx = v7095;

    // 0x1404af7a2: mov r15, r14
    r15 = v7095;

    // 0x1404af7b6: sub r15, rbx
    r15 = t149;

    // 0x1404af7b9: sub r15, rdx
    r15 = t150;

    // 0x1404af7bc: sub r15, rdi
    r15 = t151;

    // 0x1404af7bf: sub r15, r11
    r15 = v7158;

    // 0x1404af7cc: add r8, r15
    r8 = t152;

    // 0x1404af7cf: mov r15, rax
    r15 = v7082;

    // 0x1404af7d2: mov rax, r10
    rax = v7018;

    // 0x1404af7dc: mov r10, qword ptr [rbp - 0x68]
    r10 = v3189;

    // 0x1404af7f1: mov rax, qword ptr [rbp - 0x58]
    rax = v2945;

    // 0x1404af7f5: xor rax, rsi
    rax = v7226;

    // 0x1404af7fc: mov rcx, rax
    rcx = v7237;

    // 0x1404af803: mov r14, rax
    r14 = v7237;

    // 0x1404af822: sub r14, rbx
    r14 = t153;

    // 0x1404af825: sub r14, rdx
    r14 = t154;

    // 0x1404af828: sub r14, rdi
    r14 = t155;

    // 0x1404af82f: sub r14, r11
    r14 = v7311;

    // 0x1404af832: sub r14, r8
    r14 = v7323;

    // 0x1404af83f: add rax, r14
    rax = t156;

    // 0x1404af842: add r9, qword ptr [rbp - 0x110]
    r9 = t157;

    // 0x1404af849: add r9, r11
    r9 = v7349;

    // 0x1404af84c: add r9, r8
    r9 = v7357;

    // 0x1404af859: add rcx, r9
    rcx = t158;

    // 0x1404af860: add rcx, rax
    rcx = v7375;

    // 0x1404af8b6: imul r9, qword ptr [rbp - 0x90]
    r9 = t159;

    // 0x1404af8be: sub r9, rcx
    r9 = t160;

    // 0x1404af8c1: imul r9, r13
    r9 = v7476;

    // 0x1404af8c5: add r9, rcx
    r9 = t161;

    // 0x1404af8cd: mov r10, qword ptr [rbp - 0x88]
    r10 = v3497;

    // 0x1404af8d4: mov ecx, r10d
    rcx = t162;

    // 0x1404af8d7: and ecx, eax
    rcx = t163;

    // 0x1404af8d9: add ecx, ecx
    rcx = t164;

    // 0x1404af8db: lea r11d, [r10 + rax]
    r11 = t165;

    // 0x1404af8e4: and r11d, esi
    r11 = t166;

    // 0x1404af8e7: neg ecx
    rcx = t167;

    // 0x1404af8e9: add ecx, r10d
    rcx = t168;

    // 0x1404af8ec: add ecx, 0xac3270
    rcx = t169;

    // 0x1404af8f2: and ecx, esi
    rcx = t170;

    // 0x1404af8f4: mov r8, r10
    r8 = v7498;

    // 0x1404af8f7: shr r8, 0x19
    r8 = t171;

    // 0x1404af8fb: mov rdi, r10
    rdi = v7498;

    // 0x1404af8fe: shr rdi, 0x18
    rdi = t172;

    // 0x1404af902: and edi, 0x15aa7ba
    rdi = t173;

    // 0x1404af90d: setb dl
    rdx = t174;

    // 0x1404af915: seta bl
    rbx = t175;

    // 0x1404af918: add r8d, edx
    r8 = t176;

    // 0x1404af921: lea r11d, [r8 + r13]
    r11 = t177;

    // 0x1404af925: mov r12d, r11d
    r12 = t177;

    // 0x1404af928: sub r11d, edi
    r11 = t178;

    // 0x1404af92b: sub r11d, ebx
    r11 = t179;

    // 0x1404af92e: mov esi, r11d
    rsi = t179;

    // 0x1404af931: shl r11, 0x19
    r11 = t180;

    // 0x1404af935: or rcx, r11
    rcx = t181;

    // 0x1404af93d: and r12d, eax
    r12 = t182;

    // 0x1404af940: and esi, eax
    rsi = t183;

    // 0x1404af942: mov r11, r10
    r11 = v7498;

    // 0x1404af945: shr r11, 0x32
    r11 = t184;

    // 0x1404af949: mov r14, r10
    r14 = v7498;

    // 0x1404af94c: shr r14, 0x31
    r14 = t185;

    // 0x1404af950: and r14d, 0x2574
    r14 = t186;

    // 0x1404af960: sete al
    rax = t187;

    // 0x1404af963: and eax, edx
    rax = t188;

    // 0x1404af96b: setb r8b
    r8 = t189;

    // 0x1404af96f: or r8d, eax
    r8 = t190;

    // 0x1404af977: seta al
    rax = t191;

    // 0x1404af984: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5547;

    // 0x1404af98b: mov r12, qword ptr [rbp - 0x138]
    r12 = v5712;

    // 0x1404af996: or edi, ebx
    rdi = t192;

    // 0x1404af998: neg edi
    rdi = t193;

    // 0x1404af9a2: sete dl
    rdx = t194;

    // 0x1404af9a5: and edx, ebx
    rdx = t195;

    // 0x1404af9a7: or edx, eax
    rdx = t196;

    // 0x1404af9a9: or edx, r14d
    rdx = t197;

    // 0x1404af9ac: add r8d, r11d
    r8 = t198;

    // 0x1404af9af: sub r8d, edx
    r8 = t199;

    // 0x1404af9b2: add r8d, 0x32ba
    r8 = t200;

    // 0x1404af9b9: shl r8, 0x32
    r8 = t201;

    // 0x1404af9c7: and rcx, rax
    rcx = t202;

    // 0x1404af9ca: sub rcx, r9
    rcx = t203;

    // 0x1404af9cd: add rcx, r8
    rcx = t204;

    // 0x1404af9da: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5568;

    // 0x1404af9f1: imul rcx, qword ptr [rbp - 8]
    rcx = v7913;

    // 0x1404af9f6: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3341;

    // 0x1404af9fd: sub rbx, r9
    rbx = t205;

    // 0x1404afa00: sub rbx, rcx
    rbx = t206;

    // 0x1404afa03: mov rdi, rbx
    rdi = v7956;

    // 0x1404afa06: imul rdi, qword ptr [rbp - 0x38]
    rdi = t207;

    // 0x1404afa0b: xor rsi, r10
    rsi = t208;

    // 0x1404afa0e: sub rsi, r9
    rsi = t209;

    // 0x1404afa11: sub rsi, rcx
    rsi = t210;

    // 0x1404afa14: sub rsi, rdi
    rsi = t211;

    // 0x1404afa17: imul rsi, qword ptr [rbp - 0x20]
    rsi = v7993;

    // 0x1404afa1c: lea rdx, [r9 + rcx]
    rdx = t212;

    // 0x1404afa20: lea rax, [rdi + rsi]
    rax = t213;

    // 0x1404afa24: add rdx, rax
    rdx = t214;

    // 0x1404afa27: sub rbx, rax
    rbx = t215;

    // 0x1404afa2a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3406;

    // 0x1404afa31: sub rax, r9
    rax = t216;

    // 0x1404afa41: mov r9, r11
    r9 = v7923;

    // 0x1404afa44: add rax, r8
    rax = t217;

    // 0x1404afa47: sub rax, rcx
    rax = t218;

    // 0x1404afa4a: sub rax, rdi
    rax = t219;

    // 0x1404afa4d: sub rax, rsi
    rax = t220;

    // 0x1404afa50: mov rcx, rbx
    rcx = v8017;

    // 0x1404afa53: imul rcx, qword ptr [rbp - 0x10]
    rcx = t221;

    // 0x1404afa58: sub rax, rcx
    rax = t222;

    // 0x1404afa65: add rsi, rax
    rsi = t223;

    // 0x1404afa68: add rdx, rcx
    rdx = t224;

    // 0x1404afa6b: sub rbx, rcx
    rbx = t225;

    // 0x1404afa73: add rdx, rsi
    rdx = v8102;

    // 0x1404afa76: sub rbx, rsi
    rbx = v8110;

    // 0x1404afa79: mov rax, qword ptr [rbp - 0x80]
    rax = v7188;

    // 0x1404afa7d: or rax, qword ptr [rbp - 0x68]
    rax = v7208;

    // 0x1404afa89: add rbx, rdx
    rbx = v8122;

    // 0x1404afa91: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2945;

    // 0x1404afa95: mov rsi, rdx
    rsi = v8172;

    // 0x1404afaa9: mov rax, r11
    rax = v8197;

    // 0x1404afab7: mov rdi, r13
    rdi = v8210;

    // 0x1404afac5: add rdi, r14
    rdi = v8223;

    // 0x1404afac8: mov r12, rdi
    r12 = v8227;

    // 0x1404afacb: add rdi, rax
    rdi = v8203;

    // 0x1404afad7: mov r10, r15
    r10 = v7455;

    // 0x1404afadd: mov r15, qword ptr [rbp - 0x60]
    r15 = v3354;

    // 0x1404afae1: sub r15, r10
    r15 = t226;

    // 0x1404afae8: imul r15, qword ptr [rbp - 0x18]
    r15 = v8273;

    // 0x1404afaed: add r10, r15
    r10 = t227;

    // 0x1404afb52: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2945;

    // 0x1404afb66: mov rdx, rax
    rdx = v8313;

    // 0x1404afc04: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2673;

    // 0x1404afc0b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7387;

    // 0x1404afc3c: sub rcx, r10
    rcx = t228;

    // 0x1404afc3f: add rcx, r14
    rcx = t229;

    // 0x1404afc42: mov r14, qword ptr [rbp - 8]
    r14 = v6081;

    // 0x1404afc46: imul rcx, r14
    rcx = v8859;

    // 0x1404afc4a: add r15, rcx
    r15 = t230;

    // 0x1404afc4d: mov r11, qword ptr [rbp - 0x60]
    r11 = v8273;

    // 0x1404afc51: sub r11, r15
    r11 = t231;

    // 0x1404afc54: mov rax, qword ptr [rbp - 0x10]
    rax = v6674;

    // 0x1404afc58: mov r13, qword ptr [rbp - 0x38]
    r13 = v6125;

    // 0x1404afc5c: or rax, r13
    rax = t232;

    // 0x1404afc5f: mov r15, qword ptr [rbp - 0x20]
    r15 = v6536;

    // 0x1404afc63: or rax, r15
    rax = t233;

    // 0x1404afc66: imul rax, r11
    rax = t234;

    // 0x1404afc6a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3380;

    // 0x1404afc6e: mov rsi, rbx
    rsi = v8915;

    // 0x1404afc71: shr rsi, 0x27
    rsi = t235;

    // 0x1404afc75: mov edi, esi
    rdi = t236;

    // 0x1404afc77: or edi, 7
    rdi = t237;

    // 0x1404afc7a: lea r8, [rbx - 1]
    r8 = t238;

    // 0x1404afc88: and r8, rdx
    r8 = t239;

    // 0x1404afc91: setne r9b
    r9 = t240;

    // 0x1404afc95: add r9d, esi
    r9 = t241;

    // 0x1404afc98: and rdx, rbx
    rdx = t242;

    // 0x1404afc9b: mov r12, rbx
    r12 = v8915;

    // 0x1404afca1: sbb r9d, edi
    r9 = t243;

    // 0x1404afca4: add r9d, 7
    r9 = t244;

    // 0x1404afca8: shl r9, 0x27
    r9 = t245;

    // 0x1404afcac: sub rdx, r10
    rdx = t246;

    // 0x1404afcaf: add rdx, r9
    rdx = t247;

    // 0x1404afcb2: sub rdx, rax
    rdx = t248;

    // 0x1404afcb5: sub rdx, rcx
    rdx = t249;

    // 0x1404afcb8: add rcx, r10
    rcx = t250;

    // 0x1404afcbb: sub r11, rax
    r11 = t251;

    // 0x1404afcbe: add rcx, rax
    rcx = t252;

    // 0x1404afcc1: mov r8, qword ptr [rbp - 0x28]
    r8 = v7049;

    // 0x1404afcc9: sub r11, rdx
    r11 = v9056;

    // 0x1404afccc: add rcx, rdx
    rcx = v9064;

    // 0x1404afccf: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8140;

    // 0x1404afcd7: add rcx, r11
    rcx = v9086;

    // 0x1404afcda: mov r10, qword ptr [rbp - 0x100]
    r10 = v2673;

    // 0x1404afce5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5568;

    // 0x1404afcf0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3367;

    // 0x1404afcf4: mov r9, qword ptr [rbp - 0x58]
    r9 = v2945;

    // 0x1404afcf8: sub rdx, r9
    rdx = v9127;

    // 0x1404afd01: mov rax, qword ptr [rbp - 0x108]
    rax = v2813;

    // 0x1404afd08: or rax, rcx
    rax = v9148;

    // 0x1404afd0b: or rax, rbx
    rax = v9150;

    // 0x1404afd15: imul rdx, rax
    rdx = v9131;

    // 0x1404afd19: add rdx, r9
    rdx = v9175;

    // 0x1404afd2d: mov rdx, r12
    rdx = v8981;

    // 0x1404afd30: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x1404afd37: sub rdx, rdi
    rdx = t253;

    // 0x1404afd3a: sub rdx, rax
    rdx = t254;

    // 0x1404afd47: add rsi, rdx
    rsi = t255;

    // 0x1404afd4a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5304;

    // 0x1404afd51: or rdx, rcx
    rdx = v9141;

    // 0x1404afd54: or rdx, r15
    rdx = v8902;

    // 0x1404afd57: or rdx, r8
    rdx = v9246;

    // 0x1404afd5a: mov r11, r8
    r11 = v9072;

    // 0x1404afd5d: or rdx, r13
    rdx = t256;

    // 0x1404afd60: mov r9, rbx
    r9 = v9094;

    // 0x1404afd63: or rdx, rbx
    rdx = v9262;

    // 0x1404afd66: mov r8, qword ptr [rbp - 0x10]
    r8 = v6674;

    // 0x1404afd6a: or rdx, r8
    rdx = t257;

    // 0x1404afd6d: imul rdx, rsi
    rdx = t258;

    // 0x1404afd81: add rdx, r12
    rdx = t259;

    // 0x1404afd88: mov rax, r14
    rax = v8867;

    // 0x1404afd8e: mov r14, rax
    r14 = v9330;

    // 0x1404afd91: mov rax, r11
    rax = v9260;

    // 0x1404afd94: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5144;

    // 0x1404afd9b: or rax, r11
    rax = v9341;

    // 0x1404afd9e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5248;

    // 0x1404afda5: or rax, rbx
    rax = v9350;

    // 0x1404afda8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5025;

    // 0x1404afdaf: or rax, rdx
    rax = v9359;

    // 0x1404afdb2: or rax, r9
    rax = v9269;

    // 0x1404afdb5: mov rcx, r14
    rcx = v9337;

    // 0x1404afdb8: or rcx, r13
    rcx = t260;

    // 0x1404afdbf: or rcx, r8
    rcx = t261;

    // 0x1404afdc2: or rcx, rax
    rcx = v9395;

    // 0x1404afdcf: imul rax, rcx
    rax = t262;

    // 0x1404afddd: add rcx, rax
    rcx = t263;

    // 0x1404afde0: imul rcx, rdi
    rcx = t264;

    // 0x1404afdeb: mov r15, qword ptr [rbp - 0x88]
    r15 = v3497;

    // 0x1404afdf2: mov ecx, r15d
    rcx = t265;

    // 0x1404afdf5: and ecx, 0x7eb92
    rcx = t266;

    // 0x1404afdfb: add rcx, rcx
    rcx = t267;

    // 0x1404afe08: lea rax, [r15 + rsi]
    rax = t268;

    // 0x1404afe0c: mov r8, rax
    r8 = v9463;

    // 0x1404afe0f: sub rax, rcx
    rax = t269;

    // 0x1404afe1c: and r8, rcx
    r8 = t270;

    // 0x1404afe1f: mov rdi, r15
    rdi = v9440;

    // 0x1404afe22: shr rdi, 0x21
    rdi = t271;

    // 0x1404afe26: mov r9, r15
    r9 = v9440;

    // 0x1404afe29: shr r9, 0x20
    r9 = t272;

    // 0x1404afe2d: and r9d, 0x311a32b9
    r9 = t273;

    // 0x1404afe37: adc edi, 0
    rdi = t274;

    // 0x1404afe3a: and rax, rcx
    rax = t275;

    // 0x1404afe40: sbb edi, r9d
    rdi = t276;

    // 0x1404afe43: add edi, 0x588d195c
    rdi = t277;

    // 0x1404afe49: shl rdi, 0x21
    rdi = t278;

    // 0x1404afe4d: or rdi, rax
    rdi = t279;

    // 0x1404afe6e: xor r14, r15
    r14 = t280;

    // 0x1404afe71: mov r9, rbx
    r9 = v9350;

    // 0x1404afe74: or r9, r11
    r9 = v9341;

    // 0x1404afe77: or r9, rdx
    r9 = v9359;

    // 0x1404afe7a: mov rcx, r9
    rcx = v9609;

    // 0x1404afe7d: mov rax, qword ptr [rbp - 0xf8]
    rax = v3393;

    // 0x1404afe84: mov r8, qword ptr [rbp - 0x70]
    r8 = v3510;

    // 0x1404afe88: sub r8, rax
    r8 = t281;

    // 0x1404afe8b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5265;

    // 0x1404afe8f: mov r15, rdx
    r15 = v9630;

    // 0x1404afe92: imul r15, r8
    r15 = v9622;

    // 0x1404afe9a: lea rbx, [rax + r15]
    rbx = t282;

    // 0x1404afe9e: sub r12, rbx
    r12 = t283;

    // 0x1404afea8: mov r9, qword ptr [rbp - 8]
    r9 = v6081;

    // 0x1404afeac: imul r12, r9
    r12 = v9651;

    // 0x1404afeb7: sub r8, r15
    r8 = t284;

    // 0x1404afeba: sub r8, r12
    r8 = t285;

    // 0x1404afec1: mov rax, qword ptr [rbp - 0x110]
    rax = v3328;

    // 0x1404afec8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5824;

    // 0x1404afee3: imul r15, r13
    r15 = t286;

    // 0x1404afee7: add rsi, r15
    rsi = t287;

    // 0x1404afeee: mov rax, qword ptr [rbp - 0xb8]
    rax = v6705;

    // 0x1404afef5: sub rax, rsi
    rax = t288;

    // 0x1404aff02: add r10, rax
    r10 = t289;

    // 0x1404aff0f: imul rsi, rdx
    rsi = v9790;

    // 0x1404aff13: mov r11, rdx
    r11 = v9630;

    // 0x1404aff23: imul rax, r9
    rax = v9800;

    // 0x1404aff2b: mov rdx, r8
    rdx = v9695;

    // 0x1404aff2e: imul rdx, r13
    rdx = t290;

    // 0x1404aff42: imul r9, r13
    r9 = t291;

    // 0x1404aff4d: mov rax, qword ptr [rbp - 0x50]
    rax = v3380;

    // 0x1404aff51: sub rax, rbx
    rax = t292;

    // 0x1404aff54: sub rax, r12
    rax = t293;

    // 0x1404aff57: sub rax, rdx
    rax = t294;

    // 0x1404aff5a: mov r12, rdx
    r12 = v9825;

    // 0x1404aff64: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6536;

    // 0x1404aff68: imul rax, rdx
    rax = v9880;

    // 0x1404aff6c: mov r13, rax
    r13 = v9903;

    // 0x1404aff73: sub rsi, r9
    rsi = t295;

    // 0x1404aff80: lea r9, [rsi + rax]
    r9 = t296;

    // 0x1404aff84: imul r9, rdx
    r9 = v9930;

    // 0x1404aff8c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3419;

    // 0x1404aff93: sub rdx, rdi
    rdx = t297;

    // 0x1404aff96: mov rax, qword ptr [rbp - 0x10]
    rax = v6674;

    // 0x1404aff9a: mov r8, rcx
    r8 = v9616;

    // 0x1404aff9d: or r8, rax
    r8 = v9957;

    // 0x1404affa0: lea rcx, [r12 + r13]
    rcx = t298;

    // 0x1404affab: mov r12, qword ptr [rbp - 0x70]
    r12 = v9695;

    // 0x1404affaf: sub r12, rcx
    r12 = t299;

    // 0x1404affb6: imul r12, rax
    r12 = t300;

    // 0x1404affba: imul r10, rax
    r10 = t301;

    // 0x1404affc5: sub rsi, r9
    rsi = t302;

    // 0x1404affd2: add rcx, rsi
    rcx = t303;

    // 0x1404affd5: imul rcx, rax
    rcx = t304;

    // 0x1404affdd: or rax, r11
    rax = t305;

    // 0x1404affe0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9377;

    // 0x1404affe4: or rax, rcx
    rax = t306;

    // 0x1404affe7: imul rax, rdx
    rax = t307;

    // 0x1404affeb: sub r14, rdi
    r14 = t308;

    // 0x1404affee: add rdi, rax
    rdi = t309;

    // 0x1404afff1: sub r14, rax
    r14 = t310;

    // 0x1404afff4: sub rdx, rax
    rdx = t311;

    // 0x1404afff7: mov rax, rdx
    rax = v10098;

    // 0x1404afffa: mov r9, qword ptr [rbp - 0x28]
    r9 = v7049;

    // 0x1404b0002: add rdi, r14
    rdi = v10082;

    // 0x1404b0005: sub rax, r14
    rax = v10106;

    // 0x1404b0008: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8140;

    // 0x1404b0010: add rax, rdi
    rax = v10114;

    // 0x1404b0013: mov r11, qword ptr [rbp - 0x100]
    r11 = v2673;

    // 0x1404b0021: mov rdx, r8
    rdx = v9961;

    // 0x1404b0024: or rdx, rcx
    rdx = t312;

    // 0x1404b0035: mov r8, qword ptr [rbp - 0x58]
    r8 = v2945;

    // 0x1404b004b: mov rcx, rdx
    rcx = v10176;

    // 0x1404b0052: add rcx, rdi
    rcx = v10172;

    // 0x1404b005f: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5568;

    // 0x1404b0076: mov r10, qword ptr [rbp - 0x150]
    r10 = v3458;

    // 0x1404b0082: and rdi, r10
    rdi = t313;

    // 0x1404b0085: or rax, rdi
    rax = t314;

    // 0x1404b0090: add rax, rdi
    rax = v10228;

    // 0x1404b00a5: add rax, rdx
    rax = v10241;

    // 0x1404b00a8: add r8, rdx
    r8 = v10251;

    // 0x1404b00af: add rcx, rax
    rcx = v10275;

    // 0x1404b00b2: sub r8, rax
    r8 = v10267;

    // 0x1404b00b9: add r8, rcx
    r8 = v10279;

    // 0x1404b00c3: mov rax, qword ptr [rbp - 0x160]
    rax = v3260;

    // 0x1404b00d1: add rax, qword ptr [rbp - 0x118]
    rax = t315;

    // 0x1404b00d8: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9157;

    // 0x1404b00df: imul rax, rdi
    rax = v10328;

    // 0x1404b00e3: add rax, qword ptr [rbp - 0x128]
    rax = t316;

    // 0x1404b00f1: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3445;

    // 0x1404b010c: imul rax, rdi
    rax = v10373;

    // 0x1404b0110: mov r8, qword ptr [rbp - 0x98]
    r8 = v4662;

    // 0x1404b0129: or r14b, r10b
    r14 = t317;

    // 0x1404b012c: mov rax, r10
    rax = v10217;

    // 0x1404b012f: and rax, 0xffffffffffffff00
    rax = t318;

    // 0x1404b0135: movzx ecx, r14b
    rcx = t319;

    // 0x1404b0139: or rcx, rax
    rcx = t320;

    // 0x1404b013c: sub r10, rcx
    r10 = t321;

    // 0x1404b013f: imul r10, rdi
    r10 = v10448;

    // 0x1404b0143: add r10, rcx
    r10 = t322;

    // 0x1404b014d: mov rax, qword ptr [rbp - 0x168]
    rax = v3471;

    // 0x1404b0154: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4310;

    // 0x1404b015b: sub rax, rcx
    rax = t323;

    // 0x1404b015e: imul rax, rdi
    rax = v10483;

    // 0x1404b0162: add rax, rcx
    rax = t324;

    // 0x1404b016c: mov rcx, r8
    rcx = v10385;

    // 0x1404b016f: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t325;

    // 0x1404b0176: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9672;

    // 0x1404b017d: sub rcx, rdx
    rcx = t326;

    // 0x1404b0180: sub rcx, qword ptr [rbp - 0x60]
    rcx = t327;

    // 0x1404b0184: sub rcx, qword ptr [rbp - 0xc8]
    rcx = t328;

    // 0x1404b018b: sub rcx, qword ptr [rbp - 0x50]
    rcx = t329;

    // 0x1404b018f: sub rcx, r12
    rcx = t330;

    // 0x1404b0196: mov r8, r9
    r8 = v10108;

    // 0x1404b0199: mov rax, qword ptr [rbp - 0x70]
    rax = v9983;

    // 0x1404b019d: sub rax, r12
    rax = t331;

    // 0x1404b01a0: sub rax, rcx
    rax = v10574;

    // 0x1404b01a7: add rdx, qword ptr [rbp - 0xe0]
    rdx = t332;

    // 0x1404b01ae: add rdx, qword ptr [rbp - 0xd0]
    rdx = t333;

    // 0x1404b01b5: add rdx, r12
    rdx = t334;

    // 0x1404b01b8: add rdx, rcx
    rdx = v10610;

    // 0x1404b01bb: add rdx, rax
    rdx = v10618;

    // 0x1404b01c5: mov rax, qword ptr [rbp - 0xc0]
    rax = v7277;

    // 0x1404b01cc: sub rax, qword ptr [rbp - 0x30]
    rax = t335;

    // 0x1404b01d0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10006;

    // 0x1404b01d7: sub rax, rdx
    rax = t336;

    // 0x1404b01da: mov rcx, rax
    rcx = v10657;

    // 0x1404b01e7: add rax, rcx
    rax = t337;

    // 0x1404b01ea: add r15, qword ptr [rbp - 0x90]
    r15 = t338;

    // 0x1404b01f1: add r15, rdx
    r15 = t339;

    // 0x1404b01fe: add rcx, r15
    rcx = t340;

    // 0x1404b0201: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7208;

    // 0x1404b0209: add rcx, rax
    rcx = v10695;

    // 0x1404b0224: add rax, qword ptr [rbp - 0xe8]
    rax = t341;

    // 0x1404b023c: imul rcx, qword ptr [rbp - 0x18]
    rcx = v10757;

    // 0x1404b0241: mov r9, qword ptr [rbp - 0x38]
    r9 = v10039;

    // 0x1404b0245: sub rsi, r9
    rsi = t342;

    // 0x1404b0252: add rdx, rsi
    rdx = t343;

    // 0x1404b0259: sub rsi, rdx
    rsi = v10765;

    // 0x1404b0266: add rax, rsi
    rax = t344;

    // 0x1404b026e: sub rsi, rax
    rsi = v10787;

    // 0x1404b0271: mov r8, rax
    r8 = v10805;

    // 0x1404b027e: add rax, rsi
    rax = t345;

    // 0x1404b0290: add rcx, qword ptr [rbp - 0x88]
    rcx = t346;

    // 0x1404b0297: add rcx, qword ptr [rbp - 0x20]
    rcx = t347;

    // 0x1404b029b: add rcx, r9
    rcx = t348;

    // 0x1404b029e: add rcx, rdx
    rcx = v10865;

    // 0x1404b02a1: add rcx, r8
    rcx = v10873;

    // 0x1404b02a4: add rcx, rax
    rcx = v10881;

    // 0x1404b02b1: add rax, rcx
    rax = t349;

    // 0x1404b02b4: add rax, qword ptr [rbp - 0x48]
    rax = t350;

    // 0x1404b02b8: mov r12, r11
    r12 = v10144;

    // 0x1404b02c2: pop rbp
    rbp = v2057;

    // 0x1403e291b: mov rsp, r12
    rsp = v10915;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8162;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9100;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9179;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9309;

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
    r9 = v10136;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10299;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10342;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10387;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10460;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10495;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10626;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v10943;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v10943;

    // 0x140016112: imul r9, r8
    r9 = t351;

    // 0x140016116: mov r10, r9
    r10 = v11059;

    // 0x140016119: shr r10, 0x20
    r10 = t352;

    // 0x14001611d: mov rcx, r9
    rcx = v11059;

    // 0x140016120: shr rcx, 0x3c
    rcx = t353;

    // 0x140016124: shr r10, cl
    r10 = t354;

    // 0x140016127: xor r10, r9
    r10 = t355;

    // 0x14001612a: imul r10, r8
    r10 = t356;

    // 0x14001612e: xor r10, rax
    r10 = t357;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t358;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t359;

    // 0x140016155: xor rcx, rax
    rcx = t360;

    // 0x140016158: xor rcx, rdx
    rcx = t361;

    // 0x140016165: imul rax, r10
    rax = t362;

    // 0x140016170: sub rdx, rax
    rdx = t363;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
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
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t378;
    *(uint8_t*)0x7fff001fee96 = t379;
    *(uint8_t*)0x7fff001fee95 = t380;
    *(uint8_t*)0x7fff001fee94 = t381;
    *(uint8_t*)0x7fff001fee93 = t382;
    *(uint8_t*)0x7fff001fee92 = t383;
    *(uint8_t*)0x7fff001fee91 = t384;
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
    *(uint8_t*)0x7fff001feecf = t385;
    *(uint8_t*)0x7fff001feece = t386;
    *(uint8_t*)0x7fff001feecd = t387;
    *(uint8_t*)0x7fff001feecc = t388;
    *(uint8_t*)0x7fff001feecb = t389;
    *(uint8_t*)0x7fff001feeca = t390;
    *(uint8_t*)0x7fff001feec9 = t391;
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
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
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
    *(uint8_t*)0x7fff001fef2f = t399;
    *(uint8_t*)0x7fff001fef2e = t400;
    *(uint8_t*)0x7fff001fef2d = t401;
    *(uint8_t*)0x7fff001fef2c = t402;
    *(uint8_t*)0x7fff001fef2b = t403;
    *(uint8_t*)0x7fff001fef2a = t404;
    *(uint8_t*)0x7fff001fef29 = t405;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t406;
    *(uint8_t*)0x7fff001fef3e = t407;
    *(uint8_t*)0x7fff001fef3d = t408;
    *(uint8_t*)0x7fff001fef3c = t409;
    *(uint8_t*)0x7fff001fef3b = t410;
    *(uint8_t*)0x7fff001fef3a = t411;
    *(uint8_t*)0x7fff001fef39 = t412;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t413;
    *(uint8_t*)0x7fff001fef46 = t414;
    *(uint8_t*)0x7fff001fef45 = t415;
    *(uint8_t*)0x7fff001fef44 = t416;
    *(uint8_t*)0x7fff001fef43 = t417;
    *(uint8_t*)0x7fff001fef42 = t418;
    *(uint8_t*)0x7fff001fef41 = t419;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t427;
    *(uint8_t*)0x7fff001fef96 = t428;
    *(uint8_t*)0x7fff001fef95 = t429;
    *(uint8_t*)0x7fff001fef94 = t430;
    *(uint8_t*)0x7fff001fef93 = t431;
    *(uint8_t*)0x7fff001fef92 = t432;
    *(uint8_t*)0x7fff001fef91 = t433;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t434;
    *(uint8_t*)0x7fff001fef9e = t435;
    *(uint8_t*)0x7fff001fef9d = t436;
    *(uint8_t*)0x7fff001fef9c = t437;
    *(uint8_t*)0x7fff001fef9b = t438;
    *(uint8_t*)0x7fff001fef9a = t439;
    *(uint8_t*)0x7fff001fef99 = t440;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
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

    // 0x140391ac9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400950ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400950bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404ae8f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t420;
    *(uint8_t*)0x7fff001fee36 = t421;
    *(uint8_t*)0x7fff001fee35 = t422;
    *(uint8_t*)0x7fff001fee34 = t423;
    *(uint8_t*)0x7fff001fee33 = t424;
    *(uint8_t*)0x7fff001fee32 = t425;
    *(uint8_t*)0x7fff001fee31 = t426;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404ae920: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf00f0a10f09358e3;

    // 0x1404ae926: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v2813;

    // 0x1404ae939: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf00f0a10f09358e4;

    // 0x1404ae9f2: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2945;

    // 0x1404aea18: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3001;

    // 0x1404aea6e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404aea86: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1404aeac1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x48;
    *(uint8_t*)0x7fff001fecd6 = 0xa7;
    *(uint8_t*)0x7fff001fecd5 = 0xd1;
    *(uint8_t*)0x7fff001fecd4 = 0xf3;
    *(uint8_t*)0x7fff001fecd3 = 0x35;
    *(uint8_t*)0x7fff001fecd2 = 0x37;
    *(uint8_t*)0x7fff001fecd1 = 0x6b;
    *(uint64_t*)0x7fff001fecd0 = v3260;

    // 0x1404aeae6: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2845;

    // 0x1404aeaf2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x1a;
    *(uint8_t*)0x7fff001fed26 = 0x40;
    *(uint8_t*)0x7fff001fed25 = 0xd1;
    *(uint8_t*)0x7fff001fed24 = 0x15;
    *(uint8_t*)0x7fff001fed23 = 0x77;
    *(uint8_t*)0x7fff001fed22 = 0x8b;
    *(uint8_t*)0x7fff001fed21 = 0xa;
    *(uint64_t*)0x7fff001fed20 = v3328;

    // 0x1404aeafe: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t448;
    *(uint8_t*)0x7fff001feda6 = t449;
    *(uint8_t*)0x7fff001feda5 = t450;
    *(uint8_t*)0x7fff001feda4 = t451;
    *(uint8_t*)0x7fff001feda3 = t452;
    *(uint8_t*)0x7fff001feda2 = t453;
    *(uint8_t*)0x7fff001feda1 = t454;
    *(uint64_t*)0x7fff001feda0 = v3341;

    // 0x1404aeb0a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t455;
    *(uint8_t*)0x7fff001fedd6 = t456;
    *(uint8_t*)0x7fff001fedd5 = t457;
    *(uint8_t*)0x7fff001fedd4 = t458;
    *(uint8_t*)0x7fff001fedd3 = t459;
    *(uint8_t*)0x7fff001fedd2 = t460;
    *(uint8_t*)0x7fff001fedd1 = t461;
    *(uint64_t*)0x7fff001fedd0 = v3354;

    // 0x1404aeb13: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3367;

    // 0x1404aeb1c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t462;
    *(uint8_t*)0x7fff001fede6 = t463;
    *(uint8_t*)0x7fff001fede5 = t464;
    *(uint8_t*)0x7fff001fede4 = t465;
    *(uint8_t*)0x7fff001fede3 = t466;
    *(uint8_t*)0x7fff001fede2 = t467;
    *(uint8_t*)0x7fff001fede1 = t468;
    *(uint64_t*)0x7fff001fede0 = v3380;

    // 0x1404aeb28: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t469;
    *(uint8_t*)0x7fff001fed3e = t470;
    *(uint8_t*)0x7fff001fed3d = t471;
    *(uint8_t*)0x7fff001fed3c = t472;
    *(uint8_t*)0x7fff001fed3b = t473;
    *(uint8_t*)0x7fff001fed3a = t474;
    *(uint8_t*)0x7fff001fed39 = t475;
    *(uint64_t*)0x7fff001fed38 = v3393;

    // 0x1404aeb37: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3406;

    // 0x1404aeb46: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t476;
    *(uint8_t*)0x7fff001fed46 = t477;
    *(uint8_t*)0x7fff001fed45 = t478;
    *(uint8_t*)0x7fff001fed44 = t479;
    *(uint8_t*)0x7fff001fed43 = t480;
    *(uint8_t*)0x7fff001fed42 = t481;
    *(uint8_t*)0x7fff001fed41 = t482;
    *(uint64_t*)0x7fff001fed40 = v3419;

    // 0x1404aeb55: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t483;
    *(uint8_t*)0x7fff001fed1e = t484;
    *(uint8_t*)0x7fff001fed1d = t485;
    *(uint8_t*)0x7fff001fed1c = t486;
    *(uint8_t*)0x7fff001fed1b = t487;
    *(uint8_t*)0x7fff001fed1a = t488;
    *(uint8_t*)0x7fff001fed19 = t489;
    *(uint64_t*)0x7fff001fed18 = v3432;

    // 0x1404aeb64: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3445;

    // 0x1404aeb73: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t490;
    *(uint8_t*)0x7fff001fece6 = t491;
    *(uint8_t*)0x7fff001fece5 = t492;
    *(uint8_t*)0x7fff001fece4 = t493;
    *(uint8_t*)0x7fff001fece3 = t494;
    *(uint8_t*)0x7fff001fece2 = t495;
    *(uint8_t*)0x7fff001fece1 = t496;
    *(uint64_t*)0x7fff001fece0 = v3458;

    // 0x1404aeb82: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3471;

    // 0x1404aeb91: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t497;
    *(uint8_t*)0x7fff001fee16 = t498;
    *(uint8_t*)0x7fff001fee15 = t499;
    *(uint8_t*)0x7fff001fee14 = t500;
    *(uint8_t*)0x7fff001fee13 = t501;
    *(uint8_t*)0x7fff001fee12 = t502;
    *(uint8_t*)0x7fff001fee11 = t503;
    *(uint64_t*)0x7fff001fee10 = v3484;

    // 0x1404aeb9d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t504;
    *(uint8_t*)0x7fff001fedae = t505;
    *(uint8_t*)0x7fff001fedad = t506;
    *(uint8_t*)0x7fff001fedac = t507;
    *(uint8_t*)0x7fff001fedab = t508;
    *(uint8_t*)0x7fff001fedaa = t509;
    *(uint8_t*)0x7fff001feda9 = t510;
    *(uint64_t*)0x7fff001feda8 = v3497;

    // 0x1404aebac: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t511;
    *(uint8_t*)0x7fff001fedc6 = t512;
    *(uint8_t*)0x7fff001fedc5 = t513;
    *(uint8_t*)0x7fff001fedc4 = t514;
    *(uint8_t*)0x7fff001fedc3 = t515;
    *(uint8_t*)0x7fff001fedc2 = t516;
    *(uint8_t*)0x7fff001fedc1 = t517;
    *(uint64_t*)0x7fff001fedc0 = v3510;

    // 0x1404aebb8: mov qword ptr [rdx + r15], rax
    *(uint64_t*)0x7fff001fed00 = v3523;

    // 0x1404aebf3: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3591;

    // 0x1404aec14: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3621;

    // 0x1404aec89: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3750;

    // 0x1404aecc4: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3820;

    // 0x1404aecff: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3890;

    // 0x1404aed12: movzx eax, r13b
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x1404aed16: or edx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1404aed18: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t521;
    *(uint8_t*)0x7fff001fedfa = t522;
    *(uint8_t*)0x7fff001fedf9 = t523;
    *(uint32_t*)0x7fff001fedf8 = v3930;

    // 0x1404aed52: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3996;

    // 0x1404aed5c: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xb7;
    *(uint8_t*)0x7fff001fed0e = 0x58;
    *(uint8_t*)0x7fff001fed0d = 0xae;
    *(uint8_t*)0x7fff001fed0c = 0xb;
    *(uint8_t*)0x7fff001fed0b = 0xca;
    *(uint8_t*)0x7fff001fed0a = 0xe8;
    *(uint8_t*)0x7fff001fed09 = 0x84;
    *(uint64_t*)0x7fff001fed08 = v4023;

    // 0x1404aed9a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4093;

    // 0x1404aedd2: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3189;

    // 0x1404aedd9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4174;

    // 0x1404aee52: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t524;
    *(uint8_t*)0x7fff001fed16 = t525;
    *(uint8_t*)0x7fff001fed15 = t526;
    *(uint8_t*)0x7fff001fed14 = t527;
    *(uint8_t*)0x7fff001fed13 = t528;
    *(uint8_t*)0x7fff001fed12 = t529;
    *(uint8_t*)0x7fff001fed11 = t530;
    *(uint64_t*)0x7fff001fed10 = v4310;

    // 0x1404aee88: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1404aef22: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4540;

    // 0x1404aef2e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4557;

    // 0x1404aef3a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4574;

    // 0x1404aef46: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4591;

    // 0x1404aef52: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4608;

    // 0x1404aef5e: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4625;

    // 0x1404aef6f: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x20;
    *(uint8_t*)0x7fff001fecee = 0x36;
    *(uint8_t*)0x7fff001feced = 0xc2;
    *(uint8_t*)0x7fff001fecec = 0x17;
    *(uint8_t*)0x7fff001feceb = 0x8a;
    *(uint8_t*)0x7fff001fecea = 0xc7;
    *(uint8_t*)0x7fff001fece9 = 0xcf;
    *(uint64_t*)0x7fff001fece8 = v4642;

    // 0x1404aef83: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xa4;
    *(uint8_t*)0x7fff001fed9e = 0xe7;
    *(uint8_t*)0x7fff001fed9d = 0xc5;
    *(uint8_t*)0x7fff001fed9c = 0xfc;
    *(uint8_t*)0x7fff001fed9b = 0x48;
    *(uint8_t*)0x7fff001fed9a = 0xc8;
    *(uint8_t*)0x7fff001fed99 = 0xac;
    *(uint64_t*)0x7fff001fed98 = v4662;

    // 0x1404aef8e: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4681;

    // 0x1404aefcd: mov qword ptr [rdx + r9], rcx
    *(uint64_t*)0x7fff001fed00 = v4754;

    // 0x1404aefe7: cmp r8, rcx
    *(bytes<0>*)<sym> = t531;

    // 0x1404aefee: mov qword ptr [r15 + r9], rcx
    *(uint64_t*)0x7fff001fed00 = v4802;

    // 0x1404aeff8: and edx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x1404af00e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t533;
    *(uint8_t*)0x7fff001fed7e = t534;
    *(uint8_t*)0x7fff001fed7d = t535;
    *(uint8_t*)0x7fff001fed7c = t536;
    *(uint8_t*)0x7fff001fed7b = t537;
    *(uint8_t*)0x7fff001fed7a = t538;
    *(uint8_t*)0x7fff001fed79 = t539;
    *(uint64_t*)0x7fff001fed78 = v4841;

    // 0x1404af0ad: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5025;

    // 0x1404af0e0: mov qword ptr [r10 + r15], r12
    *(uint8_t*)0x7fff001fed07 = t540;
    *(uint8_t*)0x7fff001fed06 = t541;
    *(uint8_t*)0x7fff001fed05 = t542;
    *(uint8_t*)0x7fff001fed04 = t543;
    *(uint8_t*)0x7fff001fed03 = t544;
    *(uint8_t*)0x7fff001fed02 = t545;
    *(uint8_t*)0x7fff001fed01 = t546;
    *(uint64_t*)0x7fff001fed00 = v4459;

    // 0x1404af0ec: mov qword ptr [r15 + rcx], r10
    *(uint8_t*)0x7fff001fed07 = t547;
    *(uint8_t*)0x7fff001fed06 = t548;
    *(uint8_t*)0x7fff001fed05 = t549;
    *(uint8_t*)0x7fff001fed04 = t550;
    *(uint8_t*)0x7fff001fed03 = t551;
    *(uint8_t*)0x7fff001fed02 = t552;
    *(uint8_t*)0x7fff001fed01 = t553;
    *(uint64_t*)0x7fff001fed00 = v5093;

    // 0x1404af10f: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5144;

    // 0x1404af159: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404af160: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v5248;

    // 0x1404af171: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5265;

    // 0x1404af185: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6491ddf177cf13ff;

    // 0x1404af18b: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5304;

    // 0x1404af19e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6491ddf177cf1400;

    // 0x1404af1d5: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x670ea10885d4a3c;

    // 0x1404af1e3: mov dword ptr [rsi + r12], ebx
    *(uint8_t*)0x7fff001fed03 = t521;
    *(uint8_t*)0x7fff001fed02 = t522;
    *(uint8_t*)0x7fff001fed01 = t523;
    *(uint32_t*)0x7fff001fed00 = v3930;

    // 0x1404af25e: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xcf;
    *(uint8_t*)0x7fff001fecf6 = 0x9d;
    *(uint8_t*)0x7fff001fecf5 = 0xc3;
    *(uint8_t*)0x7fff001fecf4 = 0x4a;
    *(uint8_t*)0x7fff001fecf3 = 0x2e;
    *(uint8_t*)0x7fff001fecf2 = 0xab;
    *(uint8_t*)0x7fff001fecf1 = 0xcd;
    *(uint64_t*)0x7fff001fecf0 = v5547;

    // 0x1404af2f8: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x1;
    *(uint8_t*)0x7fff001fecf9 = 0x60;
    *(uint64_t*)0x7fff001fecf8 = v5712;

    // 0x1404af357: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v5824;

    // 0x1404af436: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6081;

    // 0x1404af456: and ecx, edx
    *(bytes<0>*)<sym> = t554;

    // 0x1404af45b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t555;
    *(uint8_t*)0x7fff001fedfe = t556;
    *(uint8_t*)0x7fff001fedfd = t557;
    *(uint8_t*)0x7fff001fedfc = t558;
    *(uint8_t*)0x7fff001fedfb = t559;
    *(uint8_t*)0x7fff001fedfa = t560;
    *(uint8_t*)0x7fff001fedf9 = t561;
    *(uint64_t*)0x7fff001fedf8 = v6125;

    // 0x1404af48e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t562;
    *(uint8_t*)0x7fff001fed4e = t563;
    *(uint8_t*)0x7fff001fed4d = t564;
    *(uint8_t*)0x7fff001fed4c = t565;
    *(uint8_t*)0x7fff001fed4b = t566;
    *(uint8_t*)0x7fff001fed4a = t567;
    *(uint8_t*)0x7fff001fed49 = t568;
    *(uint64_t*)0x7fff001fed48 = v6196;

    // 0x1404af5b6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6536;

    // 0x1404af5d5: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fed00 = v6567;

    // 0x1404af5e4: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fed07 = t569;
    *(uint8_t*)0x7fff001fed06 = t570;
    *(uint8_t*)0x7fff001fed05 = t571;
    *(uint8_t*)0x7fff001fed04 = t572;
    *(uint8_t*)0x7fff001fed03 = t573;
    *(uint8_t*)0x7fff001fed02 = t574;
    *(uint8_t*)0x7fff001fed01 = t575;
    *(uint64_t*)0x7fff001fed00 = v6584;

    // 0x1404af5f3: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fed00 = v6599;

    // 0x1404af62e: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fed07 = t576;
    *(uint8_t*)0x7fff001fed06 = t577;
    *(uint8_t*)0x7fff001fed05 = t578;
    *(uint8_t*)0x7fff001fed04 = t579;
    *(uint8_t*)0x7fff001fed03 = t580;
    *(uint8_t*)0x7fff001fed02 = t581;
    *(uint8_t*)0x7fff001fed01 = t582;
    *(uint64_t*)0x7fff001fed00 = v6660;

    // 0x1404af632: and r10d, r15d
    *(bytes<0>*)<sym> = t583;

    // 0x1404af638: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t584;
    *(uint8_t*)0x7fff001fee26 = t585;
    *(uint8_t*)0x7fff001fee25 = t586;
    *(uint8_t*)0x7fff001fee24 = t587;
    *(uint8_t*)0x7fff001fee23 = t588;
    *(uint8_t*)0x7fff001fee22 = t589;
    *(uint8_t*)0x7fff001fee21 = t590;
    *(uint64_t*)0x7fff001fee20 = v6674;

    // 0x1404af646: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t591;
    *(uint8_t*)0x7fff001fed7e = t592;
    *(uint8_t*)0x7fff001fed7d = t593;
    *(uint8_t*)0x7fff001fed7c = t594;
    *(uint8_t*)0x7fff001fed7b = t595;
    *(uint8_t*)0x7fff001fed7a = t596;
    *(uint8_t*)0x7fff001fed79 = t597;
    *(uint64_t*)0x7fff001fed78 = v6705;

    // 0x1404af773: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7049;

    // 0x1404af7d8: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7188;

    // 0x1404af7e3: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7208;

    // 0x1404af81b: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x29;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x8b;
    *(uint8_t*)0x7fff001fed74 = 0xcf;
    *(uint8_t*)0x7fff001fed73 = 0xd8;
    *(uint8_t*)0x7fff001fed72 = 0x62;
    *(uint8_t*)0x7fff001fed71 = 0xe6;
    *(uint64_t*)0x7fff001fed70 = v7277;

    // 0x1404af863: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t598;
    *(uint8_t*)0x7fff001fedee = t599;
    *(uint8_t*)0x7fff001feded = t600;
    *(uint8_t*)0x7fff001fedec = t601;
    *(uint8_t*)0x7fff001fedeb = t602;
    *(uint8_t*)0x7fff001fedea = t603;
    *(uint8_t*)0x7fff001fede9 = t604;
    *(uint64_t*)0x7fff001fede8 = v7387;

    // 0x1404af871: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xbd;
    *(uint8_t*)0x7fff001fed96 = 0x4f;
    *(uint8_t*)0x7fff001fed95 = 0x9e;
    *(uint8_t*)0x7fff001fed94 = 0x9a;
    *(uint8_t*)0x7fff001fed93 = 0x78;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x8f;
    *(uint64_t*)0x7fff001fed90 = v5568;

    // 0x1404af8d4: mov ecx, r10d
    *(bytes<0>*)<sym> = t605;

    // 0x1404af8d7: and ecx, eax
    *(bytes<0>*)<sym> = t606;

    // 0x1404af8d9: add ecx, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x1404af8db: lea r11d, [r10 + rax]
    *(bytes<0>*)<sym> = t608;

    // 0x1404af8e4: and r11d, esi
    *(bytes<0>*)<sym> = t609;

    // 0x1404af8e7: neg ecx
    *(bytes<0>*)<sym> = t610;

    // 0x1404af8e9: add ecx, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x1404af8ec: add ecx, 0xac3270
    *(bytes<0>*)<sym> = t612;

    // 0x1404af8f2: and ecx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1404af902: and edi, 0x15aa7ba
    *(bytes<0>*)<sym> = t614;

    // 0x1404af90a: cmp r11d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x1404af912: cmp ecx, r11d
    *(bytes<0>*)<sym> = t616;

    // 0x1404af918: add r8d, edx
    *(bytes<0>*)<sym> = t617;

    // 0x1404af921: lea r11d, [r8 + r13]
    *(bytes<0>*)<sym> = t618;

    // 0x1404af928: sub r11d, edi
    *(bytes<0>*)<sym> = t619;

    // 0x1404af92b: sub r11d, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x1404af93d: and r12d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x1404af940: and esi, eax
    *(bytes<0>*)<sym> = t622;

    // 0x1404af950: and r14d, 0x2574
    *(bytes<0>*)<sym> = t623;

    // 0x1404af959: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t624;

    // 0x1404af963: and eax, edx
    *(bytes<0>*)<sym> = t625;

    // 0x1404af968: cmp r12d, r13d
    *(bytes<0>*)<sym> = t626;

    // 0x1404af96f: or r8d, eax
    *(bytes<0>*)<sym> = t627;

    // 0x1404af974: cmp esi, r12d
    *(bytes<0>*)<sym> = t628;

    // 0x1404af992: mov qword ptr [rdx + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7792;

    // 0x1404af996: or edi, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x1404af998: neg edi
    *(bytes<0>*)<sym> = t630;

    // 0x1404af99c: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t631;

    // 0x1404af9a5: and edx, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x1404af9a7: or edx, eax
    *(bytes<0>*)<sym> = t633;

    // 0x1404af9a9: or edx, r14d
    *(bytes<0>*)<sym> = t634;

    // 0x1404af9ac: add r8d, r11d
    *(bytes<0>*)<sym> = t635;

    // 0x1404af9af: sub r8d, edx
    *(bytes<0>*)<sym> = t636;

    // 0x1404af9b2: add r8d, 0x32ba
    *(bytes<0>*)<sym> = t637;

    // 0x1404afa81: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8140;

    // 0x1404afae4: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t638;
    *(uint8_t*)0x7fff001fedd6 = t639;
    *(uint8_t*)0x7fff001fedd5 = t640;
    *(uint8_t*)0x7fff001fedd4 = t641;
    *(uint8_t*)0x7fff001fedd3 = t642;
    *(uint8_t*)0x7fff001fedd2 = t643;
    *(uint8_t*)0x7fff001fedd1 = t644;
    *(uint64_t*)0x7fff001fedd0 = v8273;

    // 0x1404afb29: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afb33: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afb70: cmp r14, r12
    *(bytes<0>*)<sym> = v8223;

    // 0x1404afb77: cmp rax, r12
    *(bytes<0>*)<sym> = v8313;

    // 0x1404afbd8: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afbe2: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afbf4: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afc01: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afc0f: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t645;
    *(uint8_t*)0x7fff001fee46 = t646;
    *(uint8_t*)0x7fff001fee45 = t647;
    *(uint8_t*)0x7fff001fee44 = t648;
    *(uint8_t*)0x7fff001fee43 = t649;
    *(uint8_t*)0x7fff001fee42 = t650;
    *(uint8_t*)0x7fff001fee41 = t651;
    *(uint64_t*)0x7fff001fee40 = v8771;

    // 0x1404afc12: mov qword ptr [rsi + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t652;
    *(uint8_t*)0x7fff001fee4e = t653;
    *(uint8_t*)0x7fff001fee4d = t654;
    *(uint8_t*)0x7fff001fee4c = t655;
    *(uint8_t*)0x7fff001fee4b = t656;
    *(uint8_t*)0x7fff001fee4a = t657;
    *(uint8_t*)0x7fff001fee49 = t658;
    *(uint64_t*)0x7fff001fee48 = v8162;

    // 0x1404afc75: mov edi, esi
    *(bytes<0>*)<sym> = t659;

    // 0x1404afc77: or edi, 7
    *(bytes<0>*)<sym> = t660;

    // 0x1404afc8e: cmp r8, rdx
    *(bytes<0>*)<sym> = t661;

    // 0x1404afc95: add r9d, esi
    *(bytes<0>*)<sym> = t662;

    // 0x1404afc9e: cmp r8, rdx
    *(bytes<0>*)<sym> = t663;

    // 0x1404afca1: sbb r9d, edi
    *(bytes<0>*)<sym> = t664;

    // 0x1404afca4: add r9d, 7
    *(bytes<0>*)<sym> = t665;

    // 0x1404afce1: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t666;
    *(uint8_t*)0x7fff001fee76 = t667;
    *(uint8_t*)0x7fff001fee75 = t668;
    *(uint8_t*)0x7fff001fee74 = t669;
    *(uint8_t*)0x7fff001fee73 = t670;
    *(uint8_t*)0x7fff001fee72 = t671;
    *(uint8_t*)0x7fff001fee71 = t672;
    *(uint64_t*)0x7fff001fee70 = v9100;

    // 0x1404afd0e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9157;

    // 0x1404afd1c: mov qword ptr [r10 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9179;

    // 0x1404afd84: mov qword ptr [r10 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t673;
    *(uint8_t*)0x7fff001fee96 = t674;
    *(uint8_t*)0x7fff001fee95 = t675;
    *(uint8_t*)0x7fff001fee94 = t676;
    *(uint8_t*)0x7fff001fee93 = t677;
    *(uint8_t*)0x7fff001fee92 = t678;
    *(uint8_t*)0x7fff001fee91 = t679;
    *(uint64_t*)0x7fff001fee90 = v9309;

    // 0x1404afdbb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t680;
    *(uint8_t*)0x7fff001fedbe = t681;
    *(uint8_t*)0x7fff001fedbd = t682;
    *(uint8_t*)0x7fff001fedbc = t683;
    *(uint8_t*)0x7fff001fedbb = t684;
    *(uint8_t*)0x7fff001fedba = t685;
    *(uint8_t*)0x7fff001fedb9 = t686;
    *(uint64_t*)0x7fff001fedb8 = v9377;

    // 0x1404afde4: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t687;
    *(uint8_t*)0x7fff001feeee = t688;
    *(uint8_t*)0x7fff001feeed = t689;
    *(uint8_t*)0x7fff001feeec = t690;
    *(uint8_t*)0x7fff001feeeb = t691;
    *(uint8_t*)0x7fff001feeea = t692;
    *(uint8_t*)0x7fff001feee9 = t693;
    *(uint64_t*)0x7fff001feee8 = v9425;

    // 0x1404afdf2: mov ecx, r15d
    *(bytes<0>*)<sym> = t694;

    // 0x1404afdf5: and ecx, 0x7eb92
    *(bytes<0>*)<sym> = t695;

    // 0x1404afe2d: and r9d, 0x311a32b9
    *(bytes<0>*)<sym> = t696;

    // 0x1404afe34: cmp r8, rsi
    *(bytes<0>*)<sym> = t697;

    // 0x1404afe37: adc edi, 0
    *(bytes<0>*)<sym> = t698;

    // 0x1404afe3d: cmp r8, rax
    *(bytes<0>*)<sym> = t699;

    // 0x1404afe40: sbb edi, r9d
    *(bytes<0>*)<sym> = t700;

    // 0x1404afe43: add edi, 0x588d195c
    *(bytes<0>*)<sym> = t701;

    // 0x1404afe96: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t702;
    *(uint8_t*)0x7fff001fedd6 = t703;
    *(uint8_t*)0x7fff001fedd5 = t704;
    *(uint8_t*)0x7fff001fedd4 = t705;
    *(uint8_t*)0x7fff001fedd3 = t706;
    *(uint8_t*)0x7fff001fedd2 = t707;
    *(uint8_t*)0x7fff001fedd1 = t708;
    *(uint64_t*)0x7fff001fedd0 = v9634;

    // 0x1404afea1: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t709;
    *(uint8_t*)0x7fff001fed56 = t710;
    *(uint8_t*)0x7fff001fed55 = t711;
    *(uint8_t*)0x7fff001fed54 = t712;
    *(uint8_t*)0x7fff001fed53 = t713;
    *(uint8_t*)0x7fff001fed52 = t714;
    *(uint8_t*)0x7fff001fed51 = t715;
    *(uint64_t*)0x7fff001fed50 = v9649;

    // 0x1404afeb0: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = t716;
    *(uint8_t*)0x7fff001fed5e = t717;
    *(uint8_t*)0x7fff001fed5d = t718;
    *(uint8_t*)0x7fff001fed5c = t719;
    *(uint8_t*)0x7fff001fed5b = t720;
    *(uint8_t*)0x7fff001fed5a = t721;
    *(uint8_t*)0x7fff001fed59 = t722;
    *(uint64_t*)0x7fff001fed58 = v9672;

    // 0x1404afebd: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t723;
    *(uint8_t*)0x7fff001fedc6 = t724;
    *(uint8_t*)0x7fff001fedc5 = t725;
    *(uint8_t*)0x7fff001fedc4 = t726;
    *(uint8_t*)0x7fff001fedc3 = t727;
    *(uint8_t*)0x7fff001fedc2 = t728;
    *(uint8_t*)0x7fff001fedc1 = t729;
    *(uint64_t*)0x7fff001fedc0 = v9695;

    // 0x1404afecf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x34;
    *(uint8_t*)0x7fff001feda6 = 0x77;
    *(uint8_t*)0x7fff001feda5 = 0x9f;
    *(uint8_t*)0x7fff001feda4 = 0xa7;
    *(uint8_t*)0x7fff001feda3 = 0xbd;
    *(uint8_t*)0x7fff001feda2 = 0x1c;
    *(uint8_t*)0x7fff001feda1 = 0x6c;
    *(uint64_t*)0x7fff001feda0 = v9718;

    // 0x1404afeea: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t730;
    *(uint8_t*)0x7fff001fee06 = t731;
    *(uint8_t*)0x7fff001fee05 = t732;
    *(uint8_t*)0x7fff001fee04 = t733;
    *(uint8_t*)0x7fff001fee03 = t734;
    *(uint8_t*)0x7fff001fee02 = t735;
    *(uint8_t*)0x7fff001fee01 = t736;
    *(uint64_t*)0x7fff001fee00 = v9751;

    // 0x1404aff27: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x1c;
    *(uint8_t*)0x7fff001fee2e = 0x1b;
    *(uint8_t*)0x7fff001fee2d = 0x44;
    *(uint8_t*)0x7fff001fee2c = 0xfe;
    *(uint8_t*)0x7fff001fee2b = 0x8;
    *(uint8_t*)0x7fff001fee2a = 0x35;
    *(uint8_t*)0x7fff001fee29 = 0x58;
    *(uint64_t*)0x7fff001fee28 = v9808;

    // 0x1404aff46: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t737;
    *(uint8_t*)0x7fff001fedae = t738;
    *(uint8_t*)0x7fff001fedad = t739;
    *(uint8_t*)0x7fff001fedac = t740;
    *(uint8_t*)0x7fff001fedab = t741;
    *(uint8_t*)0x7fff001fedaa = t742;
    *(uint8_t*)0x7fff001feda9 = t743;
    *(uint64_t*)0x7fff001feda8 = v9847;

    // 0x1404aff5d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t744;
    *(uint8_t*)0x7fff001fed6e = t745;
    *(uint8_t*)0x7fff001fed6d = t746;
    *(uint8_t*)0x7fff001fed6c = t747;
    *(uint8_t*)0x7fff001fed6b = t748;
    *(uint8_t*)0x7fff001fed6a = t749;
    *(uint8_t*)0x7fff001fed69 = t750;
    *(uint64_t*)0x7fff001fed68 = v9825;

    // 0x1404aff6f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t751;
    *(uint8_t*)0x7fff001fede6 = t752;
    *(uint8_t*)0x7fff001fede5 = t753;
    *(uint8_t*)0x7fff001fede4 = t754;
    *(uint8_t*)0x7fff001fede3 = t755;
    *(uint8_t*)0x7fff001fede2 = t756;
    *(uint8_t*)0x7fff001fede1 = t757;
    *(uint64_t*)0x7fff001fede0 = v9903;

    // 0x1404aff88: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t758;
    *(uint8_t*)0x7fff001fee16 = t759;
    *(uint8_t*)0x7fff001fee15 = t760;
    *(uint8_t*)0x7fff001fee14 = t761;
    *(uint8_t*)0x7fff001fee13 = t762;
    *(uint8_t*)0x7fff001fee12 = t763;
    *(uint8_t*)0x7fff001fee11 = t764;
    *(uint64_t*)0x7fff001fee10 = v9932;

    // 0x1404affa4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t765;
    *(uint8_t*)0x7fff001fed66 = t766;
    *(uint8_t*)0x7fff001fed65 = t767;
    *(uint8_t*)0x7fff001fed64 = t768;
    *(uint8_t*)0x7fff001fed63 = t769;
    *(uint8_t*)0x7fff001fed62 = t770;
    *(uint8_t*)0x7fff001fed61 = t771;
    *(uint64_t*)0x7fff001fed60 = v9968;

    // 0x1404affb2: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t772;
    *(uint8_t*)0x7fff001fedc6 = t773;
    *(uint8_t*)0x7fff001fedc5 = t774;
    *(uint8_t*)0x7fff001fedc4 = t775;
    *(uint8_t*)0x7fff001fedc3 = t776;
    *(uint8_t*)0x7fff001fedc2 = t777;
    *(uint8_t*)0x7fff001fedc1 = t778;
    *(uint64_t*)0x7fff001fedc0 = v9983;

    // 0x1404affbe: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t779;
    *(uint8_t*)0x7fff001fed46 = t780;
    *(uint8_t*)0x7fff001fed45 = t781;
    *(uint8_t*)0x7fff001fed44 = t782;
    *(uint8_t*)0x7fff001fed43 = t783;
    *(uint8_t*)0x7fff001fed42 = t784;
    *(uint8_t*)0x7fff001fed41 = t785;
    *(uint64_t*)0x7fff001fed40 = v10006;

    // 0x1404affd9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t786;
    *(uint8_t*)0x7fff001fedfe = t787;
    *(uint8_t*)0x7fff001fedfd = t788;
    *(uint8_t*)0x7fff001fedfc = t789;
    *(uint8_t*)0x7fff001fedfb = t790;
    *(uint8_t*)0x7fff001fedfa = t791;
    *(uint8_t*)0x7fff001fedf9 = t792;
    *(uint64_t*)0x7fff001fedf8 = v10039;

    // 0x1404b001a: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t793;
    *(uint8_t*)0x7fff001fef2e = t794;
    *(uint8_t*)0x7fff001fef2d = t795;
    *(uint8_t*)0x7fff001fef2c = t796;
    *(uint8_t*)0x7fff001fef2b = t797;
    *(uint8_t*)0x7fff001fef2a = t798;
    *(uint8_t*)0x7fff001fef29 = t799;
    *(uint64_t*)0x7fff001fef28 = v10136;

    // 0x1404b00bc: mov qword ptr [r11 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10299;

    // 0x1404b00ea: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t800;
    *(uint8_t*)0x7fff001fef3e = t801;
    *(uint8_t*)0x7fff001fef3d = t802;
    *(uint8_t*)0x7fff001fef3c = t803;
    *(uint8_t*)0x7fff001fef3b = t804;
    *(uint8_t*)0x7fff001fef3a = t805;
    *(uint8_t*)0x7fff001fef39 = t806;
    *(uint64_t*)0x7fff001fef38 = v10342;

    // 0x1404b011a: mov qword ptr [r11 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10387;

    // 0x1404b0135: movzx ecx, r14b
    *(bytes<0>*)<sym> = t807;
    *(bytes<0>*)<sym> = t808;

    // 0x1404b0146: mov qword ptr [r11 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t809;
    *(uint8_t*)0x7fff001fef66 = t810;
    *(uint8_t*)0x7fff001fef65 = t811;
    *(uint8_t*)0x7fff001fef64 = t812;
    *(uint8_t*)0x7fff001fef63 = t813;
    *(uint8_t*)0x7fff001fef62 = t814;
    *(uint8_t*)0x7fff001fef61 = t815;
    *(uint64_t*)0x7fff001fef60 = v10460;

    // 0x1404b0165: mov qword ptr [r11 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t816;
    *(uint8_t*)0x7fff001fef6e = t817;
    *(uint8_t*)0x7fff001fef6d = t818;
    *(uint8_t*)0x7fff001fef6c = t819;
    *(uint8_t*)0x7fff001fef6b = t820;
    *(uint8_t*)0x7fff001fef6a = t821;
    *(uint8_t*)0x7fff001fef69 = t822;
    *(uint64_t*)0x7fff001fef68 = v10495;

    // 0x1404b01be: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t823;
    *(uint8_t*)0x7fff001fefb6 = t824;
    *(uint8_t*)0x7fff001fefb5 = t825;
    *(uint8_t*)0x7fff001fefb4 = t826;
    *(uint8_t*)0x7fff001fefb3 = t827;
    *(uint8_t*)0x7fff001fefb2 = t828;
    *(uint8_t*)0x7fff001fefb1 = t829;
    *(uint64_t*)0x7fff001fefb0 = v10626;

    // 0x1404b020c: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t830;
    *(uint8_t*)0x7fff001fefde = t831;
    *(uint8_t*)0x7fff001fefdd = t832;
    *(uint8_t*)0x7fff001fefdc = t833;
    *(uint8_t*)0x7fff001fefdb = t834;
    *(uint8_t*)0x7fff001fefda = t835;
    *(uint8_t*)0x7fff001fefd9 = t836;
    *(uint64_t*)0x7fff001fefd8 = v10709;

    // 0x1404b022b: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t837;
    *(uint8_t*)0x7fff001fefe6 = t838;
    *(uint8_t*)0x7fff001fefe5 = t839;
    *(uint8_t*)0x7fff001fefe4 = t840;
    *(uint8_t*)0x7fff001fefe3 = t841;
    *(uint8_t*)0x7fff001fefe2 = t842;
    *(uint8_t*)0x7fff001fefe1 = t843;
    *(uint64_t*)0x7fff001fefe0 = v10738;

    // 0x1403e291e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403e2923;

    // 0x1403e292b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1403e292f;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t844;
    *(uint8_t*)0x7fff001feff6 = t845;
    *(uint8_t*)0x7fff001feff5 = t846;
    *(uint8_t*)0x7fff001feff4 = t847;
    *(uint8_t*)0x7fff001feff3 = t848;
    *(uint8_t*)0x7fff001feff2 = t849;
    *(uint8_t*)0x7fff001feff1 = t850;
    *(uint64_t*)0x7fff001feff0 = v10963;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t851;
    *(uint8_t*)0x7fff001fefee = t852;
    *(uint8_t*)0x7fff001fefed = t853;
    *(uint8_t*)0x7fff001fefec = t854;
    *(uint8_t*)0x7fff001fefeb = t855;
    *(uint8_t*)0x7fff001fefea = t856;
    *(uint8_t*)0x7fff001fefe9 = t857;
    *(uint64_t*)0x7fff001fefe8 = v10993;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xab5bf1bd387501f8: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t858;
    *(uint8_t*)0x16deeda1110273e8 = t858;

    // 0xab5bf1bd387501fa: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t859;
    *(uint8_t*)0x16deeda1110273e8 = t859;

    // 0xab5bf1bd387501fc: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t860;
    *(uint8_t*)0x16deeda1110273e8 = t860;

    // 0xab5bf1bd387501fe: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t861;
    *(uint8_t*)0x16deeda1110273e8 = t861;

    // 0xab5bf1bd38750200: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t862;
    *(uint8_t*)0x16deeda1110273e8 = t862;

    // 0xab5bf1bd38750202: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t863;
    *(uint8_t*)0x16deeda1110273e8 = t863;

    // 0xab5bf1bd38750204: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t864;
    *(uint8_t*)0x16deeda1110273e8 = t864;

    // 0xab5bf1bd38750206: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t865;
    *(uint8_t*)0x16deeda1110273e8 = t865;

    // 0xab5bf1bd38750208: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t866;
    *(uint8_t*)0x16deeda1110273e8 = t866;

    // 0xab5bf1bd3875020a: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t867;
    *(uint8_t*)0x16deeda1110273e8 = t867;

    // 0xab5bf1bd3875020c: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t868;
    *(uint8_t*)0x16deeda1110273e8 = t868;

    // 0xab5bf1bd3875020e: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t869;
    *(uint8_t*)0x16deeda1110273e8 = t869;

    // 0xab5bf1bd38750210: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t870;
    *(uint8_t*)0x16deeda1110273e8 = t870;

    // 0xab5bf1bd38750212: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t871;
    *(uint8_t*)0x16deeda1110273e8 = t871;

    // 0xab5bf1bd38750214: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t872;
    *(uint8_t*)0x16deeda1110273e8 = t872;

    // 0xab5bf1bd38750216: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t873;
    *(uint8_t*)0x16deeda1110273e8 = t873;

    // 0xab5bf1bd38750218: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t874;
    *(uint8_t*)0x16deeda1110273e8 = t874;

    // 0xab5bf1bd3875021a: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t875;
    *(uint8_t*)0x16deeda1110273e8 = t875;

    // 0xab5bf1bd3875021c: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t876;
    *(uint8_t*)0x16deeda1110273e8 = t876;

    // 0xab5bf1bd3875021e: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t877;
    *(uint8_t*)0x16deeda1110273e8 = t877;

    // 0xab5bf1bd38750220: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t878;
    *(uint8_t*)0x16deeda1110273e8 = t878;

    // 0xab5bf1bd38750222: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t879;
    *(uint8_t*)0x16deeda1110273e8 = t879;

    // 0xab5bf1bd38750224: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t880;
    *(uint8_t*)0x16deeda1110273e8 = t880;

    // 0xab5bf1bd38750226: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t881;
    *(uint8_t*)0x16deeda1110273e8 = t881;

    // 0xab5bf1bd38750228: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t882;
    *(uint8_t*)0x16deeda1110273e8 = t882;

    // 0xab5bf1bd3875022a: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t883;
    *(uint8_t*)0x16deeda1110273e8 = t883;

    // 0xab5bf1bd3875022c: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t884;
    *(uint8_t*)0x16deeda1110273e8 = t884;

    // 0xab5bf1bd3875022e: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t885;
    *(uint8_t*)0x16deeda1110273e8 = t885;

    // 0xab5bf1bd38750230: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t886;
    *(uint8_t*)0x16deeda1110273e8 = t886;

    // 0xab5bf1bd38750232: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t887;
    *(uint8_t*)0x16deeda1110273e8 = t887;

    // 0xab5bf1bd38750234: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t888;
    *(uint8_t*)0x16deeda1110273e8 = t888;

    // 0xab5bf1bd38750236: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t889;
    *(uint8_t*)0x16deeda1110273e8 = t889;

    // 0xab5bf1bd38750238: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t890;
    *(uint8_t*)0x16deeda1110273e8 = t890;

    // 0xab5bf1bd3875023a: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t891;
    *(uint8_t*)0x16deeda1110273e8 = t891;

    // 0xab5bf1bd3875023c: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t892;
    *(uint8_t*)0x16deeda1110273e8 = t892;

    // 0xab5bf1bd3875023e: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t893;
    *(uint8_t*)0x16deeda1110273e8 = t893;

    // 0xab5bf1bd38750240: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t894;
    *(uint8_t*)0x16deeda1110273e8 = t894;

    // 0xab5bf1bd38750242: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t895;
    *(uint8_t*)0x16deeda1110273e8 = t895;

    // 0xab5bf1bd38750244: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t896;
    *(uint8_t*)0x16deeda1110273e8 = t896;

    // 0xab5bf1bd38750246: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t897;
    *(uint8_t*)0x16deeda1110273e8 = t897;

    // 0xab5bf1bd38750248: add byte ptr [rax], al
    *(uint8_t*)0x16deeda1110273e8 = t898;
    *(uint8_t*)0x16deeda1110273e8 = t898;
```

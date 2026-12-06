# Devirtualized pseudocode — chain driver_1403e8df0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e8df0` |
| seed | `0x437301cf18e29c7c` |
| insns_emulated | `4000` |
| expected_insns | `3205` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1407f00ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3437 |
| raw mem_writes | 4031 |
| stmts after lifting | 7468 |
| constant-only writes before fold | 5258 |
| constant-only writes after fold  | 5258 |
| byte-stores coalesced | 406 |
| stmts killed by DCE | 4087 |
| CSE duplicate RHS avoided | 227 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x4
   rcx = 0x2
   rdx = 0x54c72f02
   r12 = 0x11
   r13 = 0x54c72f11
   rsp = 0x7fff001fec98
   rip = 0x1407f00cd
```

## CSE common sub-expressions

```
    t1 = (v8835 ^ v8831)
    t2 = (v8837 * v8831)
    t3 = (v8848 >> 0x3c)
    t4 = (v8857 >> 0x20)
    t5 = (v8859 >> (zext<64>(extract<7:0>(v8850)) & 0x3f))
    t6 = (v8875 ^ v8873)
    t7 = (v8877 * v8873)
    t8 = (v8888 >> 0x3c)
    t9 = (v8897 >> 0x20)
   t10 = (v8899 >> (zext<64>(extract<7:0>(v8890)) & 0x3f))
   t11 = (v8866 ^ v8844)
   t12 = (v8913 * v8831)
   t13 = (v8906 ^ v8884)
   t14 = (v8924 * v8873)
   t15 = (v8931 ^ v8920)
   t16 = (v8942 ^ v8935)
   t17 = (v8953 ^ v8951)
   t18 = (v8955 * v8951)
   t19 = (v8966 >> 0x3c)
   t20 = (v8975 >> 0x20)
   t21 = (v8977 >> (zext<64>(extract<7:0>(v8968)) & 0x3f))
   t22 = (v8984 ^ v8962)
   t23 = (v8991 * v8951)
   t24 = (v8998 ^ v8920)
   t25 = (v9009 ^ v9002)
   t26 = (v9011 | v8944)
   t27 = concat(0xfa603c, ((v9075 == 1) ? 0x1 : 0x0))
   t28 = (v9088 ^ v9086)
   t29 = (v9090 * v9086)
   t30 = (v9101 >> 0x3c)
   t31 = (v9110 >> 0x20)
   t32 = (v9112 >> (zext<64>(extract<7:0>(v9103)) & 0x3f))
   t33 = (v9119 ^ v9097)
   t34 = (v9126 * v9086)
   t35 = (v9133 ^ v8920)
   t36 = concat(0x0, ((v9152 == 1) ? 0x1 : 0x0))
   t37 = (v9171 ^ v9169)
   t38 = (v9173 * v9169)
   t39 = (v9184 >> 0x3c)
   t40 = (v9193 >> 0x20)
   t41 = (v9195 >> (zext<64>(extract<7:0>(v9186)) & 0x3f))
   t42 = (v9202 ^ v9180)
   t43 = (v9209 * v9169)
   t44 = (v9216 ^ v8920)
   t45 = (v9220 - v8449)
   t46 = (v9259 + v9251)
   t47 = (v9338 - v9340)
   t48 = (v9427 + v9340)
   t49 = (v9480 - v9482)
   t50 = zext<?>(v9516)
   t51 = zext<?>(v9519)
   t52 = zext<?>(v9527)
   t53 = zext<?>(v9538)
   t54 = zext<?>(v9543)
   t55 = zext<?>(v9551)
   t56 = zext<?>(v9560)
   t57 = zext<?>(v9569)
   t58 = zext<?>(v9578)
   t59 = (v9586 >> 0x19)
   t60 = (v9595 >> 0x18)
   t61 = zext<?>(v9604)
   t62 = concat(0x0, ((v9621 == 1) ? 0x1 : 0x0))
   t63 = concat(0x0, (((~(v9638) & ~(v9642)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v9646)
   t65 = zext<?>(v9657)
   t66 = zext<?>(v9662)
   t67 = zext<?>(v9670)
   t68 = zext<?>(v9679)
   t69 = zext<?>(v9688)
   t70 = (v9680 << 0x19)
   t71 = (v9579 | v9696)
   t72 = (v9710 >> 0x32)
   t73 = (v9514 >> 0x31)
   t74 = zext<?>(v9726)
   t75 = concat(0x0, ((v9746 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v9750)
   t77 = concat(0x0, ((v9767 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v9775)
   t79 = concat(0x0, (((~(v9792) & ~(v9796)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v9813)
   t81 = zext<?>(v9822)
   t82 = concat(0x0, ((v9843 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v9847)
   t84 = zext<?>(v9855)
   t85 = zext<?>(v9863)
   t86 = zext<?>(v9872)
   t87 = zext<?>(v9881)
   t88 = (v9890 & v9703)
   t89 = zext<?>(v9899)
   t90 = (v9900 << 0x32)
   t91 = (v9892 - v9482)
   t92 = (v9915 + v9908)
   t93 = (v9976 - v9983)
   t94 = (v9993 + v9985)
   t95 = (v14146 * v14148)
   t96 = (v14281 * v14283)
   t97 = (v14305 - v14299)
   t98 = (v14291 - v14346)
   t99 = (v14480 * v14460)
  t100 = (v14285 - v14527)
  t101 = (v15331 ^ v15329)
  t102 = (v15333 * v15329)
  t103 = (v15344 >> 0x3c)
  t104 = (v15353 >> 0x20)
  t105 = (v15355 >> (zext<64>(extract<7:0>(v15346)) & 0x3f))
  t106 = (v15362 ^ v15340)
  t107 = (v15369 * v15329)
  t108 = (v15384 ^ v15382)
  t109 = (v15388 * v15382)
  t110 = (v15399 >> 0x3c)
  t111 = (v15408 >> 0x20)
  t112 = (v15410 >> (zext<64>(extract<7:0>(v15401)) & 0x3f))
  t113 = (v15417 ^ v15395)
  t114 = (v15424 * v15382)
  t115 = (v15431 ^ v15380)
  t116 = (v15486 ^ v15479)
  t117 = concat(0x1d91199396d92e, ((v15493 == 1) ? 0x1 : 0x0))
  t118 = (v15514 ^ v15512)
  t119 = (v15527 * v15512)
  t120 = (v15538 >> 0x3c)
  t121 = (v15547 >> 0x20)
  t122 = (v15549 >> (zext<64>(extract<7:0>(v15540)) & 0x3f))
  t123 = (v15556 ^ v15534)
  t124 = (v15563 * v15512)
  t125 = (v15570 ^ v15380)
  t126 = (v15592 ^ v15574)
  t127 = concat(0x0, ((v15599 == 1) ? 0x1 : 0x0))
  t128 = (v15620 ^ v15618)
  t129 = (v15622 * v15618)
  t130 = (v15633 >> 0x3c)
  t131 = (v15642 >> 0x20)
  t132 = (v15644 >> (zext<64>(extract<7:0>(v15635)) & 0x3f))
  t133 = (v15651 ^ v15629)
  t134 = (v15658 * v15618)
  t135 = (v15665 ^ v15380)
  t136 = (v15676 ^ v15669)
  t137 = concat(extract<63:8>(v15380), ((v15683 == 1) ? 0x1 : 0x0))
  t138 = (v15706 ^ v15704)
  t139 = (v15708 * v15704)
  t140 = (v15719 >> 0x3c)
  t141 = (v15728 >> 0x20)
  t142 = (v15730 >> (zext<64>(extract<7:0>(v15721)) & 0x3f))
  t143 = (v15737 ^ v15715)
  t144 = (v15744 * v15704)
  t145 = (v15757 ^ v15755)
  t146 = (v15759 * v15755)
  t147 = (v15770 >> 0x3c)
  t148 = (v15779 >> 0x20)
  t149 = (v15781 >> (zext<64>(extract<7:0>(v15772)) & 0x3f))
  t150 = (v15788 ^ v15766)
  t151 = (v15795 * v15755)
  t152 = concat(0x0, (((v15599 == 1) ? 0x1 : 0x0) & ((v15493 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, ((((v15599 == 1) ? 0x1 : 0x0) & ((v15493 == 1) ? 0x1 : 0x0)) & ((v15683 == 1) ? 0x1 : 0x0)))
  t154 = zext<?>(v15823)
  t155 = (v15751 ^ v15806)
  t156 = concat(0x725c7555162e95, ((v15874 == 1) ? 0x1 : 0x0))
  t157 = (v15884 ^ v15882)
  t158 = (v15897 * v15882)
  t159 = (v15908 >> 0x3c)
  t160 = (v15917 >> 0x20)
  t161 = (v15919 >> (zext<64>(extract<7:0>(v15910)) & 0x3f))
  t162 = (v15926 ^ v15904)
  t163 = (v15933 * v15882)
  t164 = (v15940 ^ v15864)
  t165 = concat(0x0, ((v15977 == 1) ? 0x1 : 0x0))
  t166 = (v15702 ^ v15994)
  t167 = (v15996 * v15994)
  t168 = (v16007 >> 0x3c)
  t169 = (v16016 >> 0x20)
  t170 = (v16018 >> (zext<64>(extract<7:0>(v16009)) & 0x3f))
  t171 = (v16025 ^ v16003)
  t172 = (v16032 * v15994)
  t173 = concat(0x725c7555162e95, (((v15874 == 1) ? 0x1 : 0x0) & ((v15977 == 1) ? 0x1 : 0x0)))
  t174 = (v16039 ^ v15864)
  t175 = concat(0x0, ((v16074 == 1) ? 0x1 : 0x0))
  t176 = (v16249 + v2403)
  t177 = (v17951 ^ v17947)
  t178 = (v17953 * v17947)
  t179 = (v17964 >> 0x3c)
  t180 = (v17973 >> 0x20)
  t181 = (v17975 >> (zext<64>(extract<7:0>(v17966)) & 0x3f))
  t182 = (v17982 ^ v17960)
  t183 = (v17989 * v17947)
  t184 = (v17996 ^ v15380)
  t185 = (v18018 - v17925)
  t186 = (v18036 + v18028)
  t187 = (v18048 ^ v18046)
  t188 = (v18050 * v18046)
  t189 = (v18061 >> 0x3c)
  t190 = (v18070 >> 0x20)
  t191 = (v18072 >> (zext<64>(extract<7:0>(v18063)) & 0x3f))
  t192 = (v18079 ^ v18057)
  t193 = (v18086 * v18046)
  t194 = (v18093 ^ v15864)
  t195 = (v18129 - v17925)
  t196 = (v18179 + v18171)
  t197 = (v18289 - v18281)
  t198 = (v18305 * v18307)
  t199 = (v18307 - v18281)
  t200 = (v18309 - v18281)
  t201 = (v18394 - v18387)
  t202 = (v18404 + v18396)
  t203 = concat(extract<63:8>(v18396), 0x1)
  t204 = concat(extract<63:8>(v18396), 0x0)
  t205 = zext<?>(v18512)
  t206 = zext<?>(v18515)
  t207 = zext<?>(v18523)
  t208 = zext<?>(v18526)
  t209 = zext<?>(v18534)
  t210 = zext<?>(v18543)
  t211 = zext<?>(v18546)
  t212 = zext<?>(v18554)
  t213 = zext<?>(v18563)
  t214 = zext<?>(v18566)
  t215 = zext<?>(v18575)
  t216 = (v17949 >> 0x1b)
  t217 = zext<?>(v18590)
  t218 = zext<?>(v18593)
  t219 = (v18601 >> 0x1a)
  t220 = zext<?>(v18610)
  t221 = concat(0x0, (((~(v18627) & ~(v18631)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v18643)
  t223 = zext<?>(v18669)
  t224 = zext<?>(v18678)
  t225 = (v18679 << 0x1b)
  t226 = (v18576 | v18689)
  t227 = zext<?>(v18703)
  t228 = zext<?>(v18711)
  t229 = (v18719 >> 0x36)
  t230 = (v18728 >> 0x35)
  t231 = zext<?>(v18737)
  t232 = zext<?>(v18752)
  t233 = concat(0x0, ((v18759 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v18763)
  t235 = concat(0x0, (((~(v18780) & ~(v18784)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v18788)
  t237 = zext<?>(v18796)
  t238 = concat(extract<63:16>(v18721), (extract<15:0>(v18721) + zext<?>(v18807)))
  t239 = zext<?>(v18821)
  t240 = (v18830 & v18696)
  t241 = zext<?>(v18839)
  t242 = (v18840 << 0x36)
  t243 = (v18832 | v18848)
  t244 = (v18862 | v15488)
  t245 = (v18871 * v18855)
  t246 = concat(extract<63:8>(v18704), 0x1)
  t247 = (v18864 | v15594)
  t248 = concat(0xe67b6b52d35a41, ((v18902 == 0) ? 0x1 : 0x0))
  t249 = concat(0xe67b6b52d35a41, (((v18902 == 0) ? 0x1 : 0x0) | 0x1))
  t250 = concat(0xe67b6b52d35a41, ((((v18902 == 0) ? 0x1 : 0x0) | 0x1) & 0x41))
  t251 = zext<?>(v18958)
  t252 = (v18968 * v18855)
  t253 = (v18970 + v18510)
  t254 = (v18974 * v18961)
  t255 = (v18982 + v18873)
  t256 = (v18961 * v16251)
  t257 = (v19173 + v19169)
  t258 = (v19194 & v18510)
  t259 = (v19196 + v19196)
  t260 = (v18510 + v19211)
  t261 = (v19213 - v19203)
  t262 = (v19215 & v19225)
  t263 = (v19234 >> 0x26)
  t264 = (v18510 >> 0x25)
  t265 = zext<?>(v19250)
  t266 = zext<?>(v19266)
  t267 = (v19217 & v19225)
  t268 = zext<?>(v19290)
  t269 = zext<?>(v19299)
  t270 = (v19300 << 0x26)
  t271 = (v19308 | v19275)
  t272 = (v19322 - v19315)
  t273 = (v19332 + v19315)
  t274 = zext<?>(v19397)
  t275 = concat(extract<63:8>(v19398), (((v16074 == 1) ? 0x1 : 0x0) & ((v15874 == 1) ? 0x1 : 0x0)))
  t276 = concat(extract<63:8>(v19398), 0x0)
  t277 = concat(0x0, ((v15683 == 1) ? 0x1 : 0x0))
  t278 = concat(0x0, (((v15683 == 1) ? 0x1 : 0x0) & ((v15493 == 1) ? 0x1 : 0x0)))
  t279 = concat(0x0, ((((v15683 == 1) ? 0x1 : 0x0) & ((v15493 == 1) ? 0x1 : 0x0)) & ((v15599 == 1) ? 0x1 : 0x0)))
  t280 = zext<?>(v19455)
  t281 = (v19590 - v19315)
  t282 = (v19605 + v19597)
  t283 = (v19615 + v19315)
  t284 = (v19638 - v19619)
  t285 = (v19644 + v19629)
  t286 = (v19660 - v19619)
  t287 = (v19682 + v19674)
  t288 = (v19640 - v19619)
  t289 = (v19736 + v19728)
  t290 = (v19769 + v18000)
  t291 = (v19793 + v19785)
  t292 = zext<?>(v20133)
  t293 = (v20134 * v20136)
  t294 = zext<?>(v20142)
  t295 = zext<?>(v20145)
  t296 = zext<?>(v23739)
  t297 = zext<?>(v23742)
  t298 = zext<?>(v23758)
  t299 = zext<?>(v23761)
  t300 = zext<?>(v23769)
  t301 = zext<?>(v23772)
  t302 = zext<?>(v23781)
  t303 = (v23789 >> 0x1b)
  t304 = zext<?>(v23800)
  t305 = zext<?>(v23816)
  t306 = zext<?>(v23860)
  t307 = zext<?>(v23863)
  t308 = zext<?>(v23881)
  t309 = (v23882 << 0x1b)
  t310 = (v23782 | v23892)
  t311 = zext<?>(v23906)
  t312 = (v23914 >> 0x36)
  t313 = concat(0x0, (extract<15:0>(v23916) + zext<?>(v23943)))
  t314 = concat(0x0, (((~(v23966) & ~(v23970)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v23997)
  t316 = zext<?>(v24005)
  t317 = (v24006 << 0x36)
  t318 = (v23899 & v24021)
  t319 = (v24023 | v24014)
  t320 = (v24039 - v24030)
  t321 = (v24030 - v24049)
  t322 = (v24061 + v24051)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v2805)
  t408 = extract<55:48>(v2805)
  t409 = extract<47:40>(v2805)
  t410 = extract<39:32>(v2805)
  t411 = extract<31:24>(v2805)
  t412 = extract<23:16>(v2805)
  t413 = extract<15:8>(v2805)
  t414 = extract<63:56>(v2818)
  t415 = extract<55:48>(v2818)
  t416 = extract<47:40>(v2818)
  t417 = extract<39:32>(v2818)
  t418 = extract<31:24>(v2818)
  t419 = extract<23:16>(v2818)
  t420 = extract<15:8>(v2818)
  t421 = extract<63:56>(v2966)
  t422 = extract<55:48>(v2966)
  t423 = extract<47:40>(v2966)
  t424 = extract<39:32>(v2966)
  t425 = extract<31:24>(v2966)
  t426 = extract<23:16>(v2966)
  t427 = extract<15:8>(v2966)
  t428 = extract<63:56>(v2992)
  t429 = extract<55:48>(v2992)
  t430 = extract<47:40>(v2992)
  t431 = extract<39:32>(v2992)
  t432 = extract<31:24>(v2992)
  t433 = extract<23:16>(v2992)
  t434 = extract<15:8>(v2992)
  t435 = extract<63:56>(v3018)
  t436 = extract<55:48>(v3018)
  t437 = extract<47:40>(v3018)
  t438 = extract<39:32>(v3018)
  t439 = extract<31:24>(v3018)
  t440 = extract<23:16>(v3018)
  t441 = extract<15:8>(v3018)
  t442 = extract<63:56>(v3031)
  t443 = extract<55:48>(v3031)
  t444 = extract<47:40>(v3031)
  t445 = extract<39:32>(v3031)
  t446 = extract<31:24>(v3031)
  t447 = extract<23:16>(v3031)
  t448 = extract<15:8>(v3031)
  t449 = extract<63:56>(v3044)
  t450 = extract<55:48>(v3044)
  t451 = extract<47:40>(v3044)
  t452 = extract<39:32>(v3044)
  t453 = extract<31:24>(v3044)
  t454 = extract<23:16>(v3044)
  t455 = extract<15:8>(v3044)
  t456 = extract<63:56>(v3057)
  t457 = extract<55:48>(v3057)
  t458 = extract<47:40>(v3057)
  t459 = extract<39:32>(v3057)
  t460 = extract<31:24>(v3057)
  t461 = extract<23:16>(v3057)
  t462 = extract<15:8>(v3057)
  t463 = extract<63:56>(v3070)
  t464 = extract<55:48>(v3070)
  t465 = extract<47:40>(v3070)
  t466 = extract<39:32>(v3070)
  t467 = extract<31:24>(v3070)
  t468 = extract<23:16>(v3070)
  t469 = extract<15:8>(v3070)
  t470 = (v9137 - v9144)
  t471 = extract<63:56>(v9431)
  t472 = extract<55:48>(v9431)
  t473 = extract<47:40>(v9431)
  t474 = extract<39:32>(v9431)
  t475 = extract<31:24>(v9431)
  t476 = extract<23:16>(v9431)
  t477 = extract<15:8>(v9431)
  t478 = extract<31:0>(v9514)
  t479 = (v9516 & 0xe35db4)
  t480 = (v9519 + v9519)
  t481 = extract<31:0>((v9514 + v9536))
  t482 = (v9538 & 0x1ffffff)
  t483 = -(v9527)
  t484 = (v9551 + extract<31:0>(v9514))
  t485 = (v9560 + 0x1e35db4)
  t486 = (v9569 & 0x1ffffff)
  t487 = (extract<31:0>(v9597) & 0x16089a9)
  t488 = (v9543 - 0x1e35db4)
  t489 = (v9578 - v9543)
  t490 = (extract<31:0>(v9588) + extract<31:0>(v9627))
  t491 = extract<31:0>((v9647 + v9655))
  t492 = (v9657 & 0x1ffffff)
  t493 = (v9657 - v9604)
  t494 = (v9670 - extract<31:0>(v9644))
  t495 = (0x1ffffff & v9679)
  t496 = (extract<31:0>(v9719) & 0x117f)
  t497 = (v9646 & 0x1ffffff)
  t498 = (extract<31:0>(v9748) & extract<31:0>(v9627))
  t499 = (v9662 - 0x1b044d4)
  t500 = (extract<31:0>(v9773) | v9750)
  t501 = (v9688 - v9662)
  t502 = (v9604 + extract<31:0>(v9644))
  t503 = -(v9813)
  t504 = (v9822 & 0x1ffffff)
  t505 = (extract<31:0>(v9845) & extract<31:0>(v9644))
  t506 = (v9847 | extract<31:0>(v9811))
  t507 = (v9855 + v9726)
  t508 = (v9775 + extract<31:0>(v9712))
  t509 = (v9872 - v9863)
  t510 = (v9881 + 0x28bf)
  t511 = extract<63:56>(v9953)
  t512 = extract<55:48>(v9953)
  t513 = extract<47:40>(v9953)
  t514 = extract<39:32>(v9953)
  t515 = extract<31:24>(v9953)
  t516 = extract<23:16>(v9953)
  t517 = extract<15:8>(v9953)
  t518 = extract<63:56>(v10007)
  t519 = extract<55:48>(v10007)
  t520 = extract<47:40>(v10007)
  t521 = extract<39:32>(v10007)
  t522 = extract<31:24>(v10007)
  t523 = extract<23:16>(v10007)
  t524 = extract<15:8>(v10007)
  t525 = extract<63:56>(v13943)
  t526 = extract<55:48>(v13943)
  t527 = extract<47:40>(v13943)
  t528 = extract<39:32>(v13943)
  t529 = extract<31:24>(v13943)
  t530 = extract<23:16>(v13943)
  t531 = extract<15:8>(v13943)
  t532 = extract<63:56>(v13956)
  t533 = extract<55:48>(v13956)
  t534 = extract<47:40>(v13956)
  t535 = extract<39:32>(v13956)
  t536 = extract<31:24>(v13956)
  t537 = extract<23:16>(v13956)
  t538 = extract<15:8>(v13956)
  t539 = extract<63:56>(v13977)
  t540 = extract<55:48>(v13977)
  t541 = extract<47:40>(v13977)
  t542 = extract<39:32>(v13977)
  t543 = extract<31:24>(v13977)
  t544 = extract<23:16>(v13977)
  t545 = extract<15:8>(v13977)
  t546 = extract<63:56>(v14158)
  t547 = extract<55:48>(v14158)
  t548 = extract<47:40>(v14158)
  t549 = extract<39:32>(v14158)
  t550 = extract<31:24>(v14158)
  t551 = extract<23:16>(v14158)
  t552 = extract<15:8>(v14158)
  t553 = extract<63:56>(v14313)
  t554 = extract<55:48>(v14313)
  t555 = extract<47:40>(v14313)
  t556 = extract<39:32>(v14313)
  t557 = extract<31:24>(v14313)
  t558 = extract<23:16>(v14313)
  t559 = extract<15:8>(v14313)
  t560 = extract<63:56>(v14506)
  t561 = extract<55:48>(v14506)
  t562 = extract<47:40>(v14506)
  t563 = extract<39:32>(v14506)
  t564 = extract<31:24>(v14506)
  t565 = extract<23:16>(v14506)
  t566 = extract<15:8>(v14506)
  t567 = extract<63:56>(v14573)
  t568 = extract<55:48>(v14573)
  t569 = extract<47:40>(v14573)
  t570 = extract<39:32>(v14573)
  t571 = extract<31:24>(v14573)
  t572 = extract<23:16>(v14573)
  t573 = extract<15:8>(v14573)
  t574 = extract<63:56>(v14783)
  t575 = extract<55:48>(v14783)
  t576 = extract<47:40>(v14783)
  t577 = extract<39:32>(v14783)
  t578 = extract<31:24>(v14783)
  t579 = extract<23:16>(v14783)
  t580 = extract<15:8>(v14783)
  t581 = extract<63:56>(v15488)
  t582 = extract<55:48>(v15488)
  t583 = extract<47:40>(v15488)
  t584 = extract<39:32>(v15488)
  t585 = extract<31:24>(v15488)
  t586 = extract<23:16>(v15488)
  t587 = extract<15:8>(v15488)
  t588 = extract<63:56>(v15386)
  t589 = extract<55:48>(v15386)
  t590 = extract<47:40>(v15386)
  t591 = extract<39:32>(v15386)
  t592 = extract<31:24>(v15386)
  t593 = extract<23:16>(v15386)
  t594 = extract<15:8>(v15386)
  t595 = extract<63:56>(v15380)
  t596 = extract<55:48>(v15380)
  t597 = extract<47:40>(v15380)
  t598 = extract<39:32>(v15380)
  t599 = extract<31:24>(v15380)
  t600 = extract<23:16>(v15380)
  t601 = extract<15:8>(v15380)
  t602 = extract<63:56>(v15594)
  t603 = extract<55:48>(v15594)
  t604 = extract<47:40>(v15594)
  t605 = extract<39:32>(v15594)
  t606 = extract<31:24>(v15594)
  t607 = extract<23:16>(v15594)
  t608 = extract<15:8>(v15594)
  t609 = ((v15599 == 1) ? 0x1 : 0x0)
  t610 = extract<63:56>(v15678)
  t611 = extract<55:48>(v15678)
  t612 = extract<47:40>(v15678)
  t613 = extract<39:32>(v15678)
  t614 = extract<31:24>(v15678)
  t615 = extract<23:16>(v15678)
  t616 = extract<15:8>(v15678)
  t617 = ((v15683 == 1) ? 0x1 : 0x0)
  t618 = ((((v15599 == 1) ? 0x1 : 0x0) & ((v15493 == 1) ? 0x1 : 0x0)) & ((v15683 == 1) ? 0x1 : 0x0))
  t619 = zext<?>(v15822)
  t620 = (v15857 - v15866)
  t621 = ((v15874 == 1) ? 0x1 : 0x0)
  t622 = extract<63:56>(v15702)
  t623 = extract<55:48>(v15702)
  t624 = extract<47:40>(v15702)
  t625 = extract<39:32>(v15702)
  t626 = extract<31:24>(v15702)
  t627 = extract<23:16>(v15702)
  t628 = extract<15:8>(v15702)
  t629 = extract<63:56>(v15864)
  t630 = extract<55:48>(v15864)
  t631 = extract<47:40>(v15864)
  t632 = extract<39:32>(v15864)
  t633 = extract<31:24>(v15864)
  t634 = extract<23:16>(v15864)
  t635 = extract<15:8>(v15864)
  t636 = (v15944 - v15962)
  t637 = (v16059 - v16066)
  t638 = ((v16074 == 1) ? 0x1 : 0x0)
  t639 = extract<31:0>(v16078)
  t640 = extract<63:56>(v16234)
  t641 = extract<55:48>(v16234)
  t642 = extract<47:40>(v16234)
  t643 = extract<39:32>(v16234)
  t644 = extract<31:24>(v16234)
  t645 = extract<23:16>(v16234)
  t646 = extract<15:8>(v16234)
  t647 = extract<63:56>(v16251)
  t648 = extract<55:48>(v16251)
  t649 = extract<47:40>(v16251)
  t650 = extract<39:32>(v16251)
  t651 = extract<31:24>(v16251)
  t652 = extract<23:16>(v16251)
  t653 = extract<15:8>(v16251)
  t654 = extract<63:56>(v16283)
  t655 = extract<55:48>(v16283)
  t656 = extract<47:40>(v16283)
  t657 = extract<39:32>(v16283)
  t658 = extract<31:24>(v16283)
  t659 = extract<23:16>(v16283)
  t660 = extract<15:8>(v16283)
  t661 = extract<63:56>(v16296)
  t662 = extract<55:48>(v16296)
  t663 = extract<47:40>(v16296)
  t664 = extract<39:32>(v16296)
  t665 = extract<31:24>(v16296)
  t666 = extract<23:16>(v16296)
  t667 = extract<15:8>(v16296)
  t668 = extract<63:56>(v16324)
  t669 = extract<55:48>(v16324)
  t670 = extract<47:40>(v16324)
  t671 = extract<39:32>(v16324)
  t672 = extract<31:24>(v16324)
  t673 = extract<23:16>(v16324)
  t674 = extract<15:8>(v16324)
  t675 = extract<63:56>(v16363)
  t676 = extract<55:48>(v16363)
  t677 = extract<47:40>(v16363)
  t678 = extract<39:32>(v16363)
  t679 = extract<31:24>(v16363)
  t680 = extract<23:16>(v16363)
  t681 = extract<15:8>(v16363)
  t682 = extract<63:56>(v18000)
  t683 = extract<55:48>(v18000)
  t684 = extract<47:40>(v18000)
  t685 = extract<39:32>(v18000)
  t686 = extract<31:24>(v18000)
  t687 = extract<23:16>(v18000)
  t688 = extract<15:8>(v18000)
  t689 = extract<63:56>(v18097)
  t690 = extract<55:48>(v18097)
  t691 = extract<47:40>(v18097)
  t692 = extract<39:32>(v18097)
  t693 = extract<31:24>(v18097)
  t694 = extract<23:16>(v18097)
  t695 = extract<15:8>(v18097)
  t696 = extract<31:0>(v18510)
  t697 = (v18512 & 0x7ffffff)
  t698 = (v18523 & 0x3995a2e)
  t699 = (v18526 + v18526)
  t700 = extract<31:0>((0x7995a2e + v17949))
  t701 = (v18543 & 0x7ffffff)
  t702 = -(v18534)
  t703 = extract<31:0>((v17949 + v18555))
  t704 = (v18563 + 0x7995a2e)
  t705 = (v18566 & 0x7ffffff)
  t706 = extract<31:0>(v18583)
  t707 = (v18590 & 0x7ffffff)
  t708 = (extract<31:0>(v18603) & 0xbc7d1b)
  t709 = (v18575 - v18546)
  t710 = (v18546 - v18515)
  t711 = ((extract<31:0>(v18583) + 0x45e3e8d) + zext<?>(v18637))
  t712 = (v18643 - v18610)
  t713 = (v18669 - extract<31:0>(v18633))
  t714 = (v18678 & 0x7ffffff)
  t715 = (v18643 & 0x7ffffff)
  t716 = (extract<31:0>(v18730) & 0x267)
  t717 = (v18610 + extract<31:0>(v18633))
  t718 = (extract<31:0>(v18761) & extract<31:0>(v18633))
  t719 = (v18703 - v18711)
  t720 = (extract<31:0>(v18786) | v18763)
  t721 = (v18788 + v18737)
  t722 = (v18711 - v18593)
  t723 = (extract<31:0>(v18813) - v18796)
  t724 = (v18821 + 0x133)
  t725 = ((((v18902 == 0) ? 0x1 : 0x0) | 0x1) & 0x41)
  t726 = zext<?>(v18957)
  t727 = extract<63:56>(v18986)
  t728 = extract<55:48>(v18986)
  t729 = extract<47:40>(v18986)
  t730 = extract<39:32>(v18986)
  t731 = extract<31:24>(v18986)
  t732 = extract<23:16>(v18986)
  t733 = extract<15:8>(v18986)
  t734 = extract<63:56>(v19156)
  t735 = extract<55:48>(v19156)
  t736 = extract<47:40>(v19156)
  t737 = extract<39:32>(v19156)
  t738 = extract<31:24>(v19156)
  t739 = extract<23:16>(v19156)
  t740 = extract<15:8>(v19156)
  t741 = extract<63:56>(v19175)
  t742 = extract<55:48>(v19175)
  t743 = extract<47:40>(v19175)
  t744 = extract<39:32>(v19175)
  t745 = extract<31:24>(v19175)
  t746 = extract<23:16>(v19175)
  t747 = extract<15:8>(v19175)
  t748 = (extract<31:0>(v19243) & 0x1a36207)
  t749 = (v19227 - v19211)
  t750 = (extract<31:0>(v19236) + zext<?>(v19260))
  t751 = (v19227 - v19275)
  t752 = (v19266 - (v19250 + zext<?>(v19284)))
  t753 = (v19290 + 0x2d1b103)
  t754 = extract<63:56>(v19344)
  t755 = extract<55:48>(v19344)
  t756 = extract<47:40>(v19344)
  t757 = extract<39:32>(v19344)
  t758 = extract<31:24>(v19344)
  t759 = extract<23:16>(v19344)
  t760 = extract<15:8>(v19344)
  t761 = ((((v15683 == 1) ? 0x1 : 0x0) & ((v15493 == 1) ? 0x1 : 0x0)) & ((v15599 == 1) ? 0x1 : 0x0))
  t762 = zext<?>(v19454)
  t763 = extract<63:56>(v19750)
  t764 = extract<55:48>(v19750)
  t765 = extract<47:40>(v19750)
  t766 = extract<39:32>(v19750)
  t767 = extract<31:24>(v19750)
  t768 = extract<23:16>(v19750)
  t769 = extract<15:8>(v19750)
  t770 = extract<7:0>(v20108)
  t771 = zext<?>(v20132)
  t772 = zext<?>(v20138)
  t773 = concat(v20138, v20138)
  t774 = extract<63:56>(v20138)
  t775 = extract<55:48>(v20138)
  t776 = extract<47:40>(v20138)
  t777 = extract<39:32>(v20138)
  t778 = extract<31:24>(v20138)
  t779 = extract<23:16>(v20138)
  t780 = extract<15:8>(v20138)
  t781 = extract<7:0>(v20138)
  t782 = extract<63:56>(v20064)
  t783 = extract<55:48>(v20064)
  t784 = extract<47:40>(v20064)
  t785 = extract<39:32>(v20064)
  t786 = extract<31:24>(v20064)
  t787 = extract<23:16>(v20064)
  t788 = extract<15:8>(v20064)
  t789 = extract<63:56>(v20072)
  t790 = extract<55:48>(v20072)
  t791 = extract<47:40>(v20072)
  t792 = extract<39:32>(v20072)
  t793 = extract<31:24>(v20072)
  t794 = extract<23:16>(v20072)
  t795 = extract<15:8>(v20072)
  t796 = extract<63:56>(v20102)
  t797 = extract<55:48>(v20102)
  t798 = extract<47:40>(v20102)
  t799 = extract<39:32>(v20102)
  t800 = extract<31:24>(v20102)
  t801 = extract<23:16>(v20102)
  t802 = extract<15:8>(v20102)
  t803 = extract<63:56>(v20086)
  t804 = extract<55:48>(v20086)
  t805 = extract<47:40>(v20086)
  t806 = extract<39:32>(v20086)
  t807 = extract<31:24>(v20086)
  t808 = extract<23:16>(v20086)
  t809 = extract<15:8>(v20086)
  t810 = extract<63:56>(v20088)
  t811 = extract<55:48>(v20088)
  t812 = extract<47:40>(v20088)
  t813 = extract<39:32>(v20088)
  t814 = extract<31:24>(v20088)
  t815 = extract<23:16>(v20088)
  t816 = extract<15:8>(v20088)
  t817 = extract<63:56>(v20094)
  t818 = extract<55:48>(v20094)
  t819 = extract<47:40>(v20094)
  t820 = extract<39:32>(v20094)
  t821 = extract<31:24>(v20094)
  t822 = extract<23:16>(v20094)
  t823 = extract<15:8>(v20094)
  t824 = extract<63:56>(v20856)
  t825 = extract<55:48>(v20856)
  t826 = extract<47:40>(v20856)
  t827 = extract<39:32>(v20856)
  t828 = extract<31:24>(v20856)
  t829 = extract<23:16>(v20856)
  t830 = extract<15:8>(v20856)
  t831 = extract<63:56>(v20104)
  t832 = extract<55:48>(v20104)
  t833 = extract<47:40>(v20104)
  t834 = extract<39:32>(v20104)
  t835 = extract<31:24>(v20104)
  t836 = extract<23:16>(v20104)
  t837 = extract<15:8>(v20104)
  t838 = extract<63:56>(v22293)
  t839 = extract<55:48>(v22293)
  t840 = extract<47:40>(v22293)
  t841 = extract<39:32>(v22293)
  t842 = extract<31:24>(v22293)
  t843 = extract<23:16>(v22293)
  t844 = extract<15:8>(v22293)
  t845 = extract<63:56>(v22319)
  t846 = extract<55:48>(v22319)
  t847 = extract<47:40>(v22319)
  t848 = extract<39:32>(v22319)
  t849 = extract<31:24>(v22319)
  t850 = extract<23:16>(v22319)
  t851 = extract<15:8>(v22319)
  t852 = extract<31:0>(v23737)
  t853 = (v23739 & 0x7ffffff)
  t854 = (v23758 & 0x7ffffff)
  t855 = (v23769 + 0x13)
  t856 = (v23772 & 0x7ffffff)
  t857 = extract<31:0>(v23793)
  t858 = extract<63:56>(v23793)
  t859 = extract<55:48>(v23793)
  t860 = extract<47:40>(v23793)
  t861 = extract<39:32>(v23793)
  t862 = extract<31:24>(v23793)
  t863 = extract<23:16>(v23793)
  t864 = extract<15:8>(v23793)
  t865 = (v23800 & 0x7ffffff)
  t866 = extract<31:0>(v23803)
  t867 = (v23860 & 0x7ffffff)
  t868 = (v23781 - v23761)
  t869 = (extract<31:0>(v23803) + zext<?>(v23873))
  t870 = (v23881 & 0x7ffffff)
  t871 = extract<63:56>(v23916)
  t872 = extract<55:48>(v23916)
  t873 = extract<47:40>(v23916)
  t874 = extract<39:32>(v23916)
  t875 = extract<31:24>(v23916)
  t876 = extract<23:16>(v23916)
  t877 = extract<15:8>(v23916)
  t878 = (v23906 - v23863)
  t879 = (v23816 - v23863)
  t880 = extract<31:0>(v23972)
  t881 = (v23997 + extract<31:0>(v23949))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141282e7f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ab2f46: mov rbp, rsp
    rbp = v2770;

    // 0x142ab2f50: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142ab2f5b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142ab2f64: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142ab2f70: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142ab2fab: mov rdi, rdx
    rdi = v2873;

    // 0x142ab2fae: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142ab2fbd: mov rdx, rax
    rdx = v2879;

    // 0x142ab2fe3: imul rsi, rdi
    rsi = v2912;

    // 0x142ab2fe7: mov rbx, rdi
    rbx = v2875;

    // 0x142ab2ff4: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142ab3003: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142ab3012: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142ab301e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142ab302d: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142ab303c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142ab304b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142ab305a: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142ab3069: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142ab308d: mov rdx, r13
    rdx = v2877;

    // 0x142ab30c1: mov rsi, rdi
    rsi = v3085;

    // 0x142ab30c4: mov r15, rdi
    r15 = v3085;

    // 0x142ab30c7: xor rsi, rdx
    rsi = v3137;

    // 0x142ab30ce: mov rcx, rsi
    rcx = v3150;

    // 0x142ab30d5: mov rdi, rsi
    rdi = v3150;

    // 0x142ab30e2: mov r14, rdi
    r14 = v3179;

    // 0x142ab30ef: mov rdi, r15
    rdi = v3141;

    // 0x142ab30f2: xor rdi, rsi
    rdi = v3188;

    // 0x142ab30f9: mov rcx, rdi
    rcx = v3199;

    // 0x142ab3100: mov r8, rdi
    r8 = v3199;

    // 0x142ab3142: mov rdi, r15
    rdi = v3141;

    // 0x142ab3145: xor rdi, rdx
    rdi = v3279;

    // 0x142ab314c: mov rcx, rdi
    rcx = v3301;

    // 0x142ab3153: mov r8, rdi
    r8 = v3301;

    // 0x142ab3199: mov rdi, r15
    rdi = v3141;

    // 0x142ab319c: xor rdi, rsi
    rdi = v3404;

    // 0x142ab31a3: mov rcx, rdi
    rcx = v3415;

    // 0x142ab31aa: mov r8, rdi
    r8 = v3415;

    // 0x142ab31ed: mov rcx, rax
    rcx = v2879;

    // 0x142ab31fa: sub rcx, r10
    rcx = v3520;

    // 0x142ab31fd: add r10, r9
    r10 = v3087;

    // 0x142ab3200: imul rcx, rbx
    rcx = v3539;

    // 0x142ab322f: mov r8, rsi
    r8 = v3598;

    // 0x142ab3260: mov rsi, rax
    rsi = v2879;

    // 0x142ab3279: imul rdi, rdx
    rdi = v3667;

    // 0x142ab327d: mov r9, rdx
    r9 = v3682;

    // 0x142ab32a4: mov rdx, rax
    rdx = v2879;

    // 0x142ab32b7: imul rsi, r9
    rsi = v3734;

    // 0x142ab32d8: mov rdx, rax
    rdx = v2879;

    // 0x142ab32eb: imul rsi, r9
    rsi = v3779;

    // 0x142ab330d: mov rdx, rax
    rdx = v2879;

    // 0x142ab3320: imul rsi, r9
    rsi = v3824;

    // 0x142ab3345: mov rdx, rax
    rdx = v2879;

    // 0x142ab3358: imul rsi, r9
    rsi = v3880;

    // 0x142ab338d: imul rdx, r9
    rdx = v3934;

    // 0x142ab33a5: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2883;

    // 0x142ab33a9: mov rcx, rsi
    rcx = v3974;

    // 0x142ab33bc: mov rbx, rdx
    rbx = v3988;

    // 0x142ab3401: mov rax, rsi
    rax = v3974;

    // 0x142ab3414: imul rcx, r9
    rcx = v4078;

    // 0x142ab343a: mov rax, rsi
    rax = v3974;

    // 0x142ab344d: imul rcx, r9
    rcx = v4160;

    // 0x142ab3451: mov r10, r9
    r10 = v3688;

    // 0x142ab3465: mov rax, r8
    rax = v3801;

    // 0x142ab346f: mov r9, rax
    r9 = v4212;

    // 0x142ab347c: mov r14, rdx
    r14 = v4216;

    // 0x142ab3489: imul rbx, r10
    rbx = v3996;

    // 0x142ab34aa: mov rdx, rdi
    rdx = v3756;

    // 0x142ab3544: mov r12, rcx
    r12 = v4557;

    // 0x142ab356d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3946;

    // 0x142ab35ab: mov rax, qword ptr [rbp - 0xe8]
    rax = v4212;

    // 0x142ab35b9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3756;

    // 0x142ab35c3: mov r8, qword ptr [rbp - 0x80]
    r8 = v4216;

    // 0x142ab35d4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4008;

    // 0x142ab35d8: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4038;

    // 0x142ab35df: mov r12, qword ptr [rbp - 0x108]
    r12 = v4275;

    // 0x142ab364b: mov r9, rdx
    r9 = v4953;

    // 0x142ab3690: mov rsi, qword ptr [rbp - 8]
    rsi = v2831;

    // 0x142ab3697: mov rax, qword ptr [rbp - 0x30]
    rax = v2883;

    // 0x142ab36ab: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5090;

    // 0x142ab36d0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4008;

    // 0x142ab36de: mov rax, qword ptr [rbp - 0x58]
    rax = v3846;

    // 0x142ab36e8: mov r8, rcx
    r8 = v5162;

    // 0x142ab36ef: mov rcx, rax
    rcx = v5168;

    // 0x142ab370a: mov rax, qword ptr [rbp - 0x28]
    rax = v4665;

    // 0x142ab3716: mov r9, rcx
    r9 = v5192;

    // 0x142ab37cf: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3846;

    // 0x142ab37d6: mov r14, qword ptr [rbp - 0x38]
    r14 = v5162;

    // 0x142ab387b: mov rax, qword ptr [rbp - 0x30]
    rax = v2883;

    // 0x142ab388f: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5873;

    // 0x142ab38a2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3902;

    // 0x142ab38a9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3700;

    // 0x142ab38b6: mov r11, rdx
    r11 = v5912;

    // 0x142ab38b9: mov rsi, rcx
    rsi = v5916;

    // 0x142ab38cf: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5530;

    // 0x142ab38e6: mov r10, rsi
    r10 = v5929;

    // 0x142ab39b0: mov r9, qword ptr [rbp - 0x50]
    r9 = v3902;

    // 0x142ab39b8: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3700;

    // 0x142ab3a7e: mov rsi, qword ptr [rbp - 8]
    rsi = v2831;

    // 0x142ab3a85: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2883;

    // 0x142ab3a99: imul rax, qword ptr [rbp - 0x10]
    rax = v6663;

    // 0x142ab3a9e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2877;

    // 0x142ab3ad7: mov rax, qword ptr [rbp - 0x98]
    rax = v4615;

    // 0x142ab3ae5: mov r8, rdx
    r8 = v6738;

    // 0x142ab3aec: mov rsi, rax
    rsi = v6742;

    // 0x142ab3b00: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6288;

    // 0x142ab3b56: mov r14, rsi
    r14 = v6768;

    // 0x142ab3bf2: mov r12, rdx
    r12 = v7174;

    // 0x142ab3bfb: mov r14, qword ptr [rbp - 0x30]
    r14 = v6738;

    // 0x142ab3c32: mov r8, rdx
    r8 = v7281;

    // 0x142ab3cad: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4109;

    // 0x142ab3cc5: mov r15, r8
    r15 = v7523;

    // 0x142ab3ce1: mov r13, qword ptr [rbp - 8]
    r13 = v2831;

    // 0x142ab3ce8: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3091;

    // 0x142ab3cff: mov r11, qword ptr [rbp - 0x168]
    r11 = v3496;

    // 0x142ab3d11: add rdx, rcx
    rdx = v7590;

    // 0x142ab3d14: mov rax, qword ptr [rbp - 0xd0]
    rax = v3520;

    // 0x142ab3d1b: sub rax, rcx
    rax = v7600;

    // 0x142ab3d1e: sub rsi, rcx
    rsi = v7564;

    // 0x142ab3d21: mov rcx, rax
    rcx = v7602;

    // 0x142ab3d24: imul rcx, qword ptr [rbp - 0x48]
    rcx = v7618;

    // 0x142ab3d3c: mov rdi, rcx
    rdi = v7620;

    // 0x142ab3d62: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3630;

    // 0x142ab3d6d: add rdx, rcx
    rdx = v7678;

    // 0x142ab3d77: sub rax, rcx
    rax = v7686;

    // 0x142ab3d87: mov rbx, rcx
    rbx = v7729;

    // 0x142ab3da4: mov rdi, qword ptr [rbp - 0x178]
    rdi = v2979;

    // 0x142ab3dd2: sub rcx, rdx
    rcx = v7798;

    // 0x142ab3de5: add rax, rdx
    rax = v7824;

    // 0x142ab3df5: mov r12, qword ptr [rbp - 0x40]
    r12 = v3598;

    // 0x142ab3dfd: add rcx, rsi
    rcx = v7842;

    // 0x142ab3e11: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3141;

    // 0x142ab3e18: xor rsi, rax
    rsi = v7875;

    // 0x142ab3e1f: mov rcx, rsi
    rcx = v7886;

    // 0x142ab3e26: mov rdx, rsi
    rdx = v7886;

    // 0x142ab3e48: mov r14, qword ptr [rbp - 0x120]
    r14 = v2920;

    // 0x142ab3e4f: mov r8, r14
    r8 = v7935;

    // 0x142ab3e59: mov rcx, r8
    rcx = v7946;

    // 0x142ab3e60: mov rdi, r8
    rdi = v7946;

    // 0x142ab3e88: mov r8, r14
    r8 = v7935;

    // 0x142ab3e92: mov rcx, r8
    rcx = v8007;

    // 0x142ab3e99: mov rdx, r8
    rdx = v8007;

    // 0x142ab3ec4: mov r9, r14
    r9 = v7935;

    // 0x142ab3ece: mov rcx, r9
    rcx = v8074;

    // 0x142ab3ed5: mov rdi, r9
    rdi = v8074;

    // 0x142ab3ef3: mov r9, r14
    r9 = v7935;

    // 0x142ab3efd: mov rcx, r9
    rcx = v8132;

    // 0x142ab3f04: mov r10, r9
    r10 = v8132;

    // 0x142ab3f52: mov r9, qword ptr [rbp - 0x48]
    r9 = v2875;

    // 0x142ab3f6a: sub rsi, rax
    rsi = v8263;

    // 0x142ab3f6d: imul rsi, r8
    rsi = v8265;

    // 0x142ab3f7f: mov r9, rcx
    r9 = v8288;

    // 0x142ab3f93: mov r8, r14
    r8 = v7935;

    // 0x142ab3f9d: mov rcx, r8
    rcx = v8319;

    // 0x142ab3fa4: mov r10, r8
    r10 = v8319;

    // 0x142ab3fbf: add rsi, rax
    rsi = v8273;

    // 0x142ab3fc2: mov rcx, r10
    rcx = v8359;

    // 0x142ab3fe3: mov rdi, r14
    rdi = v7935;

    // 0x142ab3fed: mov rcx, rdi
    rcx = v8420;

    // 0x142ab3ff4: mov r8, rdi
    r8 = v8420;

    // 0x142ab3ffe: add rax, rsi
    rax = v8377;

    // 0x142ab4012: mov rsi, r14
    rsi = v7935;

    // 0x142ab401c: mov rcx, rsi
    rcx = v8479;

    // 0x142ab4023: mov rdi, rsi
    rdi = v8479;

    // 0x142ab404e: mov r9, r14
    r9 = v7935;

    // 0x142ab4058: mov rcx, r9
    rcx = v8546;

    // 0x142ab405f: mov rsi, r9
    rsi = v8546;

    // 0x142ab407d: mov r9, r14
    r9 = v7935;

    // 0x142ab4087: mov rcx, r9
    rcx = v8604;

    // 0x142ab408e: mov r10, r9
    r10 = v8604;

    // 0x142ab40bf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3630;

    // 0x142ab40cc: mov r12, r13
    r12 = v7555;

    // 0x142ab4104: mov rdi, r14
    rdi = v7935;

    // 0x142ab410e: mov rcx, rdi
    rcx = v8745;

    // 0x142ab4115: mov r9, rdi
    r9 = v8745;

    // 0x142ab4130: mov rcx, r9
    rcx = v8785;

    // 0x142ab4136: sub rcx, rsi
    rcx = v8805;

    // 0x142ab4150: mov r15, qword ptr [rbp - 0x150]
    r15 = v3057;

    // 0x142ab4157: mov r9, r15
    r9 = v8833;

    // 0x142ab415a: xor r9, rdx
    r9 = t1;

    // 0x142ab415d: imul r9, rdx
    r9 = t2;

    // 0x142ab4161: mov rcx, r9
    rcx = v8844;

    // 0x142ab4164: shr rcx, 0x3c
    rcx = t3;

    // 0x142ab4168: mov r8, r9
    r8 = v8844;

    // 0x142ab416b: shr r8, 0x20
    r8 = t4;

    // 0x142ab416f: shr r8, cl
    r8 = t5;

    // 0x142ab417c: mov r11, r15
    r11 = v8833;

    // 0x142ab417f: xor r11, r10
    r11 = t6;

    // 0x142ab4182: imul r11, r10
    r11 = t7;

    // 0x142ab4186: mov rcx, r11
    rcx = v8884;

    // 0x142ab4189: shr rcx, 0x3c
    rcx = t8;

    // 0x142ab418d: mov rbx, r11
    rbx = v8884;

    // 0x142ab4190: shr rbx, 0x20
    rbx = t9;

    // 0x142ab4194: shr rbx, cl
    rbx = t10;

    // 0x142ab4197: xor r8, r9
    r8 = t11;

    // 0x142ab419a: imul r8, rdx
    r8 = t12;

    // 0x142ab419e: xor rbx, r11
    rbx = t13;

    // 0x142ab41a1: imul rbx, r10
    rbx = t14;

    // 0x142ab41a5: xor rbx, r8
    rbx = t15;

    // 0x142ab41b2: xor r10, rbx
    r10 = t16;

    // 0x142ab41bf: mov r9, r15
    r9 = v8833;

    // 0x142ab41c2: xor r9, rdx
    r9 = t17;

    // 0x142ab41c5: imul r9, rdx
    r9 = t18;

    // 0x142ab41c9: mov rcx, r9
    rcx = v8962;

    // 0x142ab41cc: shr rcx, 0x3c
    rcx = t19;

    // 0x142ab41d0: mov r11, r9
    r11 = v8962;

    // 0x142ab41d3: shr r11, 0x20
    r11 = t20;

    // 0x142ab41d7: shr r11, cl
    r11 = t21;

    // 0x142ab41da: xor r11, r9
    r11 = t22;

    // 0x142ab41dd: imul r11, rdx
    r11 = t23;

    // 0x142ab41e1: xor r11, r8
    r11 = t24;

    // 0x142ab41ee: xor rcx, r11
    rcx = t25;

    // 0x142ab41ff: mov r11, qword ptr [rbp - 0x40]
    r11 = v3598;

    // 0x142ab420a: add rdx, rax
    rdx = v8449;

    // 0x142ab4222: or rcx, r10
    rcx = t26;

    // 0x142ab4225: sete bl
    rbx = t27;

    // 0x142ab4235: mov r11, r15
    r11 = v8833;

    // 0x142ab4238: xor r11, r10
    r11 = t28;

    // 0x142ab423b: imul r11, r10
    r11 = t29;

    // 0x142ab423f: mov rcx, r11
    rcx = v9097;

    // 0x142ab4242: shr rcx, 0x3c
    rcx = t30;

    // 0x142ab4246: mov r14, r11
    r14 = v9097;

    // 0x142ab4249: shr r14, 0x20
    r14 = t31;

    // 0x142ab424d: shr r14, cl
    r14 = t32;

    // 0x142ab4250: xor r14, r11
    r14 = t33;

    // 0x142ab4253: imul r14, r10
    r14 = t34;

    // 0x142ab4257: xor r14, r8
    r14 = t35;

    // 0x142ab426d: sete r10b
    r10 = t36;

    // 0x142ab4277: mov r14, r10
    r14 = v9160;

    // 0x142ab4284: mov rbx, r15
    rbx = v8833;

    // 0x142ab4287: xor rbx, r10
    rbx = t37;

    // 0x142ab428a: imul rbx, r10
    rbx = t38;

    // 0x142ab428e: mov rcx, rbx
    rcx = v9180;

    // 0x142ab4291: shr rcx, 0x3c
    rcx = t39;

    // 0x142ab4295: mov r11, rbx
    r11 = v9180;

    // 0x142ab4298: shr r11, 0x20
    r11 = t40;

    // 0x142ab429c: shr r11, cl
    r11 = t41;

    // 0x142ab429f: xor r11, rbx
    r11 = t42;

    // 0x142ab42a2: imul r11, r10
    r11 = t43;

    // 0x142ab42a6: xor r11, r8
    r11 = t44;

    // 0x142ab42a9: sub r11, rax
    r11 = t45;

    // 0x142ab42ac: sub r11, rsi
    r11 = v9227;

    // 0x142ab42af: sub r11, rdi
    r11 = v9235;

    // 0x142ab42b2: sub r11, r9
    r11 = v9243;

    // 0x142ab42bf: add rax, r11
    rax = t46;

    // 0x142ab42c9: add rdx, r9
    rdx = v9269;

    // 0x142ab42dd: add rcx, rax
    rcx = v9287;

    // 0x142ab42e7: mov rax, qword ptr [rbp - 0x170]
    rax = v3375;

    // 0x142ab42fc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2805;

    // 0x142ab4300: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3018;

    // 0x142ab4307: sub rdx, rsi
    rdx = t47;

    // 0x142ab430a: mov rcx, r13
    rcx = v8727;

    // 0x142ab430d: or rcx, qword ptr [rbp - 0x148]
    rcx = v8699;

    // 0x142ab4314: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8245;

    // 0x142ab4322: or rdi, r12
    rdi = v9359;

    // 0x142ab4325: mov r13, qword ptr [rbp - 0x140]
    r13 = v8288;

    // 0x142ab432c: or rdi, r13
    rdi = v9372;

    // 0x142ab432f: or rdi, rcx
    rdi = v9381;

    // 0x142ab4332: or rdi, r14
    rdi = v9388;

    // 0x142ab4343: or rdi, rax
    rdi = v9413;

    // 0x142ab4346: imul rdi, rdx
    rdi = v9342;

    // 0x142ab434a: add rdi, rsi
    rdi = t48;

    // 0x142ab4376: mov rax, rdx
    rax = v9461;

    // 0x142ab4379: mov r15, qword ptr [rbp - 0x90]
    r15 = v2818;

    // 0x142ab4380: sub rax, r15
    rax = t49;

    // 0x142ab4387: or r14, r12
    r14 = v9064;

    // 0x142ab4391: mov r12, qword ptr [rbp - 0x138]
    r12 = v2966;

    // 0x142ab4398: mov ecx, r12d
    rcx = t50;

    // 0x142ab439b: and ecx, 0xe35db4
    rcx = t51;

    // 0x142ab43a1: add ecx, ecx
    rcx = t52;

    // 0x142ab43a8: lea r9d, [r12 + rdi]
    r9 = t53;

    // 0x142ab43b1: and r9d, edx
    r9 = t54;

    // 0x142ab43b4: neg ecx
    rcx = t55;

    // 0x142ab43b6: add ecx, r12d
    rcx = t56;

    // 0x142ab43b9: add ecx, 0x1e35db4
    rcx = t57;

    // 0x142ab43bf: and ecx, edx
    rcx = t58;

    // 0x142ab43c1: mov r8, r12
    r8 = v9514;

    // 0x142ab43c4: shr r8, 0x19
    r8 = t59;

    // 0x142ab43c8: mov rsi, r12
    rsi = v9514;

    // 0x142ab43cb: shr rsi, 0x18
    rsi = t60;

    // 0x142ab43cf: and esi, 0x16089a9
    rsi = t61;

    // 0x142ab43da: setb bl
    rbx = t62;

    // 0x142ab43e2: seta dil
    rdi = t63;

    // 0x142ab43e6: add r8d, ebx
    r8 = t64;

    // 0x142ab43ef: lea r9d, [r8 + r11]
    r9 = t65;

    // 0x142ab43f3: mov r10d, r9d
    r10 = t65;

    // 0x142ab43f6: and r10d, edx
    r10 = t66;

    // 0x142ab43f9: sub r9d, esi
    r9 = t67;

    // 0x142ab43fc: sub r9d, edi
    r9 = t68;

    // 0x142ab43ff: and edx, r9d
    rdx = t69;

    // 0x142ab4402: shl r9, 0x19
    r9 = t70;

    // 0x142ab4406: or rcx, r9
    rcx = t71;

    // 0x142ab4409: mov r9, r12
    r9 = v9514;

    // 0x142ab440c: shr r9, 0x32
    r9 = t72;

    // 0x142ab4410: shr r12, 0x31
    r12 = t73;

    // 0x142ab4414: and r12d, 0x117f
    r12 = t74;

    // 0x142ab4425: sete r14b
    r14 = t75;

    // 0x142ab4429: and r14d, ebx
    r14 = t76;

    // 0x142ab4432: setb r8b
    r8 = t77;

    // 0x142ab4436: or r8d, r14d
    r8 = t78;

    // 0x142ab443e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5234;

    // 0x142ab4442: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5212;

    // 0x142ab4457: seta bl
    rbx = t79;

    // 0x142ab445a: add esi, edi
    rsi = t80;

    // 0x142ab445c: neg esi
    rsi = t81;

    // 0x142ab4466: sete dl
    rdx = t82;

    // 0x142ab4469: and edx, edi
    rdx = t83;

    // 0x142ab446b: or edx, ebx
    rdx = t84;

    // 0x142ab446d: add edx, r12d
    rdx = t85;

    // 0x142ab4470: add r8d, r9d
    r8 = t86;

    // 0x142ab4473: sub r8d, edx
    r8 = t87;

    // 0x142ab4480: and rsi, rcx
    rsi = t88;

    // 0x142ab4483: add r8d, 0x28bf
    r8 = t89;

    // 0x142ab448a: shl r8, 0x32
    r8 = t90;

    // 0x142ab448e: sub rsi, r15
    rsi = t91;

    // 0x142ab4491: add rsi, r8
    rsi = t92;

    // 0x142ab4494: sub rsi, rax
    rsi = v9923;

    // 0x142ab4497: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9496;

    // 0x142ab44a2: add rsi, rax
    rsi = v9492;

    // 0x142ab44a5: add rsi, r15
    rsi = v9482;

    // 0x142ab44b9: mov rdi, qword ptr [rbp - 8]
    rdi = v2831;

    // 0x142ab44c0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2992;

    // 0x142ab44c4: sub rax, rcx
    rax = t93;

    // 0x142ab44d1: add rsi, rax
    rsi = t94;

    // 0x142ab44d8: add rsi, rcx
    rsi = v9983;

    // 0x142ab44fa: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3005;

    // 0x142ab450b: or rdi, r13
    rdi = v9379;

    // 0x142ab451c: mov rax, rdi
    rax = v10063;

    // 0x142ab4523: add rax, rdx
    rax = v10043;

    // 0x142ab4538: mov r9, qword ptr [rbp - 0x58]
    r9 = v3846;

    // 0x142ab453f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3756;

    // 0x142ab454e: mov r8, qword ptr [rbp - 0x50]
    r8 = v3902;

    // 0x142ab4563: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3700;

    // 0x142ab456d: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4212;

    // 0x142ab45af: mov r13, qword ptr [rbp - 0x98]
    r13 = v4615;

    // 0x142ab45b9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6738;

    // 0x142ab45fa: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5162;

    // 0x142ab4627: mov r8, rsi
    r8 = v10574;

    // 0x142ab463f: add rax, qword ptr [rbp - 0x138]
    rax = v10094;

    // 0x142ab4653: mov rsi, r15
    rsi = v10172;

    // 0x142ab465e: mov rdx, r13
    rdx = v10326;

    // 0x142ab466c: mov rax, qword ptr [rbp - 0x58]
    rax = v3846;

    // 0x142ab4673: mov rcx, r14
    rcx = v10182;

    // 0x142ab4687: mov r15, qword ptr [rbp - 0x70]
    r15 = v10218;

    // 0x142ab4699: mov r15, qword ptr [rbp - 0x78]
    r15 = v10263;

    // 0x142ab46a8: mov r15, qword ptr [rbp - 0x90]
    r15 = v10356;

    // 0x142ab46c0: mov r15, qword ptr [rbp - 0x18]
    r15 = v10415;

    // 0x142ab46cf: mov r15, qword ptr [rbp - 8]
    r15 = v10466;

    // 0x142ab4721: mov r12, rdi
    r12 = v10943;

    // 0x142ab472b: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3756;

    // 0x142ab4741: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3902;

    // 0x142ab474c: mov r9, qword ptr [rbp - 0x58]
    r9 = v3846;

    // 0x142ab4754: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10115;

    // 0x142ab4772: mov r15, qword ptr [rbp - 0x70]
    r15 = v10690;

    // 0x142ab4784: mov rcx, rax
    rcx = v11084;

    // 0x142ab47a4: mov r12, rbx
    r12 = v10965;

    // 0x142ab47b8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5162;

    // 0x142ab47c6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6738;

    // 0x142ab47d8: mov r8, r15
    r8 = v11063;

    // 0x142ab47f4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10719;

    // 0x142ab480d: mov r13, qword ptr [rbp - 0x110]
    r13 = v4193;

    // 0x142ab4846: mov r15, r8
    r15 = v11360;

    // 0x142ab486c: mov r14, qword ptr [rbp - 0x90]
    r14 = v10751;

    // 0x142ab4882: mov rbx, r9
    rbx = v11005;

    // 0x142ab488c: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3700;

    // 0x142ab4897: mov rax, rdx
    rax = v11272;

    // 0x142ab48af: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11282;

    // 0x142ab490d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10943;

    // 0x142ab4914: mov rax, qword ptr [rbp - 0xa8]
    rax = v10965;

    // 0x142ab492a: mov rcx, r11
    rcx = v10996;

    // 0x142ab493b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4212;

    // 0x142ab495f: mov r15, qword ptr [rbp - 0x50]
    r15 = v11428;

    // 0x142ab4997: mov rdx, qword ptr [rbp - 8]
    rdx = v10815;

    // 0x142ab49b6: mov rax, qword ptr [rbp - 0x130]
    rax = v10974;

    // 0x142ab49c2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4615;

    // 0x142ab49cc: mov r12, qword ptr [rbp - 0x18]
    r12 = v10783;

    // 0x142ab49ed: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11282;

    // 0x142ab49f3: mov r11, qword ptr [rbp - 0x110]
    r11 = v11360;

    // 0x142ab4a07: mov r14, r8
    r14 = v11543;

    // 0x142ab4a0f: mov r8, qword ptr [rbp - 0x78]
    r8 = v11623;

    // 0x142ab4a13: mov r15, qword ptr [rbp - 0xf0]
    r15 = v11765;

    // 0x142ab4a49: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10861;

    // 0x142ab4a67: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6738;

    // 0x142ab4a6e: mov rsi, qword ptr [rbp - 8]
    rsi = v10815;

    // 0x142ab4a90: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11428;

    // 0x142ab4aae: mov r13, qword ptr [rbp - 0x98]
    r13 = v12030;

    // 0x142ab4ab5: mov r9, qword ptr [rbp - 0xa0]
    r9 = v11856;

    // 0x142ab4ac5: mov r9, qword ptr [rbp - 8]
    r9 = v12141;

    // 0x142ab4aeb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v11200;

    // 0x142ab4af2: mov rsi, qword ptr [rbp - 0x120]
    rsi = v11178;

    // 0x142ab4b08: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11282;

    // 0x142ab4b25: mov r8, qword ptr [rbp - 0x78]
    r8 = v11623;

    // 0x142ab4b39: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v11856;

    // 0x142ab4bbe: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5162;

    // 0x142ab4bc5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10861;

    // 0x142ab4c14: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5971;

    // 0x142ab4c1b: mov r8, qword ptr [rbp - 0x278]
    r8 = v5949;

    // 0x142ab4c35: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10907;

    // 0x142ab4c77: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v11322;

    // 0x142ab4c95: mov r11, qword ptr [rbp - 0x288]
    r11 = v5110;

    // 0x142ab4ca0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10965;

    // 0x142ab4cbd: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v10996;

    // 0x142ab4cef: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11014;

    // 0x142ab4d20: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v11522;

    // 0x142ab4d91: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6810;

    // 0x142ab4d98: mov rsi, qword ptr [rbp - 0x268]
    rsi = v6788;

    // 0x142ab4ddb: mov rbx, qword ptr [rbp - 0x280]
    rbx = v5893;

    // 0x142ab4e22: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11200;

    // 0x142ab4e48: mov rcx, qword ptr [rbp - 0x258]
    rcx = v7535;

    // 0x142ab4e4f: mov rdx, qword ptr [rbp - 0x230]
    rdx = v8204;

    // 0x142ab4e77: mov rcx, qword ptr [rbp - 0x120]
    rcx = v11178;

    // 0x142ab4ea4: mov rcx, qword ptr [rbp - 0x270]
    rcx = v6685;

    // 0x142ab4f18: mov r10, qword ptr [rbp - 0x260]
    r10 = v7700;

    // 0x142ab4f1f: mov r12, qword ptr [rbp - 0x248]
    r12 = v7856;

    // 0x142ab4f26: mov r15, qword ptr [rbp - 0x238]
    r15 = v8222;

    // 0x142ab4f62: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v2673;

    // 0x142ab4f69: mov rcx, qword ptr [rbp - 0x150]
    rcx = v9299;

    // 0x142ab4f73: mov rcx, qword ptr [rbp - 0x208]
    rcx = v9431;

    // 0x142ab4f7e: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v9953;

    // 0x142ab4f8d: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v10007;

    // 0x142ab4fb3: or rcx, r8
    rcx = v14000;

    // 0x142ab4fd2: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v10597;

    // 0x142ab4fd9: add rax, rcx
    rax = v14023;

    // 0x142ab4fdc: add rdx, rcx
    rdx = v14029;

    // 0x142ab4fdf: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3005;

    // 0x142ab4ff4: add rcx, qword ptr [rbp - 0x138]
    rcx = v10094;

    // 0x142ab4ffb: mov rbx, qword ptr [rbp - 0x148]
    rbx = v8699;

    // 0x142ab5006: mov rsi, qword ptr [rbp - 0x200]
    rsi = v10075;

    // 0x142ab500d: add rsi, rax
    rsi = v14069;

    // 0x142ab5010: sub rdx, rax
    rdx = v14043;

    // 0x142ab5013: sub rcx, rax
    rcx = v14059;

    // 0x142ab5016: mov r15, qword ptr [rbp - 0x210]
    r15 = v8727;

    // 0x142ab5021: add rsi, rdx
    rsi = v14101;

    // 0x142ab5024: sub rcx, rdx
    rcx = v14091;

    // 0x142ab5027: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9496;

    // 0x142ab5032: add rcx, rsi
    rcx = v14105;

    // 0x142ab5046: mov rcx, qword ptr [rbp - 0x290]
    rcx = v3031;

    // 0x142ab504d: imul rax, rcx
    rax = t95;

    // 0x142ab5055: add rax, rcx
    rax = v14148;

    // 0x142ab5069: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8245;

    // 0x142ab5070: imul r8, rdx
    r8 = v14177;

    // 0x142ab5074: mov rax, qword ptr [rbp - 0x178]
    rax = v2979;

    // 0x142ab5093: mov r11, qword ptr [rbp - 0x140]
    r11 = v8288;

    // 0x142ab50ba: lea rdi, [rsi + rcx]
    rdi = v14219;

    // 0x142ab50be: imul rdi, rdx
    rdi = v14221;

    // 0x142ab50da: or r11, rdx
    r11 = v14179;

    // 0x142ab50e4: or r11, qword ptr [rbp - 0x170]
    r11 = v14267;

    // 0x142ab50f5: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v3070;

    // 0x142ab50fc: imul r9, r10
    r9 = t96;

    // 0x142ab5100: mov rdx, qword ptr [rbp - 0x298]
    rdx = v3559;

    // 0x142ab5107: sub r10, rdx
    r10 = v14283;

    // 0x142ab510a: imul r11, r10
    r11 = v14291;

    // 0x142ab510e: mov r14, qword ptr [rbp - 0x218]
    r14 = v9461;

    // 0x142ab5115: sub r14, rdx
    r14 = v14303;

    // 0x142ab5118: add rdx, r11
    rdx = v14299;

    // 0x142ab511f: sub r14, r11
    r14 = t97;

    // 0x142ab5122: mov rdx, rbx
    rdx = v14067;

    // 0x142ab5129: add r11, r14
    r11 = v14299;

    // 0x142ab512c: sub r10, r11
    r10 = t98;

    // 0x142ab512f: sub r8, rax
    r8 = v14181;

    // 0x142ab514a: sub r8, r11
    r8 = v14380;

    // 0x142ab515a: sub rsi, rdi
    rsi = v14238;

    // 0x142ab5176: sub rsi, r8
    rsi = v14410;

    // 0x142ab5180: mov rdx, qword ptr [rbp - 0x2a8]
    rdx = v3044;

    // 0x142ab5199: add r12, rdx
    r12 = v14460;

    // 0x142ab51a6: imul r13, rdx
    r13 = t99;

    // 0x142ab51b8: add rdx, r13
    rdx = v14482;

    // 0x142ab51bb: mov r15, qword ptr [rbp - 0xe0]
    r15 = v9496;

    // 0x142ab51c6: add rdx, r12
    rdx = v14472;

    // 0x142ab51c9: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v2673;

    // 0x142ab51d8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v14313;

    // 0x142ab51dc: sub r9, rdx
    r9 = t100;

    // 0x142ab51df: add rdx, r14
    rdx = v14527;

    // 0x142ab51e2: sub r9, r14
    r9 = v14529;

    // 0x142ab51e5: add rdx, r10
    rdx = v14537;

    // 0x142ab51e8: sub r9, r10
    r9 = v14545;

    // 0x142ab51ef: add r9, rdx
    r9 = v14553;

    // 0x142ab5204: imul rdx, qword ptr [rbp - 0x100]
    rdx = v14592;

    // 0x142ab5213: add rdx, rax
    rdx = v14598;

    // 0x142ab5216: add rdx, r11
    rdx = v14606;

    // 0x142ab5226: add rax, rbx
    rax = v14624;

    // 0x142ab5243: sub rsi, rcx
    rsi = v14440;

    // 0x142ab525b: sub rsi, rdx
    rsi = v14657;

    // 0x142ab5273: add rax, qword ptr [rbp - 0x178]
    rax = v2979;

    // 0x142ab527e: add rax, rdi
    rax = v14709;

    // 0x142ab5281: add rax, r8
    rax = v14717;

    // 0x142ab5284: add rax, rcx
    rax = v14725;

    // 0x142ab5287: add rax, rdx
    rax = v14733;

    // 0x142ab528a: add rax, r9
    rax = v14741;

    // 0x142ab52a8: pop rbp
    rbp = v2057;

    // 0x14242d214: mov rbp, rsp
    rbp = v14788;

    // 0x14242d223: mov r15, qword ptr [r12 + 0x198]
    r15 = v14632;

    // 0x14242d25c: mov rax, rsi
    rax = v14854;

    // 0x14242d25f: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14242d289: imul rsi, rax
    rsi = v14902;

    // 0x14242d28d: mov r11, rax
    r11 = v14856;

    // 0x14242d2a9: mov rbx, rsi
    rbx = v14949;

    // 0x14242d2cc: mov rax, rdx
    rax = v14810;

    // 0x14242d2cf: mov rdi, rdx
    rdi = v14810;

    // 0x14242d2d9: mov rcx, rdi
    rcx = v14996;

    // 0x14242d2e0: mov rdx, rdi
    rdx = v14996;

    // 0x14242d2e7: shr rdx, cl
    rdx = v15011;

    // 0x14242d2fb: mov rdi, rax
    rdi = v14985;

    // 0x14242d305: mov rcx, rdi
    rcx = v15047;

    // 0x14242d30c: mov rsi, rdi
    rsi = v15047;

    // 0x14242d323: mov r10, rax
    r10 = v14985;

    // 0x14242d331: mov rcx, r10
    rcx = v15105;

    // 0x14242d338: mov rdi, r10
    rdi = v15105;

    // 0x14242d357: mov r9, rax
    r9 = v14985;

    // 0x14242d361: mov rcx, r9
    rcx = v15160;

    // 0x14242d368: mov r10, r9
    r10 = v15160;

    // 0x14242d36f: shr r10, cl
    r10 = v15175;

    // 0x14242d3d3: mov r9, rsi
    r9 = v15323;

    // 0x14242d3d6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14242d3e8: mov rdi, rax
    rdi = v15327;

    // 0x14242d3eb: xor rdi, rsi
    rdi = t101;

    // 0x14242d3ee: imul rdi, rsi
    rdi = t102;

    // 0x14242d3f2: mov rcx, rdi
    rcx = v15340;

    // 0x14242d3f5: shr rcx, 0x3c
    rcx = t103;

    // 0x14242d3f9: mov rdx, rdi
    rdx = v15340;

    // 0x14242d3fc: shr rdx, 0x20
    rdx = t104;

    // 0x14242d400: shr rdx, cl
    rdx = t105;

    // 0x14242d403: xor rdx, rdi
    rdx = t106;

    // 0x14242d406: imul rdx, rsi
    rdx = t107;

    // 0x14242d40a: mov r10, rdx
    r10 = v15376;

    // 0x14242d417: mov rdi, rax
    rdi = v15327;

    // 0x14242d41a: mov rdx, rax
    rdx = v15327;

    // 0x14242d41d: xor rdi, rsi
    rdi = t108;

    // 0x14242d420: imul rdi, rsi
    rdi = t109;

    // 0x14242d424: mov rcx, rdi
    rcx = v15395;

    // 0x14242d427: shr rcx, 0x3c
    rcx = t110;

    // 0x14242d42b: mov r8, rdi
    r8 = v15395;

    // 0x14242d42e: shr r8, 0x20
    r8 = t111;

    // 0x14242d432: shr r8, cl
    r8 = t112;

    // 0x14242d435: xor r8, rdi
    r8 = t113;

    // 0x14242d438: imul r8, rsi
    r8 = t114;

    // 0x14242d446: mov r11, rbx
    r11 = v14951;

    // 0x14242d456: xor r8, r10
    r8 = t115;

    // 0x14242d463: xor rax, r8
    rax = t116;

    // 0x14242d46d: sete sil
    rsi = t117;

    // 0x14242d47f: mov r8, rdx
    r8 = v15386;

    // 0x14242d489: xor r8, rdi
    r8 = t118;

    // 0x14242d48c: imul r8, rdi
    r8 = t119;

    // 0x14242d490: mov rcx, r8
    rcx = v15534;

    // 0x14242d493: shr rcx, 0x3c
    rcx = t120;

    // 0x14242d497: mov r9, r8
    r9 = v15534;

    // 0x14242d49a: shr r9, 0x20
    r9 = t121;

    // 0x14242d49e: shr r9, cl
    r9 = t122;

    // 0x14242d4a1: xor r9, r8
    r9 = t123;

    // 0x14242d4a4: imul r9, rdi
    r9 = t124;

    // 0x14242d4a8: xor r9, r10
    r9 = t125;

    // 0x14242d4b9: xor rax, r9
    rax = t126;

    // 0x14242d4c3: sete bl
    rbx = t127;

    // 0x14242d4d3: mov r8, rdx
    r8 = v15386;

    // 0x14242d4d6: xor r8, rdi
    r8 = t128;

    // 0x14242d4d9: imul r8, rdi
    r8 = t129;

    // 0x14242d4dd: mov rcx, r8
    rcx = v15629;

    // 0x14242d4e0: shr rcx, 0x3c
    rcx = t130;

    // 0x14242d4e4: mov r9, r8
    r9 = v15629;

    // 0x14242d4e7: shr r9, 0x20
    r9 = t131;

    // 0x14242d4eb: shr r9, cl
    r9 = t132;

    // 0x14242d4ee: xor r9, r8
    r9 = t133;

    // 0x14242d4f1: imul r9, rdi
    r9 = t134;

    // 0x14242d4f5: xor r9, r10
    r9 = t135;

    // 0x14242d502: xor rax, r9
    rax = t136;

    // 0x14242d50c: sete r10b
    r10 = t137;

    // 0x14242d514: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14242d526: mov r9, rdx
    r9 = v15702;

    // 0x14242d529: xor r9, rdi
    r9 = t138;

    // 0x14242d52c: imul r9, rdi
    r9 = t139;

    // 0x14242d530: mov rcx, r9
    rcx = v15715;

    // 0x14242d533: shr rcx, 0x3c
    rcx = t140;

    // 0x14242d537: mov r8, r9
    r8 = v15715;

    // 0x14242d53a: shr r8, 0x20
    r8 = t141;

    // 0x14242d53e: shr r8, cl
    r8 = t142;

    // 0x14242d541: xor r8, r9
    r8 = t143;

    // 0x14242d544: imul r8, rdi
    r8 = t144;

    // 0x14242d552: mov r9, rdx
    r9 = v15702;

    // 0x14242d555: xor r9, rdi
    r9 = t145;

    // 0x14242d558: imul r9, rdi
    r9 = t146;

    // 0x14242d55c: mov rcx, r9
    rcx = v15766;

    // 0x14242d55f: shr rcx, 0x3c
    rcx = t147;

    // 0x14242d563: mov rax, r9
    rax = v15766;

    // 0x14242d566: shr rax, 0x20
    rax = t148;

    // 0x14242d56a: shr rax, cl
    rax = t149;

    // 0x14242d56d: xor rax, r9
    rax = t150;

    // 0x14242d570: imul rax, rdi
    rax = t151;

    // 0x14242d574: mov r9, rax
    r9 = v15802;

    // 0x14242d577: and bl, sil
    rbx = t152;

    // 0x14242d57a: and bl, r10b
    rbx = t153;

    // 0x14242d57d: movzx eax, bl
    rax = t154;

    // 0x14242d583: mov r11, rax
    r11 = v15826;

    // 0x14242d590: mov rsi, qword ptr [rbp - 0x50]
    rsi = v14970;

    // 0x14242d597: xor r8, r9
    r8 = t155;

    // 0x14242d59a: mov rax, r9
    rax = v15806;

    // 0x14242d5aa: sete dil
    rdi = t156;

    // 0x14242d5bc: mov r9, rdx
    r9 = v15702;

    // 0x14242d5c6: xor r9, r8
    r9 = t157;

    // 0x14242d5c9: imul r9, r8
    r9 = t158;

    // 0x14242d5cd: mov rcx, r9
    rcx = v15904;

    // 0x14242d5d0: shr rcx, 0x3c
    rcx = t159;

    // 0x14242d5d4: mov r10, r9
    r10 = v15904;

    // 0x14242d5d7: shr r10, 0x20
    r10 = t160;

    // 0x14242d5db: shr r10, cl
    r10 = t161;

    // 0x14242d5de: xor r10, r9
    r10 = t162;

    // 0x14242d5e1: imul r10, r8
    r10 = t163;

    // 0x14242d5e5: xor r10, rax
    r10 = t164;

    // 0x14242d5ff: sete r8b
    r8 = t165;

    // 0x14242d603: mov rbx, r8
    rbx = v15979;

    // 0x14242d617: xor rdx, r8
    rdx = t166;

    // 0x14242d61a: imul rdx, r8
    rdx = t167;

    // 0x14242d61e: mov rcx, rdx
    rcx = v16003;

    // 0x14242d621: shr rcx, 0x3c
    rcx = t168;

    // 0x14242d625: mov r10, rdx
    r10 = v16003;

    // 0x14242d628: shr r10, 0x20
    r10 = t169;

    // 0x14242d62c: shr r10, cl
    r10 = t170;

    // 0x14242d62f: xor r10, rdx
    r10 = t171;

    // 0x14242d632: imul r10, r8
    r10 = t172;

    // 0x14242d636: and dil, bl
    rdi = t173;

    // 0x14242d63c: mov r9, rsi
    r9 = v15848;

    // 0x14242d63f: xor r10, rax
    r10 = t174;

    // 0x14242d654: sete dl
    rdx = t175;

    // 0x14242d660: mov rcx, rax
    rcx = v16089;

    // 0x14242d675: or r11, rax
    r11 = v16109;

    // 0x14242d687: or r11, rax
    r11 = v16140;

    // 0x14242d691: mov rax, qword ptr [rbp - 0x60]
    rax = v15202;

    // 0x14242d695: or rax, qword ptr [rbp - 0x68]
    rax = v16171;

    // 0x14242d6a0: mov rdx, rax
    rdx = v16173;

    // 0x14242d6a3: or rdx, rcx
    rdx = v16191;

    // 0x14242d6a6: or rdx, r11
    rdx = v16193;

    // 0x14242d6ba: imul rcx, rdx
    rcx = v16218;

    // 0x14242d6cb: imul rax, qword ptr [r12 + 0x120]
    rax = v14506;

    // 0x14242d6e5: add rax, qword ptr [r12 + 0x150]
    rax = t176;

    // 0x14242d6f4: mov rax, qword ptr [r12]
    rax = v13930;

    // 0x14242d6ff: mov rax, qword ptr [r12 + 8]
    rax = v13943;

    // 0x14242d70b: mov rax, qword ptr [r12 + 0x30]
    rax = v13956;

    // 0x14242d714: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14242d720: mov r10, qword ptr [r12 + 0xf0]
    r10 = v14127;

    // 0x14242d728: mov rax, qword ptr [r12 + 0x100]
    rax = v14158;

    // 0x14242d755: mov rax, qword ptr [r12 + 0x170]
    rax = v14573;

    // 0x14242d76e: mov rax, qword ptr [rcx + r13]
    rax = v3005;

    // 0x14242d786: mov r14, qword ptr [rbp - 0x30]
    r14 = v14873;

    // 0x14242d78a: mov rcx, r14
    rcx = v16400;

    // 0x14242d7b1: mov r8, qword ptr [rbp - 0x88]
    r8 = v14951;

    // 0x14242d7c2: mov rbx, qword ptr [rbp - 0x58]
    rbx = v14858;

    // 0x14242d7c9: add rdx, rsi
    rdx = v16455;

    // 0x14242d82b: mov rsi, r14
    rsi = v16400;

    // 0x14242d845: add rdx, rdi
    rdx = v16598;

    // 0x14242d871: mov rsi, r14
    rsi = v16400;

    // 0x14242d88b: add rdx, rdi
    rdx = v16673;

    // 0x14242d8c5: mov r11, r15
    r11 = v14812;

    // 0x14242d8d8: mov r15, qword ptr [rbp - 0x28]
    r15 = v14914;

    // 0x14242d8dc: imul rax, r15
    rax = v16743;

    // 0x14242d8e3: mov rdx, r14
    rdx = v16400;

    // 0x14242d8e9: mov rsi, rax
    rsi = v16757;

    // 0x14242d90d: sub rax, rcx
    rax = v16800;

    // 0x14242d920: add rsi, rcx
    rsi = v16826;

    // 0x14242d927: add rsi, rdx
    rsi = v16834;

    // 0x14242d966: mov rcx, r10
    rcx = v16322;

    // 0x14242d977: mov rax, rcx
    rax = v16925;

    // 0x14242d97d: mov rdi, rax
    rdi = v16936;

    // 0x14242d980: imul r14, r15
    r14 = v16904;

    // 0x14242d9a6: mov r8, rdx
    r8 = v16971;

    // 0x14242d9a9: mov r10, rax
    r10 = v16970;

    // 0x14242d9ac: add r10, rdi
    r10 = v16941;

    // 0x14242d9d8: mov rdx, r10
    rdx = v16979;

    // 0x14242d9df: mov rdi, r10
    rdi = v16979;

    // 0x14242da25: mov rax, r10
    rax = v16979;

    // 0x14242daa5: mov rax, rdx
    rax = v17380;

    // 0x14242daca: add r14, rcx
    r14 = v17436;

    // 0x14242dad7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v16378;

    // 0x14242dade: mov rdx, rbx
    rdx = v17458;

    // 0x14242dae1: xor rdx, rax
    rdx = v17456;

    // 0x14242dae8: mov rcx, rdx
    rcx = v17469;

    // 0x14242daef: mov rsi, rdx
    rsi = v17469;

    // 0x14242db03: mov r8, rbx
    r8 = v17458;

    // 0x14242db06: xor r8, rdi
    r8 = v17498;

    // 0x14242db0d: mov rcx, r8
    rcx = v17509;

    // 0x14242db14: mov r9, r8
    r9 = v17509;

    // 0x14242db46: mov rdx, rbx
    rdx = v17458;

    // 0x14242db49: xor rdx, rax
    rdx = v17577;

    // 0x14242db50: mov rcx, rdx
    rcx = v17588;

    // 0x14242db57: mov r8, rdx
    r8 = v17588;

    // 0x14242db82: mov r8, rbx
    r8 = v17458;

    // 0x14242db85: xor r8, rax
    r8 = v17644;

    // 0x14242db8c: mov rcx, r8
    rcx = v17655;

    // 0x14242db93: mov r9, r8
    r9 = v17655;

    // 0x14242dbc6: mov r8, rbx
    r8 = v17458;

    // 0x14242dbc9: xor r8, rdx
    r8 = v17727;

    // 0x14242dbd0: mov rcx, r8
    rcx = v17738;

    // 0x14242dbd7: mov r9, r8
    r9 = v17738;

    // 0x14242dc02: mov r8, rcx
    r8 = v17799;

    // 0x14242dc13: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14985;

    // 0x14242dc1e: mov rcx, rsi
    rcx = v17830;

    // 0x14242dc25: mov rdx, rsi
    rdx = v17830;

    // 0x14242dc48: sub rcx, rdi
    rcx = v17881;

    // 0x14242dc4b: imul rcx, qword ptr [rbp - 0x60]
    rcx = v17883;

    // 0x14242dc50: add rcx, rdi
    rcx = v17891;

    // 0x14242dc68: add rax, rcx
    rax = v17895;

    // 0x14242dc8a: mov r10, qword ptr [rbp - 0x100]
    r10 = v15386;

    // 0x14242dc91: mov rsi, r10
    rsi = v17949;

    // 0x14242dc94: xor rsi, rdx
    rsi = t177;

    // 0x14242dc97: imul rsi, rdx
    rsi = t178;

    // 0x14242dc9b: mov rcx, rsi
    rcx = v17960;

    // 0x14242dc9e: shr rcx, 0x3c
    rcx = t179;

    // 0x14242dca2: mov r8, rsi
    r8 = v17960;

    // 0x14242dca5: shr r8, 0x20
    r8 = t180;

    // 0x14242dca9: shr r8, cl
    r8 = t181;

    // 0x14242dcac: xor r8, rsi
    r8 = t182;

    // 0x14242dcaf: imul r8, rdx
    r8 = t183;

    // 0x14242dcb3: xor r8, qword ptr [rbp - 0x40]
    r8 = t184;

    // 0x14242dcbb: mov rcx, r8
    rcx = v18000;

    // 0x14242dcbe: sub rcx, rax
    rcx = t185;

    // 0x14242dcc1: sub rcx, rdi
    rcx = v18020;

    // 0x14242dcce: add rdx, rcx
    rdx = t186;

    // 0x14242dcdb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v15702;

    // 0x14242dce2: xor r9, rsi
    r9 = t187;

    // 0x14242dce5: imul r9, rsi
    r9 = t188;

    // 0x14242dce9: mov rcx, r9
    rcx = v18057;

    // 0x14242dcec: shr rcx, 0x3c
    rcx = t189;

    // 0x14242dcf0: mov r8, r9
    r8 = v18057;

    // 0x14242dcf3: shr r8, 0x20
    r8 = t190;

    // 0x14242dcf7: shr r8, cl
    r8 = t191;

    // 0x14242dcfa: xor r8, r9
    r8 = t192;

    // 0x14242dcfd: imul r8, rsi
    r8 = t193;

    // 0x14242dd01: xor r8, qword ptr [rbp - 0xd8]
    r8 = t194;

    // 0x14242dd18: add rcx, rax
    rcx = v17925;

    // 0x14242dd1b: mov rsi, r8
    rsi = v18097;

    // 0x14242dd1e: sub rsi, rax
    rsi = t195;

    // 0x14242dd21: sub rsi, rdi
    rsi = v18131;

    // 0x14242dd24: sub rsi, rdx
    rsi = v18139;

    // 0x14242dd34: mov rdi, qword ptr [rbp - 0x80]
    rdi = v16140;

    // 0x14242dd3c: sub rsi, rax
    rsi = v18147;

    // 0x14242dd49: add rdx, rsi
    rdx = t196;

    // 0x14242dd53: add rcx, rax
    rcx = v18189;

    // 0x14242dd63: mov r13, qword ptr [rbp - 0xe0]
    r13 = v16089;

    // 0x14242dd6e: add rax, rdx
    rax = v18207;

    // 0x14242dd7f: mov r8, qword ptr [rbp - 0x78]
    r8 = v16731;

    // 0x14242dd8a: sub rax, rbx
    rax = v18251;

    // 0x14242dd9a: imul rdx, qword ptr [rbp - 0x90]
    rdx = v18269;

    // 0x14242dda2: add rdx, rbx
    rdx = v18277;

    // 0x14242dda5: mov rax, qword ptr [rbp - 0xe8]
    rax = v16283;

    // 0x14242ddac: sub rax, rdx
    rax = t197;

    // 0x14242ddb7: mov r9, rax
    r9 = v18299;

    // 0x14242ddc4: mov rax, qword ptr [rbp - 0xf0]
    rax = v16324;

    // 0x14242ddcb: imul rcx, rax
    rcx = t198;

    // 0x14242ddcf: sub rax, rdx
    rax = t199;

    // 0x14242ddd2: sub rcx, rdx
    rcx = t200;

    // 0x14242ddd5: add rdx, r9
    rdx = v18281;

    // 0x14242ddd8: sub rax, r9
    rax = v18313;

    // 0x14242dddb: sub rcx, r9
    rcx = v18321;

    // 0x14242dde2: add rdx, rax
    rdx = v18329;

    // 0x14242dde5: sub rcx, rax
    rcx = v18345;

    // 0x14242ddec: add rcx, rdx
    rcx = v18357;

    // 0x14242ddfc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v16296;

    // 0x14242de00: sub rsi, rax
    rsi = t201;

    // 0x14242de0d: add rdx, rsi
    rdx = t202;

    // 0x14242de16: mov sil, byte ptr [rbp - 2]
    rsi = t203;

    // 0x14242de1e: or sil, dil
    rsi = t203;

    // 0x14242de21: or sil, bl
    rsi = t203;

    // 0x14242de33: and sil, bl
    rsi = t204;

    // 0x14242de3a: or rsi, r13
    rsi = v18215;

    // 0x14242de3d: or rsi, qword ptr [rbp - 0x108]
    rsi = v16153;

    // 0x14242de55: add r11, rsi
    r11 = v18492;

    // 0x14242de5d: mov r8, r10
    r8 = v17949;

    // 0x14242de60: mov ebx, r8d
    rbx = t205;

    // 0x14242de63: and ebx, edi
    rbx = t206;

    // 0x14242de65: mov eax, r8d
    rax = t207;

    // 0x14242de68: and eax, 0x3995a2e
    rax = t208;

    // 0x14242de6d: add eax, eax
    rax = t209;

    // 0x14242de6f: lea r9d, [r10 + 0x7995a2e]
    r9 = t210;

    // 0x14242de76: and r9d, edi
    r9 = t211;

    // 0x14242de79: neg eax
    rax = t212;

    // 0x14242de7b: lea edx, [r10 + rax]
    rdx = t213;

    // 0x14242de7f: add edx, 0x7995a2e
    rdx = t214;

    // 0x14242de85: and edx, edi
    rdx = t215;

    // 0x14242de87: shr r10, 0x1b
    r10 = t216;

    // 0x14242de8b: mov esi, r10d
    rsi = t217;

    // 0x14242de8e: and esi, edi
    rsi = t218;

    // 0x14242de90: mov r12, r8
    r12 = v18510;

    // 0x14242de93: shr r12, 0x1a
    r12 = t219;

    // 0x14242de97: and r12d, 0xbc7d1b
    r12 = t220;

    // 0x14242dea3: seta al
    rax = t221;

    // 0x14242dea9: adc r10d, 0x45e3e8d
    r10 = t222;

    // 0x14242deba: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v16846;

    // 0x14242dec5: mov r9d, r10d
    r9 = t222;

    // 0x14242dec8: sub r9d, r12d
    r9 = t223;

    // 0x14242decb: sub r9d, eax
    r9 = t224;

    // 0x14242dece: mov ebx, r9d
    rbx = t224;

    // 0x14242ded1: shl r9, 0x1b
    r9 = t225;

    // 0x14242ded5: or rdx, r9
    rdx = t226;

    // 0x14242ded8: and ebx, edi
    rbx = t227;

    // 0x14242deda: and r10d, edi
    r10 = t228;

    // 0x14242dedd: mov rdi, r8
    rdi = v18510;

    // 0x14242dee0: shr rdi, 0x36
    rdi = t229;

    // 0x14242dee4: mov r9, r8
    r9 = v18510;

    // 0x14242dee7: shr r9, 0x35
    r9 = t230;

    // 0x14242deeb: and r9d, 0x267
    r9 = t231;

    // 0x14242def5: add r12d, eax
    r12 = t232;

    // 0x14242def8: sete r14b
    r14 = t233;

    // 0x14242defc: and r14d, eax
    r14 = t234;

    // 0x14242df04: seta al
    rax = t235;

    // 0x14242df07: or eax, r14d
    rax = t236;

    // 0x14242df0a: add eax, r9d
    rax = t237;

    // 0x14242df10: adc di, 0
    rdi = t238;

    // 0x14242df14: sub edi, eax
    rdi = t239;

    // 0x14242df20: and rsi, rdx
    rsi = t240;

    // 0x14242df23: add edi, 0x133
    rdi = t241;

    // 0x14242df29: shl rdi, 0x36
    rdi = t242;

    // 0x14242df2d: or rsi, rdi
    rsi = t243;

    // 0x14242df30: mov rax, qword ptr [rbp - 0x140]
    rax = v15678;

    // 0x14242df37: or rax, qword ptr [rbp - 0x160]
    rax = t244;

    // 0x14242df48: imul rdx, rsi
    rdx = t245;

    // 0x14242df4c: mov rdi, r13
    rdi = v18215;

    // 0x14242df4f: mov r9, qword ptr [rbp - 0x80]
    r9 = v16140;

    // 0x14242df53: or rdi, r9
    rdi = v18879;

    // 0x14242df56: mov bl, byte ptr [rbp - 5]
    rbx = t246;

    // 0x14242df5c: or rax, qword ptr [rbp - 0x158]
    rax = t247;

    // 0x14242df63: mov r12, qword ptr [rbp - 0x28]
    r12 = v14514;

    // 0x14242df67: mov rax, qword ptr [rbp - 0x18]
    rax = v18221;

    // 0x14242df79: setne al
    rax = t248;

    // 0x14242df7c: or al, bl
    rax = t249;

    // 0x14242df7e: and al, r15b
    rax = t250;

    // 0x14242df81: movzx eax, al
    rax = t251;

    // 0x14242df84: or rax, rdi
    rax = v18959;

    // 0x14242df91: imul rcx, rsi
    rcx = t252;

    // 0x14242df95: add rcx, r8
    rcx = t253;

    // 0x14242df98: imul rcx, rax
    rcx = t254;

    // 0x14242df9c: add rcx, rdx
    rcx = t255;

    // 0x14242dfb1: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v16322;

    // 0x14242dfbc: mov r14, qword ptr [rbp - 0x90]
    r14 = v16173;

    // 0x14242dfc3: mov rsi, r14
    rsi = v19013;

    // 0x14242dfd8: add rcx, rdx
    rcx = v19009;

    // 0x14242dff7: add rdi, rdx
    rdi = v19037;

    // 0x14242e004: add rdx, rdi
    rdx = v19055;

    // 0x14242e007: mov r10, qword ptr [rbp - 0x98]
    r10 = v16122;

    // 0x14242e012: add rcx, rdx
    rcx = v19067;

    // 0x14242e015: sub rdi, rdx
    rdi = v19047;

    // 0x14242e022: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v17380;

    // 0x14242e02d: add rsi, rdi
    rsi = v19089;

    // 0x14242e030: add rdx, rdi
    rdx = v19091;

    // 0x14242e037: mov r15, r9
    r15 = v18879;

    // 0x14242e03a: add rcx, rsi
    rcx = v19111;

    // 0x14242e03d: sub rdx, rsi
    rdx = v19103;

    // 0x14242e044: add rdx, rcx
    rdx = v19117;

    // 0x14242e04f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v16234;

    // 0x14242e05e: imul rax, qword ptr [rbp - 0x110]
    rax = t256;

    // 0x14242e070: add rcx, rax
    rcx = t257;

    // 0x14242e085: and rcx, r8
    rcx = t258;

    // 0x14242e088: add rcx, rcx
    rcx = t259;

    // 0x14242e095: lea rax, [r8 + rdx]
    rax = t260;

    // 0x14242e099: mov rsi, rax
    rsi = v19213;

    // 0x14242e09c: sub rax, rcx
    rax = t261;

    // 0x14242e0a9: and rsi, rcx
    rsi = t262;

    // 0x14242e0ac: mov r9, r8
    r9 = v18510;

    // 0x14242e0af: shr r9, 0x26
    r9 = t263;

    // 0x14242e0b3: shr r8, 0x25
    r8 = t264;

    // 0x14242e0b7: and r8d, 0x1a36207
    r8 = t265;

    // 0x14242e0c1: adc r9d, 0
    r9 = t266;

    // 0x14242e0c5: and rax, rcx
    rax = t267;

    // 0x14242e0cb: sbb r9d, r8d
    r9 = t268;

    // 0x14242e0ce: add r9d, 0x2d1b103
    r9 = t269;

    // 0x14242e0d5: shl r9, 0x26
    r9 = t270;

    // 0x14242e0d9: or r9, rax
    r9 = t271;

    // 0x14242e0dc: mov rax, qword ptr [rbp - 0xa0]
    rax = v15702;

    // 0x14242e0e3: sub rax, r9
    rax = t272;

    // 0x14242e0e6: imul rax, qword ptr [rbp - 0x138]
    rax = v19324;

    // 0x14242e0ee: add rax, r9
    rax = t273;

    // 0x14242e0f1: mov rcx, rax
    rcx = v19336;

    // 0x14242e0f4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v16350;

    // 0x14242e10c: mov r8, qword ptr [rbp - 0x130]
    r8 = v16337;

    // 0x14242e12e: mov eax, dword ptr [rbp - 0x6c]
    rax = t274;

    // 0x14242e131: and al, byte ptr [rbp - 6]
    rax = t275;

    // 0x14242e134: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14970;

    // 0x14242e138: and al, cl
    rax = t276;

    // 0x14242e13d: mov rdi, qword ptr [rbp - 0x168]
    rdi = v15979;

    // 0x14242e148: mov cl, byte ptr [rbp - 7]
    rcx = t277;

    // 0x14242e14b: and cl, byte ptr [rbp - 8]
    rcx = t278;

    // 0x14242e14e: and cl, byte ptr [rbp - 9]
    rcx = t279;

    // 0x14242e151: mov rsi, qword ptr [rbp - 0x88]
    rsi = v14951;

    // 0x14242e15b: movzx ecx, cl
    rcx = t280;

    // 0x14242e163: mov rsi, qword ptr [rbp - 0x78]
    rsi = v16731;

    // 0x14242e16b: mov bl, byte ptr [rbp - 3]
    rbx = t246;

    // 0x14242e16e: or bl, byte ptr [rbp - 2]
    rbx = t246;

    // 0x14242e17f: or rax, rdi
    rax = v19420;

    // 0x14242e182: or rcx, rax
    rcx = v19517;

    // 0x14242e185: mov rax, rcx
    rax = v19524;

    // 0x14242e18f: add rdx, r8
    rdx = v19538;

    // 0x14242e192: add rax, qword ptr [rbp - 0x148]
    rax = v16500;

    // 0x14242e1bd: sub rcx, r9
    rcx = t281;

    // 0x14242e1ca: add rax, rcx
    rax = t282;

    // 0x14242e1cd: imul rax, r14
    rax = v19607;

    // 0x14242e1d1: add rax, r9
    rax = t283;

    // 0x14242e1eb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v14858;

    // 0x14242e1f3: sub rsi, rax
    rsi = t284;

    // 0x14242e1f6: add rsi, rcx
    rsi = t285;

    // 0x14242e1f9: mov rdi, qword ptr [rbp - 0x170]
    rdi = v16363;

    // 0x14242e200: sub rdi, rax
    rdi = t286;

    // 0x14242e207: sub rsi, rdi
    rsi = v19652;

    // 0x14242e214: add rcx, rsi
    rcx = t287;

    // 0x14242e217: sub rdx, rax
    rdx = t288;

    // 0x14242e21a: add rax, rdi
    rax = v19619;

    // 0x14242e21d: sub rdx, rdi
    rdx = v19692;

    // 0x14242e224: add rax, rcx
    rax = v19700;

    // 0x14242e227: sub rdx, rcx
    rdx = v19708;

    // 0x14242e234: add rcx, rdx
    rcx = t289;

    // 0x14242e23b: add rcx, rax
    rcx = v19720;

    // 0x14242e250: add rax, qword ptr [rbp - 0x48]
    rax = t290;

    // 0x14242e25c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v18097;

    // 0x14242e260: sub rdx, rax
    rdx = v19783;

    // 0x14242e26d: add rcx, rdx
    rcx = t291;

    // 0x14242e270: add rax, qword ptr [rbp - 0xa8]
    rax = v16270;

    // 0x14242e288: add rdx, rcx
    rdx = v19813;

    // 0x14242e29d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17799;

    // 0x14242e2bd: add rcx, rdx
    rcx = v19858;

    // 0x14242e2c0: imul rcx, qword ptr [rbp - 0x60]
    rcx = v19860;

    // 0x14242e2da: sub rdx, rsi
    rdx = v19872;

    // 0x14242e2ee: sub rdx, rdi
    rdx = v19894;

    // 0x14242e302: sub rdx, r8
    rdx = v19916;

    // 0x14242e316: add rax, qword ptr [rbp - 0x20]
    rax = v16309;

    // 0x14242e31d: add rax, rsi
    rax = v19968;

    // 0x14242e320: add rax, rdi
    rax = v19976;

    // 0x14242e323: add rax, r8
    rax = v19984;

    // 0x14242e326: add rax, r9
    rax = v19992;

    // 0x14242e341: pop rbp
    rbp = v14783;

    // 0x14049c40e: mov rsp, r12
    rsp = v18904;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18377;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18500;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v18986;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13977;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19137;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14158;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v19156;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v19175;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v19344;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19750;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v20052;

    // 0x14027c203: movzx edx, dl
    rdx = t292;

    // 0x14027c210: imul rdx, r9
    rdx = t293;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t294;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t295;

    // 0x14038d0ae: pop rax
    rax = v20130;

    // 0x14038d0c9: pop rax
    rax = v20734;

    // 0x14038d18b: pop rbx
    rbx = v20102;

    // 0x14038d18c: pop rax
    rax = v20781;

    // 0x14119d361: mov rax, qword ptr [r12]
    rax = v21130;

    // 0x1407ef7da: mov rbp, rsp
    rbp = v21223;

    // 0x1407ef7dd: sub rsp, 0x198
    rsp = 0x7fff001fec98;

    // 0x1407ef7e4: mov r8, qword ptr [r12 + 0x48]
    r8 = v20062;

    // 0x1407ef7e9: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v20768;

    // 0x1407ef7f1: mov r10, qword ptr [r12 + 0x198]
    r10 = v21184;

    // 0x1407ef80b: mov r14, rdx
    r14 = v21268;

    // 0x1407ef82e: mov rcx, rsi
    rcx = v21247;

    // 0x1407ef831: mov r11, rsi
    r11 = v21247;

    // 0x1407ef84f: mov rbx, rcx
    rbx = v21360;

    // 0x1407ef863: mov rdx, r8
    rdx = v21245;

    // 0x1407ef86d: mov rcx, rdx
    rcx = v21392;

    // 0x1407ef874: mov rsi, rdx
    rsi = v21392;

    // 0x1407ef87b: shr rsi, cl
    rsi = v21407;

    // 0x1407ef881: mov r9, rsi
    r9 = v21421;

    // 0x1407ef88e: mov rdi, r8
    rdi = v21245;

    // 0x1407ef898: mov rcx, rdi
    rcx = v21441;

    // 0x1407ef89f: mov rdx, rdi
    rdx = v21441;

    // 0x1407ef8c8: mov rsi, r8
    rsi = v21245;

    // 0x1407ef8d2: mov rcx, rsi
    rcx = v21514;

    // 0x1407ef8d9: mov rdi, rsi
    rdi = v21514;

    // 0x1407ef90e: mov rsi, rbx
    rsi = v21368;

    // 0x1407ef927: mov rdi, r8
    rdi = v21245;

    // 0x1407ef931: mov rcx, rdi
    rcx = v21623;

    // 0x1407ef938: mov r8, rdi
    r8 = v21623;

    // 0x1407ef985: mov rax, rdx
    rax = v21713;

    // 0x1407ef9a6: add rax, qword ptr [r12 + 0xc0]
    rax = v20843;

    // 0x1407ef9b5: mov rax, qword ptr [r12 + 0xf0]
    rax = v20859;

    // 0x1407efa18: mov r14, r10
    r14 = v21898;

    // 0x1407efa22: mov rcx, r14
    rcx = v21911;

    // 0x1407efa29: mov rdx, r14
    rdx = v21911;

    // 0x1407efa3d: mov r13, r12
    r13 = v21126;

    // 0x1407efa40: mov r12, r10
    r12 = v21898;

    // 0x1407efa4a: mov rcx, r12
    rcx = v21953;

    // 0x1407efa51: mov r11, r12
    r11 = v21953;

    // 0x1407efa83: mov r14, r10
    r14 = v21898;

    // 0x1407efa8d: mov rcx, r14
    rcx = v22031;

    // 0x1407efa94: mov r15, r14
    r15 = v22031;

    // 0x1407efac9: mov rcx, r10
    rcx = v22103;

    // 0x1407efad0: mov r14, r10
    r14 = v22103;

    // 0x1407efb1b: imul r9, rax
    r9 = v21744;

    // 0x1407efb29: mov rax, qword ptr [r13]
    rax = v21163;

    // 0x1407efb34: mov rax, qword ptr [r13 + 0x30]
    rax = v20389;

    // 0x1407efb3c: mov rax, qword ptr [r13 + 0xe8]
    rax = v20237;

    // 0x1407efb4a: mov rax, qword ptr [r13 + 0x100]
    rax = v20088;

    // 0x1407efb55: mov rax, qword ptr [r13 + 0x108]
    rax = v20090;

    // 0x1407efb63: mov rax, qword ptr [r13 + 0x120]
    rax = v20094;

    // 0x1407efb71: mov rax, qword ptr [r13 + 0x128]
    rax = v20096;

    // 0x1407efb7f: mov rax, qword ptr [r13 + 0x170]
    rax = v20233;

    // 0x1407efb91: mov rcx, qword ptr [rsi + rax]
    rcx = v16140;

    // 0x1407efbb1: mov rdx, rax
    rdx = v22388;

    // 0x1407efc0a: mov r9, rcx
    r9 = v22558;

    // 0x1407efec2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v22293;

    // 0x1407efec6: mov edx, edi
    rdx = t296;

    // 0x1407efec8: and edx, r8d
    rdx = t297;

    // 0x1407efede: lea ebx, [rsi + rdi]
    rbx = t298;

    // 0x1407efee1: and ebx, r8d
    rbx = t299;

    // 0x1407efee4: lea ecx, [rdi + rsi]
    rcx = t300;

    // 0x1407efee7: add ecx, 0x13
    rcx = t301;

    // 0x1407efeea: and ecx, r8d
    rcx = t302;

    // 0x1407efeed: mov r9, rdi
    r9 = v23737;

    // 0x1407efef0: mov r14, rdi
    r14 = v23737;

    // 0x1407efef3: shr r9, 0x1b
    r9 = t303;

    // 0x1407efef7: mov eax, r9d
    rax = t304;

    // 0x1407efefa: mov r11, r9
    r11 = v23793;

    // 0x1407eff04: and eax, r8d
    rax = t305;

    // 0x1407eff0d: mov r9, rsi
    r9 = v23754;

    // 0x1407eff1f: lea edx, [r9 + r11]
    rdx = t306;

    // 0x1407eff23: and edx, r10d
    rdx = t307;

    // 0x1407eff2b: adc r8d, r11d
    r8 = t308;

    // 0x1407eff2e: mov ebx, r8d
    rbx = t308;

    // 0x1407eff31: shl r8, 0x1b
    r8 = t309;

    // 0x1407eff35: or rcx, r8
    rcx = t310;

    // 0x1407eff38: and ebx, r10d
    rbx = t311;

    // 0x1407eff3b: mov r8, r14
    r8 = v23791;

    // 0x1407eff3e: shr r8, 0x36
    r8 = t312;

    // 0x1407eff4f: adc si, r8w
    rsi = t313;

    // 0x1407eff57: seta bl
    rbx = t314;

    // 0x1407eff68: or eax, ebx
    rax = t315;

    // 0x1407eff6a: add eax, esi
    rax = t316;

    // 0x1407eff6c: shl rax, 0x36
    rax = t317;

    // 0x1407eff7a: and rcx, r11
    rcx = t318;

    // 0x1407eff7d: or rcx, rax
    rcx = t319;

    // 0x1407eff87: mov r15, r12
    r15 = v24037;

    // 0x1407eff8a: sub r15, rcx
    r15 = t320;

    // 0x1407eff91: sub rcx, rax
    rcx = t321;

    // 0x1407eff94: mov rdi, qword ptr [rbp - 0x20]
    rdi = v22218;

    // 0x1407eff98: imul r15, rdi
    r15 = v24041;

    // 0x1407eff9c: add r15, rcx
    r15 = t322;

    // 0x1407eff9f: mov r14, qword ptr [rbp - 0x10]
    r14 = v21268;

    // 0x1407effa3: imul r15, r14
    r15 = 0x0;

    // 0x1407effa7: mov r13, qword ptr [rbp - 0xd0]
    r13 = v21792;

    // 0x1407effb4: mov rax, qword ptr [rbp - 0x38]
    rax = v22360;

    // 0x1407effbf: mov rdx, rax
    rdx = v24090;

    // 0x1407effc2: mov r9, rax
    r9 = v24090;

    // 0x1407effe9: mov rsi, r9
    rsi = v24103;

    // 0x1407f0017: or rcx, r8
    rcx = v24242;

    // 0x1407f001a: mov rsi, r12
    rsi = v24037;

    // 0x1407f0027: imul rsi, rdi
    rsi = v24258;

    // 0x1407f002e: mov rdx, r13
    rdx = v24079;

    // 0x1407f0037: mov r11, r13
    r11 = v24079;

    // 0x1407f0041: mov rdi, qword ptr [rbp - 0x50]
    rdi = v22373;

    // 0x1407f0045: mov r10, qword ptr [rbp - 0x78]
    r10 = v23717;

    // 0x1407f004d: imul rsi, r14
    rsi = 0x0;

    // 0x1407f005a: mov r8d, eax
    r8 = 0x1;

    // 0x1407f0081: mov rax, r10
    rax = v24323;

    // 0x1407f0086: mov rcx, rax
    rcx = v24434;

    // 0x1407f0092: mov r13, rcx
    r13 = v24441;

    // 0x1407f0098: sub r10b, al
    r10 = 0x54c72f00;

    // 0x1407f009b: and dl, 7
    rdx = 0x54c72f02;

    // 0x1407f00a1: mov rbx, r9
    rbx = v24336;

    // 0x1407f00a4: shr cl, 3
    rcx = 0x2;

    // 0x1407f00a9: mov r11, rcx
    r11 = v24483;

    // 0x1407f00b5: mov r14d, eax
    r14 = 0x2;

    // 0x1407f00be: shr r9d, 3
    r9 = 0xa98e5e2;

    // 0x1407f00c4: mov r12, rbx
    r12 = v24481;

    // 0x1407f00c7: shr al, 2
    rax = 0x4;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403e8e07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141282e90: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141282ea1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ab2f45: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ab2f54: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x7d;
    *(uint8_t*)0x7fff001fec76 = 0xf8;
    *(uint8_t*)0x7fff001fec75 = 0xf8;
    *(uint8_t*)0x7fff001fec74 = 0x5b;
    *(uint8_t*)0x7fff001fec73 = 0x11;
    *(uint8_t*)0x7fff001fec72 = 0x26;
    *(uint8_t*)0x7fff001fec71 = 0xf1;
    *(uint64_t*)0x7fff001fec70 = v2792;

    // 0x142ab2f60: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t407;
    *(uint8_t*)0x7fff001fedc6 = t408;
    *(uint8_t*)0x7fff001fedc5 = t409;
    *(uint8_t*)0x7fff001fedc4 = t410;
    *(uint8_t*)0x7fff001fedc3 = t411;
    *(uint8_t*)0x7fff001fedc2 = t412;
    *(uint8_t*)0x7fff001fedc1 = t413;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x142ab2f69: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t414;
    *(uint8_t*)0x7fff001feda6 = t415;
    *(uint8_t*)0x7fff001feda5 = t416;
    *(uint8_t*)0x7fff001feda4 = t417;
    *(uint8_t*)0x7fff001feda3 = t418;
    *(uint8_t*)0x7fff001feda2 = t419;
    *(uint8_t*)0x7fff001feda1 = t420;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x142ab2f8f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3dc62020b9dd7bd;

    // 0x142ab2fa5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3dc62020b9dd7be;

    // 0x142ab2fc3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2883;

    // 0x142ab2fdc: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v2920;

    // 0x142ab2fea: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2875;

    // 0x142ab2ffc: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t421;
    *(uint8_t*)0x7fff001fecfe = t422;
    *(uint8_t*)0x7fff001fecfd = t423;
    *(uint8_t*)0x7fff001fecfc = t424;
    *(uint8_t*)0x7fff001fecfb = t425;
    *(uint8_t*)0x7fff001fecfa = t426;
    *(uint8_t*)0x7fff001fecf9 = t427;
    *(uint64_t*)0x7fff001fecf8 = v2966;

    // 0x142ab300b: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v2979;

    // 0x142ab301a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t428;
    *(uint8_t*)0x7fff001fedbe = t429;
    *(uint8_t*)0x7fff001fedbd = t430;
    *(uint8_t*)0x7fff001fedbc = t431;
    *(uint8_t*)0x7fff001fedbb = t432;
    *(uint8_t*)0x7fff001fedba = t433;
    *(uint8_t*)0x7fff001fedb9 = t434;
    *(uint64_t*)0x7fff001fedb8 = v2992;

    // 0x142ab3026: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3005;

    // 0x142ab3035: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t435;
    *(uint8_t*)0x7fff001fed06 = t436;
    *(uint8_t*)0x7fff001fed05 = t437;
    *(uint8_t*)0x7fff001fed04 = t438;
    *(uint8_t*)0x7fff001fed03 = t439;
    *(uint8_t*)0x7fff001fed02 = t440;
    *(uint8_t*)0x7fff001fed01 = t441;
    *(uint64_t*)0x7fff001fed00 = v3018;

    // 0x142ab3044: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = t442;
    *(uint8_t*)0x7fff001feba6 = t443;
    *(uint8_t*)0x7fff001feba5 = t444;
    *(uint8_t*)0x7fff001feba4 = t445;
    *(uint8_t*)0x7fff001feba3 = t446;
    *(uint8_t*)0x7fff001feba2 = t447;
    *(uint8_t*)0x7fff001feba1 = t448;
    *(uint64_t*)0x7fff001feba0 = v3031;

    // 0x142ab3053: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = t449;
    *(uint8_t*)0x7fff001feb8e = t450;
    *(uint8_t*)0x7fff001feb8d = t451;
    *(uint8_t*)0x7fff001feb8c = t452;
    *(uint8_t*)0x7fff001feb8b = t453;
    *(uint8_t*)0x7fff001feb8a = t454;
    *(uint8_t*)0x7fff001feb89 = t455;
    *(uint64_t*)0x7fff001feb88 = v3044;

    // 0x142ab3062: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t456;
    *(uint8_t*)0x7fff001fece6 = t457;
    *(uint8_t*)0x7fff001fece5 = t458;
    *(uint8_t*)0x7fff001fece4 = t459;
    *(uint8_t*)0x7fff001fece3 = t460;
    *(uint8_t*)0x7fff001fece2 = t461;
    *(uint8_t*)0x7fff001fece1 = t462;
    *(uint64_t*)0x7fff001fece0 = v3057;

    // 0x142ab3071: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = t463;
    *(uint8_t*)0x7fff001feb96 = t464;
    *(uint8_t*)0x7fff001feb95 = t465;
    *(uint8_t*)0x7fff001feb94 = t466;
    *(uint8_t*)0x7fff001feb93 = t467;
    *(uint8_t*)0x7fff001feb92 = t468;
    *(uint8_t*)0x7fff001feb91 = t469;
    *(uint64_t*)0x7fff001feb90 = v3070;

    // 0x142ab3093: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v3091;

    // 0x142ab312a: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3266;

    // 0x142ab313b: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v3141;

    // 0x142ab3167: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v3228;

    // 0x142ab3180: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v3375;

    // 0x142ab31ca: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xce045cac9e109ddf;

    // 0x142ab31d1: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v3479;

    // 0x142ab31e2: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3496;

    // 0x142ab31f3: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3520;

    // 0x142ab3208: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v3559;

    // 0x142ab3228: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xbae8fa5f07a502aa;

    // 0x142ab3232: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3598;

    // 0x142ab3242: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf22d6a81e4157c96;

    // 0x142ab3249: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3630;

    // 0x142ab325a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf22d6a81e4157c95;

    // 0x142ab3290: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3700;

    // 0x142ab3334: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3846;

    // 0x142ab336c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3902;

    // 0x142ab3394: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3946;

    // 0x142ab33cf: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4008;

    // 0x142ab33ed: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4038;

    // 0x142ab341b: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x142ab3422: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4109;

    // 0x142ab3436: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2831;

    // 0x142ab3454: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3688;

    // 0x142ab345e: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4193;

    // 0x142ab3472: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4212;

    // 0x142ab347f: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4216;

    // 0x142ab348d: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v4275;

    // 0x142ab34ad: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3756;

    // 0x142ab34d1: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint64_t*)0x7fff001fec80 = v2673;

    // 0x142ab3501: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3515: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3528: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3547: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4557;

    // 0x142ab3556: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3574: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4615;

    // 0x142ab3593: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4665;

    // 0x142ab35cd: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab35e6: mov qword ptr [r12 + rdx], r13
    *(uint64_t*)0x7fff001feb78 = v4761;

    // 0x142ab35ef: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab35ff: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab360d: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab362f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3636: test dword ptr [rbp - 0x118], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3664: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3671: cmp word ptr [rbp - 0x88], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab36b7: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0xb0;
    *(uint8_t*)0x7fff001febae = 0x9;
    *(uint8_t*)0x7fff001febad = 0xaa;
    *(uint8_t*)0x7fff001febac = 0x23;
    *(uint8_t*)0x7fff001febab = 0x40;
    *(uint8_t*)0x7fff001febaa = 0x60;
    *(uint8_t*)0x7fff001feba9 = 0x5b;
    *(uint64_t*)0x7fff001feba8 = v5110;

    // 0x142ab36eb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5162;

    // 0x142ab36fe: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v5212;

    // 0x142ab3710: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5234;

    // 0x142ab3768: cmp dx, si
    *(bytes<0>*)<sym> = 0xfadc;

    // 0x142ab377c: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab378b: cmp r11w, di
    *(bytes<0>*)<sym> = 0xfd02;

    // 0x142ab37a6: cmp cx, r11w
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x142ab37c8: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v5530;

    // 0x142ab37f5: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0xffd0;

    // 0x142ab3802: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x30;

    // 0x142ab3818: cmp r13w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3825: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3849: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x79f;

    // 0x142ab3856: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0xff9f;

    // 0x142ab3861: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x5f7;

    // 0x142ab389b: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x9;
    *(uint8_t*)0x7fff001febb6 = 0xb6;
    *(uint8_t*)0x7fff001febb5 = 0x60;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint8_t*)0x7fff001febb3 = 0x34;
    *(uint8_t*)0x7fff001febb2 = 0x31;
    *(uint8_t*)0x7fff001febb1 = 0xa3;
    *(uint64_t*)0x7fff001febb0 = v5893;

    // 0x142ab38c8: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x77;
    *(uint8_t*)0x7fff001febba = 0x80;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v5949;

    // 0x142ab38dd: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5971;

    // 0x142ab393f: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3956: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3963: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3985: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab39a9: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v6288;

    // 0x142ab39e2: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab39ef: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3a04: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3a17: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3a21: cmp r15w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3a30: test r13d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3a4d: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3a5b: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3aa8: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x25;
    *(uint8_t*)0x7fff001febc6 = 0xa;
    *(uint8_t*)0x7fff001febc5 = 0xfd;
    *(uint8_t*)0x7fff001febc4 = 0xc1;
    *(uint8_t*)0x7fff001febc3 = 0x95;
    *(uint8_t*)0x7fff001febc2 = 0xcd;
    *(uint8_t*)0x7fff001febc1 = 0xc6;
    *(uint64_t*)0x7fff001febc0 = v6685;

    // 0x142ab3ae8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6738;

    // 0x142ab3af9: mov qword ptr [rbp - 0x268], r11
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6788;

    // 0x142ab3b0e: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6810;

    // 0x142ab3b61: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142ab3b76: cmp bx, ax
    *(bytes<0>*)<sym> = 0xf819;

    // 0x142ab3b7f: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3ba7: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0xffffffe7;

    // 0x142ab3bc3: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0xfdbc;

    // 0x142ab3c11: cmp word ptr [rbp - 0x88], bx
    *(bytes<0>*)<sym> = 0xfce8;

    // 0x142ab3c20: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x318;

    // 0x142ab3c3c: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfffffb19;

    // 0x142ab3c44: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x319;

    // 0x142ab3c54: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3c64: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab3c8c: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x1df;

    // 0x142ab3c9a: cmp word ptr [rbp - 0x10], r15w
    *(bytes<0>*)<sym> = 0x1df;

    // 0x142ab3cd0: mov qword ptr [rbp - 0x258], r12
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x23;
    *(uint8_t*)0x7fff001febd9 = 0x42;
    *(uint64_t*)0x7fff001febd8 = v7535;

    // 0x142ab3d70: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x7f;
    *(uint8_t*)0x7fff001febd4 = 0xff;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x1f;
    *(uint8_t*)0x7fff001febd1 = 0xeb;
    *(uint64_t*)0x7fff001febd0 = v7700;

    // 0x142ab3e00: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0xec;
    *(uint8_t*)0x7fff001febee = 0x3f;
    *(uint8_t*)0x7fff001febed = 0xcf;
    *(uint8_t*)0x7fff001febec = 0x93;
    *(uint8_t*)0x7fff001febeb = 0x9e;
    *(uint8_t*)0x7fff001febea = 0x83;
    *(uint8_t*)0x7fff001febe9 = 0x85;
    *(uint64_t*)0x7fff001febe8 = v7856;

    // 0x142ab3f39: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0xb2;
    *(uint8_t*)0x7fff001fec02 = 0xc0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v8204;

    // 0x142ab3f44: mov qword ptr [rbp - 0x238], rbx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8222;

    // 0x142ab3f59: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v8245;

    // 0x142ab3f82: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v8288;

    // 0x142ab3fb8: mov qword ptr [rbp - 0x250], r10
    *(uint8_t*)0x7fff001febe7 = 0x5f;
    *(uint8_t*)0x7fff001febe6 = 0x70;
    *(uint8_t*)0x7fff001febe5 = 0x46;
    *(uint8_t*)0x7fff001febe4 = 0x7c;
    *(uint8_t*)0x7fff001febe3 = 0x81;
    *(uint8_t*)0x7fff001febe2 = 0x80;
    *(uint8_t*)0x7fff001febe1 = 0xff;
    *(uint64_t*)0x7fff001febe0 = v8359;

    // 0x142ab40df: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v8699;

    // 0x142ab4129: mov qword ptr [rbp - 0x240], r9
    *(uint8_t*)0x7fff001febf7 = 0x57;
    *(uint8_t*)0x7fff001febf6 = 0x22;
    *(uint8_t*)0x7fff001febf5 = 0x6b;
    *(uint8_t*)0x7fff001febf4 = 0x7b;
    *(uint8_t*)0x7fff001febf3 = 0xd6;
    *(uint8_t*)0x7fff001febf2 = 0x24;
    *(uint8_t*)0x7fff001febf1 = 0x6;
    *(uint64_t*)0x7fff001febf0 = v8785;

    // 0x142ab41f5: mov qword ptr [rbp - 0x210], r13
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v8727;

    // 0x142ab4264: cmp r14, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x142ab42e0: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v9299;

    // 0x142ab42f5: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v9320;

    // 0x142ab431b: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v9064;

    // 0x142ab4335: mov qword ptr [rbp - 0x228], r14
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v9167;

    // 0x142ab434d: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t471;
    *(uint8_t*)0x7fff001fec2e = t472;
    *(uint8_t*)0x7fff001fec2d = t473;
    *(uint8_t*)0x7fff001fec2c = t474;
    *(uint8_t*)0x7fff001fec2b = t475;
    *(uint8_t*)0x7fff001fec2a = t476;
    *(uint8_t*)0x7fff001fec29 = t477;
    *(uint64_t*)0x7fff001fec28 = v9431;

    // 0x142ab436f: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x54;
    *(uint8_t*)0x7fff001fec1e = 0xe;
    *(uint8_t*)0x7fff001fec1d = 0x8c;
    *(uint8_t*)0x7fff001fec1c = 0x47;
    *(uint8_t*)0x7fff001fec1b = 0x64;
    *(uint8_t*)0x7fff001fec1a = 0x62;
    *(uint8_t*)0x7fff001fec19 = 0x10;
    *(uint64_t*)0x7fff001fec18 = v9461;

    // 0x142ab438a: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v9496;

    // 0x142ab4398: mov ecx, r12d
    *(bytes<0>*)<sym> = t478;

    // 0x142ab439b: and ecx, 0xe35db4
    *(bytes<0>*)<sym> = t479;

    // 0x142ab43a1: add ecx, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x142ab43a8: lea r9d, [r12 + rdi]
    *(bytes<0>*)<sym> = t481;

    // 0x142ab43b1: and r9d, edx
    *(bytes<0>*)<sym> = t482;

    // 0x142ab43b4: neg ecx
    *(bytes<0>*)<sym> = t483;

    // 0x142ab43b6: add ecx, r12d
    *(bytes<0>*)<sym> = t484;

    // 0x142ab43b9: add ecx, 0x1e35db4
    *(bytes<0>*)<sym> = t485;

    // 0x142ab43bf: and ecx, edx
    *(bytes<0>*)<sym> = t486;

    // 0x142ab43cf: and esi, 0x16089a9
    *(bytes<0>*)<sym> = t487;

    // 0x142ab43d7: cmp r9d, edi
    *(bytes<0>*)<sym> = t488;

    // 0x142ab43df: cmp ecx, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x142ab43e6: add r8d, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x142ab43ef: lea r9d, [r8 + r11]
    *(bytes<0>*)<sym> = t491;

    // 0x142ab43f6: and r10d, edx
    *(bytes<0>*)<sym> = t492;

    // 0x142ab43f9: sub r9d, esi
    *(bytes<0>*)<sym> = t493;

    // 0x142ab43fc: sub r9d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x142ab43ff: and edx, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x142ab4414: and r12d, 0x117f
    *(bytes<0>*)<sym> = t496;

    // 0x142ab441e: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t497;

    // 0x142ab4429: and r14d, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x142ab442f: cmp r10d, r11d
    *(bytes<0>*)<sym> = t499;

    // 0x142ab4436: or r8d, r14d
    *(bytes<0>*)<sym> = t500;

    // 0x142ab443b: cmp edx, r10d
    *(bytes<0>*)<sym> = t501;

    // 0x142ab4451: mov dword ptr [rbp - 0x160], edx
    *(uint32_t*)0x7fff001fecd0 = 0x11bea555;

    // 0x142ab445a: add esi, edi
    *(bytes<0>*)<sym> = t502;

    // 0x142ab445c: neg esi
    *(bytes<0>*)<sym> = t503;

    // 0x142ab4460: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t504;

    // 0x142ab4469: and edx, edi
    *(bytes<0>*)<sym> = t505;

    // 0x142ab446b: or edx, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x142ab446d: add edx, r12d
    *(bytes<0>*)<sym> = t507;

    // 0x142ab4470: add r8d, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x142ab4473: sub r8d, edx
    *(bytes<0>*)<sym> = t509;

    // 0x142ab4483: add r8d, 0x28bf
    *(bytes<0>*)<sym> = t510;

    // 0x142ab44a8: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t511;
    *(uint8_t*)0x7fff001fec3e = t512;
    *(uint8_t*)0x7fff001fec3d = t513;
    *(uint8_t*)0x7fff001fec3c = t514;
    *(uint8_t*)0x7fff001fec3b = t515;
    *(uint8_t*)0x7fff001fec3a = t516;
    *(uint8_t*)0x7fff001fec39 = t517;
    *(uint64_t*)0x7fff001fec38 = v9953;

    // 0x142ab44db: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t518;
    *(uint8_t*)0x7fff001fec46 = t519;
    *(uint8_t*)0x7fff001fec45 = t520;
    *(uint8_t*)0x7fff001fec44 = t521;
    *(uint8_t*)0x7fff001fec43 = t522;
    *(uint8_t*)0x7fff001fec42 = t523;
    *(uint8_t*)0x7fff001fec41 = t524;
    *(uint64_t*)0x7fff001fec40 = v10007;

    // 0x142ab4526: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v10075;

    // 0x142ab4531: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v10094;

    // 0x142ab4548: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10115;

    // 0x142ab4584: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v10218;

    // 0x142ab4597: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v10263;

    // 0x142ab45c6: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v10356;

    // 0x142ab45e0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10415;

    // 0x142ab45f2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10466;

    // 0x142ab4646: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10597;

    // 0x142ab468e: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v10690;

    // 0x142ab46a0: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v10719;

    // 0x142ab46b2: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v10751;

    // 0x142ab46b9: and dword ptr [rbp - 0xf0], r10d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x142ab46c7: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v10783;

    // 0x142ab46d6: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v10815;

    // 0x142ab46ed: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v10861;

    // 0x142ab46fd: mov dword ptr [rbp - 0x1a4], r11d
    *(uint8_t*)0x7fff001fec8f = 0x7;
    *(uint8_t*)0x7fff001fec8e = 0x77;
    *(uint8_t*)0x7fff001fec8d = 0x37;
    *(uint8_t*)0x7fff001fec8c = 0xc6;
    *(uint32_t*)0x7fff001fec8c = 0x77737c6;

    // 0x142ab4707: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v10907;

    // 0x142ab4715: mov dword ptr [rbp - 0x1a8], r10d
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x142ab4724: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v10943;

    // 0x142ab473a: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v10974;

    // 0x142ab475b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11014;

    // 0x142ab4762: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4769: mov dword ptr [rbp - 0xd8], r8d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x142ab4776: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab479d: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v11092;

    // 0x142ab47a7: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v10965;

    // 0x142ab47b2: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x142ab47bf: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v11178;

    // 0x142ab47cf: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11200;

    // 0x142ab47db: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab47e8: cmp dword ptr [rbp - 0x40], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab47f8: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab47ff: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v11282;

    // 0x142ab4829: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v11322;

    // 0x142ab4836: mov qword ptr [rbp - 0x160], rbx
    *(uint64_t*)0x7fff001fecd0 = v11337;

    // 0x142ab4850: mov dword ptr [rbp - 0x1a0], ebx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x142ab485e: cmp dword ptr [rbp - 0xbc], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4867: mov dword ptr [rbp - 0x70], ebx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142ab4873: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab487a: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v11428;

    // 0x142ab48b7: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v11360;

    // 0x142ab48be: mov dword ptr [rbp - 0xbc], r9d
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x142ab48c8: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v11522;

    // 0x142ab48dd: mov dword ptr [rbp - 0x19c], ecx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x142ab48e8: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x142ab48f4: cmp dword ptr [rbp - 0xb4], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab48fe: mov dword ptr [rbp - 0x5c], eax
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x142ab4903: cmp dword ptr [rbp - 0x18], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4909: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11623;

    // 0x142ab491f: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v11443;

    // 0x142ab492d: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v10996;

    // 0x142ab4967: mov dword ptr [rbp - 0xb4], eax
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x142ab4976: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v11765;

    // 0x142ab4984: mov dword ptr [rbp - 0x194], edx
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x142ab498f: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x142ab499b: cmp edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0xfca73819;

    // 0x142ab49a1: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142ab49a9: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab49af: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v11856;

    // 0x142ab4a1e: mov dword ptr [rbp - 0x1c], ecx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x142ab4a29: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v12030;

    // 0x142ab4a37: mov dword ptr [rbp - 0x188], ebx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x142ab4a41: mov dword ptr [rbp - 0x198], ecx
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x142ab4a4d: cmp ebx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0xff7e7adc;

    // 0x142ab4a56: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x142ab4a5b: cmp ebx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4a61: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142ab4a75: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v12141;

    // 0x142ab4a96: mov qword ptr [rbp - 0x1c8], r14
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v11995;

    // 0x142ab4ac0: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142ab4ada: mov dword ptr [rbp - 0x184], r8d
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x142ab4ae5: mov dword ptr [rbp - 0x190], ecx
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x142ab4b65: mov dword ptr [rbp - 0x18c], esi
    *(uint32_t*)0x7fff001feca4 = 0x2b;

    // 0x142ab4b73: cmp edi, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0xfffef5b8;

    // 0x142ab4b7f: mov dword ptr [rbp - 0xd0], esi
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142ab4bd2: mov dword ptr [rbp - 8], ebx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x142ab4bf4: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x1a;

    // 0x142ab4bff: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0xb;

    // 0x142ab4c08: cmp edi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x39df503;

    // 0x142ab4c3c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xf8cd7ffa;

    // 0x142ab4c42: mov dword ptr [rbp - 0xc8], r8d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142ab4c52: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x1f;

    // 0x142ab4c5d: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x1f;

    // 0x142ab4c6a: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v12903;

    // 0x142ab4c83: cmp dword ptr [rbp - 0x58], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4cd5: cmp dword ptr [rbp - 0x1a0], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4ce5: cmp dword ptr [rbp - 0x160], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4d04: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142ab4d13: cmp dword ptr [rbp - 0x128], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4d29: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4d3b: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142ab4d40: cmp dword ptr [rbp - 0xbc], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4d4f: cmp dword ptr [rbp - 0xb8], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4d65: cmp dword ptr [rbp - 0x130], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4d77: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4d85: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x142ab4d8a: cmp dword ptr [rbp - 0x158], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4dab: cmp dword ptr [rbp - 0xb4], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4dbb: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142ab4dc7: cmp dword ptr [rbp - 0x1a8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4ded: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4dfe: cmp dword ptr [rbp - 0x198], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4e0b: cmp dword ptr [rbp - 0x1c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4e38: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xffffffe6;

    // 0x142ab4e40: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142ab4e45: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4e5d: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x6ba342cd;

    // 0x142ab4e65: cmp dword ptr [rbp - 0x20], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4e94: cmp edx, r10d
    *(bytes<0>*)<sym> = 0xffffffef;

    // 0x142ab4eaf: mov dword ptr [r13 + rcx], r15d
    *(uint32_t*)0x7fff001feb78 = 0x6ba342cd;

    // 0x142ab4eb8: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4ec0: cmp dword ptr [rbp - 8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4ed2: cmp dword ptr [rbp - 0x38], r10d
    *(bytes<0>*)<sym> = 0xffffffe0;

    // 0x142ab4ee3: add dword ptr [rbp - 0x98], r10d
    *(uint32_t*)0x7fff001fed98 = 0x20;

    // 0x142ab4f10: cmp r10d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab4f2d: mov qword ptr [r15 + r10], r12
    *(uint8_t*)0x7fff001feb7f = 0xec;
    *(uint8_t*)0x7fff001feb7e = 0x3f;
    *(uint8_t*)0x7fff001feb7d = 0xcf;
    *(uint8_t*)0x7fff001feb7c = 0x93;
    *(uint8_t*)0x7fff001feb7b = 0x9e;
    *(uint8_t*)0x7fff001feb7a = 0x83;
    *(uint8_t*)0x7fff001feb79 = 0x85;
    *(uint64_t*)0x7fff001feb78 = v13800;

    // 0x142ab4f5f: cmp eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x14;

    // 0x142ab4f70: mov qword ptr [r9], rcx
    *(uint64_t*)0x7fff001fee40 = v13930;

    // 0x142ab4f7a: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v13943;

    // 0x142ab4f85: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t532;
    *(uint8_t*)0x7fff001fee76 = t533;
    *(uint8_t*)0x7fff001fee75 = t534;
    *(uint8_t*)0x7fff001fee74 = t535;
    *(uint8_t*)0x7fff001fee73 = t536;
    *(uint8_t*)0x7fff001fee72 = t537;
    *(uint8_t*)0x7fff001fee71 = t538;
    *(uint64_t*)0x7fff001fee70 = v13956;

    // 0x142ab4f94: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t539;
    *(uint8_t*)0x7fff001fef2e = t540;
    *(uint8_t*)0x7fff001fef2d = t541;
    *(uint8_t*)0x7fff001fef2c = t542;
    *(uint8_t*)0x7fff001fef2b = t543;
    *(uint8_t*)0x7fff001fef2a = t544;
    *(uint8_t*)0x7fff001fef29 = t545;
    *(uint64_t*)0x7fff001fef28 = v13977;

    // 0x142ab5035: mov qword ptr [r9 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v14127;

    // 0x142ab5058: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t546;
    *(uint8_t*)0x7fff001fef46 = t547;
    *(uint8_t*)0x7fff001fef45 = t548;
    *(uint8_t*)0x7fff001fef44 = t549;
    *(uint8_t*)0x7fff001fef43 = t550;
    *(uint8_t*)0x7fff001fef42 = t551;
    *(uint8_t*)0x7fff001fef41 = t552;
    *(uint64_t*)0x7fff001fef40 = v14158;

    // 0x142ab50c2: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v14223;

    // 0x142ab511b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t553;
    *(uint8_t*)0x7fff001fedde = t554;
    *(uint8_t*)0x7fff001feddd = t555;
    *(uint8_t*)0x7fff001feddc = t556;
    *(uint8_t*)0x7fff001feddb = t557;
    *(uint8_t*)0x7fff001fedda = t558;
    *(uint8_t*)0x7fff001fedd9 = t559;
    *(uint64_t*)0x7fff001fedd8 = v14313;

    // 0x142ab51d0: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t560;
    *(uint8_t*)0x7fff001fef66 = t561;
    *(uint8_t*)0x7fff001fef65 = t562;
    *(uint8_t*)0x7fff001fef64 = t563;
    *(uint8_t*)0x7fff001fef63 = t564;
    *(uint8_t*)0x7fff001fef62 = t565;
    *(uint8_t*)0x7fff001fef61 = t566;
    *(uint64_t*)0x7fff001fef60 = v14506;

    // 0x142ab51f2: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t567;
    *(uint8_t*)0x7fff001fefb6 = t568;
    *(uint8_t*)0x7fff001fefb5 = t569;
    *(uint8_t*)0x7fff001fefb4 = t570;
    *(uint8_t*)0x7fff001fefb3 = t571;
    *(uint8_t*)0x7fff001fefb2 = t572;
    *(uint8_t*)0x7fff001fefb1 = t573;
    *(uint64_t*)0x7fff001fefb0 = v14573;

    // 0x142ab5229: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14632;

    // 0x14242d213: push rbp
    *(uint8_t*)0x7fff001fee37 = t574;
    *(uint8_t*)0x7fff001fee36 = t575;
    *(uint8_t*)0x7fff001fee35 = t576;
    *(uint8_t*)0x7fff001fee34 = t577;
    *(uint8_t*)0x7fff001fee33 = t578;
    *(uint8_t*)0x7fff001fee32 = t579;
    *(uint8_t*)0x7fff001fee31 = t580;
    *(uint64_t*)0x7fff001fee30 = v14783;

    // 0x14242d242: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2767b7191d0fbb3;

    // 0x14242d255: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2767b7191d0fbb4;

    // 0x14242d267: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v14858;

    // 0x14242d275: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v14873;

    // 0x14242d2a2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf5719cb177334f16;

    // 0x14242d2b8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd003e97d3aeea35c;

    // 0x14242d2be: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v14970;

    // 0x14242d326: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14985;

    // 0x14242d37f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15202;

    // 0x14242d383: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v14914;

    // 0x14242d387: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v15032;

    // 0x14242d43f: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v15435;

    // 0x14242d449: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v14951;

    // 0x14242d466: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t581;
    *(uint8_t*)0x7fff001fecd6 = t582;
    *(uint8_t*)0x7fff001fecd5 = t583;
    *(uint8_t*)0x7fff001fecd4 = t584;
    *(uint8_t*)0x7fff001fecd3 = t585;
    *(uint8_t*)0x7fff001fecd2 = t586;
    *(uint8_t*)0x7fff001fecd1 = t587;
    *(uint64_t*)0x7fff001fecd0 = v15488;

    // 0x14242d482: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t588;
    *(uint8_t*)0x7fff001fed36 = t589;
    *(uint8_t*)0x7fff001fed35 = t590;
    *(uint8_t*)0x7fff001fed34 = t591;
    *(uint8_t*)0x7fff001fed33 = t592;
    *(uint8_t*)0x7fff001fed32 = t593;
    *(uint8_t*)0x7fff001fed31 = t594;
    *(uint64_t*)0x7fff001fed30 = v15386;

    // 0x14242d4ab: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t595;
    *(uint8_t*)0x7fff001fedf6 = t596;
    *(uint8_t*)0x7fff001fedf5 = t597;
    *(uint8_t*)0x7fff001fedf4 = t598;
    *(uint8_t*)0x7fff001fedf3 = t599;
    *(uint8_t*)0x7fff001fedf2 = t600;
    *(uint8_t*)0x7fff001fedf1 = t601;
    *(uint64_t*)0x7fff001fedf0 = v15380;

    // 0x14242d4bc: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t602;
    *(uint8_t*)0x7fff001fecde = t603;
    *(uint8_t*)0x7fff001fecdd = t604;
    *(uint8_t*)0x7fff001fecdc = t605;
    *(uint8_t*)0x7fff001fecdb = t606;
    *(uint8_t*)0x7fff001fecda = t607;
    *(uint8_t*)0x7fff001fecd9 = t608;
    *(uint64_t*)0x7fff001fecd8 = v15594;

    // 0x14242d4c6: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = t609;
    *(uint8_t*)0x7fff001fee27 = t609;

    // 0x14242d505: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t610;
    *(uint8_t*)0x7fff001fecf6 = t611;
    *(uint8_t*)0x7fff001fecf5 = t612;
    *(uint8_t*)0x7fff001fecf4 = t613;
    *(uint8_t*)0x7fff001fecf3 = t614;
    *(uint8_t*)0x7fff001fecf2 = t615;
    *(uint8_t*)0x7fff001fecf1 = t616;
    *(uint64_t*)0x7fff001fecf0 = v15678;

    // 0x14242d510: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = t617;
    *(uint8_t*)0x7fff001fee29 = t617;

    // 0x14242d57d: movzx eax, bl
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x14242d586: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v15826;

    // 0x14242d5a7: cmp r8, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x14242d5ae: mov byte ptr [rbp - 6], dil
    *(uint8_t*)0x7fff001fee2a = t621;
    *(uint8_t*)0x7fff001fee2a = t621;

    // 0x14242d5bf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t622;
    *(uint8_t*)0x7fff001fed96 = t623;
    *(uint8_t*)0x7fff001fed95 = t624;
    *(uint8_t*)0x7fff001fed94 = t625;
    *(uint8_t*)0x7fff001fed93 = t626;
    *(uint8_t*)0x7fff001fed92 = t627;
    *(uint8_t*)0x7fff001fed91 = t628;
    *(uint64_t*)0x7fff001fed90 = v15702;

    // 0x14242d5e8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t629;
    *(uint8_t*)0x7fff001fed5e = t630;
    *(uint8_t*)0x7fff001fed5d = t631;
    *(uint8_t*)0x7fff001fed5c = t632;
    *(uint8_t*)0x7fff001fed5b = t633;
    *(uint8_t*)0x7fff001fed5a = t634;
    *(uint8_t*)0x7fff001fed59 = t635;
    *(uint64_t*)0x7fff001fed58 = v15864;

    // 0x14242d5fc: cmp r10, rcx
    *(bytes<0>*)<sym> = t636;

    // 0x14242d606: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v15979;

    // 0x14242d64c: cmp r10, r8
    *(bytes<0>*)<sym> = t637;

    // 0x14242d657: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc4 = t638;
    *(uint32_t*)0x7fff001fedc4 = t639;

    // 0x14242d663: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v16089;

    // 0x14242d66e: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v16109;

    // 0x14242d678: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v16122;

    // 0x14242d683: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16140;

    // 0x14242d68a: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v16153;

    // 0x14242d699: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v16173;

    // 0x14242d6a9: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v16200;

    // 0x14242d6d4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t640;
    *(uint8_t*)0x7fff001fed1e = t641;
    *(uint8_t*)0x7fff001fed1d = t642;
    *(uint8_t*)0x7fff001fed1c = t643;
    *(uint8_t*)0x7fff001fed1b = t644;
    *(uint8_t*)0x7fff001fed1a = t645;
    *(uint8_t*)0x7fff001fed19 = t646;
    *(uint64_t*)0x7fff001fed18 = v16234;

    // 0x14242d6ed: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t647;
    *(uint8_t*)0x7fff001fed26 = t648;
    *(uint8_t*)0x7fff001fed25 = t649;
    *(uint8_t*)0x7fff001fed24 = t650;
    *(uint8_t*)0x7fff001fed23 = t651;
    *(uint8_t*)0x7fff001fed22 = t652;
    *(uint8_t*)0x7fff001fed21 = t653;
    *(uint64_t*)0x7fff001fed20 = v16251;

    // 0x14242d6f8: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v16270;

    // 0x14242d704: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t654;
    *(uint8_t*)0x7fff001fed4e = t655;
    *(uint8_t*)0x7fff001fed4d = t656;
    *(uint8_t*)0x7fff001fed4c = t657;
    *(uint8_t*)0x7fff001fed4b = t658;
    *(uint8_t*)0x7fff001fed4a = t659;
    *(uint8_t*)0x7fff001fed49 = t660;
    *(uint64_t*)0x7fff001fed48 = v16283;

    // 0x14242d710: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t661;
    *(uint8_t*)0x7fff001fedfe = t662;
    *(uint8_t*)0x7fff001fedfd = t663;
    *(uint8_t*)0x7fff001fedfc = t664;
    *(uint8_t*)0x7fff001fedfb = t665;
    *(uint8_t*)0x7fff001fedfa = t666;
    *(uint8_t*)0x7fff001fedf9 = t667;
    *(uint64_t*)0x7fff001fedf8 = v16296;

    // 0x14242d71c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16309;

    // 0x14242d730: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t668;
    *(uint8_t*)0x7fff001fed46 = t669;
    *(uint8_t*)0x7fff001fed45 = t670;
    *(uint8_t*)0x7fff001fed44 = t671;
    *(uint8_t*)0x7fff001fed43 = t672;
    *(uint8_t*)0x7fff001fed42 = t673;
    *(uint8_t*)0x7fff001fed41 = t674;
    *(uint64_t*)0x7fff001fed40 = v16324;

    // 0x14242d73f: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v16337;

    // 0x14242d74e: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v16350;

    // 0x14242d75d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t675;
    *(uint8_t*)0x7fff001fecc6 = t676;
    *(uint8_t*)0x7fff001fecc5 = t677;
    *(uint8_t*)0x7fff001fecc4 = t678;
    *(uint8_t*)0x7fff001fecc3 = t679;
    *(uint8_t*)0x7fff001fecc2 = t680;
    *(uint8_t*)0x7fff001fecc1 = t681;
    *(uint64_t*)0x7fff001fecc0 = v16363;

    // 0x14242d772: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16378;

    // 0x14242d7a7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf5719cb177334f15;

    // 0x14242d7d9: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v16473;

    // 0x14242d7ef: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16500;

    // 0x14242d7fa: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v16519;

    // 0x14242d819: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x14242d861: mov dword ptr [rdi + rdx], esi
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint32_t*)0x7fff001ff090 = 0x0;

    // 0x14242d8a7: mov word ptr [rsi + rdx], cx
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint16_t*)0x7fff001ff094 = 0x0;

    // 0x14242d92a: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v16846;

    // 0x14242d93b: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v16731;

    // 0x14242d95f: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v16322;

    // 0x14242d9ec: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v14514;

    // 0x14242d9f3: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242d9fc: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da41: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da4a: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da5b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da67: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da97: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v17380;

    // 0x14242dbf5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x87b97deef9b65b7;

    // 0x14242dc05: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v17799;

    // 0x14242dcb7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t682;
    *(uint8_t*)0x7fff001fedee = t683;
    *(uint8_t*)0x7fff001feded = t684;
    *(uint8_t*)0x7fff001fedec = t685;
    *(uint8_t*)0x7fff001fedeb = t686;
    *(uint8_t*)0x7fff001fedea = t687;
    *(uint8_t*)0x7fff001fede9 = t688;
    *(uint64_t*)0x7fff001fede8 = v18000;

    // 0x14242dd08: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t689;
    *(uint8_t*)0x7fff001fedf6 = t690;
    *(uint8_t*)0x7fff001fedf5 = t691;
    *(uint8_t*)0x7fff001fedf4 = t692;
    *(uint8_t*)0x7fff001fedf3 = t693;
    *(uint8_t*)0x7fff001fedf2 = t694;
    *(uint8_t*)0x7fff001fedf1 = t695;
    *(uint64_t*)0x7fff001fedf0 = v18097;

    // 0x14242dd71: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1b = 0xd3;
    *(uint8_t*)0x7fff001fee1a = 0x5a;
    *(uint8_t*)0x7fff001fee19 = 0x41;
    *(uint64_t*)0x7fff001fee18 = v18221;

    // 0x14242de60: mov ebx, r8d
    *(bytes<0>*)<sym> = t696;

    // 0x14242de63: and ebx, edi
    *(bytes<0>*)<sym> = t697;

    // 0x14242de65: mov eax, r8d
    *(bytes<0>*)<sym> = t696;

    // 0x14242de68: and eax, 0x3995a2e
    *(bytes<0>*)<sym> = t698;

    // 0x14242de6d: add eax, eax
    *(bytes<0>*)<sym> = t699;

    // 0x14242de6f: lea r9d, [r10 + 0x7995a2e]
    *(bytes<0>*)<sym> = t700;

    // 0x14242de76: and r9d, edi
    *(bytes<0>*)<sym> = t701;

    // 0x14242de79: neg eax
    *(bytes<0>*)<sym> = t702;

    // 0x14242de7b: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t703;

    // 0x14242de7f: add edx, 0x7995a2e
    *(bytes<0>*)<sym> = t704;

    // 0x14242de85: and edx, edi
    *(bytes<0>*)<sym> = t705;

    // 0x14242de8b: mov esi, r10d
    *(bytes<0>*)<sym> = t706;

    // 0x14242de8e: and esi, edi
    *(bytes<0>*)<sym> = t707;

    // 0x14242de97: and r12d, 0xbc7d1b
    *(bytes<0>*)<sym> = t708;

    // 0x14242dea0: cmp edx, r9d
    *(bytes<0>*)<sym> = t709;

    // 0x14242dea6: cmp r9d, ebx
    *(bytes<0>*)<sym> = t710;

    // 0x14242dea9: adc r10d, 0x45e3e8d
    *(bytes<0>*)<sym> = t711;

    // 0x14242dec1: mov qword ptr [r9 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v17448;

    // 0x14242dec8: sub r9d, r12d
    *(bytes<0>*)<sym> = t712;

    // 0x14242decb: sub r9d, eax
    *(bytes<0>*)<sym> = t713;

    // 0x14242ded8: and ebx, edi
    *(bytes<0>*)<sym> = t714;

    // 0x14242deda: and r10d, edi
    *(bytes<0>*)<sym> = t715;

    // 0x14242deeb: and r9d, 0x267
    *(bytes<0>*)<sym> = t716;

    // 0x14242def5: add r12d, eax
    *(bytes<0>*)<sym> = t717;

    // 0x14242defc: and r14d, eax
    *(bytes<0>*)<sym> = t718;

    // 0x14242df01: cmp ebx, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x14242df07: or eax, r14d
    *(bytes<0>*)<sym> = t720;

    // 0x14242df0a: add eax, r9d
    *(bytes<0>*)<sym> = t721;

    // 0x14242df0d: cmp r10d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x14242df14: sub edi, eax
    *(bytes<0>*)<sym> = t723;

    // 0x14242df23: add edi, 0x133
    *(bytes<0>*)<sym> = t724;

    // 0x14242df6b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v18906;

    // 0x14242df6f: mov qword ptr [r12 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v18377;

    // 0x14242df74: mov qword ptr [r12 + 0x30], r11
    *(uint64_t*)0x7fff001fee70 = v18500;

    // 0x14242df81: movzx eax, al
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x14242df9f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t727;
    *(uint8_t*)0x7fff001feece = t728;
    *(uint8_t*)0x7fff001feecd = t729;
    *(uint8_t*)0x7fff001feecc = t730;
    *(uint8_t*)0x7fff001feecb = t731;
    *(uint8_t*)0x7fff001feeca = t732;
    *(uint8_t*)0x7fff001feec9 = t733;
    *(uint64_t*)0x7fff001feec8 = v18986;

    // 0x14242e047: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v19137;

    // 0x14242e056: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t734;
    *(uint8_t*)0x7fff001fef66 = t735;
    *(uint8_t*)0x7fff001fef65 = t736;
    *(uint8_t*)0x7fff001fef64 = t737;
    *(uint8_t*)0x7fff001fef63 = t738;
    *(uint8_t*)0x7fff001fef62 = t739;
    *(uint8_t*)0x7fff001fef61 = t740;
    *(uint64_t*)0x7fff001fef60 = v19156;

    // 0x14242e073: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t741;
    *(uint8_t*)0x7fff001fef96 = t742;
    *(uint8_t*)0x7fff001fef95 = t743;
    *(uint8_t*)0x7fff001fef94 = t744;
    *(uint8_t*)0x7fff001fef93 = t745;
    *(uint8_t*)0x7fff001fef92 = t746;
    *(uint8_t*)0x7fff001fef91 = t747;
    *(uint64_t*)0x7fff001fef90 = v19175;

    // 0x14242e0b7: and r8d, 0x1a36207
    *(bytes<0>*)<sym> = t748;

    // 0x14242e0be: cmp rsi, rdx
    *(bytes<0>*)<sym> = t749;

    // 0x14242e0c1: adc r9d, 0
    *(bytes<0>*)<sym> = t750;

    // 0x14242e0c8: cmp rsi, rax
    *(bytes<0>*)<sym> = t751;

    // 0x14242e0cb: sbb r9d, r8d
    *(bytes<0>*)<sym> = t752;

    // 0x14242e0ce: add r9d, 0x2d1b103
    *(bytes<0>*)<sym> = t753;

    // 0x14242e126: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t754;
    *(uint8_t*)0x7fff001fef9e = t755;
    *(uint8_t*)0x7fff001fef9d = t756;
    *(uint8_t*)0x7fff001fef9c = t757;
    *(uint8_t*)0x7fff001fef9b = t758;
    *(uint8_t*)0x7fff001fef9a = t759;
    *(uint8_t*)0x7fff001fef99 = t760;
    *(uint64_t*)0x7fff001fef98 = v19344;

    // 0x14242e12e: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t639;

    // 0x14242e15b: movzx ecx, cl
    *(bytes<0>*)<sym> = t761;
    *(bytes<0>*)<sym> = t762;

    // 0x14242e1a0: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v19558;

    // 0x14242e1a8: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v19550;

    // 0x14242e23e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t763;
    *(uint8_t*)0x7fff001fefb6 = t764;
    *(uint8_t*)0x7fff001fefb5 = t765;
    *(uint8_t*)0x7fff001fefb4 = t766;
    *(uint8_t*)0x7fff001fefb3 = t767;
    *(uint8_t*)0x7fff001fefb2 = t768;
    *(uint8_t*)0x7fff001fefb1 = t769;
    *(uint64_t*)0x7fff001fefb0 = v19750;

    // 0x14242e28b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v19825;

    // 0x14049c41e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14049c422;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t770;
    *(bytes<0>*)<sym> = t771;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t772;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t773;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x4a;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xfffffffffffffd6a;

    // 0x14027c238: movups xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff297 = t774;
    *(uint8_t*)0x7fff001ff296 = t775;
    *(uint8_t*)0x7fff001ff295 = t776;
    *(uint8_t*)0x7fff001ff294 = t777;
    *(uint8_t*)0x7fff001ff293 = t778;
    *(uint8_t*)0x7fff001ff292 = t779;
    *(uint8_t*)0x7fff001ff291 = t780;
    *(uint8_t*)0x7fff001ff28f = t774;
    *(uint8_t*)0x7fff001ff28e = t775;
    *(uint8_t*)0x7fff001ff28d = t776;
    *(uint8_t*)0x7fff001ff28c = t777;
    *(uint8_t*)0x7fff001ff28b = t778;
    *(uint8_t*)0x7fff001ff28a = t779;
    *(uint8_t*)0x7fff001ff289 = t780;
    *(uint128_t*)0x7fff001ff288 = v20145;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x42;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff29f = t774;
    *(uint8_t*)0x7fff001ff29e = t775;
    *(uint8_t*)0x7fff001ff29d = t776;
    *(uint8_t*)0x7fff001ff29c = t777;
    *(uint8_t*)0x7fff001ff29b = t778;
    *(uint8_t*)0x7fff001ff29a = t779;
    *(uint8_t*)0x7fff001ff299 = t780;
    *(uint8_t*)0x7fff001ff298 = t781;
    *(uint8_t*)0x7fff001ff297 = t774;
    *(uint8_t*)0x7fff001ff296 = t775;
    *(uint8_t*)0x7fff001ff295 = t776;
    *(uint8_t*)0x7fff001ff294 = t777;
    *(uint8_t*)0x7fff001ff293 = t778;
    *(uint8_t*)0x7fff001ff292 = t779;
    *(uint8_t*)0x7fff001ff291 = t780;
    *(uint128_t*)0x7fff001ff290 = v20145;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff2af = t774;
    *(uint8_t*)0x7fff001ff2ae = t775;
    *(uint8_t*)0x7fff001ff2ad = t776;
    *(uint8_t*)0x7fff001ff2ac = t777;
    *(uint8_t*)0x7fff001ff2ab = t778;
    *(uint8_t*)0x7fff001ff2aa = t779;
    *(uint8_t*)0x7fff001ff2a9 = t780;
    *(uint8_t*)0x7fff001ff2a8 = t781;
    *(uint8_t*)0x7fff001ff2a7 = t774;
    *(uint8_t*)0x7fff001ff2a6 = t775;
    *(uint8_t*)0x7fff001ff2a5 = t776;
    *(uint8_t*)0x7fff001ff2a4 = t777;
    *(uint8_t*)0x7fff001ff2a3 = t778;
    *(uint8_t*)0x7fff001ff2a2 = t779;
    *(uint8_t*)0x7fff001ff2a1 = t780;
    *(uint128_t*)0x7fff001ff2a0 = v20145;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ff2bf = t774;
    *(uint8_t*)0x7fff001ff2be = t775;
    *(uint8_t*)0x7fff001ff2bd = t776;
    *(uint8_t*)0x7fff001ff2bc = t777;
    *(uint8_t*)0x7fff001ff2bb = t778;
    *(uint8_t*)0x7fff001ff2ba = t779;
    *(uint8_t*)0x7fff001ff2b9 = t780;
    *(uint8_t*)0x7fff001ff2b8 = t781;
    *(uint8_t*)0x7fff001ff2b7 = t774;
    *(uint8_t*)0x7fff001ff2b6 = t775;
    *(uint8_t*)0x7fff001ff2b5 = t776;
    *(uint8_t*)0x7fff001ff2b4 = t777;
    *(uint8_t*)0x7fff001ff2b3 = t778;
    *(uint8_t*)0x7fff001ff2b2 = t779;
    *(uint8_t*)0x7fff001ff2b1 = t780;
    *(uint128_t*)0x7fff001ff2b0 = v20145;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ff2cf = t774;
    *(uint8_t*)0x7fff001ff2ce = t775;
    *(uint8_t*)0x7fff001ff2cd = t776;
    *(uint8_t*)0x7fff001ff2cc = t777;
    *(uint8_t*)0x7fff001ff2cb = t778;
    *(uint8_t*)0x7fff001ff2ca = t779;
    *(uint8_t*)0x7fff001ff2c9 = t780;
    *(uint8_t*)0x7fff001ff2c8 = t781;
    *(uint8_t*)0x7fff001ff2c7 = t774;
    *(uint8_t*)0x7fff001ff2c6 = t775;
    *(uint8_t*)0x7fff001ff2c5 = t776;
    *(uint8_t*)0x7fff001ff2c4 = t777;
    *(uint8_t*)0x7fff001ff2c3 = t778;
    *(uint8_t*)0x7fff001ff2c2 = t779;
    *(uint8_t*)0x7fff001ff2c1 = t780;
    *(uint128_t*)0x7fff001ff2c0 = v20145;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff2df = t774;
    *(uint8_t*)0x7fff001ff2de = t775;
    *(uint8_t*)0x7fff001ff2dd = t776;
    *(uint8_t*)0x7fff001ff2dc = t777;
    *(uint8_t*)0x7fff001ff2db = t778;
    *(uint8_t*)0x7fff001ff2da = t779;
    *(uint8_t*)0x7fff001ff2d9 = t780;
    *(uint8_t*)0x7fff001ff2d8 = t781;
    *(uint8_t*)0x7fff001ff2d7 = t774;
    *(uint8_t*)0x7fff001ff2d6 = t775;
    *(uint8_t*)0x7fff001ff2d5 = t776;
    *(uint8_t*)0x7fff001ff2d4 = t777;
    *(uint8_t*)0x7fff001ff2d3 = t778;
    *(uint8_t*)0x7fff001ff2d2 = t779;
    *(uint8_t*)0x7fff001ff2d1 = t780;
    *(uint128_t*)0x7fff001ff2d0 = v20145;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff2ef = t774;
    *(uint8_t*)0x7fff001ff2ee = t775;
    *(uint8_t*)0x7fff001ff2ed = t776;
    *(uint8_t*)0x7fff001ff2ec = t777;
    *(uint8_t*)0x7fff001ff2eb = t778;
    *(uint8_t*)0x7fff001ff2ea = t779;
    *(uint8_t*)0x7fff001ff2e9 = t780;
    *(uint8_t*)0x7fff001ff2e8 = t781;
    *(uint8_t*)0x7fff001ff2e7 = t774;
    *(uint8_t*)0x7fff001ff2e6 = t775;
    *(uint8_t*)0x7fff001ff2e5 = t776;
    *(uint8_t*)0x7fff001ff2e4 = t777;
    *(uint8_t*)0x7fff001ff2e3 = t778;
    *(uint8_t*)0x7fff001ff2e2 = t779;
    *(uint8_t*)0x7fff001ff2e1 = t780;
    *(uint128_t*)0x7fff001ff2e0 = v20145;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ff2ff = t774;
    *(uint8_t*)0x7fff001ff2fe = t775;
    *(uint8_t*)0x7fff001ff2fd = t776;
    *(uint8_t*)0x7fff001ff2fc = t777;
    *(uint8_t*)0x7fff001ff2fb = t778;
    *(uint8_t*)0x7fff001ff2fa = t779;
    *(uint8_t*)0x7fff001ff2f9 = t780;
    *(uint8_t*)0x7fff001ff2f8 = t781;
    *(uint8_t*)0x7fff001ff2f7 = t774;
    *(uint8_t*)0x7fff001ff2f6 = t775;
    *(uint8_t*)0x7fff001ff2f5 = t776;
    *(uint8_t*)0x7fff001ff2f4 = t777;
    *(uint8_t*)0x7fff001ff2f3 = t778;
    *(uint8_t*)0x7fff001ff2f2 = t779;
    *(uint8_t*)0x7fff001ff2f1 = t780;
    *(uint128_t*)0x7fff001ff2f0 = v20145;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ff30f = t774;
    *(uint8_t*)0x7fff001ff30e = t775;
    *(uint8_t*)0x7fff001ff30d = t776;
    *(uint8_t*)0x7fff001ff30c = t777;
    *(uint8_t*)0x7fff001ff30b = t778;
    *(uint8_t*)0x7fff001ff30a = t779;
    *(uint8_t*)0x7fff001ff309 = t780;
    *(uint8_t*)0x7fff001ff308 = t781;
    *(uint8_t*)0x7fff001ff307 = t774;
    *(uint8_t*)0x7fff001ff306 = t775;
    *(uint8_t*)0x7fff001ff305 = t776;
    *(uint8_t*)0x7fff001ff304 = t777;
    *(uint8_t*)0x7fff001ff303 = t778;
    *(uint8_t*)0x7fff001ff301 = t780;
    *(uint128_t*)0x7fff001ff300 = v20145;

    // 0x14027c279: movaps xmmword ptr [r9], xmm0
    *(uint8_t*)0x7fff001ff2ef = t774;
    *(uint8_t*)0x7fff001ff2ee = t775;
    *(uint8_t*)0x7fff001ff2ed = t776;
    *(uint8_t*)0x7fff001ff2ec = t777;
    *(uint8_t*)0x7fff001ff2eb = t778;
    *(uint8_t*)0x7fff001ff2ea = t779;
    *(uint8_t*)0x7fff001ff2e9 = t780;
    *(uint8_t*)0x7fff001ff2e8 = t781;
    *(uint8_t*)0x7fff001ff2e7 = t774;
    *(uint8_t*)0x7fff001ff2e6 = t775;
    *(uint8_t*)0x7fff001ff2e5 = t776;
    *(uint8_t*)0x7fff001ff2e4 = t777;
    *(uint8_t*)0x7fff001ff2e3 = t778;
    *(uint8_t*)0x7fff001ff2e2 = t779;
    *(uint8_t*)0x7fff001ff2e1 = t780;
    *(uint128_t*)0x7fff001ff2e0 = v20145;

    // 0x14027c27d: movaps xmmword ptr [r9 + 0x10], xmm0
    *(uint8_t*)0x7fff001ff2ff = t774;
    *(uint8_t*)0x7fff001ff2fe = t775;
    *(uint8_t*)0x7fff001ff2fd = t776;
    *(uint8_t*)0x7fff001ff2fc = t777;
    *(uint8_t*)0x7fff001ff2fb = t778;
    *(uint8_t*)0x7fff001ff2fa = t779;
    *(uint8_t*)0x7fff001ff2f9 = t780;
    *(uint8_t*)0x7fff001ff2f8 = t781;
    *(uint8_t*)0x7fff001ff2f7 = t774;
    *(uint8_t*)0x7fff001ff2f6 = t775;
    *(uint8_t*)0x7fff001ff2f5 = t776;
    *(uint8_t*)0x7fff001ff2f4 = t777;
    *(uint8_t*)0x7fff001ff2f3 = t778;
    *(uint8_t*)0x7fff001ff2f2 = t779;
    *(uint8_t*)0x7fff001ff2f1 = t780;
    *(uint128_t*)0x7fff001ff2f0 = v20145;

    // 0x14027c282: movaps xmmword ptr [r9 + 0x20], xmm0
    *(uint8_t*)0x7fff001ff30f = t774;
    *(uint8_t*)0x7fff001ff30e = t775;
    *(uint8_t*)0x7fff001ff30d = t776;
    *(uint8_t*)0x7fff001ff30c = t777;
    *(uint8_t*)0x7fff001ff30b = t778;
    *(uint8_t*)0x7fff001ff30a = t779;
    *(uint8_t*)0x7fff001ff309 = t780;
    *(uint8_t*)0x7fff001ff308 = t781;
    *(uint8_t*)0x7fff001ff307 = t774;
    *(uint8_t*)0x7fff001ff306 = t775;
    *(uint8_t*)0x7fff001ff305 = t776;
    *(uint8_t*)0x7fff001ff304 = t777;
    *(uint8_t*)0x7fff001ff303 = t778;
    *(uint8_t*)0x7fff001ff301 = t780;
    *(uint128_t*)0x7fff001ff300 = v20145;

    // 0x14027c287: movups xmmword ptr [rdx], xmm0
    *(uint8_t*)0x7fff001ff311 = t774;
    *(uint8_t*)0x7fff001ff310 = t775;
    *(uint8_t*)0x7fff001ff30f = t776;
    *(uint8_t*)0x7fff001ff30e = t777;
    *(uint8_t*)0x7fff001ff30d = t778;
    *(uint8_t*)0x7fff001ff30c = t779;
    *(uint8_t*)0x7fff001ff30b = t780;
    *(uint8_t*)0x7fff001ff30a = t781;
    *(uint8_t*)0x7fff001ff309 = t774;
    *(uint8_t*)0x7fff001ff308 = t775;
    *(uint8_t*)0x7fff001ff307 = t776;
    *(uint8_t*)0x7fff001ff306 = t777;
    *(uint8_t*)0x7fff001ff305 = t778;
    *(uint8_t*)0x7fff001ff304 = t779;
    *(uint8_t*)0x7fff001ff303 = t780;
    *(uint128_t*)0x7fff001ff302 = v20145;

    // 0x14049c42a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14049c42f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf3;
    *(uint64_t*)0x7fff001fee48 = v20381;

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
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v20389;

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
    *(uint64_t*)0x7fff001fee88 = v20062;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t782;
    *(uint8_t*)0x7fff001fee96 = t783;
    *(uint8_t*)0x7fff001fee95 = t784;
    *(uint8_t*)0x7fff001fee94 = t785;
    *(uint8_t*)0x7fff001fee93 = t786;
    *(uint8_t*)0x7fff001fee92 = t787;
    *(uint8_t*)0x7fff001fee91 = t788;
    *(uint64_t*)0x7fff001fee90 = v20064;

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
    *(uint8_t*)0x7fff001feecf = t789;
    *(uint8_t*)0x7fff001feece = t790;
    *(uint8_t*)0x7fff001feecd = t791;
    *(uint8_t*)0x7fff001feecc = t792;
    *(uint8_t*)0x7fff001feecb = t793;
    *(uint8_t*)0x7fff001feeca = t794;
    *(uint8_t*)0x7fff001feec9 = t795;
    *(uint64_t*)0x7fff001feec8 = v20072;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v20130;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v20720;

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
    *(uint64_t*)0x7fff001fee30 = v20734;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v20768;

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
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf2;
    *(uint64_t*)0x7fff001fee28 = v20781;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t796;
    *(uint8_t*)0x7fff001fee26 = t797;
    *(uint8_t*)0x7fff001fee25 = t798;
    *(uint8_t*)0x7fff001fee24 = t799;
    *(uint8_t*)0x7fff001fee23 = t800;
    *(uint8_t*)0x7fff001fee22 = t801;
    *(uint8_t*)0x7fff001fee21 = t802;
    *(uint64_t*)0x7fff001fee20 = v20102;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v20843;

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
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf2;
    *(uint64_t*)0x7fff001fef28 = v20237;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf2;
    *(uint64_t*)0x7fff001fef30 = v20859;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t803;
    *(uint8_t*)0x7fff001fef3e = t804;
    *(uint8_t*)0x7fff001fef3d = t805;
    *(uint8_t*)0x7fff001fef3c = t806;
    *(uint8_t*)0x7fff001fef3b = t807;
    *(uint8_t*)0x7fff001fef3a = t808;
    *(uint8_t*)0x7fff001fef39 = t809;
    *(uint64_t*)0x7fff001fef38 = v20086;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t810;
    *(uint8_t*)0x7fff001fef46 = t811;
    *(uint8_t*)0x7fff001fef45 = t812;
    *(uint8_t*)0x7fff001fef44 = t813;
    *(uint8_t*)0x7fff001fef43 = t814;
    *(uint8_t*)0x7fff001fef42 = t815;
    *(uint8_t*)0x7fff001fef41 = t816;
    *(uint64_t*)0x7fff001fef40 = v20088;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v20090;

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
    *(uint8_t*)0x7fff001fef67 = t817;
    *(uint8_t*)0x7fff001fef66 = t818;
    *(uint8_t*)0x7fff001fef65 = t819;
    *(uint8_t*)0x7fff001fef64 = t820;
    *(uint8_t*)0x7fff001fef63 = t821;
    *(uint8_t*)0x7fff001fef62 = t822;
    *(uint8_t*)0x7fff001fef61 = t823;
    *(uint64_t*)0x7fff001fef60 = v20094;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20096;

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
    *(uint8_t*)0x7fff001fef97 = t824;
    *(uint8_t*)0x7fff001fef96 = t825;
    *(uint8_t*)0x7fff001fef95 = t826;
    *(uint8_t*)0x7fff001fef94 = t827;
    *(uint8_t*)0x7fff001fef93 = t828;
    *(uint8_t*)0x7fff001fef92 = t829;
    *(uint8_t*)0x7fff001fef91 = t830;
    *(uint64_t*)0x7fff001fef90 = v20856;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t831;
    *(uint8_t*)0x7fff001fef9e = t832;
    *(uint8_t*)0x7fff001fef9d = t833;
    *(uint8_t*)0x7fff001fef9c = t834;
    *(uint8_t*)0x7fff001fef9b = t835;
    *(uint8_t*)0x7fff001fef9a = t836;
    *(uint8_t*)0x7fff001fef99 = t837;
    *(uint64_t*)0x7fff001fef98 = v20104;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = t774;
    *(uint8_t*)0x7fff001fefae = t775;
    *(uint8_t*)0x7fff001fefad = t776;
    *(uint8_t*)0x7fff001fefac = t777;
    *(uint8_t*)0x7fff001fefab = t778;
    *(uint8_t*)0x7fff001fefaa = t779;
    *(uint8_t*)0x7fff001fefa9 = t780;
    *(uint8_t*)0x7fff001fefa7 = t774;
    *(uint8_t*)0x7fff001fefa6 = t775;
    *(uint8_t*)0x7fff001fefa5 = t776;
    *(uint8_t*)0x7fff001fefa4 = t777;
    *(uint8_t*)0x7fff001fefa3 = t778;
    *(uint8_t*)0x7fff001fefa2 = t779;
    *(uint8_t*)0x7fff001fefa1 = t780;
    *(uint128_t*)0x7fff001fefa0 = v20145;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf3;
    *(uint64_t*)0x7fff001fefb0 = v20233;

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

    // 0x14049c439: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v21130;

    // 0x14119d372: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x91;
    *(uint8_t*)0x7fff001fee46 = 0x63;
    *(uint8_t*)0x7fff001fee45 = 0x49;
    *(uint8_t*)0x7fff001fee44 = 0x38;
    *(uint8_t*)0x7fff001fee43 = 0x9c;
    *(uint8_t*)0x7fff001fee42 = 0x72;
    *(uint8_t*)0x7fff001fee41 = 0x4b;
    *(uint64_t*)0x7fff001fee40 = v21163;

    // 0x14119d383: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xb8;
    *(uint8_t*)0x7fff001fefde = 0xf7;
    *(uint8_t*)0x7fff001fefdd = 0x9e;
    *(uint8_t*)0x7fff001fefdc = 0x6e;
    *(uint8_t*)0x7fff001fefdb = 0x9b;
    *(uint8_t*)0x7fff001fefda = 0xef;
    *(uint8_t*)0x7fff001fefd9 = 0x64;
    *(uint64_t*)0x7fff001fefd8 = v21184;

    // 0x1407ef7d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t817;
    *(uint8_t*)0x7fff001fee36 = t818;
    *(uint8_t*)0x7fff001fee35 = t819;
    *(uint8_t*)0x7fff001fee34 = t820;
    *(uint8_t*)0x7fff001fee33 = t821;
    *(uint8_t*)0x7fff001fee32 = t822;
    *(uint8_t*)0x7fff001fee31 = t823;
    *(uint64_t*)0x7fff001fee30 = v20094;

    // 0x1407ef805: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdded92d6e11748b2;

    // 0x1407ef80e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21268;

    // 0x1407ef81f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x66;
    *(uint8_t*)0x7fff001fed76 = 0xce;
    *(uint8_t*)0x7fff001fed75 = 0xd7;
    *(uint8_t*)0x7fff001fed74 = 0x48;
    *(uint8_t*)0x7fff001fed73 = 0xdf;
    *(uint8_t*)0x7fff001fed72 = 0x57;
    *(uint8_t*)0x7fff001fed71 = 0x71;
    *(uint64_t*)0x7fff001fed70 = v21285;

    // 0x1407ef826: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xb8;
    *(uint8_t*)0x7fff001fee06 = 0xf7;
    *(uint8_t*)0x7fff001fee05 = 0x9e;
    *(uint8_t*)0x7fff001fee04 = 0x6e;
    *(uint8_t*)0x7fff001fee03 = 0x9b;
    *(uint8_t*)0x7fff001fee02 = 0xef;
    *(uint8_t*)0x7fff001fee01 = 0x64;
    *(uint64_t*)0x7fff001fee00 = v21249;

    // 0x1407ef834: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v21247;

    // 0x1407ef83b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x2;
    *(uint64_t*)0x7fff001fee08 = v21331;

    // 0x1407ef852: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x33;
    *(uint8_t*)0x7fff001fed6e = 0xbd;
    *(uint8_t*)0x7fff001fed6d = 0x3;
    *(uint8_t*)0x7fff001fed6c = 0xad;
    *(uint8_t*)0x7fff001fed6b = 0xc5;
    *(uint8_t*)0x7fff001fed6a = 0x3f;
    *(uint8_t*)0x7fff001fed69 = 0x9e;
    *(uint64_t*)0x7fff001fed68 = v21360;

    // 0x1407ef8c1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v21245;

    // 0x1407ef8fa: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xea;
    *(uint8_t*)0x7fff001fed86 = 0x4f;
    *(uint8_t*)0x7fff001fed85 = 0xf6;
    *(uint8_t*)0x7fff001fed84 = 0xe5;
    *(uint8_t*)0x7fff001fed83 = 0x64;
    *(uint8_t*)0x7fff001fed82 = 0xf1;
    *(uint8_t*)0x7fff001fed81 = 0x91;
    *(uint64_t*)0x7fff001fed80 = v21470;

    // 0x1407ef956: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x99d939e92533fde;

    // 0x1407ef963: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v21684;

    // 0x1407ef981: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0xff;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xfc;
    *(uint64_t*)0x7fff001fedc8 = v21713;

    // 0x1407ef9ae: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v21758;

    // 0x1407ef9bd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf2;
    *(uint64_t*)0x7fff001fed98 = v21777;

    // 0x1407ef9e8: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffc5af8;

    // 0x1407ef9f6: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x73;
    *(uint8_t*)0x7fff001fed66 = 0xea;
    *(uint8_t*)0x7fff001fed65 = 0x56;
    *(uint8_t*)0x7fff001fed64 = 0x57;
    *(uint8_t*)0x7fff001fed63 = 0x2f;
    *(uint8_t*)0x7fff001fed62 = 0x7c;
    *(uint8_t*)0x7fff001fed61 = 0x5a;
    *(uint64_t*)0x7fff001fed60 = v21792;

    // 0x1407efb17: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22218;

    // 0x1407efb22: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v21942;

    // 0x1407efb2d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x91;
    *(uint8_t*)0x7fff001fecfe = 0x63;
    *(uint8_t*)0x7fff001fecfd = 0x49;
    *(uint8_t*)0x7fff001fecfc = 0x38;
    *(uint8_t*)0x7fff001fecfb = 0x9c;
    *(uint8_t*)0x7fff001fecfa = 0x72;
    *(uint8_t*)0x7fff001fecf9 = 0x4b;
    *(uint64_t*)0x7fff001fecf8 = v22254;

    // 0x1407efb38: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22267;

    // 0x1407efb43: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf2;
    *(uint64_t*)0x7fff001fece0 = v22280;

    // 0x1407efb51: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t838;
    *(uint8_t*)0x7fff001fedee = t839;
    *(uint8_t*)0x7fff001feded = t840;
    *(uint8_t*)0x7fff001fedec = t841;
    *(uint8_t*)0x7fff001fedeb = t842;
    *(uint8_t*)0x7fff001fedea = t843;
    *(uint8_t*)0x7fff001fede9 = t844;
    *(uint64_t*)0x7fff001fede8 = v22293;

    // 0x1407efb5c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22306;

    // 0x1407efb6a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t845;
    *(uint8_t*)0x7fff001fed26 = t846;
    *(uint8_t*)0x7fff001fed25 = t847;
    *(uint8_t*)0x7fff001fed24 = t848;
    *(uint8_t*)0x7fff001fed23 = t849;
    *(uint8_t*)0x7fff001fed22 = t850;
    *(uint8_t*)0x7fff001fed21 = t851;
    *(uint64_t*)0x7fff001fed20 = v22319;

    // 0x1407efb78: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v22332;

    // 0x1407efb86: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf3;
    *(uint64_t*)0x7fff001fed00 = v22345;

    // 0x1407efb95: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22360;

    // 0x1407efb9e: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22373;

    // 0x1407efbb7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v22405;

    // 0x1407efbd1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22449;

    // 0x1407efbd8: cmp al, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1407efbea: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22501;

    // 0x1407efbfc: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1407efbff: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v22403;

    // 0x1407efc0d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22558;

    // 0x1407efc25: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1407efc31: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1407efc42: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407efc48: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407efcea: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407efcfb: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407efd03: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x31f29;

    // 0x1407efd84: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x63e42;

    // 0x1407efd8b: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x31f29;

    // 0x1407efdc1: cmp edx, eax
    *(bytes<0>*)<sym> = 0xe018;

    // 0x1407efdd0: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407efe5c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfcda6000;

    // 0x1407efe62: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfdfea000;

    // 0x1407efe6b: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x2e0a1;

    // 0x1407efeb8: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x54;
    *(uint8_t*)0x7fff001fedba = 0xc7;
    *(uint8_t*)0x7fff001fedb9 = 0x2f;
    *(uint64_t*)0x7fff001fedb8 = v23717;

    // 0x1407efec6: mov edx, edi
    *(bytes<0>*)<sym> = t852;

    // 0x1407efec8: and edx, r8d
    *(bytes<0>*)<sym> = t853;

    // 0x1407efede: lea ebx, [rsi + rdi]
    *(bytes<0>*)<sym> = t852;

    // 0x1407efee1: and ebx, r8d
    *(bytes<0>*)<sym> = t854;

    // 0x1407efee4: lea ecx, [rdi + rsi]
    *(bytes<0>*)<sym> = t852;

    // 0x1407efee7: add ecx, 0x13
    *(bytes<0>*)<sym> = t855;

    // 0x1407efeea: and ecx, r8d
    *(bytes<0>*)<sym> = t856;

    // 0x1407efef7: mov eax, r9d
    *(bytes<0>*)<sym> = t857;

    // 0x1407efefd: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t858;
    *(uint8_t*)0x7fff001fed2e = t859;
    *(uint8_t*)0x7fff001fed2d = t860;
    *(uint8_t*)0x7fff001fed2c = t861;
    *(uint8_t*)0x7fff001fed2b = t862;
    *(uint8_t*)0x7fff001fed2a = t863;
    *(uint8_t*)0x7fff001fed29 = t864;
    *(uint64_t*)0x7fff001fed28 = v23793;

    // 0x1407eff04: and eax, r8d
    *(bytes<0>*)<sym> = t865;

    // 0x1407eff16: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407eff1f: lea edx, [r9 + r11]
    *(bytes<0>*)<sym> = t866;

    // 0x1407eff23: and edx, r10d
    *(bytes<0>*)<sym> = t867;

    // 0x1407eff26: cmp ecx, ebx
    *(bytes<0>*)<sym> = t868;

    // 0x1407eff2b: adc r8d, r11d
    *(bytes<0>*)<sym> = t869;

    // 0x1407eff38: and ebx, r10d
    *(bytes<0>*)<sym> = t870;

    // 0x1407eff42: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t871;
    *(uint8_t*)0x7fff001fed36 = t872;
    *(uint8_t*)0x7fff001fed35 = t873;
    *(uint8_t*)0x7fff001fed34 = t874;
    *(uint8_t*)0x7fff001fed33 = t875;
    *(uint8_t*)0x7fff001fed32 = t876;
    *(uint8_t*)0x7fff001fed31 = t877;
    *(uint64_t*)0x7fff001fed30 = v23916;

    // 0x1407eff4d: cmp ebx, edx
    *(bytes<0>*)<sym> = t878;

    // 0x1407eff55: cmp eax, edx
    *(bytes<0>*)<sym> = t879;

    // 0x1407eff5c: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407eff68: or eax, ebx
    *(bytes<0>*)<sym> = t880;

    // 0x1407eff6a: add eax, esi
    *(bytes<0>*)<sym> = t881;

    // 0x1407effd2: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407efff3: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407efffd: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407f0049: mov dword ptr [rdi + r8], r10d
    *(uint8_t*)0x7fff001fedb3 = 0x54;
    *(uint8_t*)0x7fff001fedb2 = 0xc7;
    *(uint8_t*)0x7fff001fedb1 = 0x2f;
    *(uint32_t*)0x7fff001fedb0 = 0x54c72f11;

    // 0x1407f005d: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1407f0070: cmp al, dl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1407f0075: cmp dl, bl
    *(bytes<0>*)<sym> = 0x3;

    // 0x1407f00ac: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v24483;

    // 0x1407f00b8: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x2;

    // 0x1407f00ca: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x4;
```

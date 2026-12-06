# Devirtualized pseudocode — chain bdll_180394c7a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180394c7a` |
| seed | `0xb69e9d41468701f0` |
| insns_emulated | `1622` |
| expected_insns | `671` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1421 |
| raw mem_writes | 2101 |
| stmts after lifting | 3522 |
| constant-only writes before fold | 2081 |
| constant-only writes after fold  | 2081 |
| byte-stores coalesced | 204 |
| stmts killed by DCE | 1511 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v4652 ^ v4648)
    t2 = (v4654 * v4648)
    t3 = (v4665 >> 0x3c)
    t4 = (v4674 >> 0x20)
    t5 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
    t6 = (v4683 ^ v4661)
    t7 = (v4699 ^ v4697)
    t8 = (v4701 * v4697)
    t9 = (v4712 >> 0x3c)
   t10 = (v4721 >> 0x20)
   t11 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t12 = (v4690 * v4648)
   t13 = (v4730 ^ v4708)
   t14 = (v4741 * v4697)
   t15 = (v4748 ^ v4737)
   t16 = (v4761 ^ v4759)
   t17 = (v4763 * v4759)
   t18 = (v4774 >> 0x3c)
   t19 = (v4783 >> 0x20)
   t20 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t21 = (v4799 ^ v4752)
   t22 = (v4792 ^ v4770)
   t23 = (v4808 * v4759)
   t24 = (v4815 ^ v4737)
   t25 = (v4826 ^ v4819)
   t26 = (v4828 | v4801)
   t27 = concat(0xee676d, ((v4894 == 1) ? 0x1 : 0x0))
   t28 = (v4907 ^ v4905)
   t29 = (v4909 * v4905)
   t30 = (v4920 >> 0x3c)
   t31 = (v4929 >> 0x20)
   t32 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t33 = (v4938 ^ v4916)
   t34 = (v4945 * v4905)
   t35 = (v4952 ^ v4737)
   t36 = concat(0x0, ((v4971 == 1) ? 0x1 : 0x0))
   t37 = (v4990 ^ v4988)
   t38 = (v4992 * v4988)
   t39 = (v5003 >> 0x3c)
   t40 = (v5012 >> 0x20)
   t41 = (v5014 >> (zext<64>(extract<7:0>(v5005)) & 0x3f))
   t42 = (v5021 ^ v4999)
   t43 = (v5028 * v4988)
   t44 = (v5035 ^ v4737)
   t45 = (v5057 - v4191)
   t46 = (v5091 + v5083)
   t47 = (v5174 - v3159)
   t48 = concat(extract<63:8>(v4999), 0x1)
   t49 = concat(extract<63:8>(v4999), 0x0)
   t50 = zext<?>(v5715)
   t51 = (v5716 ^ v5681)
   t52 = -(v5720)
   t53 = (v5835 + v5833)
   t54 = (v6831 + v6835)
   t55 = (v6831 >> 0x22)
   t56 = (v6837 & v6846)
   t57 = zext<?>(v6863)
   t58 = (v6864 << 0x22)
   t59 = (v6872 | v6848)
   t60 = concat(extract<63:8>(v6848), 0x0)
   t61 = (v7011 - v6879)
   t62 = (v7255 + v7146)
   t63 = (v7146 >> 0x22)
   t64 = zext<?>(v7402)
   t65 = (v7348 & v7309)
   t66 = zext<?>(v7441)
   t67 = (v7458 << 0x22)
   t68 = (v7466 | v7426)
   t69 = (v7988 ^ v7984)
   t70 = (v7990 * v7984)
   t71 = (v8001 >> 0x3c)
   t72 = (v8010 >> 0x20)
   t73 = (v8012 >> (zext<64>(extract<7:0>(v8003)) & 0x3f))
   t74 = (v8028 ^ v8026)
   t75 = (v8030 * v8026)
   t76 = (v8041 >> 0x3c)
   t77 = (v8050 >> 0x20)
   t78 = (v8052 >> (zext<64>(extract<7:0>(v8043)) & 0x3f))
   t79 = (v8019 ^ v7997)
   t80 = (v8066 * v7984)
   t81 = (v8059 ^ v8037)
   t82 = (v8077 * v8026)
   t83 = (v8084 ^ v8073)
   t84 = (v8095 + v8088)
   t85 = (v8107 ^ v8105)
   t86 = (v8109 * v8105)
   t87 = (v8120 >> 0x3c)
   t88 = (v8129 >> 0x20)
   t89 = (v8131 >> (zext<64>(extract<7:0>(v8122)) & 0x3f))
   t90 = (v8138 ^ v8116)
   t91 = (v8145 * v8105)
   t92 = (v8152 ^ v8073)
   t93 = (v8163 ^ v8156)
   t94 = (v8174 ^ v8172)
   t95 = (v8176 * v8172)
   t96 = (v8187 >> 0x3c)
   t97 = (v8196 >> 0x20)
   t98 = (v8198 >> (zext<64>(extract<7:0>(v8189)) & 0x3f))
   t99 = (v8205 ^ v8183)
  t100 = (v8212 * v8172)
  t101 = (v8219 ^ v8073)
  t102 = (v8230 ^ v8223)
  t103 = (v8232 | v8165)
  t104 = concat(0x0, ((v8251 == 1) ? 0x1 : 0x0))
  t105 = (v8257 ^ v8255)
  t106 = (v8259 * v8255)
  t107 = (v8270 >> 0x3c)
  t108 = (v8279 >> 0x20)
  t109 = (v8281 >> (zext<64>(extract<7:0>(v8272)) & 0x3f))
  t110 = (v8288 ^ v8266)
  t111 = (v8310 * v8255)
  t112 = (v8317 ^ v8073)
  t113 = concat(0x0, ((v8336 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v8342)
  t115 = (v8097 * v8343)
  t116 = (v8667 - v8361)
  t117 = (v8677 + v8361)
  t118 = (v8807 - v8799)
  t119 = (v8817 + v8809)
  t120 = (v8843 ^ v8839)
  t121 = (v8845 * v8839)
  t122 = (v8856 >> 0x3c)
  t123 = (v8865 >> 0x20)
  t124 = (v8867 >> (zext<64>(extract<7:0>(v8858)) & 0x3f))
  t125 = (v8883 ^ v8881)
  t126 = (v8887 * v8881)
  t127 = (v8898 >> 0x3c)
  t128 = (v8907 >> 0x20)
  t129 = (v8909 >> (zext<64>(extract<7:0>(v8900)) & 0x3f))
  t130 = (v8874 ^ v8852)
  t131 = (v8923 * v8839)
  t132 = (v8916 ^ v8894)
  t133 = (v8934 * v8881)
  t134 = (v8941 ^ v8930)
  t135 = (v8952 ^ v8945)
  t136 = (v8963 ^ v8961)
  t137 = (v8965 * v8961)
  t138 = (v8976 >> 0x3c)
  t139 = (v8985 >> 0x20)
  t140 = (v8987 >> (zext<64>(extract<7:0>(v8978)) & 0x3f))
  t141 = (v8994 ^ v8972)
  t142 = (v9001 * v8961)
  t143 = (v9008 ^ v8930)
  t144 = (v9019 ^ v9012)
  t145 = (v9030 ^ v9028)
  t146 = (v9032 * v9028)
  t147 = (v9043 >> 0x3c)
  t148 = (v9052 >> 0x20)
  t149 = (v9054 >> (zext<64>(extract<7:0>(v9045)) & 0x3f))
  t150 = (v9021 | v8954)
  t151 = (v9061 ^ v9039)
  t152 = (v9075 * v9028)
  t153 = (v9082 ^ v8930)
  t154 = (v9093 ^ v9086)
  t155 = (v9120 - v8831)
  t156 = (v9095 | v9068)
  t157 = concat(0x0, ((v9152 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v9158)
  t159 = (v9181 ^ v9179)
  t160 = (v9183 * v9179)
  t161 = (v9194 >> 0x3c)
  t162 = (v9203 >> 0x20)
  t163 = (v9205 >> (zext<64>(extract<7:0>(v9196)) & 0x3f))
  t164 = (v9212 ^ v9190)
  t165 = (v9219 * v9179)
  t166 = (v9226 ^ v8930)
  t167 = (v9230 - v8831)
  t168 = (v9237 - v9143)
  t169 = (v9253 + v9245)
  t170 = (v9265 ^ v9263)
  t171 = (v9267 * v9263)
  t172 = (v9278 >> 0x3c)
  t173 = (v9287 >> 0x20)
  t174 = (v9289 >> (zext<64>(extract<7:0>(v9280)) & 0x3f))
  t175 = (v9296 ^ v9274)
  t176 = (v9312 ^ v9310)
  t177 = (v9314 * v9310)
  t178 = (v9325 >> 0x3c)
  t179 = (v9334 >> 0x20)
  t180 = (v9336 >> (zext<64>(extract<7:0>(v9327)) & 0x3f))
  t181 = (v9303 * v9263)
  t182 = (v9343 ^ v9321)
  t183 = (v9354 * v9310)
  t184 = (v9361 ^ v9350)
  t185 = (v9374 ^ v9372)
  t186 = (v9376 * v9372)
  t187 = (v9387 >> 0x3c)
  t188 = (v9396 >> 0x20)
  t189 = (v9398 >> (zext<64>(extract<7:0>(v9389)) & 0x3f))
  t190 = (v9412 ^ v9365)
  t191 = (v9405 ^ v9383)
  t192 = (v9421 * v9372)
  t193 = (v9428 ^ v9350)
  t194 = (v9439 ^ v9432)
  t195 = (v9448 * v9166)
  t196 = concat(extract<63:8>(v9255), 0x0)
  t197 = zext<?>(v9467)
  t198 = concat(extract<63:8>(v9468), 0x0)
  t199 = (v9143 + v9450)
  t200 = (v9477 + v8831)
  t201 = (v9487 - v9479)
  t202 = (v9489 + 0x4aa4c)
  t203 = (v9441 | v9414)
  t204 = concat(extract<63:8>(v9450), ((v9527 == 1) ? 0x1 : 0x0))
  t205 = (v9533 ^ v9531)
  t206 = (v9535 * v9531)
  t207 = (v9546 >> 0x3c)
  t208 = (v9555 >> 0x20)
  t209 = (v9557 >> (zext<64>(extract<7:0>(v9548)) & 0x3f))
  t210 = (v9564 ^ v9542)
  t211 = (v9571 * v9531)
  t212 = concat(extract<63:8>(v9450), 0x0)
  t213 = (v9578 ^ v9350)
  t214 = concat(0x0, ((v9604 == 1) ? 0x1 : 0x0))
  t215 = (v7986 ^ v9682)
  t216 = (v9684 * v9682)
  t217 = (v9695 >> 0x3c)
  t218 = (v9704 >> 0x20)
  t219 = (v9706 >> (zext<64>(extract<7:0>(v9697)) & 0x3f))
  t220 = (v9713 ^ v9691)
  t221 = (v9720 * v9682)
  t222 = (v9727 ^ v9350)
  t223 = (v9774 + v9731)
  t224 = (v9731 - v8831)
  t225 = (v9801 - v9143)
  t226 = (v9809 - v9450)
  t227 = (v9833 + v9825)
  t228 = (v9479 + v9760)
  t229 = (v9859 + v9851)
  t230 = (v9927 * v9964)
  t231 = (v10007 - v10009)
  t232 = (v10011 * v9964)
  t233 = (v10019 + v10009)
  t234 = (v10044 - v10042)
  t235 = -(v10042)
  t236 = (v10069 - v10065)
  t237 = (v10087 + v10065)
  t238 = (v10046 - v10091)
  t239 = (v10107 * v9935)
  t240 = (v10091 + v10042)
  t241 = (v10113 + v10109)
  t242 = (v10091 + v10109)
  t243 = (v10099 - v10109)
  t244 = -(v10123)
  t245 = (v10192 - v10194)
  t246 = -(v10194)
  t247 = (v10210 - v10206)
  t248 = (v10226 + v10206)
  t249 = (v10194 + v10230)
  t250 = (v10196 - v10230)
  t251 = (v10254 * v9935)
  t252 = (v10230 + v10256)
  t253 = -(v10260)
  t254 = (v10238 + v10256)
  t255 = (v10246 - v10256)
  t256 = (v10337 * v9964)
  t257 = zext<?>(v10368)
  t258 = zext<?>(v10383)
  t259 = zext<?>(v10393)
  t260 = zext<?>(v10403)
  t261 = (v10406 - v10404)
  t262 = zext<?>(v10416)
  t263 = (v10424 * v10408)
  t264 = (v10431 + v10404)
  t265 = (v10454 - v10456)
  t266 = (v10458 * v9964)
  t267 = (v10466 + v10456)
  t268 = (v10493 * v9964)
  t269 = (v10616 * v10620)
  t270 = (v10626 + v10622)
  t271 = (v10622 - v10636)
  t272 = (v10648 + v10640)
  t273 = (v10618 * v10662)
  t274 = (v10640 - v10658)
  t275 = (v10662 + v10668)
  t276 = (v10676 * v9939)
  t277 = (v10668 - v10684)
  t278 = (v10698 + v10696)
  t279 = (v10664 + v10577)
  t280 = (v10712 + v10636)
  t281 = (v10720 + v10658)
  t282 = (v10728 + v10684)
  t283 = (v10752 + v10744)
  t284 = (v10754 + v9875)
  t285 = (v10918 * v10916)
  t286 = (v10924 >> 0x20)
  t287 = (v10933 >> 0x3c)
  t288 = (v10926 >> (zext<64>(extract<7:0>(v10935)) & 0x3f))
  t289 = (v10942 ^ v10920)
  t290 = (v10949 * v10916)
  t291 = (v10956 ^ v10804)
  t292 = (v10967 * v10960)
  t293 = (v10973 ^ v10969)
  t294 = (v10982 * v10960)
  t295 = (v10988 ^ v10984)
  t296 = (v10997 * v10960)
  t297 = (v11003 ^ v10999)
  t298 = (v11022 * v10914)
  t299 = extract<127:64>((zext<?>(v11022) * zext<?>(v10914)))
  t300 = extract<63:0>(bvudiv(concat(v11025, v11024), zext<?>(v10912)))
  t301 = extract<63:0>(bvurem(concat(v11025, v11024), zext<?>(v10912)))
  t302 = extract<63:56>(v2059)
  t303 = extract<55:48>(v2059)
  t304 = extract<47:40>(v2059)
  t305 = extract<39:32>(v2059)
  t306 = extract<31:24>(v2059)
  t307 = extract<23:16>(v2059)
  t308 = extract<15:8>(v2059)
  t309 = extract<63:56>(v2050)
  t310 = extract<55:48>(v2050)
  t311 = extract<47:40>(v2050)
  t312 = extract<39:32>(v2050)
  t313 = extract<31:24>(v2050)
  t314 = extract<23:16>(v2050)
  t315 = extract<15:8>(v2050)
  t316 = extract<63:56>(v2056)
  t317 = extract<55:48>(v2056)
  t318 = extract<47:40>(v2056)
  t319 = extract<39:32>(v2056)
  t320 = extract<31:24>(v2056)
  t321 = extract<23:16>(v2056)
  t322 = extract<15:8>(v2056)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = extract<63:56>(v2055)
  t338 = extract<55:48>(v2055)
  t339 = extract<47:40>(v2055)
  t340 = extract<39:32>(v2055)
  t341 = extract<31:24>(v2055)
  t342 = extract<23:16>(v2055)
  t343 = extract<15:8>(v2055)
  t344 = extract<63:56>(v2054)
  t345 = extract<55:48>(v2054)
  t346 = extract<47:40>(v2054)
  t347 = extract<39:32>(v2054)
  t348 = extract<31:24>(v2054)
  t349 = extract<23:16>(v2054)
  t350 = extract<15:8>(v2054)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2247)
  t359 = extract<55:48>(v2247)
  t360 = extract<47:40>(v2247)
  t361 = extract<39:32>(v2247)
  t362 = extract<31:24>(v2247)
  t363 = extract<23:16>(v2247)
  t364 = extract<15:8>(v2247)
  t365 = extract<63:56>(v2058)
  t366 = extract<55:48>(v2058)
  t367 = extract<47:40>(v2058)
  t368 = extract<39:32>(v2058)
  t369 = extract<31:24>(v2058)
  t370 = extract<23:16>(v2058)
  t371 = extract<15:8>(v2058)
  t372 = extract<63:56>(v2053)
  t373 = extract<55:48>(v2053)
  t374 = extract<47:40>(v2053)
  t375 = extract<39:32>(v2053)
  t376 = extract<31:24>(v2053)
  t377 = extract<23:16>(v2053)
  t378 = extract<15:8>(v2053)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v3159)
  t387 = extract<55:48>(v3159)
  t388 = extract<47:40>(v3159)
  t389 = extract<39:32>(v3159)
  t390 = extract<31:24>(v3159)
  t391 = extract<23:16>(v3159)
  t392 = extract<15:8>(v3159)
  t393 = extract<63:56>(v3219)
  t394 = extract<55:48>(v3219)
  t395 = extract<47:40>(v3219)
  t396 = extract<39:32>(v3219)
  t397 = extract<31:24>(v3219)
  t398 = extract<23:16>(v3219)
  t399 = extract<15:8>(v3219)
  t400 = extract<63:56>(v3234)
  t401 = extract<55:48>(v3234)
  t402 = extract<47:40>(v3234)
  t403 = extract<39:32>(v3234)
  t404 = extract<31:24>(v3234)
  t405 = extract<23:16>(v3234)
  t406 = extract<15:8>(v3234)
  t407 = extract<63:56>(v3247)
  t408 = extract<55:48>(v3247)
  t409 = extract<47:40>(v3247)
  t410 = extract<39:32>(v3247)
  t411 = extract<31:24>(v3247)
  t412 = extract<23:16>(v3247)
  t413 = extract<15:8>(v3247)
  t414 = extract<63:56>(v3260)
  t415 = extract<55:48>(v3260)
  t416 = extract<47:40>(v3260)
  t417 = extract<39:32>(v3260)
  t418 = extract<31:24>(v3260)
  t419 = extract<23:16>(v3260)
  t420 = extract<15:8>(v3260)
  t421 = (v4956 - v4963)
  t422 = extract<63:56>(v5039)
  t423 = extract<55:48>(v5039)
  t424 = extract<47:40>(v5039)
  t425 = extract<39:32>(v5039)
  t426 = extract<31:24>(v5039)
  t427 = extract<23:16>(v5039)
  t428 = extract<15:8>(v5039)
  t429 = extract<63:56>(v5498)
  t430 = extract<55:48>(v5498)
  t431 = extract<47:40>(v5498)
  t432 = extract<39:32>(v5498)
  t433 = extract<31:24>(v5498)
  t434 = extract<23:16>(v5498)
  t435 = extract<15:8>(v5498)
  t436 = extract<63:56>(v5647)
  t437 = extract<55:48>(v5647)
  t438 = extract<47:40>(v5647)
  t439 = extract<39:32>(v5647)
  t440 = extract<31:24>(v5647)
  t441 = extract<23:16>(v5647)
  t442 = extract<15:8>(v5647)
  t443 = (extract<31:0>(v5713) * 0x47f3026d)
  t444 = extract<63:56>(v5741)
  t445 = extract<55:48>(v5741)
  t446 = extract<47:40>(v5741)
  t447 = extract<39:32>(v5741)
  t448 = extract<31:24>(v5741)
  t449 = extract<23:16>(v5741)
  t450 = extract<15:8>(v5741)
  t451 = extract<63:56>(v6004)
  t452 = extract<55:48>(v6004)
  t453 = extract<47:40>(v6004)
  t454 = extract<39:32>(v6004)
  t455 = extract<31:24>(v6004)
  t456 = extract<23:16>(v6004)
  t457 = extract<15:8>(v6004)
  t458 = extract<63:56>(v6058)
  t459 = extract<55:48>(v6058)
  t460 = extract<47:40>(v6058)
  t461 = extract<39:32>(v6058)
  t462 = extract<31:24>(v6058)
  t463 = extract<23:16>(v6058)
  t464 = extract<15:8>(v6058)
  t465 = extract<63:56>(v6010)
  t466 = extract<55:48>(v6010)
  t467 = extract<47:40>(v6010)
  t468 = extract<39:32>(v6010)
  t469 = extract<31:24>(v6010)
  t470 = extract<23:16>(v6010)
  t471 = extract<15:8>(v6010)
  t472 = extract<63:56>(v6136)
  t473 = extract<55:48>(v6136)
  t474 = extract<47:40>(v6136)
  t475 = extract<39:32>(v6136)
  t476 = extract<31:24>(v6136)
  t477 = extract<23:16>(v6136)
  t478 = extract<15:8>(v6136)
  t479 = extract<63:56>(v6038)
  t480 = extract<55:48>(v6038)
  t481 = extract<47:40>(v6038)
  t482 = extract<39:32>(v6038)
  t483 = extract<31:24>(v6038)
  t484 = extract<23:16>(v6038)
  t485 = extract<15:8>(v6038)
  t486 = extract<63:56>(v6020)
  t487 = extract<55:48>(v6020)
  t488 = extract<47:40>(v6020)
  t489 = extract<39:32>(v6020)
  t490 = extract<31:24>(v6020)
  t491 = extract<23:16>(v6020)
  t492 = extract<15:8>(v6020)
  t493 = extract<63:56>(v6026)
  t494 = extract<55:48>(v6026)
  t495 = extract<47:40>(v6026)
  t496 = extract<39:32>(v6026)
  t497 = extract<31:24>(v6026)
  t498 = extract<23:16>(v6026)
  t499 = extract<15:8>(v6026)
  t500 = extract<63:56>(v6030)
  t501 = extract<55:48>(v6030)
  t502 = extract<47:40>(v6030)
  t503 = extract<39:32>(v6030)
  t504 = extract<31:24>(v6030)
  t505 = extract<23:16>(v6030)
  t506 = extract<15:8>(v6030)
  t507 = extract<63:56>(v6263)
  t508 = extract<55:48>(v6263)
  t509 = extract<47:40>(v6263)
  t510 = extract<39:32>(v6263)
  t511 = extract<31:24>(v6263)
  t512 = extract<23:16>(v6263)
  t513 = extract<15:8>(v6263)
  t514 = extract<63:56>(v6032)
  t515 = extract<55:48>(v6032)
  t516 = extract<47:40>(v6032)
  t517 = extract<39:32>(v6032)
  t518 = extract<31:24>(v6032)
  t519 = extract<23:16>(v6032)
  t520 = extract<15:8>(v6032)
  t521 = extract<63:56>(v6260)
  t522 = extract<55:48>(v6260)
  t523 = extract<47:40>(v6260)
  t524 = extract<39:32>(v6260)
  t525 = extract<31:24>(v6260)
  t526 = extract<23:16>(v6260)
  t527 = extract<15:8>(v6260)
  t528 = extract<63:56>(v6046)
  t529 = extract<55:48>(v6046)
  t530 = extract<47:40>(v6046)
  t531 = extract<39:32>(v6046)
  t532 = extract<31:24>(v6046)
  t533 = extract<23:16>(v6046)
  t534 = extract<15:8>(v6046)
  t535 = extract<63:56>(v6050)
  t536 = extract<55:48>(v6050)
  t537 = extract<47:40>(v6050)
  t538 = extract<39:32>(v6050)
  t539 = extract<31:24>(v6050)
  t540 = extract<23:16>(v6050)
  t541 = extract<15:8>(v6050)
  t542 = extract<63:56>(v6424)
  t543 = extract<55:48>(v6424)
  t544 = extract<47:40>(v6424)
  t545 = extract<39:32>(v6424)
  t546 = extract<31:24>(v6424)
  t547 = extract<23:16>(v6424)
  t548 = extract<15:8>(v6424)
  t549 = extract<63:56>(v6060)
  t550 = extract<55:48>(v6060)
  t551 = extract<47:40>(v6060)
  t552 = extract<39:32>(v6060)
  t553 = extract<31:24>(v6060)
  t554 = extract<23:16>(v6060)
  t555 = extract<15:8>(v6060)
  t556 = extract<63:56>(v6818)
  t557 = extract<55:48>(v6818)
  t558 = extract<47:40>(v6818)
  t559 = extract<39:32>(v6818)
  t560 = extract<31:24>(v6818)
  t561 = extract<23:16>(v6818)
  t562 = extract<15:8>(v6818)
  t563 = (v6848 - v6835)
  t564 = (extract<31:0>(v6839) + zext<?>(v6857))
  t565 = extract<63:56>(v7025)
  t566 = extract<55:48>(v7025)
  t567 = extract<47:40>(v7025)
  t568 = extract<39:32>(v7025)
  t569 = extract<31:24>(v7025)
  t570 = extract<23:16>(v7025)
  t571 = extract<15:8>(v7025)
  t572 = extract<63:56>(v7064)
  t573 = extract<55:48>(v7064)
  t574 = extract<47:40>(v7064)
  t575 = extract<39:32>(v7064)
  t576 = extract<31:24>(v7064)
  t577 = extract<23:16>(v7064)
  t578 = extract<15:8>(v7064)
  t579 = extract<63:56>(v7077)
  t580 = extract<55:48>(v7077)
  t581 = extract<47:40>(v7077)
  t582 = extract<39:32>(v7077)
  t583 = extract<31:24>(v7077)
  t584 = extract<23:16>(v7077)
  t585 = extract<15:8>(v7077)
  t586 = extract<63:56>(v7092)
  t587 = extract<55:48>(v7092)
  t588 = extract<47:40>(v7092)
  t589 = extract<39:32>(v7092)
  t590 = extract<31:24>(v7092)
  t591 = extract<23:16>(v7092)
  t592 = extract<15:8>(v7092)
  t593 = extract<63:56>(v7107)
  t594 = extract<55:48>(v7107)
  t595 = extract<47:40>(v7107)
  t596 = extract<39:32>(v7107)
  t597 = extract<31:24>(v7107)
  t598 = extract<23:16>(v7107)
  t599 = extract<15:8>(v7107)
  t600 = extract<63:56>(v7120)
  t601 = extract<55:48>(v7120)
  t602 = extract<47:40>(v7120)
  t603 = extract<39:32>(v7120)
  t604 = extract<31:24>(v7120)
  t605 = extract<23:16>(v7120)
  t606 = extract<15:8>(v7120)
  t607 = extract<63:56>(v7133)
  t608 = extract<55:48>(v7133)
  t609 = extract<47:40>(v7133)
  t610 = extract<39:32>(v7133)
  t611 = extract<31:24>(v7133)
  t612 = extract<23:16>(v7133)
  t613 = extract<15:8>(v7133)
  t614 = extract<63:56>(v7146)
  t615 = extract<55:48>(v7146)
  t616 = extract<47:40>(v7146)
  t617 = extract<39:32>(v7146)
  t618 = extract<31:24>(v7146)
  t619 = extract<23:16>(v7146)
  t620 = extract<15:8>(v7146)
  t621 = (0x1800 + extract<31:0>(v7356))
  t622 = (v7426 - v7419)
  t623 = (v7402 + zext<?>(v7435))
  t624 = extract<63:56>(v7473)
  t625 = extract<55:48>(v7473)
  t626 = extract<47:40>(v7473)
  t627 = extract<39:32>(v7473)
  t628 = extract<31:24>(v7473)
  t629 = extract<23:16>(v7473)
  t630 = extract<15:8>(v7473)
  t631 = (v8321 - v8328)
  t632 = (extract<31:0>(v8340) & extract<31:0>(v8253))
  t633 = extract<63:56>(v8343)
  t634 = extract<55:48>(v8343)
  t635 = extract<47:40>(v8343)
  t636 = extract<39:32>(v8343)
  t637 = extract<31:24>(v8342)
  t638 = extract<23:16>(v8342)
  t639 = extract<15:8>(v8342)
  t640 = (extract<31:0>(v9156) & 0x1)
  t641 = extract<63:56>(v9159)
  t642 = extract<55:48>(v9159)
  t643 = extract<47:40>(v9159)
  t644 = extract<39:32>(v9159)
  t645 = extract<31:24>(v9158)
  t646 = extract<23:16>(v9158)
  t647 = extract<15:8>(v9158)
  t648 = extract<63:56>(v9450)
  t649 = extract<55:48>(v9450)
  t650 = extract<47:40>(v9450)
  t651 = extract<39:32>(v9450)
  t652 = extract<31:24>(v9450)
  t653 = extract<23:16>(v9450)
  t654 = extract<15:8>(v9450)
  t655 = extract<31:0>(v9465)
  t656 = (v9589 - v9596)
  t657 = extract<63:56>(v9782)
  t658 = extract<55:48>(v9782)
  t659 = extract<47:40>(v9782)
  t660 = extract<39:32>(v9782)
  t661 = extract<31:24>(v9782)
  t662 = extract<23:16>(v9782)
  t663 = extract<15:8>(v9782)
  t664 = extract<63:56>(v9875)
  t665 = extract<55:48>(v9875)
  t666 = extract<47:40>(v9875)
  t667 = extract<39:32>(v9875)
  t668 = extract<31:24>(v9875)
  t669 = extract<23:16>(v9875)
  t670 = extract<15:8>(v9875)
  t671 = extract<63:56>(v9939)
  t672 = extract<55:48>(v9939)
  t673 = extract<47:40>(v9939)
  t674 = extract<39:32>(v9939)
  t675 = extract<63:56>(v9883)
  t676 = extract<55:48>(v9883)
  t677 = extract<47:40>(v9883)
  t678 = extract<39:32>(v9883)
  t679 = extract<31:24>(v9883)
  t680 = extract<23:16>(v9883)
  t681 = extract<15:8>(v9883)
  t682 = extract<63:56>(v9975)
  t683 = extract<55:48>(v9975)
  t684 = extract<47:40>(v9975)
  t685 = extract<39:32>(v9975)
  t686 = extract<31:24>(v9975)
  t687 = extract<23:16>(v9975)
  t688 = extract<15:8>(v9975)
  t689 = extract<63:56>(v10023)
  t690 = extract<55:48>(v10023)
  t691 = extract<47:40>(v10023)
  t692 = extract<39:32>(v10023)
  t693 = extract<31:24>(v10023)
  t694 = extract<23:16>(v10023)
  t695 = extract<15:8>(v10023)
  t696 = extract<63:56>(v10173)
  t697 = extract<55:48>(v10173)
  t698 = extract<47:40>(v10173)
  t699 = extract<39:32>(v10173)
  t700 = extract<31:24>(v10173)
  t701 = extract<23:16>(v10173)
  t702 = extract<15:8>(v10173)
  t703 = extract<63:56>(v10316)
  t704 = extract<55:48>(v10316)
  t705 = extract<47:40>(v10316)
  t706 = extract<39:32>(v10316)
  t707 = extract<31:24>(v10316)
  t708 = extract<23:16>(v10316)
  t709 = extract<15:8>(v10316)
  t710 = extract<63:56>(v10349)
  t711 = extract<55:48>(v10349)
  t712 = extract<47:40>(v10349)
  t713 = extract<39:32>(v10349)
  t714 = extract<31:24>(v10349)
  t715 = extract<23:16>(v10349)
  t716 = extract<15:8>(v10349)
  t717 = (v9158 | 0x1)
  t718 = (v10368 | 0x1)
  t719 = (0x37 & v10383)
  t720 = extract<31:0>(v10401)
  t721 = (v10393 & 0x1)
  t722 = extract<63:56>(v10435)
  t723 = extract<55:48>(v10435)
  t724 = extract<47:40>(v10435)
  t725 = extract<39:32>(v10435)
  t726 = extract<31:24>(v10435)
  t727 = extract<23:16>(v10435)
  t728 = extract<15:8>(v10435)
  t729 = extract<63:56>(v10470)
  t730 = extract<55:48>(v10470)
  t731 = extract<47:40>(v10470)
  t732 = extract<39:32>(v10470)
  t733 = extract<31:24>(v10470)
  t734 = extract<23:16>(v10470)
  t735 = extract<15:8>(v10470)
  t736 = extract<63:56>(v10505)
  t737 = extract<55:48>(v10505)
  t738 = extract<47:40>(v10505)
  t739 = extract<39:32>(v10505)
  t740 = extract<31:24>(v10505)
  t741 = extract<23:16>(v10505)
  t742 = extract<15:8>(v10505)
  t743 = extract<63:56>(v10840)
  t744 = extract<55:48>(v10840)
  t745 = extract<47:40>(v10840)
  t746 = extract<39:32>(v10840)
  t747 = extract<31:24>(v10840)
  t748 = extract<23:16>(v10840)
  t749 = extract<15:8>(v10840)
  t750 = extract<63:56>(v10798)
  t751 = extract<55:48>(v10798)
  t752 = extract<47:40>(v10798)
  t753 = extract<39:32>(v10798)
  t754 = extract<31:24>(v10798)
  t755 = extract<23:16>(v10798)
  t756 = extract<15:8>(v10798)
  t757 = extract<63:56>(v10832)
  t758 = extract<55:48>(v10832)
  t759 = extract<47:40>(v10832)
  t760 = extract<39:32>(v10832)
  t761 = extract<31:24>(v10832)
  t762 = extract<23:16>(v10832)
  t763 = extract<15:8>(v10832)
  t764 = (v10990 & v10975)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18005972f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a51b96: mov rbp, rsp
    rbp = v2770;

    // 0x180a51ba0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180a51baf: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180a51bb7: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180a51bda: mov rax, rcx
    rax = v2792;

    // 0x180a51c07: mov r8, r9
    r8 = v2805;

    // 0x180a51c0a: xor r8, rdi
    r8 = v2867;

    // 0x180a51c11: mov rcx, r8
    rcx = v2878;

    // 0x180a51c18: mov rdx, r8
    rdx = v2878;

    // 0x180a51c37: mov r8, r9
    r8 = v2805;

    // 0x180a51c3a: mov r10, r9
    r10 = v2805;

    // 0x180a51c3d: xor r8, rdi
    r8 = v2922;

    // 0x180a51c44: mov rcx, r8
    rcx = v2935;

    // 0x180a51c4b: mov r9, r8
    r9 = v2935;

    // 0x180a51c76: mov r9, r10
    r9 = v2926;

    // 0x180a51c79: mov rbx, r10
    rbx = v2926;

    // 0x180a51c7c: xor r9, rdi
    r9 = v2991;

    // 0x180a51c83: mov rcx, r9
    rcx = v3004;

    // 0x180a51c8a: mov r10, r9
    r10 = v3004;

    // 0x180a51cbe: mov r9, rbx
    r9 = v2995;

    // 0x180a51cc1: mov r14, rbx
    r14 = v2995;

    // 0x180a51cc4: xor r9, r8
    r9 = v3076;

    // 0x180a51ccb: mov rcx, r9
    rcx = v3089;

    // 0x180a51cd2: mov r10, r9
    r10 = v3089;

    // 0x180a51cf3: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180a51cfb: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x180a51d23: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a51d2f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180a51d43: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180a51d4f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180a51d5e: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180a51e3d: mov r10, rsi
    r10 = v3480;

    // 0x180a51e85: mov rdi, r14
    rdi = v3080;

    // 0x180a51e88: xor rdi, rsi
    rdi = v3547;

    // 0x180a51e8f: mov rcx, rdi
    rcx = v3558;

    // 0x180a51e96: mov r8, rdi
    r8 = v3558;

    // 0x180a51e9d: shr r8, cl
    r8 = v3573;

    // 0x180a51ee7: mov r9, r11
    r9 = v2807;

    // 0x180a51ef8: mov r10, r14
    r10 = v3080;

    // 0x180a51efb: xor r10, r8
    r10 = v3673;

    // 0x180a51f02: mov rcx, r10
    rcx = v3684;

    // 0x180a51f09: mov rdi, r10
    rdi = v3684;

    // 0x180a51f1d: mov rax, r14
    rax = v3080;

    // 0x180a51f20: xor rax, r11
    rax = v3713;

    // 0x180a51f27: mov rcx, rax
    rcx = v3724;

    // 0x180a51f35: mov r12, rax
    r12 = v3724;

    // 0x180a51f5d: mov r11, rax
    r11 = v3795;

    // 0x180a51f6e: mov r8, r14
    r8 = v3080;

    // 0x180a51f71: xor r8, rax
    r8 = v3815;

    // 0x180a51f78: mov rcx, r8
    rcx = v3826;

    // 0x180a51f7f: mov r10, r8
    r10 = v3826;

    // 0x180a51f86: shr r10, cl
    r10 = v3841;

    // 0x180a51fb7: sub r12, rdx
    r12 = v3913;

    // 0x180a51fba: imul r12, rax
    r12 = v3915;

    // 0x180a51fbe: mov rax, r11
    rax = v3802;

    // 0x180a51fd1: mov r10, r14
    r10 = v3080;

    // 0x180a51fdb: xor r10, r8
    r10 = v3938;

    // 0x180a51fe2: mov rcx, r10
    rcx = v3960;

    // 0x180a51fe9: mov r11, r10
    r11 = v3960;

    // 0x180a52016: mov r10, rax
    r10 = v4041;

    // 0x180a52023: mov r8, r14
    r8 = v3080;

    // 0x180a52026: xor r8, rax
    r8 = v4045;

    // 0x180a5202d: mov rcx, r8
    rcx = v4056;

    // 0x180a52034: mov r11, r8
    r11 = v4056;

    // 0x180a5205d: add r12, rdx
    r12 = v3923;

    // 0x180a52060: mov rax, r11
    rax = v4116;

    // 0x180a52081: mov rdi, r9
    rdi = v3669;

    // 0x180a5208f: add r14, r12
    r14 = v4134;

    // 0x180a5209c: mov r10, rbx
    r10 = v3232;

    // 0x180a5209f: xor r10, rsi
    r10 = v4199;

    // 0x180a520a6: mov rcx, r10
    rcx = v4210;

    // 0x180a520ad: mov rdx, r10
    rdx = v4210;

    // 0x180a520c1: mov r9, rbx
    r9 = v3232;

    // 0x180a520c4: xor r9, rax
    r9 = v4239;

    // 0x180a520cb: mov rcx, r9
    rcx = v4250;

    // 0x180a520d2: mov r12, r9
    r12 = v4250;

    // 0x180a52104: mov r9, rbx
    r9 = v3232;

    // 0x180a52107: xor r9, rax
    r9 = v4317;

    // 0x180a5210e: mov rcx, r9
    rcx = v4328;

    // 0x180a52115: mov r10, r9
    r10 = v4328;

    // 0x180a52153: mov r11, rdi
    r11 = v4416;

    // 0x180a52167: mov r12, rbx
    r12 = v3232;

    // 0x180a5216a: xor r12, rax
    r12 = v4431;

    // 0x180a52171: mov rcx, r12
    rcx = v4442;

    // 0x180a52178: mov r9, r12
    r9 = v4442;

    // 0x180a52189: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3324;

    // 0x180a5218d: mov r10, qword ptr [rbp - 0x10]
    r10 = v3615;

    // 0x180a52195: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3528;

    // 0x180a521c6: mov r12, rcx
    r12 = v4542;

    // 0x180a521d7: xor rbx, rax
    rbx = v4562;

    // 0x180a521de: mov rcx, rbx
    rcx = v4571;

    // 0x180a521e5: mov rdi, rbx
    rdi = v4571;

    // 0x180a521f9: mov rax, rdi
    rax = v4611;

    // 0x180a521ff: sub rax, r11
    rax = v4620;

    // 0x180a52202: mov rsi, r11
    rsi = v4420;

    // 0x180a5221c: mov r10, qword ptr [rbp - 8]
    r10 = v3234;

    // 0x180a52220: mov r9, r10
    r9 = v4650;

    // 0x180a52223: xor r9, rax
    r9 = t1;

    // 0x180a52226: imul r9, rax
    r9 = t2;

    // 0x180a5222a: mov rcx, r9
    rcx = v4661;

    // 0x180a5222d: shr rcx, 0x3c
    rcx = t3;

    // 0x180a52231: mov rdx, r9
    rdx = v4661;

    // 0x180a52234: shr rdx, 0x20
    rdx = t4;

    // 0x180a52238: shr rdx, cl
    rdx = t5;

    // 0x180a5223b: xor rdx, r9
    rdx = t6;

    // 0x180a52248: mov r13, r10
    r13 = v4650;

    // 0x180a5224b: xor r13, rbx
    r13 = t7;

    // 0x180a5224e: imul r13, rbx
    r13 = t8;

    // 0x180a52252: mov rcx, r13
    rcx = v4708;

    // 0x180a52255: shr rcx, 0x3c
    rcx = t9;

    // 0x180a52259: mov r9, r13
    r9 = v4708;

    // 0x180a5225c: shr r9, 0x20
    r9 = t10;

    // 0x180a52260: shr r9, cl
    r9 = t11;

    // 0x180a52263: imul rdx, rax
    rdx = t12;

    // 0x180a52267: xor r9, r13
    r9 = t13;

    // 0x180a5226a: imul r9, rbx
    r9 = t14;

    // 0x180a5226e: xor r9, rdx
    r9 = t15;

    // 0x180a5227b: mov rbx, r10
    rbx = v4650;

    // 0x180a5227e: xor rbx, rax
    rbx = t16;

    // 0x180a52281: imul rbx, rax
    rbx = t17;

    // 0x180a52285: mov rcx, rbx
    rcx = v4770;

    // 0x180a52288: shr rcx, 0x3c
    rcx = t18;

    // 0x180a5228c: mov r13, rbx
    r13 = v4770;

    // 0x180a5228f: shr r13, 0x20
    r13 = t19;

    // 0x180a52293: shr r13, cl
    r13 = t20;

    // 0x180a522a0: xor rcx, r9
    rcx = t21;

    // 0x180a522a3: xor r13, rbx
    r13 = t22;

    // 0x180a522a6: imul r13, rax
    r13 = t23;

    // 0x180a522aa: xor r13, rdx
    r13 = t24;

    // 0x180a522b7: xor rbx, r13
    rbx = t25;

    // 0x180a522be: mov r11, qword ptr [rbp - 0x48]
    r11 = v3669;

    // 0x180a522cc: mov r12, rsi
    r12 = v4636;

    // 0x180a522cf: add r9, r14
    r9 = v4191;

    // 0x180a522eb: or rbx, rcx
    rbx = t26;

    // 0x180a522ee: sete r13b
    r13 = t27;

    // 0x180a522ff: mov rax, r10
    rax = v4650;

    // 0x180a52302: xor rax, rbx
    rax = t28;

    // 0x180a52305: imul rax, rbx
    rax = t29;

    // 0x180a52309: mov rcx, rax
    rcx = v4916;

    // 0x180a5230c: shr rcx, 0x3c
    rcx = t30;

    // 0x180a52310: mov r15, rax
    r15 = v4916;

    // 0x180a52313: shr r15, 0x20
    r15 = t31;

    // 0x180a52317: shr r15, cl
    r15 = t32;

    // 0x180a5231a: xor r15, rax
    r15 = t33;

    // 0x180a5231d: imul r15, rbx
    r15 = t34;

    // 0x180a52321: xor r15, rdx
    r15 = t35;

    // 0x180a52336: sete cl
    rcx = t36;

    // 0x180a5233f: mov r15, rcx
    r15 = v4979;

    // 0x180a5234c: mov rbx, r10
    rbx = v4650;

    // 0x180a5234f: xor rbx, rax
    rbx = t37;

    // 0x180a52352: imul rbx, rax
    rbx = t38;

    // 0x180a52356: mov rcx, rbx
    rcx = v4999;

    // 0x180a52359: shr rcx, 0x3c
    rcx = t39;

    // 0x180a5235d: mov r10, rbx
    r10 = v4999;

    // 0x180a52360: shr r10, 0x20
    r10 = t40;

    // 0x180a52364: shr r10, cl
    r10 = t41;

    // 0x180a52367: xor r10, rbx
    r10 = t42;

    // 0x180a5236a: imul r10, rax
    r10 = t43;

    // 0x180a5236e: xor r10, rdx
    r10 = t44;

    // 0x180a52375: mov rax, r10
    rax = v5039;

    // 0x180a52378: sub rax, r14
    rax = t45;

    // 0x180a5237b: sub rax, r12
    rax = v5059;

    // 0x180a5237e: sub rax, r8
    rax = v5067;

    // 0x180a52381: sub rax, rsi
    rax = v5075;

    // 0x180a5238e: add rcx, rax
    rcx = t46;

    // 0x180a52395: add r9, rsi
    r9 = v5101;

    // 0x180a523ad: add rax, rcx
    rax = v5119;

    // 0x180a523b4: mov rax, qword ptr [rbp - 0x68]
    rax = v4023;

    // 0x180a523c1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3219;

    // 0x180a523c5: sub rsi, qword ptr [rbp - 0x50]
    rsi = t47;

    // 0x180a523d4: setne bl
    rbx = t48;

    // 0x180a523e8: mov r14, qword ptr [rbp - 0x88]
    r14 = v4087;

    // 0x180a523fd: sub r11, rax
    r11 = v5218;

    // 0x180a52400: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4403;

    // 0x180a52408: add r11, rax
    r11 = v5214;

    // 0x180a5240b: sub rdi, r11
    rdi = v4611;

    // 0x180a5241b: mov r12, qword ptr [rbp - 0x10]
    r12 = v4542;

    // 0x180a52427: or r12, rdx
    r12 = v5228;

    // 0x180a52434: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3176;

    // 0x180a5243c: mov rax, qword ptr [rbp - 0x30]
    rax = v3895;

    // 0x180a52440: or rdi, rax
    rdi = v5292;

    // 0x180a5244d: add r10, r8
    r10 = v5301;

    // 0x180a52450: imul r10, rax
    r10 = v5303;

    // 0x180a52454: or rdi, r14
    rdi = v5294;

    // 0x180a5246f: or bl, r9b
    rbx = t48;

    // 0x180a52472: and bl, cl
    rbx = t49;

    // 0x180a52474: sub r8, rdx
    r8 = v5322;

    // 0x180a5248c: sub r8, rax
    r8 = v5369;

    // 0x180a5249c: mov r14, qword ptr [rbp - 0x18]
    r14 = v4872;

    // 0x180a524a8: or r14, r15
    r14 = v4986;

    // 0x180a524ab: mov rcx, rdi
    rcx = v5315;

    // 0x180a524ae: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2792;

    // 0x180a524b5: imul rcx, r9
    rcx = v5446;

    // 0x180a524d1: mov r15, rcx
    r15 = v5448;

    // 0x180a524df: or r12, r14
    r12 = v5437;

    // 0x180a524e5: or rbx, r12
    rbx = v5478;

    // 0x180a524ec: add rsi, qword ptr [rbp - 0x50]
    rsi = v3159;

    // 0x180a524f0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x180a524f7: mov r13, qword ptr [rbp - 8]
    r13 = v5142;

    // 0x180a5252e: add r15, rax
    r15 = v5551;

    // 0x180a52531: sub r9, rax
    r9 = v5563;

    // 0x180a52538: add r9, r15
    r9 = v5571;

    // 0x180a52542: mov r14, qword ptr [rbp - 0x98]
    r14 = v3080;

    // 0x180a52568: or rdi, r12
    rdi = v5315;

    // 0x180a5256b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3247;

    // 0x180a52572: add rsi, r9
    rsi = v5633;

    // 0x180a52575: imul rdi, rsi
    rdi = v5635;

    // 0x180a52579: add rdi, rcx
    rdi = v5643;

    // 0x180a52583: mov r12, rdx
    r12 = v5506;

    // 0x180a52590: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3669;

    // 0x180a525bd: mov rsi, r9
    rsi = v5633;

    // 0x180a525c0: imul esi, edx
    rsi = t50;

    // 0x180a525c3: xor rsi, rcx
    rsi = t51;

    // 0x180a525c6: mov rcx, r14
    rcx = v5610;

    // 0x180a525c9: sub rcx, rsi
    rcx = t52;

    // 0x180a525d0: add rcx, rsi
    rcx = v5720;

    // 0x180a525db: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3262;

    // 0x180a52603: add rdx, rcx
    rdx = v5786;

    // 0x180a5260e: mov rax, qword ptr [rbp - 0x20]
    rax = v5039;

    // 0x180a52612: sub rax, r11
    rax = v5813;

    // 0x180a52615: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5262;

    // 0x180a52619: sub rax, rdx
    rax = v5815;

    // 0x180a5261c: mov rcx, rax
    rcx = v5825;

    // 0x180a52629: add rax, rcx
    rax = t53;

    // 0x180a5262c: add r11, qword ptr [rbp - 0x58]
    r11 = v3146;

    // 0x180a52630: add r11, rdx
    r11 = v5845;

    // 0x180a52640: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4986;

    // 0x180a52648: add rcx, rax
    rcx = v5863;

    // 0x180a52653: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5422;

    // 0x180a52657: sub r8, rcx
    r8 = v5402;

    // 0x180a52672: add r10, qword ptr [rbp - 0x40]
    r10 = v5920;

    // 0x180a52676: add r10, qword ptr [rbp - 0x30]
    r10 = v5928;

    // 0x180a5267a: add r10, rcx
    r10 = v5936;

    // 0x180a5267d: add r10, r8
    r10 = v5944;

    // 0x180a52698: pop rbp
    rbp = v2057;

    // 0x1803c0d77: mov rsp, r12
    rsp = v5666;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v2048;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5498;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5647;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5741;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5794;

    // 0x180390143: pop rax
    rax = v6058;

    // 0x18039025e: pop rbx
    rbx = v6038;

    // 0x18039025f: pop rax
    rax = v6136;

    // 0x1803901b4: pop rax
    rax = v6263;

    // 0x180f6b575: mov rax, qword ptr [r12]
    rax = v6690;

    // 0x180c0c943: mov rbp, rsp
    rbp = v6783;

    // 0x180c0c94d: mov rax, qword ptr [r12]
    rax = v6723;

    // 0x180c0c958: mov rax, qword ptr [r12 + 8]
    rax = v6004;

    // 0x180c0c964: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v6026;

    // 0x180c0c96c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6744;

    // 0x180c0c979: lea rdx, [rsi + rax]
    rdx = t54;

    // 0x180c0c97d: shr rsi, 0x22
    rsi = t55;

    // 0x180c0c98b: and rdx, r9
    rdx = t56;

    // 0x180c0c991: adc esi, 0
    rsi = t57;

    // 0x180c0c994: shl rsi, 0x22
    rsi = t58;

    // 0x180c0c998: or rsi, rdx
    rsi = t59;

    // 0x180c0c9bd: seta dl
    rdx = t60;

    // 0x180c0c9c3: mov rax, qword ptr [r12 + 0x10]
    rax = v6122;

    // 0x180c0ca0e: sub rax, rsi
    rax = t61;

    // 0x180c0ca15: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6010;

    // 0x180c0ca21: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6247;

    // 0x180c0ca2d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6070;

    // 0x180c0ca39: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6020;

    // 0x180c0ca45: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v6030;

    // 0x180c0ca54: mov r10, qword ptr [r12 + 0xc0]
    r10 = v6411;

    // 0x180c0ca5c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6260;

    // 0x180c0ca6b: mov r8, qword ptr [r12 + 0xf8]
    r8 = v6040;

    // 0x180c0ca73: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6046;

    // 0x180c0ca82: mov rcx, qword ptr [r12 + 0x138]
    rcx = v6050;

    // 0x180c0ca91: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6424;

    // 0x180c0ca9d: mov rcx, qword ptr [r12 + 0x178]
    rcx = v6060;

    // 0x180c0cab0: mov rax, r10
    rax = v7090;

    // 0x180c0cab3: mov rsi, r9
    rsi = v6846;

    // 0x180c0cabd: mov r9, r10
    r9 = v7090;

    // 0x180c0cae0: mov r14, rdi
    r14 = v7148;

    // 0x180c0cae6: mov r15, rdi
    r15 = v7148;

    // 0x180c0cae9: lea r11, [rdi + r8]
    r11 = v7105;

    // 0x180c0caed: mov r13, rdi
    r13 = v7148;

    // 0x180c0caf4: mov rbx, r8
    rbx = v7105;

    // 0x180c0cb08: mov r12, qword ptr [rbp - 0x30]
    r12 = v6998;

    // 0x180c0cb14: mov rdi, rsi
    rdi = v7163;

    // 0x180c0cb1a: add r14, r14
    r14 = v7246;

    // 0x180c0cb1d: mov rdx, r11
    rdx = v7255;

    // 0x180c0cb2a: lea rax, [r11 + rcx]
    rax = t62;

    // 0x180c0cb2e: sub rax, r14
    rax = v7346;

    // 0x180c0cb31: shr rcx, 0x22
    rcx = t63;

    // 0x180c0cb46: sub r11, r14
    r11 = v7255;

    // 0x180c0cb49: add ebx, ecx
    rbx = t64;

    // 0x180c0cb4b: add ebx, r13d
    rbx = t64;

    // 0x180c0cb51: and rax, rdi
    rax = t65;

    // 0x180c0cb57: adc ebx, esi
    rbx = t66;

    // 0x180c0cb5c: sbb ebx, r8d
    rbx = t66;

    // 0x180c0cb5f: shl rbx, 0x22
    rbx = t67;

    // 0x180c0cb63: or rbx, rax
    rbx = t68;

    // 0x180c0cb8f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6833;

    // 0x180c0cbae: mov r11, r13
    r11 = v7564;

    // 0x180c0cbbf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7165;

    // 0x180c0cbd7: mov rax, r13
    rax = v7564;

    // 0x180c0cbe1: mov r15, r12
    r15 = v7292;

    // 0x180c0cc01: mov rax, r13
    rax = v7564;

    // 0x180c0cc0f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7038;

    // 0x180c0cc16: mov rax, rsi
    rax = v7742;

    // 0x180c0cc26: mov r12, rsi
    r12 = v7742;

    // 0x180c0cc3b: or r8, rcx
    r8 = v7755;

    // 0x180c0cc45: mov rcx, r13
    rcx = v7564;

    // 0x180c0cc6d: or rax, rcx
    rax = v7841;

    // 0x180c0cc70: mov r8, rax
    r8 = v7873;

    // 0x180c0cc86: mov rsi, r13
    rsi = v7564;

    // 0x180c0cca2: or r12, rcx
    r12 = v7897;

    // 0x180c0cca5: mov rax, r13
    rax = v7564;

    // 0x180c0ccc0: mov r13, qword ptr [rbp - 0x78]
    r13 = v7133;

    // 0x180c0ccc4: mov r10, r13
    r10 = v7986;

    // 0x180c0ccc7: xor r10, rax
    r10 = t69;

    // 0x180c0ccca: imul r10, rax
    r10 = t70;

    // 0x180c0ccce: mov rcx, r10
    rcx = v7997;

    // 0x180c0ccd1: shr rcx, 0x3c
    rcx = t71;

    // 0x180c0ccd5: mov r9, r10
    r9 = v7997;

    // 0x180c0ccd8: shr r9, 0x20
    r9 = t72;

    // 0x180c0ccdc: shr r9, cl
    r9 = t73;

    // 0x180c0cce9: mov r8, r13
    r8 = v7986;

    // 0x180c0ccec: xor r8, rsi
    r8 = t74;

    // 0x180c0ccef: imul r8, rsi
    r8 = t75;

    // 0x180c0ccf3: mov rcx, r8
    rcx = v8037;

    // 0x180c0ccf6: shr rcx, 0x3c
    rcx = t76;

    // 0x180c0ccfa: mov r15, r8
    r15 = v8037;

    // 0x180c0ccfd: shr r15, 0x20
    r15 = t77;

    // 0x180c0cd01: shr r15, cl
    r15 = t78;

    // 0x180c0cd04: xor r9, r10
    r9 = t79;

    // 0x180c0cd07: imul r9, rax
    r9 = t80;

    // 0x180c0cd0b: xor r15, r8
    r15 = t81;

    // 0x180c0cd0e: imul r15, rsi
    r15 = t82;

    // 0x180c0cd12: xor r15, r9
    r15 = t83;

    // 0x180c0cd1f: add r14, r15
    r14 = t84;

    // 0x180c0cd2c: mov rsi, r13
    rsi = v7986;

    // 0x180c0cd2f: xor rsi, rax
    rsi = t85;

    // 0x180c0cd32: imul rsi, rax
    rsi = t86;

    // 0x180c0cd36: mov rcx, rsi
    rcx = v8116;

    // 0x180c0cd39: shr rcx, 0x3c
    rcx = t87;

    // 0x180c0cd3d: mov r8, rsi
    r8 = v8116;

    // 0x180c0cd40: shr r8, 0x20
    r8 = t88;

    // 0x180c0cd44: shr r8, cl
    r8 = t89;

    // 0x180c0cd47: xor r8, rsi
    r8 = t90;

    // 0x180c0cd4a: imul r8, rax
    r8 = t91;

    // 0x180c0cd4e: xor r8, r9
    r8 = t92;

    // 0x180c0cd5b: xor rax, r8
    rax = t93;

    // 0x180c0cd68: mov r8, r13
    r8 = v7986;

    // 0x180c0cd6b: xor r8, rsi
    r8 = t94;

    // 0x180c0cd6e: imul r8, rsi
    r8 = t95;

    // 0x180c0cd72: mov rcx, r8
    rcx = v8183;

    // 0x180c0cd75: shr rcx, 0x3c
    rcx = t96;

    // 0x180c0cd79: mov r10, r8
    r10 = v8183;

    // 0x180c0cd7c: shr r10, 0x20
    r10 = t97;

    // 0x180c0cd80: shr r10, cl
    r10 = t98;

    // 0x180c0cd83: xor r10, r8
    r10 = t99;

    // 0x180c0cd86: imul r10, rsi
    r10 = t100;

    // 0x180c0cd8a: xor r10, r9
    r10 = t101;

    // 0x180c0cd97: xor rcx, r10
    rcx = t102;

    // 0x180c0cd9d: or rcx, rax
    rcx = t103;

    // 0x180c0cda0: sete r10b
    r10 = t104;

    // 0x180c0cdae: mov rsi, r13
    rsi = v7986;

    // 0x180c0cdb1: xor rsi, rax
    rsi = t105;

    // 0x180c0cdb4: imul rsi, rax
    rsi = t106;

    // 0x180c0cdb8: mov rcx, rsi
    rcx = v8266;

    // 0x180c0cdbb: shr rcx, 0x3c
    rcx = t107;

    // 0x180c0cdbf: mov r8, rsi
    r8 = v8266;

    // 0x180c0cdc2: shr r8, 0x20
    r8 = t108;

    // 0x180c0cdc6: shr r8, cl
    r8 = t109;

    // 0x180c0cdc9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7226;

    // 0x180c0cdcd: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7294;

    // 0x180c0cdd5: xor r8, rsi
    r8 = t110;

    // 0x180c0cdd8: imul r8, rax
    r8 = t111;

    // 0x180c0cddc: xor r8, r9
    r8 = t112;

    // 0x180c0cdf1: sete al
    rax = t113;

    // 0x180c0cdf4: and eax, r10d
    rax = t114;

    // 0x180c0cdfb: imul r14, rax
    r14 = t115;

    // 0x180c0ce1c: mov r15, qword ptr [rbp - 0x28]
    r15 = v6927;

    // 0x180c0ce20: mov rdi, r15
    rdi = v8386;

    // 0x180c0ce2a: mov rcx, rdi
    rcx = v8397;

    // 0x180c0ce31: mov r8, rdi
    r8 = v8397;

    // 0x180c0ce48: mov r10, r15
    r10 = v8386;

    // 0x180c0ce52: mov rcx, r10
    rcx = v8444;

    // 0x180c0ce59: mov rdi, r10
    rdi = v8444;

    // 0x180c0ce60: shr rdi, cl
    rdi = v8459;

    // 0x180c0ce7b: mov r9, r15
    r9 = v8386;

    // 0x180c0ce85: mov rcx, r9
    rcx = v8506;

    // 0x180c0ce8c: mov r10, r9
    r10 = v8506;

    // 0x180c0cec7: mov r8, r15
    r8 = v8386;

    // 0x180c0ced1: mov rcx, r8
    rcx = v8589;

    // 0x180c0ced8: mov r10, r8
    r10 = v8589;

    // 0x180c0cefb: mov r10, rdx
    r10 = v7534;

    // 0x180c0cf0e: sub r8, r14
    r8 = t116;

    // 0x180c0cf11: imul r8, rcx
    r8 = v8669;

    // 0x180c0cf1d: mov r9, rcx
    r9 = v8695;

    // 0x180c0cf31: mov rcx, r15
    rcx = v8708;

    // 0x180c0cf38: mov rbx, r15
    rbx = v8708;

    // 0x180c0cf42: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7514;

    // 0x180c0cf49: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7545;

    // 0x180c0cf66: add r8, r14
    r8 = t117;

    // 0x180c0cf69: mov rax, rbx
    rax = v8781;

    // 0x180c0cf6c: sub rax, r8
    rax = t118;

    // 0x180c0cf79: add r14, rax
    r14 = t119;

    // 0x180c0cf80: add r14, r8
    r14 = v8799;

    // 0x180c0cf8d: mov r9, qword ptr [rbp - 0x80]
    r9 = v7064;

    // 0x180c0cf91: mov rsi, r9
    rsi = v8841;

    // 0x180c0cf94: xor rsi, rdx
    rsi = t120;

    // 0x180c0cf97: imul rsi, rdx
    rsi = t121;

    // 0x180c0cf9b: mov rcx, rsi
    rcx = v8852;

    // 0x180c0cf9e: shr rcx, 0x3c
    rcx = t122;

    // 0x180c0cfa2: mov rax, rsi
    rax = v8852;

    // 0x180c0cfa5: shr rax, 0x20
    rax = t123;

    // 0x180c0cfa9: shr rax, cl
    rax = t124;

    // 0x180c0cfb6: mov r8, r9
    r8 = v8841;

    // 0x180c0cfb9: mov r11, r9
    r11 = v8841;

    // 0x180c0cfbc: xor r8, rdi
    r8 = t125;

    // 0x180c0cfbf: imul r8, rdi
    r8 = t126;

    // 0x180c0cfc3: mov rcx, r8
    rcx = v8894;

    // 0x180c0cfc6: shr rcx, 0x3c
    rcx = t127;

    // 0x180c0cfca: mov r9, r8
    r9 = v8894;

    // 0x180c0cfcd: shr r9, 0x20
    r9 = t128;

    // 0x180c0cfd1: shr r9, cl
    r9 = t129;

    // 0x180c0cfd4: xor rax, rsi
    rax = t130;

    // 0x180c0cfd7: imul rax, rdx
    rax = t131;

    // 0x180c0cfdb: xor r9, r8
    r9 = t132;

    // 0x180c0cfde: imul r9, rdi
    r9 = t133;

    // 0x180c0cfe2: xor r9, rax
    r9 = t134;

    // 0x180c0cfef: xor rdx, r9
    rdx = t135;

    // 0x180c0cffc: mov rdi, r11
    rdi = v8885;

    // 0x180c0cfff: xor rdi, rsi
    rdi = t136;

    // 0x180c0d002: imul rdi, rsi
    rdi = t137;

    // 0x180c0d006: mov rcx, rdi
    rcx = v8972;

    // 0x180c0d009: shr rcx, 0x3c
    rcx = t138;

    // 0x180c0d00d: mov r8, rdi
    r8 = v8972;

    // 0x180c0d010: shr r8, 0x20
    r8 = t139;

    // 0x180c0d014: shr r8, cl
    r8 = t140;

    // 0x180c0d017: xor r8, rdi
    r8 = t141;

    // 0x180c0d01a: imul r8, rsi
    r8 = t142;

    // 0x180c0d01e: xor r8, rax
    r8 = t143;

    // 0x180c0d02b: xor rsi, r8
    rsi = t144;

    // 0x180c0d038: mov r8, r11
    r8 = v8885;

    // 0x180c0d03b: xor r8, rdi
    r8 = t145;

    // 0x180c0d03e: imul r8, rdi
    r8 = t146;

    // 0x180c0d042: mov rcx, r8
    rcx = v9039;

    // 0x180c0d045: shr rcx, 0x3c
    rcx = t147;

    // 0x180c0d049: mov r9, r8
    r9 = v9039;

    // 0x180c0d04c: shr r9, 0x20
    r9 = t148;

    // 0x180c0d050: shr r9, cl
    r9 = t149;

    // 0x180c0d053: or rsi, rdx
    rsi = t150;

    // 0x180c0d056: xor r9, r8
    r9 = t151;

    // 0x180c0d059: imul r9, rdi
    r9 = t152;

    // 0x180c0d05d: xor r9, rax
    r9 = t153;

    // 0x180c0d06a: xor rcx, r9
    rcx = t154;

    // 0x180c0d082: sub r15, r14
    r15 = t155;

    // 0x180c0d08d: imul r15, rdi
    r15 = v9122;

    // 0x180c0d091: or rcx, rsi
    rcx = t156;

    // 0x180c0d099: sete cl
    rcx = t157;

    // 0x180c0d09c: and ecx, edx
    rcx = t158;

    // 0x180c0d09e: mov r9, rcx
    r9 = v9159;

    // 0x180c0d0b2: mov rsi, r11
    rsi = v8885;

    // 0x180c0d0b5: xor rsi, rdx
    rsi = t159;

    // 0x180c0d0b8: imul rsi, rdx
    rsi = t160;

    // 0x180c0d0bc: mov rcx, rsi
    rcx = v9190;

    // 0x180c0d0bf: shr rcx, 0x3c
    rcx = t161;

    // 0x180c0d0c3: mov rdi, rsi
    rdi = v9190;

    // 0x180c0d0c6: shr rdi, 0x20
    rdi = t162;

    // 0x180c0d0ca: shr rdi, cl
    rdi = t163;

    // 0x180c0d0cd: xor rdi, rsi
    rdi = t164;

    // 0x180c0d0d0: imul rdi, rdx
    rdi = t165;

    // 0x180c0d0d4: xor rdi, rax
    rdi = t166;

    // 0x180c0d0d7: sub rdi, r14
    rdi = t167;

    // 0x180c0d0da: sub rdi, r15
    rdi = t168;

    // 0x180c0d0e7: add r11, rdi
    r11 = t169;

    // 0x180c0d0f4: mov rsi, r13
    rsi = v7986;

    // 0x180c0d0f7: xor rsi, rdx
    rsi = t170;

    // 0x180c0d0fa: imul rsi, rdx
    rsi = t171;

    // 0x180c0d0fe: mov rcx, rsi
    rcx = v9274;

    // 0x180c0d101: shr rcx, 0x3c
    rcx = t172;

    // 0x180c0d105: mov rax, rsi
    rax = v9274;

    // 0x180c0d108: shr rax, 0x20
    rax = t173;

    // 0x180c0d10c: shr rax, cl
    rax = t174;

    // 0x180c0d10f: xor rax, rsi
    rax = t175;

    // 0x180c0d11c: mov r8, r13
    r8 = v7986;

    // 0x180c0d11f: xor r8, rdi
    r8 = t176;

    // 0x180c0d122: imul r8, rdi
    r8 = t177;

    // 0x180c0d126: mov rcx, r8
    rcx = v9321;

    // 0x180c0d129: shr rcx, 0x3c
    rcx = t178;

    // 0x180c0d12d: mov rsi, r8
    rsi = v9321;

    // 0x180c0d130: shr rsi, 0x20
    rsi = t179;

    // 0x180c0d134: shr rsi, cl
    rsi = t180;

    // 0x180c0d137: imul rax, rdx
    rax = t181;

    // 0x180c0d13b: xor rsi, r8
    rsi = t182;

    // 0x180c0d13e: imul rsi, rdi
    rsi = t183;

    // 0x180c0d142: xor rsi, rax
    rsi = t184;

    // 0x180c0d14f: mov rdi, r13
    rdi = v7986;

    // 0x180c0d152: xor rdi, rdx
    rdi = t185;

    // 0x180c0d155: imul rdi, rdx
    rdi = t186;

    // 0x180c0d159: mov rcx, rdi
    rcx = v9383;

    // 0x180c0d15c: shr rcx, 0x3c
    rcx = t187;

    // 0x180c0d160: mov r8, rdi
    r8 = v9383;

    // 0x180c0d163: shr r8, 0x20
    r8 = t188;

    // 0x180c0d167: shr r8, cl
    r8 = t189;

    // 0x180c0d174: xor rcx, rsi
    rcx = t190;

    // 0x180c0d177: xor r8, rdi
    r8 = t191;

    // 0x180c0d17a: imul r8, rdx
    r8 = t192;

    // 0x180c0d17e: xor r8, rax
    r8 = t193;

    // 0x180c0d18b: xor rdx, r8
    rdx = t194;

    // 0x180c0d18e: mov rsi, r11
    rsi = v9255;

    // 0x180c0d191: imul rsi, r9
    rsi = t195;

    // 0x180c0d19c: mov r11b, byte ptr [rbp - 0x60]
    r11 = t196;

    // 0x180c0d1a0: mov ebx, r11d
    rbx = t197;

    // 0x180c0d1a3: and bl, r10b
    rbx = t198;

    // 0x180c0d1a6: lea r9, [r15 + rsi]
    r9 = t199;

    // 0x180c0d1aa: add r9, r14
    r9 = t200;

    // 0x180c0d1b7: sub r8, r9
    r8 = t201;

    // 0x180c0d1ba: add r8, 0x4aa4c
    r8 = t202;

    // 0x180c0d1d0: or rdx, rcx
    rdx = t203;

    // 0x180c0d1d3: sete sil
    rsi = t204;

    // 0x180c0d1e1: mov rdi, r13
    rdi = v7986;

    // 0x180c0d1e4: xor rdi, rdx
    rdi = t205;

    // 0x180c0d1e7: imul rdi, rdx
    rdi = t206;

    // 0x180c0d1eb: mov rcx, rdi
    rcx = v9542;

    // 0x180c0d1ee: shr rcx, 0x3c
    rcx = t207;

    // 0x180c0d1f2: mov rbx, rdi
    rbx = v9542;

    // 0x180c0d1f5: shr rbx, 0x20
    rbx = t208;

    // 0x180c0d1f9: shr rbx, cl
    rbx = t209;

    // 0x180c0d1fc: xor rbx, rdi
    rbx = t210;

    // 0x180c0d1ff: imul rbx, rdx
    rbx = t211;

    // 0x180c0d203: and sil, r11b
    rsi = t212;

    // 0x180c0d206: xor rbx, rax
    rbx = t213;

    // 0x180c0d216: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7616;

    // 0x180c0d21a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7644;

    // 0x180c0d226: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7699;

    // 0x180c0d22a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7727;

    // 0x180c0d236: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7796;

    // 0x180c0d23d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7824;

    // 0x180c0d248: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7873;

    // 0x180c0d24f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7914;

    // 0x180c0d25e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7969;

    // 0x180c0d26e: sete dil
    rdi = t214;

    // 0x180c0d278: mov r11, rdi
    r11 = v9673;

    // 0x180c0d285: xor r13, rdi
    r13 = t215;

    // 0x180c0d288: imul r13, rdi
    r13 = t216;

    // 0x180c0d28c: mov rcx, r13
    rcx = v9691;

    // 0x180c0d28f: shr rcx, 0x3c
    rcx = t217;

    // 0x180c0d293: mov rsi, r13
    rsi = v9691;

    // 0x180c0d296: shr rsi, 0x20
    rsi = t218;

    // 0x180c0d29a: shr rsi, cl
    rsi = t219;

    // 0x180c0d29d: xor rsi, r13
    rsi = t220;

    // 0x180c0d2a0: imul rsi, rdi
    rsi = t221;

    // 0x180c0d2a4: xor rsi, rax
    rsi = t222;

    // 0x180c0d2b1: mov rax, qword ptr [rbp - 0x18]
    rax = v6833;

    // 0x180c0d2bc: mov r12, qword ptr [rbp - 0x98]
    r12 = v6805;

    // 0x180c0d2c3: mov rcx, r12
    rcx = v9760;

    // 0x180c0d2d6: add rdi, rsi
    rdi = t223;

    // 0x180c0d2dd: sub rsi, r14
    rsi = t224;

    // 0x180c0d2e0: sub rsi, r15
    rsi = t225;

    // 0x180c0d2e3: sub rsi, qword ptr [rbp - 0xb0]
    rsi = t226;

    // 0x180c0d2ea: sub rsi, r8
    rsi = v9817;

    // 0x180c0d2f7: add r14, rsi
    r14 = t227;

    // 0x180c0d2fa: add r9, r12
    r9 = t228;

    // 0x180c0d2fd: add r9, r8
    r9 = v9843;

    // 0x180c0d30a: add rcx, r9
    rcx = t229;

    // 0x180c0d30d: mov rdi, r11
    rdi = v9680;

    // 0x180c0d314: add rcx, r14
    rcx = v9861;

    // 0x180c0d317: mov r12, rcx
    r12 = v9875;

    // 0x180c0d32f: or r8, qword ptr [rbp - 0x100]
    r8 = v6978;

    // 0x180c0d336: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6818;

    // 0x180c0d33d: mov rax, qword ptr [rbp - 0x50]
    rax = v9627;

    // 0x180c0d341: sub rcx, rax
    rcx = v9923;

    // 0x180c0d344: mov r11, qword ptr [rbp - 0xb8]
    r11 = v9159;

    // 0x180c0d34b: mov rsi, r11
    rsi = v9935;

    // 0x180c0d34e: or rsi, r10
    rsi = v9937;

    // 0x180c0d355: or r8, rdi
    r8 = v9869;

    // 0x180c0d358: or r8, rsi
    r8 = v9939;

    // 0x180c0d35b: imul rcx, r8
    rcx = t230;

    // 0x180c0d35f: add rcx, rax
    rcx = v9971;

    // 0x180c0d362: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6686;

    // 0x180c0d370: mov rax, qword ptr [rbp - 0x108]
    rax = v7025;

    // 0x180c0d377: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7107;

    // 0x180c0d37e: sub rax, rsi
    rax = t231;

    // 0x180c0d381: imul rax, r8
    rax = t232;

    // 0x180c0d385: add rax, rsi
    rax = t233;

    // 0x180c0d38c: mov r15, qword ptr [rbp - 0x110]
    r15 = v7077;

    // 0x180c0d393: mov r14, qword ptr [rbp - 0x118]
    r14 = v7051;

    // 0x180c0d39a: sub r14, r15
    r14 = t234;

    // 0x180c0d39d: mov r13, qword ptr [rbp - 0x30]
    r13 = v8649;

    // 0x180c0d3a1: or r13, qword ptr [rbp - 0x28]
    r13 = v10054;

    // 0x180c0d3a5: mov r12, r13
    r12 = v10056;

    // 0x180c0d3a8: imul r12, r14
    r12 = v10046;

    // 0x180c0d3ac: sub rdx, r15
    rdx = t235;

    // 0x180c0d3af: sub rdx, r12
    rdx = t236;

    // 0x180c0d3b2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9130;

    // 0x180c0d3b6: imul rdx, rcx
    rdx = v10077;

    // 0x180c0d3ba: add rdx, r12
    rdx = t237;

    // 0x180c0d3bd: sub r14, rdx
    r14 = t238;

    // 0x180c0d3c0: mov rax, r14
    rax = v10099;

    // 0x180c0d3c3: imul rax, r11
    rax = t239;

    // 0x180c0d3c7: lea r12, [rdx + r15]
    r12 = t240;

    // 0x180c0d3cb: add r12, rax
    r12 = t241;

    // 0x180c0d3ce: add rdx, rax
    rdx = t242;

    // 0x180c0d3d1: sub r14, rax
    r14 = t243;

    // 0x180c0d3d4: neg rdx
    rdx = t244;

    // 0x180c0d3d7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9505;

    // 0x180c0d3e2: add r12, rdx
    r12 = v10115;

    // 0x180c0d3e5: sub r14, rdx
    r14 = v10131;

    // 0x180c0d3ec: add r14, r12
    r14 = v10153;

    // 0x180c0d3f3: mov r14, qword ptr [rbp - 0x80]
    r14 = v7064;

    // 0x180c0d3f7: mov r12, qword ptr [rbp - 0x120]
    r12 = v7092;

    // 0x180c0d3fe: sub r14, r12
    r14 = t245;

    // 0x180c0d401: mov rdx, r13
    rdx = v10056;

    // 0x180c0d404: imul rdx, r14
    rdx = v10196;

    // 0x180c0d408: sub rbx, r12
    rbx = t246;

    // 0x180c0d40b: sub rbx, rdx
    rbx = t247;

    // 0x180c0d40e: imul rbx, rcx
    rbx = v10218;

    // 0x180c0d412: add rbx, rdx
    rbx = t248;

    // 0x180c0d415: add r12, rbx
    r12 = t249;

    // 0x180c0d418: sub r14, rbx
    r14 = t250;

    // 0x180c0d41b: mov rdx, r14
    rdx = v10246;

    // 0x180c0d41e: imul rdx, r11
    rdx = t251;

    // 0x180c0d422: add rbx, rdx
    rbx = t252;

    // 0x180c0d425: neg rbx
    rbx = t253;

    // 0x180c0d42c: add r12, rdx
    r12 = t254;

    // 0x180c0d42f: sub r14, rdx
    r14 = t255;

    // 0x180c0d432: add r12, rbx
    r12 = v10280;

    // 0x180c0d435: sub r14, rbx
    r14 = v10288;

    // 0x180c0d43c: add r14, r12
    r14 = v10296;

    // 0x180c0d446: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9650;

    // 0x180c0d44a: sub r15, rcx
    r15 = v10042;

    // 0x180c0d44d: imul r15, r8
    r15 = t256;

    // 0x180c0d451: add r15, rcx
    r15 = v10345;

    // 0x180c0d45b: or r11d, dword ptr [rbp - 0x6c]
    r11 = t257;

    // 0x180c0d463: or r11d, r13d
    r11 = t258;

    // 0x180c0d46a: and edx, r11d
    rdx = t259;

    // 0x180c0d46d: mov rax, qword ptr [rbp - 0x78]
    rax = v7133;

    // 0x180c0d471: mov r9d, eax
    r9 = t260;

    // 0x180c0d474: mov rbx, qword ptr [rbp - 0x128]
    rbx = v7120;

    // 0x180c0d47b: sub rbx, r9
    rbx = t261;

    // 0x180c0d47e: and edx, 1
    rdx = t262;

    // 0x180c0d481: or edx, edi
    rdx = t262;

    // 0x180c0d483: imul rdx, rbx
    rdx = t263;

    // 0x180c0d487: add rdx, r9
    rdx = t264;

    // 0x180c0d491: mov rdx, rax
    rdx = v10401;

    // 0x180c0d494: mov rax, qword ptr [rbp - 0x88]
    rax = v7514;

    // 0x180c0d49b: sub rdx, rax
    rdx = t265;

    // 0x180c0d49e: imul rdx, r8
    rdx = t266;

    // 0x180c0d4a2: add rdx, rax
    rdx = t267;

    // 0x180c0d4ac: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7146;

    // 0x180c0d4b3: mov rax, qword ptr [rbp - 0x60]
    rax = v9610;

    // 0x180c0d4b7: sub rdx, rax
    rdx = v10489;

    // 0x180c0d4ba: imul rdx, r8
    rdx = t268;

    // 0x180c0d4be: add rdx, rax
    rdx = v10501;

    // 0x180c0d4d6: mov rax, qword ptr [rbp - 0x38]
    rax = v9782;

    // 0x180c0d4de: mov rbx, rdi
    rbx = v9869;

    // 0x180c0d4e1: add rdx, rax
    rdx = v10526;

    // 0x180c0d4fe: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6805;

    // 0x180c0d505: mov r9, qword ptr [rbp - 0x90]
    r9 = v7038;

    // 0x180c0d51c: add rdx, rax
    rdx = v10589;

    // 0x180c0d526: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8343;

    // 0x180c0d52a: mov rax, rsi
    rax = v10616;

    // 0x180c0d537: imul rsi, rcx
    rsi = t269;

    // 0x180c0d545: add rdx, rsi
    rdx = t270;

    // 0x180c0d548: imul rdx, r13
    rdx = v10628;

    // 0x180c0d54c: sub rsi, rdx
    rsi = t271;

    // 0x180c0d559: add rdi, rsi
    rdi = t272;

    // 0x180c0d55c: imul rdi, qword ptr [rbp - 0x20]
    rdi = v10650;

    // 0x180c0d56b: imul rax, r8
    rax = t273;

    // 0x180c0d56f: sub rsi, rdi
    rsi = t274;

    // 0x180c0d572: add r8, rsi
    r8 = t275;

    // 0x180c0d575: imul r8, qword ptr [rbp - 0x18]
    r8 = t276;

    // 0x180c0d57a: sub rsi, r8
    rsi = t277;

    // 0x180c0d57d: mov r11, rsi
    r11 = v10688;

    // 0x180c0d58a: add rsi, r11
    rsi = t278;

    // 0x180c0d591: add rax, r9
    rax = t279;

    // 0x180c0d594: add rax, rdx
    rax = t280;

    // 0x180c0d597: add rax, rdi
    rax = t281;

    // 0x180c0d59a: add rax, r8
    rax = t282;

    // 0x180c0d59d: add rax, rsi
    rax = v10736;

    // 0x180c0d5aa: add rdx, rax
    rdx = t283;

    // 0x180c0d5ad: add rdx, qword ptr [rbp - 0x48]
    rdx = t284;

    // 0x180c0d5b1: mov r12, r10
    r12 = v9983;

    // 0x180c0d5bb: pop rbp
    rbp = v6060;

    // 0x1803ba2bb: mov rsp, r12
    rsp = v10770;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9975;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10023;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10173;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10316;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6071;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6026;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10349;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6032;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6260;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6040;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6046;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10435;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10470;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10505;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6064;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v10814;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10812;

    // 0x18000fb89: mov rdx, r8
    rdx = v10804;

    // 0x18000fb8c: imul rdx, rax
    rdx = t285;

    // 0x18000fb90: mov r10, rdx
    r10 = v10920;

    // 0x18000fb93: shr r10, 0x20
    r10 = t286;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10920;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t287;

    // 0x18000fb9e: shr r10, cl
    r10 = t288;

    // 0x18000fba1: xor r10, rdx
    r10 = t289;

    // 0x18000fba4: imul r10, rax
    r10 = t290;

    // 0x18000fba8: xor r10, r8
    r10 = t291;

    // 0x18000fbb5: imul rax, r10
    rax = t292;

    // 0x18000fbc3: xor rcx, rax
    rcx = t293;

    // 0x18000fbd0: imul rax, r10
    rax = t294;

    // 0x18000fbde: xor r8, rax
    r8 = t295;

    // 0x18000fbeb: imul rax, r10
    rax = t296;

    // 0x18000fbf9: xor rsi, rax
    rsi = t297;

    // 0x18000fbfc: mov r10, rcx
    r10 = v10975;

    // 0x18000fc04: mov rax, r10
    rax = v11012;

    // 0x18000fc07: mul r9
    rax = t298;
    rdx = t299;

    // 0x18000fc0a: div r11
    rax = t300;
    rdx = t301;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t309;
    *(uint8_t*)0x7fff001fee7e = t310;
    *(uint8_t*)0x7fff001fee7d = t311;
    *(uint8_t*)0x7fff001fee7c = t312;
    *(uint8_t*)0x7fff001fee7b = t313;
    *(uint8_t*)0x7fff001fee7a = t314;
    *(uint8_t*)0x7fff001fee79 = t315;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t323;
    *(uint8_t*)0x7fff001feebe = t324;
    *(uint8_t*)0x7fff001feebd = t325;
    *(uint8_t*)0x7fff001feebc = t326;
    *(uint8_t*)0x7fff001feebb = t327;
    *(uint8_t*)0x7fff001feeba = t328;
    *(uint8_t*)0x7fff001feeb9 = t329;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t330;
    *(uint8_t*)0x7fff001feec6 = t331;
    *(uint8_t*)0x7fff001feec5 = t332;
    *(uint8_t*)0x7fff001feec4 = t333;
    *(uint8_t*)0x7fff001feec3 = t334;
    *(uint8_t*)0x7fff001feec2 = t335;
    *(uint8_t*)0x7fff001feec1 = t336;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t337;
    *(uint8_t*)0x7fff001feee6 = t338;
    *(uint8_t*)0x7fff001feee5 = t339;
    *(uint8_t*)0x7fff001feee4 = t340;
    *(uint8_t*)0x7fff001feee3 = t341;
    *(uint8_t*)0x7fff001feee2 = t342;
    *(uint8_t*)0x7fff001feee1 = t343;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t344;
    *(uint8_t*)0x7fff001feefe = t345;
    *(uint8_t*)0x7fff001feefd = t346;
    *(uint8_t*)0x7fff001feefc = t347;
    *(uint8_t*)0x7fff001feefb = t348;
    *(uint8_t*)0x7fff001feefa = t349;
    *(uint8_t*)0x7fff001feef9 = t350;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t351;
    *(uint8_t*)0x7fff001fef0e = t352;
    *(uint8_t*)0x7fff001fef0d = t353;
    *(uint8_t*)0x7fff001fef0c = t354;
    *(uint8_t*)0x7fff001fef0b = t355;
    *(uint8_t*)0x7fff001fef0a = t356;
    *(uint8_t*)0x7fff001fef09 = t357;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t358;
    *(uint8_t*)0x7fff001fef36 = t359;
    *(uint8_t*)0x7fff001fef35 = t360;
    *(uint8_t*)0x7fff001fef34 = t361;
    *(uint8_t*)0x7fff001fef33 = t362;
    *(uint8_t*)0x7fff001fef32 = t363;
    *(uint8_t*)0x7fff001fef31 = t364;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t365;
    *(uint8_t*)0x7fff001fef66 = t366;
    *(uint8_t*)0x7fff001fef65 = t367;
    *(uint8_t*)0x7fff001fef64 = t368;
    *(uint8_t*)0x7fff001fef63 = t369;
    *(uint8_t*)0x7fff001fef62 = t370;
    *(uint8_t*)0x7fff001fef61 = t371;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t372;
    *(uint8_t*)0x7fff001fef7e = t373;
    *(uint8_t*)0x7fff001fef7d = t374;
    *(uint8_t*)0x7fff001fef7c = t375;
    *(uint8_t*)0x7fff001fef7b = t376;
    *(uint8_t*)0x7fff001fef7a = t377;
    *(uint8_t*)0x7fff001fef79 = t378;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t379;
    *(uint8_t*)0x7fff001fefbe = t380;
    *(uint8_t*)0x7fff001fefbd = t381;
    *(uint8_t*)0x7fff001fefbc = t382;
    *(uint8_t*)0x7fff001fefbb = t383;
    *(uint8_t*)0x7fff001fefba = t384;
    *(uint8_t*)0x7fff001fefb9 = t385;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180394c91: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180059740: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180059751: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a51b95: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a51ba8: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x180a51bcc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7703c30fe4e2feea;

    // 0x180a51cf0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd7f142be487d3e84;

    // 0x180a51cf7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3146;

    // 0x180a51d00: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t386;
    *(uint8_t*)0x7fff001fede6 = t387;
    *(uint8_t*)0x7fff001fede5 = t388;
    *(uint8_t*)0x7fff001fede4 = t389;
    *(uint8_t*)0x7fff001fede3 = t390;
    *(uint8_t*)0x7fff001fede2 = t391;
    *(uint8_t*)0x7fff001fede1 = t392;
    *(uint64_t*)0x7fff001fede0 = v3159;

    // 0x180a51d1f: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3176;

    // 0x180a51d28: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3200;

    // 0x180a51d37: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t393;
    *(uint8_t*)0x7fff001fedfe = t394;
    *(uint8_t*)0x7fff001fedfd = t395;
    *(uint8_t*)0x7fff001fedfc = t396;
    *(uint8_t*)0x7fff001fedfb = t397;
    *(uint8_t*)0x7fff001fedfa = t398;
    *(uint8_t*)0x7fff001fedf9 = t399;
    *(uint64_t*)0x7fff001fedf8 = v3219;

    // 0x180a51d4b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t400;
    *(uint8_t*)0x7fff001fee2e = t401;
    *(uint8_t*)0x7fff001fee2d = t402;
    *(uint8_t*)0x7fff001fee2c = t403;
    *(uint8_t*)0x7fff001fee2b = t404;
    *(uint8_t*)0x7fff001fee2a = t405;
    *(uint8_t*)0x7fff001fee29 = t406;
    *(uint64_t*)0x7fff001fee28 = v3234;

    // 0x180a51d57: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t407;
    *(uint8_t*)0x7fff001fed8e = t408;
    *(uint8_t*)0x7fff001fed8d = t409;
    *(uint8_t*)0x7fff001fed8c = t410;
    *(uint8_t*)0x7fff001fed8b = t411;
    *(uint8_t*)0x7fff001fed8a = t412;
    *(uint8_t*)0x7fff001fed89 = t413;
    *(uint64_t*)0x7fff001fed88 = v3247;

    // 0x180a51d6e: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3262;

    // 0x180a51d75: mov qword ptr [rsi + r13], rcx
    *(uint8_t*)0x7fff001fed6f = t414;
    *(uint8_t*)0x7fff001fed6e = t415;
    *(uint8_t*)0x7fff001fed6d = t416;
    *(uint8_t*)0x7fff001fed6c = t417;
    *(uint8_t*)0x7fff001fed6b = t418;
    *(uint8_t*)0x7fff001fed6a = t419;
    *(uint8_t*)0x7fff001fed69 = t420;
    *(uint64_t*)0x7fff001fed68 = v3260;

    // 0x180a51db0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3324;

    // 0x180a51db8: mov qword ptr [rsi + r13], rdi
    *(uint64_t*)0x7fff001fed68 = v3324;

    // 0x180a51ddd: mov qword ptr [rsi + r13], r8
    *(uint8_t*)0x7fff001fed6f = t386;
    *(uint8_t*)0x7fff001fed6e = t387;
    *(uint8_t*)0x7fff001fed6d = t388;
    *(uint8_t*)0x7fff001fed6c = t389;
    *(uint8_t*)0x7fff001fed6b = t390;
    *(uint8_t*)0x7fff001fed6a = t391;
    *(uint8_t*)0x7fff001fed69 = t392;
    *(uint64_t*)0x7fff001fed68 = v3159;

    // 0x180a51e1c: mov qword ptr [rsi + r13], rdi
    *(uint64_t*)0x7fff001fed68 = v3438;

    // 0x180a51e77: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3528;

    // 0x180a51ebb: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3615;

    // 0x180a51ed1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xba725d0c0a88721;

    // 0x180a51ee4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xba725d0c0a88722;

    // 0x180a51f2e: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180a51f60: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3795;

    // 0x180a51fa0: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3875;

    // 0x180a51fa9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3895;

    // 0x180a51fd4: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3080;

    // 0x180a5200f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4023;

    // 0x180a52045: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4087;

    // 0x180a52056: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v4116;

    // 0x180a52084: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3669;

    // 0x180a52088: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf75514d229466a4e;

    // 0x180a5214b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4403;

    // 0x180a52191: mov qword ptr [r10 + rcx], rdi
    *(uint64_t*)0x7fff001fed68 = v4473;

    // 0x180a52199: mov qword ptr [r13 + rcx], rdi
    *(uint64_t*)0x7fff001fed68 = v4488;

    // 0x180a521b5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1629ae7348b41085;

    // 0x180a521c9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4542;

    // 0x180a522e3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4872;

    // 0x180a5232e: cmp r15, rax
    *(bytes<0>*)<sym> = t421;

    // 0x180a52371: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t422;
    *(uint8_t*)0x7fff001fee16 = t423;
    *(uint8_t*)0x7fff001fee15 = t424;
    *(uint8_t*)0x7fff001fee14 = t425;
    *(uint8_t*)0x7fff001fee13 = t426;
    *(uint8_t*)0x7fff001fee12 = t427;
    *(uint8_t*)0x7fff001fee11 = t428;
    *(uint64_t*)0x7fff001fee10 = v5039;

    // 0x180a523a9: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4986;

    // 0x180a523b0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5142;

    // 0x180a52423: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5262;

    // 0x180a5246b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5340;

    // 0x180a52488: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5387;

    // 0x180a524a4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5422;

    // 0x180a524fb: mov qword ptr [rdx], r13
    *(uint64_t*)0x7fff001fee40 = v5508;

    // 0x180a524fe: mov qword ptr [rdx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t429;
    *(uint8_t*)0x7fff001feec6 = t430;
    *(uint8_t*)0x7fff001feec5 = t431;
    *(uint8_t*)0x7fff001feec4 = t432;
    *(uint8_t*)0x7fff001feec3 = t433;
    *(uint8_t*)0x7fff001feec2 = t434;
    *(uint8_t*)0x7fff001feec1 = t435;
    *(uint64_t*)0x7fff001feec0 = v5498;

    // 0x180a5253b: mov qword ptr [rdx + 0xc0], r9
    *(uint64_t*)0x7fff001fef00 = v5591;

    // 0x180a5257c: mov qword ptr [rdx + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t436;
    *(uint8_t*)0x7fff001fef7e = t437;
    *(uint8_t*)0x7fff001fef7d = t438;
    *(uint8_t*)0x7fff001fef7c = t439;
    *(uint8_t*)0x7fff001fef7b = t440;
    *(uint8_t*)0x7fff001fef7a = t441;
    *(uint8_t*)0x7fff001fef79 = t442;
    *(uint64_t*)0x7fff001fef78 = v5647;

    // 0x180a525c0: imul esi, edx
    *(bytes<0>*)<sym> = t443;

    // 0x180a525d3: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
    *(uint64_t*)0x7fff001fefb0 = v5741;

    // 0x180a52606: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v5794;

    // 0x180a5264b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5877;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
    *(uint64_t*)0x7fff001fee48 = v6004;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t458;
    *(uint8_t*)0x7fff001fee36 = t459;
    *(uint8_t*)0x7fff001fee35 = t460;
    *(uint8_t*)0x7fff001fee34 = t461;
    *(uint8_t*)0x7fff001fee33 = t462;
    *(uint8_t*)0x7fff001fee32 = t463;
    *(uint8_t*)0x7fff001fee31 = t464;
    *(uint64_t*)0x7fff001fee30 = v6058;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6122;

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
    *(uint8_t*)0x7fff001fee7f = t465;
    *(uint8_t*)0x7fff001fee7e = t466;
    *(uint8_t*)0x7fff001fee7d = t467;
    *(uint8_t*)0x7fff001fee7c = t468;
    *(uint8_t*)0x7fff001fee7b = t469;
    *(uint8_t*)0x7fff001fee7a = t470;
    *(uint8_t*)0x7fff001fee79 = t471;
    *(uint64_t*)0x7fff001fee78 = v6010;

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
    *(uint8_t*)0x7fff001fee2f = t472;
    *(uint8_t*)0x7fff001fee2e = t473;
    *(uint8_t*)0x7fff001fee2d = t474;
    *(uint8_t*)0x7fff001fee2c = t475;
    *(uint8_t*)0x7fff001fee2b = t476;
    *(uint8_t*)0x7fff001fee2a = t477;
    *(uint8_t*)0x7fff001fee29 = t478;
    *(uint64_t*)0x7fff001fee28 = v6136;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
    *(uint64_t*)0x7fff001fee20 = v6038;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6247;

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
    *(uint64_t*)0x7fff001feeb8 = v6070;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t486;
    *(uint8_t*)0x7fff001feec6 = t487;
    *(uint8_t*)0x7fff001feec5 = t488;
    *(uint8_t*)0x7fff001feec4 = t489;
    *(uint8_t*)0x7fff001feec3 = t490;
    *(uint8_t*)0x7fff001feec2 = t491;
    *(uint8_t*)0x7fff001feec1 = t492;
    *(uint64_t*)0x7fff001feec0 = v6020;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6071;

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
    *(uint8_t*)0x7fff001feee7 = t493;
    *(uint8_t*)0x7fff001feee6 = t494;
    *(uint8_t*)0x7fff001feee5 = t495;
    *(uint8_t*)0x7fff001feee4 = t496;
    *(uint8_t*)0x7fff001feee3 = t497;
    *(uint8_t*)0x7fff001feee2 = t498;
    *(uint8_t*)0x7fff001feee1 = t499;
    *(uint64_t*)0x7fff001feee0 = v6026;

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
    *(uint8_t*)0x7fff001feeff = t500;
    *(uint8_t*)0x7fff001feefe = t501;
    *(uint8_t*)0x7fff001feefd = t502;
    *(uint8_t*)0x7fff001feefc = t503;
    *(uint8_t*)0x7fff001feefb = t504;
    *(uint8_t*)0x7fff001feefa = t505;
    *(uint8_t*)0x7fff001feef9 = t506;
    *(uint64_t*)0x7fff001feef8 = v6030;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t507;
    *(uint8_t*)0x7fff001fee36 = t508;
    *(uint8_t*)0x7fff001fee35 = t509;
    *(uint8_t*)0x7fff001fee34 = t510;
    *(uint8_t*)0x7fff001fee33 = t511;
    *(uint8_t*)0x7fff001fee32 = t512;
    *(uint8_t*)0x7fff001fee31 = t513;
    *(uint64_t*)0x7fff001fee30 = v6263;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6411;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t514;
    *(uint8_t*)0x7fff001fef0e = t515;
    *(uint8_t*)0x7fff001fef0d = t516;
    *(uint8_t*)0x7fff001fef0c = t517;
    *(uint8_t*)0x7fff001fef0b = t518;
    *(uint8_t*)0x7fff001fef0a = t519;
    *(uint8_t*)0x7fff001fef09 = t520;
    *(uint64_t*)0x7fff001fef08 = v6032;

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
    *(uint8_t*)0x7fff001fef37 = t521;
    *(uint8_t*)0x7fff001fef36 = t522;
    *(uint8_t*)0x7fff001fef35 = t523;
    *(uint8_t*)0x7fff001fef34 = t524;
    *(uint8_t*)0x7fff001fef33 = t525;
    *(uint8_t*)0x7fff001fef32 = t526;
    *(uint8_t*)0x7fff001fef31 = t527;
    *(uint64_t*)0x7fff001fef30 = v6260;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6040;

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
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
    *(uint64_t*)0x7fff001fef60 = v6046;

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
    *(uint8_t*)0x7fff001fef7f = t535;
    *(uint8_t*)0x7fff001fef7e = t536;
    *(uint8_t*)0x7fff001fef7d = t537;
    *(uint8_t*)0x7fff001fef7c = t538;
    *(uint8_t*)0x7fff001fef7b = t539;
    *(uint8_t*)0x7fff001fef7a = t540;
    *(uint8_t*)0x7fff001fef79 = t541;
    *(uint64_t*)0x7fff001fef78 = v6050;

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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
    *(uint64_t*)0x7fff001fefb0 = v6424;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t549;
    *(uint8_t*)0x7fff001fefbe = t550;
    *(uint8_t*)0x7fff001fefbd = t551;
    *(uint8_t*)0x7fff001fefbc = t552;
    *(uint8_t*)0x7fff001fefbb = t553;
    *(uint8_t*)0x7fff001fefba = t554;
    *(uint8_t*)0x7fff001fefb9 = t555;
    *(uint64_t*)0x7fff001fefb8 = v6060;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v6064;

    // 0x1803c0da0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6690;

    // 0x180f6b586: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6723;

    // 0x180f6b597: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6744;

    // 0x180c0c942: push rbp
    *(uint8_t*)0x7fff001fee37 = t549;
    *(uint8_t*)0x7fff001fee36 = t550;
    *(uint8_t*)0x7fff001fee35 = t551;
    *(uint8_t*)0x7fff001fee34 = t552;
    *(uint8_t*)0x7fff001fee33 = t553;
    *(uint8_t*)0x7fff001fee32 = t554;
    *(uint8_t*)0x7fff001fee31 = t555;
    *(uint64_t*)0x7fff001fee30 = v6060;

    // 0x180c0c951: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xd4;
    *(uint8_t*)0x7fff001fed9e = 0x1a;
    *(uint8_t*)0x7fff001fed9d = 0xc8;
    *(uint8_t*)0x7fff001fed9c = 0x63;
    *(uint8_t*)0x7fff001fed9b = 0xbe;
    *(uint8_t*)0x7fff001fed9a = 0x84;
    *(uint8_t*)0x7fff001fed99 = 0xd3;
    *(uint64_t*)0x7fff001fed98 = v6805;

    // 0x180c0c95d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t556;
    *(uint8_t*)0x7fff001fed06 = t557;
    *(uint8_t*)0x7fff001fed05 = t558;
    *(uint8_t*)0x7fff001fed04 = t559;
    *(uint8_t*)0x7fff001fed03 = t560;
    *(uint8_t*)0x7fff001fed02 = t561;
    *(uint8_t*)0x7fff001fed01 = t562;
    *(uint64_t*)0x7fff001fed00 = v6818;

    // 0x180c0c98e: cmp rdx, rax
    *(bytes<0>*)<sym> = t563;

    // 0x180c0c991: adc esi, 0
    *(bytes<0>*)<sym> = t564;

    // 0x180c0c9a5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6833;

    // 0x180c0c9a9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe2b9c16c065358c7;

    // 0x180c0c9ac: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180c0c9ba: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe2b9c16c065358c8;

    // 0x180c0c9c8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6927;

    // 0x180c0c9d8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x238c9a271f69ae6;

    // 0x180c0c9df: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x180c0c9ec: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x238c9a271f69ae5;

    // 0x180c0c9f7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6978;

    // 0x180c0ca03: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6998;

    // 0x180c0ca1a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t565;
    *(uint8_t*)0x7fff001fed2e = t566;
    *(uint8_t*)0x7fff001fed2d = t567;
    *(uint8_t*)0x7fff001fed2c = t568;
    *(uint8_t*)0x7fff001fed2b = t569;
    *(uint8_t*)0x7fff001fed2a = t570;
    *(uint8_t*)0x7fff001fed29 = t571;
    *(uint64_t*)0x7fff001fed28 = v7025;

    // 0x180c0ca26: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v7038;

    // 0x180c0ca32: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x80;
    *(uint8_t*)0x7fff001fed1a = 0x3c;
    *(uint8_t*)0x7fff001fed19 = 0xd;
    *(uint64_t*)0x7fff001fed18 = v7051;

    // 0x180c0ca41: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t572;
    *(uint8_t*)0x7fff001fedb6 = t573;
    *(uint8_t*)0x7fff001fedb5 = t574;
    *(uint8_t*)0x7fff001fedb4 = t575;
    *(uint8_t*)0x7fff001fedb3 = t576;
    *(uint8_t*)0x7fff001fedb2 = t577;
    *(uint8_t*)0x7fff001fedb1 = t578;
    *(uint64_t*)0x7fff001fedb0 = v7064;

    // 0x180c0ca4d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t579;
    *(uint8_t*)0x7fff001fed26 = t580;
    *(uint8_t*)0x7fff001fed25 = t581;
    *(uint8_t*)0x7fff001fed24 = t582;
    *(uint8_t*)0x7fff001fed23 = t583;
    *(uint8_t*)0x7fff001fed22 = t584;
    *(uint8_t*)0x7fff001fed21 = t585;
    *(uint64_t*)0x7fff001fed20 = v7077;

    // 0x180c0ca64: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t586;
    *(uint8_t*)0x7fff001fed16 = t587;
    *(uint8_t*)0x7fff001fed15 = t588;
    *(uint8_t*)0x7fff001fed14 = t589;
    *(uint8_t*)0x7fff001fed13 = t590;
    *(uint8_t*)0x7fff001fed12 = t591;
    *(uint8_t*)0x7fff001fed11 = t592;
    *(uint64_t*)0x7fff001fed10 = v7092;

    // 0x180c0ca7b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t593;
    *(uint8_t*)0x7fff001fed46 = t594;
    *(uint8_t*)0x7fff001fed45 = t595;
    *(uint8_t*)0x7fff001fed44 = t596;
    *(uint8_t*)0x7fff001fed43 = t597;
    *(uint8_t*)0x7fff001fed42 = t598;
    *(uint8_t*)0x7fff001fed41 = t599;
    *(uint64_t*)0x7fff001fed40 = v7107;

    // 0x180c0ca8a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t600;
    *(uint8_t*)0x7fff001fed0e = t601;
    *(uint8_t*)0x7fff001fed0d = t602;
    *(uint8_t*)0x7fff001fed0c = t603;
    *(uint8_t*)0x7fff001fed0b = t604;
    *(uint8_t*)0x7fff001fed0a = t605;
    *(uint8_t*)0x7fff001fed09 = t606;
    *(uint64_t*)0x7fff001fed08 = v7120;

    // 0x180c0ca99: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t607;
    *(uint8_t*)0x7fff001fedbe = t608;
    *(uint8_t*)0x7fff001fedbd = t609;
    *(uint8_t*)0x7fff001fedbc = t610;
    *(uint8_t*)0x7fff001fedbb = t611;
    *(uint8_t*)0x7fff001fedba = t612;
    *(uint8_t*)0x7fff001fedb9 = t613;
    *(uint64_t*)0x7fff001fedb8 = v7133;

    // 0x180c0caa9: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v6686;

    // 0x180c0cab9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7165;

    // 0x180c0cacb: cmp rax, 0x38
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180c0cadc: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7226;

    // 0x180c0cb10: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7294;

    // 0x180c0cb23: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t614;
    *(uint8_t*)0x7fff001fed3e = t615;
    *(uint8_t*)0x7fff001fed3d = t616;
    *(uint8_t*)0x7fff001fed3c = t617;
    *(uint8_t*)0x7fff001fed3b = t618;
    *(uint8_t*)0x7fff001fed3a = t619;
    *(uint8_t*)0x7fff001fed39 = t620;
    *(uint64_t*)0x7fff001fed38 = v7146;

    // 0x180c0cb3f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x180c0cb49: add ebx, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x180c0cb54: cmp rax, r11
    *(bytes<0>*)<sym> = t622;

    // 0x180c0cb57: adc ebx, esi
    *(bytes<0>*)<sym> = t623;

    // 0x180c0cb59: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c0cb6d: cmp rax, 0x30
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180c0cb7e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v7514;

    // 0x180c0cba3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7545;

    // 0x180c0cbc3: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x48;

    // 0x180c0cbd3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7616;

    // 0x180c0cbe4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7644;

    // 0x180c0cbef: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x40;

    // 0x180c0cbfd: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7699;

    // 0x180c0cc0b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7727;

    // 0x180c0cc2d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x32557f;

    // 0x180c0cc3e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x80;
    *(uint8_t*)0x7fff001fed52 = 0x32;
    *(uint8_t*)0x7fff001fed51 = 0xb;
    *(uint64_t*)0x7fff001fed50 = v7796;

    // 0x180c0cc4f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7824;

    // 0x180c0cc60: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x325587;

    // 0x180c0cc73: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x80;
    *(uint8_t*)0x7fff001fed62 = 0x32;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v7873;

    // 0x180c0cc90: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7914;

    // 0x180c0cc97: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x180c0ccaf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7969;

    // 0x180c0cdd1: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001ff03f = t624;
    *(uint8_t*)0x7fff001ff03e = t625;
    *(uint8_t*)0x7fff001ff03d = t626;
    *(uint8_t*)0x7fff001ff03c = t627;
    *(uint8_t*)0x7fff001ff03b = t628;
    *(uint8_t*)0x7fff001ff03a = t629;
    *(uint8_t*)0x7fff001ff039 = t630;
    *(uint64_t*)0x7fff001ff038 = v7473;

    // 0x180c0cde9: cmp r8, rax
    *(bytes<0>*)<sym> = t631;

    // 0x180c0cdf4: and eax, r10d
    *(bytes<0>*)<sym> = t632;

    // 0x180c0cdf7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t633;
    *(uint8_t*)0x7fff001fedce = t634;
    *(uint8_t*)0x7fff001fedcd = t635;
    *(uint8_t*)0x7fff001fedcc = t636;
    *(uint8_t*)0x7fff001fedcb = t637;
    *(uint8_t*)0x7fff001fedca = t638;
    *(uint8_t*)0x7fff001fedc9 = t639;
    *(uint64_t*)0x7fff001fedc8 = v8343;

    // 0x180c0ce0b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x236caddfff629584;

    // 0x180c0cf00: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8649;

    // 0x180c0cf4d: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v8739;

    // 0x180c0cf54: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8752;

    // 0x180c0cf62: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xaf;
    *(uint8_t*)0x7fff001fedf6 = 0xcc;
    *(uint8_t*)0x7fff001fedf5 = 0xc8;
    *(uint8_t*)0x7fff001fedf4 = 0x25;
    *(uint8_t*)0x7fff001fedf3 = 0xd5;
    *(uint8_t*)0x7fff001fedf2 = 0x65;
    *(uint8_t*)0x7fff001fedf1 = 0x85;
    *(uint64_t*)0x7fff001fedf0 = v8781;

    // 0x180c0d075: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x180c0d089: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9130;

    // 0x180c0d09c: and ecx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x180c0d0a1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t641;
    *(uint8_t*)0x7fff001fed7e = t642;
    *(uint8_t*)0x7fff001fed7d = t643;
    *(uint8_t*)0x7fff001fed7c = t644;
    *(uint8_t*)0x7fff001fed7b = t645;
    *(uint8_t*)0x7fff001fed7a = t646;
    *(uint8_t*)0x7fff001fed79 = t647;
    *(uint64_t*)0x7fff001fed78 = v9159;

    // 0x180c0d195: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t648;
    *(uint8_t*)0x7fff001fed86 = t649;
    *(uint8_t*)0x7fff001fed85 = t650;
    *(uint8_t*)0x7fff001fed84 = t651;
    *(uint8_t*)0x7fff001fed83 = t652;
    *(uint8_t*)0x7fff001fed82 = t653;
    *(uint8_t*)0x7fff001fed81 = t654;
    *(uint64_t*)0x7fff001fed80 = v9450;

    // 0x180c0d1a0: mov ebx, r11d
    *(bytes<0>*)<sym> = t655;

    // 0x180c0d1c9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9505;

    // 0x180c0d213: cmp rbx, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x180c0d222: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9610;

    // 0x180c0d232: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9627;

    // 0x180c0d25a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9650;

    // 0x180c0d2b8: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x5f;
    *(uint8_t*)0x7fff001fee26 = 0x89;
    *(uint8_t*)0x7fff001fee25 = 0x6f;
    *(uint8_t*)0x7fff001fee24 = 0x17;
    *(uint8_t*)0x7fff001fee23 = 0x58;
    *(uint8_t*)0x7fff001fee22 = 0xee;
    *(uint8_t*)0x7fff001fee21 = 0xf8;
    *(uint64_t*)0x7fff001fee20 = v9742;

    // 0x180c0d2d9: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t657;
    *(uint8_t*)0x7fff001fedfe = t658;
    *(uint8_t*)0x7fff001fedfd = t659;
    *(uint8_t*)0x7fff001fedfc = t660;
    *(uint8_t*)0x7fff001fedfb = t661;
    *(uint8_t*)0x7fff001fedfa = t662;
    *(uint8_t*)0x7fff001fedf9 = t663;
    *(uint64_t*)0x7fff001fedf8 = v9782;

    // 0x180c0d31a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t664;
    *(uint8_t*)0x7fff001fedee = t665;
    *(uint8_t*)0x7fff001feded = t666;
    *(uint8_t*)0x7fff001fedec = t667;
    *(uint8_t*)0x7fff001fedeb = t668;
    *(uint8_t*)0x7fff001fedea = t669;
    *(uint8_t*)0x7fff001fede9 = t670;
    *(uint64_t*)0x7fff001fede8 = v9875;

    // 0x180c0d351: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t671;
    *(uint8_t*)0x7fff001fee1e = t672;
    *(uint8_t*)0x7fff001fee1d = t673;
    *(uint8_t*)0x7fff001fee1c = t674;
    *(uint8_t*)0x7fff001fee1b = t645;
    *(uint8_t*)0x7fff001fee1a = t646;
    *(uint8_t*)0x7fff001fee19 = t647;
    *(uint64_t*)0x7fff001fee18 = v9939;

    // 0x180c0d369: mov qword ptr [r10], r12
    *(uint8_t*)0x7fff001fee47 = t675;
    *(uint8_t*)0x7fff001fee46 = t676;
    *(uint8_t*)0x7fff001fee45 = t677;
    *(uint8_t*)0x7fff001fee44 = t678;
    *(uint8_t*)0x7fff001fee43 = t679;
    *(uint8_t*)0x7fff001fee42 = t680;
    *(uint8_t*)0x7fff001fee41 = t681;
    *(uint64_t*)0x7fff001fee40 = v9883;

    // 0x180c0d36c: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v9975;

    // 0x180c0d388: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t689;
    *(uint8_t*)0x7fff001fee7e = t690;
    *(uint8_t*)0x7fff001fee7d = t691;
    *(uint8_t*)0x7fff001fee7c = t692;
    *(uint8_t*)0x7fff001fee7b = t693;
    *(uint8_t*)0x7fff001fee7a = t694;
    *(uint8_t*)0x7fff001fee79 = t695;
    *(uint64_t*)0x7fff001fee78 = v10023;

    // 0x180c0d3ef: mov qword ptr [r10 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t696;
    *(uint8_t*)0x7fff001feebe = t697;
    *(uint8_t*)0x7fff001feebd = t698;
    *(uint8_t*)0x7fff001feebc = t699;
    *(uint8_t*)0x7fff001feebb = t700;
    *(uint8_t*)0x7fff001feeba = t701;
    *(uint8_t*)0x7fff001feeb9 = t702;
    *(uint64_t*)0x7fff001feeb8 = v10173;

    // 0x180c0d43f: mov qword ptr [r10 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t703;
    *(uint8_t*)0x7fff001feec6 = t704;
    *(uint8_t*)0x7fff001feec5 = t705;
    *(uint8_t*)0x7fff001feec4 = t706;
    *(uint8_t*)0x7fff001feec3 = t707;
    *(uint8_t*)0x7fff001feec2 = t708;
    *(uint8_t*)0x7fff001feec1 = t709;
    *(uint64_t*)0x7fff001feec0 = v10316;

    // 0x180c0d454: mov qword ptr [r10 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t710;
    *(uint8_t*)0x7fff001feefe = t711;
    *(uint8_t*)0x7fff001feefd = t712;
    *(uint8_t*)0x7fff001feefc = t713;
    *(uint8_t*)0x7fff001feefb = t714;
    *(uint8_t*)0x7fff001feefa = t715;
    *(uint8_t*)0x7fff001feef9 = t716;
    *(uint64_t*)0x7fff001feef8 = v10349;

    // 0x180c0d45b: or r11d, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t717;

    // 0x180c0d463: or r11d, r13d
    *(bytes<0>*)<sym> = t718;

    // 0x180c0d46a: and edx, r11d
    *(bytes<0>*)<sym> = t719;

    // 0x180c0d471: mov r9d, eax
    *(bytes<0>*)<sym> = t720;

    // 0x180c0d47e: and edx, 1
    *(bytes<0>*)<sym> = t721;

    // 0x180c0d48a: mov qword ptr [r10 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t722;
    *(uint8_t*)0x7fff001fef7e = t723;
    *(uint8_t*)0x7fff001fef7d = t724;
    *(uint8_t*)0x7fff001fef7c = t725;
    *(uint8_t*)0x7fff001fef7b = t726;
    *(uint8_t*)0x7fff001fef7a = t727;
    *(uint8_t*)0x7fff001fef79 = t728;
    *(uint64_t*)0x7fff001fef78 = v10435;

    // 0x180c0d4a5: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t729;
    *(uint8_t*)0x7fff001fefb6 = t730;
    *(uint8_t*)0x7fff001fefb5 = t731;
    *(uint8_t*)0x7fff001fefb4 = t732;
    *(uint8_t*)0x7fff001fefb3 = t733;
    *(uint8_t*)0x7fff001fefb2 = t734;
    *(uint8_t*)0x7fff001fefb1 = t735;
    *(uint64_t*)0x7fff001fefb0 = v10470;

    // 0x180c0d4c1: mov qword ptr [r10 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t736;
    *(uint8_t*)0x7fff001fefbe = t737;
    *(uint8_t*)0x7fff001fefbd = t738;
    *(uint8_t*)0x7fff001fefbc = t739;
    *(uint8_t*)0x7fff001fefbb = t740;
    *(uint8_t*)0x7fff001fefba = t741;
    *(uint8_t*)0x7fff001fefb9 = t742;
    *(uint64_t*)0x7fff001fefb8 = v10505;

    // 0x180c0d4e4: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe6;
    *(uint8_t*)0x7fff001fefde = 0x64;
    *(uint8_t*)0x7fff001fefdd = 0x99;
    *(uint8_t*)0x7fff001fefdc = 0x92;
    *(uint8_t*)0x7fff001fefdb = 0x63;
    *(uint8_t*)0x7fff001fefda = 0x2b;
    *(uint8_t*)0x7fff001fefd9 = 0xd5;
    *(uint64_t*)0x7fff001fefd8 = v10542;

    // 0x180c0d51f: mov qword ptr [r10 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10597;

    // 0x1803ba2be: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x1803ba2c3;

    // 0x1803ba2cb: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x1803ba2d0;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t743;
    *(uint8_t*)0x7fff001feff6 = t744;
    *(uint8_t*)0x7fff001feff5 = t745;
    *(uint8_t*)0x7fff001feff4 = t746;
    *(uint8_t*)0x7fff001feff3 = t747;
    *(uint8_t*)0x7fff001feff2 = t748;
    *(uint8_t*)0x7fff001feff1 = t749;
    *(uint64_t*)0x7fff001feff0 = v10840;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t750;
    *(uint8_t*)0x7fff001fefee = t751;
    *(uint8_t*)0x7fff001fefed = t752;
    *(uint8_t*)0x7fff001fefec = t753;
    *(uint8_t*)0x7fff001fefeb = t754;
    *(uint8_t*)0x7fff001fefea = t755;
    *(uint8_t*)0x7fff001fefe9 = t756;
    *(uint64_t*)0x7fff001fefe8 = v10798;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t757;
    *(uint8_t*)0x7fff001fefe6 = t758;
    *(uint8_t*)0x7fff001fefe5 = t759;
    *(uint8_t*)0x7fff001fefe4 = t760;
    *(uint8_t*)0x7fff001fefe3 = t761;
    *(uint8_t*)0x7fff001fefe2 = t762;
    *(uint8_t*)0x7fff001fefe1 = t763;
    *(uint64_t*)0x7fff001fefe0 = v10832;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t764;
```

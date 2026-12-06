# Devirtualized pseudocode — chain driver_1403e450b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e450b` |
| seed | `0xa867754ec1607f13` |
| insns_emulated | `4000` |
| expected_insns | `1629` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cecfc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1545 |
| raw mem_writes | 6331 |
| stmts after lifting | 3402 |
| constant-only writes before fold | 1833 |
| constant-only writes after fold  | 1833 |
| byte-stores coalesced | 184 |
| stmts killed by DCE | 1271 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cecfe
```

## CSE common sub-expressions

```
    t1 = (v3250 ^ v3248)
    t2 = (v3254 * v3248)
    t3 = (v3265 >> 0x3c)
    t4 = (v3274 >> 0x20)
    t5 = (v3276 >> (zext<64>(extract<7:0>(v3267)) & 0x3f))
    t6 = (v3292 ^ v3290)
    t7 = (v3296 * v3290)
    t8 = (v3307 >> 0x3c)
    t9 = (v3316 >> 0x20)
   t10 = (v3318 >> (zext<64>(extract<7:0>(v3309)) & 0x3f))
   t11 = (v3283 ^ v3261)
   t12 = (v3332 * v3248)
   t13 = (v3325 ^ v3303)
   t14 = (v3343 * v3290)
   t15 = (v3350 ^ v3339)
   t16 = (v3361 ^ v3354)
   t17 = (v3383 ^ v3370)
   t18 = (v3385 * v3370)
   t19 = (v3396 >> 0x3c)
   t20 = (v3405 >> 0x20)
   t21 = (v3407 >> (zext<64>(extract<7:0>(v3398)) & 0x3f))
   t22 = (v3414 ^ v3392)
   t23 = (v3421 * v3370)
   t24 = (v3428 ^ v3339)
   t25 = (v3450 ^ v3443)
   t26 = (v3452 | v3363)
   t27 = concat(extract<63:8>(v3363), ((v3488 == 1) ? 0x1 : 0x0))
   t28 = (v3494 ^ v3492)
   t29 = (v3496 * v3492)
   t30 = (v3507 >> 0x3c)
   t31 = (v3516 >> 0x20)
   t32 = (v3518 >> (zext<64>(extract<7:0>(v3509)) & 0x3f))
   t33 = (v3525 ^ v3503)
   t34 = (v3532 * v3492)
   t35 = concat(extract<63:8>(v3363), 0x0)
   t36 = (v3539 ^ v3339)
   t37 = concat(0x0, ((v3565 == 1) ? 0x1 : 0x0))
   t38 = (v3928 ^ v3926)
   t39 = (v3932 * v3926)
   t40 = (v3943 >> 0x3c)
   t41 = (v3952 >> 0x20)
   t42 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
   t43 = (v3961 ^ v3939)
   t44 = (v3968 * v3926)
   t45 = (v3981 ^ v3979)
   t46 = (v3983 * v3979)
   t47 = (v3994 >> 0x3c)
   t48 = (v4003 >> 0x20)
   t49 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
   t50 = (v4012 ^ v3990)
   t51 = (v4019 * v3979)
   t52 = (v3975 ^ v4026)
   t53 = (v4039 ^ v4037)
   t54 = (v4052 * v4037)
   t55 = (v4063 >> 0x3c)
   t56 = (v4072 >> 0x20)
   t57 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
   t58 = (v4088 ^ v4030)
   t59 = (v4081 ^ v4059)
   t60 = (v4097 * v4037)
   t61 = (v4104 ^ v4026)
   t62 = (v4126 ^ v4108)
   t63 = (v4128 | v4090)
   t64 = (v4144 ^ v4142)
   t65 = (v4146 * v4142)
   t66 = (v4157 >> 0x3c)
   t67 = (v4166 >> 0x20)
   t68 = (v4168 >> (zext<64>(extract<7:0>(v4159)) & 0x3f))
   t69 = (v4175 ^ v4153)
   t70 = (v4182 * v4142)
   t71 = (v4189 ^ v4026)
   t72 = (v4200 ^ v4193)
   t73 = (v4202 | v4135)
   t74 = concat(0x0, ((v4245 == 1) ? 0x1 : 0x0))
   t75 = (v4373 * v2057)
   t76 = (v4448 - v5175)
   t77 = (v5415 - v5397)
   t78 = (v5431 + v5423)
   t79 = (v5603 ^ v5601)
   t80 = (v5605 * v5601)
   t81 = (v5616 >> 0x3c)
   t82 = (v5625 >> 0x20)
   t83 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
   t84 = (v5634 ^ v5612)
   t85 = (v5641 * v5601)
   t86 = (v5648 ^ v3339)
   t87 = (v5695 + v5687)
   t88 = (v5813 ^ v5809)
   t89 = (v5815 * v5809)
   t90 = (v5826 >> 0x3c)
   t91 = (v5835 >> 0x20)
   t92 = (v5837 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
   t93 = (v5844 ^ v5822)
   t94 = (v5861 * v5809)
   t95 = (v5868 ^ v4026)
   t96 = (v5943 + v5935)
   t97 = (v6002 & v5811)
   t98 = (v6004 + v6004)
   t99 = (v6019 + v5811)
  t100 = (v6021 - v6011)
  t101 = (v6050 & v6048)
  t102 = (v6029 & v6048)
  t103 = (v6066 >> 0x2a)
  t104 = (v5811 >> 0x29)
  t105 = zext<?>(v6082)
  t106 = zext<?>(v6098)
  t107 = (v6031 & v6048)
  t108 = zext<?>(v6122)
  t109 = zext<?>(v6131)
  t110 = (v6132 << 0x2a)
  t111 = (v6107 - v6147)
  t112 = (v6149 + v6140)
  t113 = (v6177 - v6169)
  t114 = (v5336 - v6169)
  t115 = (v6289 - v6296)
  t116 = (v6306 + v6298)
  t117 = (v6400 - v6406)
  t118 = (v6343 - v6598)
  t119 = (v6608 + v6600)
  t120 = (v6687 + v6679)
  t121 = (v7275 ^ v7273)
  t122 = (v7277 * v7273)
  t123 = (v7288 >> 0x3c)
  t124 = (v7297 >> 0x20)
  t125 = (v7299 >> (zext<64>(extract<7:0>(v7290)) & 0x3f))
  t126 = (v7306 ^ v7284)
  t127 = (v7324 ^ v7322)
  t128 = (v7326 * v7322)
  t129 = (v7337 >> 0x3c)
  t130 = (v7346 >> 0x20)
  t131 = (v7348 >> (zext<64>(extract<7:0>(v7339)) & 0x3f))
  t132 = (v7320 * v7273)
  t133 = (v7355 ^ v7333)
  t134 = (v7366 * v7322)
  t135 = (v7373 ^ v7362)
  t136 = concat(0x0, ((v7399 == 1) ? 0x1 : 0x0))
  t137 = (v7405 ^ v7403)
  t138 = (v7407 * v7403)
  t139 = (v7418 >> 0x3c)
  t140 = (v7427 >> 0x20)
  t141 = (v7429 >> (zext<64>(extract<7:0>(v7420)) & 0x3f))
  t142 = (v7436 ^ v7414)
  t143 = (v7443 * v7403)
  t144 = (v7450 ^ v7362)
  t145 = concat(0x0, ((v7480 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v7486)
  t147 = (v7507 ^ v7505)
  t148 = (v7509 * v7505)
  t149 = (v7520 >> 0x3c)
  t150 = (v7529 >> 0x20)
  t151 = (v7531 >> (zext<64>(extract<7:0>(v7522)) & 0x3f))
  t152 = (v7538 ^ v7516)
  t153 = (v7545 * v7505)
  t154 = (v7552 ^ v7362)
  t155 = concat(0x0, ((v7578 == 1) ? 0x1 : 0x0))
  t156 = (v7899 ^ v7897)
  t157 = (v7901 * v7897)
  t158 = (v7912 >> 0x3c)
  t159 = (v7921 >> 0x20)
  t160 = (v7923 >> (zext<64>(extract<7:0>(v7914)) & 0x3f))
  t161 = (v7930 ^ v7908)
  t162 = (v7955 * v7897)
  t163 = (v7968 ^ v7966)
  t164 = (v7970 * v7966)
  t165 = (v7981 >> 0x3c)
  t166 = (v7990 >> 0x20)
  t167 = (v7992 >> (zext<64>(extract<7:0>(v7983)) & 0x3f))
  t168 = (v7999 ^ v7977)
  t169 = (v8006 * v7966)
  t170 = (v8013 ^ v7962)
  t171 = (v8035 ^ v8026)
  t172 = concat(0x0, ((v8049 == 0) ? 0x1 : 0x0))
  t173 = (v8066 ^ v8064)
  t174 = (v8068 * v8064)
  t175 = (v8079 >> 0x3c)
  t176 = (v8088 >> 0x20)
  t177 = (v8090 >> (zext<64>(extract<7:0>(v8081)) & 0x3f))
  t178 = (v8097 ^ v8075)
  t179 = (v8104 * v8064)
  t180 = (v8111 ^ v8033)
  t181 = (v8133 ^ v8115)
  t182 = concat(0x0, ((v8147 == 0) ? 0x1 : 0x0))
  t183 = (v8164 ^ v8162)
  t184 = (v8166 * v8162)
  t185 = (v8177 >> 0x3c)
  t186 = (v8186 >> 0x20)
  t187 = (v8188 >> (zext<64>(extract<7:0>(v8179)) & 0x3f))
  t188 = (v8195 ^ v8173)
  t189 = (v8202 * v8162)
  t190 = (v8209 ^ v8033)
  t191 = (v8220 ^ v8213)
  t192 = concat(0x0, ((v8234 == 0) ? 0x1 : 0x0))
  t193 = (v8142 | v8044)
  t194 = (v8249 | v8229)
  t195 = concat(0x0, ((v8261 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v8267)
  t197 = (v8288 ^ v8286)
  t198 = (v8290 * v8286)
  t199 = (v8301 >> 0x3c)
  t200 = (v8310 >> 0x20)
  t201 = (v8312 >> (zext<64>(extract<7:0>(v8303)) & 0x3f))
  t202 = (v8319 ^ v8297)
  t203 = (v8335 ^ v8333)
  t204 = (v8337 * v8333)
  t205 = (v8348 >> 0x3c)
  t206 = (v8357 >> 0x20)
  t207 = (v8359 >> (zext<64>(extract<7:0>(v8350)) & 0x3f))
  t208 = (v8326 * v8286)
  t209 = (v8366 ^ v8344)
  t210 = (v8377 * v8333)
  t211 = (v8384 ^ v8373)
  t212 = (v8397 ^ v8395)
  t213 = (v8399 * v8395)
  t214 = (v8410 >> 0x3c)
  t215 = (v8419 >> 0x20)
  t216 = (v8421 >> (zext<64>(extract<7:0>(v8412)) & 0x3f))
  t217 = (v8435 ^ v8388)
  t218 = (v8428 ^ v8406)
  t219 = (v8444 * v8395)
  t220 = (v8451 ^ v8373)
  t221 = (v8462 ^ v8455)
  t222 = (v8464 | v8437)
  t223 = (v8480 ^ v8478)
  t224 = (v8482 * v8478)
  t225 = (v8493 >> 0x3c)
  t226 = (v8502 >> 0x20)
  t227 = (v8504 >> (zext<64>(extract<7:0>(v8495)) & 0x3f))
  t228 = (v8511 ^ v8489)
  t229 = (v8518 * v8478)
  t230 = (v8525 ^ v8373)
  t231 = (v8536 ^ v8529)
  t232 = (v8538 | v8471)
  t233 = concat(0x0, ((v8568 == 1) ? 0x1 : 0x0))
  t234 = (v8592 ^ v8590)
  t235 = (v8594 * v8590)
  t236 = (v8605 >> 0x3c)
  t237 = (v8614 >> 0x20)
  t238 = (v8616 >> (zext<64>(extract<7:0>(v8607)) & 0x3f))
  t239 = (v8623 ^ v8601)
  t240 = (v8650 ^ v8637)
  t241 = (v8652 * v8637)
  t242 = (v8663 >> 0x3c)
  t243 = (v8672 >> 0x20)
  t244 = (v8674 >> (zext<64>(extract<7:0>(v8665)) & 0x3f))
  t245 = (v8630 * v8590)
  t246 = (v8681 ^ v8659)
  t247 = (v8692 * v8637)
  t248 = (v8688 ^ v8699)
  t249 = (v8712 ^ v8710)
  t250 = (v8725 * v8710)
  t251 = (v8736 >> 0x3c)
  t252 = (v8745 >> 0x20)
  t253 = (v8747 >> (zext<64>(extract<7:0>(v8738)) & 0x3f))
  t254 = (v8761 ^ v8703)
  t255 = (v8754 ^ v8732)
  t256 = (v8770 * v8710)
  t257 = (v8777 ^ v8699)
  t258 = (v8788 ^ v8781)
  t259 = (v8790 | v8763)
  t260 = (v7258 ^ v8804)
  t261 = (v8806 * v8804)
  t262 = (v8817 >> 0x3c)
  t263 = (v8826 >> 0x20)
  t264 = (v8828 >> (zext<64>(extract<7:0>(v8819)) & 0x3f))
  t265 = (v8835 ^ v8813)
  t266 = (v8842 * v8804)
  t267 = (v8849 ^ v8699)
  t268 = (v8860 ^ v8853)
  t269 = (v8862 | v8797)
  t270 = concat(0x0, ((v8887 == 0) ? 0x1 : 0x0))
  t271 = zext<?>(v8893)
  t272 = (v8980 | v8268)
  t273 = (v9032 * v9025)
  t274 = (v9051 + v9034)
  t275 = (v9063 | v8149)
  t276 = (v9123 | v8236)
  t277 = (v9146 * v9139)
  t278 = (v9152 + v9148)
  t279 = (v9224 * v9038)
  t280 = (v9230 + v9226)
  t281 = (v9061 * v6320)
  t282 = (v9162 * 0x600000000400)
  t283 = (v9232 * v6420)
  t284 = zext<?>(v9515)
  t285 = (v9516 * v9507)
  t286 = (v9565 + v9523)
  t287 = (v9620 - v9529)
  t288 = (v9622 - v9613)
  t289 = (v9638 + v9630)
  t290 = (v9783 ^ v9781)
  t291 = (v9785 * v9781)
  t292 = (v9796 >> 0x3c)
  t293 = (v9805 >> 0x20)
  t294 = (v9807 >> (zext<64>(extract<7:0>(v9798)) & 0x3f))
  t295 = (v9814 ^ v9792)
  t296 = (v9821 * v9781)
  t297 = (v9828 ^ v8033)
  t298 = (v9869 + v9832)
  t299 = (v9832 - v9861)
  t300 = (v9887 + v9879)
  t301 = (v9889 * v9897)
  t302 = (v9899 + v9861)
  t303 = (v7895 ^ v9911)
  t304 = (v9913 * v9911)
  t305 = (v9924 >> 0x3c)
  t306 = (v9933 >> 0x20)
  t307 = (v9935 >> (zext<64>(extract<7:0>(v9926)) & 0x3f))
  t308 = (v9942 ^ v9920)
  t309 = (v9949 * v9911)
  t310 = (v9956 ^ v8373)
  t311 = (v9967 - v9903)
  t312 = (v9983 - v9903)
  t313 = (v10001 + v9993)
  t314 = (v10013 | v9065)
  t315 = (v9871 * v9897)
  t316 = (v10031 - v10027)
  t317 = (v9960 - v10045)
  t318 = (v10061 + v10053)
  t319 = (v10090 - v10088)
  t320 = (v10159 * v9897)
  t321 = (v10149 - v10167)
  t322 = (v10190 + v10182)
  t323 = (v10236 + v10228)
  t324 = (v10273 - v10265)
  t325 = (v10359 + v10351)
  t326 = (v10386 * v9025)
  t327 = (v10392 + v10388)
  t328 = (v10394 * v10402)
  t329 = (v10402 ^ v10419)
  t330 = (v10421 * v10419)
  t331 = (v10432 >> 0x3c)
  t332 = (v10441 >> 0x20)
  t333 = (v10443 >> (zext<64>(extract<7:0>(v10434)) & 0x3f))
  t334 = (v10450 ^ v10428)
  t335 = (v10457 * v10419)
  t336 = (v10464 ^ v7362)
  t337 = (v10475 - v9903)
  t338 = (v10509 + v10501)
  t339 = (v10468 - v10045)
  t340 = (v10567 + v10559)
  t341 = (v10585 + v10577)
  t342 = (v10265 + v9302)
  t343 = (v10675 + v10667)
  t344 = (v10723 * v10706)
  t345 = (v10863 * v10865)
  t346 = (v10895 - v10893)
  t347 = (v10905 + v10897)
  t348 = (v10921 * v10893)
  t349 = (v10923 - v10917)
  t350 = (v10929 * v10714)
  t351 = (v10714 | v10915)
  t352 = (v10952 * v10865)
  t353 = (v10958 * v10941)
  t354 = (v10865 * v10979)
  t355 = (v10885 + v10966)
  t356 = (v10985 - v10966)
  t357 = (v10937 + v10917)
  t358 = (v10927 + v11045)
  t359 = -(v11045)
  t360 = (v10045 + v9302)
  t361 = (v11116 + v11108)
  t362 = (v11145 + v10167)
  t363 = (v11193 + v11185)
  t364 = (v11195 + v10685)
  t365 = (v11365 * v11363)
  t366 = (v11371 >> 0x20)
  t367 = (v11380 >> 0x3c)
  t368 = (v11373 >> (zext<64>(extract<7:0>(v11382)) & 0x3f))
  t369 = (v11389 ^ v11367)
  t370 = (v11396 * v11363)
  t371 = (v11403 ^ v11361)
  t372 = (v11414 * v11407)
  t373 = (v11420 ^ v11361)
  t374 = (v11422 ^ v11416)
  t375 = (v11436 * v11407)
  t376 = (v11442 ^ v11438)
  t377 = (v11451 * v11407)
  t378 = (v11457 - v11453)
  t379 = extract<63:56>(v2048)
  t380 = extract<55:48>(v2048)
  t381 = extract<47:40>(v2048)
  t382 = extract<39:32>(v2048)
  t383 = extract<31:24>(v2048)
  t384 = extract<23:16>(v2048)
  t385 = extract<15:8>(v2048)
  t386 = extract<63:56>(v2050)
  t387 = extract<55:48>(v2050)
  t388 = extract<47:40>(v2050)
  t389 = extract<39:32>(v2050)
  t390 = extract<31:24>(v2050)
  t391 = extract<23:16>(v2050)
  t392 = extract<15:8>(v2050)
  t393 = extract<63:56>(v2054)
  t394 = extract<55:48>(v2054)
  t395 = extract<47:40>(v2054)
  t396 = extract<39:32>(v2054)
  t397 = extract<31:24>(v2054)
  t398 = extract<23:16>(v2054)
  t399 = extract<15:8>(v2054)
  t400 = extract<63:56>(v2058)
  t401 = extract<55:48>(v2058)
  t402 = extract<47:40>(v2058)
  t403 = extract<39:32>(v2058)
  t404 = extract<31:24>(v2058)
  t405 = extract<23:16>(v2058)
  t406 = extract<15:8>(v2058)
  t407 = extract<63:56>(v2056)
  t408 = extract<55:48>(v2056)
  t409 = extract<47:40>(v2056)
  t410 = extract<39:32>(v2056)
  t411 = extract<31:24>(v2056)
  t412 = extract<23:16>(v2056)
  t413 = extract<15:8>(v2056)
  t414 = extract<63:56>(v2051)
  t415 = extract<55:48>(v2051)
  t416 = extract<47:40>(v2051)
  t417 = extract<39:32>(v2051)
  t418 = extract<31:24>(v2051)
  t419 = extract<23:16>(v2051)
  t420 = extract<15:8>(v2051)
  t421 = extract<63:56>(v2053)
  t422 = extract<55:48>(v2053)
  t423 = extract<47:40>(v2053)
  t424 = extract<39:32>(v2053)
  t425 = extract<31:24>(v2053)
  t426 = extract<23:16>(v2053)
  t427 = extract<15:8>(v2053)
  t428 = extract<63:56>(v2055)
  t429 = extract<55:48>(v2055)
  t430 = extract<47:40>(v2055)
  t431 = extract<39:32>(v2055)
  t432 = extract<31:24>(v2055)
  t433 = extract<23:16>(v2055)
  t434 = extract<15:8>(v2055)
  t435 = extract<63:56>(v2057)
  t436 = extract<55:48>(v2057)
  t437 = extract<47:40>(v2057)
  t438 = extract<39:32>(v2057)
  t439 = extract<31:24>(v2057)
  t440 = extract<23:16>(v2057)
  t441 = extract<15:8>(v2057)
  t442 = extract<63:56>(v2403)
  t443 = extract<55:48>(v2403)
  t444 = extract<47:40>(v2403)
  t445 = extract<39:32>(v2403)
  t446 = extract<31:24>(v2403)
  t447 = extract<23:16>(v2403)
  t448 = extract<15:8>(v2403)
  t449 = extract<63:56>(v2059)
  t450 = extract<55:48>(v2059)
  t451 = extract<47:40>(v2059)
  t452 = extract<39:32>(v2059)
  t453 = extract<31:24>(v2059)
  t454 = extract<23:16>(v2059)
  t455 = extract<15:8>(v2059)
  t456 = extract<63:56>(v2049)
  t457 = extract<55:48>(v2049)
  t458 = extract<47:40>(v2049)
  t459 = extract<39:32>(v2049)
  t460 = extract<31:24>(v2049)
  t461 = extract<23:16>(v2049)
  t462 = extract<15:8>(v2049)
  t463 = extract<63:56>(v3294)
  t464 = extract<55:48>(v3294)
  t465 = extract<47:40>(v3294)
  t466 = extract<39:32>(v3294)
  t467 = extract<31:24>(v3294)
  t468 = extract<23:16>(v3294)
  t469 = extract<15:8>(v3294)
  t470 = extract<63:56>(v3339)
  t471 = extract<55:48>(v3339)
  t472 = extract<47:40>(v3339)
  t473 = extract<39:32>(v3339)
  t474 = extract<31:24>(v3339)
  t475 = extract<23:16>(v3339)
  t476 = extract<15:8>(v3339)
  t477 = (v3550 - v3557)
  t478 = extract<63:56>(v3930)
  t479 = extract<55:48>(v3930)
  t480 = extract<47:40>(v3930)
  t481 = extract<39:32>(v3930)
  t482 = extract<31:24>(v3930)
  t483 = extract<23:16>(v3930)
  t484 = extract<15:8>(v3930)
  t485 = extract<63:56>(v4026)
  t486 = extract<55:48>(v4026)
  t487 = extract<47:40>(v4026)
  t488 = extract<39:32>(v4026)
  t489 = extract<31:24>(v4026)
  t490 = extract<23:16>(v4026)
  t491 = extract<15:8>(v4026)
  t492 = extract<63:56>(v4394)
  t493 = extract<55:48>(v4394)
  t494 = extract<47:40>(v4394)
  t495 = extract<39:32>(v4394)
  t496 = extract<31:24>(v4394)
  t497 = extract<23:16>(v4394)
  t498 = extract<15:8>(v4394)
  t499 = extract<63:56>(v4422)
  t500 = extract<55:48>(v4422)
  t501 = extract<47:40>(v4422)
  t502 = extract<39:32>(v4422)
  t503 = extract<31:24>(v4422)
  t504 = extract<23:16>(v4422)
  t505 = extract<15:8>(v4422)
  t506 = extract<63:56>(v4435)
  t507 = extract<55:48>(v4435)
  t508 = extract<47:40>(v4435)
  t509 = extract<39:32>(v4435)
  t510 = extract<31:24>(v4435)
  t511 = extract<23:16>(v4435)
  t512 = extract<15:8>(v4435)
  t513 = extract<63:56>(v4452)
  t514 = extract<55:48>(v4452)
  t515 = extract<47:40>(v4452)
  t516 = extract<39:32>(v4452)
  t517 = extract<31:24>(v4452)
  t518 = extract<23:16>(v4452)
  t519 = extract<15:8>(v4452)
  t520 = extract<63:56>(v4465)
  t521 = extract<55:48>(v4465)
  t522 = extract<47:40>(v4465)
  t523 = extract<39:32>(v4465)
  t524 = extract<31:24>(v4465)
  t525 = extract<23:16>(v4465)
  t526 = extract<15:8>(v4465)
  t527 = extract<63:56>(v4448)
  t528 = extract<55:48>(v4448)
  t529 = extract<47:40>(v4448)
  t530 = extract<39:32>(v4448)
  t531 = extract<31:24>(v4448)
  t532 = extract<23:16>(v4448)
  t533 = extract<15:8>(v4448)
  t534 = (extract<31:0>(v6075) & 0x317413)
  t535 = (v6059 - v6052)
  t536 = (extract<31:0>(v6068) + zext<?>(v6092))
  t537 = (v6059 - v6107)
  t538 = (v6098 - (v6082 + zext<?>(v6116)))
  t539 = (v6122 + 0x18ba09)
  t540 = extract<63:56>(v6253)
  t541 = extract<55:48>(v6253)
  t542 = extract<47:40>(v6253)
  t543 = extract<39:32>(v6253)
  t544 = extract<31:24>(v6253)
  t545 = extract<23:16>(v6253)
  t546 = extract<15:8>(v6253)
  t547 = extract<63:56>(v6320)
  t548 = extract<55:48>(v6320)
  t549 = extract<47:40>(v6320)
  t550 = extract<39:32>(v6320)
  t551 = extract<31:24>(v6320)
  t552 = extract<23:16>(v6320)
  t553 = extract<15:8>(v6320)
  t554 = extract<63:56>(v6420)
  t555 = extract<55:48>(v6420)
  t556 = extract<47:40>(v6420)
  t557 = extract<39:32>(v6420)
  t558 = extract<31:24>(v6420)
  t559 = extract<23:16>(v6420)
  t560 = extract<15:8>(v6420)
  t561 = extract<63:56>(v6574)
  t562 = extract<55:48>(v6574)
  t563 = extract<47:40>(v6574)
  t564 = extract<39:32>(v6574)
  t565 = extract<31:24>(v6574)
  t566 = extract<23:16>(v6574)
  t567 = extract<15:8>(v6574)
  t568 = extract<63:56>(v6402)
  t569 = extract<55:48>(v6402)
  t570 = extract<47:40>(v6402)
  t571 = extract<39:32>(v6402)
  t572 = extract<31:24>(v6402)
  t573 = extract<23:16>(v6402)
  t574 = extract<15:8>(v6402)
  t575 = extract<63:56>(v6622)
  t576 = extract<55:48>(v6622)
  t577 = extract<47:40>(v6622)
  t578 = extract<39:32>(v6622)
  t579 = extract<31:24>(v6622)
  t580 = extract<23:16>(v6622)
  t581 = extract<15:8>(v6622)
  t582 = extract<63:56>(v6972)
  t583 = extract<55:48>(v6972)
  t584 = extract<47:40>(v6972)
  t585 = extract<39:32>(v6972)
  t586 = extract<31:24>(v6972)
  t587 = extract<23:16>(v6972)
  t588 = extract<15:8>(v6972)
  t589 = (v7377 - v7384)
  t590 = extract<63:56>(v7362)
  t591 = extract<55:48>(v7362)
  t592 = extract<47:40>(v7362)
  t593 = extract<39:32>(v7362)
  t594 = extract<31:24>(v7362)
  t595 = extract<23:16>(v7362)
  t596 = extract<15:8>(v7362)
  t597 = (v7454 - v7472)
  t598 = (extract<31:0>(v7484) & extract<31:0>(v7401))
  t599 = extract<63:56>(v7487)
  t600 = extract<55:48>(v7487)
  t601 = extract<47:40>(v7487)
  t602 = extract<39:32>(v7487)
  t603 = extract<31:24>(v7486)
  t604 = extract<23:16>(v7486)
  t605 = extract<15:8>(v7486)
  t606 = (v7556 - v7563)
  t607 = ((v7578 == 1) ? 0x1 : 0x0)
  t608 = extract<31:0>(v7580)
  t609 = extract<63:56>(v8033)
  t610 = extract<55:48>(v8033)
  t611 = extract<47:40>(v8033)
  t612 = extract<39:32>(v8033)
  t613 = extract<31:24>(v8033)
  t614 = extract<23:16>(v8033)
  t615 = extract<15:8>(v8033)
  t616 = (extract<31:0>(v8265) & 0x1)
  t617 = extract<63:56>(v8268)
  t618 = extract<55:48>(v8268)
  t619 = extract<47:40>(v8268)
  t620 = extract<39:32>(v8268)
  t621 = extract<31:24>(v8267)
  t622 = extract<23:16>(v8267)
  t623 = extract<15:8>(v8267)
  t624 = extract<63:56>(v7258)
  t625 = extract<55:48>(v7258)
  t626 = extract<47:40>(v7258)
  t627 = extract<39:32>(v7258)
  t628 = extract<31:24>(v7258)
  t629 = extract<23:16>(v7258)
  t630 = extract<15:8>(v7258)
  t631 = extract<63:56>(v9025)
  t632 = extract<55:48>(v9025)
  t633 = extract<47:40>(v9025)
  t634 = extract<39:32>(v9025)
  t635 = extract<31:24>(v9025)
  t636 = extract<23:16>(v9025)
  t637 = extract<15:8>(v9025)
  t638 = extract<63:56>(v9065)
  t639 = extract<55:48>(v9065)
  t640 = extract<47:40>(v9065)
  t641 = extract<39:32>(v9065)
  t642 = extract<31:24>(v9065)
  t643 = extract<23:16>(v9065)
  t644 = extract<15:8>(v9065)
  t645 = extract<63:56>(v9242)
  t646 = extract<55:48>(v9242)
  t647 = extract<47:40>(v9242)
  t648 = extract<39:32>(v9242)
  t649 = extract<31:24>(v9242)
  t650 = extract<23:16>(v9242)
  t651 = extract<15:8>(v9242)
  t652 = extract<63:56>(v9257)
  t653 = extract<55:48>(v9257)
  t654 = extract<47:40>(v9257)
  t655 = extract<39:32>(v9257)
  t656 = extract<31:24>(v9257)
  t657 = extract<23:16>(v9257)
  t658 = extract<15:8>(v9257)
  t659 = extract<63:56>(v9272)
  t660 = extract<55:48>(v9272)
  t661 = extract<47:40>(v9272)
  t662 = extract<39:32>(v9272)
  t663 = extract<31:24>(v9272)
  t664 = extract<23:16>(v9272)
  t665 = extract<15:8>(v9272)
  t666 = extract<63:56>(v9287)
  t667 = extract<55:48>(v9287)
  t668 = extract<47:40>(v9287)
  t669 = extract<39:32>(v9287)
  t670 = extract<31:24>(v9287)
  t671 = extract<23:16>(v9287)
  t672 = extract<15:8>(v9287)
  t673 = extract<63:56>(v9315)
  t674 = extract<55:48>(v9315)
  t675 = extract<47:40>(v9315)
  t676 = extract<39:32>(v9315)
  t677 = extract<31:24>(v9315)
  t678 = extract<23:16>(v9315)
  t679 = extract<15:8>(v9315)
  t680 = extract<63:56>(v9330)
  t681 = extract<55:48>(v9330)
  t682 = extract<47:40>(v9330)
  t683 = extract<39:32>(v9330)
  t684 = extract<31:24>(v9330)
  t685 = extract<23:16>(v9330)
  t686 = extract<15:8>(v9330)
  t687 = extract<63:56>(v9343)
  t688 = extract<55:48>(v9343)
  t689 = extract<47:40>(v9343)
  t690 = extract<39:32>(v9343)
  t691 = extract<31:24>(v9343)
  t692 = extract<23:16>(v9343)
  t693 = extract<15:8>(v9343)
  t694 = (v7486 & v8893)
  t695 = extract<63:56>(v10092)
  t696 = extract<55:48>(v10092)
  t697 = extract<47:40>(v10092)
  t698 = extract<39:32>(v10092)
  t699 = extract<31:24>(v10092)
  t700 = extract<23:16>(v10092)
  t701 = extract<15:8>(v10092)
  t702 = extract<63:56>(v10167)
  t703 = extract<55:48>(v10167)
  t704 = extract<47:40>(v10167)
  t705 = extract<39:32>(v10167)
  t706 = extract<31:24>(v10167)
  t707 = extract<23:16>(v10167)
  t708 = extract<15:8>(v10167)
  t709 = extract<63:56>(v10404)
  t710 = extract<55:48>(v10404)
  t711 = extract<47:40>(v10404)
  t712 = extract<39:32>(v10404)
  t713 = extract<31:24>(v10404)
  t714 = extract<23:16>(v10404)
  t715 = extract<15:8>(v10404)
  t716 = extract<63:56>(v10685)
  t717 = extract<55:48>(v10685)
  t718 = extract<47:40>(v10685)
  t719 = extract<39:32>(v10685)
  t720 = extract<31:24>(v10685)
  t721 = extract<23:16>(v10685)
  t722 = extract<15:8>(v10685)
  t723 = extract<63:56>(v10742)
  t724 = extract<55:48>(v10742)
  t725 = extract<47:40>(v10742)
  t726 = extract<39:32>(v10742)
  t727 = extract<31:24>(v10742)
  t728 = extract<23:16>(v10742)
  t729 = extract<15:8>(v10742)
  t730 = extract<63:56>(v10768)
  t731 = extract<55:48>(v10768)
  t732 = extract<47:40>(v10768)
  t733 = extract<39:32>(v10768)
  t734 = extract<31:24>(v10768)
  t735 = extract<23:16>(v10768)
  t736 = extract<15:8>(v10768)
  t737 = extract<63:56>(v10781)
  t738 = extract<55:48>(v10781)
  t739 = extract<47:40>(v10781)
  t740 = extract<39:32>(v10781)
  t741 = extract<31:24>(v10781)
  t742 = extract<23:16>(v10781)
  t743 = extract<15:8>(v10781)
  t744 = extract<63:56>(v10794)
  t745 = extract<55:48>(v10794)
  t746 = extract<47:40>(v10794)
  t747 = extract<39:32>(v10794)
  t748 = extract<31:24>(v10794)
  t749 = extract<23:16>(v10794)
  t750 = extract<15:8>(v10794)
  t751 = extract<63:56>(v10807)
  t752 = extract<55:48>(v10807)
  t753 = extract<47:40>(v10807)
  t754 = extract<39:32>(v10807)
  t755 = extract<31:24>(v10807)
  t756 = extract<23:16>(v10807)
  t757 = extract<15:8>(v10807)
  t758 = extract<63:56>(v11013)
  t759 = extract<55:48>(v11013)
  t760 = extract<47:40>(v11013)
  t761 = extract<39:32>(v11013)
  t762 = extract<31:24>(v11013)
  t763 = extract<23:16>(v11013)
  t764 = extract<15:8>(v11013)
  t765 = extract<63:56>(v11032)
  t766 = extract<55:48>(v11032)
  t767 = extract<47:40>(v11032)
  t768 = extract<39:32>(v11032)
  t769 = extract<31:24>(v11032)
  t770 = extract<23:16>(v11032)
  t771 = extract<15:8>(v11032)
  t772 = extract<63:56>(v11073)
  t773 = extract<55:48>(v11073)
  t774 = extract<47:40>(v11073)
  t775 = extract<39:32>(v11073)
  t776 = extract<31:24>(v11073)
  t777 = extract<23:16>(v11073)
  t778 = extract<15:8>(v11073)
  t779 = extract<63:56>(v11126)
  t780 = extract<55:48>(v11126)
  t781 = extract<47:40>(v11126)
  t782 = extract<39:32>(v11126)
  t783 = extract<31:24>(v11126)
  t784 = extract<23:16>(v11126)
  t785 = extract<15:8>(v11126)
  t786 = extract<63:56>(v11257)
  t787 = extract<55:48>(v11257)
  t788 = extract<47:40>(v11257)
  t789 = extract<39:32>(v11257)
  t790 = extract<31:24>(v11257)
  t791 = extract<23:16>(v11257)
  t792 = extract<15:8>(v11257)
  t793 = extract<63:56>(v11289)
  t794 = extract<55:48>(v11289)
  t795 = extract<47:40>(v11289)
  t796 = extract<39:32>(v11289)
  t797 = extract<31:24>(v11289)
  t798 = extract<23:16>(v11289)
  t799 = extract<15:8>(v11289)
  t800 = extract<63:56>(v11287)
  t801 = extract<55:48>(v11287)
  t802 = extract<47:40>(v11287)
  t803 = extract<39:32>(v11287)
  t804 = extract<31:24>(v11287)
  t805 = extract<23:16>(v11287)
  t806 = extract<15:8>(v11287)
  t807 = extract<7:0>(v11453)
  t808 = (0x2 * extract<7:0>(v11453))
  t809 = (0x3 * extract<7:0>(v11453))
  t810 = (0x4 * extract<7:0>(v11453))
  t811 = (0x5 * extract<7:0>(v11453))
  t812 = (0x6 * extract<7:0>(v11453))
  t813 = (0x7 * extract<7:0>(v11453))
  t814 = (0x8 * extract<7:0>(v11453))
  t815 = (0x9 * extract<7:0>(v11453))
  t816 = (0xa * extract<7:0>(v11453))
  t817 = (0xb * extract<7:0>(v11453))
  t818 = (0xc * extract<7:0>(v11453))
  t819 = (0xd * extract<7:0>(v11453))
  t820 = (0xe * extract<7:0>(v11453))
  t821 = (0xf * extract<7:0>(v11453))
  t822 = (0x10 * extract<7:0>(v11453))
  t823 = (0x11 * extract<7:0>(v11453))
  t824 = (0x12 * extract<7:0>(v11453))
  t825 = (0x13 * extract<7:0>(v11453))
  t826 = (0x14 * extract<7:0>(v11453))
  t827 = (0x15 * extract<7:0>(v11453))
  t828 = (0x16 * extract<7:0>(v11453))
  t829 = (0x17 * extract<7:0>(v11453))
  t830 = (0x18 * extract<7:0>(v11453))
  t831 = (0x19 * extract<7:0>(v11453))
  t832 = (0x1a * extract<7:0>(v11453))
  t833 = (0x1b * extract<7:0>(v11453))
  t834 = (0x1c * extract<7:0>(v11453))
  t835 = (0x1d * extract<7:0>(v11453))
  t836 = (0x1e * extract<7:0>(v11453))
  t837 = (0x1f * extract<7:0>(v11453))
  t838 = (0x20 * extract<7:0>(v11453))
  t839 = (0x21 * extract<7:0>(v11453))
  t840 = (0x22 * extract<7:0>(v11453))
  t841 = (0x23 * extract<7:0>(v11453))
  t842 = (0x24 * extract<7:0>(v11453))
  t843 = (0x25 * extract<7:0>(v11453))
  t844 = (0x26 * extract<7:0>(v11453))
  t845 = (0x27 * extract<7:0>(v11453))
  t846 = (0x28 * extract<7:0>(v11453))
  t847 = (0x29 * extract<7:0>(v11453))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142586236: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14091a2da: mov rbp, rsp
    rbp = v2770;

    // 0x14091a2e4: mov rdx, r12
    rdx = v2673;

    // 0x14091a2e7: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14091a2f3: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14091a30f: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14091a36e: mov r15, rcx
    r15 = v2929;

    // 0x14091a37b: mov rdi, r10
    rdi = v2828;

    // 0x14091a37e: xor rdi, rax
    rdi = v2933;

    // 0x14091a385: mov rcx, rdi
    rcx = v2944;

    // 0x14091a38c: mov r14, rdi
    r14 = v2944;

    // 0x14091a3a0: mov r8, r10
    r8 = v2828;

    // 0x14091a3a3: xor r8, rsi
    r8 = v2973;

    // 0x14091a3aa: mov rcx, r8
    rcx = v2984;

    // 0x14091a3b1: mov r9, r8
    r9 = v2984;

    // 0x14091a3e7: mov rdi, r10
    rdi = v2828;

    // 0x14091a3ea: xor rdi, rax
    rdi = v3051;

    // 0x14091a3f1: mov rcx, rdi
    rcx = v3073;

    // 0x14091a3f8: mov r8, rdi
    r8 = v3073;

    // 0x14091a42f: mov rdi, r10
    rdi = v2828;

    // 0x14091a432: xor rdi, rsi
    rdi = v3156;

    // 0x14091a439: mov rcx, rdi
    rcx = v3167;

    // 0x14091a440: mov r8, rdi
    r8 = v3167;

    // 0x14091a46f: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x14091a480: mov rdi, rcx
    rdi = v3246;

    // 0x14091a483: mov r9, rcx
    r9 = v3246;

    // 0x14091a486: xor rdi, rax
    rdi = t1;

    // 0x14091a489: imul rdi, rax
    rdi = t2;

    // 0x14091a48d: mov rcx, rdi
    rcx = v3261;

    // 0x14091a490: shr rcx, 0x3c
    rcx = t3;

    // 0x14091a494: mov r10, rdi
    r10 = v3261;

    // 0x14091a497: shr r10, 0x20
    r10 = t4;

    // 0x14091a49b: shr r10, cl
    r10 = t5;

    // 0x14091a4a8: mov r8, r9
    r8 = v3252;

    // 0x14091a4ab: mov r14, r9
    r14 = v3252;

    // 0x14091a4ae: xor r8, rsi
    r8 = t6;

    // 0x14091a4b1: imul r8, rsi
    r8 = t7;

    // 0x14091a4b5: mov rcx, r8
    rcx = v3303;

    // 0x14091a4b8: shr rcx, 0x3c
    rcx = t8;

    // 0x14091a4bc: mov r9, r8
    r9 = v3303;

    // 0x14091a4bf: shr r9, 0x20
    r9 = t9;

    // 0x14091a4c3: shr r9, cl
    r9 = t10;

    // 0x14091a4c6: xor r10, rdi
    r10 = t11;

    // 0x14091a4c9: imul r10, rax
    r10 = t12;

    // 0x14091a4cd: xor r9, r8
    r9 = t13;

    // 0x14091a4d0: imul r9, rsi
    r9 = t14;

    // 0x14091a4d4: xor r9, r10
    r9 = t15;

    // 0x14091a4e1: xor rax, r9
    rax = t16;

    // 0x14091a4f2: mov rdi, r14
    rdi = v3294;

    // 0x14091a4f5: xor rdi, rsi
    rdi = t17;

    // 0x14091a4f8: imul rdi, rsi
    rdi = t18;

    // 0x14091a4fc: mov rcx, rdi
    rcx = v3392;

    // 0x14091a4ff: shr rcx, 0x3c
    rcx = t19;

    // 0x14091a503: mov r8, rdi
    r8 = v3392;

    // 0x14091a506: shr r8, 0x20
    r8 = t20;

    // 0x14091a50a: shr r8, cl
    r8 = t21;

    // 0x14091a50d: xor r8, rdi
    r8 = t22;

    // 0x14091a510: imul r8, rsi
    r8 = t23;

    // 0x14091a51b: xor r8, r10
    r8 = t24;

    // 0x14091a528: xor rcx, r8
    rcx = t25;

    // 0x14091a53c: or rcx, rax
    rcx = t26;

    // 0x14091a53f: sete al
    rax = t27;

    // 0x14091a54c: mov rdi, r14
    rdi = v3294;

    // 0x14091a54f: xor rdi, rsi
    rdi = t28;

    // 0x14091a552: imul rdi, rsi
    rdi = t29;

    // 0x14091a556: mov rcx, rdi
    rcx = v3503;

    // 0x14091a559: shr rcx, 0x3c
    rcx = t30;

    // 0x14091a55d: mov r8, rdi
    r8 = v3503;

    // 0x14091a560: shr r8, 0x20
    r8 = t31;

    // 0x14091a564: shr r8, cl
    r8 = t32;

    // 0x14091a567: xor r8, rdi
    r8 = t33;

    // 0x14091a56a: imul r8, rsi
    r8 = t34;

    // 0x14091a56e: and al, r15b
    rax = t35;

    // 0x14091a571: xor r8, r10
    r8 = t36;

    // 0x14091a586: sete cl
    rcx = t37;

    // 0x14091a5a0: mov r9, rcx
    r9 = v3591;

    // 0x14091a5a3: mov r8, rcx
    r8 = v3591;

    // 0x14091a5ad: mov rcx, r9
    rcx = v3606;

    // 0x14091a5b4: mov rdi, r9
    rdi = v3606;

    // 0x14091a5c8: mov r14, r8
    r14 = v3597;

    // 0x14091a5cb: mov r10, r8
    r10 = v3597;

    // 0x14091a5d5: mov rcx, r14
    rcx = v3648;

    // 0x14091a5dc: mov r8, r14
    r8 = v3648;

    // 0x14091a5f7: mov r9, r8
    r9 = v3695;

    // 0x14091a611: mov r8, r10
    r8 = v3639;

    // 0x14091a61b: mov rdi, r10
    rdi = v3639;

    // 0x14091a625: mov rcx, rdi
    rcx = v3741;

    // 0x14091a62c: mov r14, rdi
    r14 = v3741;

    // 0x14091a640: mov r10, r9
    r10 = v3706;

    // 0x14091a661: mov rdi, r8
    rdi = v3719;

    // 0x14091a66b: mov rcx, rdi
    rcx = v3821;

    // 0x14091a672: mov r14, rdi
    r14 = v3821;

    // 0x14091a696: mov r8, qword ptr [rbp - 0x78]
    r8 = v2899;

    // 0x14091a6ac: mov r10, rdx
    r10 = v2792;

    // 0x14091a6af: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x14091a6c0: mov r9, rax
    r9 = v3924;

    // 0x14091a6c3: mov rdx, rax
    rdx = v3924;

    // 0x14091a6c6: xor r9, rsi
    r9 = t38;

    // 0x14091a6c9: imul r9, rsi
    r9 = t39;

    // 0x14091a6cd: mov rcx, r9
    rcx = v3939;

    // 0x14091a6d0: shr rcx, 0x3c
    rcx = t40;

    // 0x14091a6d4: mov rax, r9
    rax = v3939;

    // 0x14091a6d7: shr rax, 0x20
    rax = t41;

    // 0x14091a6db: shr rax, cl
    rax = t42;

    // 0x14091a6de: xor rax, r9
    rax = t43;

    // 0x14091a6e1: imul rax, rsi
    rax = t44;

    // 0x14091a6ef: mov r9, rdx
    r9 = v3930;

    // 0x14091a6f2: xor r9, rsi
    r9 = t45;

    // 0x14091a6f5: imul r9, rsi
    r9 = t46;

    // 0x14091a6f9: mov rcx, r9
    rcx = v3990;

    // 0x14091a6fc: shr rcx, 0x3c
    rcx = t47;

    // 0x14091a700: mov r14, r9
    r14 = v3990;

    // 0x14091a703: shr r14, 0x20
    r14 = t48;

    // 0x14091a707: shr r14, cl
    r14 = t49;

    // 0x14091a70a: xor r14, r9
    r14 = t50;

    // 0x14091a70d: imul r14, rsi
    r14 = t51;

    // 0x14091a711: xor rax, r14
    rax = t52;

    // 0x14091a71e: mov r15, rdx
    r15 = v3930;

    // 0x14091a728: xor r15, rsi
    r15 = t53;

    // 0x14091a72b: imul r15, rsi
    r15 = t54;

    // 0x14091a72f: mov rcx, r15
    rcx = v4059;

    // 0x14091a732: shr rcx, 0x3c
    rcx = t55;

    // 0x14091a736: mov r9, r15
    r9 = v4059;

    // 0x14091a739: shr r9, 0x20
    r9 = t56;

    // 0x14091a73d: shr r9, cl
    r9 = t57;

    // 0x14091a74a: xor rcx, rax
    rcx = t58;

    // 0x14091a74d: xor r9, r15
    r9 = t59;

    // 0x14091a750: imul r9, rsi
    r9 = t60;

    // 0x14091a754: xor r9, r14
    r9 = t61;

    // 0x14091a765: xor rax, r9
    rax = t62;

    // 0x14091a768: or rax, rcx
    rax = t63;

    // 0x14091a775: mov r9, rdx
    r9 = v3930;

    // 0x14091a778: xor r9, rsi
    r9 = t64;

    // 0x14091a77b: imul r9, rsi
    r9 = t65;

    // 0x14091a77f: mov rcx, r9
    rcx = v4153;

    // 0x14091a782: shr rcx, 0x3c
    rcx = t66;

    // 0x14091a786: mov r15, r9
    r15 = v4153;

    // 0x14091a789: shr r15, 0x20
    r15 = t67;

    // 0x14091a78d: shr r15, cl
    r15 = t68;

    // 0x14091a790: xor r15, r9
    r15 = t69;

    // 0x14091a793: imul r15, rsi
    r15 = t70;

    // 0x14091a797: xor r15, r14
    r15 = t71;

    // 0x14091a7a4: xor rcx, r15
    rcx = t72;

    // 0x14091a7a7: mov r9, qword ptr [rbp - 0x28]
    r9 = v3909;

    // 0x14091a7b2: mov r14, r8
    r14 = v3884;

    // 0x14091a7bb: or rcx, rax
    rcx = t73;

    // 0x14091a7c3: sete al
    rax = t74;

    // 0x14091a7d5: mov rdx, rax
    rdx = v4251;

    // 0x14091a7d8: or rdx, rcx
    rdx = v4269;

    // 0x14091a7f2: or rax, rcx
    rax = v4315;

    // 0x14091a7f5: or rax, r9
    rax = v4211;

    // 0x14091a7f8: or rax, rdx
    rax = v4284;

    // 0x14091a7fb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3228;

    // 0x14091a7ff: or rcx, qword ptr [rbp - 0x30]
    rcx = v3573;

    // 0x14091a803: or rcx, rax
    rcx = v4342;

    // 0x14091a81e: add rcx, rax
    rcx = v4371;

    // 0x14091a830: imul rcx, qword ptr [r10 + 0x120]
    rcx = t75;

    // 0x14091a83f: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x14091a846: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x14091a851: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x14091a85c: mov r8, qword ptr [r10 + 0x50]
    r8 = v2054;

    // 0x14091a860: mov r15, qword ptr [r10 + 0xc0]
    r15 = v2390;

    // 0x14091a867: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x14091a875: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x14091a883: mov rax, qword ptr [rbp - 0x10]
    rax = v2867;

    // 0x14091a9d1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x14091a9db: mov rsi, rax
    rsi = v4904;

    // 0x14091aa62: mov r10, r14
    r10 = v4229;

    // 0x14091aa79: sub rsi, rcx
    rsi = v5085;

    // 0x14091aa9d: mov rax, r15
    rax = v4450;

    // 0x14091aab6: mov r14, rax
    r14 = v5139;

    // 0x14091aaca: add r9, r15
    r9 = v5179;

    // 0x14091aacd: add rcx, r12
    rcx = v2839;

    // 0x14091ab2a: sub rsi, rdi
    rsi = v5289;

    // 0x14091ab4e: mov rsi, qword ptr [rax + r12]
    rsi = v5191;

    // 0x14091ab52: add r12, rdi
    r12 = v2839;

    // 0x14091ab55: sub r15, rdi
    r15 = v5324;

    // 0x14091ab5c: add r12, r9
    r12 = v5338;

    // 0x14091ab5f: sub r15, r9
    r15 = v5346;

    // 0x14091ab87: sub r8, r14
    r8 = t76;

    // 0x14091ab8a: sub r8, rdi
    r8 = t77;

    // 0x14091ab97: add r9, r8
    r9 = t78;

    // 0x14091abae: sub rcx, r9
    rcx = v5454;

    // 0x14091abc9: add rdi, r9
    rdi = v5488;

    // 0x14091abe3: mov r15, qword ptr [rbp - 0x68]
    r15 = v2828;

    // 0x14091abe7: xor r15, rdi
    r15 = v5514;

    // 0x14091abee: mov rcx, r15
    rcx = v5525;

    // 0x14091abf5: mov r13, r15
    r13 = v5525;

    // 0x14091abff: add r9, rax
    r9 = v5506;

    // 0x14091ac28: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3294;

    // 0x14091ac2c: xor rdi, rdx
    rdi = t79;

    // 0x14091ac2f: imul rdi, rdx
    rdi = t80;

    // 0x14091ac33: mov rcx, rdi
    rcx = v5612;

    // 0x14091ac36: shr rcx, 0x3c
    rcx = t81;

    // 0x14091ac3a: mov r9, rdi
    r9 = v5612;

    // 0x14091ac3d: shr r9, 0x20
    r9 = t82;

    // 0x14091ac41: shr r9, cl
    r9 = t83;

    // 0x14091ac44: xor r9, rdi
    r9 = t84;

    // 0x14091ac47: imul r9, rdx
    r9 = t85;

    // 0x14091ac4b: xor r9, qword ptr [rbp - 0xd0]
    r9 = t86;

    // 0x14091ac61: sub rcx, rax
    rcx = v5663;

    // 0x14091ac64: mov r14, qword ptr [rbp - 0x40]
    r14 = v4302;

    // 0x14091ac6c: add rcx, rax
    rcx = v5659;

    // 0x14091ac6f: sub r9, rcx
    r9 = v5652;

    // 0x14091ac7c: add rbx, r9
    rbx = t87;

    // 0x14091ac7f: mov r13, qword ptr [rbp - 0x30]
    r13 = v3573;

    // 0x14091ac87: add rbx, rcx
    rbx = v5679;

    // 0x14091ac94: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3639;

    // 0x14091aca2: mov rcx, rdx
    rcx = v5730;

    // 0x14091aca9: mov r10, rdx
    r10 = v5730;

    // 0x14091accb: sub rax, rbx
    rax = v5777;

    // 0x14091acd3: mov rdi, r10
    rdi = v5770;

    // 0x14091acd6: sub rdi, rbx
    rdi = v5791;

    // 0x14091acd9: sub rdi, rax
    rdi = v5793;

    // 0x14091ace6: mov r11, qword ptr [rbp - 0x90]
    r11 = v3930;

    // 0x14091aced: mov r9, r11
    r9 = v5811;

    // 0x14091acf0: xor r9, rdx
    r9 = t88;

    // 0x14091acf3: imul r9, rdx
    r9 = t89;

    // 0x14091acf7: mov rcx, r9
    rcx = v5822;

    // 0x14091acfa: shr rcx, 0x3c
    rcx = t90;

    // 0x14091acfe: mov r8, r9
    r8 = v5822;

    // 0x14091ad01: shr r8, 0x20
    r8 = t91;

    // 0x14091ad05: shr r8, cl
    r8 = t92;

    // 0x14091ad15: xor r8, r9
    r8 = t93;

    // 0x14091ad18: imul r8, rdx
    r8 = t94;

    // 0x14091ad1c: xor r8, qword ptr [rbp - 0x80]
    r8 = t95;

    // 0x14091ad20: mov r12, qword ptr [rbp - 0x28]
    r12 = v4211;

    // 0x14091ad2c: add rdx, rbx
    rdx = v5711;

    // 0x14091ad2f: mov rdi, r8
    rdi = v5872;

    // 0x14091ad32: sub rdi, rbx
    rdi = v5895;

    // 0x14091ad35: sub rdi, rax
    rdi = v5897;

    // 0x14091ad38: sub rdi, rcx
    rdi = v5905;

    // 0x14091ad45: sub rax, rdx
    rax = v5921;

    // 0x14091ad4d: sub rdi, rax
    rdi = v5913;

    // 0x14091ad5a: add r9, rdi
    r9 = t96;

    // 0x14091ad5d: add rdx, qword ptr [rbp - 0x58]
    rdx = v4409;

    // 0x14091ad61: add rdx, rax
    rdx = v5953;

    // 0x14091ad76: add r15, r9
    r15 = v5971;

    // 0x14091ad87: and rax, r11
    rax = t97;

    // 0x14091ad8a: add rax, rax
    rax = t98;

    // 0x14091ad97: add rdi, r11
    rdi = t99;

    // 0x14091ad9a: mov rdx, rdi
    rdx = v6021;

    // 0x14091ad9d: sub rdi, rax
    rdi = t100;

    // 0x14091ada0: mov rax, r13
    rax = v5705;

    // 0x14091ada3: or rax, r14
    rax = v5673;

    // 0x14091adb0: mov rbx, r11
    rbx = v5811;

    // 0x14091adb3: and rbx, r9
    rbx = t101;

    // 0x14091adb6: and rdx, r9
    rdx = t102;

    // 0x14091adb9: mov r14, r11
    r14 = v5811;

    // 0x14091adbc: shr r14, 0x2a
    r14 = t103;

    // 0x14091adc0: shr r11, 0x29
    r11 = t104;

    // 0x14091adc4: and r11d, 0x317413
    r11 = t105;

    // 0x14091adce: adc r14d, 0
    r14 = t106;

    // 0x14091add2: and rdi, r9
    rdi = t107;

    // 0x14091add8: sbb r14d, r11d
    r14 = t108;

    // 0x14091addb: add r14d, 0x18ba09
    r14 = t109;

    // 0x14091ade2: shl r14, 0x2a
    r14 = t110;

    // 0x14091ade6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4422;

    // 0x14091aded: sub rdi, rcx
    rdi = t111;

    // 0x14091adf0: add rdi, r14
    rdi = t112;

    // 0x14091adf7: add rcx, rdi
    rcx = v6147;

    // 0x14091ae04: sub rax, rcx
    rax = t113;

    // 0x14091ae0c: sub rsi, rcx
    rsi = t114;

    // 0x14091ae0f: lea rdx, [rcx + rax]
    rdx = v6169;

    // 0x14091ae13: add rdi, rax
    rdi = v6187;

    // 0x14091ae16: sub rsi, rax
    rsi = v6191;

    // 0x14091ae1c: mov r13, r12
    r13 = v5879;

    // 0x14091ae23: add rdx, rdi
    rdx = v6199;

    // 0x14091ae26: sub rsi, rdi
    rsi = v6209;

    // 0x14091ae29: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4284;

    // 0x14091ae34: add rsi, rdx
    rsi = v6231;

    // 0x14091ae37: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3922;

    // 0x14091ae51: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2807;

    // 0x14091ae58: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4435;

    // 0x14091ae5f: sub rax, rsi
    rax = t115;

    // 0x14091ae6c: add rdx, rax
    rdx = t116;

    // 0x14091ae73: add rdx, rsi
    rdx = v6296;

    // 0x14091ae85: mov rdx, rdi
    rdx = v6287;

    // 0x14091ae96: or rdx, r13
    rdx = v6361;

    // 0x14091ae99: mov rsi, rdx
    rsi = v6368;

    // 0x14091ae9c: or rdx, r14
    rdx = v6368;

    // 0x14091aea9: imul rdi, rdx
    rdi = v6384;

    // 0x14091aeba: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4465;

    // 0x14091aec1: imul rdx, rdi
    rdx = v6400;

    // 0x14091aec5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4452;

    // 0x14091aecc: sub rdi, rcx
    rdi = t117;

    // 0x14091aed3: add rdi, rcx
    rdi = v6406;

    // 0x14091aee8: add rdi, qword ptr [rbp - 0x68]
    rdi = v6439;

    // 0x14091aef6: mov r15, qword ptr [rbp - 0x88]
    r15 = v5175;

    // 0x14091af08: imul rsi, rdi
    rsi = v6457;

    // 0x14091af30: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4269;

    // 0x14091af38: sub rdi, r11
    rdi = v6501;

    // 0x14091af3b: add rsi, r11
    rsi = v6509;

    // 0x14091af4b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4251;

    // 0x14091af53: add r9, rdi
    r9 = v6551;

    // 0x14091af5e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4394;

    // 0x14091af75: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3294;

    // 0x14091af79: sub rax, rsi
    rax = t118;

    // 0x14091af86: add rdx, rax
    rdx = t119;

    // 0x14091af8d: add rdx, rsi
    rdx = v6598;

    // 0x14091afa2: mov r9, qword ptr [rbp - 8]
    r9 = v4315;

    // 0x14091afb4: add rdx, rax
    rdx = v6649;

    // 0x14091afba: add rax, r8
    rax = v5872;

    // 0x14091afc1: sub rax, rdx
    rax = v6667;

    // 0x14091afce: add rsi, rax
    rsi = t120;

    // 0x14091afdf: add rax, qword ptr [rbp - 0x58]
    rax = v4409;

    // 0x14091afe3: add rax, rdx
    rax = v6703;

    // 0x14091aff7: add rdx, rsi
    rdx = v6721;

    // 0x14091b00c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3228;

    // 0x14091b02c: add rdx, rsi
    rdx = v6766;

    // 0x14091b034: sub rsi, rdx
    rsi = v6762;

    // 0x14091b041: add rdi, rsi
    rdi = v6788;

    // 0x14091b049: sub rsi, rdi
    rsi = v6780;

    // 0x14091b056: add r8, rsi
    r8 = v6810;

    // 0x14091b05d: sub rsi, r8
    rsi = v6802;

    // 0x14091b06a: add r9, rsi
    r9 = v6832;

    // 0x14091b071: sub rsi, r9
    rsi = v6824;

    // 0x14091b07e: add r10, rsi
    r10 = v6854;

    // 0x14091b085: sub rsi, r10
    rsi = v6846;

    // 0x14091b092: add r11, rsi
    r11 = v6876;

    // 0x14091b099: add rax, r15
    rax = v6451;

    // 0x14091b09c: add rax, rdx
    rax = v6890;

    // 0x14091b09f: add rax, rdi
    rax = v6898;

    // 0x14091b0a2: add rax, r8
    rax = v6906;

    // 0x14091b0a5: add rax, r9
    rax = v6914;

    // 0x14091b0a8: add rax, r10
    rax = v6922;

    // 0x14091b0ab: add rax, r11
    rax = v6930;

    // 0x14091b0c6: pop rbp
    rbp = v2057;

    // 0x1421315fb: mov rbp, rsp
    rbp = v6977;

    // 0x142131605: mov r9, qword ptr [r12 + 0x198]
    r9 = v6733;

    // 0x14213162c: mov r10, rcx
    r10 = v7027;

    // 0x142131633: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142131697: add r8, rcx
    r8 = v7158;

    // 0x1421316d3: mov r11, r9
    r11 = v6999;

    // 0x1421316d6: mov r10, qword ptr [r12 + 0x158]
    r10 = v6402;

    // 0x1421316f0: mov rsi, r10
    rsi = v7258;

    // 0x1421316f3: xor rsi, rax
    rsi = t121;

    // 0x1421316f6: imul rsi, rax
    rsi = t122;

    // 0x1421316fa: mov rcx, rsi
    rcx = v7284;

    // 0x1421316fd: shr rcx, 0x3c
    rcx = t123;

    // 0x142131701: mov rdi, rsi
    rdi = v7284;

    // 0x142131704: shr rdi, 0x20
    rdi = t124;

    // 0x142131708: shr rdi, cl
    rdi = t125;

    // 0x14213170b: xor rdi, rsi
    rdi = t126;

    // 0x14213170e: mov r9, rdi
    r9 = v7313;

    // 0x14213171b: mov rdi, r10
    rdi = v7258;

    // 0x14213171e: xor rdi, rsi
    rdi = t127;

    // 0x142131721: imul rdi, rsi
    rdi = t128;

    // 0x142131725: mov rcx, rdi
    rcx = v7333;

    // 0x142131728: shr rcx, 0x3c
    rcx = t129;

    // 0x14213172c: mov r8, rdi
    r8 = v7333;

    // 0x14213172f: shr r8, 0x20
    r8 = t130;

    // 0x142131733: shr r8, cl
    r8 = t131;

    // 0x142131736: imul r9, rax
    r9 = t132;

    // 0x14213173a: xor r8, rdi
    r8 = t133;

    // 0x14213173d: imul r8, rsi
    r8 = t134;

    // 0x142131741: xor r8, r9
    r8 = t135;

    // 0x142131753: sete sil
    rsi = t136;

    // 0x142131761: mov rdi, r10
    rdi = v7258;

    // 0x142131764: xor rdi, rax
    rdi = t137;

    // 0x142131767: imul rdi, rax
    rdi = t138;

    // 0x14213176b: mov rcx, rdi
    rcx = v7414;

    // 0x14213176e: shr rcx, 0x3c
    rcx = t139;

    // 0x142131772: mov r8, rdi
    r8 = v7414;

    // 0x142131775: shr r8, 0x20
    r8 = t140;

    // 0x142131779: shr r8, cl
    r8 = t141;

    // 0x14213177c: xor r8, rdi
    r8 = t142;

    // 0x14213177f: imul r8, rax
    r8 = t143;

    // 0x142131783: xor r8, r9
    r8 = t144;

    // 0x14213179f: sete al
    rax = t145;

    // 0x1421317a2: and eax, esi
    rax = t146;

    // 0x1421317b5: mov rdi, r10
    rdi = v7258;

    // 0x1421317b8: xor rdi, rsi
    rdi = t147;

    // 0x1421317bb: imul rdi, rsi
    rdi = t148;

    // 0x1421317bf: mov rcx, rdi
    rcx = v7516;

    // 0x1421317c2: shr rcx, 0x3c
    rcx = t149;

    // 0x1421317c6: mov r8, rdi
    r8 = v7516;

    // 0x1421317c9: shr r8, 0x20
    r8 = t150;

    // 0x1421317cd: shr r8, cl
    r8 = t151;

    // 0x1421317d0: xor r8, rdi
    r8 = t152;

    // 0x1421317d3: imul r8, rsi
    r8 = t153;

    // 0x1421317d7: xor r8, r9
    r8 = t154;

    // 0x1421317e9: sete al
    rax = t155;

    // 0x1421317f2: mov rax, qword ptr [r12 + 0xf0]
    rax = v6555;

    // 0x142131804: mov rdi, rax
    rdi = v7589;

    // 0x142131807: xor rdi, rsi
    rdi = v7591;

    // 0x14213180e: mov rcx, rdi
    rcx = v7602;

    // 0x142131815: mov r8, rdi
    r8 = v7602;

    // 0x142131826: mov r9, r8
    r9 = v7638;

    // 0x142131833: mov rdi, rax
    rdi = v7589;

    // 0x142131836: xor rdi, rsi
    rdi = v7644;

    // 0x14213183d: mov rcx, rdi
    rcx = v7655;

    // 0x142131844: mov r8, rdi
    r8 = v7655;

    // 0x142131858: mov rbx, r9
    rbx = v7642;

    // 0x142131872: mov r8, rax
    r8 = v7589;

    // 0x142131879: xor r8, rsi
    r8 = v7713;

    // 0x142131880: mov rcx, r8
    rcx = v7735;

    // 0x142131887: mov r9, r8
    r9 = v7735;

    // 0x1421318bf: mov r8, rax
    r8 = v7589;

    // 0x1421318c2: xor r8, rdi
    r8 = v7818;

    // 0x1421318c9: mov rcx, r8
    rcx = v7829;

    // 0x1421318d0: mov r9, r8
    r9 = v7829;

    // 0x1421318f6: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142131908: mov r8, r13
    r8 = v7895;

    // 0x14213190b: xor r8, rdi
    r8 = t156;

    // 0x14213190e: imul r8, rdi
    r8 = t157;

    // 0x142131912: mov rcx, r8
    rcx = v7908;

    // 0x142131915: shr rcx, 0x3c
    rcx = t158;

    // 0x142131919: mov r9, r8
    r9 = v7908;

    // 0x14213191c: shr r9, 0x20
    r9 = t159;

    // 0x142131920: shr r9, cl
    r9 = t160;

    // 0x142131929: xor r9, r8
    r9 = t161;

    // 0x14213192c: imul r9, rdi
    r9 = t162;

    // 0x14213193a: mov rdi, r13
    rdi = v7895;

    // 0x14213193d: xor rdi, rsi
    rdi = t163;

    // 0x142131940: imul rdi, rsi
    rdi = t164;

    // 0x142131944: mov rcx, rdi
    rcx = v7977;

    // 0x142131947: shr rcx, 0x3c
    rcx = t165;

    // 0x14213194b: mov r8, rdi
    r8 = v7977;

    // 0x14213194e: shr r8, 0x20
    r8 = t166;

    // 0x142131952: shr r8, cl
    r8 = t167;

    // 0x142131955: xor r8, rdi
    r8 = t168;

    // 0x142131958: imul r8, rsi
    r8 = t169;

    // 0x142131961: xor r8, r9
    r8 = t170;

    // 0x142131964: mov rax, r9
    rax = v7962;

    // 0x142131973: xor rdi, r8
    rdi = t171;

    // 0x142131976: setne cl
    rcx = t172;

    // 0x142131987: mov r9, r13
    r9 = v7895;

    // 0x14213198a: xor r9, r8
    r9 = t173;

    // 0x14213198d: imul r9, r8
    r9 = t174;

    // 0x142131991: mov rcx, r9
    rcx = v8075;

    // 0x142131994: shr rcx, 0x3c
    rcx = t175;

    // 0x142131998: mov rbx, r9
    rbx = v8075;

    // 0x14213199b: shr rbx, 0x20
    rbx = t176;

    // 0x14213199f: shr rbx, cl
    rbx = t177;

    // 0x1421319a2: xor rbx, r9
    rbx = t178;

    // 0x1421319a5: imul rbx, r8
    rbx = t179;

    // 0x1421319a9: xor rbx, rax
    rbx = t180;

    // 0x1421319bc: xor r8, rbx
    r8 = t181;

    // 0x1421319bf: setne cl
    rcx = t182;

    // 0x1421319d0: mov rbx, r13
    rbx = v7895;

    // 0x1421319d3: xor rbx, r9
    rbx = t183;

    // 0x1421319d6: imul rbx, r9
    rbx = t184;

    // 0x1421319da: mov rcx, rbx
    rcx = v8173;

    // 0x1421319dd: shr rcx, 0x3c
    rcx = t185;

    // 0x1421319e1: mov r14, rbx
    r14 = v8173;

    // 0x1421319e4: shr r14, 0x20
    r14 = t186;

    // 0x1421319e8: shr r14, cl
    r14 = t187;

    // 0x1421319eb: xor r14, rbx
    r14 = t188;

    // 0x1421319ee: imul r14, r9
    r14 = t189;

    // 0x1421319f2: xor r14, rax
    r14 = t190;

    // 0x142131a01: xor rcx, r14
    rcx = t191;

    // 0x142131a04: setne al
    rax = t192;

    // 0x142131a0b: or r8, rdi
    r8 = t193;

    // 0x142131a0e: or r8, rcx
    r8 = t194;

    // 0x142131a16: sete al
    rax = t195;

    // 0x142131a19: and eax, edx
    rax = t196;

    // 0x142131a29: mov r8, r13
    r8 = v7895;

    // 0x142131a2c: xor r8, rdx
    r8 = t197;

    // 0x142131a2f: imul r8, rdx
    r8 = t198;

    // 0x142131a33: mov rcx, r8
    rcx = v8297;

    // 0x142131a36: shr rcx, 0x3c
    rcx = t199;

    // 0x142131a3a: mov r15, r8
    r15 = v8297;

    // 0x142131a3d: shr r15, 0x20
    r15 = t200;

    // 0x142131a41: shr r15, cl
    r15 = t201;

    // 0x142131a44: xor r15, r8
    r15 = t202;

    // 0x142131a51: mov rbx, r13
    rbx = v7895;

    // 0x142131a54: xor rbx, r9
    rbx = t203;

    // 0x142131a57: imul rbx, r9
    rbx = t204;

    // 0x142131a5b: mov rcx, rbx
    rcx = v8344;

    // 0x142131a5e: shr rcx, 0x3c
    rcx = t205;

    // 0x142131a62: mov r8, rbx
    r8 = v8344;

    // 0x142131a65: shr r8, 0x20
    r8 = t206;

    // 0x142131a69: shr r8, cl
    r8 = t207;

    // 0x142131a6c: imul r15, rdx
    r15 = t208;

    // 0x142131a70: xor r8, rbx
    r8 = t209;

    // 0x142131a73: imul r8, r9
    r8 = t210;

    // 0x142131a77: xor r8, r15
    r8 = t211;

    // 0x142131a84: mov r9, r13
    r9 = v7895;

    // 0x142131a87: xor r9, rdx
    r9 = t212;

    // 0x142131a8a: imul r9, rdx
    r9 = t213;

    // 0x142131a8e: mov rcx, r9
    rcx = v8406;

    // 0x142131a91: shr rcx, 0x3c
    rcx = t214;

    // 0x142131a95: mov rbx, r9
    rbx = v8406;

    // 0x142131a98: shr rbx, 0x20
    rbx = t215;

    // 0x142131a9c: shr rbx, cl
    rbx = t216;

    // 0x142131aa9: xor rcx, r8
    rcx = t217;

    // 0x142131aac: xor rbx, r9
    rbx = t218;

    // 0x142131aaf: imul rbx, rdx
    rbx = t219;

    // 0x142131ab3: xor rbx, r15
    rbx = t220;

    // 0x142131ac0: xor r8, rbx
    r8 = t221;

    // 0x142131ac3: or r8, rcx
    r8 = t222;

    // 0x142131ad0: mov r9, r13
    r9 = v7895;

    // 0x142131ad3: xor r9, rdx
    r9 = t223;

    // 0x142131ad6: imul r9, rdx
    r9 = t224;

    // 0x142131ada: mov rcx, r9
    rcx = v8489;

    // 0x142131add: shr rcx, 0x3c
    rcx = t225;

    // 0x142131ae1: mov rbx, r9
    rbx = v8489;

    // 0x142131ae4: shr rbx, 0x20
    rbx = t226;

    // 0x142131ae8: shr rbx, cl
    rbx = t227;

    // 0x142131aeb: xor rbx, r9
    rbx = t228;

    // 0x142131aee: imul rbx, rdx
    rbx = t229;

    // 0x142131af2: xor rbx, r15
    rbx = t230;

    // 0x142131aff: xor rcx, rbx
    rcx = t231;

    // 0x142131b05: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7027;

    // 0x142131b0e: or rcx, r8
    rcx = t232;

    // 0x142131b11: sete bl
    rbx = t233;

    // 0x142131b24: mov r8, r10
    r8 = v7258;

    // 0x142131b27: xor r8, rbx
    r8 = t234;

    // 0x142131b2a: imul r8, rbx
    r8 = t235;

    // 0x142131b2e: mov rcx, r8
    rcx = v8601;

    // 0x142131b31: shr rcx, 0x3c
    rcx = t236;

    // 0x142131b35: mov r9, r8
    r9 = v8601;

    // 0x142131b38: shr r9, 0x20
    r9 = t237;

    // 0x142131b3c: shr r9, cl
    r9 = t238;

    // 0x142131b3f: xor r9, r8
    r9 = t239;

    // 0x142131b53: mov r12, r10
    r12 = v7258;

    // 0x142131b56: xor r12, r14
    r12 = t240;

    // 0x142131b59: imul r12, r14
    r12 = t241;

    // 0x142131b5d: mov rcx, r12
    rcx = v8659;

    // 0x142131b60: shr rcx, 0x3c
    rcx = t242;

    // 0x142131b64: mov r8, r12
    r8 = v8659;

    // 0x142131b67: shr r8, 0x20
    r8 = t243;

    // 0x142131b6b: shr r8, cl
    r8 = t244;

    // 0x142131b6e: imul r9, rbx
    r9 = t245;

    // 0x142131b72: xor r8, r12
    r8 = t246;

    // 0x142131b75: imul r8, r14
    r8 = t247;

    // 0x142131b79: xor r9, r8
    r9 = t248;

    // 0x142131b86: mov r14, r10
    r14 = v7258;

    // 0x142131b90: xor r14, rbx
    r14 = t249;

    // 0x142131b93: imul r14, rbx
    r14 = t250;

    // 0x142131b97: mov rcx, r14
    rcx = v8732;

    // 0x142131b9a: shr rcx, 0x3c
    rcx = t251;

    // 0x142131b9e: mov r12, r14
    r12 = v8732;

    // 0x142131ba1: shr r12, 0x20
    r12 = t252;

    // 0x142131ba5: shr r12, cl
    r12 = t253;

    // 0x142131bb2: xor rcx, r9
    rcx = t254;

    // 0x142131bb5: xor r12, r14
    r12 = t255;

    // 0x142131bb8: imul r12, rbx
    r12 = t256;

    // 0x142131bbc: xor r12, r8
    r12 = t257;

    // 0x142131bc9: xor r9, r12
    r9 = t258;

    // 0x142131bcc: or r9, rcx
    r9 = t259;

    // 0x142131bd9: xor r10, rbx
    r10 = t260;

    // 0x142131bdc: imul r10, rbx
    r10 = t261;

    // 0x142131be0: mov rcx, r10
    rcx = v8813;

    // 0x142131be3: shr rcx, 0x3c
    rcx = t262;

    // 0x142131be7: mov r12, r10
    r12 = v8813;

    // 0x142131bea: shr r12, 0x20
    r12 = t263;

    // 0x142131bee: shr r12, cl
    r12 = t264;

    // 0x142131bf1: xor r12, r10
    r12 = t265;

    // 0x142131bf4: imul r12, rbx
    r12 = t266;

    // 0x142131bf8: xor r12, r8
    r12 = t267;

    // 0x142131c05: xor r8, r12
    r8 = t268;

    // 0x142131c08: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7260;

    // 0x142131c11: mov r10, r11
    r10 = v7256;

    // 0x142131c14: or r8, r9
    r8 = t269;

    // 0x142131c1c: setne al
    rax = t270;

    // 0x142131c1f: mov r14d, dword ptr [rbp - 0x84]
    r14 = t271;

    // 0x142131c29: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7487;

    // 0x142131c35: mov r8, rax
    r8 = v8912;

    // 0x142131c43: mov rsi, r8
    rsi = v8919;

    // 0x142131c46: mov r9, r8
    r9 = v8919;

    // 0x142131c50: or rsi, rdi
    rsi = v8572;

    // 0x142131c56: mov rdx, rdi
    rdx = v8956;

    // 0x142131c60: or rdx, rax
    rdx = v8921;

    // 0x142131c66: or rdx, rax
    rdx = v8971;

    // 0x142131c69: mov r12, rax
    r12 = v8978;

    // 0x142131c70: or rdx, qword ptr [rbp - 0x80]
    rdx = t272;

    // 0x142131c74: or rdx, rsi
    rdx = v9000;

    // 0x142131c7e: or rdx, qword ptr [rbp - 0x78]
    rdx = v9007;

    // 0x142131c8c: imul rcx, rdx
    rcx = t273;

    // 0x142131c90: mov rbx, rdx
    rbx = v9025;

    // 0x142131ca4: add rax, rcx
    rax = t274;

    // 0x142131ca7: mov r8, rax
    r8 = v9053;

    // 0x142131caa: mov rax, qword ptr [rbp - 8]
    rax = v8051;

    // 0x142131cae: or rax, qword ptr [rbp - 0x68]
    rax = t275;

    // 0x142131cb6: mov rcx, r12
    rcx = v8987;

    // 0x142131cb9: or rcx, rdi
    rcx = v8956;

    // 0x142131cc0: mov rdx, rcx
    rdx = v9085;

    // 0x142131cc3: or rdx, qword ptr [rbp - 0x18]
    rdx = v7091;

    // 0x142131cce: mov rcx, rax
    rcx = v9065;

    // 0x142131cd1: or rcx, qword ptr [rbp - 0x10]
    rcx = t276;

    // 0x142131cd5: or rcx, rdx
    rcx = v9125;

    // 0x142131cd8: or rcx, rsi
    rcx = v9132;

    // 0x142131ce5: imul rdx, rcx
    rdx = t277;

    // 0x142131cf3: add rax, rdx
    rax = t278;

    // 0x142131cf6: mov rdx, rax
    rdx = v9154;

    // 0x142131d0b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7226;

    // 0x142131d0f: or rcx, rax
    rcx = v9188;

    // 0x142131d12: or rcx, r9
    rcx = v9190;

    // 0x142131d15: mov rax, rcx
    rax = v9197;

    // 0x142131d22: imul rcx, rax
    rcx = v9206;

    // 0x142131d33: mov rsi, rax
    rsi = v9214;

    // 0x142131d40: imul rcx, rbx
    rcx = t279;

    // 0x142131d4e: add r9, rcx
    r9 = t280;

    // 0x142131d51: mov rax, qword ptr [rbp - 0x98]
    rax = v6261;

    // 0x142131d58: imul r8, qword ptr [rax + 0x30]
    r8 = t281;

    // 0x142131d64: imul rdx, qword ptr [rax + 0x48]
    rdx = t282;

    // 0x142131d70: imul rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x142131d7c: imul r9, qword ptr [rax + 0xe8]
    r9 = t283;

    // 0x142131d8b: mov rcx, qword ptr [rax]
    rcx = v5983;

    // 0x142131d92: mov rcx, qword ptr [rax + 8]
    rcx = v6253;

    // 0x142131d9d: mov rdx, qword ptr [rax + 0xa8]
    rdx = v2315;

    // 0x142131da4: mov rcx, qword ptr [rax + 0x120]
    rcx = v6574;

    // 0x142131db2: mov rcx, qword ptr [rax + 0x170]
    rcx = v6622;

    // 0x142131dca: mov rax, qword ptr [rbp - 0x50]
    rax = v7166;

    // 0x142131deb: mov rsi, rax
    rsi = v9380;

    // 0x142131dfe: mov r9, qword ptr [rbp - 0x58]
    r9 = v7113;

    // 0x142131e09: add rcx, r8
    rcx = v9414;

    // 0x142131e53: mov rax, qword ptr [rbp - 0xb0]
    rax = v7042;

    // 0x142131e6d: and r11d, r14d
    r11 = t284;

    // 0x142131e70: imul r11, rbx
    r11 = t285;

    // 0x142131e74: mov r9, rax
    r9 = v9487;

    // 0x142131e77: mov rbx, rax
    rbx = v9487;

    // 0x142131e83: sub r9, rsi
    r9 = v9547;

    // 0x142131e93: add r8, r11
    r8 = t286;

    // 0x142131e99: add rcx, rsi
    rcx = v9581;

    // 0x142131e9c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7260;

    // 0x142131ea4: add rcx, r8
    rcx = v9589;

    // 0x142131eb4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7258;

    // 0x142131ebb: sub rdx, rbx
    rdx = t287;

    // 0x142131ebe: sub rdx, rax
    rdx = t288;

    // 0x142131ecb: add rsi, rdx
    rsi = t289;

    // 0x142131ee2: add rdx, rsi
    rdx = v9662;

    // 0x142131f0e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7589;

    // 0x142131f12: mov rdx, rdi
    rdx = v9713;

    // 0x142131f15: xor rdx, rax
    rdx = v9711;

    // 0x142131f1c: mov rcx, rdx
    rcx = v9724;

    // 0x142131f23: mov rsi, rdx
    rsi = v9724;

    // 0x142131f4f: mov r8, r13
    r8 = v7895;

    // 0x142131f52: xor r8, rsi
    r8 = t290;

    // 0x142131f55: imul r8, rsi
    r8 = t291;

    // 0x142131f59: mov rcx, r8
    rcx = v9792;

    // 0x142131f5c: shr rcx, 0x3c
    rcx = t292;

    // 0x142131f60: mov rax, r8
    rax = v9792;

    // 0x142131f63: shr rax, 0x20
    rax = t293;

    // 0x142131f67: shr rax, cl
    rax = t294;

    // 0x142131f6a: xor rax, r8
    rax = t295;

    // 0x142131f6d: imul rax, rsi
    rax = t296;

    // 0x142131f71: xor rax, qword ptr [rbp - 0x60]
    rax = t297;

    // 0x142131f75: mov r8, qword ptr [rbp - 0x78]
    r8 = v7937;

    // 0x142131f87: sub rcx, rdx
    rcx = v9845;

    // 0x142131f8a: mov r14, qword ptr [rbp - 0x90]
    r14 = v8921;

    // 0x142131f91: imul rcx, r14
    rcx = v9847;

    // 0x142131f95: add rcx, rdx
    rcx = v9857;

    // 0x142131fa2: add rdx, rax
    rdx = t298;

    // 0x142131fa5: sub rax, rcx
    rax = t299;

    // 0x142131fb2: add r11, rax
    r11 = t300;

    // 0x142131fb5: mov r12, qword ptr [rbp - 0x80]
    r12 = v8268;

    // 0x142131fb9: imul r11, r12
    r11 = t301;

    // 0x142131fbd: add r11, rcx
    r11 = t302;

    // 0x142131fca: xor r13, rsi
    r13 = t303;

    // 0x142131fcd: imul r13, rsi
    r13 = t304;

    // 0x142131fd1: mov rcx, r13
    rcx = v9920;

    // 0x142131fd4: shr rcx, 0x3c
    rcx = t305;

    // 0x142131fd8: mov rax, r13
    rax = v9920;

    // 0x142131fdb: shr rax, 0x20
    rax = t306;

    // 0x142131fdf: shr rax, cl
    rax = t307;

    // 0x142131fe2: xor rax, r13
    rax = t308;

    // 0x142131fe5: imul rax, rsi
    rax = t309;

    // 0x142131fe9: xor rax, r15
    rax = t310;

    // 0x142131ff6: sub r15, r11
    r15 = t311;

    // 0x142131ff9: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8956;

    // 0x142132004: mov rcx, rax
    rcx = v9960;

    // 0x142132007: sub rcx, r11
    rcx = t312;

    // 0x14213200a: sub rcx, r15
    rcx = v9985;

    // 0x142132017: add r13, rcx
    r13 = t313;

    // 0x14213201a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8236;

    // 0x14213201e: or rcx, qword ptr [rbp - 0x18]
    rcx = v10011;

    // 0x142132022: or rcx, qword ptr [rbp - 8]
    rcx = t314;

    // 0x142132026: imul rdx, r12
    rdx = t315;

    // 0x142132034: sub r10, rdx
    r10 = t316;

    // 0x14213203b: add r10, rdx
    r10 = v10027;

    // 0x14213203e: sub rax, r10
    rax = t317;

    // 0x14213204b: add rdx, rax
    rdx = t318;

    // 0x14213204e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8572;

    // 0x14213205a: lea rax, [r10 + rdx]
    rax = v10045;

    // 0x142132068: sub rdx, rax
    rdx = t319;

    // 0x14213206f: or rcx, r9
    rcx = v10020;

    // 0x14213208a: add rax, rdx
    rax = v10124;

    // 0x14213208d: imul rax, r14
    rax = v10126;

    // 0x1421320a5: imul rax, r12
    rax = t320;

    // 0x1421320ad: sub rdx, rax
    rdx = t321;

    // 0x1421320ba: add r8, rdx
    r8 = t322;

    // 0x1421320c5: mov rax, rsi
    rax = v10071;

    // 0x1421320cc: or rcx, rsi
    rcx = v10111;

    // 0x1421320cf: sub rdx, r8
    rdx = v10182;

    // 0x1421320dc: add rsi, rdx
    rsi = t323;

    // 0x1421320e3: mov r14, rsi
    r14 = v10246;

    // 0x1421320ee: add rsi, r11
    rsi = v9903;

    // 0x1421320fb: sub r9, rsi
    r9 = t324;

    // 0x1421320fe: mov r12, qword ptr [rbp - 0x40]
    r12 = v8978;

    // 0x142132106: mov rax, rdi
    rax = v9713;

    // 0x142132125: mov rax, rcx
    rax = v10291;

    // 0x142132128: mov r8, rcx
    r8 = v10291;

    // 0x142132133: add rdi, rax
    rdi = v10307;

    // 0x14213213a: mov rax, qword ptr [rbp - 8]
    rax = v10092;

    // 0x142132146: sub rdx, r14
    rdx = v10228;

    // 0x142132153: add rax, rdx
    rax = t325;

    // 0x14213215a: mov r12, rax
    r12 = v10369;

    // 0x14213216b: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t326;

    // 0x14213217d: add rbx, rcx
    rbx = t327;

    // 0x142132180: mov rax, qword ptr [rbp - 0xa0]
    rax = v7258;

    // 0x142132187: imul rbx, rax
    rbx = t328;

    // 0x142132199: xor rax, r14
    rax = t329;

    // 0x14213219c: imul rax, r14
    rax = t330;

    // 0x1421321a0: mov rcx, rax
    rcx = v10428;

    // 0x1421321a3: shr rcx, 0x3c
    rcx = t331;

    // 0x1421321a7: mov rbx, rax
    rbx = v10428;

    // 0x1421321aa: shr rbx, 0x20
    rbx = t332;

    // 0x1421321ae: shr rbx, cl
    rbx = t333;

    // 0x1421321b1: xor rbx, rax
    rbx = t334;

    // 0x1421321b4: imul rbx, r14
    rbx = t335;

    // 0x1421321b8: xor rbx, qword ptr [rbp - 0x120]
    rbx = t336;

    // 0x1421321bf: mov rax, rbx
    rax = v10468;

    // 0x1421321c2: sub rax, r11
    rax = t337;

    // 0x1421321c5: sub rax, r15
    rax = v10477;

    // 0x1421321c8: sub rax, r13
    rax = v10485;

    // 0x1421321cb: sub rax, r9
    rax = v10493;

    // 0x1421321d8: add rcx, rax
    rcx = t338;

    // 0x1421321e9: mov r15, qword ptr [rbp - 0x38]
    r15 = v7589;

    // 0x1421321ff: add r15, qword ptr [rbp - 0x10]
    r15 = v10307;

    // 0x142132203: sub rbx, r10
    rbx = t339;

    // 0x142132206: sub rbx, qword ptr [rbp - 0x18]
    rbx = v10543;

    // 0x14213220a: sub rbx, qword ptr [rbp - 8]
    rbx = v10551;

    // 0x142132218: add r13, rbx
    r13 = t340;

    // 0x14213221b: sub rdx, r12
    rdx = v10351;

    // 0x142132228: add r11, rdx
    r11 = t341;

    // 0x14213222b: mov rax, qword ptr [rbp - 0xd8]
    rax = v8919;

    // 0x142132236: sub r15, rdi
    r15 = v10535;

    // 0x142132257: mov r13, qword ptr [rbp - 0x78]
    r13 = v7937;

    // 0x14213225f: add rax, qword ptr [rbp - 0xb0]
    rax = v7042;

    // 0x142132266: add rsi, qword ptr [rbp - 0x30]
    rsi = t342;

    // 0x14213226a: add rsi, r9
    rsi = v10659;

    // 0x142132277: add r11, rsi
    r11 = t343;

    // 0x14213227a: add r11, rcx
    r11 = v10677;

    // 0x14213227d: mov r12, qword ptr [rbp - 0x108]
    r12 = v9105;

    // 0x142132284: or r12, qword ptr [rbp - 0x110]
    r12 = v9170;

    // 0x14213228b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9315;

    // 0x142132292: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9432;

    // 0x142132296: sub rcx, rdx
    rcx = v10702;

    // 0x142132299: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8268;

    // 0x14213229d: or r12, rbx
    r12 = v10714;

    // 0x1421322a0: or r12, qword ptr [rbp - 0xa8]
    r12 = v10716;

    // 0x1421322a7: imul r12, rcx
    r12 = t344;

    // 0x1421322ab: add r12, rdx
    r12 = v10730;

    // 0x1421322ae: mov rcx, r12
    rcx = v10734;

    // 0x1421322b1: mov r12, qword ptr [rbp - 0x98]
    r12 = v6261;

    // 0x1421322c1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9242;

    // 0x1421322cd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9257;

    // 0x1421322d9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9272;

    // 0x1421322e5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9287;

    // 0x142132302: add r8, r14
    r8 = v10525;

    // 0x142132305: add r8, rdi
    r8 = v10330;

    // 0x142132308: add r15, r8
    r15 = v10834;

    // 0x142132321: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9330;

    // 0x142132328: imul rsi, rdx
    rsi = t345;

    // 0x14213232c: mov rdi, r13
    rdi = v10645;

    // 0x14213233d: mov r9, rdi
    r9 = v10873;

    // 0x142132344: add r9, rsi
    r9 = v10867;

    // 0x142132347: mov r15, qword ptr [rbp - 0x118]
    r15 = v9343;

    // 0x14213234e: mov r8, qword ptr [rbp - 0x28]
    r8 = v9693;

    // 0x142132352: sub r8, r15
    r8 = t346;

    // 0x14213235f: add rsi, r8
    rsi = t347;

    // 0x142132362: mov r13, qword ptr [rbp - 0x90]
    r13 = v8921;

    // 0x142132369: imul rsi, r13
    rsi = v10907;

    // 0x142132377: imul r14, r15
    r14 = t348;

    // 0x14213237b: mov r8, r15
    r8 = v10893;

    // 0x14213237e: sub r14, rsi
    r14 = t349;

    // 0x142132381: imul r14, rbx
    r14 = t350;

    // 0x142132385: or rbx, r13
    rbx = t351;

    // 0x142132396: imul rcx, rdx
    rcx = t352;

    // 0x14213239a: add rcx, rdi
    rcx = v10954;

    // 0x14213239d: imul rcx, rbx
    rcx = t353;

    // 0x1421323a1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v8949;

    // 0x1421323a8: or r15, qword ptr [rbp - 0x68]
    r15 = v9085;

    // 0x1421323b6: imul rdx, rbx
    rdx = t354;

    // 0x1421323ba: add rdx, rdi
    rdx = v10981;

    // 0x1421323bd: add r9, rcx
    r9 = t355;

    // 0x1421323c0: sub rdx, rcx
    rdx = t356;

    // 0x1421323c7: add rdx, r9
    rdx = v10993;

    // 0x1421323d2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10404;

    // 0x1421323de: add r14, rsi
    r14 = t357;

    // 0x1421323e1: add r8, r14
    r8 = t358;

    // 0x1421323e4: neg r14
    r14 = t359;

    // 0x1421323eb: add r14, r8
    r14 = v11053;

    // 0x1421323f6: add r10, qword ptr [rbp - 0x30]
    r10 = t360;

    // 0x1421323fa: add r10, qword ptr [rbp - 0x18]
    r10 = v11092;

    // 0x1421323fe: add r10, qword ptr [rbp - 8]
    r10 = v11100;

    // 0x14213240c: add rcx, r10
    rcx = t361;

    // 0x14213240f: add rcx, qword ptr [rbp - 0x38]
    rcx = v11118;

    // 0x14213241f: add rax, qword ptr [rbp - 0x60]
    rax = t362;

    // 0x142132423: add rax, qword ptr [rbp - 0x58]
    rax = v11153;

    // 0x142132427: add rax, qword ptr [rbp - 0x20]
    rax = v11161;

    // 0x14213242b: add rax, qword ptr [rbp - 0x40]
    rax = v11169;

    // 0x14213242f: add rax, qword ptr [rbp - 0x10]
    rax = v11177;

    // 0x14213243d: add rcx, rax
    rcx = t363;

    // 0x142132440: add rcx, r11
    rcx = t364;

    // 0x14213244a: pop rbp
    rbp = v6972;

    // 0x1403af2c8: mov rsp, r12
    rsp = v10744;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10742;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10768;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10781;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10794;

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
    r9 = v10807;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10842;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11013;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11032;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11073;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v11293;

    // 0x1401b0888: mov rdi, rcx
    rdi = v11237;

    // 0x1401b0895: mov rdx, rcx
    rdx = v11237;

    // 0x1401b0898: imul rdx, rax
    rdx = t365;

    // 0x1401b089c: mov rbx, rdx
    rbx = v11367;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t366;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v11367;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t367;

    // 0x1401b08aa: shr rbx, cl
    rbx = t368;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t369;

    // 0x1401b08b0: imul rbx, rax
    rbx = t370;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t371;

    // 0x1401b08c1: imul rax, rbx
    rax = t372;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t373;

    // 0x1401b08d2: xor rcx, rax
    rcx = t374;

    // 0x1401b08df: imul rax, rbx
    rax = t375;

    // 0x1401b08ed: xor r8, rax
    r8 = t376;

    // 0x1401b08fa: imul rax, rbx
    rax = t377;

    // 0x1401b0905: sub r9, rax
    r9 = t378;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t379;
    *(uint8_t*)0x7fff001fee4e = t380;
    *(uint8_t*)0x7fff001fee4d = t381;
    *(uint8_t*)0x7fff001fee4c = t382;
    *(uint8_t*)0x7fff001fee4b = t383;
    *(uint8_t*)0x7fff001fee4a = t384;
    *(uint8_t*)0x7fff001fee49 = t385;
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
    *(uint8_t*)0x7fff001fee77 = t386;
    *(uint8_t*)0x7fff001fee76 = t387;
    *(uint8_t*)0x7fff001fee75 = t388;
    *(uint8_t*)0x7fff001fee74 = t389;
    *(uint8_t*)0x7fff001fee73 = t390;
    *(uint8_t*)0x7fff001fee72 = t391;
    *(uint8_t*)0x7fff001fee71 = t392;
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
    *(uint8_t*)0x7fff001fee97 = t393;
    *(uint8_t*)0x7fff001fee96 = t394;
    *(uint8_t*)0x7fff001fee95 = t395;
    *(uint8_t*)0x7fff001fee94 = t396;
    *(uint8_t*)0x7fff001fee93 = t397;
    *(uint8_t*)0x7fff001fee92 = t398;
    *(uint8_t*)0x7fff001fee91 = t399;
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
    *(uint8_t*)0x7fff001feecf = t400;
    *(uint8_t*)0x7fff001feece = t401;
    *(uint8_t*)0x7fff001feecd = t402;
    *(uint8_t*)0x7fff001feecc = t403;
    *(uint8_t*)0x7fff001feecb = t404;
    *(uint8_t*)0x7fff001feeca = t405;
    *(uint8_t*)0x7fff001feec9 = t406;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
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
    *(uint8_t*)0x7fff001fef2f = t414;
    *(uint8_t*)0x7fff001fef2e = t415;
    *(uint8_t*)0x7fff001fef2d = t416;
    *(uint8_t*)0x7fff001fef2c = t417;
    *(uint8_t*)0x7fff001fef2b = t418;
    *(uint8_t*)0x7fff001fef2a = t419;
    *(uint8_t*)0x7fff001fef29 = t420;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t421;
    *(uint8_t*)0x7fff001fef3e = t422;
    *(uint8_t*)0x7fff001fef3d = t423;
    *(uint8_t*)0x7fff001fef3c = t424;
    *(uint8_t*)0x7fff001fef3b = t425;
    *(uint8_t*)0x7fff001fef3a = t426;
    *(uint8_t*)0x7fff001fef39 = t427;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t428;
    *(uint8_t*)0x7fff001fef46 = t429;
    *(uint8_t*)0x7fff001fef45 = t430;
    *(uint8_t*)0x7fff001fef44 = t431;
    *(uint8_t*)0x7fff001fef43 = t432;
    *(uint8_t*)0x7fff001fef42 = t433;
    *(uint8_t*)0x7fff001fef41 = t434;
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
    *(uint8_t*)0x7fff001fef67 = t435;
    *(uint8_t*)0x7fff001fef66 = t436;
    *(uint8_t*)0x7fff001fef65 = t437;
    *(uint8_t*)0x7fff001fef64 = t438;
    *(uint8_t*)0x7fff001fef63 = t439;
    *(uint8_t*)0x7fff001fef62 = t440;
    *(uint8_t*)0x7fff001fef61 = t441;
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
    *(uint8_t*)0x7fff001fef97 = t442;
    *(uint8_t*)0x7fff001fef96 = t443;
    *(uint8_t*)0x7fff001fef95 = t444;
    *(uint8_t*)0x7fff001fef94 = t445;
    *(uint8_t*)0x7fff001fef93 = t446;
    *(uint8_t*)0x7fff001fef92 = t447;
    *(uint8_t*)0x7fff001fef91 = t448;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t449;
    *(uint8_t*)0x7fff001fef9e = t450;
    *(uint8_t*)0x7fff001fef9d = t451;
    *(uint8_t*)0x7fff001fef9c = t452;
    *(uint8_t*)0x7fff001fef9b = t453;
    *(uint8_t*)0x7fff001fef9a = t454;
    *(uint8_t*)0x7fff001fef99 = t455;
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
    *(uint8_t*)0x7fff001fefb7 = t456;
    *(uint8_t*)0x7fff001fefb6 = t457;
    *(uint8_t*)0x7fff001fefb5 = t458;
    *(uint8_t*)0x7fff001fefb4 = t459;
    *(uint8_t*)0x7fff001fefb3 = t460;
    *(uint8_t*)0x7fff001fefb2 = t461;
    *(uint8_t*)0x7fff001fefb1 = t462;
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

    // 0x1403e4522: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142586247: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142586258: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14091a2d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14091a2ef: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x14091a308: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6d1bb74f67805468;

    // 0x14091a342: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x14091a352: cmp r11, rax
    *(bytes<0>*)<sym> = 0x76e794c2ca5c7308;

    // 0x14091a358: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2899;

    // 0x14091a368: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfdd2a9059ef86ee0;

    // 0x14091a3e3: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v2828;

    // 0x14091a409: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3020;

    // 0x14091a45e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x40ee501aafa11ab5;

    // 0x14091a46b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3228;

    // 0x14091a4ee: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t463;
    *(uint8_t*)0x7fff001fedd6 = t464;
    *(uint8_t*)0x7fff001fedd5 = t465;
    *(uint8_t*)0x7fff001fedd4 = t466;
    *(uint8_t*)0x7fff001fedd3 = t467;
    *(uint8_t*)0x7fff001fedd2 = t468;
    *(uint8_t*)0x7fff001fedd1 = t469;
    *(uint64_t*)0x7fff001fedd0 = v3294;

    // 0x14091a514: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t470;
    *(uint8_t*)0x7fff001fed66 = t471;
    *(uint8_t*)0x7fff001fed65 = t472;
    *(uint8_t*)0x7fff001fed64 = t473;
    *(uint8_t*)0x7fff001fed63 = t474;
    *(uint8_t*)0x7fff001fed62 = t475;
    *(uint8_t*)0x7fff001fed61 = t476;
    *(uint64_t*)0x7fff001fed60 = v3339;

    // 0x14091a52b: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v2931;

    // 0x14091a57e: cmp r8, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x14091a58e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3573;

    // 0x14091a614: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3639;

    // 0x14091a643: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3706;

    // 0x14091a6a8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3909;

    // 0x14091a721: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t478;
    *(uint8_t*)0x7fff001feda6 = t479;
    *(uint8_t*)0x7fff001feda5 = t480;
    *(uint8_t*)0x7fff001feda4 = t481;
    *(uint8_t*)0x7fff001feda3 = t482;
    *(uint8_t*)0x7fff001feda2 = t483;
    *(uint8_t*)0x7fff001feda1 = t484;
    *(uint64_t*)0x7fff001feda0 = v3930;

    // 0x14091a757: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t485;
    *(uint8_t*)0x7fff001fedb6 = t486;
    *(uint8_t*)0x7fff001fedb5 = t487;
    *(uint8_t*)0x7fff001fedb4 = t488;
    *(uint8_t*)0x7fff001fedb3 = t489;
    *(uint8_t*)0x7fff001fedb2 = t490;
    *(uint8_t*)0x7fff001fedb1 = t491;
    *(uint64_t*)0x7fff001fedb0 = v4026;

    // 0x14091a7ae: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4211;

    // 0x14091a7c9: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4251;

    // 0x14091a7d1: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4269;

    // 0x14091a7db: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4284;

    // 0x14091a7e6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4302;

    // 0x14091a7ee: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4315;

    // 0x14091a821: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3922;

    // 0x14091a838: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t492;
    *(uint8_t*)0x7fff001fed4e = t493;
    *(uint8_t*)0x7fff001fed4d = t494;
    *(uint8_t*)0x7fff001fed4c = t495;
    *(uint8_t*)0x7fff001fed4b = t496;
    *(uint8_t*)0x7fff001fed4a = t497;
    *(uint8_t*)0x7fff001fed49 = t498;
    *(uint64_t*)0x7fff001fed48 = v4394;

    // 0x14091a842: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4409;

    // 0x14091a84a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t499;
    *(uint8_t*)0x7fff001fed96 = t500;
    *(uint8_t*)0x7fff001fed95 = t501;
    *(uint8_t*)0x7fff001fed94 = t502;
    *(uint8_t*)0x7fff001fed93 = t503;
    *(uint8_t*)0x7fff001fed92 = t504;
    *(uint8_t*)0x7fff001fed91 = t505;
    *(uint64_t*)0x7fff001fed90 = v4422;

    // 0x14091a855: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t506;
    *(uint8_t*)0x7fff001fed76 = t507;
    *(uint8_t*)0x7fff001fed75 = t508;
    *(uint8_t*)0x7fff001fed74 = t509;
    *(uint8_t*)0x7fff001fed73 = t510;
    *(uint8_t*)0x7fff001fed72 = t511;
    *(uint8_t*)0x7fff001fed71 = t512;
    *(uint64_t*)0x7fff001fed70 = v4435;

    // 0x14091a86e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t513;
    *(uint8_t*)0x7fff001fed56 = t514;
    *(uint8_t*)0x7fff001fed55 = t515;
    *(uint8_t*)0x7fff001fed54 = t516;
    *(uint8_t*)0x7fff001fed53 = t517;
    *(uint8_t*)0x7fff001fed52 = t518;
    *(uint8_t*)0x7fff001fed51 = t519;
    *(uint64_t*)0x7fff001fed50 = v4452;

    // 0x14091a87c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t520;
    *(uint8_t*)0x7fff001fed5e = t521;
    *(uint8_t*)0x7fff001fed5d = t522;
    *(uint8_t*)0x7fff001fed5c = t523;
    *(uint8_t*)0x7fff001fed5b = t524;
    *(uint8_t*)0x7fff001fed5a = t525;
    *(uint8_t*)0x7fff001fed59 = t526;
    *(uint64_t*)0x7fff001fed58 = v4465;

    // 0x14091a887: mov qword ptr [rax + r12], r8
    *(uint8_t*)0x7fff001fed37 = t527;
    *(uint8_t*)0x7fff001fed36 = t528;
    *(uint8_t*)0x7fff001fed35 = t529;
    *(uint8_t*)0x7fff001fed34 = t530;
    *(uint8_t*)0x7fff001fed33 = t531;
    *(uint8_t*)0x7fff001fed32 = t532;
    *(uint8_t*)0x7fff001fed31 = t533;
    *(uint64_t*)0x7fff001fed30 = v4448;

    // 0x14091a944: mov qword ptr [rsi + r12], r8
    *(uint8_t*)0x7fff001fed37 = t527;
    *(uint8_t*)0x7fff001fed36 = t528;
    *(uint8_t*)0x7fff001fed35 = t529;
    *(uint8_t*)0x7fff001fed34 = t530;
    *(uint8_t*)0x7fff001fed33 = t531;
    *(uint8_t*)0x7fff001fed32 = t532;
    *(uint8_t*)0x7fff001fed31 = t533;
    *(uint64_t*)0x7fff001fed30 = v4448;

    // 0x14091a9e5: movups xmmword ptr [rsi + r12], xmm0
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14091aa0b: mov qword ptr [rdi + r12], r8
    *(uint8_t*)0x7fff001fed37 = t527;
    *(uint8_t*)0x7fff001fed36 = t528;
    *(uint8_t*)0x7fff001fed35 = t529;
    *(uint8_t*)0x7fff001fed34 = t530;
    *(uint8_t*)0x7fff001fed33 = t531;
    *(uint8_t*)0x7fff001fed32 = t532;
    *(uint8_t*)0x7fff001fed31 = t533;
    *(uint64_t*)0x7fff001fed30 = v4448;

    // 0x14091aa30: mov qword ptr [rdi + r12], rax
    *(uint64_t*)0x7fff001fed30 = v4904;

    // 0x14091aa3e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x76e794c2ca5c7307;

    // 0x14091aa8c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5111;

    // 0x14091aad4: mov qword ptr [rdi + rcx], r9
    *(uint64_t*)0x7fff001fed30 = v5191;

    // 0x14091ab79: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x14091ab80: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v5175;

    // 0x14091ac02: mov qword ptr [rdx + r12], r9
    *(uint64_t*)0x7fff001fed30 = v5554;

    // 0x14091ad79: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v5983;

    // 0x14091adc4: and r11d, 0x317413
    *(bytes<0>*)<sym> = t534;

    // 0x14091adcb: cmp rdx, rbx
    *(bytes<0>*)<sym> = t535;

    // 0x14091adce: adc r14d, 0
    *(bytes<0>*)<sym> = t536;

    // 0x14091add5: cmp rdx, rdi
    *(bytes<0>*)<sym> = t537;

    // 0x14091add8: sbb r14d, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x14091addb: add r14d, 0x18ba09
    *(bytes<0>*)<sym> = t539;

    // 0x14091ae3e: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v5983;

    // 0x14091ae42: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t540;
    *(uint8_t*)0x7fff001fee4e = t541;
    *(uint8_t*)0x7fff001fee4d = t542;
    *(uint8_t*)0x7fff001fee4c = t543;
    *(uint8_t*)0x7fff001fee4b = t544;
    *(uint8_t*)0x7fff001fee4a = t545;
    *(uint8_t*)0x7fff001fee49 = t546;
    *(uint64_t*)0x7fff001fee48 = v6253;

    // 0x14091ae76: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t547;
    *(uint8_t*)0x7fff001fee76 = t548;
    *(uint8_t*)0x7fff001fee75 = t549;
    *(uint8_t*)0x7fff001fee74 = t550;
    *(uint8_t*)0x7fff001fee73 = t551;
    *(uint8_t*)0x7fff001fee72 = t552;
    *(uint8_t*)0x7fff001fee71 = t553;
    *(uint64_t*)0x7fff001fee70 = v6320;

    // 0x14091aed6: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t554;
    *(uint8_t*)0x7fff001fef2e = t555;
    *(uint8_t*)0x7fff001fef2d = t556;
    *(uint8_t*)0x7fff001fef2c = t557;
    *(uint8_t*)0x7fff001fef2b = t558;
    *(uint8_t*)0x7fff001fef2a = t559;
    *(uint8_t*)0x7fff001fef29 = t560;
    *(uint64_t*)0x7fff001fef28 = v6420;

    // 0x14091af56: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v6555;

    // 0x14091af65: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v6574;

    // 0x14091af6d: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t568;
    *(uint8_t*)0x7fff001fef9e = t569;
    *(uint8_t*)0x7fff001fef9d = t570;
    *(uint8_t*)0x7fff001fef9c = t571;
    *(uint8_t*)0x7fff001fef9b = t572;
    *(uint8_t*)0x7fff001fef9a = t573;
    *(uint8_t*)0x7fff001fef99 = t574;
    *(uint64_t*)0x7fff001fef98 = v6402;

    // 0x14091af90: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
    *(uint64_t*)0x7fff001fefb0 = v6622;

    // 0x14091affa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6733;

    // 0x1421315fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t582;
    *(uint8_t*)0x7fff001fee36 = t583;
    *(uint8_t*)0x7fff001fee35 = t584;
    *(uint8_t*)0x7fff001fee34 = t585;
    *(uint8_t*)0x7fff001fee33 = t586;
    *(uint8_t*)0x7fff001fee32 = t587;
    *(uint8_t*)0x7fff001fee31 = t588;
    *(uint64_t*)0x7fff001fee30 = v6972;

    // 0x142131626: cmp r9, rax
    *(bytes<0>*)<sym> = 0xee6bfe5a996b9354;

    // 0x14213162f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7027;

    // 0x14213163b: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v7042;

    // 0x14213164e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2920bcaaa542db4;

    // 0x142131660: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2920bcaaa542db3;

    // 0x142131666: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7091;

    // 0x142131672: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v7113;

    // 0x14213169a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v7166;

    // 0x1421316ab: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1421316ba: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb943d445ca414d2d;

    // 0x1421316c0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7226;

    // 0x1421316d0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb943d445ca414d2e;

    // 0x1421316e2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7260;

    // 0x142131750: cmp r8, rax
    *(bytes<0>*)<sym> = t589;

    // 0x142131786: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t590;
    *(uint8_t*)0x7fff001fed16 = t591;
    *(uint8_t*)0x7fff001fed15 = t592;
    *(uint8_t*)0x7fff001fed14 = t593;
    *(uint8_t*)0x7fff001fed13 = t594;
    *(uint8_t*)0x7fff001fed12 = t595;
    *(uint8_t*)0x7fff001fed11 = t596;
    *(uint64_t*)0x7fff001fed10 = v7362;

    // 0x142131797: cmp r8, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x1421317a2: and eax, esi
    *(bytes<0>*)<sym> = t598;

    // 0x1421317a4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t599;
    *(uint8_t*)0x7fff001fed76 = t600;
    *(uint8_t*)0x7fff001fed75 = t601;
    *(uint8_t*)0x7fff001fed74 = t602;
    *(uint8_t*)0x7fff001fed73 = t603;
    *(uint8_t*)0x7fff001fed72 = t604;
    *(uint8_t*)0x7fff001fed71 = t605;
    *(uint64_t*)0x7fff001fed70 = v7487;

    // 0x1421317e6: cmp r8, rcx
    *(bytes<0>*)<sym> = t606;

    // 0x1421317ec: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t607;
    *(uint32_t*)0x7fff001fedac = t608;

    // 0x142131875: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7589;

    // 0x14213189b: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v7702;

    // 0x1421318f0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf9c6ccbedb8b9c00;

    // 0x142131925: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7937;

    // 0x142131979: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8051;

    // 0x1421319ac: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t609;
    *(uint8_t*)0x7fff001fedd6 = t610;
    *(uint8_t*)0x7fff001fedd5 = t611;
    *(uint8_t*)0x7fff001fedd4 = t612;
    *(uint8_t*)0x7fff001fedd3 = t613;
    *(uint8_t*)0x7fff001fedd2 = t614;
    *(uint8_t*)0x7fff001fedd1 = t615;
    *(uint64_t*)0x7fff001fedd0 = v8033;

    // 0x1421319c2: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8149;

    // 0x142131a07: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8236;

    // 0x142131a19: and eax, edx
    *(bytes<0>*)<sym> = t616;

    // 0x142131a1b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t617;
    *(uint8_t*)0x7fff001fedb6 = t618;
    *(uint8_t*)0x7fff001fedb5 = t619;
    *(uint8_t*)0x7fff001fedb4 = t620;
    *(uint8_t*)0x7fff001fedb3 = t621;
    *(uint8_t*)0x7fff001fedb2 = t622;
    *(uint8_t*)0x7fff001fedb1 = t623;
    *(uint64_t*)0x7fff001fedb0 = v8268;

    // 0x142131b16: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8572;

    // 0x142131b4c: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v6261;

    // 0x142131b89: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t624;
    *(uint8_t*)0x7fff001fed96 = t625;
    *(uint8_t*)0x7fff001fed95 = t626;
    *(uint8_t*)0x7fff001fed94 = t627;
    *(uint8_t*)0x7fff001fed93 = t628;
    *(uint8_t*)0x7fff001fed92 = t629;
    *(uint8_t*)0x7fff001fed91 = t630;
    *(uint64_t*)0x7fff001fed90 = v7258;

    // 0x142131c1f: mov r14d, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t608;

    // 0x142131c3c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8921;

    // 0x142131c49: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8919;

    // 0x142131c59: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8956;

    // 0x142131c6c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8978;

    // 0x142131c77: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8949;

    // 0x142131c93: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t631;
    *(uint8_t*)0x7fff001fed6e = t632;
    *(uint8_t*)0x7fff001fed6d = t633;
    *(uint8_t*)0x7fff001fed6c = t634;
    *(uint8_t*)0x7fff001fed6b = t635;
    *(uint8_t*)0x7fff001fed6a = t636;
    *(uint8_t*)0x7fff001fed69 = t637;
    *(uint64_t*)0x7fff001fed68 = v9025;

    // 0x142131cb2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t638;
    *(uint8_t*)0x7fff001fee2e = t639;
    *(uint8_t*)0x7fff001fee2d = t640;
    *(uint8_t*)0x7fff001fee2c = t641;
    *(uint8_t*)0x7fff001fee2b = t642;
    *(uint8_t*)0x7fff001fee2a = t643;
    *(uint8_t*)0x7fff001fee29 = t644;
    *(uint64_t*)0x7fff001fee28 = v9065;

    // 0x142131cbc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9085;

    // 0x142131cc7: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9105;

    // 0x142131d04: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9170;

    // 0x142131d5d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t645;
    *(uint8_t*)0x7fff001fed3e = t646;
    *(uint8_t*)0x7fff001fed3d = t647;
    *(uint8_t*)0x7fff001fed3c = t648;
    *(uint8_t*)0x7fff001fed3b = t649;
    *(uint8_t*)0x7fff001fed3a = t650;
    *(uint8_t*)0x7fff001fed39 = t651;
    *(uint64_t*)0x7fff001fed38 = v9242;

    // 0x142131d69: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t652;
    *(uint8_t*)0x7fff001fed46 = t653;
    *(uint8_t*)0x7fff001fed45 = t654;
    *(uint8_t*)0x7fff001fed44 = t655;
    *(uint8_t*)0x7fff001fed43 = t656;
    *(uint8_t*)0x7fff001fed42 = t657;
    *(uint8_t*)0x7fff001fed41 = t658;
    *(uint64_t*)0x7fff001fed40 = v9257;

    // 0x142131d75: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t659;
    *(uint8_t*)0x7fff001fed4e = t660;
    *(uint8_t*)0x7fff001fed4d = t661;
    *(uint8_t*)0x7fff001fed4c = t662;
    *(uint8_t*)0x7fff001fed4b = t663;
    *(uint8_t*)0x7fff001fed4a = t664;
    *(uint8_t*)0x7fff001fed49 = t665;
    *(uint64_t*)0x7fff001fed48 = v9272;

    // 0x142131d84: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t666;
    *(uint8_t*)0x7fff001fed56 = t667;
    *(uint8_t*)0x7fff001fed55 = t668;
    *(uint8_t*)0x7fff001fed54 = t669;
    *(uint8_t*)0x7fff001fed53 = t670;
    *(uint8_t*)0x7fff001fed52 = t671;
    *(uint8_t*)0x7fff001fed51 = t672;
    *(uint64_t*)0x7fff001fed50 = v9287;

    // 0x142131d8e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x4d;
    *(uint8_t*)0x7fff001fee06 = 0x4;
    *(uint8_t*)0x7fff001fee05 = 0x78;
    *(uint8_t*)0x7fff001fee04 = 0x2c;
    *(uint8_t*)0x7fff001fee03 = 0x18;
    *(uint8_t*)0x7fff001fee02 = 0x9c;
    *(uint8_t*)0x7fff001fee01 = 0x95;
    *(uint64_t*)0x7fff001fee00 = v9302;

    // 0x142131d96: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t673;
    *(uint8_t*)0x7fff001fed66 = t674;
    *(uint8_t*)0x7fff001fed65 = t675;
    *(uint8_t*)0x7fff001fed64 = t676;
    *(uint8_t*)0x7fff001fed63 = t677;
    *(uint8_t*)0x7fff001fed62 = t678;
    *(uint8_t*)0x7fff001fed61 = t679;
    *(uint64_t*)0x7fff001fed60 = v9315;

    // 0x142131dab: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t680;
    *(uint8_t*)0x7fff001fed36 = t681;
    *(uint8_t*)0x7fff001fed35 = t682;
    *(uint8_t*)0x7fff001fed34 = t683;
    *(uint8_t*)0x7fff001fed33 = t684;
    *(uint8_t*)0x7fff001fed32 = t685;
    *(uint8_t*)0x7fff001fed31 = t686;
    *(uint64_t*)0x7fff001fed30 = v9330;

    // 0x142131db9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t687;
    *(uint8_t*)0x7fff001fed1e = t688;
    *(uint8_t*)0x7fff001fed1d = t689;
    *(uint8_t*)0x7fff001fed1c = t690;
    *(uint8_t*)0x7fff001fed1b = t691;
    *(uint8_t*)0x7fff001fed1a = t692;
    *(uint8_t*)0x7fff001fed19 = t693;
    *(uint64_t*)0x7fff001fed18 = v9343;

    // 0x142131dd1: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x14032b9d3 = 0x0;
    *(uint8_t*)0x14032b9d2 = 0x0;
    *(uint8_t*)0x14032b9d1 = 0x0;
    *(uint8_t*)0x14032b9d0 = 0x0;
    *(uint32_t*)0x14032b9d0 = 0x0;

    // 0x142131e1a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9432;

    // 0x142131e6d: and r11d, r14d
    *(bytes<0>*)<sym> = t694;

    // 0x142131eef: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v9670;

    // 0x142131f00: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x2b;
    *(uint8_t*)0x7fff001fee0e = 0x10;
    *(uint8_t*)0x7fff001fee0d = 0x7a;
    *(uint8_t*)0x7fff001fee0c = 0x36;
    *(uint8_t*)0x7fff001fee0b = 0xf6;
    *(uint8_t*)0x7fff001fee0a = 0x33;
    *(uint8_t*)0x7fff001fee09 = 0xbb;
    *(uint64_t*)0x7fff001fee08 = v9693;

    // 0x142132056: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10073;

    // 0x14213206b: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t695;
    *(uint8_t*)0x7fff001fee2e = t696;
    *(uint8_t*)0x7fff001fee2d = t697;
    *(uint8_t*)0x7fff001fee2c = t698;
    *(uint8_t*)0x7fff001fee2b = t699;
    *(uint8_t*)0x7fff001fee2a = t700;
    *(uint8_t*)0x7fff001fee29 = t701;
    *(uint64_t*)0x7fff001fee28 = v10092;

    // 0x142132091: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xba;
    *(uint8_t*)0x7fff001fedc6 = 0x2f;
    *(uint8_t*)0x7fff001fedc5 = 0xeb;
    *(uint8_t*)0x7fff001fedc4 = 0x58;
    *(uint8_t*)0x7fff001fedc3 = 0xf3;
    *(uint8_t*)0x7fff001fedc2 = 0xbe;
    *(uint8_t*)0x7fff001fedc1 = 0xa8;
    *(uint64_t*)0x7fff001fedc0 = v10134;

    // 0x1421320a9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t702;
    *(uint8_t*)0x7fff001fedd6 = t703;
    *(uint8_t*)0x7fff001fedd5 = t704;
    *(uint8_t*)0x7fff001fedd4 = t705;
    *(uint8_t*)0x7fff001fedd3 = t706;
    *(uint8_t*)0x7fff001fedd2 = t707;
    *(uint8_t*)0x7fff001fedd1 = t708;
    *(uint64_t*)0x7fff001fedd0 = v10167;

    // 0x1421320c1: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10200;

    // 0x1421320e6: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10246;

    // 0x14213212f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10307;

    // 0x142132142: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10336;

    // 0x14213215d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10369;

    // 0x14213218b: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t709;
    *(uint8_t*)0x7fff001fedee = t710;
    *(uint8_t*)0x7fff001feded = t711;
    *(uint8_t*)0x7fff001fedec = t712;
    *(uint8_t*)0x7fff001fedeb = t713;
    *(uint8_t*)0x7fff001fedea = t714;
    *(uint8_t*)0x7fff001fede9 = t715;
    *(uint64_t*)0x7fff001fede8 = v10404;

    // 0x142132241: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10613;

    // 0x142132249: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10628;

    // 0x1421322b8: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t716;
    *(uint8_t*)0x7fff001fee46 = t717;
    *(uint8_t*)0x7fff001fee45 = t718;
    *(uint8_t*)0x7fff001fee44 = t719;
    *(uint8_t*)0x7fff001fee43 = t720;
    *(uint8_t*)0x7fff001fee42 = t721;
    *(uint8_t*)0x7fff001fee41 = t722;
    *(uint64_t*)0x7fff001fee40 = v10685;

    // 0x1421322bc: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t723;
    *(uint8_t*)0x7fff001fee4e = t724;
    *(uint8_t*)0x7fff001fee4d = t725;
    *(uint8_t*)0x7fff001fee4c = t726;
    *(uint8_t*)0x7fff001fee4b = t727;
    *(uint8_t*)0x7fff001fee4a = t728;
    *(uint8_t*)0x7fff001fee49 = t729;
    *(uint64_t*)0x7fff001fee48 = v10742;

    // 0x1421322c8: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t730;
    *(uint8_t*)0x7fff001fee76 = t731;
    *(uint8_t*)0x7fff001fee75 = t732;
    *(uint8_t*)0x7fff001fee74 = t733;
    *(uint8_t*)0x7fff001fee73 = t734;
    *(uint8_t*)0x7fff001fee72 = t735;
    *(uint8_t*)0x7fff001fee71 = t736;
    *(uint64_t*)0x7fff001fee70 = v10768;

    // 0x1421322d4: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t737;
    *(uint8_t*)0x7fff001fee8e = t738;
    *(uint8_t*)0x7fff001fee8d = t739;
    *(uint8_t*)0x7fff001fee8c = t740;
    *(uint8_t*)0x7fff001fee8b = t741;
    *(uint8_t*)0x7fff001fee8a = t742;
    *(uint8_t*)0x7fff001fee89 = t743;
    *(uint64_t*)0x7fff001fee88 = v10781;

    // 0x1421322e0: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t744;
    *(uint8_t*)0x7fff001fee96 = t745;
    *(uint8_t*)0x7fff001fee95 = t746;
    *(uint8_t*)0x7fff001fee94 = t747;
    *(uint8_t*)0x7fff001fee93 = t748;
    *(uint8_t*)0x7fff001fee92 = t749;
    *(uint8_t*)0x7fff001fee91 = t750;
    *(uint64_t*)0x7fff001fee90 = v10794;

    // 0x1421322ec: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t751;
    *(uint8_t*)0x7fff001fef2e = t752;
    *(uint8_t*)0x7fff001fef2d = t753;
    *(uint8_t*)0x7fff001fef2c = t754;
    *(uint8_t*)0x7fff001fef2b = t755;
    *(uint8_t*)0x7fff001fef2a = t756;
    *(uint8_t*)0x7fff001fef29 = t757;
    *(uint64_t*)0x7fff001fef28 = v10807;

    // 0x14213230b: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10842;

    // 0x1421323ca: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t758;
    *(uint8_t*)0x7fff001fef66 = t759;
    *(uint8_t*)0x7fff001fef65 = t760;
    *(uint8_t*)0x7fff001fef64 = t761;
    *(uint8_t*)0x7fff001fef63 = t762;
    *(uint8_t*)0x7fff001fef62 = t763;
    *(uint8_t*)0x7fff001fef61 = t764;
    *(uint64_t*)0x7fff001fef60 = v11013;

    // 0x1421323d6: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t765;
    *(uint8_t*)0x7fff001fef9e = t766;
    *(uint8_t*)0x7fff001fef9d = t767;
    *(uint8_t*)0x7fff001fef9c = t768;
    *(uint8_t*)0x7fff001fef9b = t769;
    *(uint8_t*)0x7fff001fef9a = t770;
    *(uint8_t*)0x7fff001fef99 = t771;
    *(uint64_t*)0x7fff001fef98 = v11032;

    // 0x1421323ee: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t772;
    *(uint8_t*)0x7fff001fefb6 = t773;
    *(uint8_t*)0x7fff001fefb5 = t774;
    *(uint8_t*)0x7fff001fefb4 = t775;
    *(uint8_t*)0x7fff001fefb3 = t776;
    *(uint8_t*)0x7fff001fefb2 = t777;
    *(uint8_t*)0x7fff001fefb1 = t778;
    *(uint64_t*)0x7fff001fefb0 = v11073;

    // 0x142132413: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t779;
    *(uint8_t*)0x7fff001fefde = t780;
    *(uint8_t*)0x7fff001fefdd = t781;
    *(uint8_t*)0x7fff001fefdc = t782;
    *(uint8_t*)0x7fff001fefdb = t783;
    *(uint8_t*)0x7fff001fefda = t784;
    *(uint8_t*)0x7fff001fefd9 = t785;
    *(uint64_t*)0x7fff001fefd8 = v11126;

    // 0x1403af2cb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x1403af2d0;

    // 0x1403af2d8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x1403af2dc;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t786;
    *(uint8_t*)0x7fff001feff6 = t787;
    *(uint8_t*)0x7fff001feff5 = t788;
    *(uint8_t*)0x7fff001feff4 = t789;
    *(uint8_t*)0x7fff001feff3 = t790;
    *(uint8_t*)0x7fff001feff2 = t791;
    *(uint8_t*)0x7fff001feff1 = t792;
    *(uint64_t*)0x7fff001feff0 = v11257;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t793;
    *(uint8_t*)0x7fff001fefee = t794;
    *(uint8_t*)0x7fff001fefed = t795;
    *(uint8_t*)0x7fff001fefec = t796;
    *(uint8_t*)0x7fff001fefeb = t797;
    *(uint8_t*)0x7fff001fefea = t798;
    *(uint8_t*)0x7fff001fefe9 = t799;
    *(uint64_t*)0x7fff001fefe8 = v11289;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t800;
    *(uint8_t*)0x7fff001fefe6 = t801;
    *(uint8_t*)0x7fff001fefe5 = t802;
    *(uint8_t*)0x7fff001fefe4 = t803;
    *(uint8_t*)0x7fff001fefe3 = t804;
    *(uint8_t*)0x7fff001fefe2 = t805;
    *(uint8_t*)0x7fff001fefe1 = t806;
    *(uint64_t*)0x7fff001fefe0 = v11287;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;
```

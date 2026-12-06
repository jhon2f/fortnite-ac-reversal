# Devirtualized pseudocode — chain driver_14046e6c4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046e6c4` |
| seed | `0x1d5b0c0f8f651a0d` |
| insns_emulated | `4000` |
| expected_insns | `2776` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1413ed9e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3629 |
| raw mem_writes | 2929 |
| stmts after lifting | 6557 |
| constant-only writes before fold | 3772 |
| constant-only writes after fold  | 3772 |
| byte-stores coalesced | 322 |
| stmts killed by DCE | 2980 |
| CSE duplicate RHS avoided | 33 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fec98
   rip = 0x1413ed9e8
```

## CSE common sub-expressions

```
    t1 = (v2854 - v2820)
    t2 = (v2856 - v2826)
    t3 = (v2883 + v2875)
    t4 = (v2826 + v2820)
    t5 = (v3122 + v2820)
    t6 = (v3153 - v3140)
    t7 = (v3050 + v3155)
    t8 = (v3349 + v2820)
    t9 = (v3367 - v3340)
   t10 = (v3394 + v3375)
   t11 = (v3428 - v3426)
   t12 = (v3406 + v3430)
   t13 = (v3457 + v3449)
   t14 = (v4015 + v3430)
   t15 = (v4038 + v4030)
   t16 = (v4048 - v4300)
   t17 = (v4323 + v4302)
   t18 = (v4323 + v4494)
   t19 = (v4496 - v4490)
   t20 = (v4293 + v4300)
   t21 = (v4512 + v4490)
   t22 = (v4780 + v4934)
   t23 = (v4780 + v4494)
   t24 = (v4942 - v4938)
   t25 = (v4771 + v2820)
   t26 = (v4958 + v4938)
   t27 = (v5444 + v5446)
   t28 = (v5448 + v5106)
   t29 = (v5115 + v5482)
   t30 = (v5115 + v5490)
   t31 = (v5492 - v5486)
   t32 = (v5486 + v5456)
   t33 = (v5546 + v5482)
   t34 = (v5546 + v5490)
   t35 = (v5560 - v5556)
   t36 = (v5537 + v5446)
   t37 = (v5576 + v5556)
   t38 = (v5680 + v5446)
   t39 = (v5682 + v5662)
   t40 = (v5803 - v5796)
   t41 = (v5813 + v5805)
   t42 = (v5836 - v5823)
   t43 = (v5852 + v5844)
   t44 = (v5796 + v5690)
   t45 = (v5862 + v5823)
   t46 = (v5964 & v5951)
   t47 = (v5960 >> 0x27)
   t48 = zext<?>(v6001)
   t49 = zext<?>(v6018)
   t50 = (v6027 << 0x27)
   t51 = (v6035 | v5972)
   t52 = (v6051 ^ v6049)
   t53 = (v6053 * v6049)
   t54 = (v6064 >> 0x3c)
   t55 = (v6073 >> 0x20)
   t56 = zext<?>(v6086)
   t57 = (v6079 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
   t58 = (v6089 ^ v6060)
   t59 = (v6096 * v6049)
   t60 = (v6109 ^ v6107)
   t61 = (v6111 * v6107)
   t62 = (v6122 >> 0x3c)
   t63 = (v6131 >> 0x20)
   t64 = zext<?>(v6142)
   t65 = (v6135 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
   t66 = (v6145 ^ v6118)
   t67 = (v6152 * v6107)
   t68 = (v6103 ^ v6159)
   t69 = concat(0x0, ((v6192 == 0) ? 0x1 : 0x0))
   t70 = concat(0x0, ((v6192 == 1) ? 0x1 : 0x0))
   t71 = (v6218 ^ v6216)
   t72 = (v6220 * v6216)
   t73 = (v6231 >> 0x3c)
   t74 = (v6240 >> 0x20)
   t75 = zext<?>(v6251)
   t76 = (v6244 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
   t77 = (v6254 ^ v6227)
   t78 = (v6261 * v6216)
   t79 = (v6268 ^ v6159)
   t80 = concat(0x0, ((v6312 == 0) ? 0x1 : 0x0))
   t81 = concat(0x0, ((v6312 == 1) ? 0x1 : 0x0))
   t82 = (v6338 ^ v6336)
   t83 = (v6340 * v6336)
   t84 = (v6351 >> 0x3c)
   t85 = (v6360 >> 0x20)
   t86 = zext<?>(v6371)
   t87 = (v6364 >> (zext<64>(extract<7:0>(v6353)) & 0x3f))
   t88 = (v6374 ^ v6347)
   t89 = (v6381 * v6336)
   t90 = zext<?>(v6392)
   t91 = (v6388 ^ v6159)
   t92 = concat(0x0, ((v6438 == 0) ? 0x1 : 0x0))
   t93 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v6455)
   t95 = (v5482 - v5907)
   t96 = (v6465 + v6473)
   t97 = (v6483 - v5907)
   t98 = (v6485 + v6473)
   t99 = (v6501 + v2820)
  t100 = (v6503 + v5907)
  t101 = zext<?>(v6521)
  t102 = (v5933 * v6522)
  t103 = (v6533 - v6529)
  t104 = (v6547 - v6529)
  t105 = (v6549 - v6543)
  t106 = (v6529 + v6511)
  t107 = (v6565 + v6543)
  t108 = (v6598 | v6522)
  t109 = (v6607 * v6475)
  t110 = (v6493 - v6614)
  t111 = (v6614 + v6511)
  t112 = (v6666 + v6673)
  t113 = (v6683 + v6675)
  t114 = (v6695 + v6673)
  t115 = (v6710 + v6702)
  t116 = (v6780 + v6748)
  t117 = (v6822 + v6814)
  t118 = (v7077 * v6522)
  t119 = (v7098 - v7085)
  t120 = (v7114 + v7106)
  t121 = (v7124 + v7085)
  t122 = (v7140 + v7132)
  t123 = concat(extract<63:8>(v6522), 0x20)
  t124 = zext<?>(v7182)
  t125 = (v6042 ^ v7307)
  t126 = (v7309 * v7307)
  t127 = (v7320 >> 0x3c)
  t128 = zext<?>(v7331)
  t129 = (v7329 >> 0x20)
  t130 = zext<?>(v7341)
  t131 = (v7334 >> (zext<64>(extract<7:0>(v7322)) & 0x3f))
  t132 = (v7344 ^ v7316)
  t133 = (v7363 * v7307)
  t134 = (v7370 ^ v6159)
  t135 = zext<?>(v7414)
  t136 = (v7515 + v7474)
  t137 = (v7544 + v7525)
  t138 = (v7625 + v7558)
  t139 = (v8254 ^ v8250)
  t140 = (v8256 * v8250)
  t141 = (v8267 >> 0x3c)
  t142 = zext<?>(v8306)
  t143 = (v8299 >> (zext<64>(extract<7:0>(v8269)) & 0x3f))
  t144 = (v8309 ^ v8263)
  t145 = (v8325 ^ v8323)
  t146 = (v8327 * v8323)
  t147 = (v8338 >> 0x3c)
  t148 = zext<?>(v8358)
  t149 = (v8351 >> (zext<64>(extract<7:0>(v8340)) & 0x3f))
  t150 = (v8316 * v8250)
  t151 = (v8361 ^ v8334)
  t152 = (v8372 * v8323)
  t153 = (v8368 ^ v8379)
  t154 = (v8462 ^ v8460)
  t155 = (v8464 * v8460)
  t156 = (v8475 >> 0x3c)
  t157 = zext<?>(v8495)
  t158 = (v8488 >> (zext<64>(extract<7:0>(v8477)) & 0x3f))
  t159 = (v8498 ^ v8471)
  t160 = (v8522 * v8460)
  t161 = (v8529 ^ v8379)
  t162 = concat(0x0, ((v8555 == 1) ? 0x1 : 0x0))
  t163 = (v8572 ^ v8570)
  t164 = (v8574 * v8570)
  t165 = (v8585 >> 0x3c)
  t166 = zext<?>(v8605)
  t167 = (v8598 >> (zext<64>(extract<7:0>(v8587)) & 0x3f))
  t168 = (v8608 ^ v8581)
  t169 = (v8615 * v8570)
  t170 = concat(extract<63:8>(v8334), ((v8437 == 1) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v8334), (((v8437 == 1) ? 0x1 : 0x0) & ((v8555 == 1) ? 0x1 : 0x0)))
  t172 = concat(extract<63:8>(v8334), 0x0)
  t173 = (v8622 ^ v8379)
  t174 = concat(0x0, ((v8664 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v8668)
  t176 = (v8680 ^ v8678)
  t177 = (v8682 * v8678)
  t178 = (v8693 >> 0x3c)
  t179 = zext<?>(v8715)
  t180 = (v8708 >> (zext<64>(extract<7:0>(v8695)) & 0x3f))
  t181 = (v8718 ^ v8704)
  t182 = (v8725 * v8678)
  t183 = (v8732 ^ v8379)
  t184 = (v8810 + v8802)
  t185 = (v8946 * v8948)
  t186 = (v8984 * v8982)
  t187 = (v8986 + v8950)
  t188 = (v8978 * v8944)
  t189 = (v9002 * v8948)
  t190 = (v8948 * v8982)
  t191 = (v9016 + v2820)
  t192 = (v9004 + v9023)
  t193 = (v9031 + v9033)
  t194 = (v9035 + v8998)
  t195 = (v9008 + v9055)
  t196 = (v9004 + v9055)
  t197 = (v9087 + v9079)
  t198 = (v9347 + v9323)
  t199 = (v9329 - v9349)
  t200 = (v9365 + v9357)
  t201 = (v9321 - v9323)
  t202 = (v9469 + v3140)
  t203 = (v9490 - v9323)
  t204 = (v9323 + v9471)
  t205 = (v9610 - v9612)
  t206 = -(v9630)
  t207 = -(v9612)
  t208 = (v9023 + v9680)
  t209 = (v9682 + v9672)
  t210 = (v9862 - v9855)
  t211 = (v9864 + v9872)
  t212 = (v9900 | v6194)
  t213 = (v9902 | v6314)
  t214 = (v9909 | v6440)
  t215 = (v9916 | v6949)
  t216 = (v9923 * v9874)
  t217 = (v9855 + v9930)
  t218 = (v9952 * v9942)
  t219 = (v9971 * v9969)
  t220 = (v9984 + v9954)
  t221 = -(v9934)
  t222 = (v10028 + v9872)
  t223 = (v10050 - v9930)
  t224 = (v10074 + v10066)
  t225 = (v10492 - v10494)
  t226 = (v10496 - v10504)
  t227 = (v10516 + v10514)
  t228 = (v10544 | v6314)
  t229 = (v10551 | v6440)
  t230 = (v10558 | v10535)
  t231 = (v10565 * v10518)
  t232 = (v10504 + v10494)
  t233 = (v10584 + v10576)
  t234 = (v10586 + v10572)
  t235 = (v10629 * v10631)
  t236 = (v10631 + v10637)
  t237 = (v10633 + v10637)
  t238 = (v10651 - v10647)
  t239 = (v10647 + v9471)
  t240 = (v10700 * v10707)
  t241 = (v10713 * v10715)
  t242 = (v10717 + v10709)
  t243 = (v10707 * v10715)
  t244 = (v10729 + v10826)
  t245 = (v10864 + v10826)
  t246 = zext<?>(v11173)
  t247 = concat(extract<63:8>(v11183), (((v6438 == 1) ? 0x1 : 0x0) & v6333))
  t248 = zext<?>(v11198)
  t249 = concat(extract<63:8>(v11199), 0x0)
  t250 = concat(extract<63:8>(v11183), 0x0)
  t251 = (v11217 + v7474)
  t252 = zext<?>(v11233)
  t253 = concat(extract<63:8>(v11234), extract<7:0>((v11140 + v11225)))
  t254 = concat(extract<63:16>(v11234), 0x0)
  t255 = concat(extract<63:8>(v11183), 0x1)
  t256 = zext<?>(v11293)
  t257 = (v11302 + v8736)
  t258 = zext<?>(v11326)
  t259 = concat(extract<63:8>(v11327), extract<7:0>(v11326))
  t260 = (v11225 >> 0x8)
  t261 = (v11358 + v11153)
  t262 = zext<?>(v11385)
  t263 = concat(extract<63:8>(v11386), (((v8664 == 1) ? 0x1 : 0x0) & ((v8437 == 1) ? 0x1 : 0x0)))
  t264 = concat(extract<63:8>(v11386), 0x0)
  t265 = (v11310 >> 0x8)
  t266 = (v11429 + v11153)
  t267 = zext<?>(v11680)
  t268 = concat(extract<63:16>(v11681), 0x0)
  t269 = (v12446 - v12385)
  t270 = (v12456 - v12391)
  t271 = (v12466 + v12458)
  t272 = (v12391 + v12385)
  t273 = (v12448 - v12520)
  t274 = (v12587 + v12579)
  t275 = (v12520 + v12385)
  t276 = (v12601 + v12597)
  t277 = (v13026 ^ v13024)
  t278 = (v13030 * v13024)
  t279 = (v13041 >> 0x3c)
  t280 = (v13065 >> 0xc)
  t281 = zext<?>(v13076)
  t282 = (v13069 >> (zext<64>(extract<7:0>(v13043)) & 0x3f))
  t283 = (v13088 ^ v13086)
  t284 = (v13090 * v13086)
  t285 = (v13101 >> 0x3c)
  t286 = (v13110 >> 0xc)
  t287 = zext<?>(v13121)
  t288 = (v13114 >> (zext<64>(extract<7:0>(v13103)) & 0x3f))
  t289 = (v13079 ^ v13037)
  t290 = (v13131 * v13024)
  t291 = (v13124 ^ v13097)
  t292 = (v13142 * v13086)
  t293 = (v13149 ^ v13138)
  t294 = concat(0x0, ((v13177 == 1) ? 0x1 : 0x0))
  t295 = (v13201 ^ v13188)
  t296 = (v13203 * v13188)
  t297 = (v13214 >> 0x3c)
  t298 = (v13223 >> 0xc)
  t299 = zext<?>(v13234)
  t300 = (v13227 >> (zext<64>(extract<7:0>(v13216)) & 0x3f))
  t301 = (v13237 ^ v13210)
  t302 = (v13244 * v13188)
  t303 = (v13251 ^ v13160)
  t304 = concat(0x0, ((v13288 == 1) ? 0x1 : 0x0))
  t305 = (v13301 ^ v13299)
  t306 = (v13303 * v13299)
  t307 = (v13314 >> 0x3c)
  t308 = (v13323 >> 0xc)
  t309 = zext<?>(v13334)
  t310 = (v13327 >> (zext<64>(extract<7:0>(v13316)) & 0x3f))
  t311 = (v13337 ^ v13310)
  t312 = (v13344 * v13299)
  t313 = (v13351 ^ v13160)
  t314 = concat(0x0, ((v13377 == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v13748)
  t316 = zext<?>(v13751)
  t317 = (v14124 & v14122)
  t318 = (v14133 * v14017)
  t319 = (v14094 + v14135)
  t320 = (v14139 & v14122)
  t321 = (v14094 >> 0x27)
  t322 = (v14135 >> 0x27)
  t323 = zext<?>(v14170)
  t324 = (v14171 << 0x27)
  t325 = (v14179 | v14141)
  t326 = (v14232 - v14186)
  t327 = (v14301 - v14299)
  t328 = (v14303 + v14292)
  t329 = (v14319 + v14311)
  t330 = (v14662 ^ v14660)
  t331 = (v14664 * v14660)
  t332 = (v14675 >> 0x3c)
  t333 = (v14701 >> 0x20)
  t334 = zext<?>(v14712)
  t335 = (v14705 >> (zext<64>(extract<7:0>(v14677)) & 0x3f))
  t336 = (v14715 ^ v14671)
  t337 = (v14745 * v14660)
  t338 = (v14758 ^ v14756)
  t339 = (v14760 * v14756)
  t340 = (v14771 >> 0x3c)
  t341 = (v14780 >> 0x20)
  t342 = zext<?>(v14791)
  t343 = (v14784 >> (zext<64>(extract<7:0>(v14773)) & 0x3f))
  t344 = (v14794 ^ v14767)
  t345 = (v14801 * v14756)
  t346 = (v14752 ^ v14808)
  t347 = (v14819 ^ v14812)
  t348 = (v14830 ^ v14828)
  t349 = (v14832 * v14828)
  t350 = (v14843 >> 0x3c)
  t351 = (v14852 >> 0x20)
  t352 = zext<?>(v14863)
  t353 = (v14856 >> (zext<64>(extract<7:0>(v14845)) & 0x3f))
  t354 = (v14866 ^ v14839)
  t355 = (v14873 * v14828)
  t356 = (v14880 ^ v14808)
  t357 = (v14891 ^ v14884)
  t358 = (v14893 | v14821)
  t359 = concat(0x0, ((v14935 == 1) ? 0x1 : 0x0))
  t360 = (v14030 ^ v14950)
  t361 = (v14952 * v14950)
  t362 = (v14963 >> 0x3c)
  t363 = (v14972 >> 0x20)
  t364 = zext<?>(v14983)
  t365 = (v14976 >> (zext<64>(extract<7:0>(v14965)) & 0x3f))
  t366 = (v14986 ^ v14959)
  t367 = (v14993 * v14950)
  t368 = (v15000 ^ v14808)
  t369 = (v15011 ^ v15004)
  t370 = concat(0x0, ((v15018 == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v15035)
  t372 = (v15063 * v15061)
  t373 = (v15112 * v15065)
  t374 = (v15124 + v15120)
  t375 = (v15280 + v15288)
  t376 = (v15318 + v15310)
  t377 = zext<?>(v15328)
  t378 = concat(extract<63:8>(v15329), (((v13288 == 1) ? 0x1 : 0x0) & v13185))
  t379 = concat(extract<63:8>(v15329), 0x0)
  t380 = (v15367 ^ v15365)
  t381 = (v15369 * v15365)
  t382 = (v15380 >> 0x3c)
  t383 = concat(extract<63:8>(v15004), 0xc)
  t384 = zext<?>(v15393)
  t385 = (v15389 >> 0xc)
  t386 = zext<?>(v15403)
  t387 = (v15396 >> (zext<64>(extract<7:0>(v15382)) & 0x3f))
  t388 = (v15406 ^ v15376)
  t389 = (v15413 * v15365)
  t390 = (v15420 ^ v13160)
  t391 = (v15288 + v15424)
  t392 = (v15486 + v15478)
  t393 = zext<?>(v15538)
  t394 = (v15288 + v15577)
  t395 = (v15622 + v15614)
  t396 = (v15078 + v13935)
  t397 = (v15672 + v15664)
  t398 = (v15720 - v15722)
  t399 = (v15724 + v15711)
  t400 = (v15740 + v15732)
  t401 = (v15742 * v15750)
  t402 = (v15782 >> 0x1a)
  t403 = (v15784 - v15722)
  t404 = (v15793 - v15752)
  t405 = (v15791 + v15813)
  t406 = -(v15813)
  t407 = (v15887 - v15889)
  t408 = (v15891 + v15880)
  t409 = (v15907 + v15899)
  t410 = (v15909 * v15750)
  t411 = (v15921 - v15889)
  t412 = (v15923 - v15917)
  t413 = (v15889 + v15943)
  t414 = -(v15943)
  t415 = concat(extract<63:8>(v15750), 0x1)
  t416 = concat(extract<63:8>(v15971), 0x1)
  t417 = (v16022 - v16024)
  t418 = (v16045 + v16024)
  t419 = (v16068 | v16070)
  t420 = (v15166 + v16070)
  t421 = (v16079 - v16072)
  t422 = (v16091 & v16093)
  t423 = (v16081 & v16093)
  t424 = (v15166 >> 0x27)
  t425 = (v16070 >> 0x27)
  t426 = zext<?>(v16125)
  t427 = zext<?>(v16128)
  t428 = zext<?>(v16144)
  t429 = (v16083 & v16153)
  t430 = zext<?>(v16170)
  t431 = (v16171 << 0x27)
  t432 = (v16196 | v16155)
  t433 = (v16210 - v16203)
  t434 = (v16220 + v16203)
  t435 = (v16242 + v16238)
  t436 = (v16365 - v16367)
  t437 = (v16384 | v14930)
  t438 = concat(0x0, ((v16391 == 0) ? 0x1 : 0x0))
  t439 = zext<?>(v16493)
  t440 = (v16501 * v16369)
  t441 = (v16508 + v16367)
  t442 = (v16593 - v16595)
  t443 = (v16597 + v16586)
  t444 = (v16613 + v16605)
  t445 = (v16797 + v15424)
  t446 = (v16836 * v16838)
  t447 = (v16828 * v16838)
  t448 = (v16848 + v16844)
  t449 = (v16870 + v16862)
  t450 = (v16892 + v16884)
  t451 = (v16914 + v16906)
  t452 = (v16938 + v16936)
  t453 = (v16840 + v16738)
  t454 = (v16994 + v16395)
  t455 = (v17012 + v17010)
  t456 = (v17111 - v17109)
  t457 = (v17136 + v17115)
  t458 = (v17151 + v17143)
  t459 = (v17172 - v17113)
  t460 = (v17174 - v17163)
  t461 = (v17214 + v17206)
  t462 = -(v17489)
  t463 = (v17530 - v17512)
  t464 = (v17551 + v17532)
  t465 = (v17330 + v17553)
  t466 = (v17163 + v18243)
  t467 = (v18253 + v18245)
  t468 = (v18255 + v18239)
  t469 = (v18273 + v18243)
  t470 = (v18288 + v18280)
  t471 = (v18600 + v17115)
  t472 = (v18615 + v18607)
  t473 = (v18775 + v18767)
  t474 = (v18846 - v18839)
  t475 = (v18902 + v18848)
  t476 = (v18839 + v17113)
  t477 = (v19237 - v18830)
  t478 = (v19253 + v19245)
  t479 = (v19536 + v19528)
  t480 = (v19656 - v19664)
  t481 = (v19666 - v19650)
  t482 = (v19519 + v19664)
  t483 = (v19682 + v19650)
  t484 = (v21472 + v17235)
  t485 = (v21524 + v21522)
  t486 = (v21571 + v21575)
  t487 = (v21577 - v21561)
  t488 = (v21575 + v21597)
  t489 = (v21599 - v21561)
  t490 = (v21629 - v21627)
  t491 = (v21623 + v21631)
  t492 = (v21649 + v21657)
  t493 = (v21669 + v21575)
  t494 = (v21681 + v21575)
  t495 = (v21673 - v21561)
  t496 = (v21685 - v21561)
  t497 = (v21781 + v21647)
  t498 = (v21825 + v21817)
  t499 = (v21835 + v21647)
  t500 = (v21891 + v21883)
  t501 = (v21901 + v21903)
  t502 = (v21905 + v21627)
  t503 = (v21961 + v21953)
  t504 = (v22005 - v21998)
  t505 = (v22017 + v22015)
  t506 = (v22019 + v22007)
  t507 = (v22035 * v21903)
  t508 = (v22037 - v21998)
  t509 = (v22043 - v22031)
  t510 = (v22059 * v22017)
  t511 = (v22061 + v22007)
  t512 = (v22051 + v22073)
  t513 = (v22119 - v22031)
  t514 = (v22135 + v22143)
  t515 = (v22151 + v22073)
  t516 = (v22181 + v22143)
  t517 = (v21998 + v22041)
  t518 = (v22197 + v22031)
  t519 = (v22307 + v22299)
  t520 = (v22361 * v22363)
  t521 = (v22400 * v22396)
  t522 = (v22402 + v22365)
  t523 = (v22414 * v22363)
  t524 = (v22396 * v22359)
  t525 = (v22416 + v22420)
  t526 = (v22958 - v22960)
  t527 = -(v22960)
  t528 = (v22960 + v22972)
  t529 = (v22976 - v22972)
  t530 = (v22962 - v22972)
  t531 = extract<63:56>(v2048)
  t532 = extract<55:48>(v2048)
  t533 = extract<47:40>(v2048)
  t534 = extract<39:32>(v2048)
  t535 = extract<31:24>(v2048)
  t536 = extract<23:16>(v2048)
  t537 = extract<15:8>(v2048)
  t538 = extract<63:56>(v2050)
  t539 = extract<55:48>(v2050)
  t540 = extract<47:40>(v2050)
  t541 = extract<39:32>(v2050)
  t542 = extract<31:24>(v2050)
  t543 = extract<23:16>(v2050)
  t544 = extract<15:8>(v2050)
  t545 = extract<63:56>(v2054)
  t546 = extract<55:48>(v2054)
  t547 = extract<47:40>(v2054)
  t548 = extract<39:32>(v2054)
  t549 = extract<31:24>(v2054)
  t550 = extract<23:16>(v2054)
  t551 = extract<15:8>(v2054)
  t552 = extract<63:56>(v2058)
  t553 = extract<55:48>(v2058)
  t554 = extract<47:40>(v2058)
  t555 = extract<39:32>(v2058)
  t556 = extract<31:24>(v2058)
  t557 = extract<23:16>(v2058)
  t558 = extract<15:8>(v2058)
  t559 = extract<63:56>(v2056)
  t560 = extract<55:48>(v2056)
  t561 = extract<47:40>(v2056)
  t562 = extract<39:32>(v2056)
  t563 = extract<31:24>(v2056)
  t564 = extract<23:16>(v2056)
  t565 = extract<15:8>(v2056)
  t566 = extract<63:56>(v2051)
  t567 = extract<55:48>(v2051)
  t568 = extract<47:40>(v2051)
  t569 = extract<39:32>(v2051)
  t570 = extract<31:24>(v2051)
  t571 = extract<23:16>(v2051)
  t572 = extract<15:8>(v2051)
  t573 = extract<63:56>(v2053)
  t574 = extract<55:48>(v2053)
  t575 = extract<47:40>(v2053)
  t576 = extract<39:32>(v2053)
  t577 = extract<31:24>(v2053)
  t578 = extract<23:16>(v2053)
  t579 = extract<15:8>(v2053)
  t580 = extract<63:56>(v2055)
  t581 = extract<55:48>(v2055)
  t582 = extract<47:40>(v2055)
  t583 = extract<39:32>(v2055)
  t584 = extract<31:24>(v2055)
  t585 = extract<23:16>(v2055)
  t586 = extract<15:8>(v2055)
  t587 = extract<63:56>(v2057)
  t588 = extract<55:48>(v2057)
  t589 = extract<47:40>(v2057)
  t590 = extract<39:32>(v2057)
  t591 = extract<31:24>(v2057)
  t592 = extract<23:16>(v2057)
  t593 = extract<15:8>(v2057)
  t594 = extract<63:56>(v2403)
  t595 = extract<55:48>(v2403)
  t596 = extract<47:40>(v2403)
  t597 = extract<39:32>(v2403)
  t598 = extract<31:24>(v2403)
  t599 = extract<23:16>(v2403)
  t600 = extract<15:8>(v2403)
  t601 = extract<63:56>(v2059)
  t602 = extract<55:48>(v2059)
  t603 = extract<47:40>(v2059)
  t604 = extract<39:32>(v2059)
  t605 = extract<31:24>(v2059)
  t606 = extract<23:16>(v2059)
  t607 = extract<15:8>(v2059)
  t608 = extract<63:56>(v2049)
  t609 = extract<55:48>(v2049)
  t610 = extract<47:40>(v2049)
  t611 = extract<39:32>(v2049)
  t612 = extract<31:24>(v2049)
  t613 = extract<23:16>(v2049)
  t614 = extract<15:8>(v2049)
  t615 = extract<63:56>(v2805)
  t616 = extract<55:48>(v2805)
  t617 = extract<47:40>(v2805)
  t618 = extract<39:32>(v2805)
  t619 = extract<31:24>(v2805)
  t620 = extract<23:16>(v2805)
  t621 = extract<15:8>(v2805)
  t622 = extract<63:56>(v2856)
  t623 = extract<55:48>(v2856)
  t624 = extract<47:40>(v2856)
  t625 = extract<39:32>(v2856)
  t626 = extract<31:24>(v2856)
  t627 = extract<23:16>(v2856)
  t628 = extract<15:8>(v2856)
  t629 = extract<63:56>(v2946)
  t630 = extract<55:48>(v2946)
  t631 = extract<47:40>(v2946)
  t632 = extract<39:32>(v2946)
  t633 = extract<31:24>(v2946)
  t634 = extract<23:16>(v2946)
  t635 = extract<15:8>(v2946)
  t636 = extract<63:56>(v2959)
  t637 = extract<55:48>(v2959)
  t638 = extract<47:40>(v2959)
  t639 = extract<39:32>(v2959)
  t640 = extract<31:24>(v2959)
  t641 = extract<23:16>(v2959)
  t642 = extract<15:8>(v2959)
  t643 = extract<63:56>(v2998)
  t644 = extract<55:48>(v2998)
  t645 = extract<47:40>(v2998)
  t646 = extract<39:32>(v2998)
  t647 = extract<31:24>(v2998)
  t648 = extract<23:16>(v2998)
  t649 = extract<15:8>(v2998)
  t650 = extract<63:56>(v3011)
  t651 = extract<55:48>(v3011)
  t652 = extract<47:40>(v3011)
  t653 = extract<39:32>(v3011)
  t654 = extract<31:24>(v3011)
  t655 = extract<23:16>(v3011)
  t656 = extract<15:8>(v3011)
  t657 = extract<63:56>(v3024)
  t658 = extract<55:48>(v3024)
  t659 = extract<47:40>(v3024)
  t660 = extract<39:32>(v3024)
  t661 = extract<31:24>(v3024)
  t662 = extract<23:16>(v3024)
  t663 = extract<15:8>(v3024)
  t664 = extract<63:56>(v3037)
  t665 = extract<55:48>(v3037)
  t666 = extract<47:40>(v3037)
  t667 = extract<39:32>(v3037)
  t668 = extract<31:24>(v3037)
  t669 = extract<23:16>(v3037)
  t670 = extract<15:8>(v3037)
  t671 = extract<63:56>(v3140)
  t672 = extract<55:48>(v3140)
  t673 = extract<47:40>(v3140)
  t674 = extract<39:32>(v3140)
  t675 = extract<31:24>(v3140)
  t676 = extract<23:16>(v3140)
  t677 = extract<15:8>(v3140)
  t678 = extract<63:56>(v3155)
  t679 = extract<55:48>(v3155)
  t680 = extract<47:40>(v3155)
  t681 = extract<39:32>(v3155)
  t682 = extract<31:24>(v3155)
  t683 = extract<23:16>(v3155)
  t684 = extract<15:8>(v3155)
  t685 = extract<63:56>(v3174)
  t686 = extract<55:48>(v3174)
  t687 = extract<47:40>(v3174)
  t688 = extract<39:32>(v3174)
  t689 = extract<31:24>(v3174)
  t690 = extract<23:16>(v3174)
  t691 = extract<15:8>(v3174)
  t692 = extract<63:56>(v2820)
  t693 = extract<55:48>(v2820)
  t694 = extract<47:40>(v2820)
  t695 = extract<39:32>(v2820)
  t696 = extract<31:24>(v2820)
  t697 = extract<23:16>(v2820)
  t698 = extract<15:8>(v2820)
  t699 = extract<63:56>(v3430)
  t700 = extract<55:48>(v3430)
  t701 = extract<47:40>(v3430)
  t702 = extract<39:32>(v3430)
  t703 = extract<31:24>(v3430)
  t704 = extract<23:16>(v3430)
  t705 = extract<15:8>(v3430)
  t706 = extract<63:56>(v4302)
  t707 = extract<55:48>(v4302)
  t708 = extract<47:40>(v4302)
  t709 = extract<39:32>(v4302)
  t710 = extract<31:24>(v4302)
  t711 = extract<23:16>(v4302)
  t712 = extract<15:8>(v4302)
  t713 = extract<63:56>(v5456)
  t714 = extract<55:48>(v5456)
  t715 = extract<47:40>(v5456)
  t716 = extract<39:32>(v5456)
  t717 = extract<31:24>(v5456)
  t718 = extract<23:16>(v5456)
  t719 = extract<15:8>(v5456)
  t720 = extract<63:56>(v5692)
  t721 = extract<55:48>(v5692)
  t722 = extract<47:40>(v5692)
  t723 = extract<39:32>(v5692)
  t724 = extract<31:24>(v5692)
  t725 = extract<23:16>(v5692)
  t726 = extract<15:8>(v5692)
  t727 = (extract<31:0>(v5979) + zext<?>(v5995))
  t728 = ((v6001 + 0xffffffff) + 0x1)
  t729 = extract<31:0>(v6066)
  t730 = extract<31:0>(v6124)
  t731 = (v6163 - v6170)
  t732 = extract<31:0>(v6207)
  t733 = extract<31:0>(v6233)
  t734 = extract<63:56>(v6159)
  t735 = extract<55:48>(v6159)
  t736 = extract<47:40>(v6159)
  t737 = extract<39:32>(v6159)
  t738 = extract<31:24>(v6159)
  t739 = extract<23:16>(v6159)
  t740 = extract<15:8>(v6159)
  t741 = (v6272 - v6290)
  t742 = ((v6312 == 1) ? 0x1 : 0x0)
  t743 = extract<31:0>(v6327)
  t744 = extract<31:0>(v6353)
  t745 = (extract<31:0>(v6327) & extract<31:0>(v6207))
  t746 = extract<31:24>(v6392)
  t747 = extract<23:16>(v6392)
  t748 = extract<15:8>(v6392)
  t749 = (v6409 - v6416)
  t750 = extract<31:0>(v6453)
  t751 = ((v6438 == 1) ? 0x1 : 0x0)
  t752 = (v6392 & v6455)
  t753 = extract<63:56>(v6824)
  t754 = extract<55:48>(v6824)
  t755 = extract<47:40>(v6824)
  t756 = extract<39:32>(v6824)
  t757 = extract<31:24>(v6824)
  t758 = extract<23:16>(v6824)
  t759 = extract<15:8>(v6824)
  t760 = extract<31:0>(v7180)
  t761 = extract<63:56>(v7205)
  t762 = extract<55:48>(v7205)
  t763 = extract<47:40>(v7205)
  t764 = extract<39:32>(v7205)
  t765 = extract<31:24>(v7205)
  t766 = extract<23:16>(v7205)
  t767 = extract<15:8>(v7205)
  t768 = extract<31:0>(v7322)
  t769 = extract<63:56>(v7474)
  t770 = extract<55:48>(v7474)
  t771 = extract<47:40>(v7474)
  t772 = extract<39:32>(v7474)
  t773 = extract<31:24>(v7474)
  t774 = extract<23:16>(v7474)
  t775 = extract<15:8>(v7474)
  t776 = extract<31:0>(v8269)
  t777 = extract<31:0>(v8340)
  t778 = (v8422 - v8429)
  t779 = extract<31:0>(v8477)
  t780 = extract<63:56>(v8509)
  t781 = extract<55:48>(v8509)
  t782 = extract<47:40>(v8509)
  t783 = extract<39:32>(v8509)
  t784 = extract<31:24>(v8509)
  t785 = extract<23:16>(v8509)
  t786 = extract<15:8>(v8509)
  t787 = (v8533 - v8540)
  t788 = extract<31:0>(v8587)
  t789 = (v8642 - v8649)
  t790 = extract<31:0>(v8666)
  t791 = extract<31:0>(v8695)
  t792 = extract<63:56>(v8736)
  t793 = extract<55:48>(v8736)
  t794 = extract<47:40>(v8736)
  t795 = extract<39:32>(v8736)
  t796 = extract<31:24>(v8736)
  t797 = extract<23:16>(v8736)
  t798 = extract<15:8>(v8736)
  t799 = extract<63:56>(v9271)
  t800 = extract<55:48>(v9271)
  t801 = extract<47:40>(v9271)
  t802 = extract<39:32>(v9271)
  t803 = extract<31:24>(v9271)
  t804 = extract<23:16>(v9271)
  t805 = extract<15:8>(v9271)
  t806 = extract<63:56>(v9471)
  t807 = extract<55:48>(v9471)
  t808 = extract<47:40>(v9471)
  t809 = extract<39:32>(v9471)
  t810 = extract<31:24>(v9471)
  t811 = extract<23:16>(v9471)
  t812 = extract<15:8>(v9471)
  t813 = extract<63:56>(v9591)
  t814 = extract<55:48>(v9591)
  t815 = extract<47:40>(v9591)
  t816 = extract<39:32>(v9591)
  t817 = extract<31:24>(v9591)
  t818 = extract<23:16>(v9591)
  t819 = extract<15:8>(v9591)
  t820 = extract<63:56>(v9834)
  t821 = extract<55:48>(v9834)
  t822 = extract<47:40>(v9834)
  t823 = extract<39:32>(v9834)
  t824 = extract<31:24>(v9834)
  t825 = extract<23:16>(v9834)
  t826 = extract<15:8>(v9834)
  t827 = extract<63:56>(v9954)
  t828 = extract<55:48>(v9954)
  t829 = extract<47:40>(v9954)
  t830 = extract<39:32>(v9954)
  t831 = extract<31:24>(v9954)
  t832 = extract<23:16>(v9954)
  t833 = extract<15:8>(v9954)
  t834 = extract<63:56>(v9946)
  t835 = extract<55:48>(v9946)
  t836 = extract<47:40>(v9946)
  t837 = extract<39:32>(v9946)
  t838 = extract<31:24>(v9946)
  t839 = extract<23:16>(v9946)
  t840 = extract<15:8>(v9946)
  t841 = extract<63:56>(v9984)
  t842 = extract<55:48>(v9984)
  t843 = extract<47:40>(v9984)
  t844 = extract<39:32>(v9984)
  t845 = extract<31:24>(v9984)
  t846 = extract<23:16>(v9984)
  t847 = extract<15:8>(v9984)
  t848 = extract<63:56>(v10009)
  t849 = extract<55:48>(v10009)
  t850 = extract<47:40>(v10009)
  t851 = extract<39:32>(v10009)
  t852 = extract<31:24>(v10009)
  t853 = extract<23:16>(v10009)
  t854 = extract<15:8>(v10009)
  t855 = extract<63:56>(v10088)
  t856 = extract<55:48>(v10088)
  t857 = extract<47:40>(v10088)
  t858 = extract<39:32>(v10088)
  t859 = extract<31:24>(v10088)
  t860 = extract<23:16>(v10088)
  t861 = extract<15:8>(v10088)
  t862 = extract<63:56>(v10594)
  t863 = extract<55:48>(v10594)
  t864 = extract<47:40>(v10594)
  t865 = extract<39:32>(v10594)
  t866 = extract<31:24>(v10594)
  t867 = extract<23:16>(v10594)
  t868 = extract<15:8>(v10594)
  t869 = extract<63:56>(v10679)
  t870 = extract<55:48>(v10679)
  t871 = extract<47:40>(v10679)
  t872 = extract<39:32>(v10679)
  t873 = extract<31:24>(v10679)
  t874 = extract<23:16>(v10679)
  t875 = extract<15:8>(v10679)
  t876 = extract<63:56>(v11032)
  t877 = extract<55:48>(v11032)
  t878 = extract<47:40>(v11032)
  t879 = extract<39:32>(v11032)
  t880 = extract<31:24>(v11032)
  t881 = extract<23:16>(v11032)
  t882 = extract<15:8>(v11032)
  t883 = extract<31:0>((v11140 + v11225))
  t884 = extract<31:0>(v11286)
  t885 = (0x3b + extract<31:0>(v11310))
  t886 = extract<31:0>(v11672)
  t887 = extract<63:56>(v12356)
  t888 = extract<55:48>(v12356)
  t889 = extract<47:40>(v12356)
  t890 = extract<39:32>(v12356)
  t891 = extract<31:24>(v12356)
  t892 = extract<23:16>(v12356)
  t893 = extract<15:8>(v12356)
  t894 = extract<63:56>(v12385)
  t895 = extract<55:48>(v12385)
  t896 = extract<47:40>(v12385)
  t897 = extract<39:32>(v12385)
  t898 = extract<31:24>(v12385)
  t899 = extract<23:16>(v12385)
  t900 = extract<15:8>(v12385)
  t901 = extract<63:56>(v12499)
  t902 = extract<55:48>(v12499)
  t903 = extract<47:40>(v12499)
  t904 = extract<39:32>(v12499)
  t905 = extract<31:24>(v12499)
  t906 = extract<23:16>(v12499)
  t907 = extract<15:8>(v12499)
  t908 = extract<63:56>(v12609)
  t909 = extract<55:48>(v12609)
  t910 = extract<47:40>(v12609)
  t911 = extract<39:32>(v12609)
  t912 = extract<31:24>(v12609)
  t913 = extract<23:16>(v12609)
  t914 = extract<15:8>(v12609)
  t915 = extract<31:0>(v13043)
  t916 = extract<31:0>(v13103)
  t917 = (v13153 - v13162)
  t918 = extract<31:0>(v13179)
  t919 = extract<63:56>(v13028)
  t920 = extract<55:48>(v13028)
  t921 = extract<47:40>(v13028)
  t922 = extract<39:32>(v13028)
  t923 = extract<31:24>(v13028)
  t924 = extract<23:16>(v13028)
  t925 = extract<15:8>(v13028)
  t926 = extract<31:0>(v13216)
  t927 = extract<63:56>(v13160)
  t928 = extract<55:48>(v13160)
  t929 = extract<47:40>(v13160)
  t930 = extract<39:32>(v13160)
  t931 = extract<31:24>(v13160)
  t932 = extract<23:16>(v13160)
  t933 = extract<15:8>(v13160)
  t934 = (v13266 - v13273)
  t935 = ((v13288 == 1) ? 0x1 : 0x0)
  t936 = extract<31:0>(v13290)
  t937 = extract<31:0>(v13316)
  t938 = (v13355 - v13362)
  t939 = ((v13377 == 1) ? 0x1 : 0x0)
  t940 = extract<31:0>(v13379)
  t941 = (v13748 & extract<31:0>(v13290))
  t942 = extract<63:56>(v13948)
  t943 = extract<55:48>(v13948)
  t944 = extract<47:40>(v13948)
  t945 = extract<39:32>(v13948)
  t946 = extract<31:24>(v13948)
  t947 = extract<23:16>(v13948)
  t948 = extract<15:8>(v13948)
  t949 = extract<63:56>(v13961)
  t950 = extract<55:48>(v13961)
  t951 = extract<47:40>(v13961)
  t952 = extract<39:32>(v13961)
  t953 = extract<31:24>(v13961)
  t954 = extract<23:16>(v13961)
  t955 = extract<15:8>(v13961)
  t956 = extract<63:56>(v13991)
  t957 = extract<55:48>(v13991)
  t958 = extract<47:40>(v13991)
  t959 = extract<39:32>(v13991)
  t960 = extract<31:24>(v13991)
  t961 = extract<23:16>(v13991)
  t962 = extract<15:8>(v13991)
  t963 = extract<63:56>(v14004)
  t964 = extract<55:48>(v14004)
  t965 = extract<47:40>(v14004)
  t966 = extract<39:32>(v14004)
  t967 = extract<31:24>(v14004)
  t968 = extract<23:16>(v14004)
  t969 = extract<15:8>(v14004)
  t970 = extract<63:56>(v14017)
  t971 = extract<55:48>(v14017)
  t972 = extract<47:40>(v14017)
  t973 = extract<39:32>(v14017)
  t974 = extract<31:24>(v14017)
  t975 = extract<23:16>(v14017)
  t976 = extract<15:8>(v14017)
  t977 = extract<63:56>(v14032)
  t978 = extract<55:48>(v14032)
  t979 = extract<47:40>(v14032)
  t980 = extract<39:32>(v14032)
  t981 = extract<31:24>(v14032)
  t982 = extract<23:16>(v14032)
  t983 = extract<15:8>(v14032)
  t984 = (v14141 - v14126)
  t985 = ((extract<31:0>(v14155) + extract<31:0>(v14148)) + zext<?>(v14164))
  t986 = extract<63:56>(v14244)
  t987 = extract<55:48>(v14244)
  t988 = extract<47:40>(v14244)
  t989 = extract<39:32>(v14244)
  t990 = extract<31:24>(v14244)
  t991 = extract<23:16>(v14244)
  t992 = extract<15:8>(v14244)
  t993 = extract<31:0>(v14677)
  t994 = extract<31:0>(v14773)
  t995 = extract<31:0>(v14845)
  t996 = extract<63:56>(v14930)
  t997 = extract<55:48>(v14930)
  t998 = extract<47:40>(v14930)
  t999 = extract<39:32>(v14930)
  t1000 = extract<31:24>(v14930)
  t1001 = extract<23:16>(v14930)
  t1002 = extract<15:8>(v14930)
  t1003 = extract<31:0>(v14965)
  t1004 = extract<63:56>(v15013)
  t1005 = extract<55:48>(v15013)
  t1006 = extract<47:40>(v15013)
  t1007 = extract<39:32>(v15013)
  t1008 = extract<31:24>(v15013)
  t1009 = extract<23:16>(v15013)
  t1010 = extract<15:8>(v15013)
  t1011 = (extract<31:0>(v15033) & extract<31:0>(v14948))
  t1012 = extract<63:56>(v15043)
  t1013 = extract<55:48>(v15043)
  t1014 = extract<47:40>(v15043)
  t1015 = extract<39:32>(v15043)
  t1016 = extract<31:24>(v15035)
  t1017 = extract<23:16>(v15035)
  t1018 = extract<15:8>(v15035)
  t1019 = extract<31:0>(v15391)
  t1020 = extract<31:0>(v15382)
  t1021 = extract<63:56>(v15424)
  t1022 = extract<55:48>(v15424)
  t1023 = extract<47:40>(v15424)
  t1024 = extract<39:32>(v15424)
  t1025 = extract<31:24>(v15424)
  t1026 = extract<23:16>(v15424)
  t1027 = extract<15:8>(v15424)
  t1028 = extract<63:56>(v15688)
  t1029 = extract<55:48>(v15688)
  t1030 = extract<47:40>(v15688)
  t1031 = extract<39:32>(v15688)
  t1032 = extract<31:24>(v15688)
  t1033 = extract<23:16>(v15688)
  t1034 = extract<15:8>(v15688)
  t1035 = extract<63:56>(v15971)
  t1036 = extract<55:48>(v15971)
  t1037 = extract<47:40>(v15971)
  t1038 = extract<39:32>(v15971)
  t1039 = extract<31:24>(v15971)
  t1040 = extract<23:16>(v15971)
  t1041 = extract<15:8>(v15971)
  t1042 = extract<63:56>(v16049)
  t1043 = extract<55:48>(v16049)
  t1044 = extract<47:40>(v16049)
  t1045 = extract<39:32>(v16049)
  t1046 = extract<31:24>(v16049)
  t1047 = extract<23:16>(v16049)
  t1048 = extract<15:8>(v16049)
  t1049 = extract<31:0>(v16109)
  t1050 = (v16125 | extract<31:0>(v16123))
  t1051 = (v16102 - v16095)
  t1052 = ((extract<31:0>(v16109) + extract<31:0>(v16123)) + zext<?>(v16138))
  t1053 = (v16102 - v16155)
  t1054 = (v16144 - (v16128 + zext<?>(v16164)))
  t1055 = extract<63:56>(v16395)
  t1056 = extract<55:48>(v16395)
  t1057 = extract<47:40>(v16395)
  t1058 = extract<39:32>(v16395)
  t1059 = extract<31:24>(v16395)
  t1060 = extract<23:16>(v16395)
  t1061 = extract<15:8>(v16395)
  t1062 = extract<63:56>(v15870)
  t1063 = extract<55:48>(v15870)
  t1064 = extract<47:40>(v15870)
  t1065 = extract<39:32>(v15870)
  t1066 = extract<31:24>(v15870)
  t1067 = extract<23:16>(v15870)
  t1068 = extract<15:8>(v15870)
  t1069 = extract<63:56>(v16419)
  t1070 = extract<55:48>(v16419)
  t1071 = extract<47:40>(v16419)
  t1072 = extract<39:32>(v16419)
  t1073 = extract<31:24>(v16419)
  t1074 = extract<23:16>(v16419)
  t1075 = extract<15:8>(v16419)
  t1076 = extract<63:56>(v16432)
  t1077 = extract<55:48>(v16432)
  t1078 = extract<47:40>(v16432)
  t1079 = extract<39:32>(v16432)
  t1080 = extract<31:24>(v16432)
  t1081 = extract<23:16>(v16432)
  t1082 = extract<15:8>(v16432)
  t1083 = extract<63:56>(v16224)
  t1084 = extract<55:48>(v16224)
  t1085 = extract<47:40>(v16224)
  t1086 = extract<39:32>(v16224)
  t1087 = extract<31:24>(v16224)
  t1088 = extract<23:16>(v16224)
  t1089 = extract<15:8>(v16224)
  t1090 = extract<63:56>(v16361)
  t1091 = extract<55:48>(v16361)
  t1092 = extract<47:40>(v16361)
  t1093 = extract<39:32>(v16361)
  t1094 = extract<31:24>(v16361)
  t1095 = extract<23:16>(v16361)
  t1096 = extract<15:8>(v16361)
  t1097 = (extract<31:0>(v16482) & 0x1)
  t1098 = extract<63:56>(v16512)
  t1099 = extract<55:48>(v16512)
  t1100 = extract<47:40>(v16512)
  t1101 = extract<39:32>(v16512)
  t1102 = extract<31:24>(v16512)
  t1103 = extract<23:16>(v16512)
  t1104 = extract<15:8>(v16512)
  t1105 = extract<63:56>(v16805)
  t1106 = extract<55:48>(v16805)
  t1107 = extract<47:40>(v16805)
  t1108 = extract<39:32>(v16805)
  t1109 = extract<31:24>(v16805)
  t1110 = extract<23:16>(v16805)
  t1111 = extract<15:8>(v16805)
  t1112 = extract<63:56>(v17032)
  t1113 = extract<55:48>(v17032)
  t1114 = extract<47:40>(v17032)
  t1115 = extract<39:32>(v17032)
  t1116 = extract<31:24>(v17032)
  t1117 = extract<23:16>(v17032)
  t1118 = extract<15:8>(v17032)
  t1119 = extract<63:56>(v17115)
  t1120 = extract<55:48>(v17115)
  t1121 = extract<47:40>(v17115)
  t1122 = extract<39:32>(v17115)
  t1123 = extract<31:24>(v17115)
  t1124 = extract<23:16>(v17115)
  t1125 = extract<15:8>(v17115)
  t1126 = extract<63:56>(v17174)
  t1127 = extract<55:48>(v17174)
  t1128 = extract<47:40>(v17174)
  t1129 = extract<39:32>(v17174)
  t1130 = extract<31:24>(v17174)
  t1131 = extract<23:16>(v17174)
  t1132 = extract<15:8>(v17174)
  t1133 = extract<63:56>(v17113)
  t1134 = extract<55:48>(v17113)
  t1135 = extract<47:40>(v17113)
  t1136 = extract<39:32>(v17113)
  t1137 = extract<31:24>(v17113)
  t1138 = extract<23:16>(v17113)
  t1139 = extract<15:8>(v17113)
  t1140 = extract<63:56>(v17216)
  t1141 = extract<55:48>(v17216)
  t1142 = extract<47:40>(v17216)
  t1143 = extract<39:32>(v17216)
  t1144 = extract<31:24>(v17216)
  t1145 = extract<23:16>(v17216)
  t1146 = extract<15:8>(v17216)
  t1147 = extract<63:56>(v17235)
  t1148 = extract<55:48>(v17235)
  t1149 = extract<47:40>(v17235)
  t1150 = extract<39:32>(v17235)
  t1151 = extract<31:24>(v17235)
  t1152 = extract<23:16>(v17235)
  t1153 = extract<15:8>(v17235)
  t1154 = extract<63:56>(v17252)
  t1155 = extract<55:48>(v17252)
  t1156 = extract<47:40>(v17252)
  t1157 = extract<39:32>(v17252)
  t1158 = extract<31:24>(v17252)
  t1159 = extract<23:16>(v17252)
  t1160 = extract<15:8>(v17252)
  t1161 = extract<63:56>(v17291)
  t1162 = extract<55:48>(v17291)
  t1163 = extract<47:40>(v17291)
  t1164 = extract<39:32>(v17291)
  t1165 = extract<31:24>(v17291)
  t1166 = extract<23:16>(v17291)
  t1167 = extract<15:8>(v17291)
  t1168 = extract<63:56>(v17317)
  t1169 = extract<55:48>(v17317)
  t1170 = extract<47:40>(v17317)
  t1171 = extract<39:32>(v17317)
  t1172 = extract<31:24>(v17317)
  t1173 = extract<23:16>(v17317)
  t1174 = extract<15:8>(v17317)
  t1175 = extract<63:56>(v17491)
  t1176 = extract<55:48>(v17491)
  t1177 = extract<47:40>(v17491)
  t1178 = extract<39:32>(v17491)
  t1179 = extract<31:24>(v17491)
  t1180 = extract<23:16>(v17491)
  t1181 = extract<15:8>(v17491)
  t1182 = extract<63:56>(v17532)
  t1183 = extract<55:48>(v17532)
  t1184 = extract<47:40>(v17532)
  t1185 = extract<39:32>(v17532)
  t1186 = extract<31:24>(v17532)
  t1187 = extract<23:16>(v17532)
  t1188 = extract<15:8>(v17532)
  t1189 = extract<63:56>(v17553)
  t1190 = extract<55:48>(v17553)
  t1191 = extract<47:40>(v17553)
  t1192 = extract<39:32>(v17553)
  t1193 = extract<31:24>(v17553)
  t1194 = extract<23:16>(v17553)
  t1195 = extract<15:8>(v17553)
  t1196 = extract<63:56>(v17572)
  t1197 = extract<55:48>(v17572)
  t1198 = extract<47:40>(v17572)
  t1199 = extract<39:32>(v17572)
  t1200 = extract<31:24>(v17572)
  t1201 = extract<23:16>(v17572)
  t1202 = extract<15:8>(v17572)
  t1203 = extract<63:56>(v19714)
  t1204 = extract<55:48>(v19714)
  t1205 = extract<47:40>(v19714)
  t1206 = extract<39:32>(v19714)
  t1207 = extract<31:24>(v19714)
  t1208 = extract<23:16>(v19714)
  t1209 = extract<15:8>(v19714)
  t1210 = extract<63:56>(v21538)
  t1211 = extract<55:48>(v21538)
  t1212 = extract<47:40>(v21538)
  t1213 = extract<39:32>(v21538)
  t1214 = extract<31:24>(v21538)
  t1215 = extract<23:16>(v21538)
  t1216 = extract<15:8>(v21538)
  t1217 = extract<63:56>(v21975)
  t1218 = extract<55:48>(v21975)
  t1219 = extract<47:40>(v21975)
  t1220 = extract<39:32>(v21975)
  t1221 = extract<31:24>(v21975)
  t1222 = extract<23:16>(v21975)
  t1223 = extract<15:8>(v21975)
  t1224 = extract<63:56>(v22323)
  t1225 = extract<55:48>(v22323)
  t1226 = extract<47:40>(v22323)
  t1227 = extract<39:32>(v22323)
  t1228 = extract<31:24>(v22323)
  t1229 = extract<23:16>(v22323)
  t1230 = extract<15:8>(v22323)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401791b7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14073ccb4: mov rbp, rsp
    rbp = v2770;

    // 0x14073ccbe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14073ccc9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14073ccd5: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14073ccdd: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x14073cce5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14073cd0c: mov rdx, rcx
    rdx = v2850;

    // 0x14073cd16: sub rax, r10
    rax = t1;

    // 0x14073cd1d: sub rax, rdi
    rax = t2;

    // 0x14073cd2a: add rcx, rax
    rcx = t3;

    // 0x14073cd31: mov r15, rdx
    r15 = v2852;

    // 0x14073cd38: add rdi, r10
    rdi = t4;

    // 0x14073cd3b: add rdi, rcx
    rdi = v2910;

    // 0x14073cd3e: mov rsi, r8
    rsi = v2818;

    // 0x14073cd4f: mov rax, rsi
    rax = v2928;

    // 0x14073cd55: mov rcx, rax
    rcx = v2939;

    // 0x14073cd58: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14073cd61: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14073cd70: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14073cd7c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14073cd8b: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14073cd9a: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14073cda9: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14073cdb8: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14073cdc7: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x14073ce1f: lea r9, [r8 + r10]
    r9 = t5;

    // 0x14073ce34: sub r8, r9
    r8 = t6;

    // 0x14073ce3e: add r11, r8
    r11 = t7;

    // 0x14073ce48: add rax, rcx
    rax = v2944;

    // 0x14073ce5a: add rsi, rsi
    rsi = v3211;

    // 0x14073ce67: lea rcx, [rax + r8]
    rcx = v3226;

    // 0x14073ce6b: mov r9, rcx
    r9 = v3228;

    // 0x14073ce6e: sub rcx, rsi
    rcx = v3228;

    // 0x14073ce74: mov rsi, rax
    rsi = v3193;

    // 0x14073cebf: add rax, r10
    rax = t8;

    // 0x14073cec2: sub rax, rsi
    rax = t9;

    // 0x14073ced6: add rcx, rax
    rcx = t10;

    // 0x14073cee6: mov r13, r14
    r13 = v2822;

    // 0x14073cef4: mov r8, r10
    r8 = v2820;

    // 0x14073cef7: sub r8, rax
    r8 = t11;

    // 0x14073cefe: add rdx, r8
    rdx = t12;

    // 0x14073cf0b: add rax, rdx
    rax = t13;

    // 0x14073cf16: mov r15, rcx
    r15 = v3471;

    // 0x14073cf19: mov rsi, rcx
    rsi = v3471;

    // 0x14073cf20: mov rdx, rdi
    rdx = v3054;

    // 0x14073cf27: mov r8, rdi
    r8 = v3054;

    // 0x14073cf37: sub rcx, rdi
    rcx = v3471;

    // 0x14073cf56: or r15, rcx
    r15 = v3529;

    // 0x14073cf61: mov r8, rsi
    r8 = v3475;

    // 0x14073cf82: mov r14, r15
    r14 = v3585;

    // 0x14073cf85: xor r14, rbx
    r14 = v3645;

    // 0x14073cf8c: mov rdx, r14
    rdx = v3656;

    // 0x14073cfa5: mov r11, r14
    r11 = v3656;

    // 0x14073cfc0: mov rsi, r15
    rsi = v3585;

    // 0x14073cfc3: xor rsi, r13
    rsi = v3724;

    // 0x14073cfca: mov rdx, rsi
    rdx = v3735;

    // 0x14073cfd1: mov r10, rsi
    r10 = v3735;

    // 0x14073cffa: mov r13, r15
    r13 = v3585;

    // 0x14073cffd: xor r13, rbx
    r13 = v3797;

    // 0x14073d004: mov rdx, r13
    rdx = v3808;

    // 0x14073d00b: mov r14, r13
    r14 = v3808;

    // 0x14073d016: shr r14, cl
    r14 = v3825;

    // 0x14073d03a: xor r15, r11
    r15 = v3868;

    // 0x14073d041: mov rdx, r15
    rdx = v3877;

    // 0x14073d048: mov rbx, r15
    rbx = v3877;

    // 0x14073d063: or rcx, rsi
    rcx = v3843;

    // 0x14073d07d: or rdx, rcx
    rdx = v3919;

    // 0x14073d09a: mov r15, rcx
    r15 = v3992;

    // 0x14073d0ae: mov r11, qword ptr [rbp - 0x18]
    r11 = v2822;

    // 0x14073d0b5: add rcx, qword ptr [rbp - 0x10]
    rcx = t14;

    // 0x14073d0b9: sub rcx, rax
    rcx = v4022;

    // 0x14073d0c6: add rdx, rcx
    rdx = t15;

    // 0x14073d0d0: add rax, r13
    rax = v4048;

    // 0x14073d0d3: mov r14, qword ptr [rbp - 0x30]
    r14 = v2852;

    // 0x14073d0e9: mov rdi, rcx
    rdi = v4064;

    // 0x14073d0ec: mov r8, rcx
    r8 = v4064;

    // 0x14073d0ef: xor rdi, rax
    rdi = v4066;

    // 0x14073d0f6: mov rsi, rdi
    rsi = v4079;

    // 0x14073d0fd: mov rdx, rdi
    rdx = v4079;

    // 0x14073d11c: mov rdi, r8
    rdi = v4070;

    // 0x14073d11f: xor rdi, rax
    rdi = v4123;

    // 0x14073d126: mov rsi, rdi
    rsi = v4134;

    // 0x14073d12d: mov r9, rdi
    r9 = v4134;

    // 0x14073d145: mov r10, r9
    r10 = v4174;

    // 0x14073d15f: mov rdi, r8
    rdi = v4070;

    // 0x14073d162: mov r9, r8
    r9 = v4070;

    // 0x14073d169: xor rdi, rdx
    rdi = v4196;

    // 0x14073d170: mov rsi, rdi
    rsi = v4220;

    // 0x14073d177: mov r8, rdi
    r8 = v4220;

    // 0x14073d1b0: mov r11, qword ptr [rbp - 0x48]
    r11 = v2820;

    // 0x14073d1b4: sub r13, r11
    r13 = t16;

    // 0x14073d1ca: or rcx, rax
    rcx = v4189;

    // 0x14073d1e3: mov r8, r9
    r8 = v4200;

    // 0x14073d1e6: xor r8, rax
    r8 = v4356;

    // 0x14073d1ed: mov rsi, r8
    rsi = v4367;

    // 0x14073d1f4: mov r9, r8
    r9 = v4367;

    // 0x14073d242: or r15, rcx
    r15 = v4468;

    // 0x14073d245: lea rcx, [rdi + r13]
    rcx = t17;

    // 0x14073d249: imul rcx, r15
    rcx = v4488;

    // 0x14073d24d: mov r13, qword ptr [rbp - 0x28]
    r13 = v2856;

    // 0x14073d251: add rdi, r13
    rdi = t18;

    // 0x14073d254: sub rdi, rcx
    rdi = t19;

    // 0x14073d257: add rdx, r11
    rdx = t20;

    // 0x14073d25a: add rdx, rcx
    rdx = t21;

    // 0x14073d261: add rdx, rdi
    rdx = v4520;

    // 0x14073d27b: mov r8, rax
    r8 = v4542;

    // 0x14073d27e: xor r8, rdi
    r8 = v4544;

    // 0x14073d285: mov rsi, r8
    rsi = v4555;

    // 0x14073d28c: mov rdx, r8
    rdx = v4555;

    // 0x14073d2ab: mov r8, rax
    r8 = v4542;

    // 0x14073d2ae: xor r8, rdi
    r8 = v4599;

    // 0x14073d2b5: mov rsi, r8
    rsi = v4610;

    // 0x14073d2bc: mov r9, r8
    r9 = v4610;

    // 0x14073d2d4: mov r10, r9
    r10 = v4650;

    // 0x14073d2ee: mov rdi, rax
    rdi = v4542;

    // 0x14073d2f5: xor rdi, rdx
    rdi = v4672;

    // 0x14073d2fc: mov rsi, rdi
    rsi = v4694;

    // 0x14073d303: mov r9, rdi
    r9 = v4694;

    // 0x14073d31b: mov r14, r10
    r14 = v4661;

    // 0x14073d339: mov r11, qword ptr [rbp - 0x18]
    r11 = v2822;

    // 0x14073d368: xor rax, r8
    rax = v4813;

    // 0x14073d36f: mov rsi, rax
    rsi = v4822;

    // 0x14073d376: mov r10, rax
    r10 = v4822;

    // 0x14073d3b2: mov rsi, r15
    rsi = v4481;

    // 0x14073d3b5: or rsi, rax
    rsi = v4914;

    // 0x14073d3bc: mov rax, qword ptr [rbp - 0x68]
    rax = v4302;

    // 0x14073d3c0: lea rcx, [rdi + rax]
    rcx = t22;

    // 0x14073d3c4: imul rcx, rsi
    rcx = v4936;

    // 0x14073d3c8: add rdi, r13
    rdi = t23;

    // 0x14073d3cb: sub rdi, rcx
    rdi = t24;

    // 0x14073d3ce: add rdx, qword ptr [rbp - 0x48]
    rdx = t25;

    // 0x14073d3d2: add rdx, rcx
    rdx = t26;

    // 0x14073d3da: add rdx, rdi
    rdx = v4966;

    // 0x14073d3f4: mov rdi, rcx
    rdi = v4988;

    // 0x14073d3f7: mov r9, rcx
    r9 = v4988;

    // 0x14073d3fa: xor rdi, rdx
    rdi = v4990;

    // 0x14073d401: mov rsi, rdi
    rsi = v5003;

    // 0x14073d408: mov r8, rdi
    r8 = v5003;

    // 0x14073d427: mov rdi, r9
    rdi = v4994;

    // 0x14073d42a: mov r10, r9
    r10 = v4994;

    // 0x14073d42d: xor rdi, rdx
    rdi = v5047;

    // 0x14073d434: mov rsi, rdi
    rsi = v5060;

    // 0x14073d43b: mov r9, rdi
    r9 = v5060;

    // 0x14073d46d: mov r14, r9
    r14 = v5100;

    // 0x14073d4a1: mov rbx, r10
    rbx = v5051;

    // 0x14073d4ab: mov r9, r10
    r9 = v5051;

    // 0x14073d4ae: xor r9, r8
    r9 = v5178;

    // 0x14073d4b5: mov rsi, r9
    rsi = v5202;

    // 0x14073d4bc: mov r10, r9
    r10 = v5202;

    // 0x14073d4cb: shr r10, cl
    r10 = v5223;

    // 0x14073d50d: mov r9, rbx
    r9 = v5180;

    // 0x14073d510: xor r9, rax
    r9 = v5314;

    // 0x14073d517: mov rsi, r9
    rsi = v5325;

    // 0x14073d51e: mov r10, r9
    r10 = v5325;

    // 0x14073d562: mov r13, r8
    r13 = v5301;

    // 0x14073d568: or r13, r15
    r13 = v5430;

    // 0x14073d575: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2820;

    // 0x14073d579: add rcx, rsi
    rcx = t27;

    // 0x14073d57c: add rcx, rdi
    rcx = t28;

    // 0x14073d586: or r13, qword ptr [rbp - 0x70]
    r13 = v5437;

    // 0x14073d58a: mov r15, qword ptr [rbp - 0x68]
    r15 = v4302;

    // 0x14073d58e: lea rax, [rdx + r15]
    rax = t29;

    // 0x14073d592: imul rax, r13
    rax = v5484;

    // 0x14073d596: mov r8, qword ptr [rbp - 0x28]
    r8 = v2856;

    // 0x14073d59a: add rdx, r8
    rdx = t30;

    // 0x14073d59d: sub rdx, rax
    rdx = t31;

    // 0x14073d5a0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2852;

    // 0x14073d5a8: add rax, rcx
    rax = t32;

    // 0x14073d5d0: lea rdx, [rcx + r15]
    rdx = t33;

    // 0x14073d5d4: imul rdx, r13
    rdx = v5554;

    // 0x14073d5d8: add rcx, r8
    rcx = t34;

    // 0x14073d5db: sub rcx, rdx
    rcx = t35;

    // 0x14073d5de: add rax, rsi
    rax = t36;

    // 0x14073d5e1: add rax, rdx
    rax = t37;

    // 0x14073d5e8: add rax, rcx
    rax = v5584;

    // 0x14073d5f9: mov rax, qword ptr [rbp - 0x20]
    rax = v2972;

    // 0x14073d611: mov r9, r11
    r9 = v4769;

    // 0x14073d62b: mov r11, rdi
    r11 = v5508;

    // 0x14073d64c: add rcx, rsi
    rcx = t38;

    // 0x14073d64f: mov rdi, rsi
    rdi = v5446;

    // 0x14073d652: add rcx, r10
    rcx = t39;

    // 0x14073d659: mov rsi, r8
    rsi = v5615;

    // 0x14073d666: mov r8, r9
    r8 = v5627;

    // 0x14073d689: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4070;

    // 0x14073d6a8: mov rcx, r15
    rcx = v5482;

    // 0x14073d6ab: sub rcx, rax
    rcx = t40;

    // 0x14073d6b8: add rdx, rcx
    rdx = t41;

    // 0x14073d6bb: imul rdx, r13
    rdx = v5815;

    // 0x14073d6cf: sub rcx, rdx
    rcx = t42;

    // 0x14073d6dc: add rsi, rcx
    rsi = t43;

    // 0x14073d6df: add rax, rdi
    rax = t44;

    // 0x14073d6e2: add rax, rdx
    rax = t45;

    // 0x14073d6e9: add rax, rsi
    rax = v5870;

    // 0x14073d72b: mov rcx, rdi
    rcx = v5892;

    // 0x14073d73e: mov r8, qword ptr [rbp - 0x130]
    r8 = v3024;

    // 0x14073d745: mov rsi, r8
    rsi = v5960;

    // 0x14073d748: sub rsi, rdi
    rsi = v5962;

    // 0x14073d74b: and rsi, rdx
    rsi = t46;

    // 0x14073d74e: shr r8, 0x27
    r8 = t47;

    // 0x14073d759: adc r8d, 0
    r8 = t48;

    // 0x14073d761: adc r8d, -1
    r8 = t49;

    // 0x14073d765: sub r8d, edi
    r8 = t49;

    // 0x14073d768: shl r8, 0x27
    r8 = t50;

    // 0x14073d76c: or r8, rsi
    r8 = t51;

    // 0x14073d779: mov rbx, r8
    rbx = v6042;

    // 0x14073d77c: xor rbx, r10
    rbx = t52;

    // 0x14073d77f: imul rbx, r10
    rbx = t53;

    // 0x14073d783: mov rsi, rbx
    rsi = v6060;

    // 0x14073d786: shr rsi, 0x3c
    rsi = t54;

    // 0x14073d78a: mov rdi, rbx
    rdi = v6060;

    // 0x14073d794: shr rdi, cl
    rdi = t55;

    // 0x14073d797: mov ecx, esi
    rcx = t56;

    // 0x14073d799: shr rdi, cl
    rdi = t57;

    // 0x14073d79c: xor rdi, rbx
    rdi = t58;

    // 0x14073d79f: imul rdi, r10
    rdi = t59;

    // 0x14073d7ad: mov rdx, r8
    rdx = v6042;

    // 0x14073d7b0: xor rdx, rbx
    rdx = t60;

    // 0x14073d7b3: imul rdx, rbx
    rdx = t61;

    // 0x14073d7b7: mov rsi, rdx
    rsi = v6118;

    // 0x14073d7ba: shr rsi, 0x3c
    rsi = t62;

    // 0x14073d7be: mov r10, rdx
    r10 = v6118;

    // 0x14073d7c4: shr r10, cl
    r10 = t63;

    // 0x14073d7c7: mov ecx, esi
    rcx = t64;

    // 0x14073d7c9: shr r10, cl
    r10 = t65;

    // 0x14073d7cc: xor r10, rdx
    r10 = t66;

    // 0x14073d7cf: imul r10, rbx
    r10 = t67;

    // 0x14073d7d3: xor rdi, r10
    rdi = t68;

    // 0x14073d7e8: setne sil
    rsi = t69;

    // 0x14073d7f3: sete r14b
    r14 = t70;

    // 0x14073d808: mov rdi, r8
    rdi = v6042;

    // 0x14073d80b: xor rdi, rdx
    rdi = t71;

    // 0x14073d80e: imul rdi, rdx
    rdi = t72;

    // 0x14073d812: mov rsi, rdi
    rsi = v6227;

    // 0x14073d815: shr rsi, 0x3c
    rsi = t73;

    // 0x14073d819: mov rbx, rdi
    rbx = v6227;

    // 0x14073d81f: shr rbx, cl
    rbx = t74;

    // 0x14073d822: mov ecx, esi
    rcx = t75;

    // 0x14073d824: shr rbx, cl
    rbx = t76;

    // 0x14073d827: xor rbx, rdi
    rbx = t77;

    // 0x14073d82a: imul rbx, rdx
    rbx = t78;

    // 0x14073d82e: xor rbx, r10
    rbx = t79;

    // 0x14073d849: setne sil
    rsi = t80;

    // 0x14073d854: sete dl
    rdx = t81;

    // 0x14073d867: mov rdi, r8
    rdi = v6042;

    // 0x14073d86a: xor rdi, r11
    rdi = t82;

    // 0x14073d86d: imul rdi, r11
    rdi = t83;

    // 0x14073d871: mov rsi, rdi
    rsi = v6347;

    // 0x14073d874: shr rsi, 0x3c
    rsi = t84;

    // 0x14073d878: mov rbx, rdi
    rbx = v6347;

    // 0x14073d87e: shr rbx, cl
    rbx = t85;

    // 0x14073d881: mov ecx, esi
    rcx = t86;

    // 0x14073d883: shr rbx, cl
    rbx = t87;

    // 0x14073d886: xor rbx, rdi
    rbx = t88;

    // 0x14073d889: imul rbx, r11
    rbx = t89;

    // 0x14073d88d: and edx, r14d
    rdx = t90;

    // 0x14073d890: mov esi, edx
    rsi = t90;

    // 0x14073d898: xor rbx, r10
    rbx = t91;

    // 0x14073d8ac: setne dl
    rdx = t92;

    // 0x14073d8b6: sete dil
    rdi = t93;

    // 0x14073d8ba: mov edx, edi
    rdx = t94;

    // 0x14073d8c2: sub r15, r12
    r15 = t95;

    // 0x14073d8cf: add r15, rcx
    r15 = t96;

    // 0x14073d8d2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2856;

    // 0x14073d8d6: sub rbx, r12
    rbx = t97;

    // 0x14073d8d9: add rbx, rcx
    rbx = t98;

    // 0x14073d8e6: add rdi, qword ptr [rbp - 0x48]
    rdi = t99;

    // 0x14073d8ea: add rdi, r12
    rdi = t100;

    // 0x14073d8ed: mov r10d, esi
    r10 = t90;

    // 0x14073d8f0: and r10d, edx
    r10 = t101;

    // 0x14073d8f3: imul rax, r10
    rax = t102;

    // 0x14073d8f7: mov rdx, r15
    rdx = v6475;

    // 0x14073d8fa: sub rdx, rax
    rdx = t103;

    // 0x14073d8fd: imul rdx, r13
    rdx = v6535;

    // 0x14073d901: mov rsi, rbx
    rsi = v6493;

    // 0x14073d904: sub rsi, rax
    rsi = t104;

    // 0x14073d907: sub rsi, rdx
    rsi = t105;

    // 0x14073d90a: add rax, rdi
    rax = t106;

    // 0x14073d90d: add rax, rdx
    rax = t107;

    // 0x14073d910: mov r11, qword ptr [rbp - 0x30]
    r11 = v2852;

    // 0x14073d921: mov rdx, r13
    rdx = v5475;

    // 0x14073d924: or rdx, r10
    rdx = t108;

    // 0x14073d927: or rdx, rax
    rdx = v6600;

    // 0x14073d92a: imul rdx, r15
    rdx = t109;

    // 0x14073d92e: sub rbx, rdx
    rbx = t110;

    // 0x14073d931: add rdx, rdi
    rdx = t111;

    // 0x14073d938: mov r12, qword ptr [rbp - 0x18]
    r12 = v2822;

    // 0x14073d95b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3430;

    // 0x14073d95f: add rdx, rbx
    rdx = t112;

    // 0x14073d96c: add r9, rdx
    r9 = t113;

    // 0x14073d97c: add rdx, rbx
    rdx = t114;

    // 0x14073d989: add rdi, rdx
    rdi = t115;

    // 0x14073d994: sub rdi, r9
    rdi = v6724;

    // 0x14073d99b: add rdi, r9
    rdi = v6720;

    // 0x14073d99e: sub rbx, rdi
    rbx = v6673;

    // 0x14073d9a1: lea rcx, [rdi + rbp]
    rcx = v2782;

    // 0x14073d9c0: add rax, rbx
    rax = t116;

    // 0x14073d9c3: add rcx, rdi
    rcx = v6758;

    // 0x14073d9cd: sub rax, rdi
    rax = v6787;

    // 0x14073d9da: add rcx, rax
    rcx = t117;

    // 0x14073d9ee: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2972;

    // 0x14073da0c: mov rax, qword ptr [rbp - 0x50]
    rax = v5301;

    // 0x14073da17: or rax, qword ptr [rbp - 0xf0]
    rax = v6884;

    // 0x14073da1e: mov r9, rax
    r9 = v6891;

    // 0x14073da33: mov r15, qword ptr [rbp - 0x90]
    r15 = v3992;

    // 0x14073da3f: mov r14, rdx
    r14 = v6920;

    // 0x14073da55: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4916;

    // 0x14073da5c: imul rdx, rdi
    rdx = v6874;

    // 0x14073da60: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5662;

    // 0x14073da6d: mov rsi, rdx
    rsi = v6976;

    // 0x14073da87: add rcx, rdx
    rcx = v7018;

    // 0x14073dabb: imul rdi, r10
    rdi = t118;

    // 0x14073dacf: sub rcx, rdi
    rcx = t119;

    // 0x14073dadc: add r9, rcx
    r9 = t120;

    // 0x14073dae6: add rdx, rdi
    rdx = t121;

    // 0x14073daf3: add rcx, rdx
    rcx = t122;

    // 0x14073daf6: mov r13, rcx
    r13 = v7142;

    // 0x14073db03: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5051;

    // 0x14073db0a: xor rcx, rdx
    rcx = v7152;

    // 0x14073db11: mov rsi, rcx
    rsi = v7163;

    // 0x14073db18: mov rbx, rcx
    rbx = v7163;

    // 0x14073db1b: mov rdi, rcx
    rdi = v7163;

    // 0x14073db1e: mov r10b, byte ptr [rbp - 0x40]
    r10 = t123;

    // 0x14073db22: mov ecx, r10d
    rcx = t124;

    // 0x14073db31: add r13, r9
    r13 = v7150;

    // 0x14073db5e: lea rdi, [rbx + r13]
    rdi = v7235;

    // 0x14073db81: sub rdi, r11
    rdi = v7250;

    // 0x14073db95: xor r8, rdx
    r8 = t125;

    // 0x14073db98: imul r8, rdx
    r8 = t126;

    // 0x14073db9c: mov rsi, r8
    rsi = v7316;

    // 0x14073db9f: shr rsi, 0x3c
    rsi = t127;

    // 0x14073dba3: mov r9, r8
    r9 = v7316;

    // 0x14073dba6: mov ecx, r10d
    rcx = t128;

    // 0x14073dba9: shr r9, cl
    r9 = t129;

    // 0x14073dbac: mov ecx, esi
    rcx = t130;

    // 0x14073dbae: shr r9, cl
    r9 = t131;

    // 0x14073dbbe: mov rdi, rcx
    rdi = v7353;

    // 0x14073dbc1: xor r9, r8
    r9 = t132;

    // 0x14073dbc4: imul r9, rdx
    r9 = t133;

    // 0x14073dbc8: xor r9, qword ptr [rbp - 0xe0]
    r9 = t134;

    // 0x14073dbd4: mov rsi, rcx
    rsi = v7383;

    // 0x14073dbdb: mov edx, dword ptr [rbp - 0xa0]
    rdx = t90;

    // 0x14073dbe1: mov ecx, edx
    rcx = t90;

    // 0x14073dbe6: mov r10d, dword ptr [rbp - 0x9c]
    r10 = t135;

    // 0x14073dbf6: mov r15, rdi
    r15 = v7361;

    // 0x14073dc1f: sub r13, r11
    r13 = v7246;

    // 0x14073dc22: lea rax, [rbx + r13]
    rax = v7235;

    // 0x14073dc26: add rax, r9
    rax = t136;

    // 0x14073dc29: sub rax, r15
    rax = v7517;

    // 0x14073dc3d: add r11, rax
    r11 = t137;

    // 0x14073dc44: sub rax, r11
    rax = v7525;

    // 0x14073dc58: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4542;

    // 0x14073dc5c: xor rcx, rdx
    rcx = v7577;

    // 0x14073dc63: mov rsi, rcx
    rsi = v7588;

    // 0x14073dc6a: mov rdi, rcx
    rdi = v7588;

    // 0x14073dc6d: mov r8, rcx
    r8 = v7588;

    // 0x14073dc89: add rbx, rax
    rbx = t138;

    // 0x14073dca8: mov r9, qword ptr [rbp - 0x160]
    r9 = v5522;

    // 0x14073dcaf: mov rdx, r9
    rdx = v7666;

    // 0x14073dcb2: xor rdx, rax
    rdx = v7664;

    // 0x14073dcb9: mov rsi, rdx
    rsi = v7677;

    // 0x14073dcc0: mov r8, rdx
    r8 = v7677;

    // 0x14073dcdf: mov rdx, r9
    rdx = v7666;

    // 0x14073dce2: mov r10, r9
    r10 = v7666;

    // 0x14073dce5: xor rdx, rax
    rdx = v7721;

    // 0x14073dcec: mov rsi, rdx
    rsi = v7734;

    // 0x14073dcf3: mov r9, rdx
    r9 = v7734;

    // 0x14073dcfe: shr r9, cl
    r9 = v7751;

    // 0x14073dd08: mov rax, qword ptr [rbp - 0x10]
    rax = v6824;

    // 0x14073dd26: mov rax, qword ptr [rbp - 0x90]
    rax = v3992;

    // 0x14073dd3a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4896;

    // 0x14073dd44: mov r14, rax
    r14 = v7799;

    // 0x14073dd47: sub r13, r15
    r13 = v7507;

    // 0x14073dd4a: mov rax, r13
    rax = v7842;

    // 0x14073dd4d: sub rax, r11
    rax = v7850;

    // 0x14073dd50: sub rax, rbx
    rax = v7852;

    // 0x14073dd60: add rsi, rax
    rsi = v7870;

    // 0x14073dd8d: mov r11, r10
    r11 = v7725;

    // 0x14073dd90: mov r15, r10
    r15 = v7725;

    // 0x14073dd93: xor r11, r9
    r11 = v7924;

    // 0x14073dd9a: mov rsi, r11
    rsi = v7937;

    // 0x14073dda1: mov rbx, r11
    rbx = v7937;

    // 0x14073ddd8: mov r11, r15
    r11 = v7928;

    // 0x14073dddb: xor r11, r9
    r11 = v8004;

    // 0x14073dde2: mov rsi, r11
    rsi = v8015;

    // 0x14073dde9: mov rbx, r11
    rbx = v8015;

    // 0x14073de1c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4441;

    // 0x14073de2b: mov rdi, rsi
    rdi = v8109;

    // 0x14073de3f: mov r9, qword ptr [rbp - 0x60]
    r9 = v4070;

    // 0x14073de43: xor r9, r8
    r9 = v8129;

    // 0x14073de4a: mov rsi, r9
    rsi = v8140;

    // 0x14073de51: mov r10, r9
    r10 = v8140;

    // 0x14073de74: sub rax, qword ptr [rbp - 0x38]
    rax = v7860;

    // 0x14073de85: add rbx, rax
    rbx = v8202;

    // 0x14073de8c: sub rax, rbx
    rax = v8202;

    // 0x14073de99: add r14, rax
    r14 = v8240;

    // 0x14073dea6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2946;

    // 0x14073deaa: mov r9, rdi
    r9 = v8252;

    // 0x14073dead: xor r9, r10
    r9 = t139;

    // 0x14073deb0: imul r9, r10
    r9 = t140;

    // 0x14073deb4: mov rsi, r9
    rsi = v8263;

    // 0x14073deb7: shr rsi, 0x3c
    rsi = t141;

    // 0x14073debb: mov r8, qword ptr [rbp - 0x18]
    r8 = v2822;

    // 0x14073dec6: mov r15, r9
    r15 = v8263;

    // 0x14073decb: shr r15, cl
    r15 = v8295;

    // 0x14073dece: mov ecx, esi
    rcx = t142;

    // 0x14073ded0: shr r15, cl
    r15 = t143;

    // 0x14073ded3: xor r15, r9
    r15 = t144;

    // 0x14073dee0: mov r12, rdi
    r12 = v8252;

    // 0x14073dee3: xor r12, r11
    r12 = t145;

    // 0x14073dee6: imul r12, r11
    r12 = t146;

    // 0x14073deea: mov rsi, r12
    rsi = v8334;

    // 0x14073deed: shr rsi, 0x3c
    rsi = t147;

    // 0x14073def1: mov r9, r12
    r9 = v8334;

    // 0x14073def6: shr r9, cl
    r9 = v8347;

    // 0x14073def9: mov ecx, esi
    rcx = t148;

    // 0x14073defb: shr r9, cl
    r9 = t149;

    // 0x14073defe: imul r15, r10
    r15 = t150;

    // 0x14073df02: xor r9, r12
    r9 = t151;

    // 0x14073df05: imul r9, r11
    r9 = t152;

    // 0x14073df09: mov r10, qword ptr [rbp - 0x30]
    r10 = v2852;

    // 0x14073df25: xor r15, r9
    r15 = t153;

    // 0x14073df35: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6795;

    // 0x14073df3c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7780;

    // 0x14073df5c: mov r14, rdi
    r14 = v8252;

    // 0x14073df5f: xor r14, r11
    r14 = t154;

    // 0x14073df62: imul r14, r11
    r14 = t155;

    // 0x14073df66: mov rsi, r14
    rsi = v8471;

    // 0x14073df69: shr rsi, 0x3c
    rsi = t156;

    // 0x14073df6d: mov r15, r14
    r15 = v8471;

    // 0x14073df72: shr r15, cl
    r15 = v8484;

    // 0x14073df75: mov ecx, esi
    rcx = t157;

    // 0x14073df77: shr r15, cl
    r15 = t158;

    // 0x14073df84: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7030;

    // 0x14073df8b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7205;

    // 0x14073df96: xor r15, r14
    r15 = t159;

    // 0x14073df99: imul r15, r11
    r15 = t160;

    // 0x14073df9d: xor r15, r9
    r15 = t161;

    // 0x14073dfb0: sete r8b
    r8 = t162;

    // 0x14073dfc5: mov r14, rdi
    r14 = v8252;

    // 0x14073dfc8: xor r14, r11
    r14 = t163;

    // 0x14073dfcb: imul r14, r11
    r14 = t164;

    // 0x14073dfcf: mov rsi, r14
    rsi = v8581;

    // 0x14073dfd2: shr rsi, 0x3c
    rsi = t165;

    // 0x14073dfd6: mov r15, r14
    r15 = v8581;

    // 0x14073dfdb: shr r15, cl
    r15 = v8594;

    // 0x14073dfde: mov ecx, esi
    rcx = t166;

    // 0x14073dfe0: shr r15, cl
    r15 = t167;

    // 0x14073dfe3: xor r15, r14
    r15 = t168;

    // 0x14073dfe6: imul r15, r11
    r15 = t169;

    // 0x14073dfea: mov r12b, byte ptr [rbp - 0xc0]
    r12 = t170;

    // 0x14073dff1: and r12b, r8b
    r12 = t171;

    // 0x14073dff4: and r12b, r10b
    r12 = t172;

    // 0x14073dff7: xor r15, r9
    r15 = t173;

    // 0x14073e009: sete sil
    rsi = t174;

    // 0x14073e00d: mov r8d, esi
    r8 = t175;

    // 0x14073e020: mov rcx, rdi
    rcx = v8252;

    // 0x14073e023: xor rcx, r11
    rcx = t176;

    // 0x14073e026: imul rcx, r11
    rcx = t177;

    // 0x14073e02a: mov rsi, rcx
    rsi = v8689;

    // 0x14073e02d: shr rsi, 0x3c
    rsi = t178;

    // 0x14073e031: mov rdi, rcx
    rdi = v8689;

    // 0x14073e034: mov r14, rcx
    r14 = v8689;

    // 0x14073e039: shr rdi, cl
    rdi = v8702;

    // 0x14073e03c: mov ecx, esi
    rcx = t179;

    // 0x14073e03e: shr rdi, cl
    rdi = t180;

    // 0x14073e041: xor rdi, r14
    rdi = t181;

    // 0x14073e044: imul rdi, r11
    rdi = t182;

    // 0x14073e048: xor rdi, r9
    rdi = t183;

    // 0x14073e052: add r13, rdi
    r13 = v8736;

    // 0x14073e055: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v7554;

    // 0x14073e05c: sub r13, rcx
    r13 = v8754;

    // 0x14073e05f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7805;

    // 0x14073e063: sub r13, rsi
    r13 = v8764;

    // 0x14073e066: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7886;

    // 0x14073e06a: sub r13, rdi
    r13 = v8774;

    // 0x14073e06d: sub r13, rbx
    r13 = v8784;

    // 0x14073e070: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v8407;

    // 0x14073e077: sub r13, r9
    r13 = v8792;

    // 0x14073e084: add rax, r13
    rax = t184;

    // 0x14073e087: add rdx, qword ptr [rbp - 0x138]
    rdx = v2792;

    // 0x14073e08e: add rdx, qword ptr [rbp - 0x1c0]
    rdx = v8820;

    // 0x14073e095: add rdx, qword ptr [rbp - 0x1b8]
    rdx = v8828;

    // 0x14073e09c: add rdx, rcx
    rdx = v8836;

    // 0x14073e09f: add rdx, rsi
    rdx = v8844;

    // 0x14073e0a2: add rdx, rdi
    rdx = v8852;

    // 0x14073e0a5: add rdx, rbx
    rdx = v8860;

    // 0x14073e0a8: add rdx, r9
    rdx = v8868;

    // 0x14073e0ca: add rcx, rax
    rcx = v8886;

    // 0x14073e0df: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2805;

    // 0x14073e0e6: imul rcx, rsi
    rcx = t185;

    // 0x14073e0ea: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6927;

    // 0x14073e0f1: mov r11, qword ptr [rbp - 0x128]
    r11 = v4468;

    // 0x14073e0f8: or rdi, r11
    rdi = v8956;

    // 0x14073e0ff: mov rdx, rdi
    rdx = v8958;

    // 0x14073e102: imul rdx, rsi
    rdx = v8948;

    // 0x14073e110: mov r8, rdx
    r8 = v8978;

    // 0x14073e113: imul r8, r9
    r8 = t186;

    // 0x14073e117: add r8, rcx
    r8 = t187;

    // 0x14073e11a: imul rdx, rax
    rdx = t188;

    // 0x14073e122: imul rdi, rsi
    rdi = t189;

    // 0x14073e126: imul rsi, r9
    rsi = t190;

    // 0x14073e134: mov r15, qword ptr [rbp - 0x18]
    r15 = v2822;

    // 0x14073e13b: add rax, qword ptr [rbp - 0x48]
    rax = t191;

    // 0x14073e13f: lea r9, [rdi + rax]
    r9 = t192;

    // 0x14073e14d: add r9, rcx
    r9 = t193;

    // 0x14073e150: add r9, rdx
    r9 = t194;

    // 0x14073e158: sub rdx, r9
    rdx = v8998;

    // 0x14073e15b: add rsi, rdx
    rsi = t195;

    // 0x14073e15e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7489;

    // 0x14073e162: mov r10, rcx
    r10 = v9071;

    // 0x14073e169: add rdi, rdx
    rdi = t196;

    // 0x14073e16c: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v5456;

    // 0x14073e173: add r12, rdi
    r12 = t197;

    // 0x14073e176: sub r12, r10
    r12 = v9089;

    // 0x14073e179: mov r14, qword ptr [rbp - 0x28]
    r14 = v7424;

    // 0x14073e181: sub rdx, r10
    rdx = v9055;

    // 0x14073e184: sub rdx, r12
    rdx = v9111;

    // 0x14073e187: add rdi, qword ptr [rbp - 0xb8]
    rdi = v9079;

    // 0x14073e18e: sub rdi, r10
    rdi = v9127;

    // 0x14073e191: add r10, r12
    r10 = v9107;

    // 0x14073e194: sub rdi, r12
    rdi = v9135;

    // 0x14073e197: add r9, r8
    r9 = v8990;

    // 0x14073e19a: sub rsi, r10
    rsi = v9063;

    // 0x14073e19d: add r9, r10
    r9 = v9159;

    // 0x14073e1a0: mov r13, qword ptr [rbp - 0x70]
    r13 = v7822;

    // 0x14073e1a8: sub rsi, rdx
    rsi = v9167;

    // 0x14073e1ab: sub rdi, rdx
    rdi = v9151;

    // 0x14073e1ae: add r9, rdx
    r9 = v9175;

    // 0x14073e1b1: mov rdx, rsi
    rdx = v9189;

    // 0x14073e1b4: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8109;

    // 0x14073e1bf: sub rdi, rdx
    rdi = v9197;

    // 0x14073e1c2: sub rsi, rdx
    rsi = v9189;

    // 0x14073e1c5: add r9, rdx
    r9 = v9205;

    // 0x14073e1cd: mov rdx, rsi
    rdx = v9229;

    // 0x14073e1d0: sub rdx, rdi
    rdx = v9249;

    // 0x14073e1d3: add r9, rdi
    r9 = v9237;

    // 0x14073e1db: add r9, rdx
    r9 = v9259;

    // 0x14073e1de: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x14073e1e5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8925;

    // 0x14073e1f2: mov rdx, r11
    rdx = v8956;

    // 0x14073e1f5: or rdx, rcx
    rdx = v9305;

    // 0x14073e1fc: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3174;

    // 0x14073e203: imul rdx, rsi
    rdx = v9321;

    // 0x14073e21b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3122;

    // 0x14073e222: add rdi, rdx
    rdi = t198;

    // 0x14073e225: sub r8, rdi
    r8 = t199;

    // 0x14073e232: add rdi, r8
    rdi = t200;

    // 0x14073e239: sub rsi, rdx
    rsi = t201;

    // 0x14073e23c: sub rsi, rdi
    rsi = v9379;

    // 0x14073e249: mov r9, qword ptr [rbp - 0x60]
    r9 = v4070;

    // 0x14073e269: add r8, qword ptr [rbp - 0x188]
    r8 = v3155;

    // 0x14073e270: add r8, r9
    r8 = v9453;

    // 0x14073e27d: add r9, qword ptr [rbp - 0x110]
    r9 = t202;

    // 0x14073e28b: sub r8, rdi
    r8 = v9461;

    // 0x14073e28e: sub r8, rdx
    r8 = t203;

    // 0x14073e291: add rdx, r9
    rdx = t204;

    // 0x14073e294: add rdx, rdi
    rdx = v9506;

    // 0x14073e297: mov r15, rbx
    r15 = v9215;

    // 0x14073e29a: mov r11, r13
    r11 = v9183;

    // 0x14073e29d: or rbx, r13
    rbx = v9183;

    // 0x14073e2a0: mov r9, rsi
    r9 = v9387;

    // 0x14073e2a7: sub r8, r9
    r8 = v9498;

    // 0x14073e2aa: sub rsi, r9
    rsi = v9387;

    // 0x14073e2ad: add rdx, r9
    rdx = v9514;

    // 0x14073e2b0: mov r14, qword ptr [rbp - 0x40]
    r14 = v8394;

    // 0x14073e2b8: sub rsi, r8
    rsi = v9547;

    // 0x14073e2bb: add rdx, r8
    rdx = v9555;

    // 0x14073e2be: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8903;

    // 0x14073e2c6: add rdx, rsi
    rdx = v9577;

    // 0x14073e2ce: mov r8, qword ptr [rbp - 0x130]
    r8 = v3024;

    // 0x14073e2d5: mov r10, qword ptr [rbp - 0x118]
    r10 = v2959;

    // 0x14073e2dc: sub r8, r10
    r8 = t205;

    // 0x14073e2df: mov r13, qword ptr [rbp - 0x90]
    r13 = v3992;

    // 0x14073e2e6: mov r9, r13
    r9 = v9622;

    // 0x14073e2ed: lea rdx, [r9 + r10]
    rdx = v9612;

    // 0x14073e2f1: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5892;

    // 0x14073e2f8: sub rsi, rdx
    rsi = t206;

    // 0x14073e303: add rdx, rsi
    rdx = v9630;

    // 0x14073e306: add rsi, r9
    rsi = v9626;

    // 0x14073e30c: mov r9, rsi
    r9 = v9662;

    // 0x14073e30f: sub r9, r10
    r9 = t207;

    // 0x14073e31c: add rax, rcx
    rax = t208;

    // 0x14073e31f: add rax, r9
    rax = t209;

    // 0x14073e327: add rdx, rax
    rdx = v9646;

    // 0x14073e32a: sub rsi, rax
    rsi = v9662;

    // 0x14073e32d: add r9, qword ptr [rbp - 0xb0]
    r9 = v9672;

    // 0x14073e334: sub r9, rax
    r9 = v9718;

    // 0x14073e337: add r8, rsi
    r8 = v9614;

    // 0x14073e33a: mov rax, r8
    rax = v9734;

    // 0x14073e342: sub r9, rax
    r9 = v9726;

    // 0x14073e34e: add rdx, rcx
    rdx = v9702;

    // 0x14073e351: sub r8, rcx
    r8 = v9734;

    // 0x14073e354: sub rsi, rax
    rsi = v9710;

    // 0x14073e357: sub rsi, r9
    rsi = v9778;

    // 0x14073e35e: add rdx, r8
    rdx = v9762;

    // 0x14073e361: sub rsi, r8
    rsi = v9786;

    // 0x14073e364: mov rax, rdi
    rax = v9585;

    // 0x14073e367: or rax, r14
    rax = v9563;

    // 0x14073e36a: or rax, r15
    rax = v9522;

    // 0x14073e371: add rsi, rdx
    rsi = v9798;

    // 0x14073e38a: mov r10, qword ptr [rbp - 0x120]
    r10 = v2998;

    // 0x14073e391: sub r10, rax
    r10 = t210;

    // 0x14073e39e: add r10, rcx
    r10 = t211;

    // 0x14073e3a1: or rbx, qword ptr [rbp - 0x128]
    rbx = v4468;

    // 0x14073e3af: mov r8, rbx
    r8 = v9882;

    // 0x14073e3b2: or r8, qword ptr [rbp - 0x180]
    r8 = t212;

    // 0x14073e3b9: or r8, qword ptr [rbp - 0x178]
    r8 = t213;

    // 0x14073e3c0: or r8, qword ptr [rbp - 0x170]
    r8 = t214;

    // 0x14073e3c7: or r8, qword ptr [rbp - 0x50]
    r8 = t215;

    // 0x14073e3cb: imul r8, r10
    r8 = t216;

    // 0x14073e3cf: add rax, r8
    rax = t217;

    // 0x14073e3d2: mov r9, qword ptr [rbp - 0x198]
    r9 = v3037;

    // 0x14073e3d9: mov r11, qword ptr [rbp - 0x78]
    r11 = v8958;

    // 0x14073e3dd: imul r11, r9
    r11 = v9942;

    // 0x14073e3ef: imul rbx, r9
    rbx = t218;

    // 0x14073e404: mov rsi, r11
    rsi = v9946;

    // 0x14073e40e: imul rsi, r9
    rsi = t219;

    // 0x14073e416: add rsi, rbx
    rsi = t220;

    // 0x14073e419: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8443;

    // 0x14073e420: add rsi, r9
    rsi = v9999;

    // 0x14073e42a: sub r9, rax
    r9 = t221;

    // 0x14073e42d: add r9, rcx
    r9 = t222;

    // 0x14073e434: mov rcx, r10
    rcx = v9874;

    // 0x14073e437: sub rcx, r9
    rcx = v10048;

    // 0x14073e43a: sub rcx, r8
    rcx = t223;

    // 0x14073e43d: add r9, rax
    r9 = v9934;

    // 0x14073e44a: add rax, r9
    rax = t224;

    // 0x14073e451: add rax, rcx
    rax = v10076;

    // 0x14073e45c: mov rbx, r12
    rbx = v9279;

    // 0x14073e469: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3340;

    // 0x14073e482: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v2818;

    // 0x14073e489: add r14, rdi
    r14 = v10119;

    // 0x14073e48c: mov r12, r13
    r12 = v9622;

    // 0x14073e48f: mov rsi, r13
    rsi = v9622;

    // 0x14073e4a0: mov r10, qword ptr [rbp - 0x160]
    r10 = v5522;

    // 0x14073e4ab: mov r13, rdi
    r13 = v10119;

    // 0x14073e4ae: sub r13, rsi
    r13 = v10149;

    // 0x14073e4b1: add r13, r9
    r13 = v10151;

    // 0x14073e4d0: add rax, rcx
    rax = v10184;

    // 0x14073e4d3: mov r9, qword ptr [rbp - 0x88]
    r9 = v6927;

    // 0x14073e4e6: add rsi, r9
    rsi = v10211;

    // 0x14073e4e9: sub r10, rsi
    r10 = v10143;

    // 0x14073e4ec: add r10, rdi
    r10 = v10119;

    // 0x14073e4ef: mov rcx, r10
    rcx = v10231;

    // 0x14073e4f7: add r9, rcx
    r9 = v10241;

    // 0x14073e4fa: sub r13, r9
    r13 = v10159;

    // 0x14073e4fd: mov r11, qword ptr [rbp - 0x80]
    r11 = v7489;

    // 0x14073e505: add r8, rsi
    r8 = v10113;

    // 0x14073e50c: add r8, r9
    r8 = v10267;

    // 0x14073e50f: sub r10, r9
    r10 = v10231;

    // 0x14073e512: add r9, rsi
    r9 = v10215;

    // 0x14073e515: mov rax, qword ptr [rbp - 0x1d8]
    rax = v5765;

    // 0x14073e51c: sub rax, rsi
    rax = v10301;

    // 0x14073e51f: add rax, rdi
    rax = v10119;

    // 0x14073e522: sub rax, rcx
    rax = v10311;

    // 0x14073e525: sub rax, r13
    rax = v10319;

    // 0x14073e528: mov r13, qword ptr [rbp - 0x28]
    r13 = v7424;

    // 0x14073e530: add r8, r10
    r8 = v10277;

    // 0x14073e533: add r9, r10
    r9 = v10337;

    // 0x14073e536: sub rax, r10
    rax = v10327;

    // 0x14073e539: mov rcx, r14
    rcx = v10125;

    // 0x14073e53c: sub rcx, r9
    rcx = v10365;

    // 0x14073e53f: mov rsi, rcx
    rsi = v10367;

    // 0x14073e542: mov r14, qword ptr [rbp - 0x70]
    r14 = v7822;

    // 0x14073e54d: sub r9, rsi
    r9 = v10383;

    // 0x14073e550: mov r15, qword ptr [rbp - 0x98]
    r15 = v8109;

    // 0x14073e55b: sub rax, rsi
    rax = v10357;

    // 0x14073e55e: add rsi, r9
    rsi = v10401;

    // 0x14073e561: sub rax, r9
    rax = v10405;

    // 0x14073e564: add r8, rsi
    r8 = v10341;

    // 0x14073e567: sub rcx, rsi
    rcx = v10367;

    // 0x14073e56a: mov r12, qword ptr [rbp - 0x40]
    r12 = v8394;

    // 0x14073e572: add r8, rax
    r8 = v10429;

    // 0x14073e575: sub rcx, rax
    rcx = v10437;

    // 0x14073e578: mov r10, qword ptr [rbp - 0x10]
    r10 = v8903;

    // 0x14073e580: add rcx, r8
    rcx = v10451;

    // 0x14073e58a: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3011;

    // 0x14073e591: mov r8, qword ptr [rbp - 0x48]
    r8 = v2820;

    // 0x14073e595: sub rax, r8
    rax = t225;

    // 0x14073e598: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9329;

    // 0x14073e59f: sub rax, rdx
    rax = t226;

    // 0x14073e5a2: mov rcx, rax
    rcx = v10506;

    // 0x14073e5af: add rax, rcx
    rax = t227;

    // 0x14073e5b2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6949;

    // 0x14073e5b6: or rcx, r12
    rcx = v10526;

    // 0x14073e5c0: mov rsi, qword ptr [rbp - 0x180]
    rsi = v6194;

    // 0x14073e5c7: or rsi, r10
    rsi = v10542;

    // 0x14073e5ca: or rsi, qword ptr [rbp - 0x178]
    rsi = t228;

    // 0x14073e5d1: or rsi, qword ptr [rbp - 0x170]
    rsi = t229;

    // 0x14073e5d8: or rsi, rcx
    rsi = t230;

    // 0x14073e5db: imul rsi, rax
    rsi = t231;

    // 0x14073e5df: add rdx, r8
    rdx = t232;

    // 0x14073e5ec: add rax, rdx
    rax = t233;

    // 0x14073e5ef: add rax, rsi
    rax = t234;

    // 0x14073e5f9: mov rax, r11
    rax = v10261;

    // 0x14073e5fc: or rax, r13
    rax = v10335;

    // 0x14073e5ff: or rax, rcx
    rax = v10535;

    // 0x14073e60c: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3024;

    // 0x14073e613: imul rcx, rdi
    rcx = t235;

    // 0x14073e617: mov r8, qword ptr [rbp - 0x188]
    r8 = v3155;

    // 0x14073e61e: add rdi, r8
    rdi = t236;

    // 0x14073e621: imul rax, rdi
    rax = v10639;

    // 0x14073e625: add rcx, r8
    rcx = t237;

    // 0x14073e628: sub rcx, rax
    rcx = t238;

    // 0x14073e62b: add rax, qword ptr [rbp - 0x110]
    rax = t239;

    // 0x14073e636: add rax, rcx
    rax = v10667;

    // 0x14073e64d: mov r8, qword ptr [rbp - 0x198]
    r8 = v3037;

    // 0x14073e654: imul rax, r8
    rax = t240;

    // 0x14073e658: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9946;

    // 0x14073e669: imul rdx, rcx
    rdx = t241;

    // 0x14073e66d: add rdx, rax
    rdx = t242;

    // 0x14073e670: imul r8, rcx
    r8 = t243;

    // 0x14073e674: mov rax, qword ptr [rbp - 0x18]
    rax = v10169;

    // 0x14073e678: sub rax, qword ptr [rbp - 0x60]
    rax = v10733;

    // 0x14073e686: add rcx, rax
    rcx = v10743;

    // 0x14073e689: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7383;

    // 0x14073e695: sub rax, rcx
    rax = v10735;

    // 0x14073e6a6: add rdi, rax
    rdi = v10789;

    // 0x14073e6b1: mov rcx, r11
    rcx = v10261;

    // 0x14073e6b4: mov rax, rsi
    rax = v10753;

    // 0x14073e6b7: mov r9, qword ptr [rbp - 0x120]
    r9 = v10009;

    // 0x14073e6c2: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9984;

    // 0x14073e6c6: sub rsi, rax
    rsi = v10824;

    // 0x14073e6c9: add r8, rsi
    r8 = t244;

    // 0x14073e6d0: sub r9, rax
    r9 = v10818;

    // 0x14073e6d3: sub r9, rcx
    r9 = v10846;

    // 0x14073e6d6: mov r11, qword ptr [rbp - 0x108]
    r11 = v9954;

    // 0x14073e6dd: add r11, qword ptr [rbp - 0x1f0]
    r11 = v10862;

    // 0x14073e6e8: add r11, rsi
    r11 = t245;

    // 0x14073e6eb: sub rsi, rcx
    rsi = v10826;

    // 0x14073e6ee: sub rsi, r9
    rsi = v10884;

    // 0x14073e6f1: sub r11, rcx
    r11 = v10876;

    // 0x14073e6f4: add rcx, r9
    rcx = v10872;

    // 0x14073e6f7: sub r11, r9
    r11 = v10900;

    // 0x14073e6fa: add rax, rdx
    rax = v10721;

    // 0x14073e6fd: mov rdi, r8
    rdi = v10834;

    // 0x14073e700: sub rdi, rcx
    rdi = v10932;

    // 0x14073e703: add rax, rcx
    rax = v10924;

    // 0x14073e70a: sub rdi, rsi
    rdi = v10934;

    // 0x14073e70d: sub r11, rsi
    r11 = v10916;

    // 0x14073e710: add rax, rsi
    rax = v10942;

    // 0x14073e713: mov rcx, rdi
    rcx = v10954;

    // 0x14073e71a: sub r11, rcx
    r11 = v10962;

    // 0x14073e71d: sub rdi, rcx
    rdi = v10954;

    // 0x14073e720: add rax, rcx
    rax = v10970;

    // 0x14073e727: sub rdi, r11
    rdi = v10992;

    // 0x14073e72a: add rax, r11
    rax = v11000;

    // 0x14073e731: add rax, rdi
    rax = v11020;

    // 0x14073e747: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5393;

    // 0x14073e750: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3992;

    // 0x14073e77d: mov r10, qword ptr [rbp - 0x138]
    r10 = v2792;

    // 0x14073e784: mov rax, qword ptr [rbp - 0xe8]
    rax = v7235;

    // 0x14073e79b: mov r14, rax
    r14 = v11110;

    // 0x14073e7b9: add r15, rcx
    r15 = v11151;

    // 0x14073e7c3: mov ebx, dword ptr [rbp - 0x9c]
    rbx = t246;

    // 0x14073e7cb: mov r11d, ebx
    r11 = t246;

    // 0x14073e7ce: and r11b, byte ptr [rbp - 0x144]
    r11 = t247;

    // 0x14073e7da: mov eax, dword ptr [rbp - 0x148]
    rax = t248;

    // 0x14073e7e0: and al, dil
    rax = t249;

    // 0x14073e7e3: and r11b, al
    r11 = t250;

    // 0x14073e7f3: add r13, qword ptr [rbp - 0xf0]
    r13 = t251;

    // 0x14073e7fa: lea eax, [r8 + r13]
    rax = t252;

    // 0x14073e7fe: sub al, bl
    rax = t253;

    // 0x14073e800: mul r11b
    rax = t254;

    // 0x14073e820: mov r11b, byte ptr [rbp - 0x68]
    r11 = t255;

    // 0x14073e824: or r11b, byte ptr [rbp - 1]
    r11 = t255;

    // 0x14073e828: or r11b, byte ptr [rbp - 2]
    r11 = t255;

    // 0x14073e82c: and r11b, al
    r11 = t255;

    // 0x14073e82f: mov edi, r11d
    rdi = t256;

    // 0x14073e843: add rax, qword ptr [rbp - 0xd0]
    rax = t257;

    // 0x14073e84d: add r8d, eax
    r8 = t258;

    // 0x14073e850: sub r8b, bl
    r8 = t259;

    // 0x14073e85c: shr r13, 8
    r13 = t260;

    // 0x14073e860: add r13, r15
    r13 = t261;

    // 0x14073e863: sub r13, r9
    r13 = v11365;

    // 0x14073e86a: mov edx, dword ptr [rbp - 0xc8]
    rdx = t262;

    // 0x14073e87b: and dl, byte ptr [rbp - 0xc0]
    rdx = t263;

    // 0x14073e881: and dl, byte ptr [rbp - 0x30]
    rdx = t264;

    // 0x14073e888: mov r12, qword ptr [rbp - 0xd8]
    r12 = v8557;

    // 0x14073e892: shr rax, 8
    rax = t265;

    // 0x14073e896: add rax, r15
    rax = t266;

    // 0x14073e8a0: mov r14, qword ptr [rbp - 0x90]
    r14 = v3992;

    // 0x14073e8b1: mov rdx, r14
    rdx = v11448;

    // 0x14073e8b4: mov rdi, r14
    rdi = v11448;

    // 0x14073e8c5: sub rcx, r9
    rcx = v11098;

    // 0x14073e8c8: sub rcx, r13
    rcx = v11476;

    // 0x14073e8cb: add r14, rcx
    r14 = v11470;

    // 0x14073e8d2: sub rcx, r14
    rcx = v11484;

    // 0x14073e8d9: sub rax, r9
    rax = v11436;

    // 0x14073e8dc: sub rax, r13
    rax = v11516;

    // 0x14073e8df: sub rax, r14
    rax = v11524;

    // 0x14073e8e2: sub rax, rcx
    rax = v11532;

    // 0x14073e8e9: add r9, rdx
    r9 = v11472;

    // 0x14073e8ec: add r9, r13
    r9 = v11381;

    // 0x14073e8ef: add r9, r14
    r9 = v11500;

    // 0x14073e8f2: add r9, rcx
    r9 = v11512;

    // 0x14073e8ff: add rcx, r9
    rcx = v11584;

    // 0x14073e902: add rcx, rax
    rcx = v11586;

    // 0x14073e921: mov r12, rdi
    r12 = v11468;

    // 0x14073e92e: sub r8b, dl
    r8 = t259;

    // 0x14073e931: sub r8b, r9b
    r8 = t259;

    // 0x14073e934: sub r8b, al
    r8 = t259;

    // 0x14073e937: mov eax, r8d
    rax = t267;

    // 0x14073e93a: mul byte ptr [rbp - 0x38]
    rax = t268;

    // 0x14073e94a: mov r9, qword ptr [rbp - 0x168]
    r9 = v2673;

    // 0x14073e958: mov rax, rcx
    rax = v11594;

    // 0x14073e983: mov r15, qword ptr [rbp - 0x138]
    r15 = v2792;

    // 0x14073e9c5: mov rsi, rdx
    rsi = v11839;

    // 0x14073e9cf: add rsi, rcx
    rsi = v11830;

    // 0x14073e9e6: mov rcx, r8
    rcx = v11879;

    // 0x14073e9f7: sub rdi, rcx
    rdi = v11908;

    // 0x14073e9fe: mov r11, qword ptr [rbp - 0x128]
    r11 = v4468;

    // 0x14073ea05: or r10, r11
    r10 = v11928;

    // 0x14073ea32: imul r11, r10
    r11 = v11978;

    // 0x14073ea43: mov r11, r10
    r11 = v11986;

    // 0x14073ea6e: add rsi, rcx
    rsi = v11861;

    // 0x14073ea71: add rdi, rsi
    rdi = v12048;

    // 0x14073ea7b: mov rax, rdi
    rax = v12056;

    // 0x14073eaaf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10770;

    // 0x14073eab3: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10799;

    // 0x14073eab7: sub rdi, rbx
    rdi = v12136;

    // 0x14073eac4: add rdx, rdi
    rdx = v12148;

    // 0x14073eada: sub rdi, rdx
    rdi = v12140;

    // 0x14073eadd: add rsi, rdi
    rsi = v12162;

    // 0x14073eae5: sub rdi, rsi
    rdi = v12168;

    // 0x14073eae8: mov r10, rsi
    r10 = v12184;

    // 0x14073eaeb: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8109;

    // 0x14073eaf6: sub rdi, rsi
    rdi = v12188;

    // 0x14073eaf9: mov r8, rsi
    r8 = v12200;

    // 0x14073eb06: add rsi, rdi
    rsi = v12214;

    // 0x14073eb0e: sub rdi, rsi
    rdi = v12204;

    // 0x14073eb11: mov r11, rdi
    r11 = v12228;

    // 0x14073eb1e: add rdi, r11
    rdi = v12238;

    // 0x14073eb26: add r12, qword ptr [rbp - 0x1a0]
    r12 = v2985;

    // 0x14073eb2d: add r12, qword ptr [rbp - 0x60]
    r12 = v12252;

    // 0x14073eb31: add r12, qword ptr [rbp - 0x48]
    r12 = v12260;

    // 0x14073eb35: add r12, rbx
    r12 = v12268;

    // 0x14073eb38: add r12, rdx
    r12 = v12276;

    // 0x14073eb3b: add r12, r10
    r12 = v12284;

    // 0x14073eb3e: add r12, r8
    r12 = v12292;

    // 0x14073eb41: add r12, rsi
    r12 = v12300;

    // 0x14073eb44: add r12, rdi
    r12 = v12308;

    // 0x14073eb5f: mov r12, r9
    r12 = v11727;

    // 0x14073eb69: pop rbp
    rbp = v2057;

    // 0x141a87621: mov rbp, rsp
    rbp = v12361;

    // 0x141a8762b: mov r10, qword ptr [r12 + 0xf0]
    r10 = v10473;

    // 0x141a87633: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141a87675: mov rdi, rdx
    rdi = v12431;

    // 0x141a87683: sub rax, rsi
    rax = t269;

    // 0x141a87686: mov rcx, rax
    rcx = v12448;

    // 0x141a87689: sub rcx, r9
    rcx = t270;

    // 0x141a87696: add rdx, rcx
    rdx = t271;

    // 0x141a8769d: add r9, rsi
    r9 = t272;

    // 0x141a876a4: add r9, rdx
    r9 = v12480;

    // 0x141a876d9: sub rax, rdi
    rax = t273;

    // 0x141a876e6: add rcx, rax
    rcx = t274;

    // 0x141a876e9: imul rcx, rdx
    rcx = v12589;

    // 0x141a876ed: add rdi, rsi
    rdi = t275;

    // 0x141a876f0: add rdi, rcx
    rdi = t276;

    // 0x141a87701: mov r9, r10
    r9 = v12383;

    // 0x141a8770b: mov rax, r9
    rax = v12639;

    // 0x141a8771b: mov rsi, r9
    rsi = v12639;

    // 0x141a87725: shr rsi, cl
    rsi = v12673;

    // 0x141a87739: mov r9, r10
    r9 = v12383;

    // 0x141a8773c: mov r11, r10
    r11 = v12383;

    // 0x141a87746: mov rax, r9
    rax = v12713;

    // 0x141a8774d: mov r10, r9
    r10 = v12713;

    // 0x141a87764: mov rdi, r8
    rdi = v12387;

    // 0x141a87792: mov r9, r11
    r9 = v12704;

    // 0x141a877a3: mov rax, r9
    rax = v12836;

    // 0x141a877aa: mov r10, r9
    r10 = v12836;

    // 0x141a877ba: xor r10, r9
    r10 = v12836;

    // 0x141a877e7: mov r9, r11
    r9 = v12704;

    // 0x141a877f1: mov rax, r9
    rax = v12937;

    // 0x141a877f8: mov r10, r9
    r10 = v12937;

    // 0x141a87805: xor r10, r9
    r10 = v12937;

    // 0x141a87829: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141a87838: mov r9, rax
    r9 = v13022;

    // 0x141a8783b: mov rsi, rax
    rsi = v13022;

    // 0x141a8783e: xor r9, r8
    r9 = t277;

    // 0x141a87841: imul r9, r8
    r9 = t278;

    // 0x141a87845: mov rax, r9
    rax = v13037;

    // 0x141a87848: shr rax, 0x3c
    rax = t279;

    // 0x141a87854: mov rdx, r9
    rdx = v13037;

    // 0x141a87859: shr rdx, cl
    rdx = t280;

    // 0x141a8785c: mov ecx, eax
    rcx = t281;

    // 0x141a8785e: shr rdx, cl
    rdx = t282;

    // 0x141a8786b: mov r11, rsi
    r11 = v13028;

    // 0x141a8786e: xor r11, r10
    r11 = t283;

    // 0x141a87871: imul r11, r10
    r11 = t284;

    // 0x141a87875: mov rax, r11
    rax = v13097;

    // 0x141a87878: shr rax, 0x3c
    rax = t285;

    // 0x141a8787c: mov rbx, r11
    rbx = v13097;

    // 0x141a87881: shr rbx, cl
    rbx = t286;

    // 0x141a87884: mov ecx, eax
    rcx = t287;

    // 0x141a87886: shr rbx, cl
    rbx = t288;

    // 0x141a87889: xor rdx, r9
    rdx = t289;

    // 0x141a8788c: imul rdx, r8
    rdx = t290;

    // 0x141a87890: xor rbx, r11
    rbx = t291;

    // 0x141a87893: imul rbx, r10
    rbx = t292;

    // 0x141a87897: xor rbx, rdx
    rbx = t293;

    // 0x141a8789a: mov r8, rdx
    r8 = v13138;

    // 0x141a878ad: sete r15b
    r15 = t294;

    // 0x141a878c6: mov r9, rsi
    r9 = v13028;

    // 0x141a878c9: xor r9, rdx
    r9 = t295;

    // 0x141a878cc: imul r9, rdx
    r9 = t296;

    // 0x141a878d0: mov rax, r9
    rax = v13210;

    // 0x141a878d3: shr rax, 0x3c
    rax = t297;

    // 0x141a878d7: mov r10, r9
    r10 = v13210;

    // 0x141a878dc: shr r10, cl
    r10 = t298;

    // 0x141a878df: mov ecx, eax
    rcx = t299;

    // 0x141a878e1: shr r10, cl
    r10 = t300;

    // 0x141a878e4: xor r10, r9
    r10 = t301;

    // 0x141a878e7: imul r10, rdx
    r10 = t302;

    // 0x141a878f2: xor r10, r8
    r10 = t303;

    // 0x141a87905: sete r13b
    r13 = t304;

    // 0x141a8791a: mov r9, rsi
    r9 = v13028;

    // 0x141a8791d: xor r9, rdx
    r9 = t305;

    // 0x141a87920: imul r9, rdx
    r9 = t306;

    // 0x141a87924: mov rax, r9
    rax = v13310;

    // 0x141a87927: shr rax, 0x3c
    rax = t307;

    // 0x141a8792b: mov r10, r9
    r10 = v13310;

    // 0x141a87930: shr r10, cl
    r10 = t308;

    // 0x141a87933: mov ecx, eax
    rcx = t309;

    // 0x141a87935: shr r10, cl
    r10 = t310;

    // 0x141a87938: xor r10, r9
    r10 = t311;

    // 0x141a8793b: imul r10, rdx
    r10 = t312;

    // 0x141a8793f: xor r10, r8
    r10 = t313;

    // 0x141a87952: sete r14b
    r14 = t314;

    // 0x141a8796f: mov r9, rsi
    r9 = v13388;

    // 0x141a87979: mov rax, r9
    rax = v13401;

    // 0x141a87980: mov r8, r9
    r8 = v13401;

    // 0x141a87997: mov r11, rsi
    r11 = v13388;

    // 0x141a879a1: mov rax, r11
    rax = v13445;

    // 0x141a879a8: mov rbx, r11
    rbx = v13445;

    // 0x141a879f1: mov r9, rsi
    r9 = v13388;

    // 0x141a879fb: mov rax, r9
    rax = v13557;

    // 0x141a87a02: mov r10, r9
    r10 = v13557;

    // 0x141a87a50: mov rax, rsi
    rax = v13660;

    // 0x141a87a57: mov r10, rsi
    r10 = v13660;

    // 0x141a87a88: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12544;

    // 0x141a87a8f: mov ecx, r14d
    rcx = t315;

    // 0x141a87a92: and ecx, r13d
    rcx = t316;

    // 0x141a87a98: mov r14, qword ptr [rbp - 0x40]
    r14 = v12387;

    // 0x141a87acb: or rax, rdx
    rax = v13861;

    // 0x141a87ad8: imul rcx, rax
    rcx = v13870;

    // 0x141a87ae6: mul rdx
    rax = v13876;

    // 0x141a87ae9: add rdx, rcx
    rdx = v13872;

    // 0x141a87af9: mov rsi, rax
    rsi = v13893;

    // 0x141a87b17: mov rax, qword ptr [r12]
    rax = v9281;

    // 0x141a87b22: mov rax, qword ptr [r12 + 8]
    rax = v9271;

    // 0x141a87b2e: mov rax, qword ptr [r12 + 0x30]
    rax = v9591;

    // 0x141a87b43: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141a87b4b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141a87b53: mov rax, qword ptr [r12 + 0xe8]
    rax = v10088;

    // 0x141a87b62: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141a87b71: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141a87b80: mov r15, qword ptr [r12 + 0x158]
    r15 = v10679;

    // 0x141a87b88: mov rax, qword ptr [r12 + 0x170]
    rax = v11032;

    // 0x141a87bc7: mov r8, qword ptr [rbp - 0x10]
    r8 = v12499;

    // 0x141a87be1: mov r8, qword ptr [rbp - 0x30]
    r8 = v12609;

    // 0x141a87be5: mov r8, qword ptr [rax + r8]
    r8 = v6440;

    // 0x141a87c05: mov rdx, r8
    rdx = v14094;

    // 0x141a87c08: and rdx, r11
    rdx = t317;

    // 0x141a87c15: imul rax, rdi
    rax = t318;

    // 0x141a87c19: lea rsi, [r8 + rax]
    rsi = t319;

    // 0x141a87c1d: and rsi, r11
    rsi = t320;

    // 0x141a87c20: shr r8, 0x27
    r8 = t321;

    // 0x141a87c24: shr rax, 0x27
    rax = t322;

    // 0x141a87c2b: adc eax, r8d
    rax = t323;

    // 0x141a87c2e: shl rax, 0x27
    rax = t324;

    // 0x141a87c32: or rax, rsi
    rax = t325;

    // 0x141a87c49: mov rdx, r13
    rdx = v14202;

    // 0x141a87c5f: mov rdi, r13
    rdi = v14202;

    // 0x141a87c62: sub rdi, rax
    rdi = t326;

    // 0x141a87c65: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12566;

    // 0x141a87c69: imul rdi, rdx
    rdi = v14234;

    // 0x141a87c71: imul r8, rdx
    r8 = v14224;

    // 0x141a87c96: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12385;

    // 0x141a87c9a: sub rdi, r11
    rdi = t327;

    // 0x141a87c9d: add rdi, rdx
    rdi = t328;

    // 0x141a87caa: add rdx, rdi
    rdx = t329;

    // 0x141a87cba: mov r8, r9
    r8 = v13989;

    // 0x141a87cd6: sub r8, rdx
    r8 = v14359;

    // 0x141a87ce6: mov r8, r11
    r8 = v14299;

    // 0x141a87cec: mov r11, r13
    r11 = v14409;

    // 0x141a87cef: sub r11, rdx
    r11 = v14417;

    // 0x141a87cf2: add rdx, r8
    rdx = v14407;

    // 0x141a87cf5: mov rbx, r8
    rbx = v14407;

    // 0x141a87cf8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12431;

    // 0x141a87d00: add rdx, rdi
    rdx = v14427;

    // 0x141a87d0a: sub r11, rdi
    r11 = v14419;

    // 0x141a87d41: sub rdx, rdi
    rdx = v14514;

    // 0x141a87d51: add rbx, rdi
    rbx = v14435;

    // 0x141a87d54: sub r13, rdi
    r13 = v14409;

    // 0x141a87d5b: add rbx, rcx
    rbx = v14544;

    // 0x141a87d65: sub r13, rcx
    r13 = v14552;

    // 0x141a87d76: mov rbx, r14
    rbx = v13766;

    // 0x141a87da9: mov r13, rdx
    r13 = v14650;

    // 0x141a87db6: mov r14, r15
    r14 = v14030;

    // 0x141a87db9: xor r14, r10
    r14 = t330;

    // 0x141a87dbc: imul r14, r10
    r14 = t331;

    // 0x141a87dc0: mov rdi, r14
    rdi = v14671;

    // 0x141a87dc3: shr rdi, 0x3c
    rdi = t332;

    // 0x141a87dcf: mov r9, r14
    r9 = v14671;

    // 0x141a87dd4: shr r9, cl
    r9 = t333;

    // 0x141a87dd7: mov ecx, edi
    rcx = t334;

    // 0x141a87dd9: shr r9, cl
    r9 = t335;

    // 0x141a87de0: add r13, r8
    r13 = v14658;

    // 0x141a87dea: xor r9, r14
    r9 = t336;

    // 0x141a87ded: imul r9, r10
    r9 = t337;

    // 0x141a87dfb: mov r14, r15
    r14 = v14030;

    // 0x141a87dfe: xor r14, rbx
    r14 = t338;

    // 0x141a87e01: imul r14, rbx
    r14 = t339;

    // 0x141a87e05: mov rdi, r14
    rdi = v14767;

    // 0x141a87e08: shr rdi, 0x3c
    rdi = t340;

    // 0x141a87e0c: mov r8, r14
    r8 = v14767;

    // 0x141a87e11: shr r8, cl
    r8 = t341;

    // 0x141a87e14: mov ecx, edi
    rcx = t342;

    // 0x141a87e16: shr r8, cl
    r8 = t343;

    // 0x141a87e19: xor r8, r14
    r8 = t344;

    // 0x141a87e1c: imul r8, rbx
    r8 = t345;

    // 0x141a87e20: xor r9, r8
    r9 = t346;

    // 0x141a87e2d: xor r14, r9
    r14 = t347;

    // 0x141a87e3a: mov rdi, r15
    rdi = v14030;

    // 0x141a87e3d: xor rdi, r9
    rdi = t348;

    // 0x141a87e40: imul rdi, r9
    rdi = t349;

    // 0x141a87e44: mov r13, rdi
    r13 = v14839;

    // 0x141a87e47: shr r13, 0x3c
    r13 = t350;

    // 0x141a87e4b: mov rbx, rdi
    rbx = v14839;

    // 0x141a87e50: shr rbx, cl
    rbx = t351;

    // 0x141a87e53: mov ecx, r13d
    rcx = t352;

    // 0x141a87e56: shr rbx, cl
    rbx = t353;

    // 0x141a87e59: xor rbx, rdi
    rbx = t354;

    // 0x141a87e5c: imul rbx, r9
    rbx = t355;

    // 0x141a87e60: xor rbx, r8
    rbx = t356;

    // 0x141a87e6d: xor rdi, rbx
    rdi = t357;

    // 0x141a87e70: mov r13, qword ptr [rbp - 0x38]
    r13 = v12544;

    // 0x141a87e78: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14583;

    // 0x141a87e86: or rdi, r14
    rdi = t358;

    // 0x141a87e90: sete bl
    rbx = t359;

    // 0x141a87e9d: xor r15, r9
    r15 = t360;

    // 0x141a87ea0: imul r15, r9
    r15 = t361;

    // 0x141a87ea4: mov rdi, r15
    rdi = v14959;

    // 0x141a87ea7: shr rdi, 0x3c
    rdi = t362;

    // 0x141a87eab: mov r14, r15
    r14 = v14959;

    // 0x141a87eb0: shr r14, cl
    r14 = t363;

    // 0x141a87eb3: mov ecx, edi
    rcx = t364;

    // 0x141a87eb5: shr r14, cl
    r14 = t365;

    // 0x141a87eb8: xor r14, r15
    r14 = t366;

    // 0x141a87ebb: imul r14, r9
    r14 = t367;

    // 0x141a87ebf: xor r14, r8
    r14 = t368;

    // 0x141a87ecc: xor rcx, r14
    rcx = t369;

    // 0x141a87edb: sete cl
    rcx = t370;

    // 0x141a87ede: and ecx, ebx
    rcx = t371;

    // 0x141a87ee0: or rcx, qword ptr [rbp - 0x10]
    rcx = v15036;

    // 0x141a87ef5: mov r10, rcx
    r10 = v15043;

    // 0x141a87ef8: mov rsi, rcx
    rsi = v15043;

    // 0x141a87eff: imul r10, rdx
    r10 = t372;

    // 0x141a87f03: mov r15, qword ptr [rbp - 0x40]
    r15 = v12387;

    // 0x141a87f0a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12431;

    // 0x141a87f10: mov rdi, rcx
    rdi = v15088;

    // 0x141a87f2a: imul r9, rsi
    r9 = t373;

    // 0x141a87f38: add r12, r9
    r12 = t374;

    // 0x141a87f3f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12904;

    // 0x141a87f47: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14244;

    // 0x141a87f4b: mov rax, qword ptr [rcx + rax]
    rax = v6440;

    // 0x141a87f5d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v14271;

    // 0x141a87f64: mov rsi, qword ptr [rax + rcx]
    rsi = v6440;

    // 0x141a87f68: mov rax, qword ptr [rbp - 0xb8]
    rax = v14443;

    // 0x141a87f6f: mov rax, qword ptr [r11 + rax]
    rax = v6314;

    // 0x141a87f7a: mov rax, rdx
    rax = v15086;

    // 0x141a87f82: mov r11, qword ptr [rbp - 0x48]
    r11 = v13005;

    // 0x141a87f97: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v12704;

    // 0x141a87fa5: mov rdx, rdi
    rdx = v15227;

    // 0x141a87fac: mov r8, rdi
    r8 = v15227;

    // 0x141a87fba: xor r8, rdi
    r8 = v15227;

    // 0x141a87fd2: sub r9, r12
    r9 = v15120;

    // 0x141a87fd5: add rdi, r9
    rdi = t375;

    // 0x141a87fdc: mov rcx, r9
    rcx = v15288;

    // 0x141a87fdf: sub rcx, rdi
    rcx = v15308;

    // 0x141a87fec: add r11, rcx
    r11 = t376;

    // 0x141a87fef: mov eax, dword ptr [rbp - 0x84]
    rax = t377;

    // 0x141a87ff5: and al, byte ptr [rbp - 0x88]
    rax = t378;

    // 0x141a87ffb: and al, r13b
    rax = t379;

    // 0x141a88015: mov r8, qword ptr [rbp - 0x50]
    r8 = v13028;

    // 0x141a88019: xor r8, rax
    r8 = t380;

    // 0x141a8801c: imul r8, rax
    r8 = t381;

    // 0x141a88020: mov rdx, r8
    rdx = v15376;

    // 0x141a88023: shr rdx, 0x3c
    rdx = t382;

    // 0x141a88027: mov rbx, r8
    rbx = v15376;

    // 0x141a8802a: mov r14b, byte ptr [rbp - 6]
    r14 = t383;

    // 0x141a8802e: mov ecx, r14d
    rcx = t384;

    // 0x141a88031: shr rbx, cl
    rbx = t385;

    // 0x141a88034: mov ecx, edx
    rcx = t386;

    // 0x141a88036: shr rbx, cl
    rbx = t387;

    // 0x141a88039: xor rbx, r8
    rbx = t388;

    // 0x141a8803c: imul rbx, rax
    rbx = t389;

    // 0x141a88040: xor rbx, qword ptr [rbp - 0x108]
    rbx = t390;

    // 0x141a8805c: lea rcx, [r9 + rbx]
    rcx = t391;

    // 0x141a88060: sub rcx, rdi
    rcx = v15468;

    // 0x141a88063: sub rcx, r11
    rcx = v15470;

    // 0x141a88070: add r8, rcx
    r8 = t392;

    // 0x141a8808c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v13388;

    // 0x141a8809a: mov r13, rdx
    r13 = v15523;

    // 0x141a880a1: mov r15, rdx
    r15 = v15523;

    // 0x141a880a4: mov ecx, r14d
    rcx = t393;

    // 0x141a880c7: mov r14, qword ptr [rbp - 0x28]
    r14 = v15347;

    // 0x141a880cf: add r9, r15
    r9 = t394;

    // 0x141a880d2: sub r9, rdi
    r9 = v15590;

    // 0x141a880d5: sub r9, r11
    r9 = v15598;

    // 0x141a880d8: sub r9, r8
    r9 = v15606;

    // 0x141a880e5: add rcx, r9
    rcx = t395;

    // 0x141a880e8: add r10, qword ptr [rbp - 0xa0]
    r10 = t396;

    // 0x141a880ef: add r10, r12
    r10 = v15632;

    // 0x141a880f2: add r10, rdi
    r10 = v15640;

    // 0x141a880f5: add r10, r11
    r10 = v15648;

    // 0x141a880f8: add r10, r8
    r10 = v15656;

    // 0x141a88105: add rdx, r10
    rdx = t397;

    // 0x141a8810c: mov r12, rax
    r12 = v15559;

    // 0x141a8810f: add rdx, rcx
    rdx = v15674;

    // 0x141a88120: mov r8, qword ptr [rbp - 0x40]
    r8 = v12387;

    // 0x141a88127: mov rax, qword ptr [rbp - 0x80]
    rax = v12385;

    // 0x141a8812b: mov rdx, rax
    rdx = v15718;

    // 0x141a8812e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v13948;

    // 0x141a88135: sub rdx, r9
    rdx = t398;

    // 0x141a88138: add rdx, rcx
    rdx = t399;

    // 0x141a88145: add rdi, rdx
    rdi = t400;

    // 0x141a88148: mov rbx, qword ptr [rbp - 0x30]
    rbx = v15043;

    // 0x141a8814c: imul rdi, rbx
    rdi = t401;

    // 0x141a88150: mov r10, qword ptr [rbp - 0x48]
    r10 = v15198;

    // 0x141a88154: or r10, qword ptr [rbp - 0x10]
    r10 = v15088;

    // 0x141a88161: mov rdx, rsi
    rdx = v15166;

    // 0x141a88164: shr rdx, cl
    rdx = t402;

    // 0x141a88167: mov rcx, r9
    rcx = v15722;

    // 0x141a8816a: sub rdx, r9
    rdx = t403;

    // 0x141a8816d: sub rdx, rdi
    rdx = t404;

    // 0x141a88174: add rdx, rdi
    rdx = v15752;

    // 0x141a88177: add rcx, rdx
    rcx = t405;

    // 0x141a8817a: mov r9, r14
    r9 = v15584;

    // 0x141a8817d: or r9, qword ptr [rbp - 0x18]
    r9 = v15451;

    // 0x141a88181: mov r11, r9
    r11 = v15831;

    // 0x141a88184: or r11, r12
    r11 = v15686;

    // 0x141a8818b: neg rdx
    rdx = t406;

    // 0x141a88192: add rdx, rcx
    rdx = v15821;

    // 0x141a881a2: mov r8, rax
    r8 = v15718;

    // 0x141a881a5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v13961;

    // 0x141a881ac: sub r8, rcx
    r8 = t407;

    // 0x141a881af: add r8, rdi
    r8 = t408;

    // 0x141a881bc: add rdi, r8
    rdi = t409;

    // 0x141a881bf: imul rdi, rbx
    rdi = t410;

    // 0x141a881c3: mov rax, qword ptr [rbp - 0x50]
    rax = v13028;

    // 0x141a881c7: sub rax, rcx
    rax = t411;

    // 0x141a881ca: sub rax, rdi
    rax = t412;

    // 0x141a881d1: add rax, rdi
    rax = v15917;

    // 0x141a881d4: add rcx, rax
    rcx = t413;

    // 0x141a881d7: neg rax
    rax = t414;

    // 0x141a881de: add rax, rcx
    rax = v15951;

    // 0x141a881e5: mov bl, byte ptr [rbp - 5]
    rbx = t415;

    // 0x141a881e8: or bl, byte ptr [rbp - 4]
    rbx = t415;

    // 0x141a881eb: mov al, byte ptr [rbp - 2]
    rax = t416;

    // 0x141a881ee: or al, byte ptr [rbp - 3]
    rax = t416;

    // 0x141a881f1: or al, bl
    rax = t416;

    // 0x141a881f3: and al, byte ptr [rbp - 1]
    rax = t416;

    // 0x141a881f6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v13974;

    // 0x141a881fa: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15149;

    // 0x141a881fe: sub rbx, rcx
    rbx = t417;

    // 0x141a88204: mov r8, rdi
    r8 = v16034;

    // 0x141a88207: or r8, r11
    r8 = v16036;

    // 0x141a8820a: imul rbx, r8
    rbx = v16026;

    // 0x141a8820e: add rbx, rcx
    rbx = t418;

    // 0x141a88215: mov rbx, rsi
    rbx = v15166;

    // 0x141a88218: mov rax, qword ptr [rbp - 0x110]
    rax = v14004;

    // 0x141a8821f: or rbx, rax
    rbx = t419;

    // 0x141a88222: lea r14, [rsi + rax]
    r14 = t420;

    // 0x141a88226: mov r13, r14
    r13 = v16079;

    // 0x141a88229: sub r14, rbx
    r14 = t421;

    // 0x141a8822c: mov rbx, rax
    rbx = v16070;

    // 0x141a88239: and rbx, rcx
    rbx = t422;

    // 0x141a8823c: and r13, rcx
    r13 = t423;

    // 0x141a8823f: shr rsi, 0x27
    rsi = t424;

    // 0x141a88243: shr rax, 0x27
    rax = t425;

    // 0x141a88247: mov rcx, rax
    rcx = v16116;

    // 0x141a8824a: mov eax, esi
    rax = t426;

    // 0x141a8824c: or eax, ecx
    rax = t427;

    // 0x141a88251: adc esi, ecx
    rsi = t428;

    // 0x141a8825d: and r14, rcx
    r14 = t429;

    // 0x141a88263: sbb esi, eax
    rsi = t430;

    // 0x141a88265: mov rax, qword ptr [rbp - 0xe8]
    rax = v14564;

    // 0x141a8826c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14908;

    // 0x141a88270: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v14726;

    // 0x141a8827b: shl rsi, 0x27
    rsi = t431;

    // 0x141a8827f: or rsi, r14
    rsi = t432;

    // 0x141a88282: mov r14, qword ptr [rbp - 0x130]
    r14 = v13991;

    // 0x141a88289: sub r14, rsi
    r14 = t433;

    // 0x141a8828c: imul r14, r8
    r14 = v16212;

    // 0x141a88290: add r14, rsi
    r14 = t434;

    // 0x141a8829d: mov rax, qword ptr [rbp - 0xb0]
    rax = v12704;

    // 0x141a882a4: mov rsi, rax
    rsi = v16234;

    // 0x141a882ab: mov r13, qword ptr [rbp - 0x128]
    r13 = v14094;

    // 0x141a882b2: add r13, rsi
    r13 = t435;

    // 0x141a882ce: sub rbx, r13
    rbx = v16269;

    // 0x141a882df: mov r9, qword ptr [rbp - 0x138]
    r9 = v14058;

    // 0x141a882ed: add r10, r13
    r10 = v16258;

    // 0x141a882f0: sub rax, r13
    rax = v16293;

    // 0x141a882f3: add r10, rbx
    r10 = v16301;

    // 0x141a882f6: sub rax, rbx
    rax = v16309;

    // 0x141a882fd: add rax, r10
    rax = v16317;

    // 0x141a8830a: imul rsi, r8
    rsi = v16345;

    // 0x141a8831b: imul r8, qword ptr [rbp - 0x140]
    r8 = v14017;

    // 0x141a88323: mov r10, qword ptr [rbp - 0x148]
    r10 = v14032;

    // 0x141a8832a: mov r13, qword ptr [rbp - 0x60]
    r13 = v15170;

    // 0x141a8832e: sub r10, r13
    r10 = t436;

    // 0x141a88333: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v15013;

    // 0x141a8833a: or rcx, qword ptr [rbp - 0xe0]
    rcx = t437;

    // 0x141a88341: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v12346;

    // 0x141a88348: mov r12, qword ptr [rbp - 0x38]
    r12 = v15688;

    // 0x141a88353: mov rcx, qword ptr [rbp - 0x50]
    rcx = v15971;

    // 0x141a8835b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v16049;

    // 0x141a88378: mov rax, qword ptr [rbp - 0x120]
    rax = v14077;

    // 0x141a88381: setne sil
    rsi = t438;

    // 0x141a8838c: and esi, eax
    rsi = t439;

    // 0x141a8838e: or rsi, r11
    rsi = v16494;

    // 0x141a88391: imul rsi, r10
    rsi = t440;

    // 0x141a88395: add rsi, r13
    rsi = t441;

    // 0x141a8839f: mov rcx, qword ptr [rbp - 0x168]
    rcx = v13916;

    // 0x141a883a6: mov rdx, qword ptr [rbp - 0x158]
    rdx = v14045;

    // 0x141a883b1: mov rax, qword ptr [rbp - 0x150]
    rax = v13893;

    // 0x141a883bb: add rdx, rcx
    rdx = v16535;

    // 0x141a883be: add rdx, qword ptr [rbp - 0x160]
    rdx = v14107;

    // 0x141a883e1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v12385;

    // 0x141a883e5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v13935;

    // 0x141a883ec: sub rcx, rsi
    rcx = t442;

    // 0x141a883ef: add rcx, rax
    rcx = t443;

    // 0x141a883fc: add rax, rcx
    rax = t444;

    // 0x141a883ff: mov r11, qword ptr [rbp - 0x18]
    r11 = v15451;

    // 0x141a8840a: sub r9, rax
    r9 = v16629;

    // 0x141a8841a: mov r10, qword ptr [rbp - 0x28]
    r10 = v15347;

    // 0x141a88422: sub r15, rax
    r15 = v15577;

    // 0x141a88425: sub r15, rcx
    r15 = v16661;

    // 0x141a88435: add rax, rsi
    rax = v16595;

    // 0x141a88438: add rax, rcx
    rax = v16687;

    // 0x141a88448: mov r14, qword ptr [rbp - 0x68]
    r14 = v15686;

    // 0x141a88450: add rcx, rdx
    rcx = v16705;

    // 0x141a8845a: mov r8, qword ptr [rbp - 0x118]
    r8 = v13989;

    // 0x141a88465: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v13388;

    // 0x141a8848d: add rdx, rcx
    rdx = v16764;

    // 0x141a884a4: add rax, qword ptr [rbp - 0x70]
    rax = t445;

    // 0x141a884cb: mov rax, qword ptr [rbp - 0x30]
    rax = v15043;

    // 0x141a884cf: imul r9, rax
    r9 = t446;

    // 0x141a884d3: imul rdi, rax
    rdi = t447;

    // 0x141a884e1: add rax, rdi
    rax = t448;

    // 0x141a884e9: sub rdi, rax
    rdi = v16844;

    // 0x141a884f6: add rcx, rdi
    rcx = t449;

    // 0x141a884fe: sub rdi, rcx
    rdi = v16862;

    // 0x141a8850b: add rdx, rdi
    rdx = t450;

    // 0x141a88512: sub rdi, rdx
    rdi = v16884;

    // 0x141a8851f: add rsi, rdi
    rsi = t451;

    // 0x141a88526: sub rdi, rsi
    rdi = v16906;

    // 0x141a88529: mov r10, rdi
    r10 = v16928;

    // 0x141a88536: add rdi, r10
    rdi = t452;

    // 0x141a8853d: add r9, r8
    r9 = t453;

    // 0x141a88540: add r9, rax
    r9 = v16952;

    // 0x141a88543: add r9, rcx
    r9 = v16960;

    // 0x141a88546: add r9, rdx
    r9 = v16968;

    // 0x141a88549: mov rax, r9
    rax = v16976;

    // 0x141a8854c: add rax, rsi
    rax = v16984;

    // 0x141a8854f: add rax, rdi
    rax = v16986;

    // 0x141a88552: add rax, r12
    rax = t454;

    // 0x141a88555: mov rcx, rax
    rcx = v17002;

    // 0x141a88562: add rax, rcx
    rax = t455;

    // 0x141a88565: mov r12, rbx
    r12 = v16393;

    // 0x141a8856f: pop rbp
    rbp = v12356;

    // 0x1413ec6be: mov rbp, rsp
    rbp = v17037;

    // 0x1413ec6c1: sub rsp, 0x198
    rsp = 0x7fff001fec98;

    // 0x1413ec6c8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1413ec6d0: mov rdi, qword ptr [r12 + 0x198]
    rdi = v16719;

    // 0x1413ec6fb: mov r8, rcx
    r8 = v17094;

    // 0x1413ec709: mov r9, rdx
    r9 = v17059;

    // 0x1413ec70c: mov rsi, rdx
    rsi = v17059;

    // 0x1413ec70f: sub r9, r10
    r9 = t456;

    // 0x1413ec723: add rcx, r9
    rcx = t457;

    // 0x1413ec730: add rax, rcx
    rax = t458;

    // 0x1413ec740: mov r9, rdi
    r9 = v17061;

    // 0x1413ec74a: sub rcx, rsi
    rcx = t459;

    // 0x1413ec751: mov r15, rsi
    r15 = v17113;

    // 0x1413ec758: sub rcx, rdx
    rcx = t460;

    // 0x1413ec765: add rsi, rcx
    rsi = t461;

    // 0x1413ec76c: mov rcx, qword ptr [r12]
    rcx = v16395;

    // 0x1413ec77b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v16419;

    // 0x1413ec787: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1413ec793: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1413ec7a2: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v16224;

    // 0x1413ec7c0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v16512;

    // 0x1413ec7cf: mov r11, qword ptr [r12 + 8]
    r11 = v15870;

    // 0x1413ec7ed: mov r8, rsi
    r8 = v17345;

    // 0x1413ec7f7: mov rax, r8
    rax = v17358;

    // 0x1413ec801: mov r13, r9
    r13 = v17170;

    // 0x1413ec810: mov r9, r8
    r9 = v17358;

    // 0x1413ec821: mov rbx, r9
    rbx = v17421;

    // 0x1413ec82e: mov r9, rsi
    r9 = v17345;

    // 0x1413ec838: mov rax, r9
    rax = v17441;

    // 0x1413ec83f: mov r10, r9
    r10 = v17441;

    // 0x1413ec858: mov rax, r15
    rax = v17193;

    // 0x1413ec85b: neg rax
    rax = t462;

    // 0x1413ec879: mov rdi, rax
    rdi = v17491;

    // 0x1413ec87c: sub rdi, rcx
    rdi = t463;

    // 0x1413ec890: add rax, rdi
    rax = t464;

    // 0x1413ec89a: add r11, rax
    r11 = t465;

    // 0x1413ec8c6: mov r9, rsi
    r9 = v17345;

    // 0x1413ec8d0: mov rax, r9
    rax = v17634;

    // 0x1413ec8d7: mov r10, r9
    r10 = v17634;

    // 0x1413ec918: mov r9, rsi
    r9 = v17345;

    // 0x1413ec922: mov rax, r9
    rax = v17741;

    // 0x1413ec929: mov r10, r9
    r10 = v17741;

    // 0x1413ec95e: mov r11, rcx
    r11 = v17831;

    // 0x1413ec972: mov r9, rsi
    r9 = v17345;

    // 0x1413ec97c: mov rax, r9
    rax = v17857;

    // 0x1413ec983: mov rdi, r9
    rdi = v17857;

    // 0x1413ec99b: mov rbx, rsi
    rbx = v17345;

    // 0x1413ec9a5: mov rax, rbx
    rax = v17901;

    // 0x1413ec9ac: mov r14, rbx
    r14 = v17901;

    // 0x1413ec9f0: mov r8, rsi
    r8 = v17345;

    // 0x1413ec9fa: mov rax, r8
    rax = v18003;

    // 0x1413eca01: mov r9, r8
    r9 = v18003;

    // 0x1413eca0c: shr r9, cl
    r9 = v18020;

    // 0x1413eca49: mov r8, rsi
    r8 = v17345;

    // 0x1413eca53: mov rax, r8
    rax = v18114;

    // 0x1413eca5a: mov r9, r8
    r9 = v18114;

    // 0x1413ecaa6: or rax, r11
    rax = v17833;

    // 0x1413ecaa9: imul rax, qword ptr [rbp - 0x30]
    rax = v17216;

    // 0x1413ecaae: mov rdi, qword ptr [rbp - 0x18]
    rdi = v17115;

    // 0x1413ecab2: add rdx, rdi
    rdx = t466;

    // 0x1413ecabf: add rcx, rdx
    rcx = t467;

    // 0x1413ecac2: add rcx, rax
    rcx = t468;

    // 0x1413ecad3: add rax, rdi
    rax = t469;

    // 0x1413ecae0: add rdx, rax
    rdx = t470;

    // 0x1413ecae3: mov r14, qword ptr [rbp - 0x20]
    r14 = v17094;

    // 0x1413ecaf2: mov rax, qword ptr [rcx + rax]
    rax = v12346;

    // 0x1413ecb1e: mov r9, rsi
    r9 = v17345;

    // 0x1413ecb28: mov rax, r9
    rax = v18366;

    // 0x1413ecb2f: mov r8, r9
    r8 = v18366;

    // 0x1413ecb4a: mov r10, rsi
    r10 = v17345;

    // 0x1413ecb54: mov rax, r10
    rax = v18417;

    // 0x1413ecb62: mov r12, r10
    r12 = v18417;

    // 0x1413ecbaf: mov r8, rsi
    r8 = v17345;

    // 0x1413ecbc8: mov r10, r14
    r10 = v18298;

    // 0x1413ecbe4: mov r14, qword ptr [rbp - 0x60]
    r14 = v17170;

    // 0x1413ecbeb: add rax, qword ptr [rbp - 0x18]
    rax = t471;

    // 0x1413ecbf9: add rdx, rax
    rdx = t472;

    // 0x1413ecc03: mov rax, qword ptr [rbp - 0x98]
    rax = v18306;

    // 0x1413ecc50: mov rdx, rcx
    rdx = v18714;

    // 0x1413ecc75: mov rax, qword ptr [rbp - 0x58]
    rax = v17113;

    // 0x1413ecc79: add rax, r13
    rax = t473;

    // 0x1413ecc91: mov rdx, r9
    rdx = v18785;

    // 0x1413ecca3: or rdx, rcx
    rdx = v18791;

    // 0x1413eccb3: mov r8, qword ptr [rbp - 0x10]
    r8 = v17174;

    // 0x1413eccb7: sub r8, rsi
    r8 = t474;

    // 0x1413eccc4: mov rbx, r9
    rbx = v18785;

    // 0x1413eccc7: xor rbx, rdi
    rbx = v18856;

    // 0x1413eccce: mov rax, rbx
    rax = v18867;

    // 0x1413eccd5: mov r12, rbx
    r12 = v18867;

    // 0x1413eccf0: add r15, r8
    r15 = t475;

    // 0x1413eccfd: mov r14, r9
    r14 = v18785;

    // 0x1413ecd00: xor r14, r8
    r14 = v18912;

    // 0x1413ecd07: mov r10, r14
    r10 = v18923;

    // 0x1413ecd0e: mov rax, r14
    rax = v18923;

    // 0x1413ecd2e: mov r14, r12
    r14 = v18963;

    // 0x1413ecd56: mov r8, r9
    r8 = v18785;

    // 0x1413ecd60: xor r8, rdi
    r8 = v19015;

    // 0x1413ecd67: mov rax, r8
    rax = v19037;

    // 0x1413ecd6e: mov r10, r8
    r10 = v19037;

    // 0x1413ecd80: shr r10, cl
    r10 = v19060;

    // 0x1413ecd8d: mov rdi, r14
    rdi = v18985;

    // 0x1413ecdbc: xor r9, r11
    r9 = v19135;

    // 0x1413ecdc3: mov rax, r9
    rax = v19144;

    // 0x1413ecdca: mov r10, r9
    r10 = v19144;

    // 0x1413ece00: add rsi, qword ptr [rbp - 0x58]
    rsi = t476;

    // 0x1413ece04: sub rsi, rdx
    rsi = t477;

    // 0x1413ece11: add rax, rsi
    rax = t478;

    // 0x1413ece21: add rax, r15
    rax = v19255;

    // 0x1413ece37: mov r8, r15
    r8 = v19299;

    // 0x1413ece3a: xor r8, rdx
    r8 = v19301;

    // 0x1413ece41: mov rsi, r8
    rsi = v19312;

    // 0x1413ece48: mov r11, qword ptr [rbp - 0x60]
    r11 = v17170;

    // 0x1413ece57: mov rdi, r8
    rdi = v19312;

    // 0x1413ece76: mov r9, r15
    r9 = v19299;

    // 0x1413ece79: xor r9, r8
    r9 = v19375;

    // 0x1413ece80: mov rsi, r9
    rsi = v19386;

    // 0x1413ece87: mov rdx, r9
    rdx = v19386;

    // 0x1413eceb6: mov r8, r15
    r8 = v19299;

    // 0x1413eceb9: xor r8, rdi
    r8 = v19446;

    // 0x1413ecec0: mov rsi, r8
    rsi = v19457;

    // 0x1413ecec7: mov r10, r8
    r10 = v19457;

    // 0x1413ecf06: mov rax, qword ptr [rbp - 0x10]
    rax = v17174;

    // 0x1413ecf0a: add rax, rdi
    rax = t479;

    // 0x1413ecf10: or rcx, r9
    rcx = v19439;

    // 0x1413ecf21: mov r10, r15
    r10 = v19299;

    // 0x1413ecf24: xor r10, r9
    r10 = v19562;

    // 0x1413ecf2b: mov rsi, r10
    rsi = v19573;

    // 0x1413ecf32: mov r14, r10
    r14 = v19573;

    // 0x1413ecf61: imul rax, r9
    rax = v19538;

    // 0x1413ecf6f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v17113;

    // 0x1413ecf73: sub rdi, rcx
    rdi = t480;

    // 0x1413ecf76: sub rdi, rax
    rdi = t481;

    // 0x1413ecf79: add rbx, rcx
    rbx = t482;

    // 0x1413ecf7c: add rbx, rax
    rbx = t483;

    // 0x1413ecf7f: mov rax, qword ptr [rbp - 0x20]
    rax = v17094;

    // 0x1413ecf87: add rbx, rdi
    rbx = v19690;

    // 0x1413ecf94: mov rcx, qword ptr [rcx + rbx]
    rcx = v3037;

    // 0x1413ecfa9: mov r8, qword ptr [rbp - 0x80]
    r8 = v17265;

    // 0x1413ecfbd: mov rsi, qword ptr [rbp - 0x78]
    rsi = v18714;

    // 0x1413ecfca: imul rcx, r9
    rcx = v19759;

    // 0x1413ed003: mov r11, r15
    r11 = v19299;

    // 0x1413ed006: xor r11, r10
    r11 = v19834;

    // 0x1413ed00d: mov rsi, r11
    rsi = v19845;

    // 0x1413ed014: mov rbx, r11
    rbx = v19845;

    // 0x1413ed030: mov r14, rbx
    r14 = v19900;

    // 0x1413ed044: mov r8, r15
    r8 = v19299;

    // 0x1413ed047: xor r8, rdi
    r8 = v19920;

    // 0x1413ed04e: mov rsi, r8
    rsi = v19931;

    // 0x1413ed055: mov rdx, r8
    rdx = v19931;

    // 0x1413ed074: mov r8, r15
    r8 = v19299;

    // 0x1413ed077: xor r8, rdi
    r8 = v19975;

    // 0x1413ed07e: mov rsi, r8
    rsi = v19986;

    // 0x1413ed085: mov r10, r8
    r10 = v19986;

    // 0x1413ed0b4: mov r10, r15
    r10 = v19299;

    // 0x1413ed0be: xor r10, r8
    r10 = v20046;

    // 0x1413ed0c5: mov rsi, r10
    rsi = v20068;

    // 0x1413ed0cc: mov r11, r10
    r11 = v20068;

    // 0x1413ed0fb: xor r15, r10
    r15 = v20128;

    // 0x1413ed102: mov rsi, r15
    rsi = v20137;

    // 0x1413ed109: mov rbx, r15
    rbx = v20137;

    // 0x1413ed14c: mov r10, rax
    r10 = v20225;

    // 0x1413ed15d: mov r13, qword ptr [rbp - 0xb0]
    r13 = v18535;

    // 0x1413ed164: mov r8, r13
    r8 = v20247;

    // 0x1413ed16e: mov rax, r8
    rax = v20258;

    // 0x1413ed175: mov rsi, r8
    rsi = v20258;

    // 0x1413ed198: mov r8, r13
    r8 = v20247;

    // 0x1413ed1a2: mov rax, r8
    rax = v20315;

    // 0x1413ed1a9: mov r9, r8
    r9 = v20315;

    // 0x1413ed1be: imul rdx, r10
    rdx = v20206;

    // 0x1413ed1c2: mov rax, qword ptr [rbp - 0x60]
    rax = v17170;

    // 0x1413ed1c6: mov r15, qword ptr [rbp - 0x20]
    r15 = v17094;

    // 0x1413ed1e2: mov r11, rcx
    r11 = v20395;

    // 0x1413ed205: mov r9, r13
    r9 = v20247;

    // 0x1413ed20f: mov rax, r9
    rax = v20438;

    // 0x1413ed216: mov r10, r9
    r10 = v20438;

    // 0x1413ed24d: mov r9, r13
    r9 = v20247;

    // 0x1413ed257: mov rax, r9
    rax = v20526;

    // 0x1413ed25e: mov r10, r9
    r10 = v20526;

    // 0x1413ed28f: mov r10, rax
    r10 = v20598;

    // 0x1413ed2a0: mov r9, r13
    r9 = v20247;

    // 0x1413ed2aa: mov rax, r9
    rax = v20629;

    // 0x1413ed2b1: mov rdi, r9
    rdi = v20629;

    // 0x1413ed2c9: add r11, rdx
    r11 = v20359;

    // 0x1413ed2d9: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v18785;

    // 0x1413ed2e0: xor rsi, rdx
    rsi = v20696;

    // 0x1413ed2e7: mov rax, rsi
    rax = v20707;

    // 0x1413ed2ee: mov r8, rsi
    r8 = v20707;

    // 0x1413ed322: mov rsi, r8
    rsi = v20761;

    // 0x1413ed32f: mov rdx, rsi
    rdx = v20785;

    // 0x1413ed332: sub rdx, rax
    rdx = v20804;

    // 0x1413ed335: mov r9, rax
    r9 = v20779;

    // 0x1413ed33f: mov rdi, r13
    rdi = v20247;

    // 0x1413ed353: mov rax, rdi
    rax = v20838;

    // 0x1413ed35a: mov r10, rdi
    r10 = v20838;

    // 0x1413ed380: mov rax, qword ptr [rbp - 0x30]
    rax = v19265;

    // 0x1413ed38f: mov rax, r10
    rax = v20892;

    // 0x1413ed39c: sub rax, r9
    rax = v20936;

    // 0x1413ed39f: sub rax, r13
    rax = v20944;

    // 0x1413ed407: mov rax, r10
    rax = v20892;

    // 0x1413ed41a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v20779;

    // 0x1413ed421: sub rsi, r8
    rsi = v21109;

    // 0x1413ed424: sub rsi, r13
    rsi = v21119;

    // 0x1413ed427: sub rsi, r11
    rsi = v21127;

    // 0x1413ed437: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v18535;

    // 0x1413ed44f: mov rsi, rdi
    rsi = v21164;

    // 0x1413ed456: mov rax, rdi
    rax = v21164;

    // 0x1413ed47d: mov r10, rax
    r10 = v21208;

    // 0x1413ed480: mov r9, qword ptr [rbp - 0xf0]
    r9 = v20680;

    // 0x1413ed48a: sub r10, r8
    r10 = v21234;

    // 0x1413ed48d: mov rcx, r10
    rcx = v21242;

    // 0x1413ed490: sub rcx, r13
    rcx = v21250;

    // 0x1413ed493: sub rcx, r11
    rcx = v21252;

    // 0x1413ed496: sub rcx, rdx
    rcx = v21260;

    // 0x1413ed4ac: mov rsi, r15
    rsi = v20365;

    // 0x1413ed4b5: mov r15, qword ptr [rbp - 0x68]
    r15 = v18198;

    // 0x1413ed4c4: mov rbx, rax
    rbx = v21321;

    // 0x1413ed4e9: mov rax, qword ptr [rbp - 0x90]
    rax = v20761;

    // 0x1413ed500: sub r10, r13
    r10 = v21422;

    // 0x1413ed503: sub r10, r11
    r10 = v21430;

    // 0x1413ed506: sub r10, rdx
    r10 = v21438;

    // 0x1413ed509: sub r10, rdi
    r10 = v21446;

    // 0x1413ed519: mov rax, r9
    rax = v21232;

    // 0x1413ed51c: add rax, qword ptr [rbp - 0xb8]
    rax = t484;

    // 0x1413ed523: add rax, r8
    rax = v21474;

    // 0x1413ed526: add rax, r13
    rax = v21482;

    // 0x1413ed529: add rax, r11
    rax = v21490;

    // 0x1413ed52c: add rax, rdx
    rax = v21498;

    // 0x1413ed52f: add rax, rdi
    rax = v21506;

    // 0x1413ed532: mov rdx, rax
    rdx = v21514;

    // 0x1413ed53f: add rax, rdx
    rax = t485;

    // 0x1413ed546: add rax, rcx
    rax = v21526;

    // 0x1413ed54d: mov rdi, qword ptr [rbp - 0x130]
    rdi = v17572;

    // 0x1413ed554: mov r13, qword ptr [rbp - 0x80]
    r13 = v20225;

    // 0x1413ed558: imul rdi, r13
    rdi = v21557;

    // 0x1413ed566: mov rsi, qword ptr [rbp - 0x150]
    rsi = v17332;

    // 0x1413ed56d: mov rbx, rsi
    rbx = v21567;

    // 0x1413ed574: mov r12, qword ptr [rbp - 0x138]
    r12 = v17553;

    // 0x1413ed57b: add rbx, r12
    rbx = t486;

    // 0x1413ed57e: sub rbx, rdi
    rbx = t487;

    // 0x1413ed586: mov r8, qword ptr [rbp - 0x98]
    r8 = v18306;

    // 0x1413ed58d: lea rax, [r12 + r8]
    rax = t488;

    // 0x1413ed591: sub rax, rdi
    rax = t489;

    // 0x1413ed594: sub rax, rbx
    rax = v21601;

    // 0x1413ed5aa: lea rcx, [rdi + rbx]
    rcx = v21561;

    // 0x1413ed5ae: mov r10, qword ptr [rbp - 0x140]
    r10 = v17532;

    // 0x1413ed5b5: sub r10, rcx
    r10 = t490;

    // 0x1413ed5b8: add rsi, r10
    rsi = t491;

    // 0x1413ed5bb: mov r15, r10
    r15 = v21631;

    // 0x1413ed5be: sub rsi, rax
    rsi = v21639;

    // 0x1413ed5cb: add rsi, r10
    rsi = t492;

    // 0x1413ed5ce: mov r10, r8
    r10 = v21597;

    // 0x1413ed5d5: add r10, r12
    r10 = t493;

    // 0x1413ed5dc: add r8, r12
    r8 = t494;

    // 0x1413ed5df: sub r10, rdi
    r10 = t495;

    // 0x1413ed5e2: sub r8, rdi
    r8 = t496;

    // 0x1413ed5e5: sub r10, rbx
    r10 = v21693;

    // 0x1413ed5e8: sub r8, rbx
    r8 = v21701;

    // 0x1413ed5eb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v20901;

    // 0x1413ed5f3: sub r10, rax
    r10 = v21709;

    // 0x1413ed5f6: sub r10, rsi
    r10 = v21731;

    // 0x1413ed5fe: sub r8, rax
    r8 = v21717;

    // 0x1413ed601: sub r8, rsi
    r8 = v21751;

    // 0x1413ed604: sub r8, r10
    r8 = v21759;

    // 0x1413ed60c: mov rdi, qword ptr [rbp - 0x128]
    rdi = v18485;

    // 0x1413ed617: add r9, r15
    r9 = t497;

    // 0x1413ed61a: sub r9, rax
    r9 = v21785;

    // 0x1413ed61d: sub r9, rsi
    r9 = v21793;

    // 0x1413ed620: sub r9, r10
    r9 = v21801;

    // 0x1413ed623: sub r9, r8
    r9 = v21809;

    // 0x1413ed630: add rbx, r9
    rbx = t498;

    // 0x1413ed637: add rdi, r15
    rdi = t499;

    // 0x1413ed63f: sub rdi, rax
    rdi = v21839;

    // 0x1413ed642: sub rdi, rsi
    rdi = v21851;

    // 0x1413ed645: sub rdi, r10
    rdi = v21859;

    // 0x1413ed648: sub rdi, r8
    rdi = v21867;

    // 0x1413ed64b: sub rdi, rbx
    rdi = v21875;

    // 0x1413ed658: add r9, rdi
    r9 = t500;

    // 0x1413ed65b: mov rdi, qword ptr [rbp - 0x148]
    rdi = v17512;

    // 0x1413ed662: mov r15, qword ptr [rbp - 0x58]
    r15 = v17113;

    // 0x1413ed666: add rdi, r15
    rdi = t501;

    // 0x1413ed669: add rdi, rcx
    rdi = t502;

    // 0x1413ed66c: add rdi, rax
    rdi = v21913;

    // 0x1413ed66f: add rdi, rsi
    rdi = v21921;

    // 0x1413ed672: add rdi, r10
    rdi = v21929;

    // 0x1413ed675: add rdi, r8
    rdi = v21937;

    // 0x1413ed678: add rdi, rbx
    rdi = v21945;

    // 0x1413ed685: add rcx, rdi
    rcx = t503;

    // 0x1413ed68d: add rcx, r9
    rcx = v21963;

    // 0x1413ed6a1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v17170;

    // 0x1413ed6a8: mov rsi, qword ptr [rbp - 0x158]
    rsi = v17491;

    // 0x1413ed6af: sub rsi, rax
    rsi = t504;

    // 0x1413ed6bc: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v17252;

    // 0x1413ed6c3: lea r11, [rcx + rdi]
    r11 = t505;

    // 0x1413ed6c7: add r11, rsi
    r11 = t506;

    // 0x1413ed6ca: mov r12, r13
    r12 = v21559;

    // 0x1413ed6cd: imul r12, r11
    r12 = v22021;

    // 0x1413ed6db: imul r9, r15
    r9 = t507;

    // 0x1413ed6df: mov rdi, r15
    rdi = v21903;

    // 0x1413ed6e2: sub r9, rax
    r9 = t508;

    // 0x1413ed6e5: sub r9, r12
    r9 = t509;

    // 0x1413ed6f2: imul r10, rcx
    r10 = t510;

    // 0x1413ed6f6: add r10, rsi
    r10 = t511;

    // 0x1413ed703: lea rcx, [r9 + r13]
    rcx = t512;

    // 0x1413ed70c: sub r11, rcx
    r11 = v22021;

    // 0x1413ed712: mov r8, qword ptr [rbp - 0x78]
    r8 = v20598;

    // 0x1413ed71a: sub r9, rcx
    r9 = v22051;

    // 0x1413ed71d: sub r9, r11
    r9 = v22103;

    // 0x1413ed720: sub r10, rcx
    r10 = v22065;

    // 0x1413ed723: sub r10, r12
    r10 = t513;

    // 0x1413ed726: sub r10, r11
    r10 = v22127;

    // 0x1413ed733: lea r15, [r10 + rsi]
    r15 = t514;

    // 0x1413ed73b: sub r9, r15
    r9 = v22111;

    // 0x1413ed73e: add r9, r13
    r9 = t515;

    // 0x1413ed741: mov r13, r9
    r13 = v22159;

    // 0x1413ed749: sub r10, r15
    r10 = v22135;

    // 0x1413ed74c: sub r10, r13
    r10 = v22173;

    // 0x1413ed74f: add r10, rsi
    r10 = t516;

    // 0x1413ed752: add rax, rdi
    rax = t517;

    // 0x1413ed755: add rax, r12
    rax = t518;

    // 0x1413ed758: add rax, rcx
    rax = v22205;

    // 0x1413ed75b: add rax, r11
    rax = v22213;

    // 0x1413ed75e: add rax, r15
    rax = v22221;

    // 0x1413ed761: sub r9, r13
    r9 = v22159;

    // 0x1413ed764: add rax, r13
    rax = v22229;

    // 0x1413ed767: mov rcx, r10
    rcx = v22189;

    // 0x1413ed76a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v21055;

    // 0x1413ed772: sub r9, rcx
    r9 = v22237;

    // 0x1413ed775: sub r10, rcx
    r10 = v22189;

    // 0x1413ed778: add rax, rcx
    rax = v22245;

    // 0x1413ed77b: mov r13, qword ptr [rbp - 0x68]
    r13 = v21301;

    // 0x1413ed783: sub r10, r9
    r10 = v22269;

    // 0x1413ed786: add rax, r9
    rax = v22277;

    // 0x1413ed793: add rcx, rax
    rcx = t519;

    // 0x1413ed796: mov r12, qword ptr [rbp - 0x48]
    r12 = v21381;

    // 0x1413ed79e: add rcx, r10
    rcx = v22309;

    // 0x1413ed7a5: mov rax, qword ptr [rbp - 0x20]
    rax = v17094;

    // 0x1413ed7c3: mov rsi, qword ptr [rbp - 0x170]
    rsi = v17291;

    // 0x1413ed7ca: imul r10, rsi
    r10 = t520;

    // 0x1413ed7d9: or rax, r8
    rax = v22380;

    // 0x1413ed7dc: mov rbx, rax
    rbx = v22387;

    // 0x1413ed7df: imul rbx, rsi
    rbx = v22363;

    // 0x1413ed7ed: imul r15, rbx
    r15 = t521;

    // 0x1413ed7f1: add r15, r10
    r15 = t522;

    // 0x1413ed7fe: imul r11, rsi
    r11 = t523;

    // 0x1413ed802: imul rbx, rcx
    rbx = t524;

    // 0x1413ed806: add r11, rbx
    r11 = t525;

    // 0x1413ed809: mov rcx, r11
    rcx = v22424;

    // 0x1413ed80c: mov r9, qword ptr [rbp - 0x30]
    r9 = v20901;

    // 0x1413ed814: add r15, rcx
    r15 = v22406;

    // 0x1413ed817: sub rbx, rcx
    rbx = v22420;

    // 0x1413ed81a: sub r11, rcx
    r11 = v22424;

    // 0x1413ed81d: mov rcx, rbx
    rcx = v22448;

    // 0x1413ed820: mov rdi, qword ptr [rbp - 0x50]
    rdi = v21021;

    // 0x1413ed828: add r15, rcx
    r15 = v22440;

    // 0x1413ed82b: sub r11, rcx
    r11 = v22456;

    // 0x1413ed82e: sub rbx, rcx
    rbx = v22448;

    // 0x1413ed831: mov rcx, r11
    rcx = v22480;

    // 0x1413ed838: add r15, rcx
    r15 = v22472;

    // 0x1413ed83b: sub rbx, rcx
    rbx = v22488;

    // 0x1413ed83e: sub r11, rcx
    r11 = v22480;

    // 0x1413ed845: add r15, rbx
    r15 = v22502;

    // 0x1413ed848: sub r11, rbx
    r11 = v22518;

    // 0x1413ed84f: mov rbx, r12
    rbx = v22317;

    // 0x1413ed852: add r11, r15
    r11 = v22530;

    // 0x1413ed85f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v18535;

    // 0x1413ed86a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v18785;

    // 0x1413ed871: sub r14, rsi
    r14 = v21079;

    // 0x1413ed887: add rsi, r10
    rsi = v22582;

    // 0x1413ed88a: sub rcx, rsi
    rcx = v22562;

    // 0x1413ed891: sub r12, rsi
    r12 = v22564;

    // 0x1413ed894: add rsi, rcx
    rsi = v22602;

    // 0x1413ed897: sub r12, rcx
    r12 = v22606;

    // 0x1413ed89a: add rcx, r10
    rcx = v22582;

    // 0x1413ed89d: sub r14, rcx
    r14 = v22570;

    // 0x1413ed8a0: mov rcx, r12
    rcx = v22622;

    // 0x1413ed8a7: sub r14, rcx
    r14 = v22638;

    // 0x1413ed8ad: add rsi, rcx
    rsi = v22648;

    // 0x1413ed8b0: sub r12, rcx
    r12 = v22622;

    // 0x1413ed8b3: mov rcx, r14
    rcx = v22660;

    // 0x1413ed8ba: add rsi, rcx
    rsi = v22686;

    // 0x1413ed8bd: sub r12, rcx
    r12 = v22676;

    // 0x1413ed8c0: sub r14, rcx
    r14 = v22660;

    // 0x1413ed8c3: mov rcx, r12
    rcx = v22698;

    // 0x1413ed8c6: mov r13, qword ptr [rbp - 0x28]
    r13 = v21055;

    // 0x1413ed8ce: add rsi, rcx
    rsi = v22718;

    // 0x1413ed8d1: sub r14, rcx
    r14 = v22706;

    // 0x1413ed8d4: sub r12, rcx
    r12 = v22698;

    // 0x1413ed8d7: mov r15, qword ptr [rbp - 0x68]
    r15 = v21301;

    // 0x1413ed8df: add rsi, r14
    rsi = v22748;

    // 0x1413ed8e2: sub r12, r14
    r12 = v22738;

    // 0x1413ed8e5: mov r14, rbx
    r14 = v22550;

    // 0x1413ed8ec: add r12, rsi
    r12 = v22752;

    // 0x1413ed8fd: mov rcx, qword ptr [rbp - 0x190]
    rcx = v17304;

    // 0x1413ed91a: add r10, rdx
    r10 = v22788;

    // 0x1413ed92f: add rbx, rax
    rbx = v22816;

    // 0x1413ed932: mov rcx, rbx
    rcx = v22820;

    // 0x1413ed935: mov rsi, r9
    rsi = v22434;

    // 0x1413ed93c: add r10, rcx
    r10 = v22832;

    // 0x1413ed93f: sub rax, rcx
    rax = v22816;

    // 0x1413ed942: sub rbx, rcx
    rbx = v22820;

    // 0x1413ed945: mov rcx, rax
    rcx = v22844;

    // 0x1413ed94c: add r10, rcx
    r10 = v22862;

    // 0x1413ed94f: sub rbx, rcx
    rbx = v22852;

    // 0x1413ed952: sub rax, rcx
    rax = v22844;

    // 0x1413ed955: mov rcx, rbx
    rcx = v22874;

    // 0x1413ed95c: add r10, rcx
    r10 = v22892;

    // 0x1413ed95f: sub rax, rcx
    rax = v22882;

    // 0x1413ed962: sub rbx, rcx
    rbx = v22874;

    // 0x1413ed969: add r10, rax
    r10 = v22920;

    // 0x1413ed96c: sub rbx, rax
    rbx = v22912;

    // 0x1413ed973: add rbx, r10
    rbx = v22924;

    // 0x1413ed988: mov r9, qword ptr [rbp - 0xc0]
    r9 = v17317;

    // 0x1413ed98f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v19714;

    // 0x1413ed996: sub r9, rdx
    r9 = t526;

    // 0x1413ed999: mov rcx, qword ptr [rbp - 0x80]
    rcx = v20225;

    // 0x1413ed99d: imul rcx, r9
    rcx = v22962;

    // 0x1413ed9a1: sub rax, rdx
    rax = t527;

    // 0x1413ed9a4: add rdx, rcx
    rdx = t528;

    // 0x1413ed9a7: sub rax, rcx
    rax = t529;

    // 0x1413ed9aa: sub r9, rcx
    r9 = t530;

    // 0x1413ed9ad: mov rcx, rax
    rcx = v22992;

    // 0x1413ed9b5: add rdx, rcx
    rdx = v22984;

    // 0x1413ed9b8: sub r9, rcx
    r9 = v23000;

    // 0x1413ed9bb: sub rax, rcx
    rax = v22992;

    // 0x1413ed9be: mov rcx, rsi
    rcx = v22830;

    // 0x1413ed9c1: or rcx, r8
    rcx = v22097;

    // 0x1413ed9c8: add rdx, rcx
    rdx = v23014;

    // 0x1413ed9cb: sub rax, rcx
    rax = v23030;

    // 0x1413ed9ce: sub r9, rcx
    r9 = v23022;

    // 0x1413ed9d1: mov rcx, rax
    rcx = v23059;

    // 0x1413ed9d8: add rdx, rcx
    rdx = v23051;

    // 0x1413ed9db: sub r9, rcx
    r9 = v23067;

    // 0x1413ed9de: sub rax, rcx
    rax = v23059;

    // 0x1413ed9e1: mov rcx, r9
    rcx = v23089;

    // 0x1413ed9e4: imul rcx, r13
    rcx = 0x0;

    // 0x14046e6cc: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x14046e6d1;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t531;
    *(uint8_t*)0x7fff001fee4e = t532;
    *(uint8_t*)0x7fff001fee4d = t533;
    *(uint8_t*)0x7fff001fee4c = t534;
    *(uint8_t*)0x7fff001fee4b = t535;
    *(uint8_t*)0x7fff001fee4a = t536;
    *(uint8_t*)0x7fff001fee49 = t537;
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
    *(uint8_t*)0x7fff001fee77 = t538;
    *(uint8_t*)0x7fff001fee76 = t539;
    *(uint8_t*)0x7fff001fee75 = t540;
    *(uint8_t*)0x7fff001fee74 = t541;
    *(uint8_t*)0x7fff001fee73 = t542;
    *(uint8_t*)0x7fff001fee72 = t543;
    *(uint8_t*)0x7fff001fee71 = t544;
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
    *(uint8_t*)0x7fff001fee97 = t545;
    *(uint8_t*)0x7fff001fee96 = t546;
    *(uint8_t*)0x7fff001fee95 = t547;
    *(uint8_t*)0x7fff001fee94 = t548;
    *(uint8_t*)0x7fff001fee93 = t549;
    *(uint8_t*)0x7fff001fee92 = t550;
    *(uint8_t*)0x7fff001fee91 = t551;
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
    *(uint8_t*)0x7fff001feecf = t552;
    *(uint8_t*)0x7fff001feece = t553;
    *(uint8_t*)0x7fff001feecd = t554;
    *(uint8_t*)0x7fff001feecc = t555;
    *(uint8_t*)0x7fff001feecb = t556;
    *(uint8_t*)0x7fff001feeca = t557;
    *(uint8_t*)0x7fff001feec9 = t558;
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
    *(uint8_t*)0x7fff001fee27 = t559;
    *(uint8_t*)0x7fff001fee26 = t560;
    *(uint8_t*)0x7fff001fee25 = t561;
    *(uint8_t*)0x7fff001fee24 = t562;
    *(uint8_t*)0x7fff001fee23 = t563;
    *(uint8_t*)0x7fff001fee22 = t564;
    *(uint8_t*)0x7fff001fee21 = t565;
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
    *(uint8_t*)0x7fff001fef2f = t566;
    *(uint8_t*)0x7fff001fef2e = t567;
    *(uint8_t*)0x7fff001fef2d = t568;
    *(uint8_t*)0x7fff001fef2c = t569;
    *(uint8_t*)0x7fff001fef2b = t570;
    *(uint8_t*)0x7fff001fef2a = t571;
    *(uint8_t*)0x7fff001fef29 = t572;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t573;
    *(uint8_t*)0x7fff001fef3e = t574;
    *(uint8_t*)0x7fff001fef3d = t575;
    *(uint8_t*)0x7fff001fef3c = t576;
    *(uint8_t*)0x7fff001fef3b = t577;
    *(uint8_t*)0x7fff001fef3a = t578;
    *(uint8_t*)0x7fff001fef39 = t579;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t580;
    *(uint8_t*)0x7fff001fef46 = t581;
    *(uint8_t*)0x7fff001fef45 = t582;
    *(uint8_t*)0x7fff001fef44 = t583;
    *(uint8_t*)0x7fff001fef43 = t584;
    *(uint8_t*)0x7fff001fef42 = t585;
    *(uint8_t*)0x7fff001fef41 = t586;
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
    *(uint8_t*)0x7fff001fef67 = t587;
    *(uint8_t*)0x7fff001fef66 = t588;
    *(uint8_t*)0x7fff001fef65 = t589;
    *(uint8_t*)0x7fff001fef64 = t590;
    *(uint8_t*)0x7fff001fef63 = t591;
    *(uint8_t*)0x7fff001fef62 = t592;
    *(uint8_t*)0x7fff001fef61 = t593;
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
    *(uint8_t*)0x7fff001fef97 = t594;
    *(uint8_t*)0x7fff001fef96 = t595;
    *(uint8_t*)0x7fff001fef95 = t596;
    *(uint8_t*)0x7fff001fef94 = t597;
    *(uint8_t*)0x7fff001fef93 = t598;
    *(uint8_t*)0x7fff001fef92 = t599;
    *(uint8_t*)0x7fff001fef91 = t600;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t601;
    *(uint8_t*)0x7fff001fef9e = t602;
    *(uint8_t*)0x7fff001fef9d = t603;
    *(uint8_t*)0x7fff001fef9c = t604;
    *(uint8_t*)0x7fff001fef9b = t605;
    *(uint8_t*)0x7fff001fef9a = t606;
    *(uint8_t*)0x7fff001fef99 = t607;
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
    *(uint8_t*)0x7fff001fefb7 = t608;
    *(uint8_t*)0x7fff001fefb6 = t609;
    *(uint8_t*)0x7fff001fefb5 = t610;
    *(uint8_t*)0x7fff001fefb4 = t611;
    *(uint8_t*)0x7fff001fefb3 = t612;
    *(uint8_t*)0x7fff001fefb2 = t613;
    *(uint8_t*)0x7fff001fefb1 = t614;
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
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046e6db: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401791c8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401791d9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14073ccb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t587;
    *(uint8_t*)0x7fff001fee36 = t588;
    *(uint8_t*)0x7fff001fee35 = t589;
    *(uint8_t*)0x7fff001fee34 = t590;
    *(uint8_t*)0x7fff001fee33 = t591;
    *(uint8_t*)0x7fff001fee32 = t592;
    *(uint8_t*)0x7fff001fee31 = t593;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14073ccc2: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x14073ccce: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t615;
    *(uint8_t*)0x7fff001fed36 = t616;
    *(uint8_t*)0x7fff001fed35 = t617;
    *(uint8_t*)0x7fff001fed34 = t618;
    *(uint8_t*)0x7fff001fed33 = t619;
    *(uint8_t*)0x7fff001fed32 = t620;
    *(uint8_t*)0x7fff001fed31 = t621;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x14073cd06: cmp r14, rax
    *(bytes<0>*)<sym> = 0x80ebcc9c823eb200;

    // 0x14073cd19: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t622;
    *(uint8_t*)0x7fff001fee0e = t623;
    *(uint8_t*)0x7fff001fee0d = t624;
    *(uint8_t*)0x7fff001fee0c = t625;
    *(uint8_t*)0x7fff001fee0b = t626;
    *(uint8_t*)0x7fff001fee0a = t627;
    *(uint8_t*)0x7fff001fee09 = t628;
    *(uint64_t*)0x7fff001fee08 = v2856;

    // 0x14073cd34: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2852;

    // 0x14073cd5d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t629;
    *(uint8_t*)0x7fff001fedbe = t630;
    *(uint8_t*)0x7fff001fedbd = t631;
    *(uint8_t*)0x7fff001fedbc = t632;
    *(uint8_t*)0x7fff001fedbb = t633;
    *(uint8_t*)0x7fff001fedba = t634;
    *(uint8_t*)0x7fff001fedb9 = t635;
    *(uint64_t*)0x7fff001fedb8 = v2946;

    // 0x14073cd69: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t636;
    *(uint8_t*)0x7fff001fed1e = t637;
    *(uint8_t*)0x7fff001fed1d = t638;
    *(uint8_t*)0x7fff001fed1c = t639;
    *(uint8_t*)0x7fff001fed1b = t640;
    *(uint8_t*)0x7fff001fed1a = t641;
    *(uint8_t*)0x7fff001fed19 = t642;
    *(uint64_t*)0x7fff001fed18 = v2959;

    // 0x14073cd78: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2972;

    // 0x14073cd84: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v2985;

    // 0x14073cd93: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t643;
    *(uint8_t*)0x7fff001fed16 = t644;
    *(uint8_t*)0x7fff001fed15 = t645;
    *(uint8_t*)0x7fff001fed14 = t646;
    *(uint8_t*)0x7fff001fed13 = t647;
    *(uint8_t*)0x7fff001fed12 = t648;
    *(uint8_t*)0x7fff001fed11 = t649;
    *(uint64_t*)0x7fff001fed10 = v2998;

    // 0x14073cda2: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t650;
    *(uint8_t*)0x7fff001fec3e = t651;
    *(uint8_t*)0x7fff001fec3d = t652;
    *(uint8_t*)0x7fff001fec3c = t653;
    *(uint8_t*)0x7fff001fec3b = t654;
    *(uint8_t*)0x7fff001fec3a = t655;
    *(uint8_t*)0x7fff001fec39 = t656;
    *(uint64_t*)0x7fff001fec38 = v3011;

    // 0x14073cdb1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t657;
    *(uint8_t*)0x7fff001fed06 = t658;
    *(uint8_t*)0x7fff001fed05 = t659;
    *(uint8_t*)0x7fff001fed04 = t660;
    *(uint8_t*)0x7fff001fed03 = t661;
    *(uint8_t*)0x7fff001fed02 = t662;
    *(uint8_t*)0x7fff001fed01 = t663;
    *(uint64_t*)0x7fff001fed00 = v3024;

    // 0x14073cdc0: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t664;
    *(uint8_t*)0x7fff001fec9e = t665;
    *(uint8_t*)0x7fff001fec9d = t666;
    *(uint8_t*)0x7fff001fec9c = t667;
    *(uint8_t*)0x7fff001fec9b = t668;
    *(uint8_t*)0x7fff001fec9a = t669;
    *(uint8_t*)0x7fff001fec99 = t670;
    *(uint64_t*)0x7fff001fec98 = v3037;

    // 0x14073cde9: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v2818;

    // 0x14073ce18: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3122;

    // 0x14073ce23: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t671;
    *(uint8_t*)0x7fff001fed26 = t672;
    *(uint8_t*)0x7fff001fed25 = t673;
    *(uint8_t*)0x7fff001fed24 = t674;
    *(uint8_t*)0x7fff001fed23 = t675;
    *(uint8_t*)0x7fff001fed22 = t676;
    *(uint8_t*)0x7fff001fed21 = t677;
    *(uint64_t*)0x7fff001fed20 = v3140;

    // 0x14073ce37: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t678;
    *(uint8_t*)0x7fff001fecae = t679;
    *(uint8_t*)0x7fff001fecad = t680;
    *(uint8_t*)0x7fff001fecac = t681;
    *(uint8_t*)0x7fff001fecab = t682;
    *(uint8_t*)0x7fff001fecaa = t683;
    *(uint8_t*)0x7fff001feca9 = t684;
    *(uint64_t*)0x7fff001feca8 = v3155;

    // 0x14073ce41: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = t685;
    *(uint8_t*)0x7fff001fec66 = t686;
    *(uint8_t*)0x7fff001fec65 = t687;
    *(uint8_t*)0x7fff001fec64 = t688;
    *(uint8_t*)0x7fff001fec63 = t689;
    *(uint8_t*)0x7fff001fec62 = t690;
    *(uint8_t*)0x7fff001fec61 = t691;
    *(uint64_t*)0x7fff001fec60 = v3174;

    // 0x14073ce93: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073ce9c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073cebb: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t692;
    *(uint8_t*)0x7fff001fedee = t693;
    *(uint8_t*)0x7fff001feded = t694;
    *(uint8_t*)0x7fff001fedec = t695;
    *(uint8_t*)0x7fff001fedeb = t696;
    *(uint8_t*)0x7fff001fedea = t697;
    *(uint8_t*)0x7fff001fede9 = t698;
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x14073cec5: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x6;
    *(uint8_t*)0x7fff001fec56 = 0xbb;
    *(uint8_t*)0x7fff001fec55 = 0x3;
    *(uint8_t*)0x7fff001fec54 = 0x43;
    *(uint8_t*)0x7fff001fec53 = 0xeb;
    *(uint8_t*)0x7fff001fec52 = 0xfc;
    *(uint8_t*)0x7fff001fec51 = 0xf;
    *(uint64_t*)0x7fff001fec50 = v3340;

    // 0x14073cee9: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x14073cefa: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t699;
    *(uint8_t*)0x7fff001fee26 = t700;
    *(uint8_t*)0x7fff001fee25 = t701;
    *(uint8_t*)0x7fff001fee24 = t702;
    *(uint8_t*)0x7fff001fee23 = t703;
    *(uint8_t*)0x7fff001fee22 = t704;
    *(uint8_t*)0x7fff001fee21 = t705;
    *(uint64_t*)0x7fff001fee20 = v3430;

    // 0x14073cf30: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3471;

    // 0x14073cf3d: cmp rcx, r8
    *(bytes<0>*)<sym> = v3529;

    // 0x14073cf44: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14073cf93: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x14073d09d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3992;

    // 0x14073d165: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4070;

    // 0x14073d18f: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v4185;

    // 0x14073d1b7: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t706;
    *(uint8_t*)0x7fff001fedce = t707;
    *(uint8_t*)0x7fff001fedcd = t708;
    *(uint8_t*)0x7fff001fedcc = t709;
    *(uint8_t*)0x7fff001fedcb = t710;
    *(uint8_t*)0x7fff001fedca = t711;
    *(uint8_t*)0x7fff001fedc9 = t712;
    *(uint64_t*)0x7fff001fedc8 = v4302;

    // 0x14073d1d3: mov dword ptr [rbp - 0x158], esi
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x14073d216: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073d221: mov dword ptr [rbp - 0x154], eax
    *(uint32_t*)0x7fff001fecdc = 0x1;

    // 0x14073d22b: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4441;

    // 0x14073d23b: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v4468;

    // 0x14073d2f1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4542;

    // 0x14073d31e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4661;

    // 0x14073d358: mov dword ptr [rbp - 0x150], esi
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x14073d398: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc98ef1ccba6b8a2a;

    // 0x14073d3a4: mov dword ptr [rbp - 0x14c], esi
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x14073d3ae: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4896;

    // 0x14073d3b8: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4916;

    // 0x14073d47f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x91f975cbe827345;

    // 0x14073d486: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14073d490: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v5165;

    // 0x14073d4a4: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5051;

    // 0x14073d4d8: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v5130;

    // 0x14073d4ee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc9dfef0de480fcc0;

    // 0x14073d4f5: mov dword ptr [rbp - 0xa4], esi
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14073d4ff: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v5301;

    // 0x14073d542: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7604003ae1367e36;

    // 0x14073d549: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v5393;

    // 0x14073d558: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5408;

    // 0x14073d57f: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t713;
    *(uint8_t*)0x7fff001fec6e = t714;
    *(uint8_t*)0x7fff001fec6d = t715;
    *(uint8_t*)0x7fff001fec6c = t716;
    *(uint8_t*)0x7fff001fec6b = t717;
    *(uint8_t*)0x7fff001fec6a = t718;
    *(uint8_t*)0x7fff001fec69 = t719;
    *(uint64_t*)0x7fff001fec68 = v5456;

    // 0x14073d5af: mov qword ptr [rbp - 0x160], r9
    *(uint64_t*)0x7fff001fecd0 = v5522;

    // 0x14073d63b: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v5662;

    // 0x14073d655: mov qword ptr [rdx + r8], rcx
    *(uint8_t*)0x7fff001fec37 = t720;
    *(uint8_t*)0x7fff001fec36 = t721;
    *(uint8_t*)0x7fff001fec35 = t722;
    *(uint8_t*)0x7fff001fec34 = t723;
    *(uint8_t*)0x7fff001fec33 = t724;
    *(uint8_t*)0x7fff001fec32 = t725;
    *(uint8_t*)0x7fff001fec31 = t726;
    *(uint64_t*)0x7fff001fec30 = v5692;

    // 0x14073d690: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5765;

    // 0x14073d697: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5765;

    // 0x14073d6fa: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5892;

    // 0x14073d756: cmp rsi, rcx
    *(bytes<0>*)<sym> = v5972;

    // 0x14073d759: adc r8d, 0
    *(bytes<0>*)<sym> = t727;

    // 0x14073d75d: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14073d761: adc r8d, -1
    *(bytes<0>*)<sym> = t728;

    // 0x14073d797: mov ecx, esi
    *(bytes<0>*)<sym> = t729;

    // 0x14073d7c7: mov ecx, esi
    *(bytes<0>*)<sym> = t730;

    // 0x14073d7e5: cmp rdi, rcx
    *(bytes<0>*)<sym> = t731;

    // 0x14073d7ec: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v6194;

    // 0x14073d7f7: mov dword ptr [rbp - 0x148], r14d
    *(uint32_t*)0x7fff001fece8 = t732;

    // 0x14073d822: mov ecx, esi
    *(bytes<0>*)<sym> = t733;

    // 0x14073d831: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t734;
    *(uint8_t*)0x7fff001fed56 = t735;
    *(uint8_t*)0x7fff001fed55 = t736;
    *(uint8_t*)0x7fff001fed54 = t737;
    *(uint8_t*)0x7fff001fed53 = t738;
    *(uint8_t*)0x7fff001fed52 = t739;
    *(uint8_t*)0x7fff001fed51 = t740;
    *(uint64_t*)0x7fff001fed50 = v6159;

    // 0x14073d846: cmp rbx, rcx
    *(bytes<0>*)<sym> = t741;

    // 0x14073d84d: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v6314;

    // 0x14073d857: mov dword ptr [rbp - 0x144], edx
    *(uint8_t*)0x7fff001fecec = t742;
    *(uint32_t*)0x7fff001fecec = t743;

    // 0x14073d881: mov ecx, esi
    *(bytes<0>*)<sym> = t744;

    // 0x14073d88d: and edx, r14d
    *(bytes<0>*)<sym> = t745;

    // 0x14073d892: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = t746;
    *(uint8_t*)0x7fff001fed92 = t747;
    *(uint8_t*)0x7fff001fed91 = t748;
    *(uint32_t*)0x7fff001fed90 = v6392;

    // 0x14073d8a9: cmp rbx, rcx
    *(bytes<0>*)<sym> = t749;

    // 0x14073d8af: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v6440;

    // 0x14073d8ba: mov edx, edi
    *(bytes<0>*)<sym> = t750;

    // 0x14073d8bc: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed94 = t751;
    *(uint32_t*)0x7fff001fed94 = t750;

    // 0x14073d8f0: and r10d, edx
    *(bytes<0>*)<sym> = t752;

    // 0x14073d94b: mov dword ptr [rbx + rdx], edi
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14073d9c6: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6795;

    // 0x14073d9dd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t753;
    *(uint8_t*)0x7fff001fee26 = t754;
    *(uint8_t*)0x7fff001fee25 = t755;
    *(uint8_t*)0x7fff001fee24 = t756;
    *(uint8_t*)0x7fff001fee23 = t757;
    *(uint8_t*)0x7fff001fee22 = t758;
    *(uint8_t*)0x7fff001fee21 = t759;
    *(uint64_t*)0x7fff001fee20 = v6824;

    // 0x14073da51: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6949;

    // 0x14073da8a: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7030;

    // 0x14073db22: mov ecx, r10d
    *(bytes<0>*)<sym> = t760;

    // 0x14073db34: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t761;
    *(uint8_t*)0x7fff001fed6e = t762;
    *(uint8_t*)0x7fff001fed6d = t763;
    *(uint8_t*)0x7fff001fed6c = t764;
    *(uint8_t*)0x7fff001fed6b = t765;
    *(uint8_t*)0x7fff001fed6a = t766;
    *(uint8_t*)0x7fff001fed69 = t767;
    *(uint64_t*)0x7fff001fed68 = v7205;

    // 0x14073db62: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v7235;

    // 0x14073db76: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v6927;

    // 0x14073db84: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7284;

    // 0x14073dba6: mov ecx, r10d
    *(bytes<0>*)<sym> = t760;

    // 0x14073dbac: mov ecx, esi
    *(bytes<0>*)<sym> = t768;

    // 0x14073dbd7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7383;

    // 0x14073dbe6: mov r10d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t750;

    // 0x14073dbf2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7424;

    // 0x14073dc12: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t769;
    *(uint8_t*)0x7fff001fed46 = t770;
    *(uint8_t*)0x7fff001fed45 = t771;
    *(uint8_t*)0x7fff001fed44 = t772;
    *(uint8_t*)0x7fff001fed43 = t773;
    *(uint8_t*)0x7fff001fed42 = t774;
    *(uint8_t*)0x7fff001fed41 = t775;
    *(uint64_t*)0x7fff001fed40 = v7474;

    // 0x14073dc1b: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7489;

    // 0x14073dc2c: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7444;

    // 0x14073dc47: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7554;

    // 0x14073dc97: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v7646;

    // 0x14073dd11: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7780;

    // 0x14073dd36: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v7805;

    // 0x14073dd40: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7822;

    // 0x14073dd67: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7886;

    // 0x14073dd78: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7aac95e428b94a95;

    // 0x14073ddc3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x81fce0b9f947bd6c;

    // 0x14073de11: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x7dc7252bea935dec;

    // 0x14073de2e: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v8109;

    // 0x14073de6d: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v8184;

    // 0x14073dece: mov ecx, esi
    *(bytes<0>*)<sym> = t776;

    // 0x14073def9: mov ecx, esi
    *(bytes<0>*)<sym> = t777;

    // 0x14073df16: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8394;

    // 0x14073df1e: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8407;

    // 0x14073df32: cmp r15, rcx
    *(bytes<0>*)<sym> = t778;

    // 0x14073df44: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8443;

    // 0x14073df75: mov ecx, esi
    *(bytes<0>*)<sym> = t779;

    // 0x14073df92: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001fecf7 = t780;
    *(uint8_t*)0x7fff001fecf6 = t781;
    *(uint8_t*)0x7fff001fecf5 = t782;
    *(uint8_t*)0x7fff001fecf4 = t783;
    *(uint8_t*)0x7fff001fecf3 = t784;
    *(uint8_t*)0x7fff001fecf2 = t785;
    *(uint8_t*)0x7fff001fecf1 = t786;
    *(uint64_t*)0x7fff001fecf0 = v8509;

    // 0x14073dfad: cmp r15, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x14073dfb4: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v8557;

    // 0x14073dfde: mov ecx, esi
    *(bytes<0>*)<sym> = t788;

    // 0x14073e006: cmp r15, rcx
    *(bytes<0>*)<sym> = t789;

    // 0x14073e00d: mov r8d, esi
    *(bytes<0>*)<sym> = t790;

    // 0x14073e010: mov dword ptr [rbp - 0xc8], esi
    *(uint32_t*)0x7fff001fed68 = t790;

    // 0x14073e03c: mov ecx, esi
    *(bytes<0>*)<sym> = t791;

    // 0x14073e04b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t792;
    *(uint8_t*)0x7fff001fed66 = t793;
    *(uint8_t*)0x7fff001fed65 = t794;
    *(uint8_t*)0x7fff001fed64 = t795;
    *(uint8_t*)0x7fff001fed63 = t796;
    *(uint8_t*)0x7fff001fed62 = t797;
    *(uint8_t*)0x7fff001fed61 = t798;
    *(uint64_t*)0x7fff001fed60 = v8736;

    // 0x14073e0c2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8903;

    // 0x14073e0cd: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8925;

    // 0x14073e0fb: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v8958;

    // 0x14073e1e9: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v9281;

    // 0x14073e1ed: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t799;
    *(uint8_t*)0x7fff001fee4e = t800;
    *(uint8_t*)0x7fff001fee4d = t801;
    *(uint8_t*)0x7fff001fee4c = t802;
    *(uint8_t*)0x7fff001fee4b = t803;
    *(uint8_t*)0x7fff001fee4a = t804;
    *(uint8_t*)0x7fff001fee49 = t805;
    *(uint64_t*)0x7fff001fee48 = v9271;

    // 0x14073e214: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v9329;

    // 0x14073e284: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t806;
    *(uint8_t*)0x7fff001fed26 = t807;
    *(uint8_t*)0x7fff001fed25 = t808;
    *(uint8_t*)0x7fff001fed24 = t809;
    *(uint8_t*)0x7fff001fed23 = t810;
    *(uint8_t*)0x7fff001fed22 = t811;
    *(uint8_t*)0x7fff001fed21 = t812;
    *(uint64_t*)0x7fff001fed20 = v9471;

    // 0x14073e2c9: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t813;
    *(uint8_t*)0x7fff001fee76 = t814;
    *(uint8_t*)0x7fff001fee75 = t815;
    *(uint8_t*)0x7fff001fee74 = t816;
    *(uint8_t*)0x7fff001fee73 = t817;
    *(uint8_t*)0x7fff001fee72 = t818;
    *(uint8_t*)0x7fff001fee71 = t819;
    *(uint64_t*)0x7fff001fee70 = v9591;

    // 0x14073e374: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t820;
    *(uint8_t*)0x7fff001feece = t821;
    *(uint8_t*)0x7fff001feecd = t822;
    *(uint8_t*)0x7fff001feecc = t823;
    *(uint8_t*)0x7fff001feecb = t824;
    *(uint8_t*)0x7fff001feeca = t825;
    *(uint8_t*)0x7fff001feec9 = t826;
    *(uint64_t*)0x7fff001feec8 = v9834;

    // 0x14073e3a8: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v9882;

    // 0x14073e3f3: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t827;
    *(uint8_t*)0x7fff001fed2e = t828;
    *(uint8_t*)0x7fff001fed2d = t829;
    *(uint8_t*)0x7fff001fed2c = t830;
    *(uint8_t*)0x7fff001fed2b = t831;
    *(uint8_t*)0x7fff001fed2a = t832;
    *(uint8_t*)0x7fff001fed29 = t833;
    *(uint64_t*)0x7fff001fed28 = v9954;

    // 0x14073e407: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t834;
    *(uint8_t*)0x7fff001fed1e = t835;
    *(uint8_t*)0x7fff001fed1d = t836;
    *(uint8_t*)0x7fff001fed1c = t837;
    *(uint8_t*)0x7fff001fed1b = t838;
    *(uint8_t*)0x7fff001fed1a = t839;
    *(uint8_t*)0x7fff001fed19 = t840;
    *(uint64_t*)0x7fff001fed18 = v9946;

    // 0x14073e412: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t841;
    *(uint8_t*)0x7fff001fedbe = t842;
    *(uint8_t*)0x7fff001fedbd = t843;
    *(uint8_t*)0x7fff001fedbc = t844;
    *(uint8_t*)0x7fff001fedbb = t845;
    *(uint8_t*)0x7fff001fedba = t846;
    *(uint8_t*)0x7fff001fedb9 = t847;
    *(uint64_t*)0x7fff001fedb8 = v9984;

    // 0x14073e423: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t848;
    *(uint8_t*)0x7fff001fed16 = t849;
    *(uint8_t*)0x7fff001fed15 = t850;
    *(uint8_t*)0x7fff001fed14 = t851;
    *(uint8_t*)0x7fff001fed13 = t852;
    *(uint8_t*)0x7fff001fed12 = t853;
    *(uint8_t*)0x7fff001fed11 = t854;
    *(uint64_t*)0x7fff001fed10 = v10009;

    // 0x14073e454: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t855;
    *(uint8_t*)0x7fff001fef2e = t856;
    *(uint8_t*)0x7fff001fef2d = t857;
    *(uint8_t*)0x7fff001fef2c = t858;
    *(uint8_t*)0x7fff001fef2b = t859;
    *(uint8_t*)0x7fff001fef2a = t860;
    *(uint8_t*)0x7fff001fef29 = t861;
    *(uint64_t*)0x7fff001fef28 = v10088;

    // 0x14073e4c2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10169;

    // 0x14073e4de: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10196;

    // 0x14073e583: mov qword ptr [rbx + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v10473;

    // 0x14073e5f2: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t862;
    *(uint8_t*)0x7fff001fef96 = t863;
    *(uint8_t*)0x7fff001fef95 = t864;
    *(uint8_t*)0x7fff001fef94 = t865;
    *(uint8_t*)0x7fff001fef93 = t866;
    *(uint8_t*)0x7fff001fef92 = t867;
    *(uint8_t*)0x7fff001fef91 = t868;
    *(uint64_t*)0x7fff001fef90 = v10594;

    // 0x14073e639: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t869;
    *(uint8_t*)0x7fff001fef9e = t870;
    *(uint8_t*)0x7fff001fef9d = t871;
    *(uint8_t*)0x7fff001fef9c = t872;
    *(uint8_t*)0x7fff001fef9b = t873;
    *(uint8_t*)0x7fff001fef9a = t874;
    *(uint8_t*)0x7fff001fef99 = t875;
    *(uint64_t*)0x7fff001fef98 = v10679;

    // 0x14073e691: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10755;

    // 0x14073e698: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10770;

    // 0x14073e6ad: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10799;

    // 0x14073e734: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t876;
    *(uint8_t*)0x7fff001fefb6 = t877;
    *(uint8_t*)0x7fff001fefb5 = t878;
    *(uint8_t*)0x7fff001fefb4 = t879;
    *(uint8_t*)0x7fff001fefb3 = t880;
    *(uint8_t*)0x7fff001fefb2 = t881;
    *(uint8_t*)0x7fff001fefb1 = t882;
    *(uint64_t*)0x7fff001fefb0 = v11032;

    // 0x14073e7c3: mov ebx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t750;

    // 0x14073e7da: mov eax, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t732;

    // 0x14073e7fa: lea eax, [r8 + r13]
    *(bytes<0>*)<sym> = t883;

    // 0x14073e82f: mov edi, r11d
    *(bytes<0>*)<sym> = t884;

    // 0x14073e84d: add r8d, eax
    *(bytes<0>*)<sym> = t885;

    // 0x14073e86a: mov edx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t790;

    // 0x14073e937: mov eax, r8d
    *(bytes<0>*)<sym> = t886;

    // 0x14073e966: mov dword ptr [r9 + 0x199], ecx
    *(uint32_t*)0x7fff001fefd9 = 0x919f73db;

    // 0x14073e971: mov word ptr [r9 + 0x19d], cx
    *(uint16_t*)0x7fff001fefdd = 0x8054;

    // 0x14073e9b1: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x835d5f9b;

    // 0x14073ea51: mov dword ptr [r9 + 0x1a1], r10d
    *(uint32_t*)0x7fff001fefe1 = 0x47014a5c;

    // 0x14073ea5c: mov word ptr [r9 + 0x1a5], r10w
    *(uint16_t*)0x7fff001fefe5 = 0xb58d;

    // 0x14073ea89: mov dword ptr [r9 + 0x1a9], edi
    *(uint32_t*)0x7fff001fefe9 = 0x3c835d5f;

    // 0x14073ea94: mov word ptr [r9 + 0x1ad], di
    *(uint16_t*)0x7fff001fefed = 0xac4c;

    // 0x14073eb58: mov byte ptr [r9 + 0x1b0], al
    *(uint8_t*)0x7fff001feff0 = 0x58;

    // 0x141a87620: push rbp
    *(uint8_t*)0x7fff001fee37 = t887;
    *(uint8_t*)0x7fff001fee36 = t888;
    *(uint8_t*)0x7fff001fee35 = t889;
    *(uint8_t*)0x7fff001fee34 = t890;
    *(uint8_t*)0x7fff001fee33 = t891;
    *(uint8_t*)0x7fff001fee32 = t892;
    *(uint8_t*)0x7fff001fee31 = t893;
    *(uint64_t*)0x7fff001fee30 = v12356;

    // 0x141a8765a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xedd6e3b515162f0b;

    // 0x141a87660: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141a8766f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xedd6e3b515162f0c;

    // 0x141a87678: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12431;

    // 0x141a876a0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t894;
    *(uint8_t*)0x7fff001fedb6 = t895;
    *(uint8_t*)0x7fff001fedb5 = t896;
    *(uint8_t*)0x7fff001fedb4 = t897;
    *(uint8_t*)0x7fff001fedb3 = t898;
    *(uint8_t*)0x7fff001fedb2 = t899;
    *(uint8_t*)0x7fff001fedb1 = t900;
    *(uint64_t*)0x7fff001fedb0 = v12385;

    // 0x141a876a7: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t901;
    *(uint8_t*)0x7fff001fee26 = t902;
    *(uint8_t*)0x7fff001fee25 = t903;
    *(uint8_t*)0x7fff001fee24 = t904;
    *(uint8_t*)0x7fff001fee23 = t905;
    *(uint8_t*)0x7fff001fee22 = t906;
    *(uint8_t*)0x7fff001fee21 = t907;
    *(uint64_t*)0x7fff001fee20 = v12499;

    // 0x141a876c4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe3a27d21cb8ae88a;

    // 0x141a876ca: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v12544;

    // 0x141a876d5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12566;

    // 0x141a876f3: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t908;
    *(uint8_t*)0x7fff001fee06 = t909;
    *(uint8_t*)0x7fff001fee05 = t910;
    *(uint8_t*)0x7fff001fee04 = t911;
    *(uint8_t*)0x7fff001fee03 = t912;
    *(uint8_t*)0x7fff001fee02 = t913;
    *(uint8_t*)0x7fff001fee01 = t914;
    *(uint64_t*)0x7fff001fee00 = v12609;

    // 0x141a87767: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf3 = 0x83;
    *(uint8_t*)0x7fff001fedf2 = 0x5d;
    *(uint8_t*)0x7fff001fedf1 = 0x5f;
    *(uint64_t*)0x7fff001fedf0 = v12387;

    // 0x141a87780: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12792;

    // 0x141a87795: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v12704;

    // 0x141a877c4: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v12696;

    // 0x141a877d5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12904;

    // 0x141a877d9: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141a8781b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3ec2f2421f1ec3d;

    // 0x141a87821: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v13005;

    // 0x141a87825: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141a8785c: mov ecx, eax
    *(bytes<0>*)<sym> = t915;

    // 0x141a87884: mov ecx, eax
    *(bytes<0>*)<sym> = t916;

    // 0x141a878aa: cmp rbx, rax
    *(bytes<0>*)<sym> = t917;

    // 0x141a878b1: mov dword ptr [rbp - 0x88], r15d
    *(uint32_t*)0x7fff001feda8 = t918;

    // 0x141a878c2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t919;
    *(uint8_t*)0x7fff001fede6 = t920;
    *(uint8_t*)0x7fff001fede5 = t921;
    *(uint8_t*)0x7fff001fede4 = t922;
    *(uint8_t*)0x7fff001fede3 = t923;
    *(uint8_t*)0x7fff001fede2 = t924;
    *(uint8_t*)0x7fff001fede1 = t925;
    *(uint64_t*)0x7fff001fede0 = v13028;

    // 0x141a878df: mov ecx, eax
    *(bytes<0>*)<sym> = t926;

    // 0x141a878eb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t927;
    *(uint8_t*)0x7fff001fed2e = t928;
    *(uint8_t*)0x7fff001fed2d = t929;
    *(uint8_t*)0x7fff001fed2c = t930;
    *(uint8_t*)0x7fff001fed2b = t931;
    *(uint8_t*)0x7fff001fed2a = t932;
    *(uint8_t*)0x7fff001fed29 = t933;
    *(uint64_t*)0x7fff001fed28 = v13160;

    // 0x141a87902: cmp r10, rax
    *(bytes<0>*)<sym> = t934;

    // 0x141a87909: mov dword ptr [rbp - 0x84], r13d
    *(uint8_t*)0x7fff001fedac = t935;
    *(uint32_t*)0x7fff001fedac = t936;

    // 0x141a87933: mov ecx, eax
    *(bytes<0>*)<sym> = t937;

    // 0x141a8794f: cmp r10, rax
    *(bytes<0>*)<sym> = t938;

    // 0x141a87956: mov dword ptr [rbp - 0x8c], r14d
    *(uint8_t*)0x7fff001feda4 = t939;
    *(uint32_t*)0x7fff001feda4 = t940;

    // 0x141a879d2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x26c03dad0ffdaa31;

    // 0x141a879da: mov dword ptr [rbp - 0x94], ecx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141a879ea: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v13388;

    // 0x141a87a1a: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v13485;

    // 0x141a87a30: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfc47973c7704f9f1;

    // 0x141a87a39: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141a87a7a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x90110302daf89a2d;

    // 0x141a87a82: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141a87a8f: mov ecx, r14d
    *(bytes<0>*)<sym> = t940;

    // 0x141a87a92: and ecx, r13d
    *(bytes<0>*)<sym> = t941;

    // 0x141a87afc: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v13893;

    // 0x141a87b10: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v13916;

    // 0x141a87b1b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v13935;

    // 0x141a87b27: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t942;
    *(uint8_t*)0x7fff001fed46 = t943;
    *(uint8_t*)0x7fff001fed45 = t944;
    *(uint8_t*)0x7fff001fed44 = t945;
    *(uint8_t*)0x7fff001fed43 = t946;
    *(uint8_t*)0x7fff001fed42 = t947;
    *(uint8_t*)0x7fff001fed41 = t948;
    *(uint64_t*)0x7fff001fed40 = v13948;

    // 0x141a87b33: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t949;
    *(uint8_t*)0x7fff001fed36 = t950;
    *(uint8_t*)0x7fff001fed35 = t951;
    *(uint8_t*)0x7fff001fed34 = t952;
    *(uint8_t*)0x7fff001fed33 = t953;
    *(uint8_t*)0x7fff001fed32 = t954;
    *(uint8_t*)0x7fff001fed31 = t955;
    *(uint64_t*)0x7fff001fed30 = v13961;

    // 0x141a87b3f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13974;

    // 0x141a87b5b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t956;
    *(uint8_t*)0x7fff001fed06 = t957;
    *(uint8_t*)0x7fff001fed05 = t958;
    *(uint8_t*)0x7fff001fed04 = t959;
    *(uint8_t*)0x7fff001fed03 = t960;
    *(uint8_t*)0x7fff001fed02 = t961;
    *(uint8_t*)0x7fff001fed01 = t962;
    *(uint64_t*)0x7fff001fed00 = v13991;

    // 0x141a87b6a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t963;
    *(uint8_t*)0x7fff001fed26 = t964;
    *(uint8_t*)0x7fff001fed25 = t965;
    *(uint8_t*)0x7fff001fed24 = t966;
    *(uint8_t*)0x7fff001fed23 = t967;
    *(uint8_t*)0x7fff001fed22 = t968;
    *(uint8_t*)0x7fff001fed21 = t969;
    *(uint64_t*)0x7fff001fed20 = v14004;

    // 0x141a87b79: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t970;
    *(uint8_t*)0x7fff001fecf6 = t971;
    *(uint8_t*)0x7fff001fecf5 = t972;
    *(uint8_t*)0x7fff001fecf4 = t973;
    *(uint8_t*)0x7fff001fecf3 = t974;
    *(uint8_t*)0x7fff001fecf2 = t975;
    *(uint8_t*)0x7fff001fecf1 = t976;
    *(uint64_t*)0x7fff001fecf0 = v14017;

    // 0x141a87b90: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t977;
    *(uint8_t*)0x7fff001fecee = t978;
    *(uint8_t*)0x7fff001feced = t979;
    *(uint8_t*)0x7fff001fecec = t980;
    *(uint8_t*)0x7fff001feceb = t981;
    *(uint8_t*)0x7fff001fecea = t982;
    *(uint8_t*)0x7fff001fece9 = t983;
    *(uint64_t*)0x7fff001fece8 = v14032;

    // 0x141a87b9f: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v14045;

    // 0x141a87bae: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v14058;

    // 0x141a87bd0: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v14077;

    // 0x141a87be9: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v14094;

    // 0x141a87bf4: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v14107;

    // 0x141a87c28: cmp rsi, rdx
    *(bytes<0>*)<sym> = t984;

    // 0x141a87c2b: adc eax, r8d
    *(bytes<0>*)<sym> = t985;

    // 0x141a87c6d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t986;
    *(uint8_t*)0x7fff001fedde = t987;
    *(uint8_t*)0x7fff001feddd = t988;
    *(uint8_t*)0x7fff001feddc = t989;
    *(uint8_t*)0x7fff001feddb = t990;
    *(uint8_t*)0x7fff001fedda = t991;
    *(uint8_t*)0x7fff001fedd9 = t992;
    *(uint64_t*)0x7fff001fedd8 = v14244;

    // 0x141a87c7b: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v14271;

    // 0x141a87cbd: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v13989;

    // 0x141a87cd2: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v14367;

    // 0x141a87d03: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v14443;

    // 0x141a87d5e: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v14564;

    // 0x141a87d68: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v14583;

    // 0x141a87dd7: mov ecx, edi
    *(bytes<0>*)<sym> = t993;

    // 0x141a87de3: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v14726;

    // 0x141a87e14: mov ecx, edi
    *(bytes<0>*)<sym> = t994;

    // 0x141a87e53: mov ecx, r13d
    *(bytes<0>*)<sym> = t995;

    // 0x141a87e80: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v14908;

    // 0x141a87e89: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t996;
    *(uint8_t*)0x7fff001fed56 = t997;
    *(uint8_t*)0x7fff001fed55 = t998;
    *(uint8_t*)0x7fff001fed54 = t999;
    *(uint8_t*)0x7fff001fed53 = t1000;
    *(uint8_t*)0x7fff001fed52 = t1001;
    *(uint8_t*)0x7fff001fed51 = t1002;
    *(uint64_t*)0x7fff001fed50 = v14930;

    // 0x141a87eb3: mov ecx, edi
    *(bytes<0>*)<sym> = t1003;

    // 0x141a87ecf: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t1004;
    *(uint8_t*)0x7fff001fed66 = t1005;
    *(uint8_t*)0x7fff001fed65 = t1006;
    *(uint8_t*)0x7fff001fed64 = t1007;
    *(uint8_t*)0x7fff001fed63 = t1008;
    *(uint8_t*)0x7fff001fed62 = t1009;
    *(uint8_t*)0x7fff001fed61 = t1010;
    *(uint64_t*)0x7fff001fed60 = v15013;

    // 0x141a87ede: and ecx, ebx
    *(bytes<0>*)<sym> = t1011;

    // 0x141a87ee4: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v12346;

    // 0x141a87efb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t1012;
    *(uint8_t*)0x7fff001fee06 = t1013;
    *(uint8_t*)0x7fff001fee05 = t1014;
    *(uint8_t*)0x7fff001fee04 = t1015;
    *(uint8_t*)0x7fff001fee03 = t1016;
    *(uint8_t*)0x7fff001fee02 = t1017;
    *(uint8_t*)0x7fff001fee01 = t1018;
    *(uint64_t*)0x7fff001fee00 = v15043;

    // 0x141a87f13: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15088;

    // 0x141a87f4f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v15149;

    // 0x141a87f73: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v15170;

    // 0x141a87f89: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v15198;

    // 0x141a87fef: mov eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t936;

    // 0x141a88007: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15347;

    // 0x141a8802e: mov ecx, r14d
    *(bytes<0>*)<sym> = t1019;

    // 0x141a88034: mov ecx, edx
    *(bytes<0>*)<sym> = t1020;

    // 0x141a88047: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t1021;
    *(uint8_t*)0x7fff001fedc6 = t1022;
    *(uint8_t*)0x7fff001fedc5 = t1023;
    *(uint8_t*)0x7fff001fedc4 = t1024;
    *(uint8_t*)0x7fff001fedc3 = t1025;
    *(uint8_t*)0x7fff001fedc2 = t1026;
    *(uint8_t*)0x7fff001fedc1 = t1027;
    *(uint64_t*)0x7fff001fedc0 = v15424;

    // 0x141a88054: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v15451;

    // 0x141a880a4: mov ecx, r14d
    *(bytes<0>*)<sym> = t1019;

    // 0x141a88112: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1028;
    *(uint8_t*)0x7fff001fedfe = t1029;
    *(uint8_t*)0x7fff001fedfd = t1030;
    *(uint8_t*)0x7fff001fedfc = t1031;
    *(uint8_t*)0x7fff001fedfb = t1032;
    *(uint8_t*)0x7fff001fedfa = t1033;
    *(uint8_t*)0x7fff001fedf9 = t1034;
    *(uint64_t*)0x7fff001fedf8 = v15688;

    // 0x141a88187: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v15686;

    // 0x141a881e1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1035;
    *(uint8_t*)0x7fff001fede6 = t1036;
    *(uint8_t*)0x7fff001fede5 = t1037;
    *(uint8_t*)0x7fff001fede4 = t1038;
    *(uint8_t*)0x7fff001fede3 = t1039;
    *(uint8_t*)0x7fff001fede2 = t1040;
    *(uint8_t*)0x7fff001fede1 = t1041;
    *(uint64_t*)0x7fff001fede0 = v15971;

    // 0x141a88211: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t1042;
    *(uint8_t*)0x7fff001fedbe = t1043;
    *(uint8_t*)0x7fff001fedbd = t1044;
    *(uint8_t*)0x7fff001fedbc = t1045;
    *(uint8_t*)0x7fff001fedbb = t1046;
    *(uint8_t*)0x7fff001fedba = t1047;
    *(uint8_t*)0x7fff001fedb9 = t1048;
    *(uint64_t*)0x7fff001fedb8 = v16049;

    // 0x141a8824a: mov eax, esi
    *(bytes<0>*)<sym> = t1049;

    // 0x141a8824c: or eax, ecx
    *(bytes<0>*)<sym> = t1050;

    // 0x141a8824e: cmp r13, rbx
    *(bytes<0>*)<sym> = t1051;

    // 0x141a88251: adc esi, ecx
    *(bytes<0>*)<sym> = t1052;

    // 0x141a88260: cmp r13, r14
    *(bytes<0>*)<sym> = t1053;

    // 0x141a88263: sbb esi, eax
    *(bytes<0>*)<sym> = t1054;

    // 0x141a88277: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fecb8 = v16183;

    // 0x141a8834c: mov qword ptr [rbx], r12
    *(uint8_t*)0x7fff001fee47 = t1055;
    *(uint8_t*)0x7fff001fee46 = t1056;
    *(uint8_t*)0x7fff001fee45 = t1057;
    *(uint8_t*)0x7fff001fee44 = t1058;
    *(uint8_t*)0x7fff001fee43 = t1059;
    *(uint8_t*)0x7fff001fee42 = t1060;
    *(uint8_t*)0x7fff001fee41 = t1061;
    *(uint64_t*)0x7fff001fee40 = v16395;

    // 0x141a8834f: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t1062;
    *(uint8_t*)0x7fff001fee4e = t1063;
    *(uint8_t*)0x7fff001fee4d = t1064;
    *(uint8_t*)0x7fff001fee4c = t1065;
    *(uint8_t*)0x7fff001fee4b = t1066;
    *(uint8_t*)0x7fff001fee4a = t1067;
    *(uint8_t*)0x7fff001fee49 = t1068;
    *(uint64_t*)0x7fff001fee48 = v15870;

    // 0x141a88357: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1069;
    *(uint8_t*)0x7fff001fee76 = t1070;
    *(uint8_t*)0x7fff001fee75 = t1071;
    *(uint8_t*)0x7fff001fee74 = t1072;
    *(uint8_t*)0x7fff001fee73 = t1073;
    *(uint8_t*)0x7fff001fee72 = t1074;
    *(uint8_t*)0x7fff001fee71 = t1075;
    *(uint64_t*)0x7fff001fee70 = v16419;

    // 0x141a8835f: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t1076;
    *(uint8_t*)0x7fff001fee8e = t1077;
    *(uint8_t*)0x7fff001fee8d = t1078;
    *(uint8_t*)0x7fff001fee8c = t1079;
    *(uint8_t*)0x7fff001fee8b = t1080;
    *(uint8_t*)0x7fff001fee8a = t1081;
    *(uint8_t*)0x7fff001fee89 = t1082;
    *(uint64_t*)0x7fff001fee88 = v16432;

    // 0x141a88363: mov qword ptr [rbx + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t1083;
    *(uint8_t*)0x7fff001fef2e = t1084;
    *(uint8_t*)0x7fff001fef2d = t1085;
    *(uint8_t*)0x7fff001fef2c = t1086;
    *(uint8_t*)0x7fff001fef2b = t1087;
    *(uint8_t*)0x7fff001fef2a = t1088;
    *(uint8_t*)0x7fff001fef29 = t1089;
    *(uint64_t*)0x7fff001fef28 = v16224;

    // 0x141a8836a: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x6;
    *(uint8_t*)0x7fff001fef36 = 0xbb;
    *(uint8_t*)0x7fff001fef35 = 0x3;
    *(uint8_t*)0x7fff001fef34 = 0x43;
    *(uint8_t*)0x7fff001fef33 = 0xeb;
    *(uint8_t*)0x7fff001fef32 = 0xfc;
    *(uint8_t*)0x7fff001fef31 = 0xf;
    *(uint64_t*)0x7fff001fef30 = v16337;

    // 0x141a88371: mov qword ptr [rbx + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t1090;
    *(uint8_t*)0x7fff001fef46 = t1091;
    *(uint8_t*)0x7fff001fef45 = t1092;
    *(uint8_t*)0x7fff001fef44 = t1093;
    *(uint8_t*)0x7fff001fef43 = t1094;
    *(uint8_t*)0x7fff001fef42 = t1095;
    *(uint8_t*)0x7fff001fef41 = t1096;
    *(uint64_t*)0x7fff001fef40 = v16361;

    // 0x141a8838c: and esi, eax
    *(bytes<0>*)<sym> = t1097;

    // 0x141a88398: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1098;
    *(uint8_t*)0x7fff001fefb6 = t1099;
    *(uint8_t*)0x7fff001fefb5 = t1100;
    *(uint8_t*)0x7fff001fefb4 = t1101;
    *(uint8_t*)0x7fff001fefb3 = t1102;
    *(uint8_t*)0x7fff001fefb2 = t1103;
    *(uint8_t*)0x7fff001fefb1 = t1104;
    *(uint64_t*)0x7fff001fefb0 = v16512;

    // 0x141a883c5: mov qword ptr [rbx + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16554;

    // 0x141a883cc: mov qword ptr [rbx + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v16541;

    // 0x141a88453: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x68;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0x67;
    *(uint8_t*)0x7fff001fefdc = 0xbd;
    *(uint8_t*)0x7fff001fefdb = 0xfe;
    *(uint8_t*)0x7fff001fefda = 0x49;
    *(uint8_t*)0x7fff001fefd9 = 0x30;
    *(uint64_t*)0x7fff001fefd8 = v16719;

    // 0x141a88490: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x49;
    *(uint8_t*)0x7fff001fefe1 = 0x20;
    *(uint64_t*)0x7fff001fefe0 = v16776;

    // 0x141a884a8: mov qword ptr [rbx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t1105;
    *(uint8_t*)0x7fff001fefee = t1106;
    *(uint8_t*)0x7fff001fefed = t1107;
    *(uint8_t*)0x7fff001fefec = t1108;
    *(uint8_t*)0x7fff001fefeb = t1109;
    *(uint8_t*)0x7fff001fefea = t1110;
    *(uint8_t*)0x7fff001fefe9 = t1111;
    *(uint64_t*)0x7fff001fefe8 = v16805;

    // 0x1413ec6bd: push rbp
    *(uint8_t*)0x7fff001fee37 = t1112;
    *(uint8_t*)0x7fff001fee36 = t1113;
    *(uint8_t*)0x7fff001fee35 = t1114;
    *(uint8_t*)0x7fff001fee34 = t1115;
    *(uint8_t*)0x7fff001fee33 = t1116;
    *(uint8_t*)0x7fff001fee32 = t1117;
    *(uint8_t*)0x7fff001fee31 = t1118;
    *(uint64_t*)0x7fff001fee30 = v17032;

    // 0x1413ec6e2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9eea3f9a9d435111;

    // 0x1413ec6e5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1413ec6f5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9eea3f9a9d435112;

    // 0x1413ec6fe: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17094;

    // 0x1413ec712: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t1119;
    *(uint8_t*)0x7fff001fee1e = t1120;
    *(uint8_t*)0x7fff001fee1d = t1121;
    *(uint8_t*)0x7fff001fee1c = t1122;
    *(uint8_t*)0x7fff001fee1b = t1123;
    *(uint8_t*)0x7fff001fee1a = t1124;
    *(uint8_t*)0x7fff001fee19 = t1125;
    *(uint64_t*)0x7fff001fee18 = v17115;

    // 0x1413ec74d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1126;
    *(uint8_t*)0x7fff001fee26 = t1127;
    *(uint8_t*)0x7fff001fee25 = t1128;
    *(uint8_t*)0x7fff001fee24 = t1129;
    *(uint8_t*)0x7fff001fee23 = t1130;
    *(uint8_t*)0x7fff001fee22 = t1131;
    *(uint8_t*)0x7fff001fee21 = t1132;
    *(uint64_t*)0x7fff001fee20 = v17174;

    // 0x1413ec754: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t1133;
    *(uint8_t*)0x7fff001fedde = t1134;
    *(uint8_t*)0x7fff001feddd = t1135;
    *(uint8_t*)0x7fff001feddc = t1136;
    *(uint8_t*)0x7fff001feddb = t1137;
    *(uint8_t*)0x7fff001fedda = t1138;
    *(uint8_t*)0x7fff001fedd9 = t1139;
    *(uint64_t*)0x7fff001fedd8 = v17113;

    // 0x1413ec768: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t1140;
    *(uint8_t*)0x7fff001fee06 = t1141;
    *(uint8_t*)0x7fff001fee05 = t1142;
    *(uint8_t*)0x7fff001fee04 = t1143;
    *(uint8_t*)0x7fff001fee03 = t1144;
    *(uint8_t*)0x7fff001fee02 = t1145;
    *(uint8_t*)0x7fff001fee01 = t1146;
    *(uint64_t*)0x7fff001fee00 = v17216;

    // 0x1413ec770: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t1147;
    *(uint8_t*)0x7fff001fed7e = t1148;
    *(uint8_t*)0x7fff001fed7d = t1149;
    *(uint8_t*)0x7fff001fed7c = t1150;
    *(uint8_t*)0x7fff001fed7b = t1151;
    *(uint8_t*)0x7fff001fed7a = t1152;
    *(uint8_t*)0x7fff001fed79 = t1153;
    *(uint64_t*)0x7fff001fed78 = v17235;

    // 0x1413ec780: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t1154;
    *(uint8_t*)0x7fff001fed8e = t1155;
    *(uint8_t*)0x7fff001fed8d = t1156;
    *(uint8_t*)0x7fff001fed8c = t1157;
    *(uint8_t*)0x7fff001fed8b = t1158;
    *(uint8_t*)0x7fff001fed8a = t1159;
    *(uint8_t*)0x7fff001fed89 = t1160;
    *(uint64_t*)0x7fff001fed88 = v17252;

    // 0x1413ec78f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v17265;

    // 0x1413ec79b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v17278;

    // 0x1413ec7aa: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t1161;
    *(uint8_t*)0x7fff001fecc6 = t1162;
    *(uint8_t*)0x7fff001fecc5 = t1163;
    *(uint8_t*)0x7fff001fecc4 = t1164;
    *(uint8_t*)0x7fff001fecc3 = t1165;
    *(uint8_t*)0x7fff001fecc2 = t1166;
    *(uint8_t*)0x7fff001fecc1 = t1167;
    *(uint64_t*)0x7fff001fecc0 = v17291;

    // 0x1413ec7b9: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v17304;

    // 0x1413ec7c8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t1168;
    *(uint8_t*)0x7fff001fed76 = t1169;
    *(uint8_t*)0x7fff001fed75 = t1170;
    *(uint8_t*)0x7fff001fed74 = t1171;
    *(uint8_t*)0x7fff001fed73 = t1172;
    *(uint8_t*)0x7fff001fed72 = t1173;
    *(uint8_t*)0x7fff001fed71 = t1174;
    *(uint64_t*)0x7fff001fed70 = v17317;

    // 0x1413ec7d9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17332;

    // 0x1413ec804: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x68;
    *(uint8_t*)0x7fff001fedd6 = 0x18;
    *(uint8_t*)0x7fff001fedd5 = 0x67;
    *(uint8_t*)0x7fff001fedd4 = 0xbd;
    *(uint8_t*)0x7fff001fedd3 = 0xfe;
    *(uint8_t*)0x7fff001fedd2 = 0x49;
    *(uint8_t*)0x7fff001fedd1 = 0x30;
    *(uint64_t*)0x7fff001fedd0 = v17170;

    // 0x1413ec85e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t1175;
    *(uint8_t*)0x7fff001fecde = t1176;
    *(uint8_t*)0x7fff001fecdd = t1177;
    *(uint8_t*)0x7fff001fecdc = t1178;
    *(uint8_t*)0x7fff001fecdb = t1179;
    *(uint8_t*)0x7fff001fecda = t1180;
    *(uint8_t*)0x7fff001fecd9 = t1181;
    *(uint64_t*)0x7fff001fecd8 = v17491;

    // 0x1413ec872: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xbc;
    *(uint8_t*)0x7fff001fecee = 0x3a;
    *(uint8_t*)0x7fff001feced = 0x8f;
    *(uint8_t*)0x7fff001fecec = 0x7b;
    *(uint8_t*)0x7fff001feceb = 0x94;
    *(uint8_t*)0x7fff001fecea = 0x40;
    *(uint8_t*)0x7fff001fece9 = 0xae;
    *(uint64_t*)0x7fff001fece8 = v17512;

    // 0x1413ec87f: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t1182;
    *(uint8_t*)0x7fff001fecf6 = t1183;
    *(uint8_t*)0x7fff001fecf5 = t1184;
    *(uint8_t*)0x7fff001fecf4 = t1185;
    *(uint8_t*)0x7fff001fecf3 = t1186;
    *(uint8_t*)0x7fff001fecf2 = t1187;
    *(uint8_t*)0x7fff001fecf1 = t1188;
    *(uint64_t*)0x7fff001fecf0 = v17532;

    // 0x1413ec893: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t1189;
    *(uint8_t*)0x7fff001fecfe = t1190;
    *(uint8_t*)0x7fff001fecfd = t1191;
    *(uint8_t*)0x7fff001fecfc = t1192;
    *(uint8_t*)0x7fff001fecfb = t1193;
    *(uint8_t*)0x7fff001fecfa = t1194;
    *(uint8_t*)0x7fff001fecf9 = t1195;
    *(uint64_t*)0x7fff001fecf8 = v17553;

    // 0x1413ec89d: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t1196;
    *(uint8_t*)0x7fff001fed06 = t1197;
    *(uint8_t*)0x7fff001fed05 = t1198;
    *(uint8_t*)0x7fff001fed04 = t1199;
    *(uint8_t*)0x7fff001fed03 = t1200;
    *(uint8_t*)0x7fff001fed02 = t1201;
    *(uint8_t*)0x7fff001fed01 = t1202;
    *(uint64_t*)0x7fff001fed00 = v17572;

    // 0x1413ec8b9: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1413ec8f2: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v17474;

    // 0x1413ec953: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1413ec961: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v17831;

    // 0x1413ec9db: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xc5;
    *(uint8_t*)0x7fff001fecae = 0xfe;
    *(uint8_t*)0x7fff001fecad = 0xdf;
    *(uint8_t*)0x7fff001fecac = 0xa8;
    *(uint8_t*)0x7fff001fecab = 0x7a;
    *(uint8_t*)0x7fff001fecaa = 0xf1;
    *(uint8_t*)0x7fff001feca9 = 0xa3;
    *(uint64_t*)0x7fff001feca8 = v17972;

    // 0x1413eca19: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v17952;

    // 0x1413eca2f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x8;
    *(uint8_t*)0x7fff001fecb6 = 0xa;
    *(uint8_t*)0x7fff001fecb5 = 0xa9;
    *(uint8_t*)0x7fff001fecb4 = 0x3a;
    *(uint8_t*)0x7fff001fecb3 = 0xe4;
    *(uint8_t*)0x7fff001fecb2 = 0xdb;
    *(uint8_t*)0x7fff001fecb1 = 0x54;
    *(uint64_t*)0x7fff001fecb0 = v18074;

    // 0x1413eca3c: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1413eca7f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xa6;
    *(uint8_t*)0x7fff001fecce = 0xf9;
    *(uint8_t*)0x7fff001feccd = 0x34;
    *(uint8_t*)0x7fff001feccc = 0xfb;
    *(uint8_t*)0x7fff001feccb = 0x6;
    *(uint8_t*)0x7fff001fecca = 0x5a;
    *(uint8_t*)0x7fff001fecc9 = 0x95;
    *(uint64_t*)0x7fff001fecc8 = v18167;

    // 0x1413eca8e: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1413eca96: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v18198;

    // 0x1413eca9f: mov dword ptr [rbp - 0x88], r13d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1413ecaf6: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v18306;

    // 0x1413ecb5b: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v17022;

    // 0x1413ecb8b: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x80;
    *(uint8_t*)0x7fff001fed0e = 0x13;
    *(uint8_t*)0x7fff001fed0d = 0x15;
    *(uint8_t*)0x7fff001fed0c = 0x15;
    *(uint8_t*)0x7fff001fed0b = 0xfd;
    *(uint8_t*)0x7fff001fed0a = 0x75;
    *(uint8_t*)0x7fff001fed09 = 0x8b;
    *(uint64_t*)0x7fff001fed08 = v18485;

    // 0x1413ecbbe: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18535;

    // 0x1413ecc53: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v18714;

    // 0x1413ecc98: cmp rcx, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ecd3d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2253f5110efc5177;

    // 0x1413ecd46: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1413ecd59: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18785;

    // 0x1413ecd90: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v18985;

    // 0x1413ecda3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9cc8de19504a6bbd;

    // 0x1413ecde2: mov dword ptr [rbp - 0x70], r14d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1413ecdf5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xadbccdd054b4597d;

    // 0x1413ece19: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v19265;

    // 0x1413ecf57: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ecf98: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1203;
    *(uint8_t*)0x7fff001fed16 = t1204;
    *(uint8_t*)0x7fff001fed15 = t1205;
    *(uint8_t*)0x7fff001fed14 = t1206;
    *(uint8_t*)0x7fff001fed13 = t1207;
    *(uint8_t*)0x7fff001fed12 = t1208;
    *(uint8_t*)0x7fff001fed11 = t1209;
    *(uint64_t*)0x7fff001fed10 = v19714;

    // 0x1413ed022: mov qword ptr [rdi + r13], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x1;
    *(uint8_t*)0x7fff001fec99 = 0xab;
    *(uint64_t*)0x7fff001fec98 = v19822;

    // 0x1413ed033: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xe9;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0xcd;
    *(uint8_t*)0x7fff001fed1c = 0xed;
    *(uint8_t*)0x7fff001fed1b = 0x38;
    *(uint8_t*)0x7fff001fed1a = 0x2;
    *(uint8_t*)0x7fff001fed19 = 0xef;
    *(uint64_t*)0x7fff001fed18 = v19900;

    // 0x1413ed0b7: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v19299;

    // 0x1413ed14f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20225;

    // 0x1413ed1cd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20367;

    // 0x1413ed1f4: cmp r9, rax
    *(bytes<0>*)<sym> = 0xac6461838c480fa5;

    // 0x1413ed23d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaefeb83b65d043fc;

    // 0x1413ed280: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf2435423b292012a;

    // 0x1413ed292: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20598;

    // 0x1413ed317: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xa;
    *(uint8_t*)0x7fff001feda6 = 0xcf;
    *(uint8_t*)0x7fff001feda5 = 0x5;
    *(uint8_t*)0x7fff001feda4 = 0xf5;
    *(uint8_t*)0x7fff001feda3 = 0xea;
    *(uint8_t*)0x7fff001feda2 = 0x97;
    *(uint8_t*)0x7fff001feda1 = 0x37;
    *(uint64_t*)0x7fff001feda0 = v20761;

    // 0x1413ed328: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x9;
    *(uint8_t*)0x7fff001fed46 = 0x76;
    *(uint8_t*)0x7fff001fed45 = 0x1e;
    *(uint8_t*)0x7fff001fed44 = 0xec;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0x7a;
    *(uint8_t*)0x7fff001fed41 = 0xc7;
    *(uint64_t*)0x7fff001fed40 = v20680;

    // 0x1413ed338: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20779;

    // 0x1413ed387: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20901;

    // 0x1413ed392: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x69;
    *(uint8_t*)0x7fff001fed36 = 0x9b;
    *(uint8_t*)0x7fff001fed35 = 0x35;
    *(uint8_t*)0x7fff001fed34 = 0x70;
    *(uint8_t*)0x7fff001fed33 = 0xe9;
    *(uint8_t*)0x7fff001fed32 = 0x80;
    *(uint8_t*)0x7fff001fed31 = 0x1d;
    *(uint64_t*)0x7fff001fed30 = v20892;

    // 0x1413ed3c5: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1413ed3d4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21021;

    // 0x1413ed3e3: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21055;

    // 0x1413ed410: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xe;
    *(uint8_t*)0x7fff001fed2e = 0xc1;
    *(uint8_t*)0x7fff001fed2d = 0xb4;
    *(uint8_t*)0x7fff001fed2c = 0xcd;
    *(uint8_t*)0x7fff001fed2b = 0x9a;
    *(uint8_t*)0x7fff001fed2a = 0xb8;
    *(uint8_t*)0x7fff001fed29 = 0x74;
    *(uint64_t*)0x7fff001fed28 = v21094;

    // 0x1413ed472: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x9;
    *(uint8_t*)0x7fff001fed3e = 0xd2;
    *(uint8_t*)0x7fff001fed3d = 0x3d;
    *(uint8_t*)0x7fff001fed3c = 0xf6;
    *(uint8_t*)0x7fff001fed3b = 0x1a;
    *(uint8_t*)0x7fff001fed3a = 0xb0;
    *(uint8_t*)0x7fff001fed39 = 0x12;
    *(uint64_t*)0x7fff001fed38 = v21208;

    // 0x1413ed4bc: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21301;

    // 0x1413ed4c9: and dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1413ed4d6: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1413ed4e1: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21381;

    // 0x1413ed4f6: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x9b;
    *(uint8_t*)0x7fff001fed96 = 0xbd;
    *(uint8_t*)0x7fff001fed95 = 0x85;
    *(uint8_t*)0x7fff001fed94 = 0x67;
    *(uint8_t*)0x7fff001fed93 = 0x82;
    *(uint8_t*)0x7fff001fed92 = 0xfa;
    *(uint8_t*)0x7fff001fed91 = 0xf5;
    *(uint64_t*)0x7fff001fed90 = v21407;

    // 0x1413ed549: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t1210;
    *(uint8_t*)0x7fff001fedc6 = t1211;
    *(uint8_t*)0x7fff001fedc5 = t1212;
    *(uint8_t*)0x7fff001fedc4 = t1213;
    *(uint8_t*)0x7fff001fedc3 = t1214;
    *(uint8_t*)0x7fff001fedc2 = t1215;
    *(uint8_t*)0x7fff001fedc1 = t1216;
    *(uint64_t*)0x7fff001fedc0 = v21538;

    // 0x1413ed690: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t1217;
    *(uint8_t*)0x7fff001fed9e = t1218;
    *(uint8_t*)0x7fff001fed9d = t1219;
    *(uint8_t*)0x7fff001fed9c = t1220;
    *(uint8_t*)0x7fff001fed9b = t1221;
    *(uint8_t*)0x7fff001fed9a = t1222;
    *(uint8_t*)0x7fff001fed99 = t1223;
    *(uint64_t*)0x7fff001fed98 = v21975;

    // 0x1413ed7a1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1224;
    *(uint8_t*)0x7fff001fedde = t1225;
    *(uint8_t*)0x7fff001feddd = t1226;
    *(uint8_t*)0x7fff001feddc = t1227;
    *(uint8_t*)0x7fff001feddb = t1228;
    *(uint8_t*)0x7fff001fedda = t1229;
    *(uint8_t*)0x7fff001fedd9 = t1230;
    *(uint64_t*)0x7fff001fedd8 = v22323;
```

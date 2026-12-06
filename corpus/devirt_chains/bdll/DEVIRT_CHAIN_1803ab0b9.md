# Devirtualized pseudocode — chain bdll_1803ab0b9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ab0b9` |
| seed | `0xaa32fcc38c59595b` |
| insns_emulated | `3427` |
| expected_insns | `4322` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1302` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 896 |
| raw mem_writes | 5894 |
| stmts after lifting | 2008 |
| constant-only writes before fold | 1034 |
| constant-only writes after fold  | 1034 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 504 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1304
```

## CSE common sub-expressions

```
    t1 = (v3312 - v3310)
    t2 = (v3565 + v3533)
    t3 = (v3625 - v3581)
    t4 = (v3641 + v3581)
    t5 = (v4070 ^ v4066)
    t6 = (v4072 * v4066)
    t7 = (v4083 >> 0x3c)
    t8 = (v4092 >> 0x20)
    t9 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t10 = (v4110 ^ v4108)
   t11 = (v4112 * v4108)
   t12 = (v4123 >> 0x3c)
   t13 = (v4132 >> 0x20)
   t14 = (v4134 >> (zext<64>(extract<7:0>(v4125)) & 0x3f))
   t15 = (v4101 ^ v4079)
   t16 = (v4148 * v4066)
   t17 = (v4141 ^ v4119)
   t18 = (v4159 * v4108)
   t19 = (v4166 ^ v4155)
   t20 = (v4219 ^ v4212)
   t21 = concat(0x0, ((v4233 == 0) ? 0x1 : 0x0))
   t22 = (v4252 ^ v4248)
   t23 = (v4254 * v4248)
   t24 = (v4265 >> 0x3c)
   t25 = (v4274 >> 0x20)
   t26 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t27 = (v4283 ^ v4261)
   t28 = (v4290 * v4248)
   t29 = (v4297 ^ v4155)
   t30 = (v4308 ^ v4301)
   t31 = concat(0x0, ((v4322 == 0) ? 0x1 : 0x0))
   t32 = (v4339 ^ v4337)
   t33 = (v4341 * v4337)
   t34 = (v4352 >> 0x3c)
   t35 = (v4361 >> 0x20)
   t36 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t37 = (v4370 ^ v4348)
   t38 = (v4377 * v4337)
   t39 = (v4384 ^ v4155)
   t40 = (v4395 ^ v4388)
   t41 = concat(0x0, ((v4409 == 0) ? 0x1 : 0x0))
   t42 = (v4317 | v4228)
   t43 = (v4424 | v4404)
   t44 = concat(0x0, ((v4436 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4442)
   t46 = (v4465 ^ v4463)
   t47 = (v4467 * v4463)
   t48 = (v4478 >> 0x3c)
   t49 = (v4487 >> 0x20)
   t50 = (v4489 >> (zext<64>(extract<7:0>(v4480)) & 0x3f))
   t51 = (v4496 ^ v4474)
   t52 = (v4503 * v4463)
   t53 = (v4510 ^ v4155)
   t54 = (v4540 - v4532)
   t55 = (v4550 + v4542)
   t56 = (v4552 * v4450)
   t57 = (v4560 + v4532)
   t58 = (v4846 - v4606)
   t59 = (v4976 - v4606)
   t60 = (v4983 - v4869)
   t61 = (v5003 ^ v4999)
   t62 = (v5005 * v4999)
   t63 = (v5016 >> 0x3c)
   t64 = (v5025 >> 0x20)
   t65 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
   t66 = (v5041 + v4991)
   t67 = (v5034 ^ v5012)
   t68 = (v5051 * v4999)
   t69 = (v5064 ^ v5062)
   t70 = (v5068 * v5062)
   t71 = (v5079 >> 0x3c)
   t72 = (v5088 >> 0x20)
   t73 = (v5090 >> (zext<64>(extract<7:0>(v5081)) & 0x3f))
   t74 = (v5097 ^ v5075)
   t75 = (v5104 * v5062)
   t76 = (v5058 ^ v5111)
   t77 = (v5122 ^ v5115)
   t78 = (v5001 ^ v5131)
   t79 = (v5133 * v5131)
   t80 = (v5144 >> 0x3c)
   t81 = (v5153 >> 0x20)
   t82 = (v5155 >> (zext<64>(extract<7:0>(v5146)) & 0x3f))
   t83 = (v5162 ^ v5140)
   t84 = (v5169 * v5131)
   t85 = (v5176 ^ v5111)
   t86 = (v5189 ^ v5187)
   t87 = (v5191 * v5187)
   t88 = (v5202 >> 0x3c)
   t89 = (v5211 >> 0x20)
   t90 = (v5213 >> (zext<64>(extract<7:0>(v5204)) & 0x3f))
   t91 = (v5227 ^ v5180)
   t92 = (v5229 | v5124)
   t93 = (v5220 ^ v5198)
   t94 = (v5243 * v5187)
   t95 = (v5250 ^ v5111)
   t96 = (v5261 ^ v5254)
   t97 = (v4869 + v5270)
   t98 = (v5285 + v4606)
   t99 = (v5295 - v5287)
  t100 = (v5263 | v5236)
  t101 = (v5333 * v2805)
  t102 = (v5341 ^ v5339)
  t103 = (v5343 * v5339)
  t104 = (v5354 >> 0x3c)
  t105 = (v5363 >> 0x20)
  t106 = (v5365 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
  t107 = (v5372 ^ v5350)
  t108 = (v5379 * v5339)
  t109 = (v5392 ^ v5390)
  t110 = (v5394 * v5390)
  t111 = (v5405 >> 0x3c)
  t112 = (v5414 >> 0x20)
  t113 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
  t114 = (v5423 ^ v5401)
  t115 = (v5430 * v5390)
  t116 = (v5437 ^ v5386)
  t117 = (v5448 ^ v5441)
  t118 = (v5459 ^ v5457)
  t119 = (v5461 * v5457)
  t120 = (v5472 >> 0x3c)
  t121 = (v5481 >> 0x20)
  t122 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
  t123 = (v5490 ^ v5468)
  t124 = (v5497 * v5457)
  t125 = (v5504 ^ v5386)
  t126 = (v5515 ^ v5508)
  t127 = (v5335 ^ v5524)
  t128 = (v5526 * v5524)
  t129 = (v5537 >> 0x3c)
  t130 = (v5546 >> 0x20)
  t131 = (v5548 >> (zext<64>(extract<7:0>(v5539)) & 0x3f))
  t132 = (v5517 | v5450)
  t133 = (v5555 ^ v5533)
  t134 = (v5569 * v5524)
  t135 = (v5576 ^ v5386)
  t136 = (v5587 ^ v5580)
  t137 = (v5589 | v5562)
  t138 = concat(extract<63:8>(v5596), ((v5601 == 1) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v5596), (((v5601 == 1) ? 0x1 : 0x0) | ((v5327 == 1) ? 0x1 : 0x0)))
  t140 = zext<?>(v5613)
  t141 = (v5627 ^ v5625)
  t142 = (v5629 * v5625)
  t143 = (v5640 >> 0x3c)
  t144 = (v5649 >> 0x20)
  t145 = (v5651 >> (zext<64>(extract<7:0>(v5642)) & 0x3f))
  t146 = (v5658 ^ v5636)
  t147 = (v5665 * v5625)
  t148 = (v5672 ^ v5111)
  t149 = (v5683 - v4606)
  t150 = (v5685 - v4869)
  t151 = (v5693 - v5270)
  t152 = (v5717 + v5709)
  t153 = (v5287 + v2792)
  t154 = (v5743 + v5735)
  t155 = (v5791 | v4235)
  t156 = (v5813 * v5815)
  t157 = (v5843 | v5825)
  t158 = (v5845 | v5793)
  t159 = (v5852 | v5859)
  t160 = (v5861 * v5815)
  t161 = (v5872 * v5868)
  t162 = (v5874 + v5817)
  t163 = (v5868 * v5811)
  t164 = (v5890 * v5815)
  t165 = (v5886 + v5892)
  t166 = (v5947 * v5949)
  t167 = (v5949 - v5955)
  t168 = (v5969 | v5976)
  t169 = (v5985 | v5859)
  t170 = (v5987 * v5957)
  t171 = (v5951 - v5955)
  t172 = (v5998 - v5994)
  t173 = (v5994 + v5955)
  t174 = (v6248 | v4856)
  t175 = (v6257 * v6230)
  t176 = -(v6259)
  t177 = (v6230 - v6259)
  t178 = (v6263 + v6289)
  t179 = (v6279 - v6289)
  t180 = (v6332 * v6334)
  t181 = (v6334 - v6198)
  t182 = (v6250 | v6287)
  t183 = (v6348 * v6340)
  t184 = (v6336 - v6198)
  t185 = (v6198 + v6357)
  t186 = (v6361 - v6357)
  t187 = (v6421 & v6408)
  t188 = (v6430 >> 0x23)
  t189 = zext<?>(v6456)
  t190 = (v6457 << 0x23)
  t191 = (v6465 | v6423)
  t192 = (v6479 - v6472)
  t193 = (v6500 | v6355)
  t194 = (v6481 * v6507)
  t195 = (v6514 + v6472)
  t196 = (v6537 | v4411)
  t197 = (v6539 | v5825)
  t198 = (v6553 | v6355)
  t199 = (v6569 * v6567)
  t200 = (v6575 + v6571)
  t201 = (v6577 * v3077)
  t202 = (v6419 - v6075)
  t203 = (v6608 - v6075)
  t204 = (v6651 + v6649)
  t205 = (v6672 * v6653)
  t206 = (v6610 - v6679)
  t207 = (v6683 + v6649)
  t208 = (v6653 - v6679)
  t209 = (v6679 + v6119)
  t210 = (v6699 - v6717)
  t211 = (v6707 + v6717)
  t212 = (v6729 + v6746)
  t213 = (v6773 * v6507)
  t214 = (v6822 * v6670)
  t215 = (v6830 + v6812)
  t216 = -(v6834)
  t217 = (v6842 + v6884)
  t218 = (v6846 - v6884)
  t219 = (v6904 + v6888)
  t220 = (v6929 - v6927)
  t221 = (v6939 + v6931)
  t222 = (v6941 * v6670)
  t223 = (v6927 + v6949)
  t224 = (v6953 + v6955)
  t225 = (v6959 - v6957)
  t226 = (v6969 - v6957)
  t227 = (v6971 + v6629)
  t228 = (v6979 - v6987)
  t229 = (v6999 + v6991)
  t230 = (v5676 - v6953)
  t231 = (v7009 - v6987)
  t232 = (v7039 + v7031)
  t233 = (v7051 + v6949)
  t234 = (v7059 + v6987)
  t235 = (v7083 + v7075)
  t236 = (v7201 * v6670)
  t237 = (v7191 - v7209)
  t238 = (v7221 + v7213)
  t239 = (v7213 - v7231)
  t240 = (v7243 + v7235)
  t241 = (v7235 - v7253)
  t242 = (v7265 + v7257)
  t243 = (v7287 + v7279)
  t244 = (v7309 + v7209)
  t245 = (v7317 + v7231)
  t246 = (v7325 + v7253)
  t247 = (v7357 + v7349)
  t248 = (v7359 + v5770)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2247)
  t306 = extract<55:48>(v2247)
  t307 = extract<47:40>(v2247)
  t308 = extract<39:32>(v2247)
  t309 = extract<31:24>(v2247)
  t310 = extract<23:16>(v2247)
  t311 = extract<15:8>(v2247)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2805)
  t334 = extract<55:48>(v2805)
  t335 = extract<47:40>(v2805)
  t336 = extract<39:32>(v2805)
  t337 = extract<31:24>(v2805)
  t338 = extract<23:16>(v2805)
  t339 = extract<15:8>(v2805)
  t340 = extract<63:56>(v2818)
  t341 = extract<55:48>(v2818)
  t342 = extract<47:40>(v2818)
  t343 = extract<39:32>(v2818)
  t344 = extract<31:24>(v2818)
  t345 = extract<23:16>(v2818)
  t346 = extract<15:8>(v2818)
  t347 = extract<63:56>(v3038)
  t348 = extract<55:48>(v3038)
  t349 = extract<47:40>(v3038)
  t350 = extract<39:32>(v3038)
  t351 = extract<31:24>(v3038)
  t352 = extract<23:16>(v3038)
  t353 = extract<15:8>(v3038)
  t354 = extract<63:56>(v3051)
  t355 = extract<55:48>(v3051)
  t356 = extract<47:40>(v3051)
  t357 = extract<39:32>(v3051)
  t358 = extract<31:24>(v3051)
  t359 = extract<23:16>(v3051)
  t360 = extract<15:8>(v3051)
  t361 = extract<63:56>(v3064)
  t362 = extract<55:48>(v3064)
  t363 = extract<47:40>(v3064)
  t364 = extract<39:32>(v3064)
  t365 = extract<31:24>(v3064)
  t366 = extract<23:16>(v3064)
  t367 = extract<15:8>(v3064)
  t368 = extract<63:56>(v3077)
  t369 = extract<55:48>(v3077)
  t370 = extract<47:40>(v3077)
  t371 = extract<39:32>(v3077)
  t372 = extract<31:24>(v3077)
  t373 = extract<23:16>(v3077)
  t374 = extract<15:8>(v3077)
  t375 = extract<63:56>(v3090)
  t376 = extract<55:48>(v3090)
  t377 = extract<47:40>(v3090)
  t378 = extract<39:32>(v3090)
  t379 = extract<31:24>(v3090)
  t380 = extract<23:16>(v3090)
  t381 = extract<15:8>(v3090)
  t382 = extract<63:56>(v3103)
  t383 = extract<55:48>(v3103)
  t384 = extract<47:40>(v3103)
  t385 = extract<39:32>(v3103)
  t386 = extract<31:24>(v3103)
  t387 = extract<23:16>(v3103)
  t388 = extract<15:8>(v3103)
  t389 = extract<63:56>(v3129)
  t390 = extract<55:48>(v3129)
  t391 = extract<47:40>(v3129)
  t392 = extract<39:32>(v3129)
  t393 = extract<31:24>(v3129)
  t394 = extract<23:16>(v3129)
  t395 = extract<15:8>(v3129)
  t396 = (extract<31:0>(v4440) & 0x1)
  t397 = extract<63:56>(v4443)
  t398 = extract<55:48>(v4443)
  t399 = extract<47:40>(v4443)
  t400 = extract<39:32>(v4443)
  t401 = extract<31:24>(v4442)
  t402 = extract<23:16>(v4442)
  t403 = extract<15:8>(v4442)
  t404 = extract<63:56>(v4514)
  t405 = extract<55:48>(v4514)
  t406 = extract<47:40>(v4514)
  t407 = extract<39:32>(v4514)
  t408 = extract<31:24>(v4514)
  t409 = extract<23:16>(v4514)
  t410 = extract<15:8>(v4514)
  t411 = (((v5601 == 1) ? 0x1 : 0x0) | ((v5327 == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v5612)
  t413 = extract<63:56>(v5770)
  t414 = extract<55:48>(v5770)
  t415 = extract<47:40>(v5770)
  t416 = extract<39:32>(v5770)
  t417 = extract<31:24>(v5770)
  t418 = extract<23:16>(v5770)
  t419 = extract<15:8>(v5770)
  t420 = extract<63:56>(v5793)
  t421 = extract<55:48>(v5793)
  t422 = extract<47:40>(v5793)
  t423 = extract<39:32>(v5793)
  t424 = extract<31:24>(v5793)
  t425 = extract<23:16>(v5793)
  t426 = extract<15:8>(v5793)
  t427 = extract<63:56>(v5778)
  t428 = extract<55:48>(v5778)
  t429 = extract<47:40>(v5778)
  t430 = extract<39:32>(v5778)
  t431 = extract<31:24>(v5778)
  t432 = extract<23:16>(v5778)
  t433 = extract<15:8>(v5778)
  t434 = extract<63:56>(v5915)
  t435 = extract<55:48>(v5915)
  t436 = extract<47:40>(v5915)
  t437 = extract<39:32>(v5915)
  t438 = extract<31:24>(v5915)
  t439 = extract<23:16>(v5915)
  t440 = extract<15:8>(v5915)
  t441 = extract<63:56>(v6026)
  t442 = extract<55:48>(v6026)
  t443 = extract<47:40>(v6026)
  t444 = extract<39:32>(v6026)
  t445 = extract<31:24>(v6026)
  t446 = extract<23:16>(v6026)
  t447 = extract<15:8>(v6026)
  t448 = extract<63:56>(v6313)
  t449 = extract<55:48>(v6313)
  t450 = extract<47:40>(v6313)
  t451 = extract<39:32>(v6313)
  t452 = extract<31:24>(v6313)
  t453 = extract<23:16>(v6313)
  t454 = extract<15:8>(v6313)
  t455 = extract<63:56>(v6389)
  t456 = extract<55:48>(v6389)
  t457 = extract<47:40>(v6389)
  t458 = extract<39:32>(v6389)
  t459 = extract<31:24>(v6389)
  t460 = extract<23:16>(v6389)
  t461 = extract<15:8>(v6389)
  t462 = (extract<31:0>(v6432) + zext<?>(v6450))
  t463 = extract<63:56>(v6518)
  t464 = extract<55:48>(v6518)
  t465 = extract<47:40>(v6518)
  t466 = extract<39:32>(v6518)
  t467 = extract<31:24>(v6518)
  t468 = extract<23:16>(v6518)
  t469 = extract<15:8>(v6518)
  t470 = extract<63:56>(v6585)
  t471 = extract<55:48>(v6585)
  t472 = extract<47:40>(v6585)
  t473 = extract<39:32>(v6585)
  t474 = extract<31:24>(v6585)
  t475 = extract<23:16>(v6585)
  t476 = extract<15:8>(v6585)
  t477 = extract<63:56>(v6750)
  t478 = extract<55:48>(v6750)
  t479 = extract<47:40>(v6750)
  t480 = extract<39:32>(v6750)
  t481 = extract<31:24>(v6750)
  t482 = extract<23:16>(v6750)
  t483 = extract<15:8>(v6750)
  t484 = extract<63:56>(v6785)
  t485 = extract<55:48>(v6785)
  t486 = extract<47:40>(v6785)
  t487 = extract<39:32>(v6785)
  t488 = extract<31:24>(v6785)
  t489 = extract<23:16>(v6785)
  t490 = extract<15:8>(v6785)
  t491 = extract<63:56>(v6908)
  t492 = extract<55:48>(v6908)
  t493 = extract<47:40>(v6908)
  t494 = extract<39:32>(v6908)
  t495 = extract<31:24>(v6908)
  t496 = extract<23:16>(v6908)
  t497 = extract<15:8>(v6908)
  t498 = extract<63:56>(v7099)
  t499 = extract<55:48>(v7099)
  t500 = extract<47:40>(v7099)
  t501 = extract<39:32>(v7099)
  t502 = extract<31:24>(v7099)
  t503 = extract<23:16>(v7099)
  t504 = extract<15:8>(v7099)
  t505 = extract<7:0>(v7455)
  t506 = (0x2 * extract<7:0>(v7455))
  t507 = (0x3 * extract<7:0>(v7455))
  t508 = (0x4 * extract<7:0>(v7455))
  t509 = (0x5 * extract<7:0>(v7455))
  t510 = (0x6 * extract<7:0>(v7455))
  t511 = (0x7 * extract<7:0>(v7455))
  t512 = (0x8 * extract<7:0>(v7455))
  t513 = (0x9 * extract<7:0>(v7455))
  t514 = (0xa * extract<7:0>(v7455))
  t515 = (0xb * extract<7:0>(v7455))
  t516 = (0xc * extract<7:0>(v7455))
  t517 = (0xd * extract<7:0>(v7455))
  t518 = (0xe * extract<7:0>(v7455))
  t519 = (0xf * extract<7:0>(v7455))
  t520 = (0x10 * extract<7:0>(v7455))
  t521 = (0x11 * extract<7:0>(v7455))
  t522 = (0x12 * extract<7:0>(v7455))
  t523 = (0x13 * extract<7:0>(v7455))
  t524 = (0x14 * extract<7:0>(v7455))
  t525 = (0x15 * extract<7:0>(v7455))
  t526 = (0x16 * extract<7:0>(v7455))
  t527 = (0x17 * extract<7:0>(v7455))
  t528 = (0x18 * extract<7:0>(v7455))
  t529 = (0x19 * extract<7:0>(v7455))
  t530 = (0x1a * extract<7:0>(v7455))
  t531 = (0x1b * extract<7:0>(v7455))
  t532 = (0x1c * extract<7:0>(v7455))
  t533 = (0x1d * extract<7:0>(v7455))
  t534 = (0x1e * extract<7:0>(v7455))
  t535 = (0x1f * extract<7:0>(v7455))
  t536 = (0x20 * extract<7:0>(v7455))
  t537 = (0x21 * extract<7:0>(v7455))
  t538 = (0x22 * extract<7:0>(v7455))
  t539 = (0x23 * extract<7:0>(v7455))
  t540 = (0x24 * extract<7:0>(v7455))
  t541 = (0x25 * extract<7:0>(v7455))
  t542 = (0x26 * extract<7:0>(v7455))
  t543 = (0x27 * extract<7:0>(v7455))
  t544 = (0x28 * extract<7:0>(v7455))
  t545 = (0x29 * extract<7:0>(v7455))
  t546 = (0x2a * extract<7:0>(v7455))
  t547 = (0x2b * extract<7:0>(v7455))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809e39c5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18100c688: mov rbp, rsp
    rbp = v2770;

    // 0x18100c692: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18100c69d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18100c6a6: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18100c6b2: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18100c6d9: mov r9, rdx
    r9 = v2859;

    // 0x18100c6f8: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18100c727: mov rsi, rdx
    rsi = v2949;

    // 0x18100c73a: mov rsi, rax
    rsi = v2934;

    // 0x18100c73d: or rsi, r9
    rsi = v2861;

    // 0x18100c740: imul rdi, rsi
    rdi = v2969;

    // 0x18100c764: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18100c770: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18100c77c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18100c788: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18100c797: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18100c7a6: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x18100c7b5: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18100c7c4: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18100c7d3: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x18100c827: mov rbx, rdi
    rbx = v3202;

    // 0x18100c82a: xor rbx, r11
    rbx = v3204;

    // 0x18100c831: mov rcx, rbx
    rcx = v3215;

    // 0x18100c838: mov rsi, rbx
    rsi = v3215;

    // 0x18100c84f: mov r14, rdi
    r14 = v3202;

    // 0x18100c852: xor r14, rbx
    r14 = v3251;

    // 0x18100c859: mov rcx, r14
    rcx = v3262;

    // 0x18100c860: mov r15, r14
    r15 = v3262;

    // 0x18100c875: imul r10, r8
    r10 = v3194;

    // 0x18100c880: mov rbx, r13
    rbx = v3090;

    // 0x18100c883: sub rbx, r11
    rbx = t1;

    // 0x18100c8ae: mov r12, rdi
    r12 = v3202;

    // 0x18100c8b1: xor r12, r15
    r12 = v3348;

    // 0x18100c8b8: mov rcx, r12
    rcx = v3370;

    // 0x18100c8bf: mov r13, r12
    r13 = v3370;

    // 0x18100c8f8: mov r15, rdi
    r15 = v3202;

    // 0x18100c8fb: xor r15, r14
    r15 = v3445;

    // 0x18100c902: mov rcx, r15
    rcx = v3456;

    // 0x18100c909: mov r12, r15
    r12 = v3456;

    // 0x18100c93b: imul r14, rbx
    r14 = v3314;

    // 0x18100c94f: mov r8, qword ptr [rbp - 0x28]
    r8 = v2904;

    // 0x18100c959: add r11, r14
    r11 = t2;

    // 0x18100c95c: imul r11, qword ptr [rbp - 8]
    r11 = v3573;

    // 0x18100c96d: mov r13, qword ptr [rbp - 0x40]
    r13 = v2831;

    // 0x18100c987: sub rcx, r11
    rcx = t3;

    // 0x18100c98a: add r9, r11
    r9 = t4;

    // 0x18100c991: add r9, rcx
    r9 = v3657;

    // 0x18100c9ac: mov r10, rax
    r10 = v3679;

    // 0x18100c9af: mov r8, rax
    r8 = v3679;

    // 0x18100c9b2: xor r10, rdx
    r10 = v3681;

    // 0x18100c9b9: mov rcx, r10
    rcx = v3694;

    // 0x18100c9c0: mov r9, r10
    r9 = v3694;

    // 0x18100c9d4: mov rbx, rax
    rbx = v3679;

    // 0x18100c9d7: xor rbx, r11
    rbx = v3723;

    // 0x18100c9de: mov rcx, rbx
    rcx = v3734;

    // 0x18100c9e5: mov rax, rbx
    rax = v3734;

    // 0x18100ca07: mov r11, r8
    r11 = v3685;

    // 0x18100ca0a: xor r11, r10
    r11 = v3785;

    // 0x18100ca11: mov rcx, r11
    rcx = v3796;

    // 0x18100ca18: mov rdx, r11
    rdx = v3796;

    // 0x18100ca36: mov r11, r8
    r11 = v3685;

    // 0x18100ca3d: xor r11, r10
    r11 = v3843;

    // 0x18100ca44: mov rcx, r11
    rcx = v3865;

    // 0x18100ca4b: mov rbx, r11
    rbx = v3865;

    // 0x18100caa2: mov r11, r8
    r11 = v3685;

    // 0x18100caa5: xor r11, r10
    r11 = v3974;

    // 0x18100caac: mov rcx, r11
    rcx = v3985;

    // 0x18100cab3: mov r14, r11
    r14 = v3985;

    // 0x18100cade: mov r8, rax
    r8 = v4046;

    // 0x18100caf2: mov rax, qword ptr [rbp - 0x78]
    rax = v3051;

    // 0x18100caf6: mov r10, rax
    r10 = v4068;

    // 0x18100caf9: xor r10, r9
    r10 = t5;

    // 0x18100cafc: imul r10, r9
    r10 = t6;

    // 0x18100cb00: mov rcx, r10
    rcx = v4079;

    // 0x18100cb03: shr rcx, 0x3c
    rcx = t7;

    // 0x18100cb07: mov r11, r10
    r11 = v4079;

    // 0x18100cb0a: shr r11, 0x20
    r11 = t8;

    // 0x18100cb0e: shr r11, cl
    r11 = t9;

    // 0x18100cb1b: mov r14, rax
    r14 = v4068;

    // 0x18100cb1e: xor r14, rbx
    r14 = t10;

    // 0x18100cb21: imul r14, rbx
    r14 = t11;

    // 0x18100cb25: mov rcx, r14
    rcx = v4119;

    // 0x18100cb28: shr rcx, 0x3c
    rcx = t12;

    // 0x18100cb2c: mov r12, r14
    r12 = v4119;

    // 0x18100cb2f: shr r12, 0x20
    r12 = t13;

    // 0x18100cb33: shr r12, cl
    r12 = t14;

    // 0x18100cb36: xor r11, r10
    r11 = t15;

    // 0x18100cb39: imul r11, r9
    r11 = t16;

    // 0x18100cb3d: xor r12, r14
    r12 = t17;

    // 0x18100cb40: imul r12, rbx
    r12 = t18;

    // 0x18100cb48: mov r15, qword ptr [rbp - 0x18]
    r15 = v2891;

    // 0x18100cb5c: sub r10, rdx
    r10 = v4185;

    // 0x18100cb66: imul r10, rcx
    r10 = v4187;

    // 0x18100cb6a: xor r12, r11
    r12 = t19;

    // 0x18100cb79: xor r9, r12
    r9 = t20;

    // 0x18100cb7c: setne cl
    rcx = t21;

    // 0x18100cb8d: mov r8, rax
    r8 = v4068;

    // 0x18100cb90: mov r14, rax
    r14 = v4068;

    // 0x18100cb93: xor r14, rbx
    r14 = t22;

    // 0x18100cb96: imul r14, rbx
    r14 = t23;

    // 0x18100cb9a: mov rcx, r14
    rcx = v4261;

    // 0x18100cb9d: shr rcx, 0x3c
    rcx = t24;

    // 0x18100cba1: mov r13, r14
    r13 = v4261;

    // 0x18100cba4: shr r13, 0x20
    r13 = t25;

    // 0x18100cba8: shr r13, cl
    r13 = t26;

    // 0x18100cbab: xor r13, r14
    r13 = t27;

    // 0x18100cbae: imul r13, rbx
    r13 = t28;

    // 0x18100cbb2: xor r13, r11
    r13 = t29;

    // 0x18100cbc1: xor rbx, r13
    rbx = t30;

    // 0x18100cbc4: setne al
    rax = t31;

    // 0x18100cbd5: mov rax, r8
    rax = v4250;

    // 0x18100cbd8: xor rax, r14
    rax = t32;

    // 0x18100cbdb: imul rax, r14
    rax = t33;

    // 0x18100cbdf: mov rcx, rax
    rcx = v4348;

    // 0x18100cbe2: shr rcx, 0x3c
    rcx = t34;

    // 0x18100cbe6: mov r13, rax
    r13 = v4348;

    // 0x18100cbe9: shr r13, 0x20
    r13 = t35;

    // 0x18100cbed: shr r13, cl
    r13 = t36;

    // 0x18100cbf0: xor r13, rax
    r13 = t37;

    // 0x18100cbf3: imul r13, r14
    r13 = t38;

    // 0x18100cbf7: xor r13, r11
    r13 = t39;

    // 0x18100cc06: xor rax, r13
    rax = t40;

    // 0x18100cc09: setne cl
    rcx = t41;

    // 0x18100cc10: or rbx, r9
    rbx = t42;

    // 0x18100cc13: or rbx, rax
    rbx = t43;

    // 0x18100cc1b: sete al
    rax = t44;

    // 0x18100cc1e: and eax, r15d
    rax = t45;

    // 0x18100cc21: mov rbx, rax
    rbx = v4443;

    // 0x18100cc32: mov r9, r8
    r9 = v4250;

    // 0x18100cc35: xor r9, rax
    r9 = t46;

    // 0x18100cc38: imul r9, rax
    r9 = t47;

    // 0x18100cc3c: mov rcx, r9
    rcx = v4474;

    // 0x18100cc3f: shr rcx, 0x3c
    rcx = t48;

    // 0x18100cc43: mov r8, r9
    r8 = v4474;

    // 0x18100cc46: shr r8, 0x20
    r8 = t49;

    // 0x18100cc4a: shr r8, cl
    r8 = t50;

    // 0x18100cc4d: xor r8, r9
    r8 = t51;

    // 0x18100cc50: imul r8, rax
    r8 = t52;

    // 0x18100cc54: xor r8, r11
    r8 = t53;

    // 0x18100cc5e: add r10, rdx
    r10 = v4208;

    // 0x18100cc61: mov rax, r8
    rax = v4514;

    // 0x18100cc64: sub rax, r10
    rax = t54;

    // 0x18100cc71: add r15, rax
    r15 = t55;

    // 0x18100cc74: imul r15, rbx
    r15 = t56;

    // 0x18100cc82: mov r8, qword ptr [rbp - 0x70]
    r8 = v3685;

    // 0x18100cc86: mov rdx, r8
    rdx = v4566;

    // 0x18100cc89: xor rdx, rax
    rdx = v4564;

    // 0x18100cc90: mov rcx, rdx
    rcx = v4577;

    // 0x18100cc97: mov r9, rdx
    r9 = v4577;

    // 0x18100cca1: add r15, r10
    r15 = t57;

    // 0x18100ccb5: mov r10, r8
    r10 = v4566;

    // 0x18100ccb8: xor r10, rdx
    r10 = v4625;

    // 0x18100ccbf: mov rcx, r10
    rcx = v4636;

    // 0x18100ccc6: mov rax, r10
    rax = v4636;

    // 0x18100ccf1: mov r11, r8
    r11 = v4566;

    // 0x18100ccf4: xor r11, r10
    r11 = v4692;

    // 0x18100ccfb: mov rcx, r11
    rcx = v4703;

    // 0x18100cd02: mov r9, r11
    r9 = v4703;

    // 0x18100cd20: mov r11, r8
    r11 = v4566;

    // 0x18100cd23: xor r11, r10
    r11 = v4750;

    // 0x18100cd2a: mov rcx, r11
    rcx = v4761;

    // 0x18100cd31: mov r14, r11
    r14 = v4761;

    // 0x18100cd62: mov r8, qword ptr [rbp - 8]
    r8 = v2859;

    // 0x18100cd69: mov r11, qword ptr [rbp - 0x40]
    r11 = v2831;

    // 0x18100cd7a: sub r14, r15
    r14 = t58;

    // 0x18100cd84: imul r14, rdx
    r14 = v4848;

    // 0x18100cd90: mov r9, rdx
    r9 = v4887;

    // 0x18100cda1: xor rdi, rdx
    rdi = v4898;

    // 0x18100cda8: mov rcx, rdi
    rcx = v4907;

    // 0x18100cdaf: mov rax, rdi
    rax = v4907;

    // 0x18100cdb9: mov rcx, r8
    rcx = v4891;

    // 0x18100cdc2: mov r12, r9
    r12 = v4945;

    // 0x18100cdd3: sub rax, r15
    rax = t59;

    // 0x18100cdd6: sub rax, r14
    rax = t60;

    // 0x18100cde3: mov r8, qword ptr [rbp - 0x58]
    r8 = v3129;

    // 0x18100cde7: mov rdi, r8
    rdi = v5001;

    // 0x18100cdea: xor rdi, rsi
    rdi = t61;

    // 0x18100cded: imul rdi, rsi
    rdi = t62;

    // 0x18100cdf1: mov rcx, rdi
    rcx = v5012;

    // 0x18100cdf4: shr rcx, 0x3c
    rcx = t63;

    // 0x18100cdf8: mov rdx, rdi
    rdx = v5012;

    // 0x18100cdfb: shr rdx, 0x20
    rdx = t64;

    // 0x18100cdff: shr rdx, cl
    rdx = t65;

    // 0x18100ce0c: add rbx, rax
    rbx = t66;

    // 0x18100ce0f: xor rdx, rdi
    rdx = t67;

    // 0x18100ce12: imul rdx, rsi
    rdx = t68;

    // 0x18100ce20: mov rsi, r8
    rsi = v5001;

    // 0x18100ce23: mov rdi, r8
    rdi = v5001;

    // 0x18100ce26: xor rsi, rax
    rsi = t69;

    // 0x18100ce29: imul rsi, rax
    rsi = t70;

    // 0x18100ce2d: mov rcx, rsi
    rcx = v5075;

    // 0x18100ce30: shr rcx, 0x3c
    rcx = t71;

    // 0x18100ce34: mov r9, rsi
    r9 = v5075;

    // 0x18100ce37: shr r9, 0x20
    r9 = t72;

    // 0x18100ce3b: shr r9, cl
    r9 = t73;

    // 0x18100ce3e: xor r9, rsi
    r9 = t74;

    // 0x18100ce41: imul r9, rax
    r9 = t75;

    // 0x18100ce45: xor rdx, r9
    rdx = t76;

    // 0x18100ce52: xor rax, rdx
    rax = t77;

    // 0x18100ce5f: xor r8, rsi
    r8 = t78;

    // 0x18100ce62: imul r8, rsi
    r8 = t79;

    // 0x18100ce66: mov rcx, r8
    rcx = v5140;

    // 0x18100ce69: shr rcx, 0x3c
    rcx = t80;

    // 0x18100ce6d: mov rdx, r8
    rdx = v5140;

    // 0x18100ce70: shr rdx, 0x20
    rdx = t81;

    // 0x18100ce74: shr rdx, cl
    rdx = t82;

    // 0x18100ce77: xor rdx, r8
    rdx = t83;

    // 0x18100ce7a: imul rdx, rsi
    rdx = t84;

    // 0x18100ce7e: xor rdx, r9
    rdx = t85;

    // 0x18100ce8b: mov r8, rdi
    r8 = v5066;

    // 0x18100ce8e: xor r8, rsi
    r8 = t86;

    // 0x18100ce91: imul r8, rsi
    r8 = t87;

    // 0x18100ce95: mov rcx, r8
    rcx = v5198;

    // 0x18100ce98: shr rcx, 0x3c
    rcx = t88;

    // 0x18100ce9c: mov r10, r8
    r10 = v5198;

    // 0x18100ce9f: shr r10, 0x20
    r10 = t89;

    // 0x18100cea3: shr r10, cl
    r10 = t90;

    // 0x18100ceb0: xor rcx, rdx
    rcx = t91;

    // 0x18100ceb3: or rcx, rax
    rcx = t92;

    // 0x18100ceb6: xor r10, r8
    r10 = t93;

    // 0x18100ceb9: imul r10, rsi
    r10 = t94;

    // 0x18100cebd: xor r10, r9
    r10 = t95;

    // 0x18100ceca: xor rax, r10
    rax = t96;

    // 0x18100cecd: imul rbx, r12
    rbx = v5043;

    // 0x18100ced1: mov r12, qword ptr [rbp - 0x38]
    r12 = v3604;

    // 0x18100cedb: lea r10, [r14 + rbx]
    r10 = t97;

    // 0x18100cedf: add r10, r15
    r10 = t98;

    // 0x18100ceec: sub r11, r10
    r11 = t99;

    // 0x18100cefa: or rax, rcx
    rax = t100;

    // 0x18100cf0b: imul rsi, qword ptr [rbp - 0x60]
    rsi = t101;

    // 0x18100cf1a: mov r13, rsi
    r13 = v5335;

    // 0x18100cf1d: xor r13, rax
    r13 = t102;

    // 0x18100cf20: imul r13, rax
    r13 = t103;

    // 0x18100cf24: mov rcx, r13
    rcx = v5350;

    // 0x18100cf27: shr rcx, 0x3c
    rcx = t104;

    // 0x18100cf2b: mov rdi, r13
    rdi = v5350;

    // 0x18100cf2e: shr rdi, 0x20
    rdi = t105;

    // 0x18100cf32: shr rdi, cl
    rdi = t106;

    // 0x18100cf35: xor rdi, r13
    rdi = t107;

    // 0x18100cf38: imul rdi, rax
    rdi = t108;

    // 0x18100cf46: mov rax, rsi
    rax = v5335;

    // 0x18100cf49: xor rax, r8
    rax = t109;

    // 0x18100cf4c: imul rax, r8
    rax = t110;

    // 0x18100cf50: mov rcx, rax
    rcx = v5401;

    // 0x18100cf53: shr rcx, 0x3c
    rcx = t111;

    // 0x18100cf57: mov r13, rax
    r13 = v5401;

    // 0x18100cf5a: shr r13, 0x20
    r13 = t112;

    // 0x18100cf5e: shr r13, cl
    r13 = t113;

    // 0x18100cf61: xor r13, rax
    r13 = t114;

    // 0x18100cf64: imul r13, r8
    r13 = t115;

    // 0x18100cf68: xor r13, rdi
    r13 = t116;

    // 0x18100cf75: xor rax, r13
    rax = t117;

    // 0x18100cf82: mov rdx, rsi
    rdx = v5335;

    // 0x18100cf85: xor rdx, r8
    rdx = t118;

    // 0x18100cf88: imul rdx, r8
    rdx = t119;

    // 0x18100cf8c: mov rcx, rdx
    rcx = v5468;

    // 0x18100cf8f: shr rcx, 0x3c
    rcx = t120;

    // 0x18100cf93: mov r13, rdx
    r13 = v5468;

    // 0x18100cf96: shr r13, 0x20
    r13 = t121;

    // 0x18100cf9a: shr r13, cl
    r13 = t122;

    // 0x18100cf9d: xor r13, rdx
    r13 = t123;

    // 0x18100cfa0: imul r13, r8
    r13 = t124;

    // 0x18100cfa4: xor r13, rdi
    r13 = t125;

    // 0x18100cfb1: xor rdx, r13
    rdx = t126;

    // 0x18100cfbe: xor rsi, r8
    rsi = t127;

    // 0x18100cfc1: imul rsi, r8
    rsi = t128;

    // 0x18100cfc5: mov rcx, rsi
    rcx = v5533;

    // 0x18100cfc8: shr rcx, 0x3c
    rcx = t129;

    // 0x18100cfcc: mov r13, rsi
    r13 = v5533;

    // 0x18100cfcf: shr r13, 0x20
    r13 = t130;

    // 0x18100cfd3: shr r13, cl
    r13 = t131;

    // 0x18100cfd6: or rdx, rax
    rdx = t132;

    // 0x18100cfd9: xor r13, rsi
    r13 = t133;

    // 0x18100cfdc: imul r13, r8
    r13 = t134;

    // 0x18100cfe0: xor r13, rdi
    r13 = t135;

    // 0x18100cfed: xor rax, r13
    rax = t136;

    // 0x18100cff0: or rax, rdx
    rax = t137;

    // 0x18100cff3: sete al
    rax = t138;

    // 0x18100cff6: or al, byte ptr [rbp - 0x10]
    rax = t139;

    // 0x18100cff9: movzx eax, al
    rax = t140;

    // 0x18100cfff: mov rsi, rax
    rsi = v5616;

    // 0x18100d00c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3129;

    // 0x18100d010: xor rdx, rax
    rdx = t141;

    // 0x18100d013: imul rdx, rax
    rdx = t142;

    // 0x18100d017: mov rcx, rdx
    rcx = v5636;

    // 0x18100d01a: shr rcx, 0x3c
    rcx = t143;

    // 0x18100d01e: mov r8, rdx
    r8 = v5636;

    // 0x18100d021: shr r8, 0x20
    r8 = t144;

    // 0x18100d025: shr r8, cl
    r8 = t145;

    // 0x18100d028: xor r8, rdx
    r8 = t146;

    // 0x18100d02b: imul r8, rax
    r8 = t147;

    // 0x18100d02f: xor r8, r9
    r8 = t148;

    // 0x18100d032: mov rax, r8
    rax = v5676;

    // 0x18100d035: sub rax, r15
    rax = t149;

    // 0x18100d038: sub rax, r14
    rax = t150;

    // 0x18100d03b: sub rax, rbx
    rax = t151;

    // 0x18100d03e: sub rax, r11
    rax = v5701;

    // 0x18100d04b: add rcx, rax
    rcx = t152;

    // 0x18100d04e: add r10, qword ptr [rbp - 0x98]
    r10 = t153;

    // 0x18100d055: add r10, r11
    r10 = v5727;

    // 0x18100d062: add rax, r10
    rax = t154;

    // 0x18100d065: mov rdi, rsi
    rdi = v5623;

    // 0x18100d070: add rax, rcx
    rax = v5745;

    // 0x18100d073: mov r11, rax
    r11 = v5770;

    // 0x18100d07a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4324;

    // 0x18100d07e: or rsi, qword ptr [rbp - 0x30]
    rsi = t155;

    // 0x18100d094: mov r13, qword ptr [rbp - 0x60]
    r13 = v2805;

    // 0x18100d098: imul rdx, r13
    rdx = t156;

    // 0x18100d09c: mov r10, qword ptr [rbp - 0x18]
    r10 = v4856;

    // 0x18100d0a0: mov r9, r10
    r9 = v5821;

    // 0x18100d0a3: or r9, qword ptr [rbp - 0x90]
    r9 = v5823;

    // 0x18100d0ae: mov rax, qword ptr [rbp - 0x80]
    rax = v4411;

    // 0x18100d0b2: or rax, r9
    rax = t157;

    // 0x18100d0b5: or rax, rsi
    rax = t158;

    // 0x18100d0b8: mov rbx, qword ptr [rbp - 8]
    rbx = v4945;

    // 0x18100d0bc: or rax, rbx
    rax = t159;

    // 0x18100d0bf: imul rax, r13
    rax = t160;

    // 0x18100d0cd: imul rsi, rax
    rsi = t161;

    // 0x18100d0d1: add rsi, rdx
    rsi = t162;

    // 0x18100d0d4: imul rax, rcx
    rax = t163;

    // 0x18100d0e2: imul rcx, r13
    rcx = t164;

    // 0x18100d0e6: add rax, rcx
    rax = t165;

    // 0x18100d0e9: or rdi, qword ptr [rbp - 0x20]
    rdi = v5305;

    // 0x18100d0f1: add rax, rsi
    rax = v5878;

    // 0x18100d0f4: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x18100d10e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2818;

    // 0x18100d115: imul rax, rcx
    rax = t166;

    // 0x18100d119: mov r9, qword ptr [rbp - 0x88]
    r9 = v3090;

    // 0x18100d120: sub rcx, r9
    rcx = t167;

    // 0x18100d123: mov r14, qword ptr [rbp - 0x50]
    r14 = v4195;

    // 0x18100d127: mov rsi, r14
    rsi = v5965;

    // 0x18100d12d: mov r15, qword ptr [rbp - 0x68]
    r15 = v4443;

    // 0x18100d131: or rsi, r15
    rsi = t168;

    // 0x18100d134: mov rdx, rsi
    rdx = v5978;

    // 0x18100d137: or rdx, rbx
    rdx = t169;

    // 0x18100d13a: imul rdx, rcx
    rdx = t170;

    // 0x18100d13e: sub rax, r9
    rax = t171;

    // 0x18100d141: sub rax, rdx
    rax = t172;

    // 0x18100d144: add rdx, r9
    rdx = t173;

    // 0x18100d14b: add rax, rdx
    rax = v6014;

    // 0x18100d15d: mov r11, qword ptr [rbp - 0x40]
    r11 = v2831;

    // 0x18100d1c8: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3685;

    // 0x18100d1cc: sub rcx, rbx
    rcx = v6175;

    // 0x18100d1cf: mov r9, r14
    r9 = v5965;

    // 0x18100d1d2: imul rcx, r14
    rcx = v6184;

    // 0x18100d1d6: add rcx, rbx
    rcx = v6194;

    // 0x18100d1d9: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3116;

    // 0x18100d1e0: sub rbx, r10
    rbx = v6182;

    // 0x18100d1e7: mov rax, qword ptr [rbp - 0xd8]
    rax = v3038;

    // 0x18100d1ee: sub rax, r10
    rax = v6220;

    // 0x18100d1f1: sub rax, r9
    rax = v6222;

    // 0x18100d1f4: sub rbx, r9
    rbx = v6208;

    // 0x18100d1fb: mov r9, r15
    r9 = v5976;

    // 0x18100d1fe: or r9, qword ptr [rbp - 0x18]
    r9 = t174;

    // 0x18100d202: mov r15, r9
    r15 = v6250;

    // 0x18100d205: imul r15, rax
    r15 = t175;

    // 0x18100d209: add r14, r15
    r14 = v6259;

    // 0x18100d20c: sub rbx, r15
    rbx = t176;

    // 0x18100d20f: sub rax, r15
    rax = t177;

    // 0x18100d212: mov r15, qword ptr [rbp - 8]
    r15 = v4945;

    // 0x18100d216: imul rbx, r15
    rbx = v6271;

    // 0x18100d21a: add r14, rbx
    r14 = t178;

    // 0x18100d21d: sub rax, rbx
    rax = t179;

    // 0x18100d224: add rax, r14
    rax = v6293;

    // 0x18100d236: mov r14, qword ptr [rbp - 0x78]
    r14 = v3051;

    // 0x18100d23a: imul rbx, r14
    rbx = t180;

    // 0x18100d23e: sub r14, rcx
    r14 = t181;

    // 0x18100d241: or r9, r15
    r9 = t182;

    // 0x18100d244: mov rax, r15
    rax = v6287;

    // 0x18100d247: imul r9, r14
    r9 = t183;

    // 0x18100d24b: sub rbx, rcx
    rbx = t184;

    // 0x18100d24e: add rcx, r9
    rcx = t185;

    // 0x18100d251: sub rbx, r9
    rbx = t186;

    // 0x18100d258: add rbx, rcx
    rbx = v6369;

    // 0x18100d26d: mov r9, r10
    r9 = v6206;

    // 0x18100d273: mov r15, qword ptr [rbp - 0x88]
    r15 = v3090;

    // 0x18100d27a: lea rbx, [r10 + r15]
    rbx = v6419;

    // 0x18100d27e: and rbx, rcx
    rbx = t187;

    // 0x18100d281: mov rcx, r15
    rcx = v6419;

    // 0x18100d284: shr rcx, 0x23
    rcx = t188;

    // 0x18100d288: mov r14, r10
    r14 = v6206;

    // 0x18100d292: adc r14d, ecx
    r14 = t189;

    // 0x18100d295: shl r14, 0x23
    r14 = t190;

    // 0x18100d299: or r14, rbx
    r14 = t191;

    // 0x18100d29c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3064;

    // 0x18100d2a3: sub rcx, r14
    rcx = t192;

    // 0x18100d2ad: or rsi, rdi
    rsi = v5978;

    // 0x18100d2b0: or rsi, rax
    rsi = t193;

    // 0x18100d2b3: imul rcx, rsi
    rcx = t194;

    // 0x18100d2b7: add rcx, r14
    rcx = t195;

    // 0x18100d2c2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5793;

    // 0x18100d2c6: or rcx, qword ptr [rbp - 0x80]
    rcx = t196;

    // 0x18100d2ca: or rcx, qword ptr [rbp - 0x30]
    rcx = t197;

    // 0x18100d2ce: or rcx, rdi
    rcx = v6546;

    // 0x18100d2d1: or rcx, rax
    rcx = t198;

    // 0x18100d2d4: mov r9, rcx
    r9 = v6560;

    // 0x18100d2e1: imul rcx, r9
    rcx = t199;

    // 0x18100d2ef: add r9, rcx
    r9 = t200;

    // 0x18100d2f2: imul r9, qword ptr [rbp - 0xe8]
    r9 = t201;

    // 0x18100d302: sub r15, rdx
    r15 = t202;

    // 0x18100d305: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x18100d309: sub rdi, rdx
    rdi = t203;

    // 0x18100d32b: mov r11, qword ptr [rbp - 0x90]
    r11 = v2934;

    // 0x18100d33f: mov r14, r15
    r14 = v6600;

    // 0x18100d342: add r14, r9
    r14 = t204;

    // 0x18100d34d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4443;

    // 0x18100d351: or r11, rbx
    r11 = v6670;

    // 0x18100d354: imul r11, r14
    r11 = t205;

    // 0x18100d358: sub rdi, r11
    rdi = t206;

    // 0x18100d35b: add rdi, r9
    rdi = t207;

    // 0x18100d35e: sub r14, r11
    r14 = t208;

    // 0x18100d361: add r11, qword ptr [rbp - 0x28]
    r11 = t209;

    // 0x18100d365: mov r15, qword ptr [rbp - 0x18]
    r15 = v4856;

    // 0x18100d369: imul rdi, r15
    rdi = v6691;

    // 0x18100d36d: sub r14, rdi
    r14 = t210;

    // 0x18100d370: add r11, rdi
    r11 = t211;

    // 0x18100d373: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5904;

    // 0x18100d37a: or rdi, qword ptr [rbp - 8]
    rdi = v4945;

    // 0x18100d37e: imul r14, rdi
    r14 = v6721;

    // 0x18100d382: add r11, r14
    r11 = t212;

    // 0x18100d38d: mov r9, r10
    r9 = v6206;

    // 0x18100d390: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3103;

    // 0x18100d397: sub r10, r9
    r10 = v6771;

    // 0x18100d39a: imul r10, rsi
    r10 = t213;

    // 0x18100d39e: add r10, r9
    r10 = v6781;

    // 0x18100d3a9: sub r13, r9
    r13 = v6138;

    // 0x18100d3ac: imul r13, qword ptr [rbp - 0x50]
    r13 = v6804;

    // 0x18100d3c2: imul rsi, rbx
    rsi = t214;

    // 0x18100d3c6: add rsi, r13
    rsi = t215;

    // 0x18100d3c9: lea rdx, [rsi + r9]
    rdx = v6834;

    // 0x18100d3cd: mov r10, r9
    r10 = v6769;

    // 0x18100d3d0: neg rsi
    rsi = t216;

    // 0x18100d3d3: mov r9, rsi
    r9 = v6846;

    // 0x18100d3d6: sub r9, r10
    r9 = v6854;

    // 0x18100d3e6: add r10, r9
    r10 = v6856;

    // 0x18100d3e9: mov r14, r15
    r14 = v6715;

    // 0x18100d3ec: imul r10, r15
    r10 = v6874;

    // 0x18100d3f0: add rdx, r10
    rdx = t217;

    // 0x18100d3f3: sub rsi, r10
    rsi = t218;

    // 0x18100d3f6: imul rsi, rdi
    rsi = v6896;

    // 0x18100d3fa: add rsi, rdx
    rsi = t219;

    // 0x18100d405: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3930;

    // 0x18100d40c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4514;

    // 0x18100d413: sub rdx, r11
    rdx = t220;

    // 0x18100d420: add rax, rdx
    rax = t221;

    // 0x18100d423: imul rax, rbx
    rax = t222;

    // 0x18100d427: lea rsi, [r11 + rax]
    rsi = t223;

    // 0x18100d42b: mov r9, qword ptr [rbp - 0x98]
    r9 = v2792;

    // 0x18100d432: lea rdi, [rsi + r9]
    rdi = t224;

    // 0x18100d440: sub rdx, rdi
    rdx = t225;

    // 0x18100d443: mov r10, qword ptr [rbp - 0x58]
    r10 = v3129;

    // 0x18100d447: sub r10, rdi
    r10 = t226;

    // 0x18100d44a: add r10, rcx
    r10 = t227;

    // 0x18100d44d: imul rdx, r15
    rdx = v6961;

    // 0x18100d451: sub r10, rdx
    r10 = t228;

    // 0x18100d45e: add rcx, r10
    rcx = t229;

    // 0x18100d461: sub r8, rsi
    r8 = t230;

    // 0x18100d464: mov r10, qword ptr [rbp - 0x20]
    r10 = v5305;

    // 0x18100d46c: sub r8, rdx
    r8 = t231;

    // 0x18100d46f: sub r8, rcx
    r8 = v7023;

    // 0x18100d47c: add rsi, r8
    rsi = t232;

    // 0x18100d47f: mov rdi, r11
    rdi = v6927;

    // 0x18100d485: add rdi, rax
    rdi = t233;

    // 0x18100d488: add rdi, rdx
    rdi = t234;

    // 0x18100d48b: add rdi, rcx
    rdi = v7067;

    // 0x18100d498: add rax, rdi
    rax = t235;

    // 0x18100d49b: mov r15, qword ptr [rbp - 0x10]
    r15 = v5623;

    // 0x18100d4a3: add rax, rsi
    rax = v7085;

    // 0x18100d4c5: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3025;

    // 0x18100d4d3: add rax, rcx
    rax = v7120;

    // 0x18100d4e8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4046;

    // 0x18100d50b: add rcx, rdx
    rcx = v7177;

    // 0x18100d50e: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7179;

    // 0x18100d523: imul rsi, rbx
    rsi = t236;

    // 0x18100d527: sub rdx, rsi
    rdx = t237;

    // 0x18100d534: add rdi, rdx
    rdi = t238;

    // 0x18100d537: imul rdi, r14
    rdi = v7223;

    // 0x18100d53b: sub rdx, rdi
    rdx = t239;

    // 0x18100d548: add r8, rdx
    r8 = t240;

    // 0x18100d54b: imul r8, qword ptr [rbp - 8]
    r8 = v7245;

    // 0x18100d550: sub rdx, r8
    rdx = t241;

    // 0x18100d55d: add r9, rdx
    r9 = t242;

    // 0x18100d564: sub rdx, r9
    rdx = v7257;

    // 0x18100d571: add r10, rdx
    r10 = t243;

    // 0x18100d578: add rax, r11
    rax = v7130;

    // 0x18100d57e: add rax, rsi
    rax = t244;

    // 0x18100d581: add rax, rdi
    rax = t245;

    // 0x18100d584: add rax, r8
    rax = t246;

    // 0x18100d587: add rax, r9
    rax = v7333;

    // 0x18100d58a: add rax, r10
    rax = v7341;

    // 0x18100d597: add rcx, rax
    rcx = t247;

    // 0x18100d59a: add rcx, qword ptr [rbp - 0x38]
    rcx = t248;

    // 0x18100d5a5: pop rbp
    rbp = v2057;

    // 0x1803de727: mov rsp, r12
    rsp = v5923;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5915;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6026;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6313;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6389;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6518;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6585;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6750;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6785;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6908;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803de737: call qword ptr [rip - 0xad93d]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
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
    *(uint8_t*)0x7fff001fee7f = t256;
    *(uint8_t*)0x7fff001fee7e = t257;
    *(uint8_t*)0x7fff001fee7d = t258;
    *(uint8_t*)0x7fff001fee7c = t259;
    *(uint8_t*)0x7fff001fee7b = t260;
    *(uint8_t*)0x7fff001fee7a = t261;
    *(uint8_t*)0x7fff001fee79 = t262;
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
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001feebf = t270;
    *(uint8_t*)0x7fff001feebe = t271;
    *(uint8_t*)0x7fff001feebd = t272;
    *(uint8_t*)0x7fff001feebc = t273;
    *(uint8_t*)0x7fff001feebb = t274;
    *(uint8_t*)0x7fff001feeba = t275;
    *(uint8_t*)0x7fff001feeb9 = t276;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t277;
    *(uint8_t*)0x7fff001feec6 = t278;
    *(uint8_t*)0x7fff001feec5 = t279;
    *(uint8_t*)0x7fff001feec4 = t280;
    *(uint8_t*)0x7fff001feec3 = t281;
    *(uint8_t*)0x7fff001feec2 = t282;
    *(uint8_t*)0x7fff001feec1 = t283;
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
    *(uint8_t*)0x7fff001feee7 = t284;
    *(uint8_t*)0x7fff001feee6 = t285;
    *(uint8_t*)0x7fff001feee5 = t286;
    *(uint8_t*)0x7fff001feee4 = t287;
    *(uint8_t*)0x7fff001feee3 = t288;
    *(uint8_t*)0x7fff001feee2 = t289;
    *(uint8_t*)0x7fff001feee1 = t290;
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
    *(uint8_t*)0x7fff001feeff = t291;
    *(uint8_t*)0x7fff001feefe = t292;
    *(uint8_t*)0x7fff001feefd = t293;
    *(uint8_t*)0x7fff001feefc = t294;
    *(uint8_t*)0x7fff001feefb = t295;
    *(uint8_t*)0x7fff001feefa = t296;
    *(uint8_t*)0x7fff001feef9 = t297;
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
    *(uint8_t*)0x7fff001fef0f = t298;
    *(uint8_t*)0x7fff001fef0e = t299;
    *(uint8_t*)0x7fff001fef0d = t300;
    *(uint8_t*)0x7fff001fef0c = t301;
    *(uint8_t*)0x7fff001fef0b = t302;
    *(uint8_t*)0x7fff001fef0a = t303;
    *(uint8_t*)0x7fff001fef09 = t304;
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
    *(uint8_t*)0x7fff001fef37 = t305;
    *(uint8_t*)0x7fff001fef36 = t306;
    *(uint8_t*)0x7fff001fef35 = t307;
    *(uint8_t*)0x7fff001fef34 = t308;
    *(uint8_t*)0x7fff001fef33 = t309;
    *(uint8_t*)0x7fff001fef32 = t310;
    *(uint8_t*)0x7fff001fef31 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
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
    *(uint8_t*)0x7fff001fef7f = t319;
    *(uint8_t*)0x7fff001fef7e = t320;
    *(uint8_t*)0x7fff001fef7d = t321;
    *(uint8_t*)0x7fff001fef7c = t322;
    *(uint8_t*)0x7fff001fef7b = t323;
    *(uint8_t*)0x7fff001fef7a = t324;
    *(uint8_t*)0x7fff001fef79 = t325;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t326;
    *(uint8_t*)0x7fff001fefbe = t327;
    *(uint8_t*)0x7fff001fefbd = t328;
    *(uint8_t*)0x7fff001fefbc = t329;
    *(uint8_t*)0x7fff001fefbb = t330;
    *(uint8_t*)0x7fff001fefba = t331;
    *(uint8_t*)0x7fff001fefb9 = t332;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ab0d0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809e39d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809e39e7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18100c687: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18100c696: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xee;
    *(uint8_t*)0x7fff001fed9e = 0x4e;
    *(uint8_t*)0x7fff001fed9d = 0x4c;
    *(uint8_t*)0x7fff001fed9c = 0x96;
    *(uint8_t*)0x7fff001fed9b = 0x95;
    *(uint8_t*)0x7fff001fed9a = 0xa6;
    *(uint8_t*)0x7fff001fed99 = 0x63;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x18100c6a2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t333;
    *(uint8_t*)0x7fff001fedd6 = t334;
    *(uint8_t*)0x7fff001fedd5 = t335;
    *(uint8_t*)0x7fff001fedd4 = t336;
    *(uint8_t*)0x7fff001fedd3 = t337;
    *(uint8_t*)0x7fff001fedd2 = t338;
    *(uint8_t*)0x7fff001fedd1 = t339;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x18100c6ab: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t340;
    *(uint8_t*)0x7fff001fed7e = t341;
    *(uint8_t*)0x7fff001fed7d = t342;
    *(uint8_t*)0x7fff001fed7c = t343;
    *(uint8_t*)0x7fff001fed7b = t344;
    *(uint8_t*)0x7fff001fed7a = t345;
    *(uint8_t*)0x7fff001fed79 = t346;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x18100c6d3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3c18e4525e520c8;

    // 0x18100c6dc: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2859;

    // 0x18100c6ed: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x5a7acec9f7f831d6;

    // 0x18100c6f4: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x18100c700: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x18100c710: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x5a7acec9f7f831d5;

    // 0x18100c716: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2934;

    // 0x18100c769: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v3025;

    // 0x18100c775: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t347;
    *(uint8_t*)0x7fff001fed5e = t348;
    *(uint8_t*)0x7fff001fed5d = t349;
    *(uint8_t*)0x7fff001fed5c = t350;
    *(uint8_t*)0x7fff001fed5b = t351;
    *(uint8_t*)0x7fff001fed5a = t352;
    *(uint8_t*)0x7fff001fed59 = t353;
    *(uint64_t*)0x7fff001fed58 = v3038;

    // 0x18100c784: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t354;
    *(uint8_t*)0x7fff001fedbe = t355;
    *(uint8_t*)0x7fff001fedbd = t356;
    *(uint8_t*)0x7fff001fedbc = t357;
    *(uint8_t*)0x7fff001fedbb = t358;
    *(uint8_t*)0x7fff001fedba = t359;
    *(uint8_t*)0x7fff001fedb9 = t360;
    *(uint64_t*)0x7fff001fedb8 = v3051;

    // 0x18100c790: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t361;
    *(uint8_t*)0x7fff001fed56 = t362;
    *(uint8_t*)0x7fff001fed55 = t363;
    *(uint8_t*)0x7fff001fed54 = t364;
    *(uint8_t*)0x7fff001fed53 = t365;
    *(uint8_t*)0x7fff001fed52 = t366;
    *(uint8_t*)0x7fff001fed51 = t367;
    *(uint64_t*)0x7fff001fed50 = v3064;

    // 0x18100c79f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t368;
    *(uint8_t*)0x7fff001fed4e = t369;
    *(uint8_t*)0x7fff001fed4d = t370;
    *(uint8_t*)0x7fff001fed4c = t371;
    *(uint8_t*)0x7fff001fed4b = t372;
    *(uint8_t*)0x7fff001fed4a = t373;
    *(uint8_t*)0x7fff001fed49 = t374;
    *(uint64_t*)0x7fff001fed48 = v3077;

    // 0x18100c7ae: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t375;
    *(uint8_t*)0x7fff001fedae = t376;
    *(uint8_t*)0x7fff001fedad = t377;
    *(uint8_t*)0x7fff001fedac = t378;
    *(uint8_t*)0x7fff001fedab = t379;
    *(uint8_t*)0x7fff001fedaa = t380;
    *(uint8_t*)0x7fff001feda9 = t381;
    *(uint64_t*)0x7fff001feda8 = v3090;

    // 0x18100c7bd: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t382;
    *(uint8_t*)0x7fff001fed46 = t383;
    *(uint8_t*)0x7fff001fed45 = t384;
    *(uint8_t*)0x7fff001fed44 = t385;
    *(uint8_t*)0x7fff001fed43 = t386;
    *(uint8_t*)0x7fff001fed42 = t387;
    *(uint8_t*)0x7fff001fed41 = t388;
    *(uint64_t*)0x7fff001fed40 = v3103;

    // 0x18100c7cc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3116;

    // 0x18100c7db: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t389;
    *(uint8_t*)0x7fff001fedde = t390;
    *(uint8_t*)0x7fff001feddd = t391;
    *(uint8_t*)0x7fff001feddc = t392;
    *(uint8_t*)0x7fff001feddb = t393;
    *(uint8_t*)0x7fff001fedda = t394;
    *(uint8_t*)0x7fff001fedd9 = t395;
    *(uint64_t*)0x7fff001fedd8 = v3129;

    // 0x18100c7e9: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fed2f = 0x94;
    *(uint8_t*)0x7fff001fed2e = 0xdb;
    *(uint8_t*)0x7fff001fed2d = 0x4f;
    *(uint8_t*)0x7fff001fed2c = 0xf0;
    *(uint8_t*)0x7fff001fed2b = 0xe5;
    *(uint8_t*)0x7fff001fed2a = 0x5a;
    *(uint8_t*)0x7fff001fed29 = 0x4a;
    *(uint64_t*)0x7fff001fed28 = v3017;

    // 0x18100c7f7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x94;
    *(uint8_t*)0x7fff001fedf6 = 0x2f;
    *(uint8_t*)0x7fff001fedf5 = 0x59;
    *(uint8_t*)0x7fff001fedf4 = 0x71;
    *(uint8_t*)0x7fff001fedf3 = 0xf9;
    *(uint8_t*)0x7fff001fedf2 = 0xad;
    *(uint8_t*)0x7fff001fedf1 = 0x96;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x18100c896: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100c8a7: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x18100c8dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100c8eb: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x18100c927: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100c932: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x18100c971: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xaaa52b18e4764806;

    // 0x18100c977: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3604;

    // 0x18100ca39: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3685;

    // 0x18100ca7c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x75;
    *(uint8_t*)0x7fff001fed66 = 0xdf;
    *(uint8_t*)0x7fff001fed65 = 0xce;
    *(uint8_t*)0x7fff001fed64 = 0x19;
    *(uint8_t*)0x7fff001fed63 = 0x5d;
    *(uint8_t*)0x7fff001fed62 = 0x61;
    *(uint8_t*)0x7fff001fed61 = 0x76;
    *(uint64_t*)0x7fff001fed60 = v3930;

    // 0x18100cad1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa72e7a64a84310e5;

    // 0x18100cae1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4046;

    // 0x18100cb62: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4195;

    // 0x18100cb7f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4235;

    // 0x18100cbc7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4324;

    // 0x18100cc0c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4411;

    // 0x18100cc1e: and eax, r15d
    *(bytes<0>*)<sym> = t396;

    // 0x18100cc24: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t397;
    *(uint8_t*)0x7fff001fedce = t398;
    *(uint8_t*)0x7fff001fedcd = t399;
    *(uint8_t*)0x7fff001fedcc = t400;
    *(uint8_t*)0x7fff001fedcb = t401;
    *(uint8_t*)0x7fff001fedca = t402;
    *(uint8_t*)0x7fff001fedc9 = t403;
    *(uint64_t*)0x7fff001fedc8 = v4443;

    // 0x18100cc57: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t404;
    *(uint8_t*)0x7fff001fed8e = t405;
    *(uint8_t*)0x7fff001fed8d = t406;
    *(uint8_t*)0x7fff001fed8c = t407;
    *(uint8_t*)0x7fff001fed8b = t408;
    *(uint8_t*)0x7fff001fed8a = t409;
    *(uint8_t*)0x7fff001fed89 = t410;
    *(uint64_t*)0x7fff001fed88 = v4514;

    // 0x18100cd80: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4856;

    // 0x18100cdc5: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4945;

    // 0x18100cef2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5305;

    // 0x18100cff9: movzx eax, al
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x18100d068: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5623;

    // 0x18100d076: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t413;
    *(uint8_t*)0x7fff001fedfe = t414;
    *(uint8_t*)0x7fff001fedfd = t415;
    *(uint8_t*)0x7fff001fedfc = t416;
    *(uint8_t*)0x7fff001fedfb = t417;
    *(uint8_t*)0x7fff001fedfa = t418;
    *(uint8_t*)0x7fff001fedf9 = t419;
    *(uint64_t*)0x7fff001fedf8 = v5770;

    // 0x18100d082: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v5793;

    // 0x18100d0aa: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5825;

    // 0x18100d0fb: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t427;
    *(uint8_t*)0x7fff001fee46 = t428;
    *(uint8_t*)0x7fff001fee45 = t429;
    *(uint8_t*)0x7fff001fee44 = t430;
    *(uint8_t*)0x7fff001fee43 = t431;
    *(uint8_t*)0x7fff001fee42 = t432;
    *(uint8_t*)0x7fff001fee41 = t433;
    *(uint64_t*)0x7fff001fee40 = v5778;

    // 0x18100d0ff: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
    *(uint64_t*)0x7fff001fee48 = v5915;

    // 0x18100d14e: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t441;
    *(uint8_t*)0x7fff001fee7e = t442;
    *(uint8_t*)0x7fff001fee7d = t443;
    *(uint8_t*)0x7fff001fee7c = t444;
    *(uint8_t*)0x7fff001fee7b = t445;
    *(uint8_t*)0x7fff001fee7a = t446;
    *(uint8_t*)0x7fff001fee79 = t447;
    *(uint64_t*)0x7fff001fee78 = v6026;

    // 0x18100d1a7: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x55;
    *(uint8_t*)0x7fff001fee0e = 0x5c;
    *(uint8_t*)0x7fff001fee0d = 0x70;
    *(uint8_t*)0x7fff001fee0c = 0xe;
    *(uint8_t*)0x7fff001fee0b = 0xe7;
    *(uint8_t*)0x7fff001fee0a = 0x4a;
    *(uint8_t*)0x7fff001fee09 = 0x2f;
    *(uint64_t*)0x7fff001fee08 = v6119;

    // 0x18100d227: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t448;
    *(uint8_t*)0x7fff001feebe = t449;
    *(uint8_t*)0x7fff001feebd = t450;
    *(uint8_t*)0x7fff001feebc = t451;
    *(uint8_t*)0x7fff001feebb = t452;
    *(uint8_t*)0x7fff001feeba = t453;
    *(uint8_t*)0x7fff001feeb9 = t454;
    *(uint64_t*)0x7fff001feeb8 = v6313;

    // 0x18100d25b: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t455;
    *(uint8_t*)0x7fff001feec6 = t456;
    *(uint8_t*)0x7fff001feec5 = t457;
    *(uint8_t*)0x7fff001feec4 = t458;
    *(uint8_t*)0x7fff001feec3 = t459;
    *(uint8_t*)0x7fff001feec2 = t460;
    *(uint8_t*)0x7fff001feec1 = t461;
    *(uint64_t*)0x7fff001feec0 = v6389;

    // 0x18100d28f: cmp rbx, r9
    *(bytes<0>*)<sym> = v6423;

    // 0x18100d292: adc r14d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x18100d2a6: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5904;

    // 0x18100d2ba: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t463;
    *(uint8_t*)0x7fff001feefe = t464;
    *(uint8_t*)0x7fff001feefd = t465;
    *(uint8_t*)0x7fff001feefc = t466;
    *(uint8_t*)0x7fff001feefb = t467;
    *(uint8_t*)0x7fff001feefa = t468;
    *(uint8_t*)0x7fff001feef9 = t469;
    *(uint64_t*)0x7fff001feef8 = v6518;

    // 0x18100d2fa: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v6585;

    // 0x18100d385: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t477;
    *(uint8_t*)0x7fff001fef66 = t478;
    *(uint8_t*)0x7fff001fef65 = t479;
    *(uint8_t*)0x7fff001fef64 = t480;
    *(uint8_t*)0x7fff001fef63 = t481;
    *(uint8_t*)0x7fff001fef62 = t482;
    *(uint8_t*)0x7fff001fef61 = t483;
    *(uint64_t*)0x7fff001fef60 = v6750;

    // 0x18100d3a1: mov qword ptr [r12 + 0x138], r10
    *(uint8_t*)0x7fff001fef7f = t484;
    *(uint8_t*)0x7fff001fef7e = t485;
    *(uint8_t*)0x7fff001fef7d = t486;
    *(uint8_t*)0x7fff001fef7c = t487;
    *(uint8_t*)0x7fff001fef7b = t488;
    *(uint8_t*)0x7fff001fef7a = t489;
    *(uint8_t*)0x7fff001fef79 = t490;
    *(uint64_t*)0x7fff001fef78 = v6785;

    // 0x18100d3fd: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
    *(uint64_t*)0x7fff001fefb0 = v6908;

    // 0x18100d4a6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t498;
    *(uint8_t*)0x7fff001fefde = t499;
    *(uint8_t*)0x7fff001fefdd = t500;
    *(uint8_t*)0x7fff001fefdc = t501;
    *(uint8_t*)0x7fff001fefdb = t502;
    *(uint8_t*)0x7fff001fefda = t503;
    *(uint8_t*)0x7fff001fefd9 = t504;
    *(uint64_t*)0x7fff001fefd8 = v7099;

    // 0x18100d4d6: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x47;
    *(uint8_t*)0x7fff001fefe6 = 0xeb;
    *(uint8_t*)0x7fff001fefe5 = 0x2b;
    *(uint8_t*)0x7fff001fefe4 = 0x2b;
    *(uint8_t*)0x7fff001fefe3 = 0xd1;
    *(uint8_t*)0x7fff001fefe2 = 0x2;
    *(uint8_t*)0x7fff001fefe1 = 0x7e;
    *(uint64_t*)0x7fff001fefe0 = v7144;

    // 0x1803de72a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x1803de72f;

    // 0x1803de737: call qword ptr [rip - 0xad93d]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xe7;
    *(uint64_t*)0x7fff001feff8 = 0x1803de73d;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;
```

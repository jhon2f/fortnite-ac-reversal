# Devirtualized pseudocode — chain adll_18221f39f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221f39f` |
| seed | `0x57d6ee5806ca69d4` |
| insns_emulated | `1095` |
| expected_insns | `1004` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 967 |
| raw mem_writes | 1316 |
| stmts after lifting | 2283 |
| constant-only writes before fold | 1099 |
| constant-only writes after fold  | 1099 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 579 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x7633e847d9c14320
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v3556 - v3558)
    t3 = (v3778 + v3785)
    t4 = (v3787 - v3758)
    t5 = (v3803 + v3795)
    t6 = (v3826 + v3832)
    t7 = (v4066 + v3785)
    t8 = (v4073 - v4031)
    t9 = (v4092 - v4060)
   t10 = (v4108 + v4100)
   t11 = -(v4134)
   t12 = (v4126 + v4134)
   t13 = (v4154 + v4146)
   t14 = (v4189 - v4191)
   t15 = (v4193 - v4218)
   t16 = (v4233 + v4225)
   t17 = (v4269 - v4245)
   t18 = (v4285 + v4277)
   t19 = (v4235 - v4245)
   t20 = (v4218 + v4191)
   t21 = (v4303 + v4245)
   t22 = (v4295 - v4319)
   t23 = (v4311 + v4319)
   t24 = (v4404 ^ v4400)
   t25 = (v4406 * v4400)
   t26 = (v4417 >> 0x3c)
   t27 = (v4426 >> 0x20)
   t28 = (v4428 >> (zext<64>(extract<7:0>(v4419)) & 0x3f))
   t29 = (v4435 ^ v4413)
   t30 = (v4454 * v4400)
   t31 = (v4469 ^ v4467)
   t32 = (v4471 * v4467)
   t33 = (v4482 >> 0x3c)
   t34 = (v4491 >> 0x20)
   t35 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t36 = (v4520 ^ v4518)
   t37 = (v4522 * v4518)
   t38 = (v4533 >> 0x3c)
   t39 = (v4542 >> 0x20)
   t40 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
   t41 = (v4500 ^ v4478)
   t42 = (v4558 * v4467)
   t43 = (v4551 ^ v4529)
   t44 = (v4569 * v4518)
   t45 = (v4576 ^ v4565)
   t46 = (v4587 ^ v4580)
   t47 = (v4598 ^ v4596)
   t48 = (v4600 * v4596)
   t49 = (v4611 >> 0x3c)
   t50 = (v4620 >> 0x20)
   t51 = (v4622 >> (zext<64>(extract<7:0>(v4613)) & 0x3f))
   t52 = (v4629 ^ v4607)
   t53 = (v4636 * v4596)
   t54 = (v4643 ^ v4565)
   t55 = (v4654 ^ v4647)
   t56 = (v4678 ^ v4565)
   t57 = (v4698 + v4680)
   t58 = (v4656 | v4589)
   t59 = concat(0x0, ((v4720 == 1) ? 0x1 : 0x0))
   t60 = (v4726 ^ v4724)
   t61 = (v4728 * v4724)
   t62 = (v4739 >> 0x3c)
   t63 = (v4748 >> 0x20)
   t64 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
   t65 = (v4757 ^ v4735)
   t66 = (v4764 * v4724)
   t67 = (v4771 ^ v4565)
   t68 = concat(0x0, ((v4790 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4796)
   t70 = (v4821 ^ v4817)
   t71 = (v4823 * v4817)
   t72 = (v4834 >> 0x3c)
   t73 = (v4843 >> 0x20)
   t74 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
   t75 = (v4852 ^ v4830)
   t76 = (v4868 ^ v4866)
   t77 = (v4870 * v4866)
   t78 = (v4881 >> 0x3c)
   t79 = (v4890 >> 0x20)
   t80 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
   t81 = (v4859 * v4817)
   t82 = (v4899 ^ v4877)
   t83 = (v4910 * v4866)
   t84 = (v4917 ^ v4906)
   t85 = (v4930 ^ v4928)
   t86 = (v4932 * v4928)
   t87 = (v4943 >> 0x3c)
   t88 = (v4952 >> 0x20)
   t89 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
   t90 = (v4968 ^ v4921)
   t91 = (v4961 ^ v4939)
   t92 = (v4977 * v4928)
   t93 = (v4984 ^ v4906)
   t94 = (v4995 ^ v4988)
   t95 = (v4700 * v4804)
   t96 = (v5019 - v5004)
   t97 = (v4997 | v4970)
   t98 = concat(0x0, ((v5051 == 1) ? 0x1 : 0x0))
   t99 = (v5057 ^ v5055)
  t100 = (v5059 * v5055)
  t101 = (v5070 >> 0x3c)
  t102 = (v5079 >> 0x20)
  t103 = (v5081 >> (zext<64>(extract<7:0>(v5072)) & 0x3f))
  t104 = concat(0x0, (((v5051 == 1) ? 0x1 : 0x0) & 0x1))
  t105 = (v5088 ^ v5066)
  t106 = (v5102 * v5055)
  t107 = (v5109 ^ v4906)
  t108 = concat(0x0, ((v5135 == 1) ? 0x1 : 0x0))
  t109 = (v4819 ^ v5141)
  t110 = (v5143 * v5141)
  t111 = (v5154 >> 0x3c)
  t112 = (v5163 >> 0x20)
  t113 = (v5165 >> (zext<64>(extract<7:0>(v5156)) & 0x3f))
  t114 = zext<?>(v5180)
  t115 = zext<?>(v5183)
  t116 = (v5172 ^ v5150)
  t117 = (v5202 * v5141)
  t118 = (v5209 ^ v4906)
  t119 = (v5042 + v5004)
  t120 = (v5213 - v5220)
  t121 = (v5236 + v5228)
  t122 = (v5238 * v5184)
  t123 = (v5246 + v5220)
  t124 = (v5454 - v5250)
  t125 = (v5659 - v5464)
  t126 = (v5666 - v5479)
  t127 = (v5726 + v5674)
  t128 = (v5972 + v5464)
  t129 = (v5984 - v5976)
  t130 = (v6138 - v5974)
  t131 = (v6145 - v5682)
  t132 = (v6177 + v6169)
  t133 = (v5976 + v2938)
  t134 = (v6203 + v6195)
  t135 = (v6262 - v6260)
  t136 = (v6264 - v6253)
  t137 = (v6282 + v6280)
  t138 = (v6396 | v6403)
  t139 = (v6284 * v6405)
  t140 = (v6420 + v6412)
  t141 = (v6462 - v6460)
  t142 = (v6485 * v6464)
  t143 = (v6491 - v6460)
  t144 = (v6493 - v6487)
  t145 = (v6511 + v6487)
  t146 = (v6534 - v6260)
  t147 = (v6536 - v6314)
  t148 = (v6552 + v6544)
  t149 = (v6554 * v6416)
  t150 = (v6588 * v6483)
  t151 = (v6562 + v6576)
  t152 = (v6632 - v6607)
  t153 = (v6648 + v6607)
  t154 = (v6660 - v6662)
  t155 = (v6664 * v6483)
  t156 = (v6687 * v6611)
  t157 = (v6693 * v6611)
  t158 = (v6699 - v6701)
  t159 = (v6703 + v6711)
  t160 = (v6611 * v6713)
  t161 = (v6727 - v6721)
  t162 = (v6743 + v6735)
  t163 = (v6753 + v6721)
  t164 = (v6683 + v6662)
  t165 = (v6767 - v6765)
  t166 = (v6765 + v6777)
  t167 = (v6777 + v6683)
  t168 = (v6854 - v6515)
  t169 = (v6864 * v6403)
  t170 = (v6870 - v6652)
  t171 = (v6904 * v6403)
  t172 = (v6725 - v6757)
  t173 = (v6910 * v6403)
  t174 = (v6944 - v6808)
  t175 = (v6946 * v6403)
  t176 = (v6980 + v6695)
  t177 = (v6695 - v6990)
  t178 = (v7013 + v7005)
  t179 = (v7015 * v6403)
  t180 = (v6403 | v6509)
  t181 = (v7045 - v6823)
  t182 = (v7038 * v6835)
  t183 = (v7047 - v7055)
  t184 = (v7067 + v7059)
  t185 = (v7077 + v7079)
  t186 = (v6872 + v6906)
  t187 = -(v7089)
  t188 = (v7105 - v6757)
  t189 = (v7107 - v6929)
  t190 = (v7140 + v7138)
  t191 = -(v7142)
  t192 = (v7005 - v7023)
  t193 = (v7185 + v7177)
  t194 = (v7219 + v6866)
  t195 = -(v7221)
  t196 = (v7241 + v6866)
  t197 = (v6856 - v6866)
  t198 = (v7243 + v7237)
  t199 = (v7251 - v7237)
  t200 = (v7317 - v7319)
  t201 = (v7339 - v6906)
  t202 = (v6906 + v7101)
  t203 = (v7347 - v7101)
  t204 = (v7331 + v7355)
  t205 = (v7373 - v7355)
  t206 = (v7357 + v7383)
  t207 = (v7438 - v7315)
  t208 = (v7448 + v7440)
  t209 = (v7480 + v7476)
  t210 = (v7507 + v6757)
  t211 = -(v7509)
  t212 = (v7519 - v7527)
  t213 = (v7529 - v7537)
  t214 = (v7539 + v7547)
  t215 = (v6757 + v3832)
  t216 = (v7565 - v7527)
  t217 = (v7557 + v7527)
  t218 = (v7567 - v7537)
  t219 = (v7575 + v7537)
  t220 = (v7642 - v6800)
  t221 = (v7644 - v6029)
  t222 = (v7652 - v7660)
  t223 = (v7660 + v7158)
  t224 = (v7662 - v7158)
  t225 = (v7686 + v7670)
  t226 = (v7696 - v7670)
  t227 = (v7177 - v7749)
  t228 = (v7759 + v7751)
  t229 = (v7781 + v7773)
  t230 = (v7804 - v7055)
  t231 = (v7806 - v7814)
  t232 = (v7055 + v3580)
  t233 = (v7828 + v7814)
  t234 = (v7865 + v4680)
  t235 = (v6689 + v3168)
  t236 = (v7892 + v6990)
  t237 = (v7900 + v7023)
  t238 = (v7908 + v7749)
  t239 = (v7940 + v7932)
  t240 = (v7942 + v6230)
  t241 = (v8102 * v8100)
  t242 = (v8108 >> 0x20)
  t243 = (v8117 >> 0x3c)
  t244 = (v8110 >> (zext<64>(extract<7:0>(v8119)) & 0x3f))
  t245 = (v8126 ^ v8104)
  t246 = (v8133 * v8100)
  t247 = (v8140 ^ v7992)
  t248 = (v8151 * v8144)
  t249 = (v8157 ^ v8153)
  t250 = (v8144 * v8174)
  t251 = (v8180 ^ v8176)
  t252 = (v8199 * v8098)
  t253 = extract<127:64>((zext<?>(v8199) * zext<?>(v8098)))
  t254 = extract<63:0>(bvudiv(concat(v8202, v8201), zext<?>(v8002)))
  t255 = extract<63:0>(bvurem(concat(v8202, v8201), zext<?>(v8002)))
  t256 = extract<63:56>(v2056)
  t257 = extract<55:48>(v2056)
  t258 = extract<47:40>(v2056)
  t259 = extract<39:32>(v2056)
  t260 = extract<31:24>(v2056)
  t261 = extract<23:16>(v2056)
  t262 = extract<15:8>(v2056)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2050)
  t292 = extract<55:48>(v2050)
  t293 = extract<47:40>(v2050)
  t294 = extract<39:32>(v2050)
  t295 = extract<31:24>(v2050)
  t296 = extract<23:16>(v2050)
  t297 = extract<15:8>(v2050)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2058)
  t306 = extract<55:48>(v2058)
  t307 = extract<47:40>(v2058)
  t308 = extract<39:32>(v2058)
  t309 = extract<31:24>(v2058)
  t310 = extract<23:16>(v2058)
  t311 = extract<15:8>(v2058)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2051)
  t327 = extract<55:48>(v2051)
  t328 = extract<47:40>(v2051)
  t329 = extract<39:32>(v2051)
  t330 = extract<31:24>(v2051)
  t331 = extract<23:16>(v2051)
  t332 = extract<15:8>(v2051)
  t333 = extract<63:56>(v2792)
  t334 = extract<55:48>(v2792)
  t335 = extract<47:40>(v2792)
  t336 = extract<39:32>(v2792)
  t337 = extract<31:24>(v2792)
  t338 = extract<23:16>(v2792)
  t339 = extract<15:8>(v2792)
  t340 = extract<63:56>(v2968)
  t341 = extract<55:48>(v2968)
  t342 = extract<47:40>(v2968)
  t343 = extract<39:32>(v2968)
  t344 = extract<31:24>(v2968)
  t345 = extract<23:16>(v2968)
  t346 = extract<15:8>(v2968)
  t347 = extract<63:56>(v3025)
  t348 = extract<55:48>(v3025)
  t349 = extract<47:40>(v3025)
  t350 = extract<39:32>(v3025)
  t351 = extract<31:24>(v3025)
  t352 = extract<23:16>(v3025)
  t353 = extract<15:8>(v3025)
  t354 = extract<63:56>(v3038)
  t355 = extract<55:48>(v3038)
  t356 = extract<47:40>(v3038)
  t357 = extract<39:32>(v3038)
  t358 = extract<31:24>(v3038)
  t359 = extract<23:16>(v3038)
  t360 = extract<15:8>(v3038)
  t361 = extract<63:56>(v3051)
  t362 = extract<55:48>(v3051)
  t363 = extract<47:40>(v3051)
  t364 = extract<39:32>(v3051)
  t365 = extract<31:24>(v3051)
  t366 = extract<23:16>(v3051)
  t367 = extract<15:8>(v3051)
  t368 = extract<63:56>(v3064)
  t369 = extract<55:48>(v3064)
  t370 = extract<47:40>(v3064)
  t371 = extract<39:32>(v3064)
  t372 = extract<31:24>(v3064)
  t373 = extract<23:16>(v3064)
  t374 = extract<15:8>(v3064)
  t375 = extract<63:56>(v3077)
  t376 = extract<55:48>(v3077)
  t377 = extract<47:40>(v3077)
  t378 = extract<39:32>(v3077)
  t379 = extract<31:24>(v3077)
  t380 = extract<23:16>(v3077)
  t381 = extract<15:8>(v3077)
  t382 = extract<63:56>(v3090)
  t383 = extract<55:48>(v3090)
  t384 = extract<47:40>(v3090)
  t385 = extract<39:32>(v3090)
  t386 = extract<31:24>(v3090)
  t387 = extract<23:16>(v3090)
  t388 = extract<15:8>(v3090)
  t389 = extract<63:56>(v3103)
  t390 = extract<55:48>(v3103)
  t391 = extract<47:40>(v3103)
  t392 = extract<39:32>(v3103)
  t393 = extract<31:24>(v3103)
  t394 = extract<23:16>(v3103)
  t395 = extract<15:8>(v3103)
  t396 = extract<63:56>(v3129)
  t397 = extract<55:48>(v3129)
  t398 = extract<47:40>(v3129)
  t399 = extract<39:32>(v3129)
  t400 = extract<31:24>(v3129)
  t401 = extract<23:16>(v3129)
  t402 = extract<15:8>(v3129)
  t403 = extract<63:56>(v3142)
  t404 = extract<55:48>(v3142)
  t405 = extract<47:40>(v3142)
  t406 = extract<39:32>(v3142)
  t407 = extract<31:24>(v3142)
  t408 = extract<23:16>(v3142)
  t409 = extract<15:8>(v3142)
  t410 = extract<63:56>(v3805)
  t411 = extract<55:48>(v3805)
  t412 = extract<47:40>(v3805)
  t413 = extract<39:32>(v3805)
  t414 = extract<31:24>(v3805)
  t415 = extract<23:16>(v3805)
  t416 = extract<15:8>(v3805)
  t417 = extract<63:56>(v3851)
  t418 = extract<55:48>(v3851)
  t419 = extract<47:40>(v3851)
  t420 = extract<39:32>(v3851)
  t421 = extract<31:24>(v3851)
  t422 = extract<23:16>(v3851)
  t423 = extract<15:8>(v3851)
  t424 = extract<63:56>(v4073)
  t425 = extract<55:48>(v4073)
  t426 = extract<47:40>(v4073)
  t427 = extract<39:32>(v4073)
  t428 = extract<31:24>(v4073)
  t429 = extract<23:16>(v4073)
  t430 = extract<15:8>(v4073)
  t431 = extract<63:56>(v4170)
  t432 = extract<55:48>(v4170)
  t433 = extract<47:40>(v4170)
  t434 = extract<39:32>(v4170)
  t435 = extract<31:24>(v4170)
  t436 = extract<23:16>(v4170)
  t437 = extract<15:8>(v4170)
  t438 = extract<63:56>(v4354)
  t439 = extract<55:48>(v4354)
  t440 = extract<47:40>(v4354)
  t441 = extract<39:32>(v4354)
  t442 = extract<31:24>(v4354)
  t443 = extract<23:16>(v4354)
  t444 = extract<15:8>(v4354)
  t445 = extract<63:56>(v4680)
  t446 = extract<55:48>(v4680)
  t447 = extract<47:40>(v4680)
  t448 = extract<39:32>(v4680)
  t449 = extract<31:24>(v4680)
  t450 = extract<23:16>(v4680)
  t451 = extract<15:8>(v4680)
  t452 = (v4775 - v4782)
  t453 = (extract<31:0>(v4794) & extract<31:0>(v4722))
  t454 = extract<63:56>(v4797)
  t455 = extract<55:48>(v4797)
  t456 = extract<47:40>(v4797)
  t457 = extract<39:32>(v4797)
  t458 = extract<31:24>(v4796)
  t459 = extract<23:16>(v4796)
  t460 = extract<15:8>(v4796)
  t461 = (v5113 - v5120)
  t462 = (((v5051 == 1) ? 0x1 : 0x0) & 0x1)
  t463 = zext<?>(v5179)
  t464 = (extract<31:0>(v5139) & v5180)
  t465 = extract<63:56>(v5184)
  t466 = extract<55:48>(v5184)
  t467 = extract<47:40>(v5184)
  t468 = extract<39:32>(v5184)
  t469 = extract<31:24>(v5183)
  t470 = extract<23:16>(v5183)
  t471 = extract<15:8>(v5183)
  t472 = extract<63:56>(v5536)
  t473 = extract<55:48>(v5536)
  t474 = extract<47:40>(v5536)
  t475 = extract<39:32>(v5536)
  t476 = extract<31:24>(v5536)
  t477 = extract<23:16>(v5536)
  t478 = extract<15:8>(v5536)
  t479 = extract<63:56>(v6230)
  t480 = extract<55:48>(v6230)
  t481 = extract<47:40>(v6230)
  t482 = extract<39:32>(v6230)
  t483 = extract<31:24>(v6230)
  t484 = extract<23:16>(v6230)
  t485 = extract<15:8>(v6230)
  t486 = extract<63:56>(v6238)
  t487 = extract<55:48>(v6238)
  t488 = extract<47:40>(v6238)
  t489 = extract<39:32>(v6238)
  t490 = extract<31:24>(v6238)
  t491 = extract<23:16>(v6238)
  t492 = extract<15:8>(v6238)
  t493 = extract<63:56>(v6428)
  t494 = extract<55:48>(v6428)
  t495 = extract<47:40>(v6428)
  t496 = extract<39:32>(v6428)
  t497 = extract<31:24>(v6428)
  t498 = extract<23:16>(v6428)
  t499 = extract<15:8>(v6428)
  t500 = extract<63:56>(v6464)
  t501 = extract<55:48>(v6464)
  t502 = extract<47:40>(v6464)
  t503 = extract<39:32>(v6464)
  t504 = extract<31:24>(v6464)
  t505 = extract<23:16>(v6464)
  t506 = extract<15:8>(v6464)
  t507 = extract<63:56>(v6515)
  t508 = extract<55:48>(v6515)
  t509 = extract<47:40>(v6515)
  t510 = extract<39:32>(v6515)
  t511 = extract<31:24>(v6515)
  t512 = extract<23:16>(v6515)
  t513 = extract<15:8>(v6515)
  t514 = extract<63:56>(v6588)
  t515 = extract<55:48>(v6588)
  t516 = extract<47:40>(v6588)
  t517 = extract<39:32>(v6588)
  t518 = extract<31:24>(v6588)
  t519 = extract<23:16>(v6588)
  t520 = extract<15:8>(v6588)
  t521 = extract<63:56>(v6613)
  t522 = extract<55:48>(v6613)
  t523 = extract<47:40>(v6613)
  t524 = extract<39:32>(v6613)
  t525 = extract<31:24>(v6613)
  t526 = extract<23:16>(v6613)
  t527 = extract<15:8>(v6613)
  t528 = extract<63:56>(v6664)
  t529 = extract<55:48>(v6664)
  t530 = extract<47:40>(v6664)
  t531 = extract<39:32>(v6664)
  t532 = extract<31:24>(v6664)
  t533 = extract<23:16>(v6664)
  t534 = extract<15:8>(v6664)
  t535 = extract<63:56>(v6781)
  t536 = extract<55:48>(v6781)
  t537 = extract<47:40>(v6781)
  t538 = extract<39:32>(v6781)
  t539 = extract<31:24>(v6781)
  t540 = extract<23:16>(v6781)
  t541 = extract<15:8>(v6781)
  t542 = extract<63:56>(v6800)
  t543 = extract<55:48>(v6800)
  t544 = extract<47:40>(v6800)
  t545 = extract<39:32>(v6800)
  t546 = extract<31:24>(v6800)
  t547 = extract<23:16>(v6800)
  t548 = extract<15:8>(v6800)
  t549 = extract<63:56>(v6652)
  t550 = extract<55:48>(v6652)
  t551 = extract<47:40>(v6652)
  t552 = extract<39:32>(v6652)
  t553 = extract<31:24>(v6652)
  t554 = extract<23:16>(v6652)
  t555 = extract<15:8>(v6652)
  t556 = extract<63:56>(v6885)
  t557 = extract<55:48>(v6885)
  t558 = extract<47:40>(v6885)
  t559 = extract<39:32>(v6885)
  t560 = extract<31:24>(v6885)
  t561 = extract<23:16>(v6885)
  t562 = extract<15:8>(v6885)
  t563 = extract<63:56>(v6910)
  t564 = extract<55:48>(v6910)
  t565 = extract<47:40>(v6910)
  t566 = extract<39:32>(v6910)
  t567 = extract<31:24>(v6910)
  t568 = extract<23:16>(v6910)
  t569 = extract<15:8>(v6910)
  t570 = extract<63:56>(v6929)
  t571 = extract<55:48>(v6929)
  t572 = extract<47:40>(v6929)
  t573 = extract<39:32>(v6929)
  t574 = extract<31:24>(v6929)
  t575 = extract<23:16>(v6929)
  t576 = extract<15:8>(v6929)
  t577 = extract<63:56>(v6946)
  t578 = extract<55:48>(v6946)
  t579 = extract<47:40>(v6946)
  t580 = extract<39:32>(v6946)
  t581 = extract<31:24>(v6946)
  t582 = extract<23:16>(v6946)
  t583 = extract<15:8>(v6946)
  t584 = extract<63:56>(v6965)
  t585 = extract<55:48>(v6965)
  t586 = extract<47:40>(v6965)
  t587 = extract<39:32>(v6965)
  t588 = extract<31:24>(v6965)
  t589 = extract<23:16>(v6965)
  t590 = extract<15:8>(v6965)
  t591 = extract<63:56>(v6990)
  t592 = extract<55:48>(v6990)
  t593 = extract<47:40>(v6990)
  t594 = extract<39:32>(v6990)
  t595 = extract<31:24>(v6990)
  t596 = extract<23:16>(v6990)
  t597 = extract<15:8>(v6990)
  t598 = extract<63:56>(v7023)
  t599 = extract<55:48>(v7023)
  t600 = extract<47:40>(v7023)
  t601 = extract<39:32>(v7023)
  t602 = extract<31:24>(v7023)
  t603 = extract<23:16>(v7023)
  t604 = extract<15:8>(v7023)
  t605 = extract<63:56>(v7123)
  t606 = extract<55:48>(v7123)
  t607 = extract<47:40>(v7123)
  t608 = extract<39:32>(v7123)
  t609 = extract<31:24>(v7123)
  t610 = extract<23:16>(v7123)
  t611 = extract<15:8>(v7123)
  t612 = extract<63:56>(v7162)
  t613 = extract<55:48>(v7162)
  t614 = extract<47:40>(v7162)
  t615 = extract<39:32>(v7162)
  t616 = extract<31:24>(v7162)
  t617 = extract<23:16>(v7162)
  t618 = extract<15:8>(v7162)
  t619 = extract<63:56>(v7195)
  t620 = extract<55:48>(v7195)
  t621 = extract<47:40>(v7195)
  t622 = extract<39:32>(v7195)
  t623 = extract<31:24>(v7195)
  t624 = extract<23:16>(v7195)
  t625 = extract<15:8>(v7195)
  t626 = extract<63:56>(v7281)
  t627 = extract<55:48>(v7281)
  t628 = extract<47:40>(v7281)
  t629 = extract<39:32>(v7281)
  t630 = extract<31:24>(v7281)
  t631 = extract<23:16>(v7281)
  t632 = extract<15:8>(v7281)
  t633 = extract<63:56>(v7302)
  t634 = extract<55:48>(v7302)
  t635 = extract<47:40>(v7302)
  t636 = extract<39:32>(v7302)
  t637 = extract<31:24>(v7302)
  t638 = extract<23:16>(v7302)
  t639 = extract<15:8>(v7302)
  t640 = extract<63:56>(v7419)
  t641 = extract<55:48>(v7419)
  t642 = extract<47:40>(v7419)
  t643 = extract<39:32>(v7419)
  t644 = extract<31:24>(v7419)
  t645 = extract<23:16>(v7419)
  t646 = extract<15:8>(v7419)
  t647 = extract<63:56>(v7488)
  t648 = extract<55:48>(v7488)
  t649 = extract<47:40>(v7488)
  t650 = extract<39:32>(v7488)
  t651 = extract<31:24>(v7488)
  t652 = extract<23:16>(v7488)
  t653 = extract<15:8>(v7488)
  t654 = extract<63:56>(v7623)
  t655 = extract<55:48>(v7623)
  t656 = extract<47:40>(v7623)
  t657 = extract<39:32>(v7623)
  t658 = extract<31:24>(v7623)
  t659 = extract<23:16>(v7623)
  t660 = extract<15:8>(v7623)
  t661 = extract<63:56>(v7730)
  t662 = extract<55:48>(v7730)
  t663 = extract<47:40>(v7730)
  t664 = extract<39:32>(v7730)
  t665 = extract<31:24>(v7730)
  t666 = extract<23:16>(v7730)
  t667 = extract<15:8>(v7730)
  t668 = extract<63:56>(v7844)
  t669 = extract<55:48>(v7844)
  t670 = extract<47:40>(v7844)
  t671 = extract<39:32>(v7844)
  t672 = extract<31:24>(v7844)
  t673 = extract<23:16>(v7844)
  t674 = extract<15:8>(v7844)
  t675 = extract<63:56>(v7873)
  t676 = extract<55:48>(v7873)
  t677 = extract<47:40>(v7873)
  t678 = extract<39:32>(v7873)
  t679 = extract<31:24>(v7873)
  t680 = extract<23:16>(v7873)
  t681 = extract<15:8>(v7873)
  t682 = extract<63:56>(v8028)
  t683 = extract<55:48>(v8028)
  t684 = extract<47:40>(v8028)
  t685 = extract<39:32>(v8028)
  t686 = extract<31:24>(v8028)
  t687 = extract<23:16>(v8028)
  t688 = extract<15:8>(v8028)
  t689 = extract<63:56>(v8018)
  t690 = extract<55:48>(v8018)
  t691 = extract<47:40>(v8018)
  t692 = extract<39:32>(v8018)
  t693 = extract<31:24>(v8018)
  t694 = extract<23:16>(v8018)
  t695 = extract<15:8>(v8018)
  t696 = extract<63:56>(v7984)
  t697 = extract<55:48>(v7984)
  t698 = extract<47:40>(v7984)
  t699 = extract<39:32>(v7984)
  t700 = extract<31:24>(v7984)
  t701 = extract<23:16>(v7984)
  t702 = extract<15:8>(v7984)
  t703 = (v8040 & v8159)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18224bcf9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18228d48f: mov rbp, rsp
    rbp = v2770;

    // 0x18228d499: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x18228d49e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18228d4ad: mov rcx, rdx
    rcx = v2796;

    // 0x18228d4b0: mov r11, rdx
    r11 = v2796;

    // 0x18228d4b3: sub rcx, rsi
    rcx = t1;

    // 0x18228d52b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18228d545: mov rdx, qword ptr [r12 + 8]
    rdx = v2056;

    // 0x18228d554: or rax, r13
    rax = v2868;

    // 0x18228d568: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x18228d574: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18228d57d: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x18228d586: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x18228d58f: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x18228d59b: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x18228d5aa: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x18228d5b6: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x18228d5c5: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x18228d5d4: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x18228d5e0: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x18228d5ec: mov rax, qword ptr [r12 + 0x190]
    rax = v2652;

    // 0x18228d606: mov r9, rcx
    r9 = v3170;

    // 0x18228d620: or rdx, r9
    rdx = v3185;

    // 0x18228d623: mov r9, rcx
    r9 = v3170;

    // 0x18228d642: or rdi, r9
    rdi = v3274;

    // 0x18228d64f: mov r9, rcx
    r9 = v3170;

    // 0x18228d65c: mov rsi, r11
    rsi = v2800;

    // 0x18228d65f: mov rdx, r11
    rdx = v2800;

    // 0x18228d665: mov r11, rdx
    r11 = v3319;

    // 0x18228d668: imul r11, r8
    r11 = v3327;

    // 0x18228d67a: or rcx, r10
    rcx = v3308;

    // 0x18228d689: imul rcx, r15
    rcx = v3386;

    // 0x18228d6cd: imul r10, r15
    r10 = v3450;

    // 0x18228d6d4: mov r11, r13
    r11 = v2868;

    // 0x18228d6fc: mov rdi, rdx
    rdi = v3507;

    // 0x18228d713: mov r9, rsi
    r9 = v3315;

    // 0x18228d716: mov rcx, rsi
    rcx = v3315;

    // 0x18228d719: mov r13, qword ptr [rbp - 0x28]
    r13 = v2968;

    // 0x18228d71d: sub rcx, r13
    rcx = t2;

    // 0x18228d720: mov rbx, qword ptr [rbp - 8]
    rbx = v2990;

    // 0x18228d728: imul rdx, r15
    rdx = v3546;

    // 0x18228d754: mov rdi, r9
    rdi = v3554;

    // 0x18228d757: mov r13, r9
    r13 = v3554;

    // 0x18228d76d: mov rdi, rdx
    rdi = v3649;

    // 0x18228d770: imul rdi, r8
    rdi = v3657;

    // 0x18228d79d: imul r10, r15
    r10 = v3690;

    // 0x18228d7ab: mov r10, r11
    r10 = v3488;

    // 0x18228d7ae: add rcx, rdx
    rcx = v3734;

    // 0x18228d7d2: mov r11, qword ptr [rbp - 0x60]
    r11 = v3077;

    // 0x18228d7d6: add rdx, r11
    rdx = t3;

    // 0x18228d7d9: sub rdx, rdi
    rdx = t4;

    // 0x18228d7e6: add rsi, rdx
    rsi = t5;

    // 0x18228d7f0: mov rdx, rsi
    rdx = v3805;

    // 0x18228d7f3: imul rdx, r15
    rdx = v3824;

    // 0x18228d80b: add rdx, rsi
    rdx = t6;

    // 0x18228d836: mov r9, r14
    r9 = v2794;

    // 0x18228d849: imul r14, r8
    r14 = v3902;

    // 0x18228d86d: imul rdx, r15
    rdx = v3941;

    // 0x18228d89e: mov rsi, r10
    rsi = v3746;

    // 0x18228d8a5: add r14, rdi
    r14 = v4007;

    // 0x18228d8b5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3155;

    // 0x18228d8c9: mov r10, rcx
    r10 = v4050;

    // 0x18228d8cc: imul r10, r8
    r10 = v4058;

    // 0x18228d8dd: add rdi, r11
    rdi = t7;

    // 0x18228d8e7: sub rdi, rdx
    rdi = t8;

    // 0x18228d8ea: sub rdi, r10
    rdi = t9;

    // 0x18228d8f7: add r11, rdi
    r11 = t10;

    // 0x18228d900: imul r11, r15
    r11 = v4110;

    // 0x18228d904: sub rcx, r11
    rcx = t11;

    // 0x18228d907: add r10, r11
    r10 = t12;

    // 0x18228d914: add rdx, r10
    rdx = t13;

    // 0x18228d91b: mov rdi, rsi
    rdi = v4015;

    // 0x18228d91e: add rdx, rcx
    rdx = v4156;

    // 0x18228d925: mov rdx, r13
    rdx = v3629;

    // 0x18228d928: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3051;

    // 0x18228d92c: sub rdx, rsi
    rdx = t14;

    // 0x18228d944: sub rdx, r11
    rdx = t15;

    // 0x18228d951: add rcx, rdx
    rcx = t16;

    // 0x18228d954: mov rdx, rcx
    rdx = v4235;

    // 0x18228d957: imul rdx, r8
    rdx = v4243;

    // 0x18228d96f: sub r10, rdx
    r10 = t17;

    // 0x18228d97c: add rbx, r10
    rbx = t18;

    // 0x18228d97f: sub rcx, rdx
    rcx = t19;

    // 0x18228d982: add r11, rsi
    r11 = t20;

    // 0x18228d985: add r11, rdx
    r11 = t21;

    // 0x18228d988: imul rbx, r15
    rbx = v4287;

    // 0x18228d98c: sub rcx, rbx
    rcx = t22;

    // 0x18228d98f: add r11, rbx
    r11 = t23;

    // 0x18228d99a: add r11, rcx
    r11 = v4331;

    // 0x18228d9b1: mov rdx, rax
    rdx = v3168;

    // 0x18228d9c4: mov r11, qword ptr [rbp - 0x40]
    r11 = v3103;

    // 0x18228d9c8: mov rbx, r11
    rbx = v4402;

    // 0x18228d9cb: xor rbx, r10
    rbx = t24;

    // 0x18228d9ce: imul rbx, r10
    rbx = t25;

    // 0x18228d9d2: mov rcx, rbx
    rcx = v4413;

    // 0x18228d9d5: shr rcx, 0x3c
    rcx = t26;

    // 0x18228d9d9: mov rax, rbx
    rax = v4413;

    // 0x18228d9dc: shr rax, 0x20
    rax = t27;

    // 0x18228d9e0: shr rax, cl
    rax = t28;

    // 0x18228d9f0: mov r9, rcx
    r9 = v4444;

    // 0x18228d9f3: xor rax, rbx
    rax = t29;

    // 0x18228d9f6: imul rax, r10
    rax = t30;

    // 0x18228d9fa: mov rsi, rax
    rsi = v4461;

    // 0x18228da07: mov rbx, r11
    rbx = v4402;

    // 0x18228da0a: xor rbx, rdx
    rbx = t31;

    // 0x18228da0d: imul rbx, rdx
    rbx = t32;

    // 0x18228da11: mov rcx, rbx
    rcx = v4478;

    // 0x18228da14: shr rcx, 0x3c
    rcx = t33;

    // 0x18228da18: mov r10, rbx
    r10 = v4478;

    // 0x18228da1b: shr r10, 0x20
    r10 = t34;

    // 0x18228da1f: shr r10, cl
    r10 = t35;

    // 0x18228da33: mov rax, r11
    rax = v4402;

    // 0x18228da36: xor rax, r12
    rax = t36;

    // 0x18228da39: imul rax, r12
    rax = t37;

    // 0x18228da3d: mov rcx, rax
    rcx = v4529;

    // 0x18228da40: shr rcx, 0x3c
    rcx = t38;

    // 0x18228da44: mov r13, rax
    r13 = v4529;

    // 0x18228da47: shr r13, 0x20
    r13 = t39;

    // 0x18228da4b: shr r13, cl
    r13 = t40;

    // 0x18228da4e: xor r10, rbx
    r10 = t41;

    // 0x18228da51: imul r10, rdx
    r10 = t42;

    // 0x18228da55: xor r13, rax
    r13 = t43;

    // 0x18228da58: imul r13, r12
    r13 = t44;

    // 0x18228da5c: xor r13, r10
    r13 = t45;

    // 0x18228da69: xor r12, r13
    r12 = t46;

    // 0x18228da76: mov rdx, r11
    rdx = v4402;

    // 0x18228da79: xor rdx, rax
    rdx = t47;

    // 0x18228da7c: imul rdx, rax
    rdx = t48;

    // 0x18228da80: mov rcx, rdx
    rcx = v4607;

    // 0x18228da83: shr rcx, 0x3c
    rcx = t49;

    // 0x18228da87: mov rbx, rdx
    rbx = v4607;

    // 0x18228da8a: shr rbx, 0x20
    rbx = t50;

    // 0x18228da8e: shr rbx, cl
    rbx = t51;

    // 0x18228da91: xor rbx, rdx
    rbx = t52;

    // 0x18228da94: imul rbx, rax
    rbx = t53;

    // 0x18228da98: xor rbx, r10
    rbx = t54;

    // 0x18228daa5: xor rax, rbx
    rax = t55;

    // 0x18228dab0: mov rcx, rsi
    rcx = v4465;

    // 0x18228dab3: xor rcx, r10
    rcx = t56;

    // 0x18228dac7: add r9, rcx
    r9 = t57;

    // 0x18228dacc: or rax, r12
    rax = t58;

    // 0x18228dacf: sete bl
    rbx = t59;

    // 0x18228dadc: mov r12, r11
    r12 = v4402;

    // 0x18228dadf: xor r12, rax
    r12 = t60;

    // 0x18228dae2: imul r12, rax
    r12 = t61;

    // 0x18228dae6: mov rcx, r12
    rcx = v4735;

    // 0x18228dae9: shr rcx, 0x3c
    rcx = t62;

    // 0x18228daed: mov r13, r12
    r13 = v4735;

    // 0x18228daf0: shr r13, 0x20
    r13 = t63;

    // 0x18228daf4: shr r13, cl
    r13 = t64;

    // 0x18228daf7: xor r13, r12
    r13 = t65;

    // 0x18228dafa: imul r13, rax
    r13 = t66;

    // 0x18228dafe: xor r13, r10
    r13 = t67;

    // 0x18228db13: sete al
    rax = t68;

    // 0x18228db16: and eax, ebx
    rax = t69;

    // 0x18228db18: mov rsi, rax
    rsi = v4797;

    // 0x18228db29: mov rdx, r11
    rdx = v4402;

    // 0x18228db2c: mov rax, r11
    rax = v4402;

    // 0x18228db2f: xor rax, rbx
    rax = t70;

    // 0x18228db32: imul rax, rbx
    rax = t71;

    // 0x18228db36: mov rcx, rax
    rcx = v4830;

    // 0x18228db39: shr rcx, 0x3c
    rcx = t72;

    // 0x18228db3d: mov r10, rax
    r10 = v4830;

    // 0x18228db40: shr r10, 0x20
    r10 = t73;

    // 0x18228db44: shr r10, cl
    r10 = t74;

    // 0x18228db47: xor r10, rax
    r10 = t75;

    // 0x18228db54: mov r13, r11
    r13 = v4402;

    // 0x18228db57: xor r13, rax
    r13 = t76;

    // 0x18228db5a: imul r13, rax
    r13 = t77;

    // 0x18228db5e: mov rcx, r13
    rcx = v4877;

    // 0x18228db61: shr rcx, 0x3c
    rcx = t78;

    // 0x18228db65: mov r12, r13
    r12 = v4877;

    // 0x18228db68: shr r12, 0x20
    r12 = t79;

    // 0x18228db6c: shr r12, cl
    r12 = t80;

    // 0x18228db6f: imul r10, rbx
    r10 = t81;

    // 0x18228db73: xor r12, r13
    r12 = t82;

    // 0x18228db76: imul r12, rax
    r12 = t83;

    // 0x18228db7a: xor r12, r10
    r12 = t84;

    // 0x18228db87: mov rbx, r11
    rbx = v4402;

    // 0x18228db8a: xor rbx, rax
    rbx = t85;

    // 0x18228db8d: imul rbx, rax
    rbx = t86;

    // 0x18228db91: mov rcx, rbx
    rcx = v4939;

    // 0x18228db94: shr rcx, 0x3c
    rcx = t87;

    // 0x18228db98: mov r13, rbx
    r13 = v4939;

    // 0x18228db9b: shr r13, 0x20
    r13 = t88;

    // 0x18228db9f: shr r13, cl
    r13 = t89;

    // 0x18228dbac: xor rcx, r12
    rcx = t90;

    // 0x18228dbaf: xor r13, rbx
    r13 = t91;

    // 0x18228dbb2: imul r13, rax
    r13 = t92;

    // 0x18228dbb6: xor r13, r10
    r13 = t93;

    // 0x18228dbc3: xor rax, r13
    rax = t94;

    // 0x18228dbc6: imul r9, rsi
    r9 = t95;

    // 0x18228dbcd: mov r11, qword ptr [rbp - 0x58]
    r11 = v3890;

    // 0x18228dbde: sub rbx, r9
    rbx = t96;

    // 0x18228dbec: imul rbx, rsi
    rbx = v5021;

    // 0x18228dbf0: or rax, rcx
    rax = t97;

    // 0x18228dbf3: sete r12b
    r12 = t98;

    // 0x18228dc01: mov rax, rdx
    rax = v4819;

    // 0x18228dc04: xor rax, rdi
    rax = t99;

    // 0x18228dc07: imul rax, rdi
    rax = t100;

    // 0x18228dc0b: mov rcx, rax
    rcx = v5066;

    // 0x18228dc0e: shr rcx, 0x3c
    rcx = t101;

    // 0x18228dc12: mov r13, rax
    r13 = v5066;

    // 0x18228dc15: shr r13, 0x20
    r13 = t102;

    // 0x18228dc19: shr r13, cl
    r13 = t103;

    // 0x18228dc1c: and r12b, r8b
    r12 = t104;

    // 0x18228dc1f: xor r13, rax
    r13 = t105;

    // 0x18228dc22: imul r13, rdi
    r13 = t106;

    // 0x18228dc26: xor r13, r10
    r13 = t107;

    // 0x18228dc38: sete cl
    rcx = t108;

    // 0x18228dc3b: mov rsi, rcx
    rsi = v5137;

    // 0x18228dc48: xor rdx, rax
    rdx = t109;

    // 0x18228dc4b: imul rdx, rax
    rdx = t110;

    // 0x18228dc4f: mov rcx, rdx
    rcx = v5150;

    // 0x18228dc52: shr rcx, 0x3c
    rcx = t111;

    // 0x18228dc56: mov r8, rdx
    r8 = v5150;

    // 0x18228dc59: shr r8, 0x20
    r8 = t112;

    // 0x18228dc5d: shr r8, cl
    r8 = t113;

    // 0x18228dc60: movzx ecx, r12b
    rcx = t114;

    // 0x18228dc64: and esi, ecx
    rsi = t115;

    // 0x18228dc6d: xor r8, rdx
    r8 = t116;

    // 0x18228dc70: imul r8, rax
    r8 = t117;

    // 0x18228dc74: xor r8, r10
    r8 = t118;

    // 0x18228dc77: add rbx, r9
    rbx = t119;

    // 0x18228dc7a: sub r8, rbx
    r8 = t120;

    // 0x18228dc87: add rax, r8
    rax = t121;

    // 0x18228dc8a: imul rax, rsi
    rax = t122;

    // 0x18228dc8e: add rax, rbx
    rax = t123;

    // 0x18228dc9b: mov r13, qword ptr [rbp - 0x10]
    r13 = v3155;

    // 0x18228dc9f: mov rsi, r13
    rsi = v5260;

    // 0x18228dca2: xor rsi, rbx
    rsi = v5258;

    // 0x18228dca9: mov rcx, rsi
    rcx = v5271;

    // 0x18228dcb0: mov rdx, rsi
    rdx = v5271;

    // 0x18228dcc7: mov r8, r13
    r8 = v5260;

    // 0x18228dcca: xor r8, rsi
    r8 = v5307;

    // 0x18228dcd1: mov rcx, r8
    rcx = v5318;

    // 0x18228dcd8: mov r10, r8
    r10 = v5318;

    // 0x18228dcfa: mov r8, r13
    r8 = v5260;

    // 0x18228dcfd: xor r8, rsi
    r8 = v5369;

    // 0x18228dd04: mov rcx, r8
    rcx = v5380;

    // 0x18228dd0b: mov rbx, r8
    rbx = v5380;

    // 0x18228dd49: sub rdx, rax
    rdx = t124;

    // 0x18228dd4c: mov r11, rax
    r11 = v5250;

    // 0x18228dd56: imul rdx, rax
    rdx = v5456;

    // 0x18228dd6a: mov r8, r13
    r8 = v5260;

    // 0x18228dd6d: mov rdi, r13
    rdi = v5260;

    // 0x18228dd70: xor r8, rsi
    r8 = v5492;

    // 0x18228dd77: mov rcx, r8
    rcx = v5505;

    // 0x18228dd7e: mov r12, r8
    r12 = v5505;

    // 0x18228dd92: mov rax, qword ptr [rbp - 0x30]
    rax = v4170;

    // 0x18228ddc2: mov rax, rsi
    rax = v5590;

    // 0x18228ddd6: xor rdi, rsi
    rdi = v5610;

    // 0x18228dddd: mov rcx, rdi
    rcx = v5619;

    // 0x18228dde4: mov r9, rdi
    r9 = v5619;

    // 0x18228ddf8: sub r9, r11
    r9 = t125;

    // 0x18228ddfb: sub r9, rdx
    r9 = t126;

    // 0x18228ddfe: mov r14, rdx
    r14 = v5479;

    // 0x18228de0b: mov r13, qword ptr [rbp - 0x38]
    r13 = v3012;

    // 0x18228de0f: mov r10, r13
    r10 = v5686;

    // 0x18228de19: mov rcx, r10
    rcx = v5697;

    // 0x18228de20: mov r8, r10
    r8 = v5697;

    // 0x18228de34: add rdi, r9
    rdi = t127;

    // 0x18228de48: mov r10, r13
    r10 = v5686;

    // 0x18228de52: mov rcx, r10
    rcx = v5758;

    // 0x18228de59: mov r9, r10
    r9 = v5758;

    // 0x18228de77: mov r10, r13
    r10 = v5686;

    // 0x18228de81: mov rcx, r10
    rcx = v5816;

    // 0x18228de88: mov r15, r10
    r15 = v5816;

    // 0x18228de8f: shr r15, cl
    r15 = v5831;

    // 0x18228dec3: mov r9, r13
    r9 = v5686;

    // 0x18228decd: mov rcx, r9
    rcx = v5899;

    // 0x18228ded4: mov r10, r9
    r10 = v5899;

    // 0x18228def9: mov r15, qword ptr [rbp - 0x70]
    r15 = v4168;

    // 0x18228df00: mov r12, qword ptr [rbp - 0x58]
    r12 = v3890;

    // 0x18228df07: lea r9, [rdx + rdi]
    r9 = v5479;

    // 0x18228df0b: mov rdx, r11
    rdx = v5464;

    // 0x18228df0e: add r9, r11
    r9 = t128;

    // 0x18228df1b: sub r10, r9
    r10 = t129;

    // 0x18228df30: mov rcx, qword ptr [rbp - 8]
    rcx = v4201;

    // 0x18228df34: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3051;

    // 0x18228df38: mov rax, qword ptr [rcx + rsi]
    rax = v3599;

    // 0x18228df4a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4354;

    // 0x18228df60: mov rax, qword ptr [rbp - 0x78]
    rax = v4663;

    // 0x18228df72: mov rax, r11
    rax = v6076;

    // 0x18228df86: mov rcx, r13
    rcx = v6089;

    // 0x18228df8d: mov rbx, r13
    rbx = v6089;

    // 0x18228df9a: mov r15, rax
    r15 = v6118;

    // 0x18228dfa7: sub rbx, rdx
    rbx = t130;

    // 0x18228dfaa: sub rbx, r14
    rbx = t131;

    // 0x18228dfad: sub rbx, rdi
    rbx = v6153;

    // 0x18228dfb0: sub rbx, r10
    rbx = v6161;

    // 0x18228dfbd: add rax, rbx
    rax = t132;

    // 0x18228dfc0: add r9, qword ptr [rbp - 0xd8]
    r9 = t133;

    // 0x18228dfc7: add r9, r10
    r9 = v6187;

    // 0x18228dfd4: add rcx, r9
    rcx = t134;

    // 0x18228dfdb: mov rdi, r15
    rdi = v6125;

    // 0x18228dfe5: add rcx, rax
    rcx = v6205;

    // 0x18228dfe8: mov rsi, rcx
    rsi = v6230;

    // 0x18228dffc: mov r8, qword ptr [rbp - 0x90]
    r8 = v3116;

    // 0x18228e003: mov rax, qword ptr [rbp - 0x28]
    rax = v2968;

    // 0x18228e007: sub rax, r8
    rax = t135;

    // 0x18228e00a: sub rax, r15
    rax = t136;

    // 0x18228e00d: mov rcx, rax
    rcx = v6272;

    // 0x18228e01a: add rax, rcx
    rax = t137;

    // 0x18228e01d: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5590;

    // 0x18228e024: or r13, qword ptr [rbp - 0x68]
    r13 = v5466;

    // 0x18228e061: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2887;

    // 0x18228e068: or rdx, r9
    rdx = v6355;

    // 0x18228e06b: or rdx, qword ptr [rbp - 0x30]
    rdx = v5994;

    // 0x18228e06f: or rdx, rdi
    rdx = v6217;

    // 0x18228e072: or rdx, r13
    rdx = v6294;

    // 0x18228e075: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5184;

    // 0x18228e07c: or rdx, r13
    rdx = t138;

    // 0x18228e07f: imul rax, rdx
    rax = t139;

    // 0x18228e083: mov rdi, rdx
    rdi = v6405;

    // 0x18228e093: add rdx, rax
    rdx = t140;

    // 0x18228e096: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x18228e0a4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3012;

    // 0x18228e0a8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3038;

    // 0x18228e0ac: sub rsi, rdx
    rsi = t141;

    // 0x18228e0b3: mov r9, qword ptr [rbp - 0x80]
    r9 = v4797;

    // 0x18228e0b7: mov rax, r9
    rax = v6483;

    // 0x18228e0ba: imul rax, rsi
    rax = t142;

    // 0x18228e0be: mov r10, qword ptr [rbp - 0x60]
    r10 = v3077;

    // 0x18228e0c2: sub r10, rdx
    r10 = t143;

    // 0x18228e0c5: sub r10, rax
    r10 = t144;

    // 0x18228e0c8: mov r12, qword ptr [rbp - 0xf0]
    r12 = v5029;

    // 0x18228e0cf: imul r10, r12
    r10 = v6501;

    // 0x18228e0d3: add r10, rax
    r10 = t145;

    // 0x18228e0da: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x18228e0e1: sub rax, r8
    rax = t146;

    // 0x18228e0e4: sub rax, rcx
    rax = t147;

    // 0x18228e0f1: add rsi, rax
    rsi = t148;

    // 0x18228e0f4: imul rsi, rdi
    rsi = t149;

    // 0x18228e108: mov rax, qword ptr [rbp - 0x48]
    rax = v3064;

    // 0x18228e10c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6046;

    // 0x18228e110: sub rax, rdx
    rax = v6584;

    // 0x18228e117: imul rax, r9
    rax = t150;

    // 0x18228e11b: mov rdi, r9
    rdi = v6483;

    // 0x18228e11e: add rsi, r14
    rsi = t151;

    // 0x18228e128: sub r14, rdx
    r14 = v6576;

    // 0x18228e12b: sub r14, rax
    r14 = t152;

    // 0x18228e12e: imul r14, r12
    r14 = v6640;

    // 0x18228e132: add r14, rax
    r14 = t153;

    // 0x18228e135: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3142;

    // 0x18228e139: mov rsi, qword ptr [rbp - 8]
    rsi = v6029;

    // 0x18228e13d: sub rcx, rsi
    rcx = t154;

    // 0x18228e144: imul rcx, r9
    rcx = t155;

    // 0x18228e152: imul r9, rdi
    r9 = t156;

    // 0x18228e160: imul r8, rdi
    r8 = t157;

    // 0x18228e164: mov rax, qword ptr [rbp - 0xc0]
    rax = v3129;

    // 0x18228e16b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3758;

    // 0x18228e172: sub rax, rdx
    rax = t158;

    // 0x18228e17f: add rax, rbx
    rax = t159;

    // 0x18228e182: imul rdi, rax
    rdi = t160;

    // 0x18228e186: mov rbx, rax
    rbx = v6713;

    // 0x18228e18c: sub r15, rdi
    r15 = t161;

    // 0x18228e199: add rax, r15
    rax = t162;

    // 0x18228e19c: imul rax, r12
    rax = v6745;

    // 0x18228e1a0: add rax, rdi
    rax = t163;

    // 0x18228e1a3: lea rdi, [rcx + rsi]
    rdi = t164;

    // 0x18228e1a7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3103;

    // 0x18228e1ab: sub rdx, rdi
    rdx = t165;

    // 0x18228e1ae: imul rdx, r12
    rdx = v6769;

    // 0x18228e1b2: add rdi, rdx
    rdi = t166;

    // 0x18228e1bc: add rdx, rcx
    rdx = t167;

    // 0x18228e1bf: mov r15, rdx
    r15 = v6800;

    // 0x18228e1c6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3155;

    // 0x18228e1ca: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3507;

    // 0x18228e1e5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6464;

    // 0x18228e1e9: sub rdx, r10
    rdx = t168;

    // 0x18228e1ec: mov r11, rdx
    r11 = v6856;

    // 0x18228e1ef: imul r11, r13
    r11 = t169;

    // 0x18228e1f3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6588;

    // 0x18228e1f7: mov r10, r14
    r10 = v6652;

    // 0x18228e1fe: sub rcx, r14
    rcx = t170;

    // 0x18228e205: mov r14, rcx
    r14 = v6885;

    // 0x18228e208: imul r14, r13
    r14 = t171;

    // 0x18228e20c: sub rbx, rax
    rbx = t172;

    // 0x18228e216: imul rbx, r13
    rbx = t173;

    // 0x18228e21e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6664;

    // 0x18228e222: sub rcx, r15
    rcx = t174;

    // 0x18228e229: imul rcx, r13
    rcx = t175;

    // 0x18228e23b: add rcx, r8
    rcx = t176;

    // 0x18228e23e: imul rcx, r12
    rcx = v6982;

    // 0x18228e249: sub r8, rcx
    r8 = t177;

    // 0x18228e256: add rcx, r8
    rcx = t178;

    // 0x18228e259: imul rcx, r13
    rcx = t179;

    // 0x18228e261: or r13, r12
    r13 = t180;

    // 0x18228e264: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4073;

    // 0x18228e26b: sub rcx, rdi
    rcx = t181;

    // 0x18228e26e: imul r13, rsi
    r13 = t182;

    // 0x18228e272: sub rcx, r13
    rcx = t183;

    // 0x18228e27f: add rdi, rcx
    rdi = t184;

    // 0x18228e282: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3012;

    // 0x18228e286: mov r12, qword ptr [rbp - 0x60]
    r12 = v6515;

    // 0x18228e28a: add rbx, r12
    rbx = t185;

    // 0x18228e28d: lea rsi, [r10 + r14]
    rsi = t186;

    // 0x18228e291: neg rsi
    rsi = t187;

    // 0x18228e294: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6294;

    // 0x18228e29b: imul rsi, r10
    rsi = v7091;

    // 0x18228e29f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3805;

    // 0x18228e2a6: sub rcx, rax
    rcx = t188;

    // 0x18228e2a9: sub rcx, qword ptr [rbp - 0x28]
    rcx = t189;

    // 0x18228e2ad: imul rcx, r10
    rcx = v7115;

    // 0x18228e2b8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6800;

    // 0x18228e2bc: mov r15, qword ptr [rbp - 0x10]
    r15 = v6965;

    // 0x18228e2c0: add r15, rcx
    r15 = t190;

    // 0x18228e2c3: neg r15
    r15 = t191;

    // 0x18228e2c6: imul r15, r10
    r15 = v7150;

    // 0x18228e2ca: imul rdi, r10
    rdi = v7069;

    // 0x18228e2d2: sub r8, qword ptr [rbp - 0x18]
    r8 = t192;

    // 0x18228e2e0: add rdi, r8
    rdi = t193;

    // 0x18228e2e3: imul rdi, r10
    rdi = v7187;

    // 0x18228e2ee: mov rcx, r10
    rcx = v7099;

    // 0x18228e2f1: or rcx, qword ptr [rbp - 0x30]
    rcx = v7210;

    // 0x18228e2f5: mov r10, r12
    r10 = v7079;

    // 0x18228e2f8: add r10, r11
    r10 = t194;

    // 0x18228e2fb: neg r10
    r10 = t195;

    // 0x18228e2fe: imul r10, rcx
    r10 = v7229;

    // 0x18228e302: mov rcx, rbx
    rcx = v7081;

    // 0x18228e305: add rcx, r11
    rcx = t196;

    // 0x18228e308: sub rdx, r11
    rdx = t197;

    // 0x18228e30b: add rcx, r10
    rcx = t198;

    // 0x18228e30e: sub rdx, r10
    rdx = t199;

    // 0x18228e311: mov r11, qword ptr [rbp - 0xe0]
    r11 = v6125;

    // 0x18228e31c: add rdx, rcx
    rdx = v7259;

    // 0x18228e31f: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x18228e32b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6613;

    // 0x18228e337: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6323;

    // 0x18228e33b: mov rcx, rbx
    rcx = v7315;

    // 0x18228e33e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6652;

    // 0x18228e342: sub rcx, rdi
    rcx = t200;

    // 0x18228e345: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6046;

    // 0x18228e349: add rdi, rdx
    rdi = v7319;

    // 0x18228e34c: sub rcx, rdx
    rcx = v7321;

    // 0x18228e34f: sub rcx, r14
    rcx = t201;

    // 0x18228e352: lea r10, [r14 + rsi]
    r10 = t202;

    // 0x18228e356: sub rcx, rsi
    rcx = t203;

    // 0x18228e359: add rdi, r10
    rdi = t204;

    // 0x18228e35c: mov r14, qword ptr [rbp - 0x48]
    r14 = v6885;

    // 0x18228e360: sub r14, r10
    r14 = t205;

    // 0x18228e36d: add rcx, rdx
    rcx = t206;

    // 0x18228e370: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5994;

    // 0x18228e378: add rdi, rcx
    rdi = v7365;

    // 0x18228e37b: sub r14, rcx
    r14 = v7375;

    // 0x18228e382: add r14, rdi
    r14 = v7399;

    // 0x18228e38a: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3090;

    // 0x18228e391: sub rdi, rbx
    rdi = t207;

    // 0x18228e39e: add rcx, rdi
    rcx = t208;

    // 0x18228e3a1: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2838;

    // 0x18228e3a8: or rdi, qword ptr [rbp - 0x58]
    rdi = v7458;

    // 0x18228e3ac: or rdi, r11
    rdi = v7460;

    // 0x18228e3af: mov r10, r11
    r10 = v7275;

    // 0x18228e3b2: imul rdi, rcx
    rdi = v7450;

    // 0x18228e3b9: add rbx, rdi
    rbx = t209;

    // 0x18228e3c4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3758;

    // 0x18228e3cb: add rcx, rax
    rcx = t210;

    // 0x18228e3ce: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6063;

    // 0x18228e3d5: sub rdx, rcx
    rdx = t211;

    // 0x18228e3d8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6929;

    // 0x18228e3dc: sub rdx, rdi
    rdx = t212;

    // 0x18228e3df: mov r11, qword ptr [rbp - 0xb8]
    r11 = v7123;

    // 0x18228e3e6: sub rdx, r11
    rdx = t213;

    // 0x18228e3f3: add rdx, rcx
    rdx = t214;

    // 0x18228e3f6: add rax, qword ptr [rbp - 0x110]
    rax = t215;

    // 0x18228e3fd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6910;

    // 0x18228e404: sub rcx, rdi
    rcx = t216;

    // 0x18228e407: add rax, rdi
    rax = t217;

    // 0x18228e40a: sub rcx, r11
    rcx = t218;

    // 0x18228e40d: add rax, r11
    rax = t219;

    // 0x18228e414: sub rcx, rdx
    rcx = v7583;

    // 0x18228e417: add rax, rdx
    rax = v7591;

    // 0x18228e41e: add rax, rcx
    rax = v7611;

    // 0x18228e429: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3025;

    // 0x18228e430: sub rcx, qword ptr [rbp - 0x40]
    rcx = t220;

    // 0x18228e434: sub rcx, qword ptr [rbp - 8]
    rcx = t221;

    // 0x18228e438: mov rax, qword ptr [rbp - 0x10]
    rax = v6965;

    // 0x18228e43c: sub rcx, rax
    rcx = t222;

    // 0x18228e43f: add rax, r15
    rax = t223;

    // 0x18228e442: sub rcx, r15
    rcx = t224;

    // 0x18228e445: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6781;

    // 0x18228e44c: add rdi, rax
    rdi = t225;

    // 0x18228e44f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6946;

    // 0x18228e453: sub rdx, rax
    rdx = t226;

    // 0x18228e45a: add rdi, rcx
    rdi = v7688;

    // 0x18228e45d: sub rdx, rcx
    rdx = v7698;

    // 0x18228e464: add rdx, rdi
    rdx = v7710;

    // 0x18228e46f: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7195;

    // 0x18228e476: sub r8, r11
    r8 = t227;

    // 0x18228e483: add rax, r8
    rax = t228;

    // 0x18228e48a: sub r8, rax
    r8 = v7751;

    // 0x18228e497: add rcx, r8
    rcx = t229;

    // 0x18228e49e: mov rdx, r10
    rdx = v7474;

    // 0x18228e4a1: or rdx, rsi
    rdx = v7393;

    // 0x18228e4a4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6835;

    // 0x18228e4a8: sub rsi, r13
    rsi = t230;

    // 0x18228e4ab: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7162;

    // 0x18228e4af: sub rsi, rdi
    rsi = t231;

    // 0x18228e4b6: add r13, qword ptr [rbp - 0x118]
    r13 = t232;

    // 0x18228e4bd: add r13, rdi
    r13 = t233;

    // 0x18228e4c0: add r13, rsi
    r13 = v7836;

    // 0x18228e4dc: add rdx, qword ptr [rbp - 0xf8]
    rdx = t234;

    // 0x18228e4eb: add r9, qword ptr [rbp - 0x108]
    r9 = t235;

    // 0x18228e4f2: add r9, qword ptr [rbp - 0x98]
    r9 = t236;

    // 0x18228e4f9: add r9, qword ptr [rbp - 0x18]
    r9 = t237;

    // 0x18228e4fd: add r9, r11
    r9 = t238;

    // 0x18228e500: add r9, rax
    r9 = v7916;

    // 0x18228e503: add r9, rcx
    r9 = v7924;

    // 0x18228e510: add rax, r9
    rax = t239;

    // 0x18228e513: add rax, qword ptr [rbp - 0x78]
    rax = t240;

    // 0x18228e51e: pop rbp
    rbp = v2057;

    // 0x18221bf66: mov rsp, r12
    rsp = v7289;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6428;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7281;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7302;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7419;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v7488;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7623;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7730;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7844;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v8038;

    // 0x18005c632: mov rsi, rdx
    rsi = v7992;

    // 0x18005c635: imul rsi, r11
    rsi = t241;

    // 0x18005c639: mov rax, rsi
    rax = v8104;

    // 0x18005c63c: shr rax, 0x20
    rax = t242;

    // 0x18005c640: mov rcx, rsi
    rcx = v8104;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t243;

    // 0x18005c647: shr rax, cl
    rax = t244;

    // 0x18005c64a: xor rax, rsi
    rax = t245;

    // 0x18005c64d: imul rax, r11
    rax = t246;

    // 0x18005c651: xor rax, rdx
    rax = t247;

    // 0x18005c65e: imul rdx, rax
    rdx = t248;

    // 0x18005c66c: xor rcx, rdx
    rcx = t249;

    // 0x18005c67e: imul rax, rdx
    rax = t250;

    // 0x18005c68c: xor rsi, rax
    rsi = t251;

    // 0x18005c68f: mov r11, rcx
    r11 = v8159;

    // 0x18005c697: mov rax, r11
    rax = v8189;

    // 0x18005c69a: mul r10
    rax = t252;
    rdx = t253;

    // 0x18005c69d: div r8
    rax = t254;
    rdx = t255;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t263;
    *(uint8_t*)0x7fff001fee6e = t264;
    *(uint8_t*)0x7fff001fee6d = t265;
    *(uint8_t*)0x7fff001fee6c = t266;
    *(uint8_t*)0x7fff001fee6b = t267;
    *(uint8_t*)0x7fff001fee6a = t268;
    *(uint8_t*)0x7fff001fee69 = t269;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t270;
    *(uint8_t*)0x7fff001fee76 = t271;
    *(uint8_t*)0x7fff001fee75 = t272;
    *(uint8_t*)0x7fff001fee74 = t273;
    *(uint8_t*)0x7fff001fee73 = t274;
    *(uint8_t*)0x7fff001fee72 = t275;
    *(uint8_t*)0x7fff001fee71 = t276;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t277;
    *(uint8_t*)0x7fff001fee7e = t278;
    *(uint8_t*)0x7fff001fee7d = t279;
    *(uint8_t*)0x7fff001fee7c = t280;
    *(uint8_t*)0x7fff001fee7b = t281;
    *(uint8_t*)0x7fff001fee7a = t282;
    *(uint8_t*)0x7fff001fee79 = t283;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t291;
    *(uint8_t*)0x7fff001feeae = t292;
    *(uint8_t*)0x7fff001feead = t293;
    *(uint8_t*)0x7fff001feeac = t294;
    *(uint8_t*)0x7fff001feeab = t295;
    *(uint8_t*)0x7fff001feeaa = t296;
    *(uint8_t*)0x7fff001feea9 = t297;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t298;
    *(uint8_t*)0x7fff001fef1e = t299;
    *(uint8_t*)0x7fff001fef1d = t300;
    *(uint8_t*)0x7fff001fef1c = t301;
    *(uint8_t*)0x7fff001fef1b = t302;
    *(uint8_t*)0x7fff001fef1a = t303;
    *(uint8_t*)0x7fff001fef19 = t304;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t305;
    *(uint8_t*)0x7fff001fef5e = t306;
    *(uint8_t*)0x7fff001fef5d = t307;
    *(uint8_t*)0x7fff001fef5c = t308;
    *(uint8_t*)0x7fff001fef5b = t309;
    *(uint8_t*)0x7fff001fef5a = t310;
    *(uint8_t*)0x7fff001fef59 = t311;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t312;
    *(uint8_t*)0x7fff001fef76 = t313;
    *(uint8_t*)0x7fff001fef75 = t314;
    *(uint8_t*)0x7fff001fef74 = t315;
    *(uint8_t*)0x7fff001fef73 = t316;
    *(uint8_t*)0x7fff001fef72 = t317;
    *(uint8_t*)0x7fff001fef71 = t318;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t319;
    *(uint8_t*)0x7fff001fefa6 = t320;
    *(uint8_t*)0x7fff001fefa5 = t321;
    *(uint8_t*)0x7fff001fefa4 = t322;
    *(uint8_t*)0x7fff001fefa3 = t323;
    *(uint8_t*)0x7fff001fefa2 = t324;
    *(uint8_t*)0x7fff001fefa1 = t325;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t326;
    *(uint8_t*)0x7fff001fefae = t327;
    *(uint8_t*)0x7fff001fefad = t328;
    *(uint8_t*)0x7fff001fefac = t329;
    *(uint8_t*)0x7fff001fefab = t330;
    *(uint8_t*)0x7fff001fefaa = t331;
    *(uint8_t*)0x7fff001fefa9 = t332;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221f3b6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18224bd0a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18224bd1b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18228d48e: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18228d4b6: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t333;
    *(uint8_t*)0x7fff001fed9e = t334;
    *(uint8_t*)0x7fff001fed9d = t335;
    *(uint8_t*)0x7fff001fed9c = t336;
    *(uint8_t*)0x7fff001fed9b = t337;
    *(uint8_t*)0x7fff001fed9a = t338;
    *(uint8_t*)0x7fff001fed99 = t339;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x18228d4c9: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfbf920a2630af699;

    // 0x18228d4cf: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2838;

    // 0x18228d4e3: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfbf920a2630af69a;

    // 0x18228d4f6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x323da534b9b491e3;

    // 0x18228d4fc: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v2887;

    // 0x18228d510: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x323da534b9b491e4;

    // 0x18228d524: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd7cf7e8bdf462fc;

    // 0x18228d52f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xe0;
    *(uint8_t*)0x7fff001fed5e = 0x62;
    *(uint8_t*)0x7fff001fed5d = 0x4c;
    *(uint8_t*)0x7fff001fed5c = 0x95;
    *(uint8_t*)0x7fff001fed5b = 0x51;
    *(uint8_t*)0x7fff001fed5a = 0xce;
    *(uint8_t*)0x7fff001fed59 = 0xf6;
    *(uint64_t*)0x7fff001fed58 = v2938;

    // 0x18228d542: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd7cf7e8bdf462fb;

    // 0x18228d54a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t340;
    *(uint8_t*)0x7fff001fee0e = t341;
    *(uint8_t*)0x7fff001fee0d = t342;
    *(uint8_t*)0x7fff001fee0c = t343;
    *(uint8_t*)0x7fff001fee0b = t344;
    *(uint8_t*)0x7fff001fee0a = t345;
    *(uint8_t*)0x7fff001fee09 = t346;
    *(uint64_t*)0x7fff001fee08 = v2968;

    // 0x18228d557: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2990;

    // 0x18228d564: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3012;

    // 0x18228d56d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t347;
    *(uint8_t*)0x7fff001fed0e = t348;
    *(uint8_t*)0x7fff001fed0d = t349;
    *(uint8_t*)0x7fff001fed0c = t350;
    *(uint8_t*)0x7fff001fed0b = t351;
    *(uint8_t*)0x7fff001fed0a = t352;
    *(uint8_t*)0x7fff001fed09 = t353;
    *(uint64_t*)0x7fff001fed08 = v3025;

    // 0x18228d579: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t354;
    *(uint8_t*)0x7fff001fee1e = t355;
    *(uint8_t*)0x7fff001fee1d = t356;
    *(uint8_t*)0x7fff001fee1c = t357;
    *(uint8_t*)0x7fff001fee1b = t358;
    *(uint8_t*)0x7fff001fee1a = t359;
    *(uint8_t*)0x7fff001fee19 = t360;
    *(uint64_t*)0x7fff001fee18 = v3038;

    // 0x18228d582: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t361;
    *(uint8_t*)0x7fff001fee16 = t362;
    *(uint8_t*)0x7fff001fee15 = t363;
    *(uint8_t*)0x7fff001fee14 = t364;
    *(uint8_t*)0x7fff001fee13 = t365;
    *(uint8_t*)0x7fff001fee12 = t366;
    *(uint8_t*)0x7fff001fee11 = t367;
    *(uint64_t*)0x7fff001fee10 = v3051;

    // 0x18228d58b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t368;
    *(uint8_t*)0x7fff001fedee = t369;
    *(uint8_t*)0x7fff001feded = t370;
    *(uint8_t*)0x7fff001fedec = t371;
    *(uint8_t*)0x7fff001fedeb = t372;
    *(uint8_t*)0x7fff001fedea = t373;
    *(uint8_t*)0x7fff001fede9 = t374;
    *(uint64_t*)0x7fff001fede8 = v3064;

    // 0x18228d597: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t375;
    *(uint8_t*)0x7fff001fedd6 = t376;
    *(uint8_t*)0x7fff001fedd5 = t377;
    *(uint8_t*)0x7fff001fedd4 = t378;
    *(uint8_t*)0x7fff001fedd3 = t379;
    *(uint8_t*)0x7fff001fedd2 = t380;
    *(uint8_t*)0x7fff001fedd1 = t381;
    *(uint64_t*)0x7fff001fedd0 = v3077;

    // 0x18228d5a3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t382;
    *(uint8_t*)0x7fff001fed16 = t383;
    *(uint8_t*)0x7fff001fed15 = t384;
    *(uint8_t*)0x7fff001fed14 = t385;
    *(uint8_t*)0x7fff001fed13 = t386;
    *(uint8_t*)0x7fff001fed12 = t387;
    *(uint8_t*)0x7fff001fed11 = t388;
    *(uint64_t*)0x7fff001fed10 = v3090;

    // 0x18228d5b2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t389;
    *(uint8_t*)0x7fff001fedf6 = t390;
    *(uint8_t*)0x7fff001fedf5 = t391;
    *(uint8_t*)0x7fff001fedf4 = t392;
    *(uint8_t*)0x7fff001fedf3 = t393;
    *(uint8_t*)0x7fff001fedf2 = t394;
    *(uint8_t*)0x7fff001fedf1 = t395;
    *(uint64_t*)0x7fff001fedf0 = v3103;

    // 0x18228d5be: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3116;

    // 0x18228d5cd: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t396;
    *(uint8_t*)0x7fff001fed76 = t397;
    *(uint8_t*)0x7fff001fed75 = t398;
    *(uint8_t*)0x7fff001fed74 = t399;
    *(uint8_t*)0x7fff001fed73 = t400;
    *(uint8_t*)0x7fff001fed72 = t401;
    *(uint8_t*)0x7fff001fed71 = t402;
    *(uint64_t*)0x7fff001fed70 = v3129;

    // 0x18228d5dc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t403;
    *(uint8_t*)0x7fff001fede6 = t404;
    *(uint8_t*)0x7fff001fede5 = t405;
    *(uint8_t*)0x7fff001fede4 = t406;
    *(uint8_t*)0x7fff001fede3 = t407;
    *(uint8_t*)0x7fff001fede2 = t408;
    *(uint8_t*)0x7fff001fede1 = t409;
    *(uint64_t*)0x7fff001fede0 = v3142;

    // 0x18228d5e8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3155;

    // 0x18228d613: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x18228d62a: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18228d670: cmp r10, r9
    *(bytes<0>*)<sym> = v3308;

    // 0x18228d6db: mov qword ptr [rdx + rdi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3b;
    *(uint64_t*)0x18 = v3480;

    // 0x18228d6ff: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3507;

    // 0x18228d739: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x4d;
    *(uint8_t*)0x7fff001fed1e = 0xd7;
    *(uint8_t*)0x7fff001fed1d = 0xbe;
    *(uint8_t*)0x7fff001fed1c = 0xe0;
    *(uint8_t*)0x7fff001fed1b = 0x3b;
    *(uint8_t*)0x7fff001fed1a = 0x90;
    *(uint8_t*)0x7fff001fed19 = 0x1b;
    *(uint64_t*)0x7fff001fed18 = v3580;

    // 0x18228d743: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7 = 0x7a;
    *(uint8_t*)0x6 = 0xc6;
    *(uint8_t*)0x5 = 0x69;
    *(uint8_t*)0x4 = 0x11;
    *(uint8_t*)0x3 = 0x20;
    *(uint8_t*)0x2 = 0x4;
    *(uint8_t*)0x1 = 0xe4;
    *(uint64_t*)0x0 = v3599;

    // 0x18228d7be: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xa0;
    *(uint8_t*)0x7fff001fed66 = 0xfa;
    *(uint8_t*)0x7fff001fed65 = 0x64;
    *(uint8_t*)0x7fff001fed64 = 0xc2;
    *(uint8_t*)0x7fff001fed63 = 0xfa;
    *(uint8_t*)0x7fff001fed62 = 0x90;
    *(uint8_t*)0x7fff001fed61 = 0xf8;
    *(uint64_t*)0x7fff001fed60 = v3758;

    // 0x18228d7e9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t410;
    *(uint8_t*)0x7fff001fed7e = t411;
    *(uint8_t*)0x7fff001fed7d = t412;
    *(uint8_t*)0x7fff001fed7c = t413;
    *(uint8_t*)0x7fff001fed7b = t414;
    *(uint8_t*)0x7fff001fed7a = t415;
    *(uint8_t*)0x7fff001fed79 = t416;
    *(uint64_t*)0x7fff001fed78 = v3805;

    // 0x18228d804: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x6a;
    *(uint8_t*)0x7fff001fed26 = 0xe8;
    *(uint8_t*)0x7fff001fed25 = 0x82;
    *(uint8_t*)0x7fff001fed24 = 0x6;
    *(uint8_t*)0x7fff001fed23 = 0xf3;
    *(uint8_t*)0x7fff001fed22 = 0xd1;
    *(uint8_t*)0x7fff001fed21 = 0x84;
    *(uint64_t*)0x7fff001fed20 = v3832;

    // 0x18228d818: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x1821d3ba7 = t417;
    *(uint8_t*)0x1821d3ba6 = t418;
    *(uint8_t*)0x1821d3ba5 = t419;
    *(uint8_t*)0x1821d3ba4 = t420;
    *(uint8_t*)0x1821d3ba3 = t421;
    *(uint8_t*)0x1821d3ba2 = t422;
    *(uint8_t*)0x1821d3ba1 = t423;
    *(uint64_t*)0x1821d3ba0 = v3851;

    // 0x18228d894: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xbd;
    *(uint64_t*)0x7fff001fed28 = v3168;

    // 0x18228d8e0: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t424;
    *(uint8_t*)0x7fff001fed36 = t425;
    *(uint8_t*)0x7fff001fed35 = t426;
    *(uint8_t*)0x7fff001fed34 = t427;
    *(uint8_t*)0x7fff001fed33 = t428;
    *(uint8_t*)0x7fff001fed32 = t429;
    *(uint8_t*)0x7fff001fed31 = t430;
    *(uint64_t*)0x7fff001fed30 = v4073;

    // 0x18228d921: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t431;
    *(uint8_t*)0x7fff001fee06 = t432;
    *(uint8_t*)0x7fff001fee05 = t433;
    *(uint8_t*)0x7fff001fee04 = t434;
    *(uint8_t*)0x7fff001fee03 = t435;
    *(uint8_t*)0x7fff001fee02 = t436;
    *(uint8_t*)0x7fff001fee01 = t437;
    *(uint64_t*)0x7fff001fee00 = v4170;

    // 0x18228d933: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v4201;

    // 0x18228d968: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3890;

    // 0x18228d996: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4168;

    // 0x18228d99d: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t438;
    *(uint8_t*)0x7fff001fedae = t439;
    *(uint8_t*)0x7fff001fedad = t440;
    *(uint8_t*)0x7fff001fedac = t441;
    *(uint8_t*)0x7fff001fedab = t442;
    *(uint8_t*)0x7fff001fedaa = t443;
    *(uint8_t*)0x7fff001feda9 = t444;
    *(uint64_t*)0x7fff001feda8 = v4354;

    // 0x18228da22: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x18228daac: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4663;

    // 0x18228dab6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t445;
    *(uint8_t*)0x7fff001fed3e = t446;
    *(uint8_t*)0x7fff001fed3d = t447;
    *(uint8_t*)0x7fff001fed3c = t448;
    *(uint8_t*)0x7fff001fed3b = t449;
    *(uint8_t*)0x7fff001fed3a = t450;
    *(uint8_t*)0x7fff001fed39 = t451;
    *(uint64_t*)0x7fff001fed38 = v4680;

    // 0x18228db0b: cmp r13, rax
    *(bytes<0>*)<sym> = t452;

    // 0x18228db16: and eax, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x18228db1b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t454;
    *(uint8_t*)0x7fff001fedb6 = t455;
    *(uint8_t*)0x7fff001fedb5 = t456;
    *(uint8_t*)0x7fff001fedb4 = t457;
    *(uint8_t*)0x7fff001fedb3 = t458;
    *(uint8_t*)0x7fff001fedb2 = t459;
    *(uint8_t*)0x7fff001fedb1 = t460;
    *(uint64_t*)0x7fff001fedb0 = v4797;

    // 0x18228dbe5: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5029;

    // 0x18228dc35: cmp r13, rax
    *(bytes<0>*)<sym> = t461;

    // 0x18228dc60: movzx ecx, r12b
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x18228dc64: and esi, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x18228dc66: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t465;
    *(uint8_t*)0x7fff001fed4e = t466;
    *(uint8_t*)0x7fff001fed4d = t467;
    *(uint8_t*)0x7fff001fed4c = t468;
    *(uint8_t*)0x7fff001fed4b = t469;
    *(uint8_t*)0x7fff001fed4a = t470;
    *(uint8_t*)0x7fff001fed49 = t471;
    *(uint64_t*)0x7fff001fed48 = v5184;

    // 0x18228dd52: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5466;

    // 0x18228dd96: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x1821d3baf = t472;
    *(uint8_t*)0x1821d3bae = t473;
    *(uint8_t*)0x1821d3bad = t474;
    *(uint8_t*)0x1821d3bac = t475;
    *(uint8_t*)0x1821d3bab = t476;
    *(uint8_t*)0x1821d3baa = t477;
    *(uint8_t*)0x1821d3ba9 = t478;
    *(uint64_t*)0x1821d3ba8 = v5536;

    // 0x18228ddb1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xef8d2f7bd943ad8b;

    // 0x18228ddc5: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5590;

    // 0x18228df22: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5994;

    // 0x18228df3c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x7a;
    *(uint8_t*)0x7fff001fee2e = 0xc6;
    *(uint8_t*)0x7fff001fee2d = 0x69;
    *(uint8_t*)0x7fff001fee2c = 0x11;
    *(uint8_t*)0x7fff001fee2b = 0x20;
    *(uint8_t*)0x7fff001fee2a = 0x4;
    *(uint8_t*)0x7fff001fee29 = 0xe4;
    *(uint64_t*)0x7fff001fee28 = v6029;

    // 0x18228df55: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6046;

    // 0x18228df67: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6063;

    // 0x18228dfde: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6125;

    // 0x18228dfeb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t479;
    *(uint8_t*)0x7fff001fedbe = t480;
    *(uint8_t*)0x7fff001fedbd = t481;
    *(uint8_t*)0x7fff001fedbc = t482;
    *(uint8_t*)0x7fff001fedbb = t483;
    *(uint8_t*)0x7fff001fedba = t484;
    *(uint8_t*)0x7fff001fedb9 = t485;
    *(uint64_t*)0x7fff001fedb8 = v6230;

    // 0x18228e028: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6294;

    // 0x18228e049: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xd0;
    *(uint8_t*)0x7fff001fedc6 = 0x7b;
    *(uint8_t*)0x7fff001fedc5 = 0x2b;
    *(uint8_t*)0x7fff001fedc4 = 0xe5;
    *(uint8_t*)0x7fff001fedc3 = 0xfc;
    *(uint8_t*)0x7fff001fedc2 = 0xa8;
    *(uint8_t*)0x7fff001fedc1 = 0xe5;
    *(uint64_t*)0x7fff001fedc0 = v6323;

    // 0x18228e05d: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6355;

    // 0x18228e09d: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t486;
    *(uint8_t*)0x7fff001fee46 = t487;
    *(uint8_t*)0x7fff001fee45 = t488;
    *(uint8_t*)0x7fff001fee44 = t489;
    *(uint8_t*)0x7fff001fee43 = t490;
    *(uint8_t*)0x7fff001fee42 = t491;
    *(uint8_t*)0x7fff001fee41 = t492;
    *(uint64_t*)0x7fff001fee40 = v6238;

    // 0x18228e0a0: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t493;
    *(uint8_t*)0x7fff001fee4e = t494;
    *(uint8_t*)0x7fff001fee4d = t495;
    *(uint8_t*)0x7fff001fee4c = t496;
    *(uint8_t*)0x7fff001fee4b = t497;
    *(uint8_t*)0x7fff001fee4a = t498;
    *(uint8_t*)0x7fff001fee49 = t499;
    *(uint64_t*)0x7fff001fee48 = v6428;

    // 0x18228e0af: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t500;
    *(uint8_t*)0x7fff001fee1e = t501;
    *(uint8_t*)0x7fff001fee1d = t502;
    *(uint8_t*)0x7fff001fee1c = t503;
    *(uint8_t*)0x7fff001fee1b = t504;
    *(uint8_t*)0x7fff001fee1a = t505;
    *(uint8_t*)0x7fff001fee19 = t506;
    *(uint64_t*)0x7fff001fee18 = v6464;

    // 0x18228e0d6: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t507;
    *(uint8_t*)0x7fff001fedd6 = t508;
    *(uint8_t*)0x7fff001fedd5 = t509;
    *(uint8_t*)0x7fff001fedd4 = t510;
    *(uint8_t*)0x7fff001fedd3 = t511;
    *(uint8_t*)0x7fff001fedd2 = t512;
    *(uint8_t*)0x7fff001fedd1 = t513;
    *(uint64_t*)0x7fff001fedd0 = v6515;

    // 0x18228e113: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t514;
    *(uint8_t*)0x7fff001fedee = t515;
    *(uint8_t*)0x7fff001feded = t516;
    *(uint8_t*)0x7fff001fedec = t517;
    *(uint8_t*)0x7fff001fedeb = t518;
    *(uint8_t*)0x7fff001fedea = t519;
    *(uint8_t*)0x7fff001fede9 = t520;
    *(uint64_t*)0x7fff001fede8 = v6588;

    // 0x18228e121: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t521;
    *(uint8_t*)0x7fff001fed96 = t522;
    *(uint8_t*)0x7fff001fed95 = t523;
    *(uint8_t*)0x7fff001fed94 = t524;
    *(uint8_t*)0x7fff001fed93 = t525;
    *(uint8_t*)0x7fff001fed92 = t526;
    *(uint8_t*)0x7fff001fed91 = t527;
    *(uint64_t*)0x7fff001fed90 = v6613;

    // 0x18228e140: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t528;
    *(uint8_t*)0x7fff001fede6 = t529;
    *(uint8_t*)0x7fff001fede5 = t530;
    *(uint8_t*)0x7fff001fede4 = t531;
    *(uint8_t*)0x7fff001fede3 = t532;
    *(uint8_t*)0x7fff001fede2 = t533;
    *(uint8_t*)0x7fff001fede1 = t534;
    *(uint64_t*)0x7fff001fede0 = v6664;

    // 0x18228e1b5: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t535;
    *(uint8_t*)0x7fff001feda6 = t536;
    *(uint8_t*)0x7fff001feda5 = t537;
    *(uint8_t*)0x7fff001feda4 = t538;
    *(uint8_t*)0x7fff001feda3 = t539;
    *(uint8_t*)0x7fff001feda2 = t540;
    *(uint8_t*)0x7fff001feda1 = t541;
    *(uint64_t*)0x7fff001feda0 = v6781;

    // 0x18228e1c2: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t542;
    *(uint8_t*)0x7fff001fedf6 = t543;
    *(uint8_t*)0x7fff001fedf5 = t544;
    *(uint8_t*)0x7fff001fedf4 = t545;
    *(uint8_t*)0x7fff001fedf3 = t546;
    *(uint8_t*)0x7fff001fedf2 = t547;
    *(uint8_t*)0x7fff001fedf1 = t548;
    *(uint64_t*)0x7fff001fedf0 = v6800;

    // 0x18228e1e1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xb2;
    *(uint8_t*)0x7fff001fedb6 = 0x28;
    *(uint8_t*)0x7fff001fedb5 = 0x41;
    *(uint8_t*)0x7fff001fedb4 = 0x1f;
    *(uint8_t*)0x7fff001fedb3 = 0xc4;
    *(uint8_t*)0x7fff001fedb2 = 0x6f;
    *(uint8_t*)0x7fff001fedb1 = 0xe4;
    *(uint64_t*)0x7fff001fedb0 = v6835;

    // 0x18228e1fa: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t549;
    *(uint8_t*)0x7fff001fedce = t550;
    *(uint8_t*)0x7fff001fedcd = t551;
    *(uint8_t*)0x7fff001fedcc = t552;
    *(uint8_t*)0x7fff001fedcb = t553;
    *(uint8_t*)0x7fff001fedca = t554;
    *(uint8_t*)0x7fff001fedc9 = t555;
    *(uint64_t*)0x7fff001fedc8 = v6652;

    // 0x18228e201: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t556;
    *(uint8_t*)0x7fff001fedee = t557;
    *(uint8_t*)0x7fff001feded = t558;
    *(uint8_t*)0x7fff001fedec = t559;
    *(uint8_t*)0x7fff001fedeb = t560;
    *(uint8_t*)0x7fff001fedea = t561;
    *(uint8_t*)0x7fff001fede9 = t562;
    *(uint64_t*)0x7fff001fede8 = v6885;

    // 0x18228e20f: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t563;
    *(uint8_t*)0x7fff001fed76 = t564;
    *(uint8_t*)0x7fff001fed75 = t565;
    *(uint8_t*)0x7fff001fed74 = t566;
    *(uint8_t*)0x7fff001fed73 = t567;
    *(uint8_t*)0x7fff001fed72 = t568;
    *(uint8_t*)0x7fff001fed71 = t569;
    *(uint64_t*)0x7fff001fed70 = v6910;

    // 0x18228e21a: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t570;
    *(uint8_t*)0x7fff001fee0e = t571;
    *(uint8_t*)0x7fff001fee0d = t572;
    *(uint8_t*)0x7fff001fee0c = t573;
    *(uint8_t*)0x7fff001fee0b = t574;
    *(uint8_t*)0x7fff001fee0a = t575;
    *(uint8_t*)0x7fff001fee09 = t576;
    *(uint64_t*)0x7fff001fee08 = v6929;

    // 0x18228e225: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t577;
    *(uint8_t*)0x7fff001fede6 = t578;
    *(uint8_t*)0x7fff001fede5 = t579;
    *(uint8_t*)0x7fff001fede4 = t580;
    *(uint8_t*)0x7fff001fede3 = t581;
    *(uint8_t*)0x7fff001fede2 = t582;
    *(uint8_t*)0x7fff001fede1 = t583;
    *(uint64_t*)0x7fff001fede0 = v6946;

    // 0x18228e22d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t584;
    *(uint8_t*)0x7fff001fee26 = t585;
    *(uint8_t*)0x7fff001fee25 = t586;
    *(uint8_t*)0x7fff001fee24 = t587;
    *(uint8_t*)0x7fff001fee23 = t588;
    *(uint8_t*)0x7fff001fee22 = t589;
    *(uint8_t*)0x7fff001fee21 = t590;
    *(uint64_t*)0x7fff001fee20 = v6965;

    // 0x18228e242: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t591;
    *(uint8_t*)0x7fff001fed9e = t592;
    *(uint8_t*)0x7fff001fed9d = t593;
    *(uint8_t*)0x7fff001fed9c = t594;
    *(uint8_t*)0x7fff001fed9b = t595;
    *(uint8_t*)0x7fff001fed9a = t596;
    *(uint8_t*)0x7fff001fed99 = t597;
    *(uint64_t*)0x7fff001fed98 = v6990;

    // 0x18228e25d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t598;
    *(uint8_t*)0x7fff001fee1e = t599;
    *(uint8_t*)0x7fff001fee1d = t600;
    *(uint8_t*)0x7fff001fee1c = t601;
    *(uint8_t*)0x7fff001fee1b = t602;
    *(uint8_t*)0x7fff001fee1a = t603;
    *(uint8_t*)0x7fff001fee19 = t604;
    *(uint64_t*)0x7fff001fee18 = v7023;

    // 0x18228e2b1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t605;
    *(uint8_t*)0x7fff001fed7e = t606;
    *(uint8_t*)0x7fff001fed7d = t607;
    *(uint8_t*)0x7fff001fed7c = t608;
    *(uint8_t*)0x7fff001fed7b = t609;
    *(uint8_t*)0x7fff001fed7a = t610;
    *(uint8_t*)0x7fff001fed79 = t611;
    *(uint64_t*)0x7fff001fed78 = v7123;

    // 0x18228e2ce: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t612;
    *(uint8_t*)0x7fff001fedfe = t613;
    *(uint8_t*)0x7fff001fedfd = t614;
    *(uint8_t*)0x7fff001fedfc = t615;
    *(uint8_t*)0x7fff001fedfb = t616;
    *(uint8_t*)0x7fff001fedfa = t617;
    *(uint8_t*)0x7fff001fedf9 = t618;
    *(uint64_t*)0x7fff001fedf8 = v7162;

    // 0x18228e2e7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t619;
    *(uint8_t*)0x7fff001fed8e = t620;
    *(uint8_t*)0x7fff001fed8d = t621;
    *(uint8_t*)0x7fff001fed8c = t622;
    *(uint8_t*)0x7fff001fed8b = t623;
    *(uint8_t*)0x7fff001fed8a = t624;
    *(uint8_t*)0x7fff001fed89 = t625;
    *(uint64_t*)0x7fff001fed88 = v7195;

    // 0x18228e326: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t626;
    *(uint8_t*)0x7fff001fee76 = t627;
    *(uint8_t*)0x7fff001fee75 = t628;
    *(uint8_t*)0x7fff001fee74 = t629;
    *(uint8_t*)0x7fff001fee73 = t630;
    *(uint8_t*)0x7fff001fee72 = t631;
    *(uint8_t*)0x7fff001fee71 = t632;
    *(uint64_t*)0x7fff001fee70 = v7281;

    // 0x18228e332: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t633;
    *(uint8_t*)0x7fff001fee96 = t634;
    *(uint8_t*)0x7fff001fee95 = t635;
    *(uint8_t*)0x7fff001fee94 = t636;
    *(uint8_t*)0x7fff001fee93 = t637;
    *(uint8_t*)0x7fff001fee92 = t638;
    *(uint8_t*)0x7fff001fee91 = t639;
    *(uint64_t*)0x7fff001fee90 = v7302;

    // 0x18228e385: mov qword ptr [r12 + 0x68], r14
    *(uint8_t*)0x7fff001feeaf = t640;
    *(uint8_t*)0x7fff001feeae = t641;
    *(uint8_t*)0x7fff001feead = t642;
    *(uint8_t*)0x7fff001feeac = t643;
    *(uint8_t*)0x7fff001feeab = t644;
    *(uint8_t*)0x7fff001feeaa = t645;
    *(uint8_t*)0x7fff001feea9 = t646;
    *(uint64_t*)0x7fff001feea8 = v7419;

    // 0x18228e3bc: mov qword ptr [r12 + 0x118], rbx
    *(uint8_t*)0x7fff001fef5f = t647;
    *(uint8_t*)0x7fff001fef5e = t648;
    *(uint8_t*)0x7fff001fef5d = t649;
    *(uint8_t*)0x7fff001fef5c = t650;
    *(uint8_t*)0x7fff001fef5b = t651;
    *(uint8_t*)0x7fff001fef5a = t652;
    *(uint8_t*)0x7fff001fef59 = t653;
    *(uint64_t*)0x7fff001fef58 = v7488;

    // 0x18228e421: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t654;
    *(uint8_t*)0x7fff001fefa6 = t655;
    *(uint8_t*)0x7fff001fefa5 = t656;
    *(uint8_t*)0x7fff001fefa4 = t657;
    *(uint8_t*)0x7fff001fefa3 = t658;
    *(uint8_t*)0x7fff001fefa2 = t659;
    *(uint8_t*)0x7fff001fefa1 = t660;
    *(uint64_t*)0x7fff001fefa0 = v7623;

    // 0x18228e467: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t661;
    *(uint8_t*)0x7fff001fefae = t662;
    *(uint8_t*)0x7fff001fefad = t663;
    *(uint8_t*)0x7fff001fefac = t664;
    *(uint8_t*)0x7fff001fefab = t665;
    *(uint8_t*)0x7fff001fefaa = t666;
    *(uint8_t*)0x7fff001fefa9 = t667;
    *(uint64_t*)0x7fff001fefa8 = v7730;

    // 0x18228e4c3: mov qword ptr [r12 + 0x188], r13
    *(uint8_t*)0x7fff001fefcf = t668;
    *(uint8_t*)0x7fff001fefce = t669;
    *(uint8_t*)0x7fff001fefcd = t670;
    *(uint8_t*)0x7fff001fefcc = t671;
    *(uint8_t*)0x7fff001fefcb = t672;
    *(uint8_t*)0x7fff001fefca = t673;
    *(uint8_t*)0x7fff001fefc9 = t674;
    *(uint64_t*)0x7fff001fefc8 = v7844;

    // 0x18228e4e3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t675;
    *(uint8_t*)0x7fff001fefde = t676;
    *(uint8_t*)0x7fff001fefdd = t677;
    *(uint8_t*)0x7fff001fefdc = t678;
    *(uint8_t*)0x7fff001fefdb = t679;
    *(uint8_t*)0x7fff001fefda = t680;
    *(uint8_t*)0x7fff001fefd9 = t681;
    *(uint64_t*)0x7fff001fefd8 = v7873;

    // 0x18221bf69: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x18221bf6e;

    // 0x18221bf76: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x18221bf7b;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t682;
    *(uint8_t*)0x7fff001feff6 = t683;
    *(uint8_t*)0x7fff001feff5 = t684;
    *(uint8_t*)0x7fff001feff4 = t685;
    *(uint8_t*)0x7fff001feff3 = t686;
    *(uint8_t*)0x7fff001feff2 = t687;
    *(uint8_t*)0x7fff001feff1 = t688;
    *(uint64_t*)0x7fff001feff0 = v8028;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t689;
    *(uint8_t*)0x7fff001fefee = t690;
    *(uint8_t*)0x7fff001fefed = t691;
    *(uint8_t*)0x7fff001fefec = t692;
    *(uint8_t*)0x7fff001fefeb = t693;
    *(uint8_t*)0x7fff001fefea = t694;
    *(uint8_t*)0x7fff001fefe9 = t695;
    *(uint64_t*)0x7fff001fefe8 = v8018;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t696;
    *(uint8_t*)0x7fff001fefe6 = t697;
    *(uint8_t*)0x7fff001fefe5 = t698;
    *(uint8_t*)0x7fff001fefe4 = t699;
    *(uint8_t*)0x7fff001fefe3 = t700;
    *(uint8_t*)0x7fff001fefe2 = t701;
    *(uint8_t*)0x7fff001fefe1 = t702;
    *(uint64_t*)0x7fff001fefe0 = v7984;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v8040;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t703;
```

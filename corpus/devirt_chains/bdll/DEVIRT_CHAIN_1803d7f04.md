# Devirtualized pseudocode — chain bdll_1803d7f04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d7f04` |
| seed | `0x482b453f5d6d53df` |
| insns_emulated | `3784` |
| expected_insns | `1035` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b4b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 6556 |
| stmts after lifting | 2447 |
| constant-only writes before fold | 1309 |
| constant-only writes after fold  | 1309 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 693 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b4d
```

## CSE common sub-expressions

```
    t1 = (v2821 - v2819)
    t2 = (v2844 + v2823)
    t3 = (v2861 ^ v2859)
    t4 = (v2863 * v2859)
    t5 = (v2874 >> 0x3c)
    t6 = (v2883 >> 0x20)
    t7 = (v2885 >> (zext<64>(extract<7:0>(v2876)) & 0x3f))
    t8 = (v2899 + v2851)
    t9 = (v2892 ^ v2870)
   t10 = (v2909 * v2859)
   t11 = (v2922 ^ v2920)
   t12 = (v2924 * v2920)
   t13 = (v2935 >> 0x3c)
   t14 = (v2944 >> 0x20)
   t15 = (v2946 >> (zext<64>(extract<7:0>(v2937)) & 0x3f))
   t16 = (v2953 ^ v2931)
   t17 = (v2960 * v2920)
   t18 = (v2967 ^ v2916)
   t19 = (v2980 ^ v2978)
   t20 = (v2995 * v2978)
   t21 = (v3006 >> 0x3c)
   t22 = (v3015 >> 0x20)
   t23 = (v3017 >> (zext<64>(extract<7:0>(v3008)) & 0x3f))
   t24 = (v3031 ^ v2971)
   t25 = (v3024 ^ v3002)
   t26 = (v3044 * v2978)
   t27 = (v3060 ^ v2916)
   t28 = (v3082 ^ v3064)
   t29 = (v3084 | v3033)
   t30 = concat(0x0, ((v3144 == 1) ? 0x1 : 0x0))
   t31 = (v2982 ^ v3148)
   t32 = (v3150 * v3148)
   t33 = (v3161 >> 0x3c)
   t34 = (v3170 >> 0x20)
   t35 = (v3172 >> (zext<64>(extract<7:0>(v3163)) & 0x3f))
   t36 = (v3179 ^ v3157)
   t37 = (v3186 * v3148)
   t38 = (v3193 ^ v2916)
   t39 = concat(0x0, ((v3219 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3223)
   t41 = (v3265 * v3263)
   t42 = (v3267 + v2234)
   t43 = (v3445 + v2794)
   t44 = (v3530 + v3480)
   t45 = (v3724 + v2823)
   t46 = (v3739 + v3731)
   t47 = (v3766 * v3675)
   t48 = (v3783 & v3753)
   t49 = (v3768 >> 0x26)
   t50 = zext<?>(v3827)
   t51 = (v3836 << 0x26)
   t52 = (v3838 | v3785)
   t53 = (v3946 + v2794)
   t54 = -(v3964)
   t55 = (v3972 + v2782)
   t56 = (v3980 + 0xfffffffffffffe80)
   t57 = (v3996 + v3988)
   t58 = (v4021 >> 0x26)
   t59 = (v4030 * v3675)
   t60 = (v4036 >> 0x26)
   t61 = (v4073 & v3753)
   t62 = (v4092 & v3753)
   t63 = concat(0x0, (((~(v4110) & ~(v4114)) == 1) ? 0x1 : 0x0))
   t64 = (v4084 + v4032)
   t65 = (v4118 & v3753)
   t66 = zext<?>(v4133)
   t67 = zext<?>(v4150)
   t68 = zext<?>(v4167)
   t69 = zext<?>(v4186)
   t70 = zext<?>(v4194)
   t71 = (v3647 >> 0x3f)
   t72 = zext<?>(v4209)
   t73 = zext<?>(v4217)
   t74 = concat(extract<63:8>(v4218), (extract<7:0>(v4217) ^ extract<7:0>(v4202)))
   t75 = zext<?>(v4232)
   t76 = concat(extract<63:8>(v4233), (extract<7:0>(v4202) ^ extract<7:0>(v4194)))
   t77 = concat(extract<63:8>(v4233), ((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))))
   t78 = concat(extract<63:8>(v4233), (((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ extract<7:0>(v4194)))
   t79 = (v4176 << 0x26)
   t80 = (v4256 | v4126)
   t81 = (v4272 ^ v4270)
   t82 = (v4274 * v4270)
   t83 = (v4285 >> 0x3c)
   t84 = (v4294 >> 0x20)
   t85 = (v4296 >> (zext<64>(extract<7:0>(v4287)) & 0x3f))
   t86 = (v4312 ^ v4310)
   t87 = (v4314 * v4310)
   t88 = (v4325 >> 0x3c)
   t89 = (v4334 >> 0x20)
   t90 = (v4336 >> (zext<64>(extract<7:0>(v4327)) & 0x3f))
   t91 = (v4303 ^ v4281)
   t92 = (v4350 * v4270)
   t93 = (v4343 ^ v4321)
   t94 = (v4361 * v4310)
   t95 = (v4357 ^ v4368)
   t96 = (v4379 ^ v4372)
   t97 = (v4390 ^ v4388)
   t98 = (v4392 * v4388)
   t99 = (v4403 >> 0x3c)
  t100 = (v4412 >> 0x20)
  t101 = (v4414 >> (zext<64>(extract<7:0>(v4405)) & 0x3f))
  t102 = (v4421 ^ v4399)
  t103 = (v4428 * v4388)
  t104 = (v4435 ^ v4368)
  t105 = (v4446 ^ v4439)
  t106 = (v4448 | v4381)
  t107 = (v4263 ^ v4462)
  t108 = (v4464 * v4462)
  t109 = (v4475 >> 0x3c)
  t110 = (v4484 >> 0x20)
  t111 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
  t112 = (v4493 ^ v4471)
  t113 = (v4500 * v4462)
  t114 = (v4507 ^ v4368)
  t115 = (v4518 ^ v4511)
  t116 = (v4520 | v4455)
  t117 = concat(extract<63:8>(v4233), ~((((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ extract<7:0>(v4194))))
  t118 = concat(extract<63:8>(v4527), ((v4532 == 0) ? 0x1 : 0x0))
  t119 = concat(extract<63:8>(v4527), (((v4532 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ extract<7:0>(v4194)))))
  t120 = concat(extract<63:8>(v4202), (extract<7:0>(v4202) ^ (((v4532 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ extract<7:0>(v4194))))))
  t121 = concat(extract<63:8>(v4202), ((extract<7:0>(v4202) ^ (((v4532 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ extract<7:0>(v4194))))) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))))
  t122 = (v4559 - v4561)
  t123 = (v4563 + v3946)
  t124 = (v4571 - v3894)
  t125 = (v4579 - v4017)
  t126 = (v4595 + v4587)
  t127 = concat(extract<63:8>(v4202), (((extract<7:0>(v4202) ^ (((v4532 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ extract<7:0>(v4194))))) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ (((v4532 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ extract<7:0>(v4194))))))
  t128 = zext<?>(v4613)
  t129 = (v4627 * v4614)
  t130 = (v4597 + v4629)
  t131 = (v4806 ^ v4804)
  t132 = (v4808 * v4804)
  t133 = (v4819 >> 0x3c)
  t134 = (v4828 >> 0x20)
  t135 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
  t136 = (v4837 ^ v4815)
  t137 = (v4844 * v4804)
  t138 = (v4851 ^ v2916)
  t139 = (v4979 + v4862)
  t140 = (v4981 * v3224)
  t141 = (v5028 - v4989)
  t142 = (v5038 + v4989)
  t143 = (v5392 - v5384)
  t144 = (v5402 + v5394)
  t145 = (v5557 - v5476)
  t146 = (v5881 - v5476)
  t147 = (v5883 - v5580)
  t148 = (v5939 + v5891)
  t149 = (v5476 + v5580)
  t150 = (v6217 - v6207)
  t151 = (v6250 - v6242)
  t152 = (v5476 + v3569)
  t153 = (v6260 + v5580)
  t154 = (v6292 + v6284)
  t155 = concat(extract<63:8>(v6302), v4612)
  t156 = zext<?>(v6311)
  t157 = (v6493 - v6491)
  t158 = (v6523 - v6491)
  t159 = (v6525 - v6519)
  t160 = (v6543 + v6535)
  t161 = (v6533 + v6557)
  t162 = -(v6557)
  t163 = (v6646 * v6648)
  t164 = (v6650 - v6654)
  t165 = (v6666 + v6654)
  t166 = (v6687 - v6670)
  t167 = (v6689 + v6680)
  t168 = (v6705 - v6670)
  t169 = (v6737 + v6729)
  t170 = (v6747 * v6749)
  t171 = (v6755 * v6749)
  t172 = (v6751 - v6721)
  t173 = (v6757 - v6721)
  t174 = (v6721 + v6761)
  t175 = (v6765 - v6761)
  t176 = (v6773 - v6761)
  t177 = (v6870 * v6872)
  t178 = (v6874 - v6878)
  t179 = (v6872 - v6878)
  t180 = (v6892 - v6888)
  t181 = (v6930 + v6914)
  t182 = -(v6914)
  t183 = (v6932 + v6948)
  t184 = (v6922 - v6948)
  t185 = (v6993 * v6991)
  t186 = (v7511 + v7513)
  t187 = (v7517 - v7515)
  t188 = (v7515 + v7529)
  t189 = (v7529 + v7513)
  t190 = (v7549 - v7533)
  t191 = (v7581 - v7565)
  t192 = (v7605 - v7597)
  t193 = (v7637 - v7629)
  t194 = (v7647 + v7629)
  t195 = (v7820 * v3224)
  t196 = (v7832 + v7828)
  t197 = (v7828 - v7842)
  t198 = (v7854 + v7846)
  t199 = (v7876 + v7868)
  t200 = (v7868 - v7886)
  t201 = (v7898 + v7890)
  t202 = (v7920 + v7912)
  t203 = (v7944 + v7934)
  t204 = (v7842 + v3271)
  t205 = (v7966 + v7886)
  t206 = (v7998 + v6327)
  t207 = (v8014 + v8006)
  t208 = (v8242 * v8240)
  t209 = (v8248 >> 0x20)
  t210 = (v8257 >> 0x3c)
  t211 = (v8250 >> (zext<64>(extract<7:0>(v8259)) & 0x3f))
  t212 = (v8244 ^ v8266)
  t213 = (v8304 * v8240)
  t214 = (v8311 ^ v8078)
  t215 = (v8366 * v8315)
  t216 = (v8372 ^ v8368)
  t217 = zext<?>(v8394)
  t218 = (v8404 * v8315)
  t219 = (v8410 ^ v8406)
  t220 = (((~(v8459) & ~(v8463)) == 1) ? v8412 : v8455)
  t221 = (v8467 * v8315)
  t222 = (v8473 ^ v8078)
  t223 = (v8486 ^ v8469)
  t224 = (v8500 * v8315)
  t225 = (v8506 - v8502)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2247)
  t283 = extract<55:48>(v2247)
  t284 = extract<47:40>(v2247)
  t285 = extract<39:32>(v2247)
  t286 = extract<31:24>(v2247)
  t287 = extract<23:16>(v2247)
  t288 = extract<15:8>(v2247)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2823)
  t311 = extract<55:48>(v2823)
  t312 = extract<47:40>(v2823)
  t313 = extract<39:32>(v2823)
  t314 = extract<31:24>(v2823)
  t315 = extract<23:16>(v2823)
  t316 = extract<15:8>(v2823)
  t317 = extract<63:56>(v2792)
  t318 = extract<55:48>(v2792)
  t319 = extract<47:40>(v2792)
  t320 = extract<39:32>(v2792)
  t321 = extract<31:24>(v2792)
  t322 = extract<23:16>(v2792)
  t323 = extract<15:8>(v2792)
  t324 = extract<63:56>(v2916)
  t325 = extract<55:48>(v2916)
  t326 = extract<47:40>(v2916)
  t327 = extract<39:32>(v2916)
  t328 = extract<31:24>(v2916)
  t329 = extract<23:16>(v2916)
  t330 = extract<15:8>(v2916)
  t331 = (v3197 - v3204)
  t332 = (extract<31:0>(v3221) & extract<31:0>(v3146))
  t333 = extract<63:56>(v3224)
  t334 = extract<55:48>(v3224)
  t335 = extract<47:40>(v3224)
  t336 = extract<39:32>(v3224)
  t337 = extract<31:24>(v3223)
  t338 = extract<23:16>(v3223)
  t339 = extract<15:8>(v3223)
  t340 = extract<63:56>(v3271)
  t341 = extract<55:48>(v3271)
  t342 = extract<47:40>(v3271)
  t343 = extract<39:32>(v3271)
  t344 = extract<31:24>(v3271)
  t345 = extract<23:16>(v3271)
  t346 = extract<15:8>(v3271)
  t347 = extract<63:56>(v2794)
  t348 = extract<55:48>(v2794)
  t349 = extract<47:40>(v2794)
  t350 = extract<39:32>(v2794)
  t351 = extract<31:24>(v2794)
  t352 = extract<23:16>(v2794)
  t353 = extract<15:8>(v2794)
  t354 = extract<63:56>(v3595)
  t355 = extract<55:48>(v3595)
  t356 = extract<47:40>(v3595)
  t357 = extract<39:32>(v3595)
  t358 = extract<31:24>(v3595)
  t359 = extract<23:16>(v3595)
  t360 = extract<15:8>(v3595)
  t361 = extract<63:56>(v3608)
  t362 = extract<55:48>(v3608)
  t363 = extract<47:40>(v3608)
  t364 = extract<39:32>(v3608)
  t365 = extract<31:24>(v3608)
  t366 = extract<23:16>(v3608)
  t367 = extract<15:8>(v3608)
  t368 = extract<63:56>(v3621)
  t369 = extract<55:48>(v3621)
  t370 = extract<47:40>(v3621)
  t371 = extract<39:32>(v3621)
  t372 = extract<31:24>(v3621)
  t373 = extract<23:16>(v3621)
  t374 = extract<15:8>(v3621)
  t375 = extract<63:56>(v3634)
  t376 = extract<55:48>(v3634)
  t377 = extract<47:40>(v3634)
  t378 = extract<39:32>(v3634)
  t379 = extract<31:24>(v3634)
  t380 = extract<23:16>(v3634)
  t381 = extract<15:8>(v3634)
  t382 = extract<63:56>(v3649)
  t383 = extract<55:48>(v3649)
  t384 = extract<47:40>(v3649)
  t385 = extract<39:32>(v3649)
  t386 = extract<31:24>(v3649)
  t387 = extract<23:16>(v3649)
  t388 = extract<15:8>(v3649)
  t389 = extract<63:56>(v3662)
  t390 = extract<55:48>(v3662)
  t391 = extract<47:40>(v3662)
  t392 = extract<39:32>(v3662)
  t393 = extract<31:24>(v3662)
  t394 = extract<23:16>(v3662)
  t395 = extract<15:8>(v3662)
  t396 = extract<63:56>(v3675)
  t397 = extract<55:48>(v3675)
  t398 = extract<47:40>(v3675)
  t399 = extract<39:32>(v3675)
  t400 = extract<31:24>(v3675)
  t401 = extract<23:16>(v3675)
  t402 = extract<15:8>(v3675)
  t403 = (extract<31:0>(v3812) + zext<?>(v3821))
  t404 = extract<63:56>(v3845)
  t405 = extract<55:48>(v3845)
  t406 = extract<47:40>(v3845)
  t407 = extract<39:32>(v3845)
  t408 = extract<31:24>(v3845)
  t409 = extract<23:16>(v3845)
  t410 = extract<15:8>(v3845)
  t411 = extract<63:56>(v3998)
  t412 = extract<55:48>(v3998)
  t413 = extract<47:40>(v3998)
  t414 = extract<39:32>(v3998)
  t415 = extract<31:24>(v3998)
  t416 = extract<23:16>(v3998)
  t417 = extract<15:8>(v3998)
  t418 = (v4075 - v4094)
  t419 = (extract<31:0>(v4038) + extract<31:0>(v4023))
  t420 = (v4126 - v4094)
  t421 = ((v4133 + extract<31:0>(v4116)) + zext<?>(v4144))
  t422 = ((v4150 + 0xffffffff) + 0x1)
  t423 = (v4167 >> 0x19)
  t424 = (v4186 & 0x1)
  t425 = (v3827 >> 0x19)
  t426 = (v4209 & 0x1)
  t427 = extract<31:0>(v4202)
  t428 = (((extract<7:0>(v4202) ^ (((v4532 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ extract<7:0>(v4194))))) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ (((v4532 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4202) ^ extract<7:0>(v4194)) & (extract<7:0>(v4217) ^ extract<7:0>(v4202))) ^ extract<7:0>(v4194)))))
  t429 = zext<?>(v4612)
  t430 = extract<63:56>(v4614)
  t431 = extract<55:48>(v4614)
  t432 = extract<47:40>(v4614)
  t433 = extract<39:32>(v4614)
  t434 = extract<31:24>(v4613)
  t435 = extract<23:16>(v4613)
  t436 = extract<15:8>(v4613)
  t437 = extract<63:56>(v4855)
  t438 = extract<55:48>(v4855)
  t439 = extract<47:40>(v4855)
  t440 = extract<39:32>(v4855)
  t441 = extract<31:24>(v4855)
  t442 = extract<23:16>(v4855)
  t443 = extract<15:8>(v4855)
  t444 = extract<63:56>(v6327)
  t445 = extract<55:48>(v6327)
  t446 = extract<47:40>(v6327)
  t447 = extract<39:32>(v6327)
  t448 = extract<31:24>(v6327)
  t449 = extract<23:16>(v6327)
  t450 = extract<15:8>(v6327)
  t451 = extract<63:56>(v6335)
  t452 = extract<55:48>(v6335)
  t453 = extract<47:40>(v6335)
  t454 = extract<39:32>(v6335)
  t455 = extract<31:24>(v6335)
  t456 = extract<23:16>(v6335)
  t457 = extract<15:8>(v6335)
  t458 = extract<63:56>(v6585)
  t459 = extract<55:48>(v6585)
  t460 = extract<47:40>(v6585)
  t461 = extract<39:32>(v6585)
  t462 = extract<31:24>(v6585)
  t463 = extract<23:16>(v6585)
  t464 = extract<15:8>(v6585)
  t465 = extract<63:56>(v6851)
  t466 = extract<55:48>(v6851)
  t467 = extract<47:40>(v6851)
  t468 = extract<39:32>(v6851)
  t469 = extract<31:24>(v6851)
  t470 = extract<23:16>(v6851)
  t471 = extract<15:8>(v6851)
  t472 = extract<63:56>(v6972)
  t473 = extract<55:48>(v6972)
  t474 = extract<47:40>(v6972)
  t475 = extract<39:32>(v6972)
  t476 = extract<31:24>(v6972)
  t477 = extract<23:16>(v6972)
  t478 = extract<15:8>(v6972)
  t479 = extract<63:56>(v7003)
  t480 = extract<55:48>(v7003)
  t481 = extract<47:40>(v7003)
  t482 = extract<39:32>(v7003)
  t483 = extract<31:24>(v7003)
  t484 = extract<23:16>(v7003)
  t485 = extract<15:8>(v7003)
  t486 = extract<63:56>(v7661)
  t487 = extract<55:48>(v7661)
  t488 = extract<47:40>(v7661)
  t489 = extract<39:32>(v7661)
  t490 = extract<31:24>(v7661)
  t491 = extract<23:16>(v7661)
  t492 = extract<15:8>(v7661)
  t493 = extract<63:56>(v8072)
  t494 = extract<55:48>(v8072)
  t495 = extract<47:40>(v8072)
  t496 = extract<39:32>(v8072)
  t497 = extract<31:24>(v8072)
  t498 = extract<23:16>(v8072)
  t499 = extract<15:8>(v8072)
  t500 = extract<63:56>(v8076)
  t501 = extract<55:48>(v8076)
  t502 = extract<47:40>(v8076)
  t503 = extract<39:32>(v8076)
  t504 = extract<31:24>(v8076)
  t505 = extract<23:16>(v8076)
  t506 = extract<15:8>(v8076)
  t507 = extract<63:56>(v8096)
  t508 = extract<55:48>(v8096)
  t509 = extract<47:40>(v8096)
  t510 = extract<39:32>(v8096)
  t511 = extract<31:24>(v8096)
  t512 = extract<23:16>(v8096)
  t513 = extract<15:8>(v8096)
  t514 = extract<63:56>(v8092)
  t515 = extract<55:48>(v8092)
  t516 = extract<47:40>(v8092)
  t517 = extract<39:32>(v8092)
  t518 = extract<31:24>(v8092)
  t519 = extract<23:16>(v8092)
  t520 = extract<15:8>(v8092)
  t521 = extract<63:56>(v8050)
  t522 = extract<55:48>(v8050)
  t523 = extract<47:40>(v8050)
  t524 = extract<39:32>(v8050)
  t525 = extract<31:24>(v8050)
  t526 = extract<23:16>(v8050)
  t527 = extract<15:8>(v8050)
  t528 = extract<63:56>(v8106)
  t529 = extract<55:48>(v8106)
  t530 = extract<47:40>(v8106)
  t531 = extract<39:32>(v8106)
  t532 = extract<31:24>(v8106)
  t533 = extract<23:16>(v8106)
  t534 = extract<15:8>(v8106)
  t535 = extract<63:56>(v8084)
  t536 = extract<55:48>(v8084)
  t537 = extract<47:40>(v8084)
  t538 = extract<39:32>(v8084)
  t539 = extract<31:24>(v8084)
  t540 = extract<23:16>(v8084)
  t541 = extract<15:8>(v8084)
  t542 = extract<63:56>(v8232)
  t543 = extract<55:48>(v8232)
  t544 = extract<47:40>(v8232)
  t545 = extract<39:32>(v8232)
  t546 = extract<31:24>(v8232)
  t547 = extract<23:16>(v8232)
  t548 = extract<15:8>(v8232)
  t549 = extract<63:56>(v8234)
  t550 = extract<55:48>(v8234)
  t551 = extract<47:40>(v8234)
  t552 = extract<39:32>(v8234)
  t553 = extract<31:24>(v8234)
  t554 = extract<23:16>(v8234)
  t555 = extract<15:8>(v8234)
  t556 = extract<31:0>(v8374)
  t557 = -(v8421)
  t558 = extract<63:56>(v8078)
  t559 = extract<55:48>(v8078)
  t560 = extract<47:40>(v8078)
  t561 = extract<39:32>(v8078)
  t562 = extract<31:24>(v8078)
  t563 = extract<23:16>(v8078)
  t564 = extract<15:8>(v8078)
  t565 = extract<7:0>(v8502)
  t566 = (0x2 * extract<7:0>(v8502))
  t567 = (0x3 * extract<7:0>(v8502))
  t568 = (0x4 * extract<7:0>(v8502))
  t569 = (0x5 * extract<7:0>(v8502))
  t570 = (0x6 * extract<7:0>(v8502))
  t571 = (0x7 * extract<7:0>(v8502))
  t572 = (0x8 * extract<7:0>(v8502))
  t573 = (0x9 * extract<7:0>(v8502))
  t574 = (0xa * extract<7:0>(v8502))
  t575 = (0xb * extract<7:0>(v8502))
  t576 = (0xc * extract<7:0>(v8502))
  t577 = (0xd * extract<7:0>(v8502))
  t578 = (0xe * extract<7:0>(v8502))
  t579 = (0xf * extract<7:0>(v8502))
  t580 = (0x10 * extract<7:0>(v8502))
  t581 = (0x11 * extract<7:0>(v8502))
  t582 = (0x12 * extract<7:0>(v8502))
  t583 = (0x13 * extract<7:0>(v8502))
  t584 = (0x14 * extract<7:0>(v8502))
  t585 = (0x15 * extract<7:0>(v8502))
  t586 = (0x16 * extract<7:0>(v8502))
  t587 = (0x17 * extract<7:0>(v8502))
  t588 = (0x18 * extract<7:0>(v8502))
  t589 = (0x19 * extract<7:0>(v8502))
  t590 = (0x1a * extract<7:0>(v8502))
  t591 = (0x1b * extract<7:0>(v8502))
  t592 = (0x1c * extract<7:0>(v8502))
  t593 = (0x1d * extract<7:0>(v8502))
  t594 = (0x1e * extract<7:0>(v8502))
  t595 = (0x1f * extract<7:0>(v8502))
  t596 = (0x20 * extract<7:0>(v8502))
  t597 = (0x21 * extract<7:0>(v8502))
  t598 = (0x22 * extract<7:0>(v8502))
  t599 = (0x23 * extract<7:0>(v8502))
  t600 = (0x24 * extract<7:0>(v8502))
  t601 = (0x25 * extract<7:0>(v8502))
  t602 = (0x26 * extract<7:0>(v8502))
  t603 = (0x27 * extract<7:0>(v8502))
  t604 = (0x28 * extract<7:0>(v8502))
  t605 = (0x29 * extract<7:0>(v8502))
  t606 = (0x2a * extract<7:0>(v8502))
  t607 = (0x2b * extract<7:0>(v8502))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809cf92c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814a2386: mov rbp, rsp
    rbp = v2770;

    // 0x1814a2390: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1814a2395: mov rbx, qword ptr [r12 + 0x178]
    rbx = v2057;

    // 0x1814a239d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1814a23b7: mov r15, rcx
    r15 = v2815;

    // 0x1814a23c1: mov rcx, rbx
    rcx = v2794;

    // 0x1814a23c4: sub rcx, rax
    rcx = t1;

    // 0x1814a23d8: add rax, rcx
    rax = t2;

    // 0x1814a23e5: mov r9, r10
    r9 = v2792;

    // 0x1814a23e8: xor r9, rdi
    r9 = t3;

    // 0x1814a23eb: imul r9, rdi
    r9 = t4;

    // 0x1814a23ef: mov rcx, r9
    rcx = v2870;

    // 0x1814a23f2: shr rcx, 0x3c
    rcx = t5;

    // 0x1814a23f6: mov rdx, r9
    rdx = v2870;

    // 0x1814a23f9: shr rdx, 0x20
    rdx = t6;

    // 0x1814a23fd: shr rdx, cl
    rdx = t7;

    // 0x1814a240a: add r14, rax
    r14 = t8;

    // 0x1814a240d: xor rdx, r9
    rdx = t9;

    // 0x1814a2410: imul rdx, rdi
    rdx = t10;

    // 0x1814a241e: mov r9, r10
    r9 = v2792;

    // 0x1814a2421: xor r9, rdi
    r9 = t11;

    // 0x1814a2424: imul r9, rdi
    r9 = t12;

    // 0x1814a2428: mov rcx, r9
    rcx = v2931;

    // 0x1814a242b: shr rcx, 0x3c
    rcx = t13;

    // 0x1814a242f: mov rax, r9
    rax = v2931;

    // 0x1814a2432: shr rax, 0x20
    rax = t14;

    // 0x1814a2436: shr rax, cl
    rax = t15;

    // 0x1814a2439: xor rax, r9
    rax = t16;

    // 0x1814a243c: imul rax, rdi
    rax = t17;

    // 0x1814a2440: xor rax, rdx
    rax = t18;

    // 0x1814a244d: mov r9, r10
    r9 = v2792;

    // 0x1814a2450: mov rsi, r10
    rsi = v2792;

    // 0x1814a2457: xor r9, rdi
    r9 = t19;

    // 0x1814a245a: imul r9, rdi
    r9 = t20;

    // 0x1814a245e: mov rcx, r9
    rcx = v3002;

    // 0x1814a2461: shr rcx, 0x3c
    rcx = t21;

    // 0x1814a2465: mov r10, r9
    r10 = v3002;

    // 0x1814a2468: shr r10, 0x20
    r10 = t22;

    // 0x1814a246c: shr r10, cl
    r10 = t23;

    // 0x1814a2479: xor rcx, rax
    rcx = t24;

    // 0x1814a2480: xor r10, r9
    r10 = t25;

    // 0x1814a2490: imul r10, rdi
    r10 = t26;

    // 0x1814a2494: xor r10, rdx
    r10 = t27;

    // 0x1814a24a5: xor rdi, r10
    rdi = t28;

    // 0x1814a24a8: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1814a24ca: or rdi, rcx
    rdi = t29;

    // 0x1814a24cd: sete al
    rax = t30;

    // 0x1814a24da: xor rsi, rdi
    rsi = t31;

    // 0x1814a24dd: imul rsi, rdi
    rsi = t32;

    // 0x1814a24e1: mov rcx, rsi
    rcx = v3157;

    // 0x1814a24e4: shr rcx, 0x3c
    rcx = t33;

    // 0x1814a24e8: mov r10, rsi
    r10 = v3157;

    // 0x1814a24eb: shr r10, 0x20
    r10 = t34;

    // 0x1814a24ef: shr r10, cl
    r10 = t35;

    // 0x1814a24f2: xor r10, rsi
    r10 = t36;

    // 0x1814a24f5: imul r10, rdi
    r10 = t37;

    // 0x1814a24f9: xor r10, rdx
    r10 = t38;

    // 0x1814a250b: sete dil
    rdi = t39;

    // 0x1814a250f: and edi, eax
    rdi = t40;

    // 0x1814a2536: mov rax, rdi
    rax = v3224;

    // 0x1814a2539: imul rax, rcx
    rax = t41;

    // 0x1814a253d: add rax, qword ptr [r12 + 0x50]
    rax = t42;

    // 0x1814a2549: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1814a2551: add rax, r9
    rax = v3244;

    // 0x1814a2565: mov r10, r11
    r10 = v2796;

    // 0x1814a2597: mov rdx, rdi
    rdx = v3369;

    // 0x1814a25bb: imul rax, rdx
    rax = v3403;

    // 0x1814a25f7: imul rdi, r9
    rdi = v3472;

    // 0x1814a261f: add rax, rbx
    rax = t43;

    // 0x1814a2622: add rax, rdi
    rax = t44;

    // 0x1814a262d: add rax, r9
    rax = v3538;

    // 0x1814a2630: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1814a263b: mov rcx, qword ptr [r12 + 0x10]
    rcx = v2109;

    // 0x1814a2647: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1814a2653: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1814a265f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1814a266e: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1814a267d: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x1814a2685: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1814a2694: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814a26a3: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1814a26f6: add rcx, qword ptr [rbp - 0x10]
    rcx = t45;

    // 0x1814a2704: add rax, rcx
    rax = t46;

    // 0x1814a2715: mov rsi, rdx
    rsi = v3720;

    // 0x1814a2729: imul r8, rdi
    r8 = t47;

    // 0x1814a2734: lea r9, [rdx + r8]
    r9 = v3768;

    // 0x1814a2738: and r9, r15
    r9 = t48;

    // 0x1814a273f: mov r12, rdx
    r12 = v3720;

    // 0x1814a2746: shr r8, 0x26
    r8 = t49;

    // 0x1814a274d: adc r8d, r12d
    r8 = t50;

    // 0x1814a2750: mov rcx, r8
    rcx = v3828;

    // 0x1814a2753: shl rcx, 0x26
    rcx = t51;

    // 0x1814a2757: or rcx, r9
    rcx = t52;

    // 0x1814a277d: imul r14, qword ptr [rbp - 0x60]
    r14 = v3886;

    // 0x1814a27b7: add rax, rbx
    rax = t53;

    // 0x1814a27ba: neg rax
    rax = t54;

    // 0x1814a27bd: add rax, rbp
    rax = t55;

    // 0x1814a27c0: add rax, -0x180
    rax = t56;

    // 0x1814a27d0: add rcx, rax
    rcx = t57;

    // 0x1814a27d7: imul r13, qword ptr [rbp - 0x30]
    r13 = v3936;

    // 0x1814a27dc: mov r10, r11
    r10 = v3647;

    // 0x1814a27df: shr r10, 0x26
    r10 = t58;

    // 0x1814a27ed: imul r9, rdi
    r9 = t59;

    // 0x1814a27f1: mov rax, r9
    rax = v4032;

    // 0x1814a27f4: shr rax, 0x26
    rax = t60;

    // 0x1814a27ff: mov rbx, rdx
    rbx = v3720;

    // 0x1814a2808: mov rdi, r11
    rdi = v3647;

    // 0x1814a280b: and rdi, r15
    rdi = t61;

    // 0x1814a280e: mov rsi, r11
    rsi = v3647;

    // 0x1814a2811: sub rsi, rdx
    rsi = v4082;

    // 0x1814a2814: mov rcx, rsi
    rcx = v4084;

    // 0x1814a2817: and rcx, r15
    rcx = t62;

    // 0x1814a281f: seta dl
    rdx = t63;

    // 0x1814a2822: add rsi, r9
    rsi = t64;

    // 0x1814a2825: and rsi, r15
    rsi = t65;

    // 0x1814a2828: add eax, r10d
    rax = t66;

    // 0x1814a282e: adc eax, edx
    rax = t67;

    // 0x1814a2834: adc eax, -1
    rax = t68;

    // 0x1814a2837: sub eax, r12d
    rax = t68;

    // 0x1814a283a: mov ecx, eax
    rcx = t68;

    // 0x1814a283c: shr ecx, 0x19
    rcx = t69;

    // 0x1814a283f: and ecx, 1
    rcx = t70;

    // 0x1814a2842: shr r11, 0x3f
    r11 = t71;

    // 0x1814a2846: shr r8d, 0x19
    r8 = t72;

    // 0x1814a284a: and r8d, 1
    r8 = t73;

    // 0x1814a284e: xor r8b, r11b
    r8 = t74;

    // 0x1814a2851: mov ebx, r11d
    rbx = t75;

    // 0x1814a2854: xor bl, cl
    rbx = t76;

    // 0x1814a2856: and bl, r8b
    rbx = t77;

    // 0x1814a2859: xor bl, cl
    rbx = t78;

    // 0x1814a285b: shl rax, 0x26
    rax = t79;

    // 0x1814a285f: or rax, rsi
    rax = t80;

    // 0x1814a286c: mov rdx, rax
    rdx = v4263;

    // 0x1814a286f: xor rdx, r9
    rdx = t81;

    // 0x1814a2872: imul rdx, r9
    rdx = t82;

    // 0x1814a2876: mov rcx, rdx
    rcx = v4281;

    // 0x1814a2879: shr rcx, 0x3c
    rcx = t83;

    // 0x1814a287d: mov rsi, rdx
    rsi = v4281;

    // 0x1814a2880: shr rsi, 0x20
    rsi = t84;

    // 0x1814a2884: shr rsi, cl
    rsi = t85;

    // 0x1814a2891: mov r10, rax
    r10 = v4263;

    // 0x1814a2894: xor r10, rdi
    r10 = t86;

    // 0x1814a2897: imul r10, rdi
    r10 = t87;

    // 0x1814a289b: mov rcx, r10
    rcx = v4321;

    // 0x1814a289e: shr rcx, 0x3c
    rcx = t88;

    // 0x1814a28a2: mov r12, r10
    r12 = v4321;

    // 0x1814a28a5: shr r12, 0x20
    r12 = t89;

    // 0x1814a28a9: shr r12, cl
    r12 = t90;

    // 0x1814a28ac: xor rsi, rdx
    rsi = t91;

    // 0x1814a28af: imul rsi, r9
    rsi = t92;

    // 0x1814a28b3: xor r12, r10
    r12 = t93;

    // 0x1814a28b6: imul r12, rdi
    r12 = t94;

    // 0x1814a28ba: xor rsi, r12
    rsi = t95;

    // 0x1814a28c7: xor rdx, rsi
    rdx = t96;

    // 0x1814a28d4: mov rdi, rax
    rdi = v4263;

    // 0x1814a28d7: xor rdi, rsi
    rdi = t97;

    // 0x1814a28da: imul rdi, rsi
    rdi = t98;

    // 0x1814a28de: mov rcx, rdi
    rcx = v4399;

    // 0x1814a28e1: shr rcx, 0x3c
    rcx = t99;

    // 0x1814a28e5: mov r9, rdi
    r9 = v4399;

    // 0x1814a28e8: shr r9, 0x20
    r9 = t100;

    // 0x1814a28ec: shr r9, cl
    r9 = t101;

    // 0x1814a28ef: xor r9, rdi
    r9 = t102;

    // 0x1814a28f2: imul r9, rsi
    r9 = t103;

    // 0x1814a28f6: xor r9, r12
    r9 = t104;

    // 0x1814a2903: xor rsi, r9
    rsi = t105;

    // 0x1814a2906: or rsi, rdx
    rsi = t106;

    // 0x1814a2913: xor rax, rdx
    rax = t107;

    // 0x1814a2916: imul rax, rdx
    rax = t108;

    // 0x1814a291a: mov rcx, rax
    rcx = v4471;

    // 0x1814a291d: shr rcx, 0x3c
    rcx = t109;

    // 0x1814a2921: mov rdi, rax
    rdi = v4471;

    // 0x1814a2924: shr rdi, 0x20
    rdi = t110;

    // 0x1814a2928: shr rdi, cl
    rdi = t111;

    // 0x1814a292b: xor rdi, rax
    rdi = t112;

    // 0x1814a292e: imul rdi, rdx
    rdi = t113;

    // 0x1814a2932: xor rdi, r12
    rdi = t114;

    // 0x1814a293f: xor rax, rdi
    rax = t115;

    // 0x1814a2942: or rax, rsi
    rax = t116;

    // 0x1814a2945: not bl
    rbx = t117;

    // 0x1814a2947: setne al
    rax = t118;

    // 0x1814a294a: and al, bl
    rax = t119;

    // 0x1814a294c: xor r11b, al
    r11 = t120;

    // 0x1814a294f: and r11b, r8b
    r11 = t121;

    // 0x1814a2952: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2794;

    // 0x1814a2956: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3093;

    // 0x1814a295a: sub rcx, rsi
    rcx = t122;

    // 0x1814a295d: add rcx, qword ptr [rbp - 0x48]
    rcx = t123;

    // 0x1814a2961: sub rcx, r14
    rcx = t124;

    // 0x1814a2964: sub rcx, r13
    rcx = t125;

    // 0x1814a2971: add rdx, rcx
    rdx = t126;

    // 0x1814a2974: xor r11b, al
    r11 = t127;

    // 0x1814a2977: movzx eax, r11b
    rax = t128;

    // 0x1814a297f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3998;

    // 0x1814a2983: imul rcx, rax
    rcx = t129;

    // 0x1814a2987: add rdx, rcx
    rdx = t130;

    // 0x1814a2990: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2817;

    // 0x1814a2998: add r14, rdx
    r14 = v4649;

    // 0x1814a29a9: mov r13, qword ptr [rbp - 0x50]
    r13 = v3313;

    // 0x1814a29b0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3114;

    // 0x1814a29c4: imul rsi, qword ptr [rbp - 0x30]
    rsi = v4705;

    // 0x1814a2a0b: add rsi, rcx
    rsi = v4788;

    // 0x1814a2a18: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x1814a2a1c: xor rdx, rax
    rdx = t131;

    // 0x1814a2a1f: imul rdx, rax
    rdx = t132;

    // 0x1814a2a23: mov rcx, rdx
    rcx = v4815;

    // 0x1814a2a26: shr rcx, 0x3c
    rcx = t133;

    // 0x1814a2a2a: mov rdi, rdx
    rdi = v4815;

    // 0x1814a2a2d: shr rdi, 0x20
    rdi = t134;

    // 0x1814a2a31: shr rdi, cl
    rdi = t135;

    // 0x1814a2a34: xor rdi, rdx
    rdi = t136;

    // 0x1814a2a37: imul rdi, rax
    rdi = t137;

    // 0x1814a2a3b: xor rdi, qword ptr [rbp - 0x28]
    rdi = t138;

    // 0x1814a2a3f: mov r10, rdi
    r10 = v4855;

    // 0x1814a2a50: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3720;

    // 0x1814a2a57: mov rax, r12
    rax = v4877;

    // 0x1814a2a5a: xor rax, rdx
    rax = v4875;

    // 0x1814a2a61: mov rcx, rax
    rcx = v4888;

    // 0x1814a2a68: mov r8, rax
    r8 = v4888;

    // 0x1814a2a7f: mov r9, r12
    r9 = v4877;

    // 0x1814a2a82: xor r9, rdi
    r9 = v4924;

    // 0x1814a2a89: mov rcx, r9
    rcx = v4935;

    // 0x1814a2a90: mov rax, r9
    rax = v4935;

    // 0x1814a2aaf: add rdi, r10
    rdi = t139;

    // 0x1814a2ab2: imul rdi, qword ptr [rbp - 0x90]
    rdi = t140;

    // 0x1814a2ac6: mov r14, qword ptr [rbp - 0x60]
    r14 = v3369;

    // 0x1814a2adb: sub rdx, rdi
    rdx = t141;

    // 0x1814a2ade: imul rdx, r9
    rdx = v5030;

    // 0x1814a2b07: mov rbx, r9
    rbx = v5086;

    // 0x1814a2b1b: mov r9, r12
    r9 = v4877;

    // 0x1814a2b1e: xor r9, r8
    r9 = v5101;

    // 0x1814a2b25: mov rcx, r9
    rcx = v5112;

    // 0x1814a2b2c: mov r10, r9
    r10 = v5112;

    // 0x1814a2b6d: mov r10, r12
    r10 = v4877;

    // 0x1814a2b70: xor r10, r9
    r10 = v5195;

    // 0x1814a2b77: mov rcx, r10
    rcx = v5206;

    // 0x1814a2b7e: mov r11, r10
    r11 = v5206;

    // 0x1814a2bcb: mov r10, r12
    r10 = v4877;

    // 0x1814a2bce: xor r10, r9
    r10 = v5315;

    // 0x1814a2bd5: mov rcx, r10
    rcx = v5326;

    // 0x1814a2bdc: mov r11, r10
    r11 = v5326;

    // 0x1814a2bf7: add rdx, rdi
    rdx = t142;

    // 0x1814a2bfa: mov rcx, r11
    rcx = v5366;

    // 0x1814a2bfd: sub rcx, rdx
    rcx = t143;

    // 0x1814a2c0a: add rax, rcx
    rax = t144;

    // 0x1814a2c25: mov r10, r12
    r10 = v4877;

    // 0x1814a2c28: xor r10, rdi
    r10 = v5436;

    // 0x1814a2c2f: mov rcx, r10
    rcx = v5447;

    // 0x1814a2c36: mov r9, r10
    r9 = v5447;

    // 0x1814a2c40: add rax, rdx
    rax = v5384;

    // 0x1814a2c54: mov r10, r12
    r10 = v4877;

    // 0x1814a2c57: xor r10, rdx
    r10 = v5495;

    // 0x1814a2c5e: mov rcx, r10
    rcx = v5506;

    // 0x1814a2c65: mov rdi, r10
    rdi = v5506;

    // 0x1814a2c79: mov r14, qword ptr [rbp - 0x30]
    r14 = v3432;

    // 0x1814a2c8a: sub rdx, rax
    rdx = t145;

    // 0x1814a2c94: imul rdx, rcx
    rdx = v5559;

    // 0x1814a2caf: mov r15, r10
    r15 = v5608;

    // 0x1814a2cc3: mov r10, r12
    r10 = v4877;

    // 0x1814a2cc6: xor r10, r9
    r10 = v5623;

    // 0x1814a2ccd: mov rcx, r10
    rcx = v5634;

    // 0x1814a2cd4: mov r11, r10
    r11 = v5634;

    // 0x1814a2d07: mov r10, r12
    r10 = v4877;

    // 0x1814a2d0a: xor r10, r9
    r10 = v5697;

    // 0x1814a2d11: mov rcx, r10
    rcx = v5708;

    // 0x1814a2d18: mov rbx, r10
    rbx = v5708;

    // 0x1814a2d57: mov rbx, r12
    rbx = v4877;

    // 0x1814a2d5a: xor rbx, r10
    rbx = v5797;

    // 0x1814a2d61: mov rcx, rbx
    rcx = v5808;

    // 0x1814a2d68: mov r14, rbx
    r14 = v5808;

    // 0x1814a2d7c: mov r8, qword ptr [rbp - 0x40]
    r8 = v4663;

    // 0x1814a2d92: mov rdi, r14
    rdi = v5863;

    // 0x1814a2d95: sub rdi, rax
    rdi = t146;

    // 0x1814a2d98: sub rdi, rdx
    rdi = t147;

    // 0x1814a2da5: mov r14, r12
    r14 = v4877;

    // 0x1814a2da8: xor r14, r10
    r14 = v5899;

    // 0x1814a2daf: mov rcx, r14
    rcx = v5910;

    // 0x1814a2db6: mov rsi, r14
    rsi = v5910;

    // 0x1814a2dca: add rbx, rdi
    rbx = t148;

    // 0x1814a2dde: mov r10, r12
    r10 = v4877;

    // 0x1814a2de1: xor r10, rdi
    r10 = v5960;

    // 0x1814a2de8: mov rcx, r10
    rcx = v5971;

    // 0x1814a2def: mov r14, r10
    r14 = v5971;

    // 0x1814a2e1a: mov r15, r12
    r15 = v4877;

    // 0x1814a2e1d: xor r15, r14
    r15 = v6027;

    // 0x1814a2e24: mov rcx, r15
    rcx = v6038;

    // 0x1814a2e2b: mov r10, r15
    r10 = v6038;

    // 0x1814a2e49: mov r15, r12
    r15 = v4877;

    // 0x1814a2e4c: xor r15, r14
    r15 = v6085;

    // 0x1814a2e53: mov rcx, r15
    rcx = v6096;

    // 0x1814a2e5a: mov r13, r15
    r13 = v6096;

    // 0x1814a2e9d: mov r15, qword ptr [rbp - 0x58]
    r15 = v2817;

    // 0x1814a2ea4: mov r13, qword ptr [rbp - 0x50]
    r13 = v3313;

    // 0x1814a2eab: lea r10, [rax + rdx]
    r10 = t149;

    // 0x1814a2eaf: add r10, rbx
    r10 = v6205;

    // 0x1814a2ebc: mov r14, r11
    r14 = v6215;

    // 0x1814a2ebf: sub r14, r10
    r14 = t150;

    // 0x1814a2ed0: add r10, r14
    r10 = v6207;

    // 0x1814a2edd: sub rsi, r10
    rsi = t151;

    // 0x1814a2ee0: add rax, qword ptr [rbp - 0x88]
    rax = t152;

    // 0x1814a2ee7: add rax, rdx
    rax = t153;

    // 0x1814a2eea: add rax, rbx
    rax = v6268;

    // 0x1814a2eed: add rax, r14
    rax = v6276;

    // 0x1814a2efa: add rdx, rax
    rdx = t154;

    // 0x1814a2efd: mov rax, qword ptr [rbp - 0x38]
    rax = v4614;

    // 0x1814a2f01: or al, cl
    rax = t155;

    // 0x1814a2f03: movzx eax, al
    rax = t156;

    // 0x1814a2f0d: mov r14, rax
    r14 = v6314;

    // 0x1814a2f10: add rdx, rsi
    rdx = v6294;

    // 0x1814a2f13: mov rdi, rdx
    rdi = v6327;

    // 0x1814a2f1a: mov rax, r8
    rax = v6170;

    // 0x1814a2f1d: or rax, qword ptr [rbp - 0x28]
    rax = v5567;

    // 0x1814a2f21: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3339;

    // 0x1814a2f28: mov rcx, rsi
    rcx = v6357;

    // 0x1814a2f2b: or rcx, r9
    rcx = v6227;

    // 0x1814a2f2e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5291;

    // 0x1814a2f35: or rcx, rbx
    rcx = v6368;

    // 0x1814a2f38: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5073;

    // 0x1814a2f42: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5176;

    // 0x1814a2f4f: or rcx, r14
    rcx = v6395;

    // 0x1814a2f5c: imul rdx, rcx
    rdx = v6409;

    // 0x1814a2f6d: imul rcx, qword ptr [rbp - 0x100]
    rcx = v3582;

    // 0x1814a2f75: mov r15, qword ptr [rbp - 0x70]
    r15 = v2673;

    // 0x1814a2f80: mov rdx, r8
    rdx = v6377;

    // 0x1814a2f85: mov rcx, rsi
    rcx = v6357;

    // 0x1814a2f96: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3595;

    // 0x1814a2f9d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3662;

    // 0x1814a2fa4: sub rsi, rdx
    rsi = t157;

    // 0x1814a2fae: or rcx, rax
    rcx = v6350;

    // 0x1814a2fb1: imul rcx, rsi
    rcx = v6495;

    // 0x1814a2fb5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4719;

    // 0x1814a2fbc: sub rdi, rdx
    rdi = t158;

    // 0x1814a2fbf: mov rsi, rdx
    rsi = v6491;

    // 0x1814a2fc2: sub rdi, rcx
    rdi = t159;

    // 0x1814a2fcf: add rdx, rdi
    rdx = t160;

    // 0x1814a2fd6: add rdx, rcx
    rdx = v6519;

    // 0x1814a2fd9: add rsi, rdx
    rsi = t161;

    // 0x1814a2fdc: neg rdx
    rdx = t162;

    // 0x1814a2fe3: add rdx, rsi
    rdx = v6565;

    // 0x1814a2fea: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3608;

    // 0x1814a2ff1: sub rdx, r12
    rdx = v6604;

    // 0x1814a2ff4: mov rcx, r14
    rcx = v6325;

    // 0x1814a2ff7: or rcx, r9
    rcx = v6227;

    // 0x1814a2ffe: add rdx, r12
    rdx = v4877;

    // 0x1814a300f: mov r8, qword ptr [rbp - 0x130]
    r8 = v3621;

    // 0x1814a3016: imul rdx, r8
    rdx = t163;

    // 0x1814a301a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3634;

    // 0x1814a3021: sub rdx, rsi
    rdx = t164;

    // 0x1814a3024: mov r10, qword ptr [rbp - 0x20]
    r10 = v5010;

    // 0x1814a3028: imul rdx, r10
    rdx = v6656;

    // 0x1814a302c: add rdx, rsi
    rdx = t165;

    // 0x1814a303c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2794;

    // 0x1814a3040: sub rdi, rdx
    rdi = t166;

    // 0x1814a3043: add rdi, rsi
    rdi = t167;

    // 0x1814a3046: mov rsi, r8
    rsi = v6648;

    // 0x1814a3049: sub rsi, rdx
    rsi = t168;

    // 0x1814a304c: mov r12, qword ptr [rbp - 0x10]
    r12 = v5414;

    // 0x1814a3054: add rdx, rsi
    rdx = v6670;

    // 0x1814a3057: sub rdi, rsi
    rdi = v6697;

    // 0x1814a3064: add rsi, rdi
    rsi = t169;

    // 0x1814a3071: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3845;

    // 0x1814a3078: imul rdi, rbx
    rdi = t170;

    // 0x1814a3086: imul r8, rbx
    r8 = t171;

    // 0x1814a308a: imul rsi, rax
    rsi = v6739;

    // 0x1814a308e: sub rdi, rdx
    rdi = t172;

    // 0x1814a3091: sub r8, rdx
    r8 = t173;

    // 0x1814a3094: add rdx, rsi
    rdx = t174;

    // 0x1814a3097: sub rdi, rsi
    rdi = t175;

    // 0x1814a309a: sub r8, rsi
    r8 = t176;

    // 0x1814a30a8: add rdx, rdi
    rdx = v6781;

    // 0x1814a30ab: sub r8, rdi
    r8 = v6797;

    // 0x1814a30b9: add r8, rdx
    r8 = v6820;

    // 0x1814a30cd: mov r8, qword ptr [rbp - 0x148]
    r8 = v3649;

    // 0x1814a30d4: imul rdx, r8
    rdx = t177;

    // 0x1814a30d8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x1814a30dc: sub rdx, rdi
    rdx = t178;

    // 0x1814a30df: imul rdx, r10
    rdx = v6880;

    // 0x1814a30e3: sub r8, rdi
    r8 = t179;

    // 0x1814a30e6: sub r8, rdx
    r8 = t180;

    // 0x1814a30e9: mov rsi, r12
    rsi = v6715;

    // 0x1814a30f0: add rdx, rsi
    rdx = v6888;

    // 0x1814a30f3: sub r8, rsi
    r8 = v6900;

    // 0x1814a30f6: mov rsi, rdi
    rsi = v6878;

    // 0x1814a30f9: add rsi, rdx
    rsi = t181;

    // 0x1814a30fc: neg rdx
    rdx = t182;

    // 0x1814a30ff: imul rdx, rax
    rdx = v6940;

    // 0x1814a3103: add rsi, rdx
    rsi = t183;

    // 0x1814a3106: sub r8, rdx
    r8 = t184;

    // 0x1814a310d: add r8, rsi
    r8 = v6952;

    // 0x1814a3117: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3675;

    // 0x1814a3128: imul rsi, rdx
    rsi = t185;

    // 0x1814a3130: add rsi, rdx
    rsi = v6991;

    // 0x1814a313a: mov rcx, r10
    rcx = v6664;

    // 0x1814a313d: or rcx, r12
    rcx = v7022;

    // 0x1814a3143: imul rcx, qword ptr [rbp - 0x168]
    rcx = v3292;

    // 0x1814a3155: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3705;

    // 0x1814a316e: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3244;

    // 0x1814a3175: add rax, rsi
    rax = v7056;

    // 0x1814a3178: add rdx, rsi
    rdx = v7056;

    // 0x1814a318c: sub rdx, rax
    rdx = v7082;

    // 0x1814a318f: add rcx, rax
    rcx = v7098;

    // 0x1814a3196: add rcx, rdx
    rcx = v7118;

    // 0x1814a31a3: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3690;

    // 0x1814a31aa: mov rdi, rbx
    rdi = v7132;

    // 0x1814a31bb: mov rax, rbx
    rax = v7132;

    // 0x1814a31c1: mov r13, rax
    r13 = v7144;

    // 0x1814a31c4: add rdx, rdi
    rdx = v7136;

    // 0x1814a31c7: mov r14, qword ptr [rbp - 0x160]
    r14 = v3677;

    // 0x1814a31d2: add rsi, rdx
    rsi = v7151;

    // 0x1814a31dc: mov rax, qword ptr [rbp - 0x50]
    rax = v3313;

    // 0x1814a31e0: mov r9, qword ptr [rbp - 0x58]
    r9 = v2817;

    // 0x1814a31e7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3432;

    // 0x1814a31ff: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5086;

    // 0x1814a320c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5608;

    // 0x1814a321d: or rax, rdx
    rax = v7204;

    // 0x1814a3220: or rax, r9
    rax = v7258;

    // 0x1814a3223: or rax, rdi
    rax = v7265;

    // 0x1814a3226: or rax, r8
    rax = v7272;

    // 0x1814a3229: mov r8, rax
    r8 = v7279;

    // 0x1814a3233: mov r10, rax
    r10 = v7292;

    // 0x1814a3236: mov rdi, rdx
    rdi = v7293;

    // 0x1814a3239: add rdi, r8
    rdi = v7288;

    // 0x1814a3246: mov r15, rdi
    r15 = v7301;

    // 0x1814a3250: mov r9, rax
    r9 = v7317;

    // 0x1814a3253: mov r8, rdx
    r8 = v7318;

    // 0x1814a3264: add r8, rax
    r8 = v7328;

    // 0x1814a3267: add r8, r15
    r8 = v7313;

    // 0x1814a326a: add r9, r13
    r9 = v7149;

    // 0x1814a3288: mov rax, rbx
    rax = v7132;

    // 0x1814a328e: mov r15, rax
    r15 = v7374;

    // 0x1814a3291: add rdx, rsi
    rdx = v7366;

    // 0x1814a3298: add r14, rdx
    r14 = v7381;

    // 0x1814a32a9: mov rax, r10
    rax = v7297;

    // 0x1814a32b3: add rdx, r12
    rdx = v7414;

    // 0x1814a32b6: add rdx, rdi
    rdx = v7403;

    // 0x1814a32b9: add rax, r15
    rax = v7379;

    // 0x1814a32bf: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1814a32cb: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6325;

    // 0x1814a32da: add rax, r9
    rax = v7348;

    // 0x1814a32f0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3569;

    // 0x1814a32f7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4855;

    // 0x1814a32fb: lea rax, [rdi + rdx]
    rax = t186;

    // 0x1814a3309: sub rcx, rax
    rcx = t187;

    // 0x1814a330c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5010;

    // 0x1814a3310: imul rcx, rbx
    rcx = v7519;

    // 0x1814a3314: add rax, rcx
    rax = t188;

    // 0x1814a3317: add rcx, rdx
    rcx = t189;

    // 0x1814a3324: sub rdx, rax
    rdx = t190;

    // 0x1814a3327: mov r9, qword ptr [rbp - 0x10]
    r9 = v5414;

    // 0x1814a332f: add rax, rdx
    rax = v7533;

    // 0x1814a3332: add rcx, rdx
    rcx = v7541;

    // 0x1814a333f: sub rdx, rax
    rdx = t191;

    // 0x1814a3342: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6170;

    // 0x1814a334d: add rcx, rdx
    rcx = v7573;

    // 0x1814a335a: sub rsi, rcx
    rsi = t192;

    // 0x1814a335d: add rdx, rax
    rdx = v7565;

    // 0x1814a3360: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6227;

    // 0x1814a336b: add rdx, rsi
    rdx = v7615;

    // 0x1814a3378: sub rax, rdx
    rax = t193;

    // 0x1814a3385: add rcx, rdx
    rcx = t194;

    // 0x1814a338c: add rcx, rax
    rcx = v7649;

    // 0x1814a33af: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5863;

    // 0x1814a33b6: sub rdx, rax
    rdx = v7704;

    // 0x1814a33ca: add rcx, rax
    rcx = v7698;

    // 0x1814a33d7: sub rax, rcx
    rax = v7742;

    // 0x1814a33e4: add rdx, rcx
    rdx = v7752;

    // 0x1814a33eb: add rdx, rax
    rdx = v7754;

    // 0x1814a3411: add rax, rcx
    rax = v7787;

    // 0x1814a3423: imul r11, qword ptr [rbp - 0x90]
    r11 = t195;

    // 0x1814a3435: add rax, r11
    rax = t196;

    // 0x1814a3438: imul rax, rbx
    rax = v7834;

    // 0x1814a343c: sub r11, rax
    r11 = t197;

    // 0x1814a3449: add rcx, r11
    rcx = t198;

    // 0x1814a3450: sub r11, rcx
    r11 = v7846;

    // 0x1814a345d: add rdx, r11
    rdx = t199;

    // 0x1814a3460: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7878;

    // 0x1814a3465: sub r11, rdx
    r11 = t200;

    // 0x1814a3472: add rsi, r11
    rsi = t201;

    // 0x1814a3479: sub r11, rsi
    r11 = v7890;

    // 0x1814a3486: add rdi, r11
    rdi = t202;

    // 0x1814a348d: sub r11, rdi
    r11 = v7912;

    // 0x1814a3490: mov r8, rdi
    r8 = v7930;

    // 0x1814a349d: add rdi, r11
    rdi = t203;

    // 0x1814a34a4: add rax, qword ptr [rbp - 0x178]
    rax = t204;

    // 0x1814a34ab: add rax, rcx
    rax = v7958;

    // 0x1814a34ae: add rax, rdx
    rax = t205;

    // 0x1814a34b1: add rax, rsi
    rax = v7974;

    // 0x1814a34b4: add rax, r8
    rax = v7982;

    // 0x1814a34b7: add rax, rdi
    rax = v7990;

    // 0x1814a34ba: add rax, qword ptr [rbp - 0x38]
    rax = t206;

    // 0x1814a34c8: add rcx, rax
    rcx = t207;

    // 0x1814a34d2: pop rbp
    rbp = v2057;

    // 0x18039aa5a: mov rsp, r12
    rsp = v7450;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6585;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6627;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6851;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6972;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7003;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7122;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v8056;

    // 0x180019c53: mov rbp, rdx
    rbp = v8066;

    // 0x180019c56: mov rsi, rcx
    rsi = v8064;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4796;

    // 0x180019c6b: mov rdi, r9
    rdi = v8078;

    // 0x180019c6e: imul rdi, rdx
    rdi = t208;

    // 0x180019c72: mov r8, rdi
    r8 = v8244;

    // 0x180019c75: shr r8, 0x20
    r8 = t209;

    // 0x180019c79: mov rcx, rdi
    rcx = v8244;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t210;

    // 0x180019c80: shr r8, cl
    r8 = t211;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8283;

    // 0x180019c97: sub rcx, r12
    rcx = v8285;

    // 0x180019ca3: xor rdi, r8
    rdi = t212;

    // 0x180019ca6: imul rdi, rdx
    rdi = t213;

    // 0x180019caa: xor rdi, r9
    rdi = t214;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8281;

    // 0x180019cb8: sub rcx, r13
    rcx = v8335;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8238;

    // 0x180019cc4: sub rax, r13
    rax = v8283;

    // 0x180019cd1: imul rcx, rdi
    rcx = t215;

    // 0x180019cdf: xor r15, rcx
    r15 = t216;

    // 0x180019ce7: mov rbp, rax
    rbp = v8358;

    // 0x180019cea: mov ecx, r15d
    rcx = t217;

    // 0x180019cfa: imul rcx, rdi
    rcx = t218;

    // 0x180019d08: xor rdx, rcx
    rdx = t219;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8412;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8419;

    // 0x180019d11: add rbp, rax
    rbp = v8358;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8356;

    // 0x180019d23: cmova rbp, rdx
    rbp = t220;

    // 0x180019d31: imul rax, rdi
    rax = t221;

    // 0x180019d44: xor rcx, r9
    rcx = t222;

    // 0x180019d47: xor rcx, rax
    rcx = t223;

    // 0x180019d54: imul rax, rdi
    rax = t224;

    // 0x180019d5f: sub r8, rax
    r8 = t225;

    // 0x180019d62: mov rdx, rbp
    rdx = v8465;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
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
    *(uint8_t*)0x7fff001fee7f = t233;
    *(uint8_t*)0x7fff001fee7e = t234;
    *(uint8_t*)0x7fff001fee7d = t235;
    *(uint8_t*)0x7fff001fee7c = t236;
    *(uint8_t*)0x7fff001fee7b = t237;
    *(uint8_t*)0x7fff001fee7a = t238;
    *(uint8_t*)0x7fff001fee79 = t239;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001feebf = t247;
    *(uint8_t*)0x7fff001feebe = t248;
    *(uint8_t*)0x7fff001feebd = t249;
    *(uint8_t*)0x7fff001feebc = t250;
    *(uint8_t*)0x7fff001feebb = t251;
    *(uint8_t*)0x7fff001feeba = t252;
    *(uint8_t*)0x7fff001feeb9 = t253;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t254;
    *(uint8_t*)0x7fff001feec6 = t255;
    *(uint8_t*)0x7fff001feec5 = t256;
    *(uint8_t*)0x7fff001feec4 = t257;
    *(uint8_t*)0x7fff001feec3 = t258;
    *(uint8_t*)0x7fff001feec2 = t259;
    *(uint8_t*)0x7fff001feec1 = t260;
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
    *(uint8_t*)0x7fff001feee7 = t261;
    *(uint8_t*)0x7fff001feee6 = t262;
    *(uint8_t*)0x7fff001feee5 = t263;
    *(uint8_t*)0x7fff001feee4 = t264;
    *(uint8_t*)0x7fff001feee3 = t265;
    *(uint8_t*)0x7fff001feee2 = t266;
    *(uint8_t*)0x7fff001feee1 = t267;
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
    *(uint8_t*)0x7fff001feeff = t268;
    *(uint8_t*)0x7fff001feefe = t269;
    *(uint8_t*)0x7fff001feefd = t270;
    *(uint8_t*)0x7fff001feefc = t271;
    *(uint8_t*)0x7fff001feefb = t272;
    *(uint8_t*)0x7fff001feefa = t273;
    *(uint8_t*)0x7fff001feef9 = t274;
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
    *(uint8_t*)0x7fff001fef0f = t275;
    *(uint8_t*)0x7fff001fef0e = t276;
    *(uint8_t*)0x7fff001fef0d = t277;
    *(uint8_t*)0x7fff001fef0c = t278;
    *(uint8_t*)0x7fff001fef0b = t279;
    *(uint8_t*)0x7fff001fef0a = t280;
    *(uint8_t*)0x7fff001fef09 = t281;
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
    *(uint8_t*)0x7fff001fef37 = t282;
    *(uint8_t*)0x7fff001fef36 = t283;
    *(uint8_t*)0x7fff001fef35 = t284;
    *(uint8_t*)0x7fff001fef34 = t285;
    *(uint8_t*)0x7fff001fef33 = t286;
    *(uint8_t*)0x7fff001fef32 = t287;
    *(uint8_t*)0x7fff001fef31 = t288;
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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint8_t*)0x7fff001fef7f = t296;
    *(uint8_t*)0x7fff001fef7e = t297;
    *(uint8_t*)0x7fff001fef7d = t298;
    *(uint8_t*)0x7fff001fef7c = t299;
    *(uint8_t*)0x7fff001fef7b = t300;
    *(uint8_t*)0x7fff001fef7a = t301;
    *(uint8_t*)0x7fff001fef79 = t302;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t303;
    *(uint8_t*)0x7fff001fefbe = t304;
    *(uint8_t*)0x7fff001fefbd = t305;
    *(uint8_t*)0x7fff001fefbc = t306;
    *(uint8_t*)0x7fff001fefbb = t307;
    *(uint8_t*)0x7fff001fefba = t308;
    *(uint8_t*)0x7fff001fefb9 = t309;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d7f1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809cf93d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809cf94e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814a2385: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814a23b1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xce452cb2c01c791a;

    // 0x1814a23c7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v2823;

    // 0x1814a2453: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t317;
    *(uint8_t*)0x7fff001fedbe = t318;
    *(uint8_t*)0x7fff001fedbd = t319;
    *(uint8_t*)0x7fff001fedbc = t320;
    *(uint8_t*)0x7fff001fedbb = t321;
    *(uint8_t*)0x7fff001fedba = t322;
    *(uint8_t*)0x7fff001fedb9 = t323;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1814a2497: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t324;
    *(uint8_t*)0x7fff001fee0e = t325;
    *(uint8_t*)0x7fff001fee0d = t326;
    *(uint8_t*)0x7fff001fee0c = t327;
    *(uint8_t*)0x7fff001fee0b = t328;
    *(uint8_t*)0x7fff001fee0a = t329;
    *(uint8_t*)0x7fff001fee09 = t330;
    *(uint64_t*)0x7fff001fee08 = v2916;

    // 0x1814a24b3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xb7;
    *(uint8_t*)0x7fff001fee1e = 0xf2;
    *(uint8_t*)0x7fff001fee1d = 0x3d;
    *(uint8_t*)0x7fff001fee1c = 0x1d;
    *(uint8_t*)0x7fff001fee1b = 0x54;
    *(uint8_t*)0x7fff001fee1a = 0x86;
    *(uint8_t*)0x7fff001fee19 = 0x32;
    *(uint64_t*)0x7fff001fee18 = v3093;

    // 0x1814a24c4: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3114;

    // 0x1814a2508: cmp r10, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x1814a250f: and edi, eax
    *(bytes<0>*)<sym> = t332;

    // 0x1814a2511: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t333;
    *(uint8_t*)0x7fff001feda6 = t334;
    *(uint8_t*)0x7fff001feda5 = t335;
    *(uint8_t*)0x7fff001feda4 = t336;
    *(uint8_t*)0x7fff001feda3 = t337;
    *(uint8_t*)0x7fff001feda2 = t338;
    *(uint8_t*)0x7fff001feda1 = t339;
    *(uint64_t*)0x7fff001feda0 = v3224;

    // 0x1814a2525: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0xb8;
    *(uint8_t*)0x7fff001fecc6 = 0xd0;
    *(uint8_t*)0x7fff001fecc5 = 0xd4;
    *(uint8_t*)0x7fff001fecc4 = 0x45;
    *(uint8_t*)0x7fff001fecc3 = 0xad;
    *(uint8_t*)0x7fff001fecc2 = 0xb0;
    *(uint8_t*)0x7fff001fecc1 = 0x2e;
    *(uint64_t*)0x7fff001fecc0 = v3244;

    // 0x1814a2542: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t340;
    *(uint8_t*)0x7fff001fecbe = t341;
    *(uint8_t*)0x7fff001fecbd = t342;
    *(uint8_t*)0x7fff001fecbc = t343;
    *(uint8_t*)0x7fff001fecbb = t344;
    *(uint8_t*)0x7fff001fecba = t345;
    *(uint8_t*)0x7fff001fecb9 = t346;
    *(uint64_t*)0x7fff001fecb8 = v3271;

    // 0x1814a2554: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xb8;
    *(uint8_t*)0x7fff001fecce = 0xd0;
    *(uint8_t*)0x7fff001feccd = 0xd4;
    *(uint8_t*)0x7fff001feccc = 0x45;
    *(uint8_t*)0x7fff001feccb = 0xad;
    *(uint8_t*)0x7fff001fecca = 0xb0;
    *(uint8_t*)0x7fff001fecc9 = 0x2e;
    *(uint64_t*)0x7fff001fecc8 = v3292;

    // 0x1814a2577: cmp r11, rax
    *(bytes<0>*)<sym> = 0x398f9279691e6989;

    // 0x1814a257d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3339;

    // 0x1814a2590: cmp r11, rax
    *(bytes<0>*)<sym> = 0x398f9279691e698a;

    // 0x1814a259a: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3369;

    // 0x1814a25cc: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x11358e4bf54d326c;

    // 0x1814a25d3: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3432;

    // 0x1814a261b: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t347;
    *(uint8_t*)0x7fff001fedb6 = t348;
    *(uint8_t*)0x7fff001fedb5 = t349;
    *(uint8_t*)0x7fff001fedb4 = t350;
    *(uint8_t*)0x7fff001fedb3 = t351;
    *(uint8_t*)0x7fff001fedb2 = t352;
    *(uint8_t*)0x7fff001fedb1 = t353;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x1814a2625: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2817;

    // 0x1814a2634: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xb9;
    *(uint8_t*)0x7fff001fedae = 0xcc;
    *(uint8_t*)0x7fff001fedad = 0x57;
    *(uint8_t*)0x7fff001fedac = 0x1c;
    *(uint8_t*)0x7fff001fedab = 0x61;
    *(uint8_t*)0x7fff001fedaa = 0x49;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v3569;

    // 0x1814a2640: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3582;

    // 0x1814a264c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t354;
    *(uint8_t*)0x7fff001fed26 = t355;
    *(uint8_t*)0x7fff001fed25 = t356;
    *(uint8_t*)0x7fff001fed24 = t357;
    *(uint8_t*)0x7fff001fed23 = t358;
    *(uint8_t*)0x7fff001fed22 = t359;
    *(uint8_t*)0x7fff001fed21 = t360;
    *(uint64_t*)0x7fff001fed20 = v3595;

    // 0x1814a2658: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t361;
    *(uint8_t*)0x7fff001fed0e = t362;
    *(uint8_t*)0x7fff001fed0d = t363;
    *(uint8_t*)0x7fff001fed0c = t364;
    *(uint8_t*)0x7fff001fed0b = t365;
    *(uint8_t*)0x7fff001fed0a = t366;
    *(uint8_t*)0x7fff001fed09 = t367;
    *(uint64_t*)0x7fff001fed08 = v3608;

    // 0x1814a2667: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t368;
    *(uint8_t*)0x7fff001fed06 = t369;
    *(uint8_t*)0x7fff001fed05 = t370;
    *(uint8_t*)0x7fff001fed04 = t371;
    *(uint8_t*)0x7fff001fed03 = t372;
    *(uint8_t*)0x7fff001fed02 = t373;
    *(uint8_t*)0x7fff001fed01 = t374;
    *(uint64_t*)0x7fff001fed00 = v3621;

    // 0x1814a2676: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t375;
    *(uint8_t*)0x7fff001fecfe = t376;
    *(uint8_t*)0x7fff001fecfd = t377;
    *(uint8_t*)0x7fff001fecfc = t378;
    *(uint8_t*)0x7fff001fecfb = t379;
    *(uint8_t*)0x7fff001fecfa = t380;
    *(uint8_t*)0x7fff001fecf9 = t381;
    *(uint64_t*)0x7fff001fecf8 = v3634;

    // 0x1814a268d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t382;
    *(uint8_t*)0x7fff001fecee = t383;
    *(uint8_t*)0x7fff001feced = t384;
    *(uint8_t*)0x7fff001fecec = t385;
    *(uint8_t*)0x7fff001feceb = t386;
    *(uint8_t*)0x7fff001fecea = t387;
    *(uint8_t*)0x7fff001fece9 = t388;
    *(uint64_t*)0x7fff001fece8 = v3649;

    // 0x1814a269c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t389;
    *(uint8_t*)0x7fff001fed2e = t390;
    *(uint8_t*)0x7fff001fed2d = t391;
    *(uint8_t*)0x7fff001fed2c = t392;
    *(uint8_t*)0x7fff001fed2b = t393;
    *(uint8_t*)0x7fff001fed2a = t394;
    *(uint8_t*)0x7fff001fed29 = t395;
    *(uint64_t*)0x7fff001fed28 = v3662;

    // 0x1814a26b3: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3677;

    // 0x1814a26c2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3690;

    // 0x1814a26d4: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3705;

    // 0x1814a272d: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t396;
    *(uint8_t*)0x7fff001fecf6 = t397;
    *(uint8_t*)0x7fff001fecf5 = t398;
    *(uint8_t*)0x7fff001fecf4 = t399;
    *(uint8_t*)0x7fff001fecf3 = t400;
    *(uint8_t*)0x7fff001fecf2 = t401;
    *(uint8_t*)0x7fff001fecf1 = t402;
    *(uint64_t*)0x7fff001fecf0 = v3675;

    // 0x1814a273b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1814a274a: cmp r9, rsi
    *(bytes<0>*)<sym> = v3785;

    // 0x1814a274d: adc r8d, r12d
    *(bytes<0>*)<sym> = t403;

    // 0x1814a275a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t404;
    *(uint8_t*)0x7fff001fed16 = t405;
    *(uint8_t*)0x7fff001fed15 = t406;
    *(uint8_t*)0x7fff001fed14 = t407;
    *(uint8_t*)0x7fff001fed13 = t408;
    *(uint8_t*)0x7fff001fed12 = t409;
    *(uint8_t*)0x7fff001fed11 = t410;
    *(uint64_t*)0x7fff001fed10 = v3845;

    // 0x1814a2768: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001fed9f = t404;
    *(uint8_t*)0x7fff001fed9e = t405;
    *(uint8_t*)0x7fff001fed9d = t406;
    *(uint8_t*)0x7fff001fed9c = t407;
    *(uint8_t*)0x7fff001fed9b = t408;
    *(uint8_t*)0x7fff001fed9a = t409;
    *(uint8_t*)0x7fff001fed99 = t410;
    *(uint64_t*)0x7fff001fed98 = v3845;

    // 0x1814a278c: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x74;
    *(uint8_t*)0x7fff001fede6 = 0x76;
    *(uint8_t*)0x7fff001fede5 = 0x55;
    *(uint8_t*)0x7fff001fede4 = 0x8;
    *(uint8_t*)0x7fff001fede3 = 0xe7;
    *(uint8_t*)0x7fff001fede2 = 0xd3;
    *(uint8_t*)0x7fff001fede1 = 0xd6;
    *(uint64_t*)0x7fff001fede0 = v3313;

    // 0x1814a27b3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3946;

    // 0x1814a27d3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v3998;

    // 0x1814a27f8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3720;

    // 0x1814a281c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x1814a2828: add eax, r10d
    *(bytes<0>*)<sym> = t419;

    // 0x1814a282b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x1814a282e: adc eax, edx
    *(bytes<0>*)<sym> = t421;

    // 0x1814a2830: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1814a2834: adc eax, -1
    *(bytes<0>*)<sym> = t422;

    // 0x1814a283c: shr ecx, 0x19
    *(bytes<0>*)<sym> = t423;

    // 0x1814a283f: and ecx, 1
    *(bytes<0>*)<sym> = t424;

    // 0x1814a2846: shr r8d, 0x19
    *(bytes<0>*)<sym> = t425;

    // 0x1814a284a: and r8d, 1
    *(bytes<0>*)<sym> = t426;

    // 0x1814a2851: mov ebx, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x1814a2977: movzx eax, r11b
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x1814a297b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t430;
    *(uint8_t*)0x7fff001fedfe = t431;
    *(uint8_t*)0x7fff001fedfd = t432;
    *(uint8_t*)0x7fff001fedfc = t433;
    *(uint8_t*)0x7fff001fedfb = t434;
    *(uint8_t*)0x7fff001fedfa = t435;
    *(uint8_t*)0x7fff001fedf9 = t436;
    *(uint64_t*)0x7fff001fedf8 = v4614;

    // 0x1814a299b: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4663;

    // 0x1814a29d6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x23;
    *(uint8_t*)0x7fff001fed56 = 0x9;
    *(uint8_t*)0x7fff001fed55 = 0x87;
    *(uint8_t*)0x7fff001fed54 = 0x2c;
    *(uint8_t*)0x7fff001fed53 = 0xda;
    *(uint8_t*)0x7fff001fed52 = 0xc9;
    *(uint8_t*)0x7fff001fed51 = 0x6b;
    *(uint64_t*)0x7fff001fed50 = v4719;

    // 0x1814a29fd: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x47;
    *(uint8_t*)0x7fff001fed46 = 0x2f;
    *(uint8_t*)0x7fff001fed45 = 0x2b;
    *(uint8_t*)0x7fff001fed44 = 0xba;
    *(uint8_t*)0x7fff001fed43 = 0x52;
    *(uint8_t*)0x7fff001fed42 = 0x4f;
    *(uint8_t*)0x7fff001fed41 = 0xd1;
    *(uint64_t*)0x7fff001fed40 = v4765;

    // 0x1814a2a42: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t437;
    *(uint8_t*)0x7fff001fedee = t438;
    *(uint8_t*)0x7fff001feded = t439;
    *(uint8_t*)0x7fff001fedec = t440;
    *(uint8_t*)0x7fff001fedeb = t441;
    *(uint8_t*)0x7fff001fedea = t442;
    *(uint8_t*)0x7fff001fede9 = t443;
    *(uint64_t*)0x7fff001fede8 = v4855;

    // 0x1814a2acd: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5010;

    // 0x1814a2af5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd566a9dffd45c113;

    // 0x1814a2afc: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5073;

    // 0x1814a2b0a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5086;

    // 0x1814a2b4d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb7e01213ea1c5e74;

    // 0x1814a2b54: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5176;

    // 0x1814a2b5f: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1814a2ba8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x74e2014b20fed535;

    // 0x1814a2baf: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5291;

    // 0x1814a2bbd: mov dword ptr [rbp - 0x68], r9d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1814a2bf0: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xdd;
    *(uint8_t*)0x7fff001fed3e = 0x8b;
    *(uint8_t*)0x7fff001fed3d = 0xc7;
    *(uint8_t*)0x7fff001fed3c = 0x7f;
    *(uint8_t*)0x7fff001fed3b = 0x37;
    *(uint8_t*)0x7fff001fed3a = 0xa5;
    *(uint8_t*)0x7fff001fed39 = 0xa9;
    *(uint64_t*)0x7fff001fed38 = v5366;

    // 0x1814a2c13: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5414;

    // 0x1814a2c90: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5567;

    // 0x1814a2ca8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1e40c96bf661bec6;

    // 0x1814a2cb2: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5608;

    // 0x1814a2cf2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x67dd4bcc3a4d103e;

    // 0x1814a2cf9: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814a2d42: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x18935d06f712054e;

    // 0x1814a2d49: mov dword ptr [rbp - 0x64], r9d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1814a2d80: mov qword ptr [rcx + r8], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4796;

    // 0x1814a2d8e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x5c;
    *(uint8_t*)0x7fff001fedf6 = 0xdf;
    *(uint8_t*)0x7fff001fedf5 = 0x41;
    *(uint8_t*)0x7fff001fedf4 = 0xe5;
    *(uint8_t*)0x7fff001fedf3 = 0x45;
    *(uint8_t*)0x7fff001fedf2 = 0x87;
    *(uint8_t*)0x7fff001fedf1 = 0xcc;
    *(uint64_t*)0x7fff001fedf0 = v5863;

    // 0x1814a2e96: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6170;

    // 0x1814a2f03: movzx eax, al
    *(bytes<0>*)<sym> = t429;

    // 0x1814a2f16: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t444;
    *(uint8_t*)0x7fff001fedfe = t445;
    *(uint8_t*)0x7fff001fedfd = t446;
    *(uint8_t*)0x7fff001fedfc = t447;
    *(uint8_t*)0x7fff001fedfb = t448;
    *(uint8_t*)0x7fff001fedfa = t449;
    *(uint8_t*)0x7fff001fedf9 = t450;
    *(uint64_t*)0x7fff001fedf8 = v6327;

    // 0x1814a2f79: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t451;
    *(uint8_t*)0x7fff001fee46 = t452;
    *(uint8_t*)0x7fff001fee45 = t453;
    *(uint8_t*)0x7fff001fee44 = t454;
    *(uint8_t*)0x7fff001fee43 = t455;
    *(uint8_t*)0x7fff001fee42 = t456;
    *(uint8_t*)0x7fff001fee41 = t457;
    *(uint64_t*)0x7fff001fee40 = v6335;

    // 0x1814a2f7c: mov qword ptr [r15 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6425;

    // 0x1814a2fe6: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t458;
    *(uint8_t*)0x7fff001fee7e = t459;
    *(uint8_t*)0x7fff001fee7d = t460;
    *(uint8_t*)0x7fff001fee7c = t461;
    *(uint8_t*)0x7fff001fee7b = t462;
    *(uint8_t*)0x7fff001fee7a = t463;
    *(uint8_t*)0x7fff001fee79 = t464;
    *(uint64_t*)0x7fff001fee78 = v6585;

    // 0x1814a3001: mov qword ptr [r15 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6627;

    // 0x1814a309d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6227;

    // 0x1814a30ae: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6325;

    // 0x1814a30bc: mov qword ptr [r15 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t465;
    *(uint8_t*)0x7fff001feec6 = t466;
    *(uint8_t*)0x7fff001feec5 = t467;
    *(uint8_t*)0x7fff001feec4 = t468;
    *(uint8_t*)0x7fff001feec3 = t469;
    *(uint8_t*)0x7fff001feec2 = t470;
    *(uint8_t*)0x7fff001feec1 = t471;
    *(uint64_t*)0x7fff001feec0 = v6851;

    // 0x1814a3110: mov qword ptr [r15 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t472;
    *(uint8_t*)0x7fff001fef0e = t473;
    *(uint8_t*)0x7fff001fef0d = t474;
    *(uint8_t*)0x7fff001fef0c = t475;
    *(uint8_t*)0x7fff001fef0b = t476;
    *(uint8_t*)0x7fff001fef0a = t477;
    *(uint8_t*)0x7fff001fef09 = t478;
    *(uint64_t*)0x7fff001fef08 = v6972;

    // 0x1814a3133: mov qword ptr [r15 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t479;
    *(uint8_t*)0x7fff001fef7e = t480;
    *(uint8_t*)0x7fff001fef7d = t481;
    *(uint8_t*)0x7fff001fef7c = t482;
    *(uint8_t*)0x7fff001fef7b = t483;
    *(uint8_t*)0x7fff001fef7a = t484;
    *(uint8_t*)0x7fff001fef79 = t485;
    *(uint64_t*)0x7fff001fef78 = v7003;

    // 0x1814a32c3: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7122;

    // 0x1814a32e0: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7481;

    // 0x1814a32e8: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7473;

    // 0x1814a338f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t486;
    *(uint8_t*)0x7fff001fefde = t487;
    *(uint8_t*)0x7fff001fefdd = t488;
    *(uint8_t*)0x7fff001fefdc = t489;
    *(uint8_t*)0x7fff001fefdb = t490;
    *(uint8_t*)0x7fff001fefda = t491;
    *(uint8_t*)0x7fff001fefd9 = t492;
    *(uint64_t*)0x7fff001fefd8 = v7661;

    // 0x1814a33ee: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7766;

    // 0x1814a3414: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7801;

    // 0x18039aa5d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x18039aa62;

    // 0x18039aa6a: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x18039aa6f;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t493;
    *(uint8_t*)0x7fff001feff6 = t494;
    *(uint8_t*)0x7fff001feff5 = t495;
    *(uint8_t*)0x7fff001feff4 = t496;
    *(uint8_t*)0x7fff001feff3 = t497;
    *(uint8_t*)0x7fff001feff2 = t498;
    *(uint8_t*)0x7fff001feff1 = t499;
    *(uint64_t*)0x7fff001feff0 = v8072;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t500;
    *(uint8_t*)0x7fff001fefee = t501;
    *(uint8_t*)0x7fff001fefed = t502;
    *(uint8_t*)0x7fff001fefec = t503;
    *(uint8_t*)0x7fff001fefeb = t504;
    *(uint8_t*)0x7fff001fefea = t505;
    *(uint8_t*)0x7fff001fefe9 = t506;
    *(uint64_t*)0x7fff001fefe8 = v8076;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t507;
    *(uint8_t*)0x7fff001fefe6 = t508;
    *(uint8_t*)0x7fff001fefe5 = t509;
    *(uint8_t*)0x7fff001fefe4 = t510;
    *(uint8_t*)0x7fff001fefe3 = t511;
    *(uint8_t*)0x7fff001fefe2 = t512;
    *(uint8_t*)0x7fff001fefe1 = t513;
    *(uint64_t*)0x7fff001fefe0 = v8096;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8086;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t514;
    *(uint8_t*)0x7fff001fefd6 = t515;
    *(uint8_t*)0x7fff001fefd5 = t516;
    *(uint8_t*)0x7fff001fefd4 = t517;
    *(uint8_t*)0x7fff001fefd3 = t518;
    *(uint8_t*)0x7fff001fefd2 = t519;
    *(uint8_t*)0x7fff001fefd1 = t520;
    *(uint64_t*)0x7fff001fefd0 = v8092;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t521;
    *(uint8_t*)0x7fff001fefce = t522;
    *(uint8_t*)0x7fff001fefcd = t523;
    *(uint8_t*)0x7fff001fefcc = t524;
    *(uint8_t*)0x7fff001fefcb = t525;
    *(uint8_t*)0x7fff001fefca = t526;
    *(uint8_t*)0x7fff001fefc9 = t527;
    *(uint64_t*)0x7fff001fefc8 = v8050;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t528;
    *(uint8_t*)0x7fff001fefc6 = t529;
    *(uint8_t*)0x7fff001fefc5 = t530;
    *(uint8_t*)0x7fff001fefc4 = t531;
    *(uint8_t*)0x7fff001fefc3 = t532;
    *(uint8_t*)0x7fff001fefc2 = t533;
    *(uint8_t*)0x7fff001fefc1 = t534;
    *(uint64_t*)0x7fff001fefc0 = v8106;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t535;
    *(uint8_t*)0x7fff001fefbe = t536;
    *(uint8_t*)0x7fff001fefbd = t537;
    *(uint8_t*)0x7fff001fefbc = t538;
    *(uint8_t*)0x7fff001fefbb = t539;
    *(uint8_t*)0x7fff001fefba = t540;
    *(uint8_t*)0x7fff001fefb9 = t541;
    *(uint64_t*)0x7fff001fefb8 = v8084;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8238;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8238;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
    *(uint64_t*)0x7fff001fefb0 = v8232;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8337;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t549;
    *(uint8_t*)0x7fff001fef86 = t550;
    *(uint8_t*)0x7fff001fef85 = t551;
    *(uint8_t*)0x7fff001fef84 = t552;
    *(uint8_t*)0x7fff001fef83 = t553;
    *(uint8_t*)0x7fff001fef82 = t554;
    *(uint8_t*)0x7fff001fef81 = t555;
    *(uint64_t*)0x7fff001fef80 = v8234;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8356;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t557;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t558;
    *(uint8_t*)0x7fff001fefa6 = t559;
    *(uint8_t*)0x7fff001fefa5 = t560;
    *(uint8_t*)0x7fff001fefa4 = t561;
    *(uint8_t*)0x7fff001fefa3 = t562;
    *(uint8_t*)0x7fff001fefa2 = t563;
    *(uint8_t*)0x7fff001fefa1 = t564;
    *(uint64_t*)0x7fff001fefa0 = v8078;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;
```

# Devirtualized pseudocode — chain bdll_18040692c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040692c` |
| seed | `0xf302d4d56d4fa2f9` |
| insns_emulated | `3761` |
| expected_insns | `1033` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7f17072c880a222` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 6555 |
| stmts after lifting | 2405 |
| constant-only writes before fold | 1181 |
| constant-only writes after fold  | 1181 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 559 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x4bb37f8004da8080
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x7f17072c880a224
```

## CSE common sub-expressions

```
    t1 = (v2837 - v2831)
    t2 = (v2841 - v3132)
    t3 = (v3147 + v3139)
    t4 = (v3132 + v2831)
    t5 = (v3190 - v3022)
    t6 = (v3200 - v3183)
    t7 = (v3210 + v3202)
    t8 = (v3183 + v3022)
    t9 = (v3192 - v3263)
   t10 = (v3278 + v3270)
   t11 = (v3263 + v3022)
   t12 = (v3427 & v3425)
   t13 = (v3436 + v3020)
   t14 = (v3438 & v3425)
   t15 = (v3453 >> 0x25)
   t16 = zext<?>(v3472)
   t17 = zext<?>(v3475)
   t18 = (v3476 << 0x25)
   t19 = (v3484 | v3446)
   t20 = (v3511 - v3491)
   t21 = (v3570 & v3425)
   t22 = zext<?>(v3587)
   t23 = zext<?>(v3590)
   t24 = zext<?>(v3607)
   t25 = (v3549 + 0x1000)
   t26 = (v3624 & v3425)
   t27 = zext<?>(v3649)
   t28 = zext<?>(v3658)
   t29 = zext<?>(v3666)
   t30 = -(v3685)
   t31 = (v3687 & v3425)
   t32 = -(v3455)
   t33 = (v3704 & v3425)
   t34 = concat(0x0, (((~(v3750) & ~(v3754)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v3777)
   t36 = zext<?>(v3786)
   t37 = zext<?>(v3806)
   t38 = zext<?>(v3822)
   t39 = zext<?>(v3830)
   t40 = concat(extract<63:8>(v3838), (extract<7:0>(v3830) & extract<7:0>(v3666)))
   t41 = concat(extract<63:8>(v3838), ((extract<7:0>(v3830) & extract<7:0>(v3666)) ^ extract<7:0>(v3666)))
   t42 = (v3616 << 0x25)
   t43 = (v3854 | v3572)
   t44 = (v3870 ^ v3868)
   t45 = (v3872 * v3868)
   t46 = (v3883 >> 0x3c)
   t47 = (v3892 >> 0x20)
   t48 = (v3894 >> (zext<64>(extract<7:0>(v3885)) & 0x3f))
   t49 = (v3910 ^ v3908)
   t50 = (v3912 * v3908)
   t51 = (v3923 >> 0x3c)
   t52 = (v3932 >> 0x20)
   t53 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t54 = (v3901 ^ v3879)
   t55 = (v3948 * v3868)
   t56 = (v3941 ^ v3919)
   t57 = (v3959 * v3908)
   t58 = (v3955 ^ v3966)
   t59 = (v3977 ^ v3970)
   t60 = (v3988 ^ v3986)
   t61 = (v3990 * v3986)
   t62 = (v4001 >> 0x3c)
   t63 = (v4010 >> 0x20)
   t64 = (v4012 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t65 = (v4019 ^ v3997)
   t66 = (v4026 * v3986)
   t67 = (v4033 ^ v3966)
   t68 = (v4044 ^ v4037)
   t69 = (v4046 | v3979)
   t70 = (v3861 ^ v4060)
   t71 = (v4062 * v4060)
   t72 = (v4073 >> 0x3c)
   t73 = (v4082 >> 0x20)
   t74 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
   t75 = (v4091 ^ v4069)
   t76 = (v4098 * v4060)
   t77 = (v4105 ^ v3966)
   t78 = (v4116 ^ v4109)
   t79 = (v4118 | v4053)
   t80 = concat(extract<63:8>(v4125), ((v4130 == 0) ? 0x1 : 0x0))
   t81 = (v3491 - v4134)
   t82 = (v4136 - v3421)
   t83 = concat(extract<63:8>(v3838), ~(((extract<7:0>(v3830) & extract<7:0>(v3666)) ^ extract<7:0>(v3666))))
   t84 = concat(extract<63:8>(v4125), (((v4130 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3830) & extract<7:0>(v3666)) ^ extract<7:0>(v3666)))))
   t85 = concat(extract<63:8>(v3831), (extract<7:0>(v3830) & (((v4130 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3830) & extract<7:0>(v3666)) ^ extract<7:0>(v3666))))))
   t86 = concat(extract<63:8>(v3831), ((extract<7:0>(v3830) & (((v4130 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3830) & extract<7:0>(v3666)) ^ extract<7:0>(v3666))))) ^ (((v4130 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3830) & extract<7:0>(v3666)) ^ extract<7:0>(v3666))))))
   t87 = zext<?>(v4184)
   t88 = (v3513 * v4185)
   t89 = (v4152 + v4198)
   t90 = (v4438 ^ v4434)
   t91 = (v4440 * v4434)
   t92 = (v4451 >> 0x3c)
   t93 = (v4460 >> 0x20)
   t94 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
   t95 = (v4478 ^ v4476)
   t96 = (v4480 * v4476)
   t97 = (v4491 >> 0x3c)
   t98 = (v4500 >> 0x20)
   t99 = (v4502 >> (zext<64>(extract<7:0>(v4493)) & 0x3f))
  t100 = (v4469 ^ v4447)
  t101 = (v4516 * v4434)
  t102 = (v4509 ^ v4487)
  t103 = (v4527 * v4476)
  t104 = (v4534 ^ v4523)
  t105 = (v4545 + v4538)
  t106 = (v4557 ^ v4555)
  t107 = (v4559 * v4555)
  t108 = (v4570 >> 0x3c)
  t109 = (v4579 >> 0x20)
  t110 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
  t111 = (v4588 ^ v4566)
  t112 = (v4595 * v4555)
  t113 = (v4602 ^ v4523)
  t114 = (v4613 ^ v4606)
  t115 = (v4624 ^ v4622)
  t116 = (v4626 * v4622)
  t117 = (v4637 >> 0x3c)
  t118 = (v4646 >> 0x20)
  t119 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
  t120 = (v4655 ^ v4633)
  t121 = (v4662 * v4622)
  t122 = (v4669 ^ v4523)
  t123 = (v4680 ^ v4673)
  t124 = (v4682 | v4615)
  t125 = concat(0x0, ((v4701 == 1) ? 0x1 : 0x0))
  t126 = (v4707 ^ v4705)
  t127 = (v4709 * v4705)
  t128 = (v4720 >> 0x3c)
  t129 = (v4729 >> 0x20)
  t130 = (v4731 >> (zext<64>(extract<7:0>(v4722)) & 0x3f))
  t131 = (v4738 ^ v4716)
  t132 = (v4745 * v4705)
  t133 = (v4752 ^ v4523)
  t134 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v4782)
  t136 = (v4783 * v4547)
  t137 = (v4819 ^ v4815)
  t138 = (v4821 * v4815)
  t139 = (v4832 >> 0x3c)
  t140 = (v4841 >> 0x20)
  t141 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
  t142 = (v4850 ^ v4828)
  t143 = (v4857 * v4815)
  t144 = (v4870 ^ v4868)
  t145 = (v4872 * v4868)
  t146 = (v4883 >> 0x3c)
  t147 = (v4892 >> 0x20)
  t148 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
  t149 = (v4901 ^ v4879)
  t150 = (v4908 * v4868)
  t151 = (v4915 ^ v4864)
  t152 = (v4926 ^ v4919)
  t153 = (v4937 ^ v4935)
  t154 = (v4939 * v4935)
  t155 = (v4950 >> 0x3c)
  t156 = (v4959 >> 0x20)
  t157 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
  t158 = (v4968 ^ v4946)
  t159 = (v4975 * v4935)
  t160 = (v4982 ^ v4864)
  t161 = (v4995 ^ v4993)
  t162 = (v4999 * v4993)
  t163 = (v5010 >> 0x3c)
  t164 = (v5019 >> 0x20)
  t165 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
  t166 = (v5035 ^ v4986)
  t167 = (v5037 | v4928)
  t168 = (v5028 ^ v5006)
  t169 = (v5051 * v4993)
  t170 = (v5058 ^ v4864)
  t171 = (v5069 ^ v5062)
  t172 = (v5098 - v4790)
  t173 = (v5071 | v5044)
  t174 = concat(0x0, ((v5124 == 1) ? 0x1 : 0x0))
  t175 = (v5130 ^ v5128)
  t176 = (v5132 * v5128)
  t177 = (v5143 >> 0x3c)
  t178 = (v5152 >> 0x20)
  t179 = (v5154 >> (zext<64>(extract<7:0>(v5145)) & 0x3f))
  t180 = zext<?>(v5168)
  t181 = (v5161 ^ v5139)
  t182 = (v5187 * v5128)
  t183 = (v5194 ^ v4864)
  t184 = (v5108 + v4790)
  t185 = (v5224 - v5216)
  t186 = (v5234 + v5226)
  t187 = (v5236 * v5169)
  t188 = (v5244 + v5216)
  t189 = (v5478 - v5248)
  t190 = concat(extract<63:8>(v5062), 0x0)
  t191 = (v5248 + v5501)
  t192 = (v5709 - v5707)
  t193 = (v5719 + v5711)
  t194 = concat(extract<63:8>(v6014), v4183)
  t195 = zext<?>(v6023)
  t196 = -(v5707)
  t197 = (v6062 + v6054)
  t198 = (v5248 + v2805)
  t199 = (v6072 + v5501)
  t200 = (v6096 + v6088)
  t201 = zext<?>(v6166)
  t202 = zext<?>(v6171)
  t203 = zext<?>(v6181)
  t204 = zext<?>(v6184)
  t205 = zext<?>(v6192)
  t206 = zext<?>(v6201)
  t207 = zext<?>(v6210)
  t208 = zext<?>(v6218)
  t209 = zext<?>(v6227)
  t210 = zext<?>(v6230)
  t211 = zext<?>(v6239)
  t212 = (v6247 >> 0x1f)
  t213 = zext<?>(v6256)
  t214 = zext<?>(v6259)
  t215 = (v6267 >> 0x1e)
  t216 = zext<?>(v6276)
  t217 = concat(0x0, (((~(v6293) & ~(v6297)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6309)
  t219 = zext<?>(v6320)
  t220 = zext<?>(v6329)
  t221 = (v6330 << 0x1f)
  t222 = (v6240 | v6340)
  t223 = zext<?>(v6354)
  t224 = zext<?>(v6362)
  t225 = (v6370 >> 0x3e)
  t226 = (v6379 >> 0x3d)
  t227 = concat(extract<63:8>(v6355), (((~(v6390) & ~(v6394)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v6398)
  t229 = zext<?>(v6406)
  t230 = concat(extract<63:8>(v6407), ((v6420 == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, ((((~(v6293) & ~(v6297)) == 1) ? 0x1 : 0x0) & ((v6420 == 1) ? 0x1 : 0x0)))
  t232 = concat(0x0, (((((~(v6293) & ~(v6297)) == 1) ? 0x1 : 0x0) & ((v6420 == 1) ? 0x1 : 0x0)) | (((~(v6390) & ~(v6394)) == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, ((((((~(v6293) & ~(v6297)) == 1) ? 0x1 : 0x0) & ((v6420 == 1) ? 0x1 : 0x0)) | (((~(v6390) & ~(v6394)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6381)))
  t234 = concat(extract<63:8>(v6372), (extract<7:0>(v6372) + zext<?>(v6448)))
  t235 = concat(0x0, ~(((((((~(v6293) & ~(v6297)) == 1) ? 0x1 : 0x0) & ((v6420 == 1) ? 0x1 : 0x0)) | (((~(v6390) & ~(v6394)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6381))))
  t236 = concat(0x0, (~(((((((~(v6293) & ~(v6297)) == 1) ? 0x1 : 0x0) & ((v6420 == 1) ? 0x1 : 0x0)) | (((~(v6390) & ~(v6394)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6381))) + (extract<7:0>(v6372) + zext<?>(v6448))))
  t237 = (v6347 & v6472)
  t238 = zext<?>(v6482)
  t239 = (v6483 << 0x3e)
  t240 = (v6474 | v6485)
  t241 = (v6499 - v6492)
  t242 = -(v6661)
  t243 = zext<?>(v6683)
  t244 = (v6686 | v6575)
  t245 = (v6575 + v6684)
  t246 = -(v6688)
  t247 = concat(0x0, (((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0))
  t248 = (v6684 + v6703)
  t249 = (v6728 + 0x1ff)
  t250 = zext<?>(v6746)
  t251 = (v6747 << 0x25)
  t252 = (v6730 & v6652)
  t253 = (v6762 - v6661)
  t254 = (v6769 + v6755)
  t255 = (v6815 & v6164)
  t256 = (v6817 + v6817)
  t257 = (v6813 + v6164)
  t258 = (v6832 - v6824)
  t259 = (v6846 >> 0x24)
  t260 = (v6164 >> 0x24)
  t261 = zext<?>(v6864)
  t262 = (v6492 - v6883)
  t263 = (v6897 & v6899)
  t264 = (v6834 & v6899)
  t265 = (v6855 >> 0x25)
  t266 = (v6844 >> 0x25)
  t267 = zext<?>(v6937)
  t268 = (v6836 & v6899)
  t269 = zext<?>(v6961)
  t270 = (v6962 << 0x25)
  t271 = (v6987 | v6946)
  t272 = (v7001 - v6883)
  t273 = (v7003 - v6893)
  t274 = (v7023 + v6883)
  t275 = (v7050 - v7052)
  t276 = (v7054 + v7043)
  t277 = (v7070 + v7062)
  t278 = (v7080 + v7052)
  t279 = zext<?>(v7094)
  t280 = zext<?>(v7097)
  t281 = -(v7098)
  t282 = (v7105 + v7092)
  t283 = (v7113 + 0x27)
  t284 = (v7092 + 0x27)
  t285 = (v7129 & v6899)
  t286 = zext<?>(v7154)
  t287 = (v7121 & v6899)
  t288 = zext<?>(v7178)
  t289 = (v7179 << 0x25)
  t290 = (v7163 - v7084)
  t291 = (v7194 + v7187)
  t292 = (v7210 << 0x25)
  t293 = (v7219 - v7084)
  t294 = (v7221 + v7212)
  t295 = (v7286 - v7288)
  t296 = (v7298 | v5169)
  t297 = (v7300 | v6874)
  t298 = (v7325 * v7290)
  t299 = (v7332 + v7288)
  t300 = -(v7362)
  t301 = (v7284 >> 0x3)
  t302 = (v7391 - v7362)
  t303 = -(v7429)
  t304 = (v7447 - v7429)
  t305 = concat(extract<63:8>(v7485), 0x1)
  t306 = concat(extract<63:8>(v7485), 0x0)
  t307 = (v6994 - v7770)
  t308 = (v7949 + v5198)
  t309 = (v7951 * v5169)
  t310 = (v7977 + v7959)
  t311 = (v8004 * v8006)
  t312 = (v8014 * v8006)
  t313 = (v8026 + v8022)
  t314 = (v8022 - v8036)
  t315 = (v8048 + v8040)
  t316 = (v8072 + v8070)
  t317 = (v8008 + v7965)
  t318 = (v8086 + v8036)
  t319 = (v8110 + v7542)
  t320 = (v8126 + v8118)
  t321 = (v8312 * v8310)
  t322 = (v8318 >> 0x20)
  t323 = (v8327 >> 0x3c)
  t324 = (v8320 >> (zext<64>(extract<7:0>(v8329)) & 0x3f))
  t325 = (v8336 ^ v8314)
  t326 = (v8345 * v8310)
  t327 = (v8352 ^ v8308)
  t328 = (v8363 * v8356)
  t329 = -(v8365)
  t330 = (v8381 * v8356)
  t331 = -(v8383)
  t332 = (v8399 * v8356)
  t333 = -(v8401)
  t334 = (v8417 * v8356)
  t335 = (v8423 ^ v8308)
  t336 = (v8425 ^ v8419)
  t337 = (v8439 * v8356)
  t338 = (v8445 - v8441)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2050)
  t347 = extract<55:48>(v2050)
  t348 = extract<47:40>(v2050)
  t349 = extract<39:32>(v2050)
  t350 = extract<31:24>(v2050)
  t351 = extract<23:16>(v2050)
  t352 = extract<15:8>(v2050)
  t353 = extract<63:56>(v2056)
  t354 = extract<55:48>(v2056)
  t355 = extract<47:40>(v2056)
  t356 = extract<39:32>(v2056)
  t357 = extract<31:24>(v2056)
  t358 = extract<23:16>(v2056)
  t359 = extract<15:8>(v2056)
  t360 = extract<63:56>(v2048)
  t361 = extract<55:48>(v2048)
  t362 = extract<47:40>(v2048)
  t363 = extract<39:32>(v2048)
  t364 = extract<31:24>(v2048)
  t365 = extract<23:16>(v2048)
  t366 = extract<15:8>(v2048)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<63:56>(v2055)
  t375 = extract<55:48>(v2055)
  t376 = extract<47:40>(v2055)
  t377 = extract<39:32>(v2055)
  t378 = extract<31:24>(v2055)
  t379 = extract<23:16>(v2055)
  t380 = extract<15:8>(v2055)
  t381 = extract<63:56>(v2054)
  t382 = extract<55:48>(v2054)
  t383 = extract<47:40>(v2054)
  t384 = extract<39:32>(v2054)
  t385 = extract<31:24>(v2054)
  t386 = extract<23:16>(v2054)
  t387 = extract<15:8>(v2054)
  t388 = extract<63:56>(v2051)
  t389 = extract<55:48>(v2051)
  t390 = extract<47:40>(v2051)
  t391 = extract<39:32>(v2051)
  t392 = extract<31:24>(v2051)
  t393 = extract<23:16>(v2051)
  t394 = extract<15:8>(v2051)
  t395 = extract<63:56>(v2247)
  t396 = extract<55:48>(v2247)
  t397 = extract<47:40>(v2247)
  t398 = extract<39:32>(v2247)
  t399 = extract<31:24>(v2247)
  t400 = extract<23:16>(v2247)
  t401 = extract<15:8>(v2247)
  t402 = extract<63:56>(v2058)
  t403 = extract<55:48>(v2058)
  t404 = extract<47:40>(v2058)
  t405 = extract<39:32>(v2058)
  t406 = extract<31:24>(v2058)
  t407 = extract<23:16>(v2058)
  t408 = extract<15:8>(v2058)
  t409 = extract<63:56>(v2053)
  t410 = extract<55:48>(v2053)
  t411 = extract<47:40>(v2053)
  t412 = extract<39:32>(v2053)
  t413 = extract<31:24>(v2053)
  t414 = extract<23:16>(v2053)
  t415 = extract<15:8>(v2053)
  t416 = extract<63:56>(v2057)
  t417 = extract<55:48>(v2057)
  t418 = extract<47:40>(v2057)
  t419 = extract<39:32>(v2057)
  t420 = extract<31:24>(v2057)
  t421 = extract<23:16>(v2057)
  t422 = extract<15:8>(v2057)
  t423 = extract<63:56>(v2818)
  t424 = extract<55:48>(v2818)
  t425 = extract<47:40>(v2818)
  t426 = extract<39:32>(v2818)
  t427 = extract<31:24>(v2818)
  t428 = extract<23:16>(v2818)
  t429 = extract<15:8>(v2818)
  t430 = extract<63:56>(v2900)
  t431 = extract<55:48>(v2900)
  t432 = extract<47:40>(v2900)
  t433 = extract<39:32>(v2900)
  t434 = extract<31:24>(v2900)
  t435 = extract<23:16>(v2900)
  t436 = extract<15:8>(v2900)
  t437 = extract<63:56>(v2994)
  t438 = extract<55:48>(v2994)
  t439 = extract<47:40>(v2994)
  t440 = extract<39:32>(v2994)
  t441 = extract<31:24>(v2994)
  t442 = extract<23:16>(v2994)
  t443 = extract<15:8>(v2994)
  t444 = extract<63:56>(v3007)
  t445 = extract<55:48>(v3007)
  t446 = extract<47:40>(v3007)
  t447 = extract<39:32>(v3007)
  t448 = extract<31:24>(v3007)
  t449 = extract<23:16>(v3007)
  t450 = extract<15:8>(v3007)
  t451 = extract<63:56>(v3024)
  t452 = extract<55:48>(v3024)
  t453 = extract<47:40>(v3024)
  t454 = extract<39:32>(v3024)
  t455 = extract<31:24>(v3024)
  t456 = extract<23:16>(v3024)
  t457 = extract<15:8>(v3024)
  t458 = extract<63:56>(v3076)
  t459 = extract<55:48>(v3076)
  t460 = extract<47:40>(v3076)
  t461 = extract<39:32>(v3076)
  t462 = extract<31:24>(v3076)
  t463 = extract<23:16>(v3076)
  t464 = extract<15:8>(v3076)
  t465 = (v3446 - v3429)
  t466 = extract<31:0>(v3457)
  t467 = ((v3472 + 0xffffffff) + zext<?>(v3466))
  t468 = (v3587 + zext<?>(v3581))
  t469 = ((v3590 + 0xffffffff) + 0x1)
  t470 = (v3632 - v3572)
  t471 = (v3607 + zext<?>(v3641))
  t472 = (v3649 >> 0x1a)
  t473 = (v3658 & 0x1)
  t474 = extract<63:56>(v3455)
  t475 = extract<55:48>(v3455)
  t476 = extract<47:40>(v3455)
  t477 = extract<39:32>(v3455)
  t478 = extract<31:24>(v3455)
  t479 = extract<23:16>(v3455)
  t480 = extract<15:8>(v3455)
  t481 = extract<63:56>(v3704)
  t482 = extract<55:48>(v3704)
  t483 = extract<47:40>(v3704)
  t484 = extract<39:32>(v3704)
  t485 = extract<31:24>(v3704)
  t486 = extract<23:16>(v3704)
  t487 = extract<15:8>(v3704)
  t488 = extract<63:56>(v3723)
  t489 = extract<55:48>(v3723)
  t490 = extract<47:40>(v3723)
  t491 = extract<39:32>(v3723)
  t492 = extract<31:24>(v3723)
  t493 = extract<23:16>(v3723)
  t494 = extract<15:8>(v3723)
  t495 = (v3695 - v3723)
  t496 = (v3695 - 0x1)
  t497 = (0xffffffff + zext<?>(v3771))
  t498 = (v3777 - extract<31:0>(v3457))
  t499 = extract<63:56>(v3787)
  t500 = extract<55:48>(v3787)
  t501 = extract<47:40>(v3787)
  t502 = extract<39:32>(v3787)
  t503 = extract<31:24>(v3786)
  t504 = extract<23:16>(v3786)
  t505 = extract<15:8>(v3786)
  t506 = extract<31:0>((v3787 + v3756))
  t507 = extract<63:56>(v3807)
  t508 = extract<55:48>(v3807)
  t509 = extract<47:40>(v3807)
  t510 = extract<39:32>(v3807)
  t511 = extract<31:24>((v3787 + v3756))
  t512 = extract<23:16>((v3787 + v3756))
  t513 = extract<15:8>((v3787 + v3756))
  t514 = (v3806 >> 0x1a)
  t515 = (v3822 & 0x1)
  t516 = ((extract<7:0>(v3830) & (((v4130 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3830) & extract<7:0>(v3666)) ^ extract<7:0>(v3666))))) ^ (((v4130 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3830) & extract<7:0>(v3666)) ^ extract<7:0>(v3666)))))
  t517 = zext<?>(v4183)
  t518 = extract<63:56>(v4185)
  t519 = extract<55:48>(v4185)
  t520 = extract<47:40>(v4185)
  t521 = extract<39:32>(v4185)
  t522 = extract<31:24>(v4184)
  t523 = extract<23:16>(v4184)
  t524 = extract<15:8>(v4184)
  t525 = (v4756 - v4763)
  t526 = (extract<31:0>(v4780) & extract<31:0>(v4703))
  t527 = (extract<31:0>(v5126) & 0x1)
  t528 = extract<63:56>(v5169)
  t529 = extract<55:48>(v5169)
  t530 = extract<47:40>(v5169)
  t531 = extract<39:32>(v5169)
  t532 = extract<31:24>(v5168)
  t533 = extract<23:16>(v5168)
  t534 = extract<15:8>(v5168)
  t535 = extract<63:56>(v5198)
  t536 = extract<55:48>(v5198)
  t537 = extract<47:40>(v5198)
  t538 = extract<39:32>(v5198)
  t539 = extract<31:24>(v5198)
  t540 = extract<23:16>(v5198)
  t541 = extract<15:8>(v5198)
  t542 = extract<63:56>(v6145)
  t543 = extract<55:48>(v6145)
  t544 = extract<47:40>(v6145)
  t545 = extract<39:32>(v6145)
  t546 = extract<31:24>(v6145)
  t547 = extract<23:16>(v6145)
  t548 = extract<15:8>(v6145)
  t549 = extract<31:0>(v6164)
  t550 = (v6166 & 0x7fffffff)
  t551 = (v6181 & 0x2da3f3f9)
  t552 = (v6184 + v6184)
  t553 = (0x2da3f3f9 + extract<31:0>(v6164))
  t554 = (v6201 & 0x7fffffff)
  t555 = -(v6192)
  t556 = extract<31:0>((v6164 + v6219))
  t557 = (v6227 + 0x2da3f3f9)
  t558 = (v6230 & 0x7fffffff)
  t559 = extract<31:0>(v6249)
  t560 = (v6256 & 0x7fffffff)
  t561 = (extract<31:0>(v6269) & 0x79404674)
  t562 = (v6239 - v6210)
  t563 = (v6210 - v6171)
  t564 = ((extract<31:0>(v6249) + 0x7ca0233a) + zext<?>(v6303))
  t565 = (v6309 - v6276)
  t566 = (v6320 - extract<31:0>(v6299))
  t567 = (v6329 & 0x7fffffff)
  t568 = (v6309 & 0x7fffffff)
  t569 = (v6354 - v6362)
  t570 = (v6276 | extract<31:0>(v6299))
  t571 = -(v6398)
  t572 = (v6406 & 0x7fffffff)
  t573 = (v6362 - v6259)
  t574 = (~(((((((~(v6293) & ~(v6297)) == 1) ? 0x1 : 0x0) & ((v6420 == 1) ? 0x1 : 0x0)) | (((~(v6390) & ~(v6394)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6381))) + (extract<7:0>(v6372) + zext<?>(v6448)))
  t575 = zext<?>(v6481)
  t576 = extract<31:0>(v3455)
  t577 = (v6684 - v6695)
  t578 = (v6695 - v6730)
  t579 = (extract<31:0>(v6726) - zext<?>(v6740))
  t580 = (extract<31:0>(v6848) & extract<31:0>(v6857))
  t581 = (v6908 - v6901)
  t582 = ((extract<31:0>(v6922) + extract<31:0>(v6915)) + zext<?>(v6931))
  t583 = (v6908 - v6946)
  t584 = (v6937 - (v6864 + zext<?>(v6955)))
  t585 = extract<31:0>(v7092)
  t586 = (v7094 & 0x27)
  t587 = (v7137 - 0x27)
  t588 = ((v3786 + concat(v3763, v3764, v3765, v3766)) + zext<?>(v7146))
  t589 = (v7137 - v7163)
  t590 = (v7154 - zext<?>(v7172))
  t591 = extract<63:56>(v7265)
  t592 = extract<55:48>(v7265)
  t593 = extract<47:40>(v7265)
  t594 = extract<39:32>(v7265)
  t595 = extract<31:24>(v7265)
  t596 = extract<23:16>(v7265)
  t597 = extract<15:8>(v7265)
  t598 = extract<63:56>(v7300)
  t599 = extract<55:48>(v7300)
  t600 = extract<47:40>(v7300)
  t601 = extract<39:32>(v7300)
  t602 = extract<31:24>(v7300)
  t603 = extract<23:16>(v7300)
  t604 = extract<15:8>(v7300)
  t605 = extract<63:56>(v7542)
  t606 = extract<55:48>(v7542)
  t607 = extract<47:40>(v7542)
  t608 = extract<39:32>(v7542)
  t609 = extract<31:24>(v7542)
  t610 = extract<23:16>(v7542)
  t611 = extract<15:8>(v7542)
  t612 = extract<63:56>(v6565)
  t613 = extract<55:48>(v6565)
  t614 = extract<47:40>(v6565)
  t615 = extract<39:32>(v6565)
  t616 = extract<31:24>(v6565)
  t617 = extract<23:16>(v6565)
  t618 = extract<15:8>(v6565)
  t619 = extract<63:56>(v6805)
  t620 = extract<55:48>(v6805)
  t621 = extract<47:40>(v6805)
  t622 = extract<39:32>(v6805)
  t623 = extract<31:24>(v6805)
  t624 = extract<23:16>(v6805)
  t625 = extract<15:8>(v6805)
  t626 = extract<63:56>(v7031)
  t627 = extract<55:48>(v7031)
  t628 = extract<47:40>(v7031)
  t629 = extract<39:32>(v7031)
  t630 = extract<31:24>(v7031)
  t631 = extract<23:16>(v7031)
  t632 = extract<15:8>(v7031)
  t633 = extract<63:56>(v7588)
  t634 = extract<55:48>(v7588)
  t635 = extract<47:40>(v7588)
  t636 = extract<39:32>(v7588)
  t637 = extract<31:24>(v7588)
  t638 = extract<23:16>(v7588)
  t639 = extract<15:8>(v7588)
  t640 = extract<63:56>(v7421)
  t641 = extract<55:48>(v7421)
  t642 = extract<47:40>(v7421)
  t643 = extract<39:32>(v7421)
  t644 = extract<31:24>(v7421)
  t645 = extract<23:16>(v7421)
  t646 = extract<15:8>(v7421)
  t647 = extract<63:56>(v7485)
  t648 = extract<55:48>(v7485)
  t649 = extract<47:40>(v7485)
  t650 = extract<39:32>(v7485)
  t651 = extract<31:24>(v7485)
  t652 = extract<23:16>(v7485)
  t653 = extract<15:8>(v7485)
  t654 = extract<63:56>(v7784)
  t655 = extract<55:48>(v7784)
  t656 = extract<47:40>(v7784)
  t657 = extract<39:32>(v7784)
  t658 = extract<31:24>(v7784)
  t659 = extract<23:16>(v7784)
  t660 = extract<15:8>(v7784)
  t661 = extract<63:56>(v7985)
  t662 = extract<55:48>(v7985)
  t663 = extract<47:40>(v7985)
  t664 = extract<39:32>(v7985)
  t665 = extract<31:24>(v7985)
  t666 = extract<23:16>(v7985)
  t667 = extract<15:8>(v7985)
  t668 = extract<63:56>(v8184)
  t669 = extract<55:48>(v8184)
  t670 = extract<47:40>(v8184)
  t671 = extract<39:32>(v8184)
  t672 = extract<31:24>(v8184)
  t673 = extract<23:16>(v8184)
  t674 = extract<15:8>(v8184)
  t675 = extract<63:56>(v8188)
  t676 = extract<55:48>(v8188)
  t677 = extract<47:40>(v8188)
  t678 = extract<39:32>(v8188)
  t679 = extract<31:24>(v8188)
  t680 = extract<23:16>(v8188)
  t681 = extract<15:8>(v8188)
  t682 = extract<63:56>(v8204)
  t683 = extract<55:48>(v8204)
  t684 = extract<47:40>(v8204)
  t685 = extract<39:32>(v8204)
  t686 = extract<31:24>(v8204)
  t687 = extract<23:16>(v8204)
  t688 = extract<15:8>(v8204)
  t689 = extract<63:56>(v8162)
  t690 = extract<55:48>(v8162)
  t691 = extract<47:40>(v8162)
  t692 = extract<39:32>(v8162)
  t693 = extract<31:24>(v8162)
  t694 = extract<23:16>(v8162)
  t695 = extract<15:8>(v8162)
  t696 = extract<63:56>(v8196)
  t697 = extract<55:48>(v8196)
  t698 = extract<47:40>(v8196)
  t699 = extract<39:32>(v8196)
  t700 = extract<31:24>(v8196)
  t701 = extract<23:16>(v8196)
  t702 = extract<15:8>(v8196)
  t703 = extract<7:0>(v8441)
  t704 = (0x2 * extract<7:0>(v8441))
  t705 = (0x3 * extract<7:0>(v8441))
  t706 = (0x4 * extract<7:0>(v8441))
  t707 = (0x5 * extract<7:0>(v8441))
  t708 = (0x6 * extract<7:0>(v8441))
  t709 = (0x7 * extract<7:0>(v8441))
  t710 = (0x8 * extract<7:0>(v8441))
  t711 = (0x9 * extract<7:0>(v8441))
  t712 = (0xa * extract<7:0>(v8441))
  t713 = (0xb * extract<7:0>(v8441))
  t714 = (0xc * extract<7:0>(v8441))
  t715 = (0xd * extract<7:0>(v8441))
  t716 = (0xe * extract<7:0>(v8441))
  t717 = (0xf * extract<7:0>(v8441))
  t718 = (0x10 * extract<7:0>(v8441))
  t719 = (0x11 * extract<7:0>(v8441))
  t720 = (0x12 * extract<7:0>(v8441))
  t721 = (0x13 * extract<7:0>(v8441))
  t722 = (0x14 * extract<7:0>(v8441))
  t723 = (0x15 * extract<7:0>(v8441))
  t724 = (0x16 * extract<7:0>(v8441))
  t725 = (0x17 * extract<7:0>(v8441))
  t726 = (0x18 * extract<7:0>(v8441))
  t727 = (0x19 * extract<7:0>(v8441))
  t728 = (0x1a * extract<7:0>(v8441))
  t729 = (0x1b * extract<7:0>(v8441))
  t730 = (0x1c * extract<7:0>(v8441))
  t731 = (0x1d * extract<7:0>(v8441))
  t732 = (0x1e * extract<7:0>(v8441))
  t733 = (0x1f * extract<7:0>(v8441))
  t734 = (0x20 * extract<7:0>(v8441))
  t735 = (0x21 * extract<7:0>(v8441))
  t736 = (0x22 * extract<7:0>(v8441))
  t737 = (0x23 * extract<7:0>(v8441))
  t738 = (0x24 * extract<7:0>(v8441))
  t739 = (0x25 * extract<7:0>(v8441))
  t740 = (0x26 * extract<7:0>(v8441))
  t741 = (0x27 * extract<7:0>(v8441))
  t742 = (0x28 * extract<7:0>(v8441))
  t743 = (0x29 * extract<7:0>(v8441))
  t744 = (0x2a * extract<7:0>(v8441))
  t745 = (0x2b * extract<7:0>(v8441))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816c8be4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811fdddc: mov rbp, rsp
    rbp = v2783;

    // 0x1811fdde6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1811fddf1: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1811fddfd: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1811fde05: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x1811fde14: mov rdi, rax
    rdi = v2835;

    // 0x1811fde17: mov r14, rax
    r14 = v2835;

    // 0x1811fde1a: sub rdi, rcx
    rdi = t1;

    // 0x1811fde44: mov rbx, r8
    rbx = v2885;

    // 0x1811fde4b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1811fde61: mov r8, rdx
    r8 = v2833;

    // 0x1811fde73: mov rdx, rax
    rdx = v2927;

    // 0x1811fde76: or rdx, rsi
    rdx = v2866;

    // 0x1811fde79: mov r10, rsi
    r10 = v2866;

    // 0x1811fde80: mov rax, rdx
    rax = v2942;

    // 0x1811fde83: mov r9, rdx
    r9 = v2942;

    // 0x1811fde8e: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x1811fde97: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1811fdea3: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1811fdeaf: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x1811fdeb7: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1811fdebf: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1811fdeec: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1811fdefb: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1811fdf25: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1811fdf46: sub rdi, rax
    rdi = t2;

    // 0x1811fdf53: add rsi, rdi
    rsi = t3;

    // 0x1811fdf56: add rax, rcx
    rax = t4;

    // 0x1811fdf5d: add rax, rsi
    rax = v3157;

    // 0x1811fdf7c: mov rcx, r14
    rcx = v2839;

    // 0x1811fdf7f: sub rcx, rdx
    rcx = t5;

    // 0x1811fdf82: mov rsi, rcx
    rsi = v3192;

    // 0x1811fdf85: sub rsi, rax
    rsi = t6;

    // 0x1811fdf92: add rdi, rsi
    rdi = t7;

    // 0x1811fdf99: add rax, rdx
    rax = t8;

    // 0x1811fdf9c: add rax, rdi
    rax = v3224;

    // 0x1811fdfbb: sub rcx, rax
    rcx = t9;

    // 0x1811fdfc8: add rsi, rcx
    rsi = t10;

    // 0x1811fdfcb: add rax, rdx
    rax = t11;

    // 0x1811fdfd2: add rax, rsi
    rax = v3288;

    // 0x1811fdfe4: mov rdi, r15
    rdi = v2981;

    // 0x1811fdfea: mov r15, r14
    r15 = v2839;

    // 0x1811fe033: imul rdi, rbx
    rdi = v3413;

    // 0x1811fe041: mov rax, r11
    rax = v3020;

    // 0x1811fe044: and rax, r14
    rax = t12;

    // 0x1811fe051: add rsi, r11
    rsi = t13;

    // 0x1811fe054: and rsi, r14
    rsi = t14;

    // 0x1811fe057: mov rcx, r11
    rcx = v3020;

    // 0x1811fe05a: mov rbx, r11
    rbx = v3020;

    // 0x1811fe05d: shr rcx, 0x25
    rcx = t15;

    // 0x1811fe064: mov r8d, ecx
    r8 = t16;

    // 0x1811fe067: adc r8d, -1
    r8 = t17;

    // 0x1811fe06b: shl r8, 0x25
    r8 = t18;

    // 0x1811fe06f: or r8, rsi
    r8 = t19;

    // 0x1811fe084: sub r12, r8
    r12 = t20;

    // 0x1811fe087: mov rax, rdx
    rax = v3498;

    // 0x1811fe08e: mov rsi, rdx
    rsi = v3498;

    // 0x1811fe097: mov r9, r11
    r9 = v3020;

    // 0x1811fe09a: sub r9, rdx
    r9 = v3547;

    // 0x1811fe09d: mov r15, rdx
    r15 = v3498;

    // 0x1811fe0a4: mov r13, r9
    r13 = v3549;

    // 0x1811fe0a7: and r13, r14
    r13 = t21;

    // 0x1811fe0ad: mov edx, ecx
    rdx = t22;

    // 0x1811fe0af: adc edx, 0
    rdx = t23;

    // 0x1811fe0b6: adc edx, -1
    rdx = t24;

    // 0x1811fe0b9: sub edx, eax
    rdx = t24;

    // 0x1811fe0bb: add r9, 0x1000
    r9 = t25;

    // 0x1811fe0c2: and r9, r14
    r9 = t26;

    // 0x1811fe0c8: mov r11d, edx
    r11 = t24;

    // 0x1811fe0cb: adc r11d, 0
    r11 = t27;

    // 0x1811fe0cf: shr r11d, 0x1a
    r11 = t28;

    // 0x1811fe0d3: and r11d, 1
    r11 = t29;

    // 0x1811fe0db: mov rsi, rbx
    rsi = v3455;

    // 0x1811fe0de: neg rsi
    rsi = t30;

    // 0x1811fe0e1: and rsi, r14
    rsi = t31;

    // 0x1811fe0e4: mov r9, r15
    r9 = v3557;

    // 0x1811fe0e7: sub r9, rbx
    r9 = t32;

    // 0x1811fe0f1: and r9, r14
    r9 = t33;

    // 0x1811fe0fd: seta bl
    rbx = t34;

    // 0x1811fe10b: adc eax, -1
    rax = t35;

    // 0x1811fe10e: sub eax, ecx
    rax = t36;

    // 0x1811fe117: lea ecx, [rax + rbx]
    rcx = t37;

    // 0x1811fe121: mov ebx, ecx
    rbx = t37;

    // 0x1811fe123: shr ebx, 0x1a
    rbx = t38;

    // 0x1811fe126: and ebx, 1
    rbx = t39;

    // 0x1811fe129: mov r14d, ebx
    r14 = t39;

    // 0x1811fe12c: and r14b, r11b
    r14 = t40;

    // 0x1811fe12f: xor r14b, r11b
    r14 = t41;

    // 0x1811fe132: shl rdx, 0x25
    rdx = t42;

    // 0x1811fe136: or rdx, r13
    rdx = t43;

    // 0x1811fe143: mov r9, rdx
    r9 = v3861;

    // 0x1811fe146: xor r9, r15
    r9 = t44;

    // 0x1811fe149: imul r9, r15
    r9 = t45;

    // 0x1811fe14d: mov rcx, r9
    rcx = v3879;

    // 0x1811fe150: shr rcx, 0x3c
    rcx = t46;

    // 0x1811fe154: mov r11, r9
    r11 = v3879;

    // 0x1811fe157: shr r11, 0x20
    r11 = t47;

    // 0x1811fe15b: shr r11, cl
    r11 = t48;

    // 0x1811fe168: mov rax, rdx
    rax = v3861;

    // 0x1811fe16b: xor rax, rsi
    rax = t49;

    // 0x1811fe16e: imul rax, rsi
    rax = t50;

    // 0x1811fe172: mov rcx, rax
    rcx = v3919;

    // 0x1811fe175: shr rcx, 0x3c
    rcx = t51;

    // 0x1811fe179: mov r13, rax
    r13 = v3919;

    // 0x1811fe17c: shr r13, 0x20
    r13 = t52;

    // 0x1811fe180: shr r13, cl
    r13 = t53;

    // 0x1811fe183: xor r11, r9
    r11 = t54;

    // 0x1811fe186: imul r11, r15
    r11 = t55;

    // 0x1811fe18a: xor r13, rax
    r13 = t56;

    // 0x1811fe18d: imul r13, rsi
    r13 = t57;

    // 0x1811fe191: xor r11, r13
    r11 = t58;

    // 0x1811fe19e: xor rax, r11
    rax = t59;

    // 0x1811fe1ab: mov r9, rdx
    r9 = v3861;

    // 0x1811fe1ae: xor r9, rsi
    r9 = t60;

    // 0x1811fe1b1: imul r9, rsi
    r9 = t61;

    // 0x1811fe1b5: mov rcx, r9
    rcx = v3997;

    // 0x1811fe1b8: shr rcx, 0x3c
    rcx = t62;

    // 0x1811fe1bc: mov r11, r9
    r11 = v3997;

    // 0x1811fe1bf: shr r11, 0x20
    r11 = t63;

    // 0x1811fe1c3: shr r11, cl
    r11 = t64;

    // 0x1811fe1c6: xor r11, r9
    r11 = t65;

    // 0x1811fe1c9: imul r11, rsi
    r11 = t66;

    // 0x1811fe1cd: xor r11, r13
    r11 = t67;

    // 0x1811fe1da: xor rsi, r11
    rsi = t68;

    // 0x1811fe1dd: or rsi, rax
    rsi = t69;

    // 0x1811fe1ea: xor rdx, rax
    rdx = t70;

    // 0x1811fe1ed: imul rdx, rax
    rdx = t71;

    // 0x1811fe1f1: mov rcx, rdx
    rcx = v4069;

    // 0x1811fe1f4: shr rcx, 0x3c
    rcx = t72;

    // 0x1811fe1f8: mov r9, rdx
    r9 = v4069;

    // 0x1811fe1fb: shr r9, 0x20
    r9 = t73;

    // 0x1811fe1ff: shr r9, cl
    r9 = t74;

    // 0x1811fe202: xor r9, rdx
    r9 = t75;

    // 0x1811fe205: imul r9, rax
    r9 = t76;

    // 0x1811fe209: xor r9, r13
    r9 = t77;

    // 0x1811fe216: xor rax, r9
    rax = t78;

    // 0x1811fe219: or rax, rsi
    rax = t79;

    // 0x1811fe21c: setne al
    rax = t80;

    // 0x1811fe226: sub r8, rcx
    r8 = t81;

    // 0x1811fe22c: sub r8, rdi
    r8 = t82;

    // 0x1811fe22f: not r14b
    r14 = t83;

    // 0x1811fe232: and al, r14b
    rax = t84;

    // 0x1811fe235: and bl, al
    rbx = t85;

    // 0x1811fe237: xor bl, al
    rbx = t86;

    // 0x1811fe239: movzx eax, bl
    rax = t87;

    // 0x1811fe240: imul r12, rax
    r12 = t88;

    // 0x1811fe244: add r8, r12
    r8 = t89;

    // 0x1811fe250: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2981;

    // 0x1811fe286: mov rdx, rsi
    rdx = v4214;

    // 0x1811fe292: mov rcx, rdx
    rcx = v4288;

    // 0x1811fe295: mov r13, rdx
    r13 = v4288;

    // 0x1811fe2ab: or rsi, rcx
    rsi = v4307;

    // 0x1811fe2b0: mov rcx, r13
    rcx = v4316;

    // 0x1811fe2d0: or rsi, rax
    rsi = v4409;

    // 0x1811fe2e4: mov r12, qword ptr [rbp - 0x58]
    r12 = v2900;

    // 0x1811fe2e8: mov rsi, r12
    rsi = v4436;

    // 0x1811fe2eb: xor rsi, rdx
    rsi = t90;

    // 0x1811fe2ee: imul rsi, rdx
    rsi = t91;

    // 0x1811fe2f2: mov rcx, rsi
    rcx = v4447;

    // 0x1811fe2f5: shr rcx, 0x3c
    rcx = t92;

    // 0x1811fe2f9: mov rax, rsi
    rax = v4447;

    // 0x1811fe2fc: shr rax, 0x20
    rax = t93;

    // 0x1811fe300: shr rax, cl
    rax = t94;

    // 0x1811fe30d: mov r8, r12
    r8 = v4436;

    // 0x1811fe310: xor r8, rdi
    r8 = t95;

    // 0x1811fe313: imul r8, rdi
    r8 = t96;

    // 0x1811fe317: mov rcx, r8
    rcx = v4487;

    // 0x1811fe31a: shr rcx, 0x3c
    rcx = t97;

    // 0x1811fe31e: mov r10, r8
    r10 = v4487;

    // 0x1811fe321: shr r10, 0x20
    r10 = t98;

    // 0x1811fe325: shr r10, cl
    r10 = t99;

    // 0x1811fe328: xor rax, rsi
    rax = t100;

    // 0x1811fe32b: imul rax, rdx
    rax = t101;

    // 0x1811fe32f: xor r10, r8
    r10 = t102;

    // 0x1811fe332: imul r10, rdi
    r10 = t103;

    // 0x1811fe336: xor r10, rax
    r10 = t104;

    // 0x1811fe343: add rdx, r10
    rdx = t105;

    // 0x1811fe350: mov rdi, r12
    rdi = v4436;

    // 0x1811fe353: xor rdi, rsi
    rdi = t106;

    // 0x1811fe356: imul rdi, rsi
    rdi = t107;

    // 0x1811fe35a: mov rcx, rdi
    rcx = v4566;

    // 0x1811fe35d: shr rcx, 0x3c
    rcx = t108;

    // 0x1811fe361: mov r8, rdi
    r8 = v4566;

    // 0x1811fe364: shr r8, 0x20
    r8 = t109;

    // 0x1811fe368: shr r8, cl
    r8 = t110;

    // 0x1811fe36b: xor r8, rdi
    r8 = t111;

    // 0x1811fe36e: imul r8, rsi
    r8 = t112;

    // 0x1811fe372: xor r8, rax
    r8 = t113;

    // 0x1811fe37f: xor rdi, r8
    rdi = t114;

    // 0x1811fe38c: mov r8, r12
    r8 = v4436;

    // 0x1811fe38f: xor r8, rsi
    r8 = t115;

    // 0x1811fe392: imul r8, rsi
    r8 = t116;

    // 0x1811fe396: mov rcx, r8
    rcx = v4633;

    // 0x1811fe399: shr rcx, 0x3c
    rcx = t117;

    // 0x1811fe39d: mov r10, r8
    r10 = v4633;

    // 0x1811fe3a0: shr r10, 0x20
    r10 = t118;

    // 0x1811fe3a4: shr r10, cl
    r10 = t119;

    // 0x1811fe3a7: xor r10, r8
    r10 = t120;

    // 0x1811fe3aa: imul r10, rsi
    r10 = t121;

    // 0x1811fe3ae: xor r10, rax
    r10 = t122;

    // 0x1811fe3bb: xor rcx, r10
    rcx = t123;

    // 0x1811fe3c0: or rcx, rdi
    rcx = t124;

    // 0x1811fe3c3: sete sil
    rsi = t125;

    // 0x1811fe3d1: mov r8, r12
    r8 = v4436;

    // 0x1811fe3d4: xor r8, rdi
    r8 = t126;

    // 0x1811fe3d7: imul r8, rdi
    r8 = t127;

    // 0x1811fe3db: mov rcx, r8
    rcx = v4716;

    // 0x1811fe3de: shr rcx, 0x3c
    rcx = t128;

    // 0x1811fe3e2: mov r10, r8
    r10 = v4716;

    // 0x1811fe3e5: shr r10, 0x20
    r10 = t129;

    // 0x1811fe3e9: shr r10, cl
    r10 = t130;

    // 0x1811fe3ec: xor r10, r8
    r10 = t131;

    // 0x1811fe3ef: imul r10, rdi
    r10 = t132;

    // 0x1811fe3f3: xor r10, rax
    r10 = t133;

    // 0x1811fe405: sete al
    rax = t134;

    // 0x1811fe408: and eax, esi
    rax = t135;

    // 0x1811fe40a: imul rax, rdx
    rax = t136;

    // 0x1811fe41a: mov r14, qword ptr [rbp - 0x30]
    r14 = v2923;

    // 0x1811fe42e: mov r9, qword ptr [rbp - 0x60]
    r9 = v3007;

    // 0x1811fe432: mov r8, r9
    r8 = v4817;

    // 0x1811fe435: xor r8, rdi
    r8 = t137;

    // 0x1811fe438: imul r8, rdi
    r8 = t138;

    // 0x1811fe43c: mov rcx, r8
    rcx = v4828;

    // 0x1811fe43f: shr rcx, 0x3c
    rcx = t139;

    // 0x1811fe443: mov rsi, r8
    rsi = v4828;

    // 0x1811fe446: shr rsi, 0x20
    rsi = t140;

    // 0x1811fe44a: shr rsi, cl
    rsi = t141;

    // 0x1811fe44d: xor rsi, r8
    rsi = t142;

    // 0x1811fe450: imul rsi, rdi
    rsi = t143;

    // 0x1811fe45e: mov r8, r9
    r8 = v4817;

    // 0x1811fe461: xor r8, rdi
    r8 = t144;

    // 0x1811fe464: imul r8, rdi
    r8 = t145;

    // 0x1811fe468: mov rcx, r8
    rcx = v4879;

    // 0x1811fe46b: shr rcx, 0x3c
    rcx = t146;

    // 0x1811fe46f: mov r10, r8
    r10 = v4879;

    // 0x1811fe472: shr r10, 0x20
    r10 = t147;

    // 0x1811fe476: shr r10, cl
    r10 = t148;

    // 0x1811fe479: xor r10, r8
    r10 = t149;

    // 0x1811fe47c: imul r10, rdi
    r10 = t150;

    // 0x1811fe480: xor r10, rsi
    r10 = t151;

    // 0x1811fe48d: xor rdi, r10
    rdi = t152;

    // 0x1811fe49a: mov r11, r9
    r11 = v4817;

    // 0x1811fe49d: xor r11, r10
    r11 = t153;

    // 0x1811fe4a0: imul r11, r10
    r11 = t154;

    // 0x1811fe4a4: mov rcx, r11
    rcx = v4946;

    // 0x1811fe4a7: shr rcx, 0x3c
    rcx = t155;

    // 0x1811fe4ab: mov r8, r11
    r8 = v4946;

    // 0x1811fe4ae: shr r8, 0x20
    r8 = t156;

    // 0x1811fe4b2: shr r8, cl
    r8 = t157;

    // 0x1811fe4b5: xor r8, r11
    r8 = t158;

    // 0x1811fe4b8: imul r8, r10
    r8 = t159;

    // 0x1811fe4bc: xor r8, rsi
    r8 = t160;

    // 0x1811fe4c9: mov r11, r9
    r11 = v4817;

    // 0x1811fe4cc: mov r15, r9
    r15 = v4817;

    // 0x1811fe4cf: xor r11, r10
    r11 = t161;

    // 0x1811fe4d2: imul r11, r10
    r11 = t162;

    // 0x1811fe4d6: mov rcx, r11
    rcx = v5006;

    // 0x1811fe4d9: shr rcx, 0x3c
    rcx = t163;

    // 0x1811fe4dd: mov rbx, r11
    rbx = v5006;

    // 0x1811fe4e0: shr rbx, 0x20
    rbx = t164;

    // 0x1811fe4e4: shr rbx, cl
    rbx = t165;

    // 0x1811fe4f1: xor rcx, r8
    rcx = t166;

    // 0x1811fe4f4: or rcx, rdi
    rcx = t167;

    // 0x1811fe4f7: xor rbx, r11
    rbx = t168;

    // 0x1811fe4fa: imul rbx, r10
    rbx = t169;

    // 0x1811fe4fe: xor rbx, rsi
    rbx = t170;

    // 0x1811fe50b: xor rdi, rbx
    rdi = t171;

    // 0x1811fe522: sub r8, rax
    r8 = t172;

    // 0x1811fe525: imul r8, r9
    r8 = v5100;

    // 0x1811fe52c: or rdi, rcx
    rdi = t173;

    // 0x1811fe52f: sete r9b
    r9 = t174;

    // 0x1811fe53d: mov r10, r15
    r10 = v4997;

    // 0x1811fe540: xor r10, rdi
    r10 = t175;

    // 0x1811fe543: imul r10, rdi
    r10 = t176;

    // 0x1811fe547: mov rcx, r10
    rcx = v5139;

    // 0x1811fe54a: shr rcx, 0x3c
    rcx = t177;

    // 0x1811fe54e: mov r11, r10
    r11 = v5139;

    // 0x1811fe551: shr r11, 0x20
    r11 = t178;

    // 0x1811fe555: shr r11, cl
    r11 = t179;

    // 0x1811fe558: and r9d, edx
    r9 = t180;

    // 0x1811fe55f: xor r11, r10
    r11 = t181;

    // 0x1811fe562: imul r11, rdi
    r11 = t182;

    // 0x1811fe566: xor r11, rsi
    r11 = t183;

    // 0x1811fe570: add r8, rax
    r8 = t184;

    // 0x1811fe573: mov rax, r11
    rax = v5198;

    // 0x1811fe576: sub rax, r8
    rax = t185;

    // 0x1811fe583: add rdi, rax
    rdi = t186;

    // 0x1811fe586: imul rdi, r9
    rdi = t187;

    // 0x1811fe58a: add rdi, r8
    rdi = t188;

    // 0x1811fe597: mov rsi, r13
    rsi = v4316;

    // 0x1811fe59a: xor rsi, rax
    rsi = v5256;

    // 0x1811fe5a1: mov rcx, rsi
    rcx = v5267;

    // 0x1811fe5a8: mov rdx, rsi
    rdx = v5267;

    // 0x1811fe5bf: mov r10, r13
    r10 = v4316;

    // 0x1811fe5c2: xor r10, r8
    r10 = v5303;

    // 0x1811fe5c9: mov rcx, r10
    rcx = v5314;

    // 0x1811fe5d0: mov rsi, r10
    rsi = v5314;

    // 0x1811fe5f2: mov r8, r13
    r8 = v4316;

    // 0x1811fe5f5: xor r8, rax
    r8 = v5365;

    // 0x1811fe5fc: mov rcx, r8
    rcx = v5376;

    // 0x1811fe603: mov r10, r8
    r10 = v5376;

    // 0x1811fe61a: mov rsi, rcx
    rsi = v5407;

    // 0x1811fe645: mov r11, r14
    r11 = v4803;

    // 0x1811fe648: mov r9, qword ptr [rbp - 0x10]
    r9 = v2885;

    // 0x1811fe659: sub rax, rdi
    rax = t189;

    // 0x1811fe663: imul rax, rcx
    rax = v5480;

    // 0x1811fe667: mov rcx, rsi
    rcx = v5414;

    // 0x1811fe66d: sete bl
    rbx = t190;

    // 0x1811fe67a: mov r8, r13
    r8 = v4316;

    // 0x1811fe681: xor r8, rsi
    r8 = v5516;

    // 0x1811fe688: mov rcx, r8
    rcx = v5538;

    // 0x1811fe68f: mov r10, r8
    r10 = v5538;

    // 0x1811fe699: and bl, r9b
    rbx = t190;

    // 0x1811fe6c8: mov r12, rsi
    r12 = v5618;

    // 0x1811fe6d9: mov r8, r13
    r8 = v4316;

    // 0x1811fe6dc: xor r8, rsi
    r8 = v5638;

    // 0x1811fe6e3: mov rcx, r8
    rcx = v5649;

    // 0x1811fe6ea: mov r9, r8
    r9 = v5649;

    // 0x1811fe705: lea rsi, [rdi + rax]
    rsi = t191;

    // 0x1811fe709: mov rcx, r9
    rcx = v5689;

    // 0x1811fe70c: sub rcx, rsi
    rcx = t192;

    // 0x1811fe719: add rdx, rcx
    rdx = t193;

    // 0x1811fe726: mov r9, qword ptr [rbp - 0x20]
    r9 = v3498;

    // 0x1811fe72a: mov rbx, r9
    rbx = v5731;

    // 0x1811fe72d: xor rbx, r8
    rbx = v5729;

    // 0x1811fe734: mov rcx, rbx
    rcx = v5742;

    // 0x1811fe73b: mov r10, rbx
    r10 = v5742;

    // 0x1811fe752: mov r15, r9
    r15 = v5731;

    // 0x1811fe755: xor r15, r14
    r15 = v5778;

    // 0x1811fe75c: mov rcx, r15
    rcx = v5789;

    // 0x1811fe763: mov rbx, r15
    rbx = v5789;

    // 0x1811fe785: mov r14, r9
    r14 = v5731;

    // 0x1811fe788: xor r14, r8
    r14 = v5840;

    // 0x1811fe78f: mov rcx, r14
    rcx = v5851;

    // 0x1811fe796: mov r15, r14
    r15 = v5851;

    // 0x1811fe7d1: xor r9, rbx
    r9 = v5923;

    // 0x1811fe7d8: mov rcx, r9
    rcx = v5932;

    // 0x1811fe7df: mov r14, r9
    r14 = v5932;

    // 0x1811fe804: mov r9, qword ptr [rbp - 8]
    r9 = v2866;

    // 0x1811fe80e: mov r12, r11
    r12 = v5467;

    // 0x1811fe817: mov r8, qword ptr [rbp - 0x28]
    r8 = v4185;

    // 0x1811fe81b: or r8b, bl
    r8 = t194;

    // 0x1811fe81e: movzx r8d, r8b
    r8 = t195;

    // 0x1811fe825: mov r9, r8
    r9 = v6026;

    // 0x1811fe82c: neg rsi
    rsi = t196;

    // 0x1811fe82f: sub rsi, rdx
    rsi = v6046;

    // 0x1811fe83c: add r8, rsi
    r8 = t197;

    // 0x1811fe83f: add rdi, qword ptr [rbp - 0x90]
    rdi = t198;

    // 0x1811fe846: add rdi, rax
    rdi = t199;

    // 0x1811fe849: add rdi, rdx
    rdi = v6080;

    // 0x1811fe856: add rax, rdi
    rax = t200;

    // 0x1811fe85d: mov rcx, r9
    rcx = v6033;

    // 0x1811fe860: or rcx, r13
    rcx = v6106;

    // 0x1811fe86e: mov r11, rcx
    r11 = v6110;

    // 0x1811fe875: add rax, r8
    rax = v6098;

    // 0x1811fe87c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2818;

    // 0x1811fe883: mov edi, r14d
    rdi = t201;

    // 0x1811fe88b: and edi, ecx
    rdi = t202;

    // 0x1811fe893: mov eax, r14d
    rax = t203;

    // 0x1811fe896: and eax, r10d
    rax = t204;

    // 0x1811fe899: add eax, eax
    rax = t205;

    // 0x1811fe89b: add r10d, r14d
    r10 = t206;

    // 0x1811fe89e: and r10d, ecx
    r10 = t207;

    // 0x1811fe8a1: neg eax
    rax = t208;

    // 0x1811fe8a3: lea r9d, [r14 + rax]
    r9 = t209;

    // 0x1811fe8a7: add r9d, 0x2da3f3f9
    r9 = t210;

    // 0x1811fe8ae: and r9d, ecx
    r9 = t211;

    // 0x1811fe8b1: mov rdx, r14
    rdx = v6164;

    // 0x1811fe8b4: shr rdx, 0x1f
    rdx = t212;

    // 0x1811fe8b8: mov esi, edx
    rsi = t213;

    // 0x1811fe8ba: and esi, ecx
    rsi = t214;

    // 0x1811fe8bc: mov r8, r14
    r8 = v6164;

    // 0x1811fe8bf: shr r8, 0x1e
    r8 = t215;

    // 0x1811fe8c3: and r8d, 0x79404674
    r8 = t216;

    // 0x1811fe8cf: seta al
    rax = t217;

    // 0x1811fe8d5: adc edx, 0x7ca0233a
    rdx = t218;

    // 0x1811fe8db: mov edi, edx
    rdi = t218;

    // 0x1811fe8dd: sub edi, r8d
    rdi = t219;

    // 0x1811fe8e0: sub edi, eax
    rdi = t220;

    // 0x1811fe8e2: mov r10d, edi
    r10 = t220;

    // 0x1811fe8e5: shl rdi, 0x1f
    rdi = t221;

    // 0x1811fe8e9: or r9, rdi
    r9 = t222;

    // 0x1811fe8ec: and r10d, ecx
    r10 = t223;

    // 0x1811fe8ef: and edx, ecx
    rdx = t224;

    // 0x1811fe8f1: mov rdi, r14
    rdi = v6164;

    // 0x1811fe8f4: shr rdi, 0x3e
    rdi = t225;

    // 0x1811fe8f8: mov r15, r14
    r15 = v6164;

    // 0x1811fe8fb: shr r15, 0x3d
    r15 = t226;

    // 0x1811fe902: seta r10b
    r10 = t227;

    // 0x1811fe906: or r8d, eax
    r8 = t228;

    // 0x1811fe909: neg r8d
    r8 = t229;

    // 0x1811fe913: sete r8b
    r8 = t230;

    // 0x1811fe917: and al, r8b
    rax = t231;

    // 0x1811fe91a: or al, r10b
    rax = t232;

    // 0x1811fe91d: add al, r15b
    rax = t233;

    // 0x1811fe922: adc dil, 0
    rdi = t234;

    // 0x1811fe926: not al
    rax = t235;

    // 0x1811fe928: add al, dil
    rax = t236;

    // 0x1811fe935: and r9, rcx
    r9 = t237;

    // 0x1811fe938: movzx eax, al
    rax = t238;

    // 0x1811fe93b: shl rax, 0x3e
    rax = t239;

    // 0x1811fe93f: or r9, rax
    r9 = t240;

    // 0x1811fe942: mov rax, r14
    rax = v6164;

    // 0x1811fe945: sub rax, r9
    rax = t241;

    // 0x1811fe95d: or r15, qword ptr [rbp - 0x88]
    r15 = v2927;

    // 0x1811fe964: or r15, r11
    r15 = v6132;

    // 0x1811fe967: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5618;

    // 0x1811fe96b: or r15, rbx
    r15 = v6552;

    // 0x1811fe972: add r15, r9
    r15 = v6492;

    // 0x1811fe97d: mov rdx, rax
    rdx = v6573;

    // 0x1811fe980: or rdx, rsi
    rdx = v6575;

    // 0x1811fe986: add rdx, rax
    rdx = v6586;

    // 0x1811fe990: lea rdi, [rax + rsi]
    rdi = v6575;

    // 0x1811fe9b6: mov r11, qword ptr [rbp - 0x58]
    r11 = v2900;

    // 0x1811fe9ba: sub rdx, r11
    rdx = t242;

    // 0x1811fe9bd: add rdx, r8
    rdx = v6663;

    // 0x1811fe9c4: mov eax, dword ptr [rbp - 0x78]
    rax = t243;

    // 0x1811fe9c7: mov rdi, rax
    rdi = v6684;

    // 0x1811fe9ca: or rdi, rsi
    rdi = t244;

    // 0x1811fe9cd: add rsi, rax
    rsi = t245;

    // 0x1811fe9d0: neg rdi
    rdi = t246;

    // 0x1811fe9d9: seta r8b
    r8 = t247;

    // 0x1811fe9dd: lea r10, [rax + rdi]
    r10 = t248;

    // 0x1811fe9e1: add r10, 0x1ff
    r10 = t249;

    // 0x1811fe9eb: sbb r8d, 0
    r8 = t250;

    // 0x1811fe9ef: shl r8, 0x25
    r8 = t251;

    // 0x1811fe9f3: and r10, rcx
    r10 = t252;

    // 0x1811fe9f6: sub r10, r11
    r10 = t253;

    // 0x1811fe9f9: add r10, r8
    r10 = t254;

    // 0x1811fe9fc: sub r10, rdx
    r10 = v6777;

    // 0x1811fea04: add r10, rdx
    r10 = v6679;

    // 0x1811fea07: add r10, r11
    r10 = v6661;

    // 0x1811fea0a: mov r11, qword ptr [rbp - 0x80]
    r11 = v3076;

    // 0x1811fea0e: mov rsi, r11
    rsi = v6813;

    // 0x1811fea11: and rsi, r14
    rsi = t255;

    // 0x1811fea14: add rsi, rsi
    rsi = t256;

    // 0x1811fea17: lea rdx, [r11 + r14]
    rdx = t257;

    // 0x1811fea1b: mov rdi, rdx
    rdi = v6832;

    // 0x1811fea1e: sub rdx, rsi
    rdx = t258;

    // 0x1811fea21: mov rsi, r11
    rsi = v6813;

    // 0x1811fea24: mov r12, r11
    r12 = v6813;

    // 0x1811fea27: shr r12, 0x24
    r12 = t259;

    // 0x1811fea2b: mov rcx, r14
    rcx = v6164;

    // 0x1811fea2e: shr r14, 0x24
    r14 = t260;

    // 0x1811fea32: and r12d, r14d
    r12 = t261;

    // 0x1811fea35: mov r8, rbx
    r8 = v6552;

    // 0x1811fea38: mov r13, qword ptr [rbp - 0x50]
    r13 = v5488;

    // 0x1811fea3c: or r8, r13
    r8 = v6874;

    // 0x1811fea3f: mov r14, qword ptr [rbp - 0x108]
    r14 = v2994;

    // 0x1811fea46: sub r9, r14
    r9 = t262;

    // 0x1811fea49: imul r9, r8
    r9 = v6885;

    // 0x1811fea4d: mov rax, r11
    rax = v6813;

    // 0x1811fea5a: and rax, r11
    rax = t263;

    // 0x1811fea5d: and rdi, r11
    rdi = t264;

    // 0x1811fea60: shr rcx, 0x25
    rcx = t265;

    // 0x1811fea64: shr rsi, 0x25
    rsi = t266;

    // 0x1811fea6b: adc esi, ecx
    rsi = t267;

    // 0x1811fea6d: and rdx, r11
    rdx = t268;

    // 0x1811fea73: sbb esi, r12d
    rsi = t269;

    // 0x1811fea7a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4254;

    // 0x1811fea81: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4416;

    // 0x1811fea8c: shl rsi, 0x25
    rsi = t270;

    // 0x1811fea90: or rsi, rdx
    rsi = t271;

    // 0x1811fea93: mov rbx, rsi
    rbx = v6994;

    // 0x1811fea96: sub rbx, r14
    rbx = t272;

    // 0x1811fea99: sub rbx, r9
    rbx = t273;

    // 0x1811feaa1: add rbx, r9
    rbx = v6893;

    // 0x1811feaa4: add rbx, r14
    rbx = t274;

    // 0x1811feab1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2923;

    // 0x1811feab8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2981;

    // 0x1811feabc: mov r9, qword ptr [rbp - 0x60]
    r9 = v3007;

    // 0x1811feac0: sub rdi, r9
    rdi = t275;

    // 0x1811feac3: add rdi, rax
    rdi = t276;

    // 0x1811fead0: add rcx, rdi
    rcx = t277;

    // 0x1811fead3: imul rcx, r8
    rcx = v7072;

    // 0x1811fead7: add rcx, r9
    rcx = t278;

    // 0x1811feada: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3704;

    // 0x1811feae1: mov eax, edi
    rax = t279;

    // 0x1811feae3: and eax, 0x27
    rax = t280;

    // 0x1811feae6: neg rax
    rax = t281;

    // 0x1811feae9: add rax, rdi
    rax = t282;

    // 0x1811feaec: add rax, 0x27
    rax = t283;

    // 0x1811feaf0: add rdi, 0x27
    rdi = t284;

    // 0x1811feaf4: and rdi, r11
    rdi = t285;

    // 0x1811feafb: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3787;

    // 0x1811feb02: adc r8d, dword ptr [rbp - 0xf0]
    r8 = t286;

    // 0x1811feb09: and rax, r11
    rax = t287;

    // 0x1811feb0f: sbb r8d, 0
    r8 = t288;

    // 0x1811feb13: shl r8, 0x25
    r8 = t289;

    // 0x1811feb17: sub rax, rcx
    rax = t290;

    // 0x1811feb1a: add rax, r8
    rax = t291;

    // 0x1811feb1d: mov r8, qword ptr [rbp - 0x100]
    r8 = v3807;

    // 0x1811feb24: shl r8, 0x25
    r8 = t292;

    // 0x1811feb28: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3723;

    // 0x1811feb2c: sub rdi, rcx
    rdi = t293;

    // 0x1811feb2f: add rdi, r8
    rdi = t294;

    // 0x1811feb32: mov r11, qword ptr [rbp - 0x98]
    r11 = v6106;

    // 0x1811feb3d: add rcx, rax
    rcx = v7084;

    // 0x1811feb40: sub rdi, rax
    rdi = v7229;

    // 0x1811feb43: mov r12, qword ptr [rbp - 8]
    r12 = v6026;

    // 0x1811feb4b: add rdi, rcx
    rdi = v7243;

    // 0x1811feb52: mov r9, qword ptr [rbp - 0x78]
    r9 = v3455;

    // 0x1811feb56: mov rcx, r9
    rcx = v7284;

    // 0x1811feb59: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3115;

    // 0x1811feb60: sub rcx, rdi
    rcx = t295;

    // 0x1811feb63: mov rax, qword ptr [rbp - 0x18]
    rax = v5080;

    // 0x1811feb67: or rax, qword ptr [rbp - 0x68]
    rax = t296;

    // 0x1811feb6f: or rax, r13
    rax = t297;

    // 0x1811feb72: or rax, qword ptr [rbp - 0x10]
    rax = v7318;

    // 0x1811feb76: imul rax, rcx
    rax = t298;

    // 0x1811feb82: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4316;

    // 0x1811feb89: add rax, rdi
    rax = t299;

    // 0x1811feb8c: mov r8, rdx
    r8 = v7355;

    // 0x1811feb8f: sub r8, rax
    r8 = t300;

    // 0x1811feb96: shr r9, cl
    r9 = t301;

    // 0x1811feb99: mov rcx, r9
    rcx = v7384;

    // 0x1811feb9c: sub rcx, rax
    rcx = t302;

    // 0x1811feb9f: sub rcx, r8
    rcx = v7393;

    // 0x1811feba2: add r8, rax
    r8 = v7362;

    // 0x1811feba9: add r8, rcx
    r8 = v7409;

    // 0x1811febac: mov rax, qword ptr [rbp - 0x120]
    rax = v3024;

    // 0x1811febb3: mov rcx, rdx
    rcx = v7355;

    // 0x1811febb6: sub rcx, rax
    rcx = t303;

    // 0x1811febbd: mov rdx, rcx
    rdx = v7441;

    // 0x1811febc0: mov rcx, r9
    rcx = v7384;

    // 0x1811febc3: sub rcx, rax
    rcx = t304;

    // 0x1811febc6: add rax, rdx
    rax = v7429;

    // 0x1811febc9: sub rcx, rdx
    rcx = v7449;

    // 0x1811febd0: add rcx, rax
    rcx = v7457;

    // 0x1811febd3: mov rax, rcx
    rax = v7477;

    // 0x1811febe0: mov r13, qword ptr [rbp - 0x128]
    r13 = v3050;

    // 0x1811febe7: sub r13, r11
    r13 = v7491;

    // 0x1811febef: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3037;

    // 0x1811febf6: sbb rdi, r9
    rdi = v7503;

    // 0x1811febf9: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5594;

    // 0x1811fec07: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2927;

    // 0x1811fec0e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6518;

    // 0x1811fec1e: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x1811fec25: mov r14, qword ptr [rbp - 0x28]
    r14 = v6145;

    // 0x1811fec3c: mov r10, qword ptr [rbp - 0x38]
    r10 = v7265;

    // 0x1811fec58: setne al
    rax = t305;

    // 0x1811fec5b: or al, dl
    rax = t305;

    // 0x1811fec5d: and al, cl
    rax = t306;

    // 0x1811fec62: mov r10, qword ptr [rbp - 0x20]
    r10 = v6110;

    // 0x1811fec66: or rcx, r10
    rcx = v7641;

    // 0x1811fec6d: mov rax, rcx
    rax = v7643;

    // 0x1811fec73: or rdx, rdi
    rdx = v7650;

    // 0x1811fec76: add rax, r11
    rax = v7489;

    // 0x1811fec96: mov r8, qword ptr [rbp - 0x30]
    r8 = v2923;

    // 0x1811fec9d: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3063;

    // 0x1811fecc5: add rdi, rdx
    rdi = v7739;

    // 0x1811fecd0: mov rax, qword ptr [rbp - 0x80]
    rax = v3076;

    // 0x1811fecd4: sub rsi, rax
    rsi = t307;

    // 0x1811fecdb: add rsi, rax
    rsi = v7770;

    // 0x1811fecf0: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3102;

    // 0x1811fecf7: sub rdi, rax
    rdi = v7807;

    // 0x1811fecff: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3089;

    // 0x1811fed06: sbb rsi, rdx
    rsi = v7819;

    // 0x1811fed11: add rdi, rax
    rdi = v7805;

    // 0x1811fed34: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2805;

    // 0x1811fed3b: mov rcx, rsi
    rcx = v7884;

    // 0x1811fed62: mov r8, qword ptr [rbp - 0x10]
    r8 = v5618;

    // 0x1811fed6a: add rcx, rdx
    rcx = v7916;

    // 0x1811fed7f: add rax, qword ptr [rbp - 0xc8]
    rax = t308;

    // 0x1811fed86: imul rax, qword ptr [rbp - 0x68]
    rax = t309;

    // 0x1811fed8b: mov rdx, rsi
    rdx = v7884;

    // 0x1811fed8e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2981;

    // 0x1811feda2: add rcx, rax
    rcx = t310;

    // 0x1811fedb7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7300;

    // 0x1811fedbb: imul rax, rcx
    rax = t311;

    // 0x1811fedd0: imul rsi, rcx
    rsi = t312;

    // 0x1811fedde: add rcx, rsi
    rcx = t313;

    // 0x1811fede1: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8028;

    // 0x1811fede6: sub rsi, rcx
    rsi = t314;

    // 0x1811fedf3: add rdx, rsi
    rdx = t315;

    // 0x1811fedfa: sub rsi, rdx
    rsi = v8040;

    // 0x1811fedfd: mov r8, rsi
    r8 = v8062;

    // 0x1811fee0a: add rsi, r8
    rsi = t316;

    // 0x1811fee11: add rax, rdi
    rax = t317;

    // 0x1811fee14: add rax, rcx
    rax = t318;

    // 0x1811fee17: add rax, rdx
    rax = v8094;

    // 0x1811fee1a: add rax, rsi
    rax = v8102;

    // 0x1811fee1d: add rax, r14
    rax = t319;

    // 0x1811fee2a: add rcx, rax
    rcx = t320;

    // 0x1811fee34: pop rbp
    rbp = v2057;

    // 0x1803c6137: mov rsp, r12
    rsp = v7540;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6565;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6805;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7031;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7588;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7421;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7485;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v7751;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7784;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v8176;

    // 0x180198970: mov r8, rcx
    r8 = v8176;

    // 0x180198973: imul r8, rax
    r8 = t321;

    // 0x180198977: mov r14, r8
    r14 = v8314;

    // 0x18019897a: shr r14, 0x20
    r14 = t322;

    // 0x18019897e: mov rcx, r8
    rcx = v8314;

    // 0x180198981: shr rcx, 0x3c
    rcx = t323;

    // 0x180198985: shr r14, cl
    r14 = t324;

    // 0x180198988: mov rsi, rdx
    rsi = v8178;

    // 0x18019898b: xor r14, r8
    r14 = t325;

    // 0x18019898e: imul r14, rax
    r14 = t326;

    // 0x180198992: xor r14, rdi
    r14 = t327;

    // 0x18019899f: imul rax, r14
    rax = t328;

    // 0x1801989aa: neg rax
    rax = t329;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t330;

    // 0x1801989c6: neg rax
    rax = t331;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t332;

    // 0x1801989e2: neg rax
    rax = t333;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t334;

    // 0x180198a01: xor r8, rdi
    r8 = t335;

    // 0x180198a04: xor r8, rax
    r8 = t336;

    // 0x180198a11: imul rax, r14
    rax = t337;

    // 0x180198a1c: sub r9, rax
    r9 = t338;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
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
    *(uint8_t*)0x7fff001fee7f = t346;
    *(uint8_t*)0x7fff001fee7e = t347;
    *(uint8_t*)0x7fff001fee7d = t348;
    *(uint8_t*)0x7fff001fee7c = t349;
    *(uint8_t*)0x7fff001fee7b = t350;
    *(uint8_t*)0x7fff001fee7a = t351;
    *(uint8_t*)0x7fff001fee79 = t352;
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
    *(uint8_t*)0x7fff001fee27 = t353;
    *(uint8_t*)0x7fff001fee26 = t354;
    *(uint8_t*)0x7fff001fee25 = t355;
    *(uint8_t*)0x7fff001fee24 = t356;
    *(uint8_t*)0x7fff001fee23 = t357;
    *(uint8_t*)0x7fff001fee22 = t358;
    *(uint8_t*)0x7fff001fee21 = t359;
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
    *(uint8_t*)0x7fff001feebf = t360;
    *(uint8_t*)0x7fff001feebe = t361;
    *(uint8_t*)0x7fff001feebd = t362;
    *(uint8_t*)0x7fff001feebc = t363;
    *(uint8_t*)0x7fff001feebb = t364;
    *(uint8_t*)0x7fff001feeba = t365;
    *(uint8_t*)0x7fff001feeb9 = t366;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t367;
    *(uint8_t*)0x7fff001feec6 = t368;
    *(uint8_t*)0x7fff001feec5 = t369;
    *(uint8_t*)0x7fff001feec4 = t370;
    *(uint8_t*)0x7fff001feec3 = t371;
    *(uint8_t*)0x7fff001feec2 = t372;
    *(uint8_t*)0x7fff001feec1 = t373;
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
    *(uint8_t*)0x7fff001feee7 = t374;
    *(uint8_t*)0x7fff001feee6 = t375;
    *(uint8_t*)0x7fff001feee5 = t376;
    *(uint8_t*)0x7fff001feee4 = t377;
    *(uint8_t*)0x7fff001feee3 = t378;
    *(uint8_t*)0x7fff001feee2 = t379;
    *(uint8_t*)0x7fff001feee1 = t380;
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
    *(uint8_t*)0x7fff001feeff = t381;
    *(uint8_t*)0x7fff001feefe = t382;
    *(uint8_t*)0x7fff001feefd = t383;
    *(uint8_t*)0x7fff001feefc = t384;
    *(uint8_t*)0x7fff001feefb = t385;
    *(uint8_t*)0x7fff001feefa = t386;
    *(uint8_t*)0x7fff001feef9 = t387;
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
    *(uint8_t*)0x7fff001fef0f = t388;
    *(uint8_t*)0x7fff001fef0e = t389;
    *(uint8_t*)0x7fff001fef0d = t390;
    *(uint8_t*)0x7fff001fef0c = t391;
    *(uint8_t*)0x7fff001fef0b = t392;
    *(uint8_t*)0x7fff001fef0a = t393;
    *(uint8_t*)0x7fff001fef09 = t394;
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
    *(uint8_t*)0x7fff001fef37 = t395;
    *(uint8_t*)0x7fff001fef36 = t396;
    *(uint8_t*)0x7fff001fef35 = t397;
    *(uint8_t*)0x7fff001fef34 = t398;
    *(uint8_t*)0x7fff001fef33 = t399;
    *(uint8_t*)0x7fff001fef32 = t400;
    *(uint8_t*)0x7fff001fef31 = t401;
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
    *(uint8_t*)0x7fff001fef67 = t402;
    *(uint8_t*)0x7fff001fef66 = t403;
    *(uint8_t*)0x7fff001fef65 = t404;
    *(uint8_t*)0x7fff001fef64 = t405;
    *(uint8_t*)0x7fff001fef63 = t406;
    *(uint8_t*)0x7fff001fef62 = t407;
    *(uint8_t*)0x7fff001fef61 = t408;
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
    *(uint8_t*)0x7fff001fef7f = t409;
    *(uint8_t*)0x7fff001fef7e = t410;
    *(uint8_t*)0x7fff001fef7d = t411;
    *(uint8_t*)0x7fff001fef7c = t412;
    *(uint8_t*)0x7fff001fef7b = t413;
    *(uint8_t*)0x7fff001fef7a = t414;
    *(uint8_t*)0x7fff001fef79 = t415;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t416;
    *(uint8_t*)0x7fff001fefbe = t417;
    *(uint8_t*)0x7fff001fefbd = t418;
    *(uint8_t*)0x7fff001fefbc = t419;
    *(uint8_t*)0x7fff001fefbb = t420;
    *(uint8_t*)0x7fff001fefba = t421;
    *(uint8_t*)0x7fff001fefb9 = t422;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180406943: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816c8bf5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816c8c03: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1816c8c18: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1811fdddb: push rbp
    *(uint8_t*)0x7fff001fee37 = t416;
    *(uint8_t*)0x7fff001fee36 = t417;
    *(uint8_t*)0x7fff001fee35 = t418;
    *(uint8_t*)0x7fff001fee34 = t419;
    *(uint8_t*)0x7fff001fee33 = t420;
    *(uint8_t*)0x7fff001fee32 = t421;
    *(uint8_t*)0x7fff001fee31 = t422;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811fddea: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x32;
    *(uint8_t*)0x7fff001feda6 = 0xa3;
    *(uint8_t*)0x7fff001feda5 = 0x2c;
    *(uint8_t*)0x7fff001feda4 = 0x15;
    *(uint8_t*)0x7fff001feda3 = 0xaa;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0x26;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1811fddf6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t423;
    *(uint8_t*)0x7fff001fed56 = t424;
    *(uint8_t*)0x7fff001fed55 = t425;
    *(uint8_t*)0x7fff001fed54 = t426;
    *(uint8_t*)0x7fff001fed53 = t427;
    *(uint8_t*)0x7fff001fed52 = t428;
    *(uint8_t*)0x7fff001fed51 = t429;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x1811fde29: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf580c8c02f309b50;

    // 0x1811fde3d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2b0b90ecee60548;

    // 0x1811fde47: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x1811fde50: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t430;
    *(uint8_t*)0x7fff001fedde = t431;
    *(uint8_t*)0x7fff001feddd = t432;
    *(uint8_t*)0x7fff001feddc = t433;
    *(uint8_t*)0x7fff001feddb = t434;
    *(uint8_t*)0x7fff001fedda = t435;
    *(uint8_t*)0x7fff001fedd9 = t436;
    *(uint64_t*)0x7fff001fedd8 = v2900;

    // 0x1811fde5e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2b0b90ecee60547;

    // 0x1811fde6c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2927;

    // 0x1811fde7c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2866;

    // 0x1811fde86: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x1811fde93: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v2981;

    // 0x1811fde9c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t437;
    *(uint8_t*)0x7fff001fed2e = t438;
    *(uint8_t*)0x7fff001fed2d = t439;
    *(uint8_t*)0x7fff001fed2c = t440;
    *(uint8_t*)0x7fff001fed2b = t441;
    *(uint8_t*)0x7fff001fed2a = t442;
    *(uint8_t*)0x7fff001fed29 = t443;
    *(uint64_t*)0x7fff001fed28 = v2994;

    // 0x1811fdeab: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t444;
    *(uint8_t*)0x7fff001fedd6 = t445;
    *(uint8_t*)0x7fff001fedd5 = t446;
    *(uint8_t*)0x7fff001fedd4 = t447;
    *(uint8_t*)0x7fff001fedd3 = t448;
    *(uint8_t*)0x7fff001fedd2 = t449;
    *(uint8_t*)0x7fff001fedd1 = t450;
    *(uint64_t*)0x7fff001fedd0 = v3007;

    // 0x1811fdec7: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t451;
    *(uint8_t*)0x7fff001fed16 = t452;
    *(uint8_t*)0x7fff001fed15 = t453;
    *(uint8_t*)0x7fff001fed14 = t454;
    *(uint8_t*)0x7fff001fed13 = t455;
    *(uint8_t*)0x7fff001fed12 = t456;
    *(uint8_t*)0x7fff001fed11 = t457;
    *(uint64_t*)0x7fff001fed10 = v3024;

    // 0x1811fded6: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3037;

    // 0x1811fdee5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3050;

    // 0x1811fdef4: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3063;

    // 0x1811fdf03: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t458;
    *(uint8_t*)0x7fff001fedb6 = t459;
    *(uint8_t*)0x7fff001fedb5 = t460;
    *(uint8_t*)0x7fff001fedb4 = t461;
    *(uint8_t*)0x7fff001fedb3 = t462;
    *(uint8_t*)0x7fff001fedb2 = t463;
    *(uint8_t*)0x7fff001fedb1 = t464;
    *(uint64_t*)0x7fff001fedb0 = v3076;

    // 0x1811fdf0f: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3089;

    // 0x1811fdf1e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3102;

    // 0x1811fdf2d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xf3;
    *(uint8_t*)0x7fff001fed1e = 0xcc;
    *(uint8_t*)0x7fff001fed1d = 0x27;
    *(uint8_t*)0x7fff001fed1c = 0x4b;
    *(uint8_t*)0x7fff001fed1b = 0xab;
    *(uint8_t*)0x7fff001fed1a = 0x4d;
    *(uint8_t*)0x7fff001fed19 = 0x84;
    *(uint64_t*)0x7fff001fed18 = v3115;

    // 0x1811fdfa9: movdqu xmmword ptr [rsi + rax], xmm0
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x1811fdfdf: movdqu xmmword ptr [rcx + rax], xmm1
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x1811fdff7: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xb6;
    *(uint8_t*)0x7fff001fee06 = 0xd8;
    *(uint8_t*)0x7fff001fee05 = 0x5f;
    *(uint8_t*)0x7fff001fee04 = 0x4d;
    *(uint8_t*)0x7fff001fee03 = 0x1e;
    *(uint8_t*)0x7fff001fee02 = 0x57;
    *(uint8_t*)0x7fff001fee01 = 0xf6;
    *(uint64_t*)0x7fff001fee00 = v2923;

    // 0x1811fe02c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3394;

    // 0x1811fe061: cmp rsi, rax
    *(bytes<0>*)<sym> = t465;

    // 0x1811fe064: mov r8d, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x1811fe067: adc r8d, -1
    *(bytes<0>*)<sym> = t467;

    // 0x1811fe076: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1811fe0a0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3498;

    // 0x1811fe0aa: cmp r13, rsi
    *(bytes<0>*)<sym> = v3572;

    // 0x1811fe0ad: mov edx, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x1811fe0af: adc edx, 0
    *(bytes<0>*)<sym> = t468;

    // 0x1811fe0b2: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1811fe0b6: adc edx, -1
    *(bytes<0>*)<sym> = t469;

    // 0x1811fe0c5: cmp r9, r13
    *(bytes<0>*)<sym> = t470;

    // 0x1811fe0cb: adc r11d, 0
    *(bytes<0>*)<sym> = t471;

    // 0x1811fe0cf: shr r11d, 0x1a
    *(bytes<0>*)<sym> = t472;

    // 0x1811fe0d3: and r11d, 1
    *(bytes<0>*)<sym> = t473;

    // 0x1811fe0d7: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t474;
    *(uint8_t*)0x7fff001fedbe = t475;
    *(uint8_t*)0x7fff001fedbd = t476;
    *(uint8_t*)0x7fff001fedbc = t477;
    *(uint8_t*)0x7fff001fedbb = t478;
    *(uint8_t*)0x7fff001fedba = t479;
    *(uint8_t*)0x7fff001fedb9 = t480;
    *(uint64_t*)0x7fff001fedb8 = v3455;

    // 0x1811fe0ea: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t481;
    *(uint8_t*)0x7fff001fed3e = t482;
    *(uint8_t*)0x7fff001fed3d = t483;
    *(uint8_t*)0x7fff001fed3c = t484;
    *(uint8_t*)0x7fff001fed3b = t485;
    *(uint8_t*)0x7fff001fed3a = t486;
    *(uint8_t*)0x7fff001fed39 = t487;
    *(uint64_t*)0x7fff001fed38 = v3704;

    // 0x1811fe0f4: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t488;
    *(uint8_t*)0x7fff001fedfe = t489;
    *(uint8_t*)0x7fff001fedfd = t490;
    *(uint8_t*)0x7fff001fedfc = t491;
    *(uint8_t*)0x7fff001fedfb = t492;
    *(uint8_t*)0x7fff001fedfa = t493;
    *(uint8_t*)0x7fff001fedf9 = t494;
    *(uint64_t*)0x7fff001fedf8 = v3723;

    // 0x1811fe0fa: cmp rsi, r9
    *(bytes<0>*)<sym> = t495;

    // 0x1811fe100: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3756;

    // 0x1811fe107: cmp rsi, 1
    *(bytes<0>*)<sym> = t496;

    // 0x1811fe10b: adc eax, -1
    *(bytes<0>*)<sym> = t497;

    // 0x1811fe10e: sub eax, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1811fe110: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t499;
    *(uint8_t*)0x7fff001fed4e = t500;
    *(uint8_t*)0x7fff001fed4d = t501;
    *(uint8_t*)0x7fff001fed4c = t502;
    *(uint8_t*)0x7fff001fed4b = t503;
    *(uint8_t*)0x7fff001fed4a = t504;
    *(uint8_t*)0x7fff001fed49 = t505;
    *(uint64_t*)0x7fff001fed48 = v3787;

    // 0x1811fe117: lea ecx, [rax + rbx]
    *(bytes<0>*)<sym> = t506;

    // 0x1811fe11a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t507;
    *(uint8_t*)0x7fff001fed36 = t508;
    *(uint8_t*)0x7fff001fed35 = t509;
    *(uint8_t*)0x7fff001fed34 = t510;
    *(uint8_t*)0x7fff001fed33 = t511;
    *(uint8_t*)0x7fff001fed32 = t512;
    *(uint8_t*)0x7fff001fed31 = t513;
    *(uint64_t*)0x7fff001fed30 = v3807;

    // 0x1811fe123: shr ebx, 0x1a
    *(bytes<0>*)<sym> = t514;

    // 0x1811fe126: and ebx, 1
    *(bytes<0>*)<sym> = t515;

    // 0x1811fe239: movzx eax, bl
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x1811fe23c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t518;
    *(uint8_t*)0x7fff001fee0e = t519;
    *(uint8_t*)0x7fff001fee0d = t520;
    *(uint8_t*)0x7fff001fee0c = t521;
    *(uint8_t*)0x7fff001fee0b = t522;
    *(uint8_t*)0x7fff001fee0a = t523;
    *(uint8_t*)0x7fff001fee09 = t524;
    *(uint64_t*)0x7fff001fee08 = v4185;

    // 0x1811fe276: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4254;

    // 0x1811fe27d: add qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0x33;
    *(uint8_t*)0x7fff001fedc1 = 0x11;
    *(uint64_t*)0x7fff001fedc0 = 0x180331108;

    // 0x1811fe2a0: cmp esi, eax
    *(bytes<0>*)<sym> = 0x40;

    // 0x1811fe2b7: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811fe2d3: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4416;

    // 0x1811fe402: cmp r10, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x1811fe408: and eax, esi
    *(bytes<0>*)<sym> = t526;

    // 0x1811fe41e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x23040db515dafc94;

    // 0x1811fe514: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5080;

    // 0x1811fe558: and r9d, edx
    *(bytes<0>*)<sym> = t527;

    // 0x1811fe55b: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t528;
    *(uint8_t*)0x7fff001fedce = t529;
    *(uint8_t*)0x7fff001fedcd = t530;
    *(uint8_t*)0x7fff001fedcc = t531;
    *(uint8_t*)0x7fff001fedcb = t532;
    *(uint8_t*)0x7fff001fedca = t533;
    *(uint8_t*)0x7fff001fedc9 = t534;
    *(uint64_t*)0x7fff001fedc8 = v5169;

    // 0x1811fe569: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t535;
    *(uint8_t*)0x7fff001fed6e = t536;
    *(uint8_t*)0x7fff001fed6d = t537;
    *(uint8_t*)0x7fff001fed6c = t538;
    *(uint8_t*)0x7fff001fed6b = t539;
    *(uint8_t*)0x7fff001fed6a = t540;
    *(uint8_t*)0x7fff001fed69 = t541;
    *(uint64_t*)0x7fff001fed68 = v5198;

    // 0x1811fe61d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x4e;
    *(uint8_t*)0x7fff001fed86 = 0xbe;
    *(uint8_t*)0x7fff001fed85 = 0x40;
    *(uint8_t*)0x7fff001fed84 = 0xb;
    *(uint8_t*)0x7fff001fed83 = 0x6c;
    *(uint8_t*)0x7fff001fed82 = 0xc2;
    *(uint8_t*)0x7fff001fed81 = 0x7b;
    *(uint64_t*)0x7fff001fed80 = v5407;

    // 0x1811fe63b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x37;
    *(uint8_t*)0x7fff001fed7e = 0x8b;
    *(uint8_t*)0x7fff001fed7d = 0x79;
    *(uint8_t*)0x7fff001fed7c = 0x4a;
    *(uint8_t*)0x7fff001fed7b = 0x36;
    *(uint8_t*)0x7fff001fed7a = 0xf2;
    *(uint8_t*)0x7fff001fed79 = 0xca;
    *(uint64_t*)0x7fff001fed78 = v5447;

    // 0x1811fe65f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5488;

    // 0x1811fe67d: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4316;

    // 0x1811fe6b3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x77;
    *(uint8_t*)0x7fff001fed8e = 0x30;
    *(uint8_t*)0x7fff001fed8d = 0x51;
    *(uint8_t*)0x7fff001fed8c = 0x1d;
    *(uint8_t*)0x7fff001fed8b = 0x4;
    *(uint8_t*)0x7fff001fed8a = 0x42;
    *(uint8_t*)0x7fff001fed89 = 0xa8;
    *(uint64_t*)0x7fff001fed88 = v5594;

    // 0x1811fe6cb: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5618;

    // 0x1811fe6fe: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x4b;
    *(uint8_t*)0x7fff001fed76 = 0x78;
    *(uint8_t*)0x7fff001fed75 = 0xab;
    *(uint8_t*)0x7fff001fed74 = 0xa4;
    *(uint8_t*)0x7fff001fed73 = 0x27;
    *(uint8_t*)0x7fff001fed72 = 0xe2;
    *(uint8_t*)0x7fff001fed71 = 0x72;
    *(uint64_t*)0x7fff001fed70 = v5689;

    // 0x1811fe81e: movzx r8d, r8b
    *(bytes<0>*)<sym> = t517;

    // 0x1811fe828: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6026;

    // 0x1811fe863: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6106;

    // 0x1811fe871: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6110;

    // 0x1811fe878: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t542;
    *(uint8_t*)0x7fff001fee0e = t543;
    *(uint8_t*)0x7fff001fee0d = t544;
    *(uint8_t*)0x7fff001fee0c = t545;
    *(uint8_t*)0x7fff001fee0b = t546;
    *(uint8_t*)0x7fff001fee0a = t547;
    *(uint8_t*)0x7fff001fee09 = t548;
    *(uint64_t*)0x7fff001fee08 = v6145;

    // 0x1811fe883: mov edi, r14d
    *(bytes<0>*)<sym> = t549;

    // 0x1811fe88b: and edi, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x1811fe893: mov eax, r14d
    *(bytes<0>*)<sym> = t549;

    // 0x1811fe896: and eax, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x1811fe899: add eax, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1811fe89b: add r10d, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x1811fe89e: and r10d, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x1811fe8a1: neg eax
    *(bytes<0>*)<sym> = t555;

    // 0x1811fe8a3: lea r9d, [r14 + rax]
    *(bytes<0>*)<sym> = t556;

    // 0x1811fe8a7: add r9d, 0x2da3f3f9
    *(bytes<0>*)<sym> = t557;

    // 0x1811fe8ae: and r9d, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1811fe8b8: mov esi, edx
    *(bytes<0>*)<sym> = t559;

    // 0x1811fe8ba: and esi, ecx
    *(bytes<0>*)<sym> = t560;

    // 0x1811fe8c3: and r8d, 0x79404674
    *(bytes<0>*)<sym> = t561;

    // 0x1811fe8cc: cmp r9d, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x1811fe8d2: cmp r10d, edi
    *(bytes<0>*)<sym> = t563;

    // 0x1811fe8d5: adc edx, 0x7ca0233a
    *(bytes<0>*)<sym> = t564;

    // 0x1811fe8dd: sub edi, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x1811fe8e0: sub edi, eax
    *(bytes<0>*)<sym> = t566;

    // 0x1811fe8ec: and r10d, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x1811fe8ef: and edx, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x1811fe8ff: cmp r10d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x1811fe906: or r8d, eax
    *(bytes<0>*)<sym> = t570;

    // 0x1811fe909: neg r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1811fe90c: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t572;

    // 0x1811fe920: cmp edx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x1811fe938: movzx eax, al
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t575;

    // 0x1811fe952: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6518;

    // 0x1811fe997: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1811fe99e: cmp rdi, rdx
    *(bytes<0>*)<sym> = v6610;

    // 0x1811fe9c4: mov eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t576;

    // 0x1811fe9d6: cmp rax, rsi
    *(bytes<0>*)<sym> = t577;

    // 0x1811fe9e8: cmp rsi, r10
    *(bytes<0>*)<sym> = t578;

    // 0x1811fe9eb: sbb r8d, 0
    *(bytes<0>*)<sym> = t579;

    // 0x1811fea32: and r12d, r14d
    *(bytes<0>*)<sym> = t580;

    // 0x1811fea68: cmp rdi, rax
    *(bytes<0>*)<sym> = t581;

    // 0x1811fea6b: adc esi, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x1811fea70: cmp rdi, rdx
    *(bytes<0>*)<sym> = t583;

    // 0x1811fea73: sbb esi, r12d
    *(bytes<0>*)<sym> = t584;

    // 0x1811fea88: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x18033110f = 0x0;
    *(uint8_t*)0x18033110e = 0x0;
    *(uint8_t*)0x18033110d = 0x0;
    *(uint8_t*)0x18033110c = 0x0;
    *(uint8_t*)0x18033110b = 0x0;
    *(uint8_t*)0x18033110a = 0x0;
    *(uint8_t*)0x180331109 = 0x0;
    *(uint64_t*)0x180331108 = v6974;

    // 0x1811feae1: mov eax, edi
    *(bytes<0>*)<sym> = t585;

    // 0x1811feae3: and eax, 0x27
    *(bytes<0>*)<sym> = t586;

    // 0x1811feaf7: cmp rdi, 0x27
    *(bytes<0>*)<sym> = t587;

    // 0x1811feb02: adc r8d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t588;

    // 0x1811feb0c: cmp rdi, rax
    *(bytes<0>*)<sym> = t589;

    // 0x1811feb0f: sbb r8d, 0
    *(bytes<0>*)<sym> = t590;

    // 0x1811feb4e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t591;
    *(uint8_t*)0x7fff001fedfe = t592;
    *(uint8_t*)0x7fff001fedfd = t593;
    *(uint8_t*)0x7fff001fedfc = t594;
    *(uint8_t*)0x7fff001fedfb = t595;
    *(uint8_t*)0x7fff001fedfa = t596;
    *(uint8_t*)0x7fff001fedf9 = t597;
    *(uint64_t*)0x7fff001fedf8 = v7265;

    // 0x1811feb6b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t598;
    *(uint8_t*)0x7fff001fee1e = t599;
    *(uint8_t*)0x7fff001fee1d = t600;
    *(uint8_t*)0x7fff001fee1c = t601;
    *(uint8_t*)0x7fff001fee1b = t602;
    *(uint8_t*)0x7fff001fee1a = t603;
    *(uint8_t*)0x7fff001fee19 = t604;
    *(uint64_t*)0x7fff001fee18 = v7300;

    // 0x1811fec29: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t605;
    *(uint8_t*)0x7fff001fee46 = t606;
    *(uint8_t*)0x7fff001fee45 = t607;
    *(uint8_t*)0x7fff001fee44 = t608;
    *(uint8_t*)0x7fff001fee43 = t609;
    *(uint8_t*)0x7fff001fee42 = t610;
    *(uint8_t*)0x7fff001fee41 = t611;
    *(uint64_t*)0x7fff001fee40 = v7542;

    // 0x1811fec2d: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v6565;

    // 0x1811fec32: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t619;
    *(uint8_t*)0x7fff001fee7e = t620;
    *(uint8_t*)0x7fff001fee7d = t621;
    *(uint8_t*)0x7fff001fee7c = t622;
    *(uint8_t*)0x7fff001fee7b = t623;
    *(uint8_t*)0x7fff001fee7a = t624;
    *(uint8_t*)0x7fff001fee79 = t625;
    *(uint64_t*)0x7fff001fee78 = v6805;

    // 0x1811fec37: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t626;
    *(uint8_t*)0x7fff001feebe = t627;
    *(uint8_t*)0x7fff001feebd = t628;
    *(uint8_t*)0x7fff001feebc = t629;
    *(uint8_t*)0x7fff001feebb = t630;
    *(uint8_t*)0x7fff001feeba = t631;
    *(uint8_t*)0x7fff001feeb9 = t632;
    *(uint64_t*)0x7fff001feeb8 = v7031;

    // 0x1811fec40: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t633;
    *(uint8_t*)0x7fff001feec6 = t634;
    *(uint8_t*)0x7fff001feec5 = t635;
    *(uint8_t*)0x7fff001feec4 = t636;
    *(uint8_t*)0x7fff001feec3 = t637;
    *(uint8_t*)0x7fff001feec2 = t638;
    *(uint8_t*)0x7fff001feec1 = t639;
    *(uint64_t*)0x7fff001feec0 = v7588;

    // 0x1811fec48: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t640;
    *(uint8_t*)0x7fff001feee6 = t641;
    *(uint8_t*)0x7fff001feee5 = t642;
    *(uint8_t*)0x7fff001feee4 = t643;
    *(uint8_t*)0x7fff001feee3 = t644;
    *(uint8_t*)0x7fff001feee2 = t645;
    *(uint8_t*)0x7fff001feee1 = t646;
    *(uint64_t*)0x7fff001feee0 = v7421;

    // 0x1811fec50: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t647;
    *(uint8_t*)0x7fff001fef0e = t648;
    *(uint8_t*)0x7fff001fef0d = t649;
    *(uint8_t*)0x7fff001fef0c = t650;
    *(uint8_t*)0x7fff001fef0b = t651;
    *(uint8_t*)0x7fff001fef0a = t652;
    *(uint8_t*)0x7fff001fef09 = t653;
    *(uint64_t*)0x7fff001fef08 = v7485;

    // 0x1811fec7c: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7668;

    // 0x1811fec84: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7676;

    // 0x1811fecc8: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0xfe;
    *(uint8_t*)0x7fff001fefb6 = 0x50;
    *(uint8_t*)0x7fff001fefb5 = 0x11;
    *(uint8_t*)0x7fff001fefb4 = 0x9d;
    *(uint8_t*)0x7fff001fefb3 = 0x2d;
    *(uint8_t*)0x7fff001fefb2 = 0xa3;
    *(uint8_t*)0x7fff001fefb1 = 0xf3;
    *(uint64_t*)0x7fff001fefb0 = v7751;

    // 0x1811fecde: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t654;
    *(uint8_t*)0x7fff001fefbe = t655;
    *(uint8_t*)0x7fff001fefbd = t656;
    *(uint8_t*)0x7fff001fefbc = t657;
    *(uint8_t*)0x7fff001fefbb = t658;
    *(uint8_t*)0x7fff001fefba = t659;
    *(uint8_t*)0x7fff001fefb9 = t660;
    *(uint64_t*)0x7fff001fefb8 = v7784;

    // 0x1811fed17: mov qword ptr [r12 + 0x180], rdi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7837;

    // 0x1811fed1f: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7845;

    // 0x1811fed6d: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7930;

    // 0x1811feda5: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t661;
    *(uint8_t*)0x7fff001fefe6 = t662;
    *(uint8_t*)0x7fff001fefe5 = t663;
    *(uint8_t*)0x7fff001fefe4 = t664;
    *(uint8_t*)0x7fff001fefe3 = t665;
    *(uint8_t*)0x7fff001fefe2 = t666;
    *(uint8_t*)0x7fff001fefe1 = t667;
    *(uint64_t*)0x7fff001fefe0 = v7985;

    // 0x1803c613a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x1803c613f;

    // 0x1803c6147: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x1803c614c;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t668;
    *(uint8_t*)0x7fff001feff6 = t669;
    *(uint8_t*)0x7fff001feff5 = t670;
    *(uint8_t*)0x7fff001feff4 = t671;
    *(uint8_t*)0x7fff001feff3 = t672;
    *(uint8_t*)0x7fff001feff2 = t673;
    *(uint8_t*)0x7fff001feff1 = t674;
    *(uint64_t*)0x7fff001feff0 = v8184;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t675;
    *(uint8_t*)0x7fff001fefee = t676;
    *(uint8_t*)0x7fff001fefed = t677;
    *(uint8_t*)0x7fff001fefec = t678;
    *(uint8_t*)0x7fff001fefeb = t679;
    *(uint8_t*)0x7fff001fefea = t680;
    *(uint8_t*)0x7fff001fefe9 = t681;
    *(uint64_t*)0x7fff001fefe8 = v8188;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t682;
    *(uint8_t*)0x7fff001fefe6 = t683;
    *(uint8_t*)0x7fff001fefe5 = t684;
    *(uint8_t*)0x7fff001fefe4 = t685;
    *(uint8_t*)0x7fff001fefe3 = t686;
    *(uint8_t*)0x7fff001fefe2 = t687;
    *(uint8_t*)0x7fff001fefe1 = t688;
    *(uint64_t*)0x7fff001fefe0 = v8204;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t689;
    *(uint8_t*)0x7fff001fefde = t690;
    *(uint8_t*)0x7fff001fefdd = t691;
    *(uint8_t*)0x7fff001fefdc = t692;
    *(uint8_t*)0x7fff001fefdb = t693;
    *(uint8_t*)0x7fff001fefda = t694;
    *(uint8_t*)0x7fff001fefd9 = t695;
    *(uint64_t*)0x7fff001fefd8 = v8162;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t696;
    *(uint8_t*)0x7fff001fefd6 = t697;
    *(uint8_t*)0x7fff001fefd5 = t698;
    *(uint8_t*)0x7fff001fefd4 = t699;
    *(uint8_t*)0x7fff001fefd3 = t700;
    *(uint8_t*)0x7fff001fefd2 = t701;
    *(uint8_t*)0x7fff001fefd1 = t702;
    *(uint64_t*)0x7fff001fefd0 = v8196;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x7f17072c8808da6: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t703;
    *(uint8_t*)0x4bb37f8004da8080 = t703;

    // 0x7f17072c8808da8: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t704;
    *(uint8_t*)0x4bb37f8004da8080 = t704;

    // 0x7f17072c8808daa: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t705;
    *(uint8_t*)0x4bb37f8004da8080 = t705;

    // 0x7f17072c8808dac: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t706;
    *(uint8_t*)0x4bb37f8004da8080 = t706;

    // 0x7f17072c8808dae: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t707;
    *(uint8_t*)0x4bb37f8004da8080 = t707;

    // 0x7f17072c8808db0: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t708;
    *(uint8_t*)0x4bb37f8004da8080 = t708;

    // 0x7f17072c8808db2: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t709;
    *(uint8_t*)0x4bb37f8004da8080 = t709;

    // 0x7f17072c8808db4: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t710;
    *(uint8_t*)0x4bb37f8004da8080 = t710;

    // 0x7f17072c8808db6: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t711;
    *(uint8_t*)0x4bb37f8004da8080 = t711;

    // 0x7f17072c8808db8: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t712;
    *(uint8_t*)0x4bb37f8004da8080 = t712;

    // 0x7f17072c8808dba: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t713;
    *(uint8_t*)0x4bb37f8004da8080 = t713;

    // 0x7f17072c8808dbc: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t714;
    *(uint8_t*)0x4bb37f8004da8080 = t714;

    // 0x7f17072c8808dbe: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t715;
    *(uint8_t*)0x4bb37f8004da8080 = t715;

    // 0x7f17072c8808dc0: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t716;
    *(uint8_t*)0x4bb37f8004da8080 = t716;

    // 0x7f17072c8808dc2: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t717;
    *(uint8_t*)0x4bb37f8004da8080 = t717;

    // 0x7f17072c8808dc4: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t718;
    *(uint8_t*)0x4bb37f8004da8080 = t718;

    // 0x7f17072c8808dc6: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t719;
    *(uint8_t*)0x4bb37f8004da8080 = t719;

    // 0x7f17072c8808dc8: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t720;
    *(uint8_t*)0x4bb37f8004da8080 = t720;

    // 0x7f17072c8808dca: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t721;
    *(uint8_t*)0x4bb37f8004da8080 = t721;

    // 0x7f17072c8808dcc: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t722;
    *(uint8_t*)0x4bb37f8004da8080 = t722;

    // 0x7f17072c8808dce: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t723;
    *(uint8_t*)0x4bb37f8004da8080 = t723;

    // 0x7f17072c8808dd0: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t724;
    *(uint8_t*)0x4bb37f8004da8080 = t724;

    // 0x7f17072c8808dd2: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t725;
    *(uint8_t*)0x4bb37f8004da8080 = t725;

    // 0x7f17072c8808dd4: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t726;
    *(uint8_t*)0x4bb37f8004da8080 = t726;

    // 0x7f17072c8808dd6: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t727;
    *(uint8_t*)0x4bb37f8004da8080 = t727;

    // 0x7f17072c8808dd8: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t728;
    *(uint8_t*)0x4bb37f8004da8080 = t728;

    // 0x7f17072c8808dda: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t729;
    *(uint8_t*)0x4bb37f8004da8080 = t729;

    // 0x7f17072c8808ddc: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t730;
    *(uint8_t*)0x4bb37f8004da8080 = t730;

    // 0x7f17072c8808dde: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t731;
    *(uint8_t*)0x4bb37f8004da8080 = t731;

    // 0x7f17072c8808de0: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t732;
    *(uint8_t*)0x4bb37f8004da8080 = t732;

    // 0x7f17072c8808de2: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t733;
    *(uint8_t*)0x4bb37f8004da8080 = t733;

    // 0x7f17072c8808de4: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t734;
    *(uint8_t*)0x4bb37f8004da8080 = t734;

    // 0x7f17072c8808de6: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t735;
    *(uint8_t*)0x4bb37f8004da8080 = t735;

    // 0x7f17072c8808de8: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t736;
    *(uint8_t*)0x4bb37f8004da8080 = t736;

    // 0x7f17072c8808dea: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t737;
    *(uint8_t*)0x4bb37f8004da8080 = t737;

    // 0x7f17072c8808dec: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t738;
    *(uint8_t*)0x4bb37f8004da8080 = t738;

    // 0x7f17072c8808dee: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t739;
    *(uint8_t*)0x4bb37f8004da8080 = t739;

    // 0x7f17072c8808df0: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t740;
    *(uint8_t*)0x4bb37f8004da8080 = t740;

    // 0x7f17072c8808df2: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t741;
    *(uint8_t*)0x4bb37f8004da8080 = t741;

    // 0x7f17072c8808df4: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t742;
    *(uint8_t*)0x4bb37f8004da8080 = t742;

    // 0x7f17072c8808df6: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t743;
    *(uint8_t*)0x4bb37f8004da8080 = t743;

    // 0x7f17072c8808df8: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t744;
    *(uint8_t*)0x4bb37f8004da8080 = t744;

    // 0x7f17072c8808dfa: add byte ptr [rax], al
    *(uint8_t*)0x4bb37f8004da8080 = t745;
    *(uint8_t*)0x4bb37f8004da8080 = t745;
```

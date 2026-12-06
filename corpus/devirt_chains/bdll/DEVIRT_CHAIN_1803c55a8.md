# Devirtualized pseudocode — chain bdll_1803c55a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c55a8` |
| seed | `0xf7e8e52b5f509d4c` |
| insns_emulated | `3659` |
| expected_insns | `975` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd6af65760e44ae34` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 6440 |
| stmts after lifting | 2300 |
| constant-only writes before fold | 1381 |
| constant-only writes after fold  | 1381 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 743 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x8a93b62d20c88686
   rcx = 0x1b8
   rdx = 0x8b2e4c8b95935c1e
   r12 = 0x2679a4362cda93e6
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xd6af65760e44ae36
```

## CSE common sub-expressions

```
    t1 = (v3442 - v3422)
    t2 = (v3444 + v3463)
    t3 = (v3539 + v3520)
    t4 = (v3973 ^ v3971)
    t5 = (v3975 * v3971)
    t6 = (v3986 >> 0x3c)
    t7 = (v3995 >> 0x20)
    t8 = (v3997 >> (zext<64>(extract<7:0>(v3988)) & 0x3f))
    t9 = (v4004 ^ v3982)
   t10 = (v4019 * v3971)
   t11 = (v4032 ^ v4030)
   t12 = (v4034 * v4030)
   t13 = (v4045 >> 0x3c)
   t14 = (v4054 >> 0x20)
   t15 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t16 = (v4063 ^ v4041)
   t17 = (v4070 * v4030)
   t18 = (v4077 ^ v4026)
   t19 = (v4088 ^ v4081)
   t20 = (v4099 ^ v4097)
   t21 = (v4101 * v4097)
   t22 = (v4112 >> 0x3c)
   t23 = (v4121 >> 0x20)
   t24 = (v4123 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
   t25 = (v4130 ^ v4108)
   t26 = (v4137 * v4097)
   t27 = (v4144 ^ v4026)
   t28 = (v4157 ^ v4155)
   t29 = (v4170 * v4155)
   t30 = (v4181 >> 0x3c)
   t31 = (v4190 >> 0x20)
   t32 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
   t33 = (v4206 ^ v4148)
   t34 = (v4208 | v4090)
   t35 = (v4199 ^ v4177)
   t36 = (v4222 * v4155)
   t37 = (v4229 ^ v4026)
   t38 = (v4240 ^ v4233)
   t39 = (v4242 | v4215)
   t40 = concat(0x0, ((v4297 == 1) ? 0x1 : 0x0))
   t41 = (v3969 ^ v4303)
   t42 = (v4305 * v4303)
   t43 = (v4316 >> 0x3c)
   t44 = (v4325 >> 0x20)
   t45 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
   t46 = (v4334 ^ v4312)
   t47 = (v4359 * v4303)
   t48 = (v4366 ^ v4026)
   t49 = (v4388 - v4011)
   t50 = (v4408 ^ v4406)
   t51 = (v4410 * v4406)
   t52 = (v4421 >> 0x3c)
   t53 = (v4430 >> 0x20)
   t54 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
   t55 = (v4446 + v4398)
   t56 = (v4439 ^ v4417)
   t57 = (v4456 * v4406)
   t58 = (v4469 ^ v4467)
   t59 = (v4471 * v4467)
   t60 = (v4482 >> 0x3c)
   t61 = (v4491 >> 0x20)
   t62 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t63 = (v4500 ^ v4478)
   t64 = (v4507 * v4467)
   t65 = (v4463 ^ v4514)
   t66 = (v4527 ^ v4525)
   t67 = (v4529 * v4525)
   t68 = (v4540 >> 0x3c)
   t69 = (v4549 >> 0x20)
   t70 = (v4551 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
   t71 = (v4565 ^ v4518)
   t72 = (v4558 ^ v4536)
   t73 = (v4574 * v4525)
   t74 = (v4581 ^ v4514)
   t75 = (v4592 ^ v4585)
   t76 = (v4594 | v4567)
   t77 = (v4610 ^ v4608)
   t78 = (v4623 * v4608)
   t79 = (v4634 >> 0x3c)
   t80 = (v4643 >> 0x20)
   t81 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
   t82 = (v4652 ^ v4630)
   t83 = (v4659 * v4608)
   t84 = (v4666 ^ v4514)
   t85 = (v4677 ^ v4670)
   t86 = (v4679 | v4601)
   t87 = concat(0x0, ((v4781 == 1) ? 0x1 : 0x0))
   t88 = (v3440 ^ v4785)
   t89 = (v4787 * v4785)
   t90 = (v4798 >> 0x3c)
   t91 = (v4807 >> 0x20)
   t92 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
   t93 = (v4816 ^ v4794)
   t94 = (v4823 * v4785)
   t95 = (v4830 ^ v4514)
   t96 = (v4834 - v4011)
   t97 = (v4873 + v4865)
   t98 = (v5730 * v3440)
   t99 = (v5732 + v5736)
  t100 = (v5738 - v5706)
  t101 = zext<?>(v5760)
  t102 = zext<?>(v5765)
  t103 = zext<?>(v5775)
  t104 = zext<?>(v5778)
  t105 = zext<?>(v5786)
  t106 = zext<?>(v5789)
  t107 = zext<?>(v5798)
  t108 = (v5806 >> 0x18)
  t109 = zext<?>(v5815)
  t110 = zext<?>(v5818)
  t111 = (v5826 >> 0x18)
  t112 = concat(0x0, (((~(v5844) & ~(v5848)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v5852)
  t114 = zext<?>(v5861)
  t115 = zext<?>(v5864)
  t116 = zext<?>(v5880)
  t117 = zext<?>(v5889)
  t118 = (v5881 << 0x18)
  t119 = (v5799 | v5897)
  t120 = (v5773 >> 0x30)
  t121 = (v5758 >> 0x30)
  t122 = concat(extract<63:16>(v5918), ((extract<15:0>(v5918) + extract<15:0>(v5911)) + zext<?>(v5927)))
  t123 = concat(0x0, (((~(v5950) & ~(v5954)) == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, ((v5991 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5995)
  t126 = zext<?>(v6003)
  t127 = zext<?>(v6011)
  t128 = (v5904 & v6020)
  t129 = (v6012 << 0x30)
  t130 = (v6022 | v6029)
  t131 = (v6043 * v6036)
  t132 = (v6049 + v3444)
  t133 = (v6059 * v3440)
  t134 = (v6045 + v5736)
  t135 = (v6061 + v5736)
  t136 = (v6065 - v5706)
  t137 = (v6051 - v5706)
  t138 = (v6073 - v5706)
  t139 = (v6083 + v5706)
  t140 = (v6207 + v6199)
  t141 = (v6381 & v6383)
  t142 = (v6385 + v6385)
  t143 = (v6373 + v6383)
  t144 = (v6400 - v6392)
  t145 = (v6383 >> 0x24)
  t146 = zext<?>(v6432)
  t147 = (v6412 & v6440)
  t148 = (v6402 & v6440)
  t149 = (v6414 >> 0x25)
  t150 = zext<?>(v6478)
  t151 = (v6404 & v6440)
  t152 = zext<?>(v6502)
  t153 = (v6503 << 0x25)
  t154 = (v6511 | v6487)
  t155 = (v6691 * v5969)
  t156 = (v6740 - v6736)
  t157 = (v7289 - v7291)
  t158 = (v6710 - v6736)
  t159 = (v7680 + v4370)
  t160 = (v7819 * v7995)
  t161 = (v8001 >> 0x20)
  t162 = (v8010 >> 0x3c)
  t163 = (v8003 >> (zext<64>(extract<7:0>(v8012)) & 0x3f))
  t164 = (v8019 ^ v7997)
  t165 = (v8026 * v7995)
  t166 = (v8033 ^ v7985)
  t167 = (v8044 * v8037)
  t168 = (v8050 ^ v7985)
  t169 = (v8052 ^ v8046)
  t170 = (v8066 * v8037)
  t171 = (v8072 - v8068)
  t172 = (0x1b8 + v7987)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2048)
  t195 = extract<55:48>(v2048)
  t196 = extract<47:40>(v2048)
  t197 = extract<39:32>(v2048)
  t198 = extract<31:24>(v2048)
  t199 = extract<23:16>(v2048)
  t200 = extract<15:8>(v2048)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2247)
  t230 = extract<55:48>(v2247)
  t231 = extract<47:40>(v2247)
  t232 = extract<39:32>(v2247)
  t233 = extract<31:24>(v2247)
  t234 = extract<23:16>(v2247)
  t235 = extract<15:8>(v2247)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2057)
  t251 = extract<55:48>(v2057)
  t252 = extract<47:40>(v2057)
  t253 = extract<39:32>(v2057)
  t254 = extract<31:24>(v2057)
  t255 = extract<23:16>(v2057)
  t256 = extract<15:8>(v2057)
  t257 = extract<63:56>(v3444)
  t258 = extract<55:48>(v3444)
  t259 = extract<47:40>(v3444)
  t260 = extract<39:32>(v3444)
  t261 = extract<31:24>(v3444)
  t262 = extract<23:16>(v3444)
  t263 = extract<15:8>(v3444)
  t264 = extract<63:56>(v3541)
  t265 = extract<55:48>(v3541)
  t266 = extract<47:40>(v3541)
  t267 = extract<39:32>(v3541)
  t268 = extract<31:24>(v3541)
  t269 = extract<23:16>(v3541)
  t270 = extract<15:8>(v3541)
  t271 = extract<63:56>(v3579)
  t272 = extract<55:48>(v3579)
  t273 = extract<47:40>(v3579)
  t274 = extract<39:32>(v3579)
  t275 = extract<31:24>(v3579)
  t276 = extract<23:16>(v3579)
  t277 = extract<15:8>(v3579)
  t278 = extract<63:56>(v3969)
  t279 = extract<55:48>(v3969)
  t280 = extract<47:40>(v3969)
  t281 = extract<39:32>(v3969)
  t282 = extract<31:24>(v3969)
  t283 = extract<23:16>(v3969)
  t284 = extract<15:8>(v3969)
  t285 = extract<63:56>(v4370)
  t286 = extract<55:48>(v4370)
  t287 = extract<47:40>(v4370)
  t288 = extract<39:32>(v4370)
  t289 = extract<31:24>(v4370)
  t290 = extract<23:16>(v4370)
  t291 = extract<15:8>(v4370)
  t292 = extract<63:56>(v3440)
  t293 = extract<55:48>(v3440)
  t294 = extract<47:40>(v3440)
  t295 = extract<39:32>(v3440)
  t296 = extract<31:24>(v3440)
  t297 = extract<23:16>(v3440)
  t298 = extract<15:8>(v3440)
  t299 = extract<31:0>(v5758)
  t300 = (v5760 & 0xffffff)
  t301 = extract<31:0>((v5773 + v5758))
  t302 = (v5775 & 0xffffff)
  t303 = extract<31:0>((v5758 + v5773))
  t304 = (v5786 + 0x8)
  t305 = (v5789 & 0xffffff)
  t306 = extract<31:0>(v5808)
  t307 = (v5815 & 0xffffff)
  t308 = (v5765 - v5778)
  t309 = (extract<31:0>(v5828) + extract<31:0>(v5850))
  t310 = extract<31:0>((v5853 + v5808))
  t311 = (v5861 & 0xffffff)
  t312 = (v5798 - v5778)
  t313 = ((extract<31:0>(v5808) + v5852) + zext<?>(v5874))
  t314 = (0xffffff & v5880)
  t315 = (v5889 - v5864)
  t316 = (v5818 - v5864)
  t317 = extract<63:56>(v5956)
  t318 = extract<55:48>(v5956)
  t319 = extract<47:40>(v5956)
  t320 = extract<39:32>(v5956)
  t321 = extract<31:24>(v5956)
  t322 = extract<23:16>(v5956)
  t323 = extract<15:8>(v5956)
  t324 = (v5852 & 0xffffff)
  t325 = (extract<31:0>(v5993) & extract<31:0>(v5850))
  t326 = (v5995 | extract<31:0>(v5977))
  t327 = (v6003 + extract<31:0>(v5933))
  t328 = extract<63:56>(v6221)
  t329 = extract<55:48>(v6221)
  t330 = extract<47:40>(v6221)
  t331 = extract<39:32>(v6221)
  t332 = extract<31:24>(v6221)
  t333 = extract<23:16>(v6221)
  t334 = extract<15:8>(v6221)
  t335 = (extract<31:0>(v6416) & 0xafa3bcb)
  t336 = (v6449 - v6442)
  t337 = ((0x57d1de5 + extract<31:0>(v6456)) + zext<?>(v6472))
  t338 = (v6449 - v6487)
  t339 = (v6478 - (v6432 + zext<?>(v6496)))
  t340 = extract<63:56>(v6518)
  t341 = extract<55:48>(v6518)
  t342 = extract<47:40>(v6518)
  t343 = extract<39:32>(v6518)
  t344 = extract<31:24>(v6518)
  t345 = extract<23:16>(v6518)
  t346 = extract<15:8>(v6518)
  t347 = extract<63:56>(v7328)
  t348 = extract<55:48>(v7328)
  t349 = extract<47:40>(v7328)
  t350 = extract<39:32>(v7328)
  t351 = extract<31:24>(v7328)
  t352 = extract<23:16>(v7328)
  t353 = extract<15:8>(v7328)
  t354 = extract<63:56>(v7387)
  t355 = extract<55:48>(v7387)
  t356 = extract<47:40>(v7387)
  t357 = extract<39:32>(v7387)
  t358 = extract<31:24>(v7387)
  t359 = extract<23:16>(v7387)
  t360 = extract<15:8>(v7387)
  t361 = extract<63:56>(v7682)
  t362 = extract<55:48>(v7682)
  t363 = extract<47:40>(v7682)
  t364 = extract<39:32>(v7682)
  t365 = extract<31:24>(v7682)
  t366 = extract<23:16>(v7682)
  t367 = extract<15:8>(v7682)
  t368 = extract<63:56>(v7825)
  t369 = extract<55:48>(v7825)
  t370 = extract<47:40>(v7825)
  t371 = extract<39:32>(v7825)
  t372 = extract<31:24>(v7825)
  t373 = extract<23:16>(v7825)
  t374 = extract<15:8>(v7825)
  t375 = extract<63:56>(v7829)
  t376 = extract<55:48>(v7829)
  t377 = extract<47:40>(v7829)
  t378 = extract<39:32>(v7829)
  t379 = extract<31:24>(v7829)
  t380 = extract<23:16>(v7829)
  t381 = extract<15:8>(v7829)
  t382 = extract<63:56>(v7849)
  t383 = extract<55:48>(v7849)
  t384 = extract<47:40>(v7849)
  t385 = extract<39:32>(v7849)
  t386 = extract<31:24>(v7849)
  t387 = extract<23:16>(v7849)
  t388 = extract<15:8>(v7849)
  t389 = extract<63:56>(v7845)
  t390 = extract<55:48>(v7845)
  t391 = extract<47:40>(v7845)
  t392 = extract<39:32>(v7845)
  t393 = extract<31:24>(v7845)
  t394 = extract<23:16>(v7845)
  t395 = extract<15:8>(v7845)
  t396 = extract<63:56>(v7803)
  t397 = extract<55:48>(v7803)
  t398 = extract<47:40>(v7803)
  t399 = extract<39:32>(v7803)
  t400 = extract<31:24>(v7803)
  t401 = extract<23:16>(v7803)
  t402 = extract<15:8>(v7803)
  t403 = extract<63:56>(v7859)
  t404 = extract<55:48>(v7859)
  t405 = extract<47:40>(v7859)
  t406 = extract<39:32>(v7859)
  t407 = extract<31:24>(v7859)
  t408 = extract<23:16>(v7859)
  t409 = extract<15:8>(v7859)
  t410 = extract<7:0>(v8068)
  t411 = (0x2 * extract<7:0>(v8068))
  t412 = (0x3 * extract<7:0>(v8068))
  t413 = (0x4 * extract<7:0>(v8068))
  t414 = (0x5 * extract<7:0>(v8068))
  t415 = (0x6 * extract<7:0>(v8068))
  t416 = (0x7 * extract<7:0>(v8068))
  t417 = (0x8 * extract<7:0>(v8068))
  t418 = (0x9 * extract<7:0>(v8068))
  t419 = (0xa * extract<7:0>(v8068))
  t420 = (0xb * extract<7:0>(v8068))
  t421 = (0xc * extract<7:0>(v8068))
  t422 = (0xd * extract<7:0>(v8068))
  t423 = (0xe * extract<7:0>(v8068))
  t424 = (0xf * extract<7:0>(v8068))
  t425 = (0x10 * extract<7:0>(v8068))
  t426 = (0x11 * extract<7:0>(v8068))
  t427 = (0x12 * extract<7:0>(v8068))
  t428 = (0x13 * extract<7:0>(v8068))
  t429 = (0x14 * extract<7:0>(v8068))
  t430 = (0x15 * extract<7:0>(v8068))
  t431 = (0x16 * extract<7:0>(v8068))
  t432 = (0x17 * extract<7:0>(v8068))
  t433 = (0x18 * extract<7:0>(v8068))
  t434 = (0x19 * extract<7:0>(v8068))
  t435 = (0x1a * extract<7:0>(v8068))
  t436 = (0x1b * extract<7:0>(v8068))
  t437 = (0x1c * extract<7:0>(v8068))
  t438 = (0x1d * extract<7:0>(v8068))
  t439 = (0x1e * extract<7:0>(v8068))
  t440 = (0x1f * extract<7:0>(v8068))
  t441 = (0x20 * extract<7:0>(v8068))
  t442 = (0x21 * extract<7:0>(v8068))
  t443 = (0x22 * extract<7:0>(v8068))
  t444 = (0x23 * extract<7:0>(v8068))
  t445 = (0x24 * extract<7:0>(v8068))
  t446 = (0x25 * extract<7:0>(v8068))
  t447 = (0x26 * extract<7:0>(v8068))
  t448 = (0x27 * extract<7:0>(v8068))
  t449 = (0x28 * extract<7:0>(v8068))
  t450 = (0x29 * extract<7:0>(v8068))
  t451 = (0x2a * extract<7:0>(v8068))
  t452 = (0x2b * extract<7:0>(v8068))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b93c17: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815cc4e5: mov rbp, rsp
    rbp = v2770;

    // 0x1815cc4ef: mov rax, r12
    rax = v2673;

    // 0x1815cc4f2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1815cc4fe: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1815cc554: mov r11, qword ptr [rax + 0x170]
    r11 = v2411;

    // 0x1815cc573: imul rcx, rsi
    rcx = v2838;

    // 0x1815cc577: mov r10, rcx
    r10 = v2918;

    // 0x1815cc584: mov r9, r11
    r9 = v2891;

    // 0x1815cc587: xor r9, r8
    r9 = v2924;

    // 0x1815cc58e: mov rcx, r9
    rcx = v2935;

    // 0x1815cc595: mov rsi, r9
    rsi = v2935;

    // 0x1815cc5ba: mov r8, r11
    r8 = v2891;

    // 0x1815cc5bd: xor r8, rdi
    r8 = v2994;

    // 0x1815cc5c4: mov rcx, r8
    rcx = v3005;

    // 0x1815cc5cb: mov r9, r8
    r9 = v3005;

    // 0x1815cc5f6: mov r9, r11
    r9 = v2891;

    // 0x1815cc5f9: xor r9, rdi
    r9 = v3061;

    // 0x1815cc600: mov rcx, r9
    rcx = v3072;

    // 0x1815cc607: mov r10, r9
    r10 = v3072;

    // 0x1815cc63b: mov r9, r11
    r9 = v2891;

    // 0x1815cc63e: xor r9, r8
    r9 = v3144;

    // 0x1815cc645: mov rcx, r9
    rcx = v3155;

    // 0x1815cc64c: mov r10, r9
    r10 = v3155;

    // 0x1815cc674: mov r10, r8
    r10 = v3219;

    // 0x1815cc681: mov rbx, r11
    rbx = v2891;

    // 0x1815cc684: mov r9, r11
    r9 = v2891;

    // 0x1815cc687: xor r9, r8
    r9 = v3223;

    // 0x1815cc68e: mov rcx, r9
    rcx = v3236;

    // 0x1815cc695: mov r11, r9
    r11 = v3236;

    // 0x1815cc6ac: mov r14, rbx
    r14 = v3225;

    // 0x1815cc6bd: mov r9, rcx
    r9 = v3283;

    // 0x1815cc6c0: mov rbx, rcx
    rbx = v3283;

    // 0x1815cc6c3: xor r9, r8
    r9 = v3298;

    // 0x1815cc6ca: mov rcx, r9
    rcx = v3311;

    // 0x1815cc6d1: mov rdi, r9
    rdi = v3311;

    // 0x1815cc6f6: mov r9, rbx
    r9 = v3302;

    // 0x1815cc6f9: xor r9, rsi
    r9 = v3369;

    // 0x1815cc700: mov rcx, r9
    rcx = v3380;

    // 0x1815cc707: mov r8, r9
    r8 = v3380;

    // 0x1815cc72c: mov r15, qword ptr [rax + 0x78]
    r15 = v2048;

    // 0x1815cc730: mov r9, r15
    r9 = v3440;

    // 0x1815cc733: sub r9, rsi
    r9 = t1;

    // 0x1815cc744: add r9, rcx
    r9 = t2;

    // 0x1815cc759: sub rcx, r9
    rcx = v3463;

    // 0x1815cc760: mov r9, rcx
    r9 = v3499;

    // 0x1815cc76a: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x1815cc771: add rcx, r9
    rcx = t3;

    // 0x1815cc790: add rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x1815cc7dc: mov r9, rbx
    r9 = v3302;

    // 0x1815cc7df: mov r11, rbx
    r11 = v3302;

    // 0x1815cc7e2: xor r11, r8
    r11 = v3659;

    // 0x1815cc7e9: mov rcx, r11
    rcx = v3672;

    // 0x1815cc7f0: mov rbx, r11
    rbx = v3672;

    // 0x1815cc822: or rcx, r10
    rcx = v3639;

    // 0x1815cc833: mov r11, r9
    r11 = v3661;

    // 0x1815cc836: mov r14, r9
    r14 = v3661;

    // 0x1815cc83d: xor r11, r10
    r11 = v3764;

    // 0x1815cc844: mov rcx, r11
    rcx = v3788;

    // 0x1815cc84b: mov rbx, r11
    rbx = v3788;

    // 0x1815cc885: mov r9, rcx
    r9 = v3869;

    // 0x1815cc899: mov r10, r14
    r10 = v3768;

    // 0x1815cc89c: xor r10, r8
    r10 = v3889;

    // 0x1815cc8a3: mov rcx, r10
    rcx = v3900;

    // 0x1815cc8aa: mov r11, r10
    r11 = v3900;

    // 0x1815cc8be: sub r11, rsi
    r11 = v3940;

    // 0x1815cc8ce: imul r13, r9
    r13 = v3957;

    // 0x1815cc8d2: mov rax, qword ptr [rax + 8]
    rax = v2059;

    // 0x1815cc8e0: mov r11, rax
    r11 = v3969;

    // 0x1815cc8e3: xor r11, rdi
    r11 = t4;

    // 0x1815cc8e6: imul r11, rdi
    r11 = t5;

    // 0x1815cc8ea: mov rcx, r11
    rcx = v3982;

    // 0x1815cc8ed: shr rcx, 0x3c
    rcx = t6;

    // 0x1815cc8f1: mov r8, r11
    r8 = v3982;

    // 0x1815cc8f4: shr r8, 0x20
    r8 = t7;

    // 0x1815cc8f8: shr r8, cl
    r8 = t8;

    // 0x1815cc8fb: add r13, rsi
    r13 = v3965;

    // 0x1815cc8fe: xor r8, r11
    r8 = t9;

    // 0x1815cc901: imul r8, rdi
    r8 = t10;

    // 0x1815cc90f: mov rdi, rax
    rdi = v3969;

    // 0x1815cc912: xor rdi, rsi
    rdi = t11;

    // 0x1815cc915: imul rdi, rsi
    rdi = t12;

    // 0x1815cc919: mov rcx, rdi
    rcx = v4041;

    // 0x1815cc91c: shr rcx, 0x3c
    rcx = t13;

    // 0x1815cc920: mov r11, rdi
    r11 = v4041;

    // 0x1815cc923: shr r11, 0x20
    r11 = t14;

    // 0x1815cc927: shr r11, cl
    r11 = t15;

    // 0x1815cc92a: xor r11, rdi
    r11 = t16;

    // 0x1815cc92d: imul r11, rsi
    r11 = t17;

    // 0x1815cc931: xor r11, r8
    r11 = t18;

    // 0x1815cc93e: xor rsi, r11
    rsi = t19;

    // 0x1815cc94b: mov rbx, rax
    rbx = v3969;

    // 0x1815cc94e: xor rbx, r11
    rbx = t20;

    // 0x1815cc951: imul rbx, r11
    rbx = t21;

    // 0x1815cc955: mov rcx, rbx
    rcx = v4108;

    // 0x1815cc958: shr rcx, 0x3c
    rcx = t22;

    // 0x1815cc95c: mov rdi, rbx
    rdi = v4108;

    // 0x1815cc95f: shr rdi, 0x20
    rdi = t23;

    // 0x1815cc963: shr rdi, cl
    rdi = t24;

    // 0x1815cc966: xor rdi, rbx
    rdi = t25;

    // 0x1815cc969: imul rdi, r11
    rdi = t26;

    // 0x1815cc96d: xor rdi, r8
    rdi = t27;

    // 0x1815cc97a: mov rbx, rax
    rbx = v3969;

    // 0x1815cc981: xor rbx, r11
    rbx = t28;

    // 0x1815cc984: imul rbx, r11
    rbx = t29;

    // 0x1815cc988: mov rcx, rbx
    rcx = v4177;

    // 0x1815cc98b: shr rcx, 0x3c
    rcx = t30;

    // 0x1815cc98f: mov r14, rbx
    r14 = v4177;

    // 0x1815cc992: shr r14, 0x20
    r14 = t31;

    // 0x1815cc996: shr r14, cl
    r14 = t32;

    // 0x1815cc9a3: xor rcx, rdi
    rcx = t33;

    // 0x1815cc9a6: or rcx, rsi
    rcx = t34;

    // 0x1815cc9a9: xor r14, rbx
    r14 = t35;

    // 0x1815cc9ac: imul r14, r11
    r14 = t36;

    // 0x1815cc9b0: xor r14, r8
    r14 = t37;

    // 0x1815cc9bd: xor rsi, r14
    rsi = t38;

    // 0x1815cc9e1: or rsi, rcx
    rsi = t39;

    // 0x1815cc9e4: sete r9b
    r9 = t40;

    // 0x1815cc9e8: mov r10, r9
    r10 = v4299;

    // 0x1815cc9f5: xor rax, rsi
    rax = t41;

    // 0x1815cc9f8: imul rax, rsi
    rax = t42;

    // 0x1815cc9fc: mov rcx, rax
    rcx = v4312;

    // 0x1815cc9ff: shr rcx, 0x3c
    rcx = t43;

    // 0x1815cca03: mov r9, rax
    r9 = v4312;

    // 0x1815cca06: shr r9, 0x20
    r9 = t44;

    // 0x1815cca0a: shr r9, cl
    r9 = t45;

    // 0x1815cca14: xor r9, rax
    r9 = t46;

    // 0x1815cca17: imul r9, rsi
    r9 = t47;

    // 0x1815cca1b: xor r9, r8
    r9 = t48;

    // 0x1815cca25: mov r8, r9
    r8 = v4370;

    // 0x1815cca28: sub r8, r13
    r8 = t49;

    // 0x1815cca2b: sub r8, rdi
    r8 = v4390;

    // 0x1815cca38: mov rbx, r15
    rbx = v3440;

    // 0x1815cca3b: xor rbx, r11
    rbx = t50;

    // 0x1815cca3e: imul rbx, r11
    rbx = t51;

    // 0x1815cca42: mov rcx, rbx
    rcx = v4417;

    // 0x1815cca45: shr rcx, 0x3c
    rcx = t52;

    // 0x1815cca49: mov rsi, rbx
    rsi = v4417;

    // 0x1815cca4c: shr rsi, 0x20
    rsi = t53;

    // 0x1815cca50: shr rsi, cl
    rsi = t54;

    // 0x1815cca5d: add rdx, r8
    rdx = t55;

    // 0x1815cca60: xor rsi, rbx
    rsi = t56;

    // 0x1815cca63: imul rsi, r11
    rsi = t57;

    // 0x1815cca71: mov rbx, r15
    rbx = v3440;

    // 0x1815cca74: xor rbx, r11
    rbx = t58;

    // 0x1815cca77: imul rbx, r11
    rbx = t59;

    // 0x1815cca7b: mov rcx, rbx
    rcx = v4478;

    // 0x1815cca7e: shr rcx, 0x3c
    rcx = t60;

    // 0x1815cca82: mov r8, rbx
    r8 = v4478;

    // 0x1815cca85: shr r8, 0x20
    r8 = t61;

    // 0x1815cca89: shr r8, cl
    r8 = t62;

    // 0x1815cca8c: xor r8, rbx
    r8 = t63;

    // 0x1815cca8f: imul r8, r11
    r8 = t64;

    // 0x1815cca93: xor rsi, r8
    rsi = t65;

    // 0x1815ccaa0: mov rbx, r15
    rbx = v3440;

    // 0x1815ccaa3: xor rbx, r11
    rbx = t66;

    // 0x1815ccaa6: imul rbx, r11
    rbx = t67;

    // 0x1815ccaaa: mov rcx, rbx
    rcx = v4536;

    // 0x1815ccaad: shr rcx, 0x3c
    rcx = t68;

    // 0x1815ccab1: mov r14, rbx
    r14 = v4536;

    // 0x1815ccab4: shr r14, 0x20
    r14 = t69;

    // 0x1815ccab8: shr r14, cl
    r14 = t70;

    // 0x1815ccac5: xor rcx, rsi
    rcx = t71;

    // 0x1815ccac8: xor r14, rbx
    r14 = t72;

    // 0x1815ccacb: imul r14, r11
    r14 = t73;

    // 0x1815ccacf: xor r14, r8
    r14 = t74;

    // 0x1815ccadc: xor r11, r14
    r11 = t75;

    // 0x1815ccadf: or r11, rcx
    r11 = t76;

    // 0x1815ccaec: mov rbx, r15
    rbx = v3440;

    // 0x1815ccaf3: xor rbx, rsi
    rbx = t77;

    // 0x1815ccaf6: imul rbx, rsi
    rbx = t78;

    // 0x1815ccafa: mov rcx, rbx
    rcx = v4630;

    // 0x1815ccafd: shr rcx, 0x3c
    rcx = t79;

    // 0x1815ccb01: mov r14, rbx
    r14 = v4630;

    // 0x1815ccb04: shr r14, 0x20
    r14 = t80;

    // 0x1815ccb08: shr r14, cl
    r14 = t81;

    // 0x1815ccb0b: xor r14, rbx
    r14 = t82;

    // 0x1815ccb0e: imul r14, rsi
    r14 = t83;

    // 0x1815ccb12: xor r14, r8
    r14 = t84;

    // 0x1815ccb1f: xor rcx, r14
    rcx = t85;

    // 0x1815ccb44: lea r10, [rsi + r13]
    r10 = v4011;

    // 0x1815ccb5d: mov r10, rsi
    r10 = v4752;

    // 0x1815ccb66: or rcx, r11
    rcx = t86;

    // 0x1815ccb69: sete sil
    rsi = t87;

    // 0x1815ccb77: xor r15, rax
    r15 = t88;

    // 0x1815ccb7a: imul r15, rax
    r15 = t89;

    // 0x1815ccb7e: mov rcx, r15
    rcx = v4794;

    // 0x1815ccb81: shr rcx, 0x3c
    rcx = t90;

    // 0x1815ccb85: mov rbx, r15
    rbx = v4794;

    // 0x1815ccb88: shr rbx, 0x20
    rbx = t91;

    // 0x1815ccb8c: shr rbx, cl
    rbx = t92;

    // 0x1815ccb8f: xor rbx, r15
    rbx = t93;

    // 0x1815ccb92: imul rbx, rax
    rbx = t94;

    // 0x1815ccb96: xor rbx, r8
    rbx = t95;

    // 0x1815ccb99: sub rbx, r13
    rbx = t96;

    // 0x1815ccb9c: sub rbx, rdi
    rbx = v4841;

    // 0x1815ccb9f: sub rbx, rdx
    rbx = v4849;

    // 0x1815ccba2: sub rbx, r10
    rbx = v4857;

    // 0x1815ccbaf: add r15, rbx
    r15 = t97;

    // 0x1815ccbc0: mov rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x1815ccbdd: mov r8, qword ptr [rbp - 0x30]
    r8 = v3225;

    // 0x1815ccbec: mov r12, r9
    r12 = v4907;

    // 0x1815ccc00: mov rcx, r8
    rcx = v4922;

    // 0x1815ccc86: or rdi, r14
    rdi = v5210;

    // 0x1815ccc93: mov rsi, rdi
    rsi = v5217;

    // 0x1815ccc9d: mov rcx, rsi
    rcx = v5235;

    // 0x1815ccca4: mov rax, rsi
    rax = v5235;

    // 0x1815cccbf: mov rsi, rdi
    rsi = v5217;

    // 0x1815cccc9: mov rcx, rsi
    rcx = v5286;

    // 0x1815cccd0: mov r8, rsi
    r8 = v5286;

    // 0x1815cccfb: mov rsi, rdi
    rsi = v5217;

    // 0x1815ccd05: mov rcx, rsi
    rcx = v5353;

    // 0x1815ccd0c: mov r11, rsi
    r11 = v5353;

    // 0x1815ccd13: shr r11, cl
    r11 = v5368;

    // 0x1815ccd3d: mov rsi, rdi
    rsi = v5217;

    // 0x1815ccd47: mov rcx, rsi
    rcx = v5429;

    // 0x1815ccd4e: mov r11, rsi
    r11 = v5429;

    // 0x1815ccd99: mov rcx, rdi
    rcx = v5528;

    // 0x1815ccda0: mov rsi, rdi
    rsi = v5528;

    // 0x1815ccdbb: mov rax, rsi
    rax = v5568;

    // 0x1815ccdc2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4752;

    // 0x1815ccdc6: sub rax, rsi
    rax = v5588;

    // 0x1815ccdc9: sub rax, r15
    rax = v5598;

    // 0x1815ccdd9: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x1815ccde0: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x1815ccdea: add r13, qword ptr [rbp - 0x28]
    r13 = v5639;

    // 0x1815ccdee: add r13, rsi
    r13 = v5647;

    // 0x1815ccdf1: add r13, r15
    r13 = v5655;

    // 0x1815cce05: add r13, rcx
    r13 = v5677;

    // 0x1815cce0c: mov r15, qword ptr [rbp - 0x58]
    r15 = v3541;

    // 0x1815cce10: imul r15, qword ptr [rbp - 0xc8]
    r15 = v5704;

    // 0x1815cce18: mov rax, qword ptr [rbp - 0x38]
    rax = v4341;

    // 0x1815cce1c: or rax, qword ptr [rbp - 8]
    rax = v4258;

    // 0x1815cce2e: imul rcx, qword ptr [rbp - 0x18]
    rcx = t98;

    // 0x1815cce33: mov r13, qword ptr [rbp - 0x60]
    r13 = v3520;

    // 0x1815cce37: add rcx, r13
    rcx = t99;

    // 0x1815cce3a: sub rcx, r15
    rcx = t100;

    // 0x1815cce41: mov rdx, qword ptr [rdi + 0x178]
    rdx = v2057;

    // 0x1815cce48: mov ebx, edx
    rbx = t101;

    // 0x1815cce50: and ebx, r9d
    rbx = t102;

    // 0x1815cce53: mov r8, qword ptr [rdi + 0xb8]
    r8 = v2054;

    // 0x1815cce5a: lea r10d, [r8 + rdx]
    r10 = t103;

    // 0x1815cce5e: and r10d, r9d
    r10 = t104;

    // 0x1815cce61: lea esi, [rdx + r8]
    rsi = t105;

    // 0x1815cce65: add esi, 8
    rsi = t106;

    // 0x1815cce68: and esi, r9d
    rsi = t107;

    // 0x1815cce6b: mov rax, rdx
    rax = v5758;

    // 0x1815cce6e: shr rax, 0x18
    rax = t108;

    // 0x1815cce72: mov r12d, eax
    r12 = t109;

    // 0x1815cce75: and r12d, r9d
    r12 = t110;

    // 0x1815cce78: mov r14, r8
    r14 = v5773;

    // 0x1815cce7b: shr r14, 0x18
    r14 = t111;

    // 0x1815cce85: seta r11b
    r11 = t112;

    // 0x1815cce89: add r14d, r11d
    r14 = t113;

    // 0x1815cce8c: lea ebx, [r14 + rax]
    rbx = t114;

    // 0x1815cce90: and ebx, r9d
    rbx = t115;

    // 0x1815cce96: adc eax, r14d
    rax = t116;

    // 0x1815cce99: and r9d, eax
    r9 = t117;

    // 0x1815cce9c: shl rax, 0x18
    rax = t118;

    // 0x1815ccea0: or rsi, rax
    rsi = t119;

    // 0x1815ccea3: shr r8, 0x30
    r8 = t120;

    // 0x1815ccea7: shr rdx, 0x30
    rdx = t121;

    // 0x1815cceae: adc dx, r8w
    rdx = t122;

    // 0x1815cceb7: mov r8, qword ptr [rdi + 0x80]
    r8 = v2049;

    // 0x1815ccec2: mov rbx, qword ptr [rdi + 0xa0]
    rbx = v2055;

    // 0x1815cced3: mov r9, qword ptr [rbp - 0x98]
    r9 = v2964;

    // 0x1815ccede: seta al
    rax = t123;

    // 0x1815cceeb: sete r8b
    r8 = t124;

    // 0x1815cceef: and r8d, r11d
    r8 = t125;

    // 0x1815ccef2: or r8d, eax
    r8 = t126;

    // 0x1815ccef5: add r8d, edx
    r8 = t127;

    // 0x1815ccf02: and rsi, rax
    rsi = t128;

    // 0x1815ccf05: shl r8, 0x30
    r8 = t129;

    // 0x1815ccf09: or rsi, r8
    rsi = t130;

    // 0x1815ccf16: imul rax, rsi
    rax = t131;

    // 0x1815ccf1a: mov r8, qword ptr [rbp - 0x70]
    r8 = v3499;

    // 0x1815ccf1e: add r8, qword ptr [rbp - 0x78]
    r8 = t132;

    // 0x1815ccf2c: imul rdx, qword ptr [rbp - 0x18]
    rdx = t133;

    // 0x1815ccf31: add rax, r13
    rax = t134;

    // 0x1815ccf34: add rdx, r13
    rdx = t135;

    // 0x1815ccf37: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3484;

    // 0x1815ccf3e: add rsi, qword ptr [rbp - 0x88]
    rsi = v3422;

    // 0x1815ccf45: sub rax, r15
    rax = t136;

    // 0x1815ccf48: sub r8, r15
    r8 = t137;

    // 0x1815ccf4b: sub rdx, r15
    rdx = t138;

    // 0x1815ccf4e: add rsi, r15
    rsi = t139;

    // 0x1815ccf51: sub rax, rcx
    rax = v6091;

    // 0x1815ccf54: sub r8, rcx
    r8 = v6099;

    // 0x1815ccf57: sub rdx, rcx
    rdx = v6107;

    // 0x1815ccf5a: add rsi, rcx
    rsi = v6115;

    // 0x1815ccf5d: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4703;

    // 0x1815ccf68: sub r8, rax
    r8 = v6131;

    // 0x1815ccf6b: sub rdx, rax
    rdx = v6139;

    // 0x1815ccf6e: add rsi, rax
    rsi = v6147;

    // 0x1815ccf71: mov rax, r8
    rax = v6161;

    // 0x1815ccf7c: sub rdx, rax
    rdx = v6169;

    // 0x1815ccf7f: add rsi, rax
    rsi = v6177;

    // 0x1815ccf8c: add rax, rsi
    rax = t140;

    // 0x1815ccf97: add rax, rdx
    rax = v6209;

    // 0x1815ccf9a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5685;

    // 0x1815ccfaf: mov r9, qword ptr [rbp - 0x68]
    r9 = v3661;

    // 0x1815ccfb3: mov rsi, r9
    rsi = v6255;

    // 0x1815ccfb6: xor rsi, rax
    rsi = v6253;

    // 0x1815ccfbd: mov rcx, rsi
    rcx = v6266;

    // 0x1815ccfc4: mov rdx, rsi
    rdx = v6266;

    // 0x1815ccfdb: xor r9, rsi
    r9 = v6302;

    // 0x1815ccfe2: mov rcx, r9
    rcx = v6311;

    // 0x1815ccfe9: mov r8, r9
    r8 = v6311;

    // 0x1815cd01b: mov rsi, rdx
    rsi = v6373;

    // 0x1815cd01e: mov r9, qword ptr [rbp - 0x50]
    r9 = v3969;

    // 0x1815cd022: and rsi, r9
    rsi = t141;

    // 0x1815cd025: add rsi, rsi
    rsi = t142;

    // 0x1815cd028: lea rax, [rdx + r9]
    rax = t143;

    // 0x1815cd02c: mov rcx, rax
    rcx = v6400;

    // 0x1815cd02f: sub rax, rsi
    rax = t144;

    // 0x1815cd032: mov rsi, r9
    rsi = v6383;

    // 0x1815cd035: mov r8, r9
    r8 = v6383;

    // 0x1815cd038: shr r9, 0x24
    r9 = t145;

    // 0x1815cd03c: mov rdi, rdx
    rdi = v6373;

    // 0x1815cd043: and r9d, edx
    r9 = t146;

    // 0x1815cd050: and rsi, rdx
    rsi = t147;

    // 0x1815cd053: and rcx, rdx
    rcx = t148;

    // 0x1815cd056: shr r8, 0x25
    r8 = t149;

    // 0x1815cd061: adc edi, r8d
    rdi = t150;

    // 0x1815cd064: and rax, rdx
    rax = t151;

    // 0x1815cd06a: sbb edi, r9d
    rdi = t152;

    // 0x1815cd06d: shl rdi, 0x25
    rdi = t153;

    // 0x1815cd071: or rdi, rax
    rdi = t154;

    // 0x1815cd085: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5626;

    // 0x1815cd093: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3265;

    // 0x1815cd0da: mov rcx, rax
    rcx = v6558;

    // 0x1815cd0dd: sub rsi, rax
    rsi = v6538;

    // 0x1815cd0ed: mov r8, qword ptr [rbp - 8]
    r8 = v4258;

    // 0x1815cd0f5: add rcx, rax
    rcx = v6647;

    // 0x1815cd0f8: mov r12, rcx
    r12 = v6651;

    // 0x1815cd0ff: sub rsi, rax
    rsi = v6627;

    // 0x1815cd114: imul r11, rbx
    r11 = t155;

    // 0x1815cd118: mov r9, rbx
    r9 = v5969;

    // 0x1815cd11f: sub r9, r10
    r9 = v6697;

    // 0x1815cd12a: mov rax, qword ptr [rbp - 0x38]
    rax = v4341;

    // 0x1815cd12e: or r15, rax
    r15 = v6720;

    // 0x1815cd131: imul r15, r9
    r15 = v6710;

    // 0x1815cd135: sub r11, r10
    r11 = v6693;

    // 0x1815cd138: sub r11, r15
    r11 = t156;

    // 0x1815cd13f: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5712;

    // 0x1815cd143: mov r10, rbx
    r10 = v6760;

    // 0x1815cd146: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4907;

    // 0x1815cd171: add r13, rdi
    r13 = v6783;

    // 0x1815cd17c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3225;

    // 0x1815cd1a4: add r13, r10
    r13 = v6841;

    // 0x1815cd1b5: sub rbx, r12
    rbx = v6857;

    // 0x1815cd1bc: mov rcx, rax
    rcx = v6727;

    // 0x1815cd1bf: sub rsi, rbx
    rsi = v6672;

    // 0x1815cd1ef: add rdx, rax
    rdx = v6912;

    // 0x1815cd1f2: imul rdx, qword ptr [rbp - 0xc8]
    rdx = v6914;

    // 0x1815cd216: mov r12, r8
    r12 = v6645;

    // 0x1815cd219: sub rax, rdx
    rax = v6937;

    // 0x1815cd231: sub rax, rdx
    rax = v6972;

    // 0x1815cd249: mov r8, r14
    r8 = v6155;

    // 0x1815cd24c: or r8, r12
    r8 = v6970;

    // 0x1815cd24f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3735;

    // 0x1815cd256: or rdx, qword ptr [rbp - 0xb0]
    rdx = v3646;

    // 0x1815cd26b: sub rsi, qword ptr [rbp - 0x20]
    rsi = v7072;

    // 0x1815cd280: sub rax, rcx
    rax = v7005;

    // 0x1815cd290: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4883;

    // 0x1815cd2a2: sub rax, rcx
    rax = v7109;

    // 0x1815cd2ba: sub rdi, qword ptr [rbp - 0x18]
    rdi = v6789;

    // 0x1815cd2d0: add rax, rdi
    rax = v7174;

    // 0x1815cd2d3: mov r12, rdi
    r12 = v7164;

    // 0x1815cd2da: sub rax, r12
    rax = v7178;

    // 0x1815cd2dd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5501;

    // 0x1815cd2e8: sub r10, r13
    r10 = v6841;

    // 0x1815cd2fa: add rdi, r10
    rdi = v7206;

    // 0x1815cd2fd: mov r14, r10
    r14 = v7206;

    // 0x1815cd304: mov r10, rdx
    r10 = v7127;

    // 0x1815cd307: sub rdi, r14
    rdi = v7220;

    // 0x1815cd30a: mov rdx, rcx
    rdx = v7200;

    // 0x1815cd311: mov rcx, qword ptr [rbp - 8]
    rcx = v7090;

    // 0x1815cd328: or rdx, r10
    rdx = v7234;

    // 0x1815cd32b: mov r10, qword ptr [rbp - 0x58]
    r10 = v5956;

    // 0x1815cd32f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6518;

    // 0x1815cd336: sub r10, rsi
    r10 = t157;

    // 0x1815cd339: or r8, qword ptr [rbp - 0x38]
    r8 = v4341;

    // 0x1815cd33d: or r8, rdx
    r8 = v7282;

    // 0x1815cd340: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7049;

    // 0x1815cd347: or rcx, r8
    rcx = v7308;

    // 0x1815cd34e: add rcx, rsi
    rcx = v7291;

    // 0x1815cd351: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2792;

    // 0x1815cd35f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5975;

    // 0x1815cd363: add rcx, r15
    rcx = v6736;

    // 0x1815cd366: sub r9, r15
    r9 = t158;

    // 0x1815cd369: add rcx, r11
    rcx = v7351;

    // 0x1815cd36c: sub r9, r11
    r9 = v7359;

    // 0x1815cd373: add r9, rcx
    r9 = v7367;

    // 0x1815cd37d: mov r15, r10
    r15 = v7336;

    // 0x1815cd38a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3560;

    // 0x1815cd3b0: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3265;

    // 0x1815cd3bb: mov r10, qword ptr [rbp - 0x110]
    r10 = v3579;

    // 0x1815cd3c6: sub r11, r9
    r11 = v7425;

    // 0x1815cd3d1: add rcx, r9
    rcx = v7439;

    // 0x1815cd3d4: sub r10, r9
    r10 = v7437;

    // 0x1815cd3d7: add rcx, r11
    rcx = v7451;

    // 0x1815cd3da: sub r10, r11
    r10 = v7463;

    // 0x1815cd3e1: add r10, rcx
    r10 = v7471;

    // 0x1815cd3fa: add rcx, qword ptr [rbp - 0xc0]
    rcx = v4907;

    // 0x1815cd401: add rcx, qword ptr [rbp - 0x18]
    rcx = v7516;

    // 0x1815cd405: add rcx, r12
    rcx = v7524;

    // 0x1815cd408: add rax, rcx
    rax = v7532;

    // 0x1815cd421: add rax, qword ptr [rbp - 0x30]
    rax = v3225;

    // 0x1815cd425: add rax, r13
    rax = v6853;

    // 0x1815cd428: add rax, r14
    rax = v7230;

    // 0x1815cd42b: add rdi, rax
    rdi = v7581;

    // 0x1815cd435: add rbx, qword ptr [rbp - 0x78]
    rbx = v6651;

    // 0x1815cd439: add rbx, qword ptr [rbp - 0x20]
    rbx = v6891;

    // 0x1815cd447: add rax, rbx
    rax = v7624;

    // 0x1815cd44a: add rax, qword ptr [rbp - 8]
    rax = v7626;

    // 0x1815cd455: mov rax, qword ptr [rbp - 0xa0]
    rax = v6564;

    // 0x1815cd461: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6585;

    // 0x1815cd468: add rcx, rax
    rcx = v7659;

    // 0x1815cd472: mov rax, qword ptr [rbp - 0x88]
    rax = v6606;

    // 0x1815cd479: add rax, qword ptr [rbp - 0x100]
    rax = t159;

    // 0x1815cd487: add rdx, qword ptr [rbp - 0x118]
    rdx = v2794;

    // 0x1815cd492: add rdx, qword ptr [rbp - 0x68]
    rdx = v7709;

    // 0x1815cd496: add rdx, qword ptr [rbp - 0x60]
    rdx = v7717;

    // 0x1815cd49a: add rdx, qword ptr [rbp - 0x50]
    rdx = v7725;

    // 0x1815cd49e: add rdx, qword ptr [rbp - 0xb0]
    rdx = v7733;

    // 0x1815cd4a5: add rdx, qword ptr [rbp - 0xa8]
    rdx = v7741;

    // 0x1815cd4bd: mov r12, r15
    r12 = v7406;

    // 0x1815cd4c7: pop rbp
    rbp = v2057;

    // 0x1803a68bf: mov rsp, r12
    rsp = v7775;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6221;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7328;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7387;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7491;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7540;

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
    rax = v7589;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18001cf14: mov rsi, rdx
    rsi = v7819;

    // 0x18001cf17: mov r13, rcx
    r13 = v7817;

    // 0x18001cf1a: movabs rdi, 0x936835520c2e6ab8
    rdi = 0x936835520c2e6ab8;

    // 0x18001cf24: movabs r12, 0x2679a4362cda93e6
    r12 = 0x2679a4362cda93e6;

    // 0x18001cf2e: movabs rbp, 0x11bb78399ad7f839
    rbp = 0x11bb78399ad7f839;

    // 0x18001cf42: imul rdx, rax
    rdx = t160;

    // 0x18001cf46: mov rbx, rdx
    rbx = v7997;

    // 0x18001cf49: shr rbx, 0x20
    rbx = t161;

    // 0x18001cf4d: mov rcx, rdx
    rcx = v7997;

    // 0x18001cf50: shr rcx, 0x3c
    rcx = t162;

    // 0x18001cf54: shr rbx, cl
    rbx = t163;

    // 0x18001cf57: xor rbx, rdx
    rbx = t164;

    // 0x18001cf5a: imul rbx, rax
    rbx = t165;

    // 0x18001cf5e: xor rbx, rsi
    rbx = t166;

    // 0x18001cf6b: imul rax, rbx
    rax = t167;

    // 0x18001cf79: xor rdx, rsi
    rdx = t168;

    // 0x18001cf7c: xor rdx, rax
    rdx = t169;

    // 0x18001cf89: imul rax, rbx
    rax = t170;

    // 0x18001cf94: sub r8, rax
    r8 = t171;

    // 0x18001cf97: lea rcx, [r13 + 0x1b8]
    rcx = t172;

    // 0x18001cf9e: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee7f = t180;
    *(uint8_t*)0x7fff001fee7e = t181;
    *(uint8_t*)0x7fff001fee7d = t182;
    *(uint8_t*)0x7fff001fee7c = t183;
    *(uint8_t*)0x7fff001fee7b = t184;
    *(uint8_t*)0x7fff001fee7a = t185;
    *(uint8_t*)0x7fff001fee79 = t186;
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
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001feebf = t194;
    *(uint8_t*)0x7fff001feebe = t195;
    *(uint8_t*)0x7fff001feebd = t196;
    *(uint8_t*)0x7fff001feebc = t197;
    *(uint8_t*)0x7fff001feebb = t198;
    *(uint8_t*)0x7fff001feeba = t199;
    *(uint8_t*)0x7fff001feeb9 = t200;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t201;
    *(uint8_t*)0x7fff001feec6 = t202;
    *(uint8_t*)0x7fff001feec5 = t203;
    *(uint8_t*)0x7fff001feec4 = t204;
    *(uint8_t*)0x7fff001feec3 = t205;
    *(uint8_t*)0x7fff001feec2 = t206;
    *(uint8_t*)0x7fff001feec1 = t207;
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
    *(uint8_t*)0x7fff001feee7 = t208;
    *(uint8_t*)0x7fff001feee6 = t209;
    *(uint8_t*)0x7fff001feee5 = t210;
    *(uint8_t*)0x7fff001feee4 = t211;
    *(uint8_t*)0x7fff001feee3 = t212;
    *(uint8_t*)0x7fff001feee2 = t213;
    *(uint8_t*)0x7fff001feee1 = t214;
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
    *(uint8_t*)0x7fff001feeff = t215;
    *(uint8_t*)0x7fff001feefe = t216;
    *(uint8_t*)0x7fff001feefd = t217;
    *(uint8_t*)0x7fff001feefc = t218;
    *(uint8_t*)0x7fff001feefb = t219;
    *(uint8_t*)0x7fff001feefa = t220;
    *(uint8_t*)0x7fff001feef9 = t221;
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
    *(uint8_t*)0x7fff001fef0f = t222;
    *(uint8_t*)0x7fff001fef0e = t223;
    *(uint8_t*)0x7fff001fef0d = t224;
    *(uint8_t*)0x7fff001fef0c = t225;
    *(uint8_t*)0x7fff001fef0b = t226;
    *(uint8_t*)0x7fff001fef0a = t227;
    *(uint8_t*)0x7fff001fef09 = t228;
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
    *(uint8_t*)0x7fff001fef37 = t229;
    *(uint8_t*)0x7fff001fef36 = t230;
    *(uint8_t*)0x7fff001fef35 = t231;
    *(uint8_t*)0x7fff001fef34 = t232;
    *(uint8_t*)0x7fff001fef33 = t233;
    *(uint8_t*)0x7fff001fef32 = t234;
    *(uint8_t*)0x7fff001fef31 = t235;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t243;
    *(uint8_t*)0x7fff001fef7e = t244;
    *(uint8_t*)0x7fff001fef7d = t245;
    *(uint8_t*)0x7fff001fef7c = t246;
    *(uint8_t*)0x7fff001fef7b = t247;
    *(uint8_t*)0x7fff001fef7a = t248;
    *(uint8_t*)0x7fff001fef79 = t249;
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
    *(uint8_t*)0x7fff001fefbf = t250;
    *(uint8_t*)0x7fff001fefbe = t251;
    *(uint8_t*)0x7fff001fefbd = t252;
    *(uint8_t*)0x7fff001fefbc = t253;
    *(uint8_t*)0x7fff001fefbb = t254;
    *(uint8_t*)0x7fff001fefba = t255;
    *(uint8_t*)0x7fff001fefb9 = t256;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c55bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b93c28: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b93c39: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815cc4e4: push rbp
    *(uint8_t*)0x7fff001fee37 = t250;
    *(uint8_t*)0x7fff001fee36 = t251;
    *(uint8_t*)0x7fff001fee35 = t252;
    *(uint8_t*)0x7fff001fee34 = t253;
    *(uint8_t*)0x7fff001fee33 = t254;
    *(uint8_t*)0x7fff001fee32 = t255;
    *(uint8_t*)0x7fff001fee31 = t256;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815cc4f7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v2794;

    // 0x1815cc539: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc6a8daec367881c8;

    // 0x1815cc53f: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1815cc54e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf9b997858fac1aa0;

    // 0x1815cc565: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf9b997858fac1a9f;

    // 0x1815cc5a2: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v2964;

    // 0x1815cc66d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa97865319ea63712;

    // 0x1815cc6af: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3225;

    // 0x1815cc6de: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3340;

    // 0x1815cc725: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3422;

    // 0x1815cc736: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t257;
    *(uint8_t*)0x7fff001fedbe = t258;
    *(uint8_t*)0x7fff001fedbd = t259;
    *(uint8_t*)0x7fff001fedbc = t260;
    *(uint8_t*)0x7fff001fedbb = t261;
    *(uint8_t*)0x7fff001fedba = t262;
    *(uint8_t*)0x7fff001fedb9 = t263;
    *(uint64_t*)0x7fff001fedb8 = v3444;

    // 0x1815cc747: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3265;

    // 0x1815cc752: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3484;

    // 0x1815cc75c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3499;

    // 0x1815cc766: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3520;

    // 0x1815cc774: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t264;
    *(uint8_t*)0x7fff001fedde = t265;
    *(uint8_t*)0x7fff001feddd = t266;
    *(uint8_t*)0x7fff001feddc = t267;
    *(uint8_t*)0x7fff001feddb = t268;
    *(uint8_t*)0x7fff001fedda = t269;
    *(uint8_t*)0x7fff001fedd9 = t270;
    *(uint64_t*)0x7fff001fedd8 = v3541;

    // 0x1815cc77b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3560;

    // 0x1815cc797: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1815cc79e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t271;
    *(uint8_t*)0x7fff001fed26 = t272;
    *(uint8_t*)0x7fff001fed25 = t273;
    *(uint8_t*)0x7fff001fed24 = t274;
    *(uint8_t*)0x7fff001fed23 = t275;
    *(uint8_t*)0x7fff001fed22 = t276;
    *(uint8_t*)0x7fff001fed21 = t277;
    *(uint64_t*)0x7fff001fed20 = v3579;

    // 0x1815cc7cb: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3646;

    // 0x1815cc818: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3735;

    // 0x1815cc839: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3661;

    // 0x1815cc86c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815cc873: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3852;

    // 0x1815cc888: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3869;

    // 0x1815cc97d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t278;
    *(uint8_t*)0x7fff001fede6 = t279;
    *(uint8_t*)0x7fff001fede5 = t280;
    *(uint8_t*)0x7fff001fede4 = t281;
    *(uint8_t*)0x7fff001fede3 = t282;
    *(uint8_t*)0x7fff001fede2 = t283;
    *(uint8_t*)0x7fff001fede1 = t284;
    *(uint64_t*)0x7fff001fede0 = v3969;

    // 0x1815cc9c9: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4258;

    // 0x1815cca10: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4341;

    // 0x1815cca1e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t285;
    *(uint8_t*)0x7fff001fed36 = t286;
    *(uint8_t*)0x7fff001fed35 = t287;
    *(uint8_t*)0x7fff001fed34 = t288;
    *(uint8_t*)0x7fff001fed33 = t289;
    *(uint8_t*)0x7fff001fed32 = t290;
    *(uint8_t*)0x7fff001fed31 = t291;
    *(uint64_t*)0x7fff001fed30 = v4370;

    // 0x1815ccaef: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t292;
    *(uint8_t*)0x7fff001fee1e = t293;
    *(uint8_t*)0x7fff001fee1d = t294;
    *(uint8_t*)0x7fff001fee1c = t295;
    *(uint8_t*)0x7fff001fee1b = t296;
    *(uint8_t*)0x7fff001fee1a = t297;
    *(uint8_t*)0x7fff001fee19 = t298;
    *(uint64_t*)0x7fff001fee18 = v3440;

    // 0x1815ccb35: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4703;

    // 0x1815ccb40: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4716;

    // 0x1815ccb48: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4729;

    // 0x1815ccb60: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4752;

    // 0x1815ccbb5: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4883;

    // 0x1815ccbef: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v4907;

    // 0x1815ccc09: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ccc11: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ccc3e: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ccc47: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ccc5c: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ccd71: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbb869cf460cb9527;

    // 0x1815ccd81: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5501;

    // 0x1815ccdb4: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xdb;
    *(uint8_t*)0x7fff001fed3e = 0xeb;
    *(uint8_t*)0x7fff001fed3d = 0x2f;
    *(uint8_t*)0x7fff001fed3c = 0xf0;
    *(uint8_t*)0x7fff001fed3b = 0xa;
    *(uint8_t*)0x7fff001fed3a = 0x6c;
    *(uint8_t*)0x7fff001fed39 = 0x4f;
    *(uint64_t*)0x7fff001fed38 = v5568;

    // 0x1815ccde3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xe1;
    *(uint8_t*)0x7fff001fedee = 0x51;
    *(uint8_t*)0x7fff001feded = 0x9f;
    *(uint8_t*)0x7fff001fedec = 0x2e;
    *(uint8_t*)0x7fff001fedeb = 0x42;
    *(uint8_t*)0x7fff001fedea = 0xeb;
    *(uint8_t*)0x7fff001fede9 = 0x9e;
    *(uint64_t*)0x7fff001fede8 = v5626;

    // 0x1815cce08: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xf8;
    *(uint8_t*)0x7fff001fee0e = 0x94;
    *(uint8_t*)0x7fff001fee0d = 0xbd;
    *(uint8_t*)0x7fff001fee0c = 0x1d;
    *(uint8_t*)0x7fff001fee0b = 0x3e;
    *(uint8_t*)0x7fff001fee0a = 0xf8;
    *(uint8_t*)0x7fff001fee09 = 0xc5;
    *(uint64_t*)0x7fff001fee08 = v5685;

    // 0x1815cce20: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5712;

    // 0x1815cce48: mov ebx, edx
    *(bytes<0>*)<sym> = t299;

    // 0x1815cce50: and ebx, r9d
    *(bytes<0>*)<sym> = t300;

    // 0x1815cce5a: lea r10d, [r8 + rdx]
    *(bytes<0>*)<sym> = t301;

    // 0x1815cce5e: and r10d, r9d
    *(bytes<0>*)<sym> = t302;

    // 0x1815cce61: lea esi, [rdx + r8]
    *(bytes<0>*)<sym> = t303;

    // 0x1815cce65: add esi, 8
    *(bytes<0>*)<sym> = t304;

    // 0x1815cce68: and esi, r9d
    *(bytes<0>*)<sym> = t305;

    // 0x1815cce72: mov r12d, eax
    *(bytes<0>*)<sym> = t306;

    // 0x1815cce75: and r12d, r9d
    *(bytes<0>*)<sym> = t307;

    // 0x1815cce82: cmp ebx, r10d
    *(bytes<0>*)<sym> = t308;

    // 0x1815cce89: add r14d, r11d
    *(bytes<0>*)<sym> = t309;

    // 0x1815cce8c: lea ebx, [r14 + rax]
    *(bytes<0>*)<sym> = t310;

    // 0x1815cce90: and ebx, r9d
    *(bytes<0>*)<sym> = t311;

    // 0x1815cce93: cmp esi, r10d
    *(bytes<0>*)<sym> = t312;

    // 0x1815cce96: adc eax, r14d
    *(bytes<0>*)<sym> = t313;

    // 0x1815cce99: and r9d, eax
    *(bytes<0>*)<sym> = t314;

    // 0x1815cceab: cmp r9d, ebx
    *(bytes<0>*)<sym> = t315;

    // 0x1815cceb4: cmp r12d, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x1815ccebe: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t317;
    *(uint8_t*)0x7fff001fedde = t318;
    *(uint8_t*)0x7fff001feddd = t319;
    *(uint8_t*)0x7fff001feddc = t320;
    *(uint8_t*)0x7fff001feddb = t321;
    *(uint8_t*)0x7fff001fedda = t322;
    *(uint8_t*)0x7fff001fedd9 = t323;
    *(uint64_t*)0x7fff001fedd8 = v5956;

    // 0x1815ccee4: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t324;

    // 0x1815cceef: and r8d, r11d
    *(bytes<0>*)<sym> = t325;

    // 0x1815ccef2: or r8d, eax
    *(bytes<0>*)<sym> = t326;

    // 0x1815ccef5: add r8d, edx
    *(bytes<0>*)<sym> = t327;

    // 0x1815ccf9e: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = 0xf8;
    *(uint8_t*)0x7fff001fee46 = 0x94;
    *(uint8_t*)0x7fff001fee45 = 0xbd;
    *(uint8_t*)0x7fff001fee44 = 0x1d;
    *(uint8_t*)0x7fff001fee43 = 0x3e;
    *(uint8_t*)0x7fff001fee42 = 0xf8;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v6229;

    // 0x1815ccfa1: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t328;
    *(uint8_t*)0x7fff001feebe = t329;
    *(uint8_t*)0x7fff001feebd = t330;
    *(uint8_t*)0x7fff001feebc = t331;
    *(uint8_t*)0x7fff001feebb = t332;
    *(uint8_t*)0x7fff001feeba = t333;
    *(uint8_t*)0x7fff001feeb9 = t334;
    *(uint64_t*)0x7fff001feeb8 = v6221;

    // 0x1815cd043: and r9d, edx
    *(bytes<0>*)<sym> = t335;

    // 0x1815cd05e: cmp rcx, rsi
    *(bytes<0>*)<sym> = t336;

    // 0x1815cd061: adc edi, r8d
    *(bytes<0>*)<sym> = t337;

    // 0x1815cd067: cmp rcx, rax
    *(bytes<0>*)<sym> = t338;

    // 0x1815cd06a: sbb edi, r9d
    *(bytes<0>*)<sym> = t339;

    // 0x1815cd074: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t340;
    *(uint8_t*)0x7fff001fed9e = t341;
    *(uint8_t*)0x7fff001fed9d = t342;
    *(uint8_t*)0x7fff001fed9c = t343;
    *(uint8_t*)0x7fff001fed9b = t344;
    *(uint8_t*)0x7fff001fed9a = t345;
    *(uint8_t*)0x7fff001fed99 = t346;
    *(uint64_t*)0x7fff001fed98 = v6518;

    // 0x1815cd0ab: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x43;
    *(uint8_t*)0x7fff001fed96 = 0x4c;
    *(uint8_t*)0x7fff001fed95 = 0x45;
    *(uint8_t*)0x7fff001fed94 = 0xca;
    *(uint8_t*)0x7fff001fed93 = 0xef;
    *(uint8_t*)0x7fff001fed92 = 0xcc;
    *(uint8_t*)0x7fff001fed91 = 0xf2;
    *(uint64_t*)0x7fff001fed90 = v6564;

    // 0x1815cd0bf: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x45;
    *(uint8_t*)0x7fff001feda6 = 0x6e;
    *(uint8_t*)0x7fff001feda5 = 0xa2;
    *(uint8_t*)0x7fff001feda4 = 0xeb;
    *(uint8_t*)0x7fff001feda3 = 0x80;
    *(uint8_t*)0x7fff001feda2 = 0x83;
    *(uint8_t*)0x7fff001feda1 = 0xeb;
    *(uint64_t*)0x7fff001feda0 = v6585;

    // 0x1815cd0d3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xe0;
    *(uint8_t*)0x7fff001fedae = 0xee;
    *(uint8_t*)0x7fff001fedad = 0x2d;
    *(uint8_t*)0x7fff001fedac = 0x6e;
    *(uint8_t*)0x7fff001fedab = 0x9f;
    *(uint8_t*)0x7fff001fedaa = 0x51;
    *(uint8_t*)0x7fff001feda9 = 0x37;
    *(uint64_t*)0x7fff001feda8 = v6606;

    // 0x1815cd0fb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6651;

    // 0x1815cd11b: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5975;

    // 0x1815cd151: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6766;

    // 0x1815cd178: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6801;

    // 0x1815cd184: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6818;

    // 0x1815cd1d3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6891;

    // 0x1815cd1fa: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x57;
    *(uint8_t*)0x7fff001fedc6 = 0xe0;
    *(uint8_t*)0x7fff001fedc5 = 0x36;
    *(uint8_t*)0x7fff001fedc4 = 0xd5;
    *(uint8_t*)0x7fff001fedc3 = 0xea;
    *(uint8_t*)0x7fff001fedc2 = 0x9c;
    *(uint8_t*)0x7fff001fedc1 = 0x17;
    *(uint64_t*)0x7fff001fedc0 = v6922;

    // 0x1815cd212: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6955;

    // 0x1815cd22d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6990;

    // 0x1815cd245: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7023;

    // 0x1815cd25d: or qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7049;

    // 0x1815cd27c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7090;

    // 0x1815cd29b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7129;

    // 0x1815cd319: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7252;

    // 0x1815cd321: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7267;

    // 0x1815cd358: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t347;
    *(uint8_t*)0x7fff001feec6 = t348;
    *(uint8_t*)0x7fff001feec5 = t349;
    *(uint8_t*)0x7fff001feec4 = t350;
    *(uint8_t*)0x7fff001feec3 = t351;
    *(uint8_t*)0x7fff001feec2 = t352;
    *(uint8_t*)0x7fff001feec1 = t353;
    *(uint64_t*)0x7fff001feec0 = v7328;

    // 0x1815cd376: mov qword ptr [r10 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t354;
    *(uint8_t*)0x7fff001feee6 = t355;
    *(uint8_t*)0x7fff001feee5 = t356;
    *(uint8_t*)0x7fff001feee4 = t357;
    *(uint8_t*)0x7fff001feee3 = t358;
    *(uint8_t*)0x7fff001feee2 = t359;
    *(uint8_t*)0x7fff001feee1 = t360;
    *(uint64_t*)0x7fff001feee0 = v7387;

    // 0x1815cd3e4: mov qword ptr [r15 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7491;

    // 0x1815cd40b: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7540;

    // 0x1815cd42e: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7589;

    // 0x1815cd44e: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7634;

    // 0x1815cd46b: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7661;

    // 0x1815cd480: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t361;
    *(uint8_t*)0x7fff001fefee = t362;
    *(uint8_t*)0x7fff001fefed = t363;
    *(uint8_t*)0x7fff001fefec = t364;
    *(uint8_t*)0x7fff001fefeb = t365;
    *(uint8_t*)0x7fff001fefea = t366;
    *(uint8_t*)0x7fff001fefe9 = t367;
    *(uint64_t*)0x7fff001fefe8 = v7682;

    // 0x1803a68c2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1803a68c7;

    // 0x1803a68cf: call 0x18001cf04
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1803a68d4;

    // 0x18001cf04: push r15
    *(uint8_t*)0x7fff001feff7 = t368;
    *(uint8_t*)0x7fff001feff6 = t369;
    *(uint8_t*)0x7fff001feff5 = t370;
    *(uint8_t*)0x7fff001feff4 = t371;
    *(uint8_t*)0x7fff001feff3 = t372;
    *(uint8_t*)0x7fff001feff2 = t373;
    *(uint8_t*)0x7fff001feff1 = t374;
    *(uint64_t*)0x7fff001feff0 = v7825;

    // 0x18001cf06: push r14
    *(uint8_t*)0x7fff001fefef = t375;
    *(uint8_t*)0x7fff001fefee = t376;
    *(uint8_t*)0x7fff001fefed = t377;
    *(uint8_t*)0x7fff001fefec = t378;
    *(uint8_t*)0x7fff001fefeb = t379;
    *(uint8_t*)0x7fff001fefea = t380;
    *(uint8_t*)0x7fff001fefe9 = t381;
    *(uint64_t*)0x7fff001fefe8 = v7829;

    // 0x18001cf08: push r13
    *(uint8_t*)0x7fff001fefe7 = t382;
    *(uint8_t*)0x7fff001fefe6 = t383;
    *(uint8_t*)0x7fff001fefe5 = t384;
    *(uint8_t*)0x7fff001fefe4 = t385;
    *(uint8_t*)0x7fff001fefe3 = t386;
    *(uint8_t*)0x7fff001fefe2 = t387;
    *(uint8_t*)0x7fff001fefe1 = t388;
    *(uint64_t*)0x7fff001fefe0 = v7849;

    // 0x18001cf0a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7839;

    // 0x18001cf0c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t389;
    *(uint8_t*)0x7fff001fefd6 = t390;
    *(uint8_t*)0x7fff001fefd5 = t391;
    *(uint8_t*)0x7fff001fefd4 = t392;
    *(uint8_t*)0x7fff001fefd3 = t393;
    *(uint8_t*)0x7fff001fefd2 = t394;
    *(uint8_t*)0x7fff001fefd1 = t395;
    *(uint64_t*)0x7fff001fefd0 = v7845;

    // 0x18001cf0d: push rdi
    *(uint8_t*)0x7fff001fefcf = t396;
    *(uint8_t*)0x7fff001fefce = t397;
    *(uint8_t*)0x7fff001fefcd = t398;
    *(uint8_t*)0x7fff001fefcc = t399;
    *(uint8_t*)0x7fff001fefcb = t400;
    *(uint8_t*)0x7fff001fefca = t401;
    *(uint8_t*)0x7fff001fefc9 = t402;
    *(uint64_t*)0x7fff001fefc8 = v7803;

    // 0x18001cf0e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t403;
    *(uint8_t*)0x7fff001fefc6 = t404;
    *(uint8_t*)0x7fff001fefc5 = t405;
    *(uint8_t*)0x7fff001fefc4 = t406;
    *(uint8_t*)0x7fff001fefc3 = t407;
    *(uint8_t*)0x7fff001fefc2 = t408;
    *(uint8_t*)0x7fff001fefc1 = t409;
    *(uint64_t*)0x7fff001fefc0 = v7859;

    // 0x18001cf0f: push rbx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7837;

    // 0x18001cf9e: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x1;
    *(uint8_t*)0x7fff001fef69 = 0xcf;
    *(uint64_t*)0x7fff001fef68 = 0x18001cfa1;

    // 0xd6af65760e4499fe: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t410;
    *(uint8_t*)0x8a93b62d20c88686 = t410;

    // 0xd6af65760e449a00: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t411;
    *(uint8_t*)0x8a93b62d20c88686 = t411;

    // 0xd6af65760e449a02: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t412;
    *(uint8_t*)0x8a93b62d20c88686 = t412;

    // 0xd6af65760e449a04: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t413;
    *(uint8_t*)0x8a93b62d20c88686 = t413;

    // 0xd6af65760e449a06: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t414;
    *(uint8_t*)0x8a93b62d20c88686 = t414;

    // 0xd6af65760e449a08: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t415;
    *(uint8_t*)0x8a93b62d20c88686 = t415;

    // 0xd6af65760e449a0a: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t416;
    *(uint8_t*)0x8a93b62d20c88686 = t416;

    // 0xd6af65760e449a0c: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t417;
    *(uint8_t*)0x8a93b62d20c88686 = t417;

    // 0xd6af65760e449a0e: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t418;
    *(uint8_t*)0x8a93b62d20c88686 = t418;

    // 0xd6af65760e449a10: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t419;
    *(uint8_t*)0x8a93b62d20c88686 = t419;

    // 0xd6af65760e449a12: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t420;
    *(uint8_t*)0x8a93b62d20c88686 = t420;

    // 0xd6af65760e449a14: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t421;
    *(uint8_t*)0x8a93b62d20c88686 = t421;

    // 0xd6af65760e449a16: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t422;
    *(uint8_t*)0x8a93b62d20c88686 = t422;

    // 0xd6af65760e449a18: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t423;
    *(uint8_t*)0x8a93b62d20c88686 = t423;

    // 0xd6af65760e449a1a: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t424;
    *(uint8_t*)0x8a93b62d20c88686 = t424;

    // 0xd6af65760e449a1c: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t425;
    *(uint8_t*)0x8a93b62d20c88686 = t425;

    // 0xd6af65760e449a1e: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t426;
    *(uint8_t*)0x8a93b62d20c88686 = t426;

    // 0xd6af65760e449a20: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t427;
    *(uint8_t*)0x8a93b62d20c88686 = t427;

    // 0xd6af65760e449a22: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t428;
    *(uint8_t*)0x8a93b62d20c88686 = t428;

    // 0xd6af65760e449a24: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t429;
    *(uint8_t*)0x8a93b62d20c88686 = t429;

    // 0xd6af65760e449a26: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t430;
    *(uint8_t*)0x8a93b62d20c88686 = t430;

    // 0xd6af65760e449a28: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t431;
    *(uint8_t*)0x8a93b62d20c88686 = t431;

    // 0xd6af65760e449a2a: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t432;
    *(uint8_t*)0x8a93b62d20c88686 = t432;

    // 0xd6af65760e449a2c: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t433;
    *(uint8_t*)0x8a93b62d20c88686 = t433;

    // 0xd6af65760e449a2e: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t434;
    *(uint8_t*)0x8a93b62d20c88686 = t434;

    // 0xd6af65760e449a30: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t435;
    *(uint8_t*)0x8a93b62d20c88686 = t435;

    // 0xd6af65760e449a32: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t436;
    *(uint8_t*)0x8a93b62d20c88686 = t436;

    // 0xd6af65760e449a34: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t437;
    *(uint8_t*)0x8a93b62d20c88686 = t437;

    // 0xd6af65760e449a36: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t438;
    *(uint8_t*)0x8a93b62d20c88686 = t438;

    // 0xd6af65760e449a38: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t439;
    *(uint8_t*)0x8a93b62d20c88686 = t439;

    // 0xd6af65760e449a3a: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t440;
    *(uint8_t*)0x8a93b62d20c88686 = t440;

    // 0xd6af65760e449a3c: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t441;
    *(uint8_t*)0x8a93b62d20c88686 = t441;

    // 0xd6af65760e449a3e: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t442;
    *(uint8_t*)0x8a93b62d20c88686 = t442;

    // 0xd6af65760e449a40: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t443;
    *(uint8_t*)0x8a93b62d20c88686 = t443;

    // 0xd6af65760e449a42: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t444;
    *(uint8_t*)0x8a93b62d20c88686 = t444;

    // 0xd6af65760e449a44: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t445;
    *(uint8_t*)0x8a93b62d20c88686 = t445;

    // 0xd6af65760e449a46: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t446;
    *(uint8_t*)0x8a93b62d20c88686 = t446;

    // 0xd6af65760e449a48: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t447;
    *(uint8_t*)0x8a93b62d20c88686 = t447;

    // 0xd6af65760e449a4a: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t448;
    *(uint8_t*)0x8a93b62d20c88686 = t448;

    // 0xd6af65760e449a4c: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t449;
    *(uint8_t*)0x8a93b62d20c88686 = t449;

    // 0xd6af65760e449a4e: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t450;
    *(uint8_t*)0x8a93b62d20c88686 = t450;

    // 0xd6af65760e449a50: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t451;
    *(uint8_t*)0x8a93b62d20c88686 = t451;

    // 0xd6af65760e449a52: add byte ptr [rax], al
    *(uint8_t*)0x8a93b62d20c88686 = t452;
    *(uint8_t*)0x8a93b62d20c88686 = t452;
```

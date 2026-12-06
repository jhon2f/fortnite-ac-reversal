# Devirtualized pseudocode — chain bdll_1803e5cdf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e5cdf` |
| seed | `0x7b7f5b0da5715519` |
| insns_emulated | `3301` |
| expected_insns | `599` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xca4c469eea28b804` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 600 |
| raw mem_writes | 6323 |
| stmts after lifting | 1797 |
| constant-only writes before fold | 986 |
| constant-only writes after fold  | 986 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 493 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xe9c7dda4
   rdx = 0x7fff001fedc0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fed98
   rip = 0xca4c469eea28b806
```

## CSE common sub-expressions

```
    t1 = (v3573 ^ v3571)
    t2 = (v3575 * v3571)
    t3 = (v3586 >> 0x3c)
    t4 = (v3595 >> 0x20)
    t5 = (v3597 >> (zext<64>(extract<7:0>(v3588)) & 0x3f))
    t6 = (v3613 ^ v3611)
    t7 = (v3615 * v3611)
    t8 = (v3626 >> 0x3c)
    t9 = (v3635 >> 0x20)
   t10 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t11 = (v3604 ^ v3582)
   t12 = (v3651 * v3571)
   t13 = (v3644 ^ v3622)
   t14 = (v3662 * v3611)
   t15 = (v3669 ^ v3658)
   t16 = (v3680 ^ v3673)
   t17 = (v3691 ^ v3689)
   t18 = (v3693 * v3689)
   t19 = (v3704 >> 0x3c)
   t20 = (v3713 >> 0x20)
   t21 = (v3715 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t22 = (v3722 ^ v3700)
   t23 = (v3729 * v3689)
   t24 = (v3736 ^ v3658)
   t25 = (v3747 ^ v3740)
   t26 = (v3749 | v3682)
   t27 = concat(extract<63:8>(v3740), ((v3795 == 1) ? 0x1 : 0x0))
   t28 = (v3801 ^ v3799)
   t29 = (v3816 * v3799)
   t30 = (v3827 >> 0x3c)
   t31 = (v3836 >> 0x20)
   t32 = (v3838 >> (zext<64>(extract<7:0>(v3829)) & 0x3f))
   t33 = (v3845 ^ v3823)
   t34 = (v3999 * v3799)
   t35 = concat(0x0, (0x1 & ((v3795 == 1) ? 0x1 : 0x0)))
   t36 = (v4006 ^ v3658)
   t37 = concat(0x0, ((v4032 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4039)
   t39 = zext<?>(v4042)
   t40 = (v4065 ^ v4063)
   t41 = (v4067 * v4063)
   t42 = (v4078 >> 0x3c)
   t43 = (v4087 >> 0x20)
   t44 = (v4089 >> (zext<64>(extract<7:0>(v4080)) & 0x3f))
   t45 = (v4096 ^ v4074)
   t46 = (v4103 * v4063)
   t47 = (v4110 ^ v3658)
   t48 = (v4114 - v4132)
   t49 = (v4148 + v4140)
   t50 = (v4150 * v4050)
   t51 = (v4225 - v4179)
   t52 = (v4629 - v4179)
   t53 = (v4653 + v4645)
   t54 = (v4665 + v4179)
   t55 = (v4689 + v4681)
   t56 = (v4175 - v4744)
   t57 = (v4810 ^ v4818)
   t58 = (v4827 - v4820)
   t59 = (v4858 - v4820)
   t60 = (v4881 + v4873)
   t61 = (v4893 - v4891)
   t62 = (v4903 + v4895)
   t63 = (v4905 * v4913)
   t64 = (v4930 - v4915)
   t65 = (v4938 - v4663)
   t66 = (v4954 + v4946)
   t67 = (v5013 * v4913)
   t68 = (v5005 - v5021)
   t69 = (v5033 + v5025)
   t70 = (v5043 - v3569)
   t71 = (v5059 - v3956)
   t72 = (v5086 - v4818)
   t73 = (v5139 + v5153)
   t74 = (v5143 - v5153)
   t75 = (v5165 * v5132)
   t76 = (v5173 + v5157)
   t77 = (v5215 - v5217)
   t78 = (v5207 ^ v5084)
   t79 = (v5235 - v5217)
   t80 = (v5250 + v5276)
   t81 = (v5274 - v5276)
   t82 = (v5288 * v5132)
   t83 = (v5296 + v5280)
   t84 = (v5365 - v5373)
   t85 = (v5385 * v5132)
   t86 = (v5393 + v5377)
   t87 = (v5437 - v5337)
   t88 = (v5416 - v5337)
   t89 = (v5471 + v5467)
   t90 = (v5473 - v5467)
   t91 = (v5489 * v5132)
   t92 = (v5497 + v5481)
   t93 = (v5564 + v4915)
   t94 = (v5582 + v5580)
   t95 = (v5694 + v5021)
   t96 = (v5718 + v5710)
   t97 = (v5720 + v4714)
   t98 = (v5914 * v5912)
   t99 = (v5920 >> 0x20)
  t100 = (v5929 >> 0x3c)
  t101 = (v5922 >> (zext<64>(extract<7:0>(v5931)) & 0x3f))
  t102 = zext<?>(v5945)
  t103 = (v5938 ^ v5916)
  t104 = (v5950 * v5912)
  t105 = (v5957 ^ v5910)
  t106 = (v5968 * v5961)
  t107 = (v5974 ^ v5910)
  t108 = (v5976 ^ v5970)
  t109 = zext<?>(v5990)
  t110 = zext<?>(v5995)
  t111 = (v6003 * v5961)
  t112 = (v6009 - v6005)
  t113 = extract<63:56>(v2059)
  t114 = extract<55:48>(v2059)
  t115 = extract<47:40>(v2059)
  t116 = extract<39:32>(v2059)
  t117 = extract<31:24>(v2059)
  t118 = extract<23:16>(v2059)
  t119 = extract<15:8>(v2059)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2056)
  t128 = extract<55:48>(v2056)
  t129 = extract<47:40>(v2056)
  t130 = extract<39:32>(v2056)
  t131 = extract<31:24>(v2056)
  t132 = extract<23:16>(v2056)
  t133 = extract<15:8>(v2056)
  t134 = extract<63:56>(v2048)
  t135 = extract<55:48>(v2048)
  t136 = extract<47:40>(v2048)
  t137 = extract<39:32>(v2048)
  t138 = extract<31:24>(v2048)
  t139 = extract<23:16>(v2048)
  t140 = extract<15:8>(v2048)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v2055)
  t149 = extract<55:48>(v2055)
  t150 = extract<47:40>(v2055)
  t151 = extract<39:32>(v2055)
  t152 = extract<31:24>(v2055)
  t153 = extract<23:16>(v2055)
  t154 = extract<15:8>(v2055)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2247)
  t170 = extract<55:48>(v2247)
  t171 = extract<47:40>(v2247)
  t172 = extract<39:32>(v2247)
  t173 = extract<31:24>(v2247)
  t174 = extract<23:16>(v2247)
  t175 = extract<15:8>(v2247)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2057)
  t191 = extract<55:48>(v2057)
  t192 = extract<47:40>(v2057)
  t193 = extract<39:32>(v2057)
  t194 = extract<31:24>(v2057)
  t195 = extract<23:16>(v2057)
  t196 = extract<15:8>(v2057)
  t197 = extract<63:56>(v3569)
  t198 = extract<55:48>(v3569)
  t199 = extract<47:40>(v3569)
  t200 = extract<39:32>(v3569)
  t201 = extract<31:24>(v3569)
  t202 = extract<23:16>(v3569)
  t203 = extract<15:8>(v3569)
  t204 = extract<63:56>(v3865)
  t205 = extract<55:48>(v3865)
  t206 = extract<47:40>(v3865)
  t207 = extract<39:32>(v3865)
  t208 = extract<31:24>(v3865)
  t209 = extract<23:16>(v3865)
  t210 = extract<15:8>(v3865)
  t211 = extract<63:56>(v3878)
  t212 = extract<55:48>(v3878)
  t213 = extract<47:40>(v3878)
  t214 = extract<39:32>(v3878)
  t215 = extract<31:24>(v3878)
  t216 = extract<23:16>(v3878)
  t217 = extract<15:8>(v3878)
  t218 = extract<63:56>(v3904)
  t219 = extract<55:48>(v3904)
  t220 = extract<47:40>(v3904)
  t221 = extract<39:32>(v3904)
  t222 = extract<31:24>(v3904)
  t223 = extract<23:16>(v3904)
  t224 = extract<15:8>(v3904)
  t225 = extract<63:56>(v3917)
  t226 = extract<55:48>(v3917)
  t227 = extract<47:40>(v3917)
  t228 = extract<39:32>(v3917)
  t229 = extract<31:24>(v3917)
  t230 = extract<23:16>(v3917)
  t231 = extract<15:8>(v3917)
  t232 = extract<63:56>(v3930)
  t233 = extract<55:48>(v3930)
  t234 = extract<47:40>(v3930)
  t235 = extract<39:32>(v3930)
  t236 = extract<31:24>(v3930)
  t237 = extract<23:16>(v3930)
  t238 = extract<15:8>(v3930)
  t239 = extract<63:56>(v3943)
  t240 = extract<55:48>(v3943)
  t241 = extract<47:40>(v3943)
  t242 = extract<39:32>(v3943)
  t243 = extract<31:24>(v3943)
  t244 = extract<23:16>(v3943)
  t245 = extract<15:8>(v3943)
  t246 = extract<63:56>(v3956)
  t247 = extract<55:48>(v3956)
  t248 = extract<47:40>(v3956)
  t249 = extract<39:32>(v3956)
  t250 = extract<31:24>(v3956)
  t251 = extract<23:16>(v3956)
  t252 = extract<15:8>(v3956)
  t253 = extract<63:56>(v3969)
  t254 = extract<55:48>(v3969)
  t255 = extract<47:40>(v3969)
  t256 = extract<39:32>(v3969)
  t257 = extract<31:24>(v3969)
  t258 = extract<23:16>(v3969)
  t259 = extract<15:8>(v3969)
  t260 = (v4017 - v4024)
  t261 = (0x1 & ((v3795 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v4038)
  t263 = (extract<31:0>(v4036) & v4039)
  t264 = extract<63:56>(v4043)
  t265 = extract<55:48>(v4043)
  t266 = extract<47:40>(v4043)
  t267 = extract<39:32>(v4043)
  t268 = extract<31:24>(v4042)
  t269 = extract<23:16>(v4042)
  t270 = extract<15:8>(v4042)
  t271 = extract<63:56>(v4114)
  t272 = extract<55:48>(v4114)
  t273 = extract<47:40>(v4114)
  t274 = extract<39:32>(v4114)
  t275 = extract<31:24>(v4114)
  t276 = extract<23:16>(v4114)
  t277 = extract<15:8>(v4114)
  t278 = extract<63:56>(v4714)
  t279 = extract<55:48>(v4714)
  t280 = extract<47:40>(v4714)
  t281 = extract<39:32>(v4714)
  t282 = extract<31:24>(v4714)
  t283 = extract<23:16>(v4714)
  t284 = extract<15:8>(v4714)
  t285 = extract<63:56>(v4778)
  t286 = extract<55:48>(v4778)
  t287 = extract<47:40>(v4778)
  t288 = extract<39:32>(v4778)
  t289 = extract<31:24>(v4778)
  t290 = extract<23:16>(v4778)
  t291 = extract<15:8>(v4778)
  t292 = extract<63:56>(v4829)
  t293 = extract<55:48>(v4829)
  t294 = extract<47:40>(v4829)
  t295 = extract<39:32>(v4829)
  t296 = extract<31:24>(v4829)
  t297 = extract<23:16>(v4829)
  t298 = extract<15:8>(v4829)
  t299 = extract<63:56>(v4915)
  t300 = extract<55:48>(v4915)
  t301 = extract<47:40>(v4915)
  t302 = extract<39:32>(v4915)
  t303 = extract<31:24>(v4915)
  t304 = extract<23:16>(v4915)
  t305 = extract<15:8>(v4915)
  t306 = extract<63:56>(v5177)
  t307 = extract<55:48>(v5177)
  t308 = extract<47:40>(v5177)
  t309 = extract<39:32>(v5177)
  t310 = extract<31:24>(v5177)
  t311 = extract<23:16>(v5177)
  t312 = extract<15:8>(v5177)
  t313 = extract<63:56>(v5300)
  t314 = extract<55:48>(v5300)
  t315 = extract<47:40>(v5300)
  t316 = extract<39:32>(v5300)
  t317 = extract<31:24>(v5300)
  t318 = extract<23:16>(v5300)
  t319 = extract<15:8>(v5300)
  t320 = extract<63:56>(v5397)
  t321 = extract<55:48>(v5397)
  t322 = extract<47:40>(v5397)
  t323 = extract<39:32>(v5397)
  t324 = extract<31:24>(v5397)
  t325 = extract<23:16>(v5397)
  t326 = extract<15:8>(v5397)
  t327 = extract<63:56>(v5418)
  t328 = extract<55:48>(v5418)
  t329 = extract<47:40>(v5418)
  t330 = extract<39:32>(v5418)
  t331 = extract<31:24>(v5418)
  t332 = extract<23:16>(v5418)
  t333 = extract<15:8>(v5418)
  t334 = extract<63:56>(v5501)
  t335 = extract<55:48>(v5501)
  t336 = extract<47:40>(v5501)
  t337 = extract<39:32>(v5501)
  t338 = extract<31:24>(v5501)
  t339 = extract<23:16>(v5501)
  t340 = extract<15:8>(v5501)
  t341 = extract<63:56>(v5522)
  t342 = extract<55:48>(v5522)
  t343 = extract<47:40>(v5522)
  t344 = extract<39:32>(v5522)
  t345 = extract<31:24>(v5522)
  t346 = extract<23:16>(v5522)
  t347 = extract<15:8>(v5522)
  t348 = extract<63:56>(v5541)
  t349 = extract<55:48>(v5541)
  t350 = extract<47:40>(v5541)
  t351 = extract<39:32>(v5541)
  t352 = extract<31:24>(v5541)
  t353 = extract<23:16>(v5541)
  t354 = extract<15:8>(v5541)
  t355 = extract<63:56>(v5592)
  t356 = extract<55:48>(v5592)
  t357 = extract<47:40>(v5592)
  t358 = extract<39:32>(v5592)
  t359 = extract<31:24>(v5592)
  t360 = extract<23:16>(v5592)
  t361 = extract<15:8>(v5592)
  t362 = extract<63:56>(v5788)
  t363 = extract<55:48>(v5788)
  t364 = extract<47:40>(v5788)
  t365 = extract<39:32>(v5788)
  t366 = extract<31:24>(v5788)
  t367 = extract<23:16>(v5788)
  t368 = extract<15:8>(v5788)
  t369 = extract<63:56>(v5804)
  t370 = extract<55:48>(v5804)
  t371 = extract<47:40>(v5804)
  t372 = extract<39:32>(v5804)
  t373 = extract<31:24>(v5804)
  t374 = extract<23:16>(v5804)
  t375 = extract<15:8>(v5804)
  t376 = extract<63:56>(v5762)
  t377 = extract<55:48>(v5762)
  t378 = extract<47:40>(v5762)
  t379 = extract<39:32>(v5762)
  t380 = extract<31:24>(v5762)
  t381 = extract<23:16>(v5762)
  t382 = extract<15:8>(v5762)
  t383 = extract<63:56>(v5818)
  t384 = extract<55:48>(v5818)
  t385 = extract<47:40>(v5818)
  t386 = extract<39:32>(v5818)
  t387 = extract<31:24>(v5818)
  t388 = extract<23:16>(v5818)
  t389 = extract<15:8>(v5818)
  t390 = extract<63:56>(v5796)
  t391 = extract<55:48>(v5796)
  t392 = extract<47:40>(v5796)
  t393 = extract<39:32>(v5796)
  t394 = extract<31:24>(v5796)
  t395 = extract<23:16>(v5796)
  t396 = extract<15:8>(v5796)
  t397 = extract<31:0>(v5768)
  t398 = (extract<31:0>(v5961) * 0x76529438)
  t399 = (v5990 ^ 0x3e0f6eb4)
  t400 = extract<7:0>(v5908)
  t401 = (0x2 * extract<7:0>(v5908))
  t402 = (0x3 * extract<7:0>(v5908))
  t403 = (0x4 * extract<7:0>(v5908))
  t404 = (0x5 * extract<7:0>(v5908))
  t405 = (0x6 * extract<7:0>(v5908))
  t406 = (0x7 * extract<7:0>(v5908))
  t407 = (0x8 * extract<7:0>(v5908))
  t408 = (0x9 * extract<7:0>(v5908))
  t409 = (0xa * extract<7:0>(v5908))
  t410 = (0xb * extract<7:0>(v5908))
  t411 = (0xc * extract<7:0>(v5908))
  t412 = (0xd * extract<7:0>(v5908))
  t413 = (0xe * extract<7:0>(v5908))
  t414 = (0xf * extract<7:0>(v5908))
  t415 = (0x10 * extract<7:0>(v5908))
  t416 = (0x11 * extract<7:0>(v5908))
  t417 = (0x12 * extract<7:0>(v5908))
  t418 = (0x13 * extract<7:0>(v5908))
  t419 = (0x14 * extract<7:0>(v5908))
  t420 = (0x15 * extract<7:0>(v5908))
  t421 = (0x16 * extract<7:0>(v5908))
  t422 = (0x17 * extract<7:0>(v5908))
  t423 = (0x18 * extract<7:0>(v5908))
  t424 = (0x19 * extract<7:0>(v5908))
  t425 = (0x1a * extract<7:0>(v5908))
  t426 = (0x1b * extract<7:0>(v5908))
  t427 = (0x1c * extract<7:0>(v5908))
  t428 = (0x1d * extract<7:0>(v5908))
  t429 = (0x1e * extract<7:0>(v5908))
  t430 = (0x1f * extract<7:0>(v5908))
  t431 = (0x20 * extract<7:0>(v5908))
  t432 = (0x21 * extract<7:0>(v5908))
  t433 = (0x22 * extract<7:0>(v5908))
  t434 = (0x23 * extract<7:0>(v5908))
  t435 = (0x24 * extract<7:0>(v5908))
  t436 = (0x25 * extract<7:0>(v5908))
  t437 = (0x26 * extract<7:0>(v5908))
  t438 = (0x27 * extract<7:0>(v5908))
  t439 = (0x28 * extract<7:0>(v5908))
  t440 = (0x29 * extract<7:0>(v5908))
  t441 = (0x2a * extract<7:0>(v5908))
  t442 = (0x2b * extract<7:0>(v5908))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181440470: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181341ffb: mov rbp, rsp
    rbp = v2770;

    // 0x181342009: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181342011: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x181342019: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x18134208b: mov rsi, rdx
    rsi = v2807;

    // 0x1813420e0: mov r13, rdx
    r13 = v3003;

    // 0x18134211a: mov rsi, rbx
    rsi = v2805;

    // 0x18134211d: xor rsi, rax
    rsi = v3057;

    // 0x181342124: mov rcx, rsi
    rcx = v3068;

    // 0x18134212b: mov r15, rsi
    r15 = v3068;

    // 0x181342153: mov rsi, rbx
    rsi = v2805;

    // 0x181342156: xor rsi, rdx
    rsi = v3118;

    // 0x18134215d: mov rcx, rsi
    rcx = v3129;

    // 0x181342164: mov rax, rsi
    rax = v3129;

    // 0x181342178: mov r10, rbx
    r10 = v2805;

    // 0x18134217b: xor r10, rdi
    r10 = v3158;

    // 0x181342182: mov rcx, r10
    rcx = v3169;

    // 0x181342189: mov r11, r10
    r11 = v3169;

    // 0x1813421c2: mov rdi, rbx
    rdi = v2805;

    // 0x1813421c5: xor rdi, rsi
    rdi = v3236;

    // 0x1813421cc: mov rcx, rdi
    rcx = v3258;

    // 0x1813421d3: mov r10, rdi
    r10 = v3258;

    // 0x1813421f4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2857;

    // 0x181342208: mov rsi, qword ptr [rbp - 8]
    rsi = v2965;

    // 0x181342256: mov r10, rbx
    r10 = v2805;

    // 0x181342259: xor r10, rdx
    r10 = v3452;

    // 0x181342260: mov rcx, r10
    rcx = v3463;

    // 0x181342267: mov r11, r10
    r11 = v3463;

    // 0x1813422a6: mov r15, qword ptr [rbp - 0x28]
    r15 = v2807;

    // 0x1813422b1: mov r9, qword ptr [rbp - 0x58]
    r9 = v2673;

    // 0x1813422b5: mov rax, qword ptr [r9 + 0xb8]
    rax = v2054;

    // 0x1813422c6: mov r10, rax
    r10 = v3569;

    // 0x1813422c9: xor r10, rsi
    r10 = t1;

    // 0x1813422cc: imul r10, rsi
    r10 = t2;

    // 0x1813422d0: mov rcx, r10
    rcx = v3582;

    // 0x1813422d3: shr rcx, 0x3c
    rcx = t3;

    // 0x1813422d7: mov rdx, r10
    rdx = v3582;

    // 0x1813422da: shr rdx, 0x20
    rdx = t4;

    // 0x1813422de: shr rdx, cl
    rdx = t5;

    // 0x1813422eb: mov rbx, rax
    rbx = v3569;

    // 0x1813422ee: xor rbx, r11
    rbx = t6;

    // 0x1813422f1: imul rbx, r11
    rbx = t7;

    // 0x1813422f5: mov rcx, rbx
    rcx = v3622;

    // 0x1813422f8: shr rcx, 0x3c
    rcx = t8;

    // 0x1813422fc: mov r14, rbx
    r14 = v3622;

    // 0x1813422ff: shr r14, 0x20
    r14 = t9;

    // 0x181342303: shr r14, cl
    r14 = t10;

    // 0x181342306: xor rdx, r10
    rdx = t11;

    // 0x181342309: imul rdx, rsi
    rdx = t12;

    // 0x18134230d: xor r14, rbx
    r14 = t13;

    // 0x181342310: imul r14, r11
    r14 = t14;

    // 0x181342314: xor r14, rdx
    r14 = t15;

    // 0x181342321: xor r10, r14
    r10 = t16;

    // 0x18134232e: mov r11, rax
    r11 = v3569;

    // 0x181342331: xor r11, rsi
    r11 = t17;

    // 0x181342334: imul r11, rsi
    r11 = t18;

    // 0x181342338: mov rcx, r11
    rcx = v3700;

    // 0x18134233b: shr rcx, 0x3c
    rcx = t19;

    // 0x18134233f: mov rbx, r11
    rbx = v3700;

    // 0x181342342: shr rbx, 0x20
    rbx = t20;

    // 0x181342346: shr rbx, cl
    rbx = t21;

    // 0x181342349: xor rbx, r11
    rbx = t22;

    // 0x18134234c: imul rbx, rsi
    rbx = t23;

    // 0x181342350: xor rbx, rdx
    rbx = t24;

    // 0x18134235d: xor rcx, rbx
    rcx = t25;

    // 0x181342377: sub rsi, r8
    rsi = v3776;

    // 0x18134237a: imul rsi, r11
    rsi = v3778;

    // 0x18134237e: or rcx, r10
    rcx = t26;

    // 0x181342381: sete bl
    rbx = t27;

    // 0x18134238e: mov r11, rax
    r11 = v3569;

    // 0x181342391: mov r15, rax
    r15 = v3569;

    // 0x181342398: xor r11, r10
    r11 = t28;

    // 0x18134239b: imul r11, r10
    r11 = t29;

    // 0x18134239f: mov rcx, r11
    rcx = v3823;

    // 0x1813423a2: shr rcx, 0x3c
    rcx = t30;

    // 0x1813423a6: mov r14, r11
    r14 = v3823;

    // 0x1813423a9: shr r14, 0x20
    r14 = t31;

    // 0x1813423ad: shr r14, cl
    r14 = t32;

    // 0x1813423b0: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1813423b7: mov rcx, qword ptr [r9 + 8]
    rcx = v2059;

    // 0x1813423bf: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x1813423c7: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x1813423d2: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x1813423dd: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x1813423eb: mov rcx, qword ptr [r9 + 0xa0]
    rcx = v2055;

    // 0x1813423f9: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x181342407: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x181342412: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x181342427: mov rax, qword ptr [rbp - 0x10]
    rax = v3316;

    // 0x18134242b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2887;

    // 0x181342433: xor r14, r11
    r14 = t33;

    // 0x181342436: imul r14, r10
    r14 = t34;

    // 0x18134243a: and dil, bl
    rdi = t35;

    // 0x18134243d: xor r14, rdx
    r14 = t36;

    // 0x181342453: sete r9b
    r9 = t37;

    // 0x181342457: movzx ecx, dil
    rcx = t38;

    // 0x18134245b: and r9d, ecx
    r9 = t39;

    // 0x18134245e: mov r11, r9
    r11 = v4043;

    // 0x18134246f: mov r10, r15
    r10 = v3803;

    // 0x181342472: xor r10, r9
    r10 = t40;

    // 0x181342475: imul r10, r9
    r10 = t41;

    // 0x181342479: mov rcx, r10
    rcx = v4074;

    // 0x18134247c: shr rcx, 0x3c
    rcx = t42;

    // 0x181342480: mov rax, r10
    rax = v4074;

    // 0x181342483: shr rax, 0x20
    rax = t43;

    // 0x181342487: shr rax, cl
    rax = t44;

    // 0x18134248a: xor rax, r10
    rax = t45;

    // 0x18134248d: imul rax, r9
    rax = t46;

    // 0x181342491: xor rax, rdx
    rax = t47;

    // 0x181342498: add rsi, r8
    rsi = v3786;

    // 0x18134249b: sub rax, rsi
    rax = t48;

    // 0x1813424a8: add r15, rax
    r15 = t49;

    // 0x1813424ab: mov rax, qword ptr [rbp - 0x38]
    rax = v3331;

    // 0x1813424af: mov rax, qword ptr [rax + r13]
    rax = v3986;

    // 0x1813424b7: mov rax, qword ptr [rbp - 8]
    rax = v3348;

    // 0x1813424bb: mov rdi, qword ptr [rax + r13]
    rdi = v3986;

    // 0x1813424bf: mov r14, r13
    r14 = v3982;

    // 0x1813424c2: imul r15, r11
    r15 = t50;

    // 0x1813424d0: mov r10, rdi
    r10 = v4175;

    // 0x1813424da: mov rcx, r10
    rcx = v4194;

    // 0x1813424e1: mov rax, r10
    rax = v4194;

    // 0x1813424f8: sub rdx, r15
    rdx = t51;

    // 0x18134250c: mov r11, rdi
    r11 = v4175;

    // 0x181342516: mov rcx, r11
    rcx = v4263;

    // 0x18134251d: mov r9, r11
    r9 = v4263;

    // 0x18134253b: mov r11, rdi
    r11 = v4175;

    // 0x181342545: mov rcx, r11
    rcx = v4321;

    // 0x18134254c: mov rbx, r11
    rbx = v4321;

    // 0x18134259c: mov r10, rdi
    r10 = v4175;

    // 0x1813425a6: mov rcx, r10
    rcx = v4432;

    // 0x1813425ad: mov r11, r10
    r11 = v4432;

    // 0x1813425d4: mov rax, qword ptr [rbp - 0x20]
    rax = v3363;

    // 0x1813425d8: mov rax, qword ptr [rax + r14]
    rax = v3986;

    // 0x1813425e0: mov rax, qword ptr [rbp - 0x18]
    rax = v3378;

    // 0x1813425e4: mov rax, qword ptr [rax + r14]
    rax = v3986;

    // 0x1813425ec: mov rax, qword ptr [rbp - 0x40]
    rax = v3393;

    // 0x1813425f0: mov r14, qword ptr [rax + r14]
    r14 = v3986;

    // 0x181342602: mov r10, rdi
    r10 = v4175;

    // 0x18134260c: mov rcx, r10
    rcx = v4550;

    // 0x181342613: mov rax, r10
    rax = v4550;

    // 0x18134262d: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x181342645: sub rax, r15
    rax = t52;

    // 0x181342648: sub rax, rdx
    rax = v4637;

    // 0x181342655: add rcx, rax
    rcx = t53;

    // 0x181342658: mov r9, qword ptr [rbp - 0x60]
    r9 = v3852;

    // 0x18134265f: add rsi, r15
    rsi = t54;

    // 0x181342662: add rsi, rdx
    rsi = v4673;

    // 0x18134266f: add rax, rsi
    rax = t55;

    // 0x18134267d: add rax, rcx
    rax = v4691;

    // 0x181342688: mov rax, qword ptr [rbp - 0x68]
    rax = v3865;

    // 0x18134268c: sub rdi, rax
    rdi = t56;

    // 0x18134268f: mov rcx, qword ptr [rbp - 8]
    rcx = v4395;

    // 0x181342693: or rcx, r13
    rcx = v4581;

    // 0x18134269e: add rdi, rax
    rdi = v4744;

    // 0x1813426b0: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x1813426c4: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3969;

    // 0x1813426cb: xor rsi, r15
    rsi = t57;

    // 0x1813426ce: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3878;

    // 0x1813426d2: sub rcx, rsi
    rcx = t58;

    // 0x1813426d9: mov r13, qword ptr [rbp - 0x78]
    r13 = v3524;

    // 0x1813426dd: mov r11, r13
    r11 = v4848;

    // 0x1813426f1: sub rdi, rsi
    rdi = t59;

    // 0x1813426f4: sub rdi, r11
    rdi = v4865;

    // 0x181342701: add rcx, rdi
    rcx = t60;

    // 0x181342704: mov rax, qword ptr [rbp - 0x88]
    rax = v3408;

    // 0x18134270b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4114;

    // 0x18134270f: sub rdx, rax
    rdx = t61;

    // 0x18134271c: add r10, rdx
    r10 = t62;

    // 0x18134271f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4043;

    // 0x181342723: imul r10, rdi
    r10 = t63;

    // 0x18134272e: sub r14, r10
    r14 = t64;

    // 0x181342731: sub r14, r9
    r14 = t65;

    // 0x18134273e: add rdx, r14
    rdx = t66;

    // 0x18134274b: mov r10, r13
    r10 = v4848;

    // 0x18134276a: add r8, rax
    r8 = v4978;

    // 0x18134276d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3758;

    // 0x181342774: imul r8, r9
    r8 = v4980;

    // 0x181342785: imul r14, rdi
    r14 = t67;

    // 0x181342789: sub rax, r14
    rax = t68;

    // 0x181342796: add rdi, rax
    rdi = t69;

    // 0x181342799: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4520;

    // 0x18134279d: sub rbx, qword ptr [rbp - 0x70]
    rbx = t70;

    // 0x1813427a1: mov rax, qword ptr [rbp - 8]
    rax = v4756;

    // 0x1813427a9: mov r8, qword ptr [rbp - 0x10]
    r8 = v4160;

    // 0x1813427ad: sub r8, qword ptr [rbp - 0x80]
    r8 = t71;

    // 0x1813427b9: mov r8, r15
    r8 = v4818;

    // 0x1813427bc: mov r13, qword ptr [rbp - 0x20]
    r13 = v4505;

    // 0x1813427c0: sub r13, r15
    r13 = t72;

    // 0x1813427d7: mov r15, rax
    r15 = v5053;

    // 0x1813427da: or r15, qword ptr [rbp - 0x30]
    r15 = v4043;

    // 0x1813427de: lea rax, [r11 + rsi]
    rax = v4820;

    // 0x1813427e2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4829;

    // 0x1813427e6: sub rsi, r11
    rsi = v5141;

    // 0x1813427e9: mov r11, r9
    r11 = v4988;

    // 0x1813427ec: imul rcx, r9
    rcx = v4883;

    // 0x1813427f0: add rax, rcx
    rax = t73;

    // 0x1813427f3: sub rsi, rcx
    rsi = t74;

    // 0x1813427f6: imul rsi, r15
    rsi = t75;

    // 0x1813427fa: add rsi, rax
    rsi = t76;

    // 0x18134281d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3904;

    // 0x181342824: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3930;

    // 0x18134282b: sub r9, rsi
    r9 = t77;

    // 0x18134282e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3524;

    // 0x181342832: mov rax, rdx
    rax = v5227;

    // 0x181342839: xor rcx, r8
    rcx = t78;

    // 0x18134283c: sub rcx, rsi
    rcx = t79;

    // 0x18134283f: add rsi, rax
    rsi = v5217;

    // 0x181342842: sub rcx, rax
    rcx = v5242;

    // 0x181342845: sub r9, rax
    r9 = v5219;

    // 0x181342848: mov rax, r9
    rax = v5266;

    // 0x18134284b: imul rcx, r11
    rcx = v5258;

    // 0x18134284f: add rsi, rcx
    rsi = t80;

    // 0x181342852: sub rax, rcx
    rax = t81;

    // 0x181342855: imul rax, r15
    rax = t82;

    // 0x181342859: add rax, rsi
    rax = t83;

    // 0x181342861: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2805;

    // 0x181342868: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3917;

    // 0x18134286f: sub rdi, rsi
    rdi = v5321;

    // 0x181342872: mov rax, rdx
    rax = v5227;

    // 0x181342879: mov r9, qword ptr [rbp - 0x68]
    r9 = v3865;

    // 0x18134287d: mov rcx, r9
    rcx = v5337;

    // 0x181342880: sub rcx, rsi
    rcx = v5339;

    // 0x181342883: add rsi, rax
    rsi = v5333;

    // 0x181342886: sub rcx, rax
    rcx = v5341;

    // 0x181342889: sub rdi, rax
    rdi = v5323;

    // 0x18134288c: imul rcx, r11
    rcx = v5357;

    // 0x181342890: add rsi, rcx
    rsi = v5373;

    // 0x181342893: sub rdi, rcx
    rdi = t84;

    // 0x181342896: imul rdi, r15
    rdi = t85;

    // 0x18134289a: add rdi, rsi
    rdi = t86;

    // 0x1813428a5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3569;

    // 0x1813428a9: add rbx, rsi
    rbx = v5416;

    // 0x1813428b4: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3943;

    // 0x1813428bb: sub rdi, r9
    rdi = t87;

    // 0x1813428be: sub rsi, r9
    rsi = t88;

    // 0x1813428c5: sub rsi, rdx
    rsi = v5447;

    // 0x1813428c8: imul rsi, r11
    rsi = v5459;

    // 0x1813428cc: lea rcx, [rdx + r9]
    rcx = v5337;

    // 0x1813428d0: sub rdi, rdx
    rdi = v5439;

    // 0x1813428d3: add rcx, rsi
    rcx = t89;

    // 0x1813428d6: sub rdi, rsi
    rdi = t90;

    // 0x1813428d9: imul rdi, r15
    rdi = t91;

    // 0x1813428dd: add rdi, rcx
    rdi = t92;

    // 0x1813428e8: mov rax, qword ptr [rbp - 0x10]
    rax = v5069;

    // 0x1813428ec: add rax, qword ptr [rbp - 0x80]
    rax = v3956;

    // 0x1813428f8: add r13, r8
    r13 = v5084;

    // 0x181342903: mov rax, qword ptr [rbp - 0x88]
    rax = v3408;

    // 0x18134290a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3852;

    // 0x181342911: add rax, qword ptr [rbp - 0x48]
    rax = t93;

    // 0x181342915: mov rcx, rax
    rcx = v5572;

    // 0x181342922: add rax, rcx
    rax = t94;

    // 0x181342925: add rax, qword ptr [rbp - 0x18]
    rax = v5584;

    // 0x181342954: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4610;

    // 0x181342960: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3891;

    // 0x181342977: add rax, rdi
    rax = v5659;

    // 0x181342982: add r10, rcx
    r10 = v5647;

    // 0x18134298c: add r10, r14
    r10 = t95;

    // 0x18134298f: add r10, qword ptr [rbp - 0x20]
    r10 = v5702;

    // 0x18134299d: add rax, r10
    rax = t96;

    // 0x1813429a0: add rax, qword ptr [rbp - 0x40]
    rax = t97;

    // 0x1813429ab: pop rbp
    rbp = v2057;

    // 0x1803d758d: mov rsp, r12
    rsp = v4606;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v4778;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5177;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5300;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5397;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5418;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5501;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5522;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5541;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180197317: mov rax, r9
    rax = v5790;

    // 0x18019731a: mov rsi, rcx
    rsi = v5776;

    // 0x180197327: mov r10, rcx
    r10 = v5776;

    // 0x18019732a: imul r10, r9
    r10 = t98;

    // 0x18019732e: mov r14, r10
    r14 = v5916;

    // 0x180197331: shr r14, 0x20
    r14 = t99;

    // 0x180197335: mov rcx, r10
    rcx = v5916;

    // 0x180197338: shr rcx, 0x3c
    rcx = t100;

    // 0x18019733c: shr r14, cl
    r14 = t101;

    // 0x18019733f: mov ebx, r8d
    rbx = t102;

    // 0x180197342: mov rdi, rdx
    rdi = v5778;

    // 0x180197345: xor r14, r10
    r14 = t103;

    // 0x180197348: imul r14, r9
    r14 = t104;

    // 0x18019734c: xor r14, rsi
    r14 = t105;

    // 0x180197359: imul rcx, r14
    rcx = t106;

    // 0x180197367: xor r9, rsi
    r9 = t107;

    // 0x18019736a: xor r9, rcx
    r9 = t108;

    // 0x18019736d: imul ecx, r14d, 0x76529438
    rcx = t109;

    // 0x180197374: xor ecx, 0x3e0f6eb4
    rcx = t110;

    // 0x180197384: imul rdx, r14
    rdx = t111;

    // 0x18019738f: sub r10, rdx
    r10 = t112;

    // 0x180197392: lea rdx, [rsp + 0x20]
    rdx = 0x7fff001fedc0;

    // 0x180197397: mov r8, rax
    r8 = v5908;

    // 0x18019739a: call r10
    rsp = 0x7fff001fed98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee7f = t120;
    *(uint8_t*)0x7fff001fee7e = t121;
    *(uint8_t*)0x7fff001fee7d = t122;
    *(uint8_t*)0x7fff001fee7c = t123;
    *(uint8_t*)0x7fff001fee7b = t124;
    *(uint8_t*)0x7fff001fee7a = t125;
    *(uint8_t*)0x7fff001fee79 = t126;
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
    *(uint8_t*)0x7fff001fee27 = t127;
    *(uint8_t*)0x7fff001fee26 = t128;
    *(uint8_t*)0x7fff001fee25 = t129;
    *(uint8_t*)0x7fff001fee24 = t130;
    *(uint8_t*)0x7fff001fee23 = t131;
    *(uint8_t*)0x7fff001fee22 = t132;
    *(uint8_t*)0x7fff001fee21 = t133;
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
    *(uint8_t*)0x7fff001feebf = t134;
    *(uint8_t*)0x7fff001feebe = t135;
    *(uint8_t*)0x7fff001feebd = t136;
    *(uint8_t*)0x7fff001feebc = t137;
    *(uint8_t*)0x7fff001feebb = t138;
    *(uint8_t*)0x7fff001feeba = t139;
    *(uint8_t*)0x7fff001feeb9 = t140;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t141;
    *(uint8_t*)0x7fff001feec6 = t142;
    *(uint8_t*)0x7fff001feec5 = t143;
    *(uint8_t*)0x7fff001feec4 = t144;
    *(uint8_t*)0x7fff001feec3 = t145;
    *(uint8_t*)0x7fff001feec2 = t146;
    *(uint8_t*)0x7fff001feec1 = t147;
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
    *(uint8_t*)0x7fff001feee7 = t148;
    *(uint8_t*)0x7fff001feee6 = t149;
    *(uint8_t*)0x7fff001feee5 = t150;
    *(uint8_t*)0x7fff001feee4 = t151;
    *(uint8_t*)0x7fff001feee3 = t152;
    *(uint8_t*)0x7fff001feee2 = t153;
    *(uint8_t*)0x7fff001feee1 = t154;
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
    *(uint8_t*)0x7fff001feeff = t155;
    *(uint8_t*)0x7fff001feefe = t156;
    *(uint8_t*)0x7fff001feefd = t157;
    *(uint8_t*)0x7fff001feefc = t158;
    *(uint8_t*)0x7fff001feefb = t159;
    *(uint8_t*)0x7fff001feefa = t160;
    *(uint8_t*)0x7fff001feef9 = t161;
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
    *(uint8_t*)0x7fff001fef0f = t162;
    *(uint8_t*)0x7fff001fef0e = t163;
    *(uint8_t*)0x7fff001fef0d = t164;
    *(uint8_t*)0x7fff001fef0c = t165;
    *(uint8_t*)0x7fff001fef0b = t166;
    *(uint8_t*)0x7fff001fef0a = t167;
    *(uint8_t*)0x7fff001fef09 = t168;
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
    *(uint8_t*)0x7fff001fef37 = t169;
    *(uint8_t*)0x7fff001fef36 = t170;
    *(uint8_t*)0x7fff001fef35 = t171;
    *(uint8_t*)0x7fff001fef34 = t172;
    *(uint8_t*)0x7fff001fef33 = t173;
    *(uint8_t*)0x7fff001fef32 = t174;
    *(uint8_t*)0x7fff001fef31 = t175;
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
    *(uint8_t*)0x7fff001fef67 = t176;
    *(uint8_t*)0x7fff001fef66 = t177;
    *(uint8_t*)0x7fff001fef65 = t178;
    *(uint8_t*)0x7fff001fef64 = t179;
    *(uint8_t*)0x7fff001fef63 = t180;
    *(uint8_t*)0x7fff001fef62 = t181;
    *(uint8_t*)0x7fff001fef61 = t182;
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
    *(uint8_t*)0x7fff001fef7f = t183;
    *(uint8_t*)0x7fff001fef7e = t184;
    *(uint8_t*)0x7fff001fef7d = t185;
    *(uint8_t*)0x7fff001fef7c = t186;
    *(uint8_t*)0x7fff001fef7b = t187;
    *(uint8_t*)0x7fff001fef7a = t188;
    *(uint8_t*)0x7fff001fef79 = t189;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t190;
    *(uint8_t*)0x7fff001fefbe = t191;
    *(uint8_t*)0x7fff001fefbd = t192;
    *(uint8_t*)0x7fff001fefbc = t193;
    *(uint8_t*)0x7fff001fefbb = t194;
    *(uint8_t*)0x7fff001fefba = t195;
    *(uint8_t*)0x7fff001fefb9 = t196;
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

    // 0x1803e5cf6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181440481: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181440492: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181341ffa: push rbp
    *(uint8_t*)0x7fff001fee37 = t190;
    *(uint8_t*)0x7fff001fee36 = t191;
    *(uint8_t*)0x7fff001fee35 = t192;
    *(uint8_t*)0x7fff001fee34 = t193;
    *(uint8_t*)0x7fff001fee33 = t194;
    *(uint8_t*)0x7fff001fee32 = t195;
    *(uint8_t*)0x7fff001fee31 = t196;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181342005: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x18134202e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd67636e386e5612e;

    // 0x18134205c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x18134207a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2887;

    // 0x18134208e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x59;
    *(uint8_t*)0x7fff001fee0e = 0x2b;
    *(uint8_t*)0x7fff001fee0d = 0x53;
    *(uint8_t*)0x7fff001fee0c = 0x65;
    *(uint8_t*)0x7fff001fee0b = 0xd2;
    *(uint8_t*)0x7fff001fee0a = 0xfd;
    *(uint8_t*)0x7fff001fee09 = 0xd6;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x1813420bf: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2965;

    // 0x1813421bb: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1813421fc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3316;

    // 0x181342204: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3331;

    // 0x181342210: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3348;

    // 0x181342218: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3363;

    // 0x181342220: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3378;

    // 0x181342228: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3393;

    // 0x18134222f: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0xb;
    *(uint8_t*)0x7fff001fedae = 0xb9;
    *(uint8_t*)0x7fff001fedad = 0x3;
    *(uint8_t*)0x7fff001fedac = 0xc3;
    *(uint8_t*)0x7fff001fedab = 0x20;
    *(uint8_t*)0x7fff001fedaa = 0xb5;
    *(uint8_t*)0x7fff001feda9 = 0x9b;
    *(uint64_t*)0x7fff001feda8 = v3408;

    // 0x181342285: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc57ec00262e2ea18;

    // 0x181342292: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3524;

    // 0x1813422aa: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2c935af9b1231c8;

    // 0x181342366: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3758;

    // 0x181342394: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t197;
    *(uint8_t*)0x7fff001fedc6 = t198;
    *(uint8_t*)0x7fff001fedc5 = t199;
    *(uint8_t*)0x7fff001fedc4 = t200;
    *(uint8_t*)0x7fff001fedc3 = t201;
    *(uint8_t*)0x7fff001fedc2 = t202;
    *(uint8_t*)0x7fff001fedc1 = t203;
    *(uint64_t*)0x7fff001fedc0 = v3569;

    // 0x1813423b3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xaf;
    *(uint8_t*)0x7fff001fedd6 = 0x96;
    *(uint8_t*)0x7fff001fedd5 = 0x15;
    *(uint8_t*)0x7fff001fedd4 = 0x3b;
    *(uint8_t*)0x7fff001fedd3 = 0x9d;
    *(uint8_t*)0x7fff001fedd2 = 0x9b;
    *(uint8_t*)0x7fff001fedd1 = 0x41;
    *(uint64_t*)0x7fff001fedd0 = v3852;

    // 0x1813423bb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t204;
    *(uint8_t*)0x7fff001fedce = t205;
    *(uint8_t*)0x7fff001fedcd = t206;
    *(uint8_t*)0x7fff001fedcc = t207;
    *(uint8_t*)0x7fff001fedcb = t208;
    *(uint8_t*)0x7fff001fedca = t209;
    *(uint8_t*)0x7fff001fedc9 = t210;
    *(uint64_t*)0x7fff001fedc8 = v3865;

    // 0x1813423c3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t211;
    *(uint8_t*)0x7fff001fede6 = t212;
    *(uint8_t*)0x7fff001fede5 = t213;
    *(uint8_t*)0x7fff001fede4 = t214;
    *(uint8_t*)0x7fff001fede3 = t215;
    *(uint8_t*)0x7fff001fede2 = t216;
    *(uint8_t*)0x7fff001fede1 = t217;
    *(uint64_t*)0x7fff001fede0 = v3878;

    // 0x1813423cb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3891;

    // 0x1813423d6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t218;
    *(uint8_t*)0x7fff001fed7e = t219;
    *(uint8_t*)0x7fff001fed7d = t220;
    *(uint8_t*)0x7fff001fed7c = t221;
    *(uint8_t*)0x7fff001fed7b = t222;
    *(uint8_t*)0x7fff001fed7a = t223;
    *(uint8_t*)0x7fff001fed79 = t224;
    *(uint64_t*)0x7fff001fed78 = v3904;

    // 0x1813423e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t225;
    *(uint8_t*)0x7fff001fed76 = t226;
    *(uint8_t*)0x7fff001fed75 = t227;
    *(uint8_t*)0x7fff001fed74 = t228;
    *(uint8_t*)0x7fff001fed73 = t229;
    *(uint8_t*)0x7fff001fed72 = t230;
    *(uint8_t*)0x7fff001fed71 = t231;
    *(uint64_t*)0x7fff001fed70 = v3917;

    // 0x1813423f2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t232;
    *(uint8_t*)0x7fff001fed86 = t233;
    *(uint8_t*)0x7fff001fed85 = t234;
    *(uint8_t*)0x7fff001fed84 = t235;
    *(uint8_t*)0x7fff001fed83 = t236;
    *(uint8_t*)0x7fff001fed82 = t237;
    *(uint8_t*)0x7fff001fed81 = t238;
    *(uint64_t*)0x7fff001fed80 = v3930;

    // 0x181342400: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t239;
    *(uint8_t*)0x7fff001fed6e = t240;
    *(uint8_t*)0x7fff001fed6d = t241;
    *(uint8_t*)0x7fff001fed6c = t242;
    *(uint8_t*)0x7fff001fed6b = t243;
    *(uint8_t*)0x7fff001fed6a = t244;
    *(uint8_t*)0x7fff001fed69 = t245;
    *(uint64_t*)0x7fff001fed68 = v3943;

    // 0x18134240e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t246;
    *(uint8_t*)0x7fff001fedb6 = t247;
    *(uint8_t*)0x7fff001fedb5 = t248;
    *(uint8_t*)0x7fff001fedb4 = t249;
    *(uint8_t*)0x7fff001fedb3 = t250;
    *(uint8_t*)0x7fff001fedb2 = t251;
    *(uint8_t*)0x7fff001fedb1 = t252;
    *(uint64_t*)0x7fff001fedb0 = v3956;

    // 0x181342419: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t253;
    *(uint8_t*)0x7fff001fed96 = t254;
    *(uint8_t*)0x7fff001fed95 = t255;
    *(uint8_t*)0x7fff001fed94 = t256;
    *(uint8_t*)0x7fff001fed93 = t257;
    *(uint8_t*)0x7fff001fed92 = t258;
    *(uint8_t*)0x7fff001fed91 = t259;
    *(uint64_t*)0x7fff001fed90 = v3969;

    // 0x18134242f: mov qword ptr [rax + r13], rcx
    *(uint8_t*)0x7fff001fed57 = 0x8d;
    *(uint8_t*)0x7fff001fed56 = 0x1f;
    *(uint8_t*)0x7fff001fed55 = 0xd8;
    *(uint8_t*)0x7fff001fed54 = 0x7b;
    *(uint8_t*)0x7fff001fed53 = 0x90;
    *(uint8_t*)0x7fff001fed52 = 0x52;
    *(uint8_t*)0x7fff001fed51 = 0x74;
    *(uint64_t*)0x7fff001fed50 = v3986;

    // 0x18134244a: cmp r14, rcx
    *(bytes<0>*)<sym> = t260;

    // 0x181342457: movzx ecx, dil
    *(bytes<0>*)<sym> = t261;
    *(bytes<0>*)<sym> = t262;

    // 0x18134245b: and r9d, ecx
    *(bytes<0>*)<sym> = t263;

    // 0x181342461: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t264;
    *(uint8_t*)0x7fff001fee06 = t265;
    *(uint8_t*)0x7fff001fee05 = t266;
    *(uint8_t*)0x7fff001fee04 = t267;
    *(uint8_t*)0x7fff001fee03 = t268;
    *(uint8_t*)0x7fff001fee02 = t269;
    *(uint8_t*)0x7fff001fee01 = t270;
    *(uint64_t*)0x7fff001fee00 = v4043;

    // 0x181342494: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t271;
    *(uint8_t*)0x7fff001fedee = t272;
    *(uint8_t*)0x7fff001feded = t273;
    *(uint8_t*)0x7fff001fedec = t274;
    *(uint8_t*)0x7fff001fedeb = t275;
    *(uint8_t*)0x7fff001fedea = t276;
    *(uint8_t*)0x7fff001fede9 = t277;
    *(uint64_t*)0x7fff001fede8 = v4114;

    // 0x1813424b3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4160;

    // 0x181342584: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4395;

    // 0x1813425d1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb301487bf64c3ef8;

    // 0x1813425dc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4505;

    // 0x1813425e8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4520;

    // 0x18134263e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x39;
    *(uint8_t*)0x7fff001fedfe = 0xe0;
    *(uint8_t*)0x7fff001fedfd = 0x88;
    *(uint8_t*)0x7fff001fedfc = 0xa1;
    *(uint8_t*)0x7fff001fedfb = 0x58;
    *(uint8_t*)0x7fff001fedfa = 0x84;
    *(uint8_t*)0x7fff001fedf9 = 0x6;
    *(uint64_t*)0x7fff001fedf8 = v4610;

    // 0x181342672: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v4581;

    // 0x181342680: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t278;
    *(uint8_t*)0x7fff001fedf6 = t279;
    *(uint8_t*)0x7fff001fedf5 = t280;
    *(uint8_t*)0x7fff001fedf4 = t281;
    *(uint8_t*)0x7fff001fedf3 = t282;
    *(uint8_t*)0x7fff001fedf2 = t283;
    *(uint8_t*)0x7fff001fedf1 = t284;
    *(uint64_t*)0x7fff001fedf0 = v4714;

    // 0x181342684: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t278;
    *(uint8_t*)0x7fff001fee46 = t279;
    *(uint8_t*)0x7fff001fee45 = t280;
    *(uint8_t*)0x7fff001fee44 = t281;
    *(uint8_t*)0x7fff001fee43 = t282;
    *(uint8_t*)0x7fff001fee42 = t283;
    *(uint8_t*)0x7fff001fee41 = t284;
    *(uint64_t*)0x7fff001fee40 = v4714;

    // 0x181342696: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4756;

    // 0x1813426a1: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
    *(uint64_t*)0x7fff001fee48 = v4778;

    // 0x1813426d5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t292;
    *(uint8_t*)0x7fff001fede6 = t293;
    *(uint8_t*)0x7fff001fede5 = t294;
    *(uint8_t*)0x7fff001fede4 = t295;
    *(uint8_t*)0x7fff001fede3 = t296;
    *(uint8_t*)0x7fff001fede2 = t297;
    *(uint8_t*)0x7fff001fede1 = t298;
    *(uint64_t*)0x7fff001fede0 = v4829;

    // 0x181342727: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t299;
    *(uint8_t*)0x7fff001fedee = t300;
    *(uint8_t*)0x7fff001feded = t301;
    *(uint8_t*)0x7fff001fedec = t302;
    *(uint8_t*)0x7fff001fedeb = t303;
    *(uint8_t*)0x7fff001fedea = t304;
    *(uint8_t*)0x7fff001fede9 = t305;
    *(uint64_t*)0x7fff001fede8 = v4915;

    // 0x181342778: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xa9;
    *(uint8_t*)0x7fff001feda6 = 0xe3;
    *(uint8_t*)0x7fff001feda5 = 0xd0;
    *(uint8_t*)0x7fff001feda4 = 0x33;
    *(uint8_t*)0x7fff001feda3 = 0x6f;
    *(uint8_t*)0x7fff001feda2 = 0x33;
    *(uint8_t*)0x7fff001feda1 = 0xed;
    *(uint64_t*)0x7fff001feda0 = v4990;

    // 0x1813427b5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5069;

    // 0x1813427cb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5100;

    // 0x1813427d3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5115;

    // 0x1813427fd: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t306;
    *(uint8_t*)0x7fff001fee7e = t307;
    *(uint8_t*)0x7fff001fee7d = t308;
    *(uint8_t*)0x7fff001fee7c = t309;
    *(uint8_t*)0x7fff001fee7b = t310;
    *(uint8_t*)0x7fff001fee7a = t311;
    *(uint8_t*)0x7fff001fee79 = t312;
    *(uint64_t*)0x7fff001fee78 = v5177;

    // 0x18134285c: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t313;
    *(uint8_t*)0x7fff001feebe = t314;
    *(uint8_t*)0x7fff001feebd = t315;
    *(uint8_t*)0x7fff001feebc = t316;
    *(uint8_t*)0x7fff001feebb = t317;
    *(uint8_t*)0x7fff001feeba = t318;
    *(uint8_t*)0x7fff001feeb9 = t319;
    *(uint64_t*)0x7fff001feeb8 = v5300;

    // 0x18134289d: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t320;
    *(uint8_t*)0x7fff001feec6 = t321;
    *(uint8_t*)0x7fff001feec5 = t322;
    *(uint8_t*)0x7fff001feec4 = t323;
    *(uint8_t*)0x7fff001feec3 = t324;
    *(uint8_t*)0x7fff001feec2 = t325;
    *(uint8_t*)0x7fff001feec1 = t326;
    *(uint64_t*)0x7fff001feec0 = v5397;

    // 0x1813428ac: mov qword ptr [r12 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t327;
    *(uint8_t*)0x7fff001feefe = t328;
    *(uint8_t*)0x7fff001feefd = t329;
    *(uint8_t*)0x7fff001feefc = t330;
    *(uint8_t*)0x7fff001feefb = t331;
    *(uint8_t*)0x7fff001feefa = t332;
    *(uint8_t*)0x7fff001feef9 = t333;
    *(uint64_t*)0x7fff001feef8 = v5418;

    // 0x1813428e0: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t334;
    *(uint8_t*)0x7fff001fef0e = t335;
    *(uint8_t*)0x7fff001fef0d = t336;
    *(uint8_t*)0x7fff001fef0c = t337;
    *(uint8_t*)0x7fff001fef0b = t338;
    *(uint8_t*)0x7fff001fef0a = t339;
    *(uint8_t*)0x7fff001fef09 = t340;
    *(uint64_t*)0x7fff001fef08 = v5501;

    // 0x1813428f0: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t341;
    *(uint8_t*)0x7fff001fef36 = t342;
    *(uint8_t*)0x7fff001fef35 = t343;
    *(uint8_t*)0x7fff001fef34 = t344;
    *(uint8_t*)0x7fff001fef33 = t345;
    *(uint8_t*)0x7fff001fef32 = t346;
    *(uint8_t*)0x7fff001fef31 = t347;
    *(uint64_t*)0x7fff001fef30 = v5522;

    // 0x1813428fb: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
    *(uint64_t*)0x7fff001fef60 = v5541;

    // 0x181342929: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t355;
    *(uint8_t*)0x7fff001fefde = t356;
    *(uint8_t*)0x7fff001fefdd = t357;
    *(uint8_t*)0x7fff001fefdc = t358;
    *(uint8_t*)0x7fff001fefdb = t359;
    *(uint8_t*)0x7fff001fefda = t360;
    *(uint8_t*)0x7fff001fefd9 = t361;
    *(uint64_t*)0x7fff001fefd8 = v5592;

    // 0x18134294c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5622;

    // 0x18134297a: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v5667;

    // 0x1803d7590: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1803d7595;

    // 0x1803d759d: call 0x18019730a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1803d75a2;

    // 0x18019730a: push r14
    *(uint8_t*)0x7fff001feff7 = t362;
    *(uint8_t*)0x7fff001feff6 = t363;
    *(uint8_t*)0x7fff001feff5 = t364;
    *(uint8_t*)0x7fff001feff4 = t365;
    *(uint8_t*)0x7fff001feff3 = t366;
    *(uint8_t*)0x7fff001feff2 = t367;
    *(uint8_t*)0x7fff001feff1 = t368;
    *(uint64_t*)0x7fff001feff0 = v5788;

    // 0x18019730c: push rsi
    *(uint8_t*)0x7fff001fefef = t369;
    *(uint8_t*)0x7fff001fefee = t370;
    *(uint8_t*)0x7fff001fefed = t371;
    *(uint8_t*)0x7fff001fefec = t372;
    *(uint8_t*)0x7fff001fefeb = t373;
    *(uint8_t*)0x7fff001fefea = t374;
    *(uint8_t*)0x7fff001fefe9 = t375;
    *(uint64_t*)0x7fff001fefe8 = v5804;

    // 0x18019730d: push rdi
    *(uint8_t*)0x7fff001fefe7 = t376;
    *(uint8_t*)0x7fff001fefe6 = t377;
    *(uint8_t*)0x7fff001fefe5 = t378;
    *(uint8_t*)0x7fff001fefe4 = t379;
    *(uint8_t*)0x7fff001fefe3 = t380;
    *(uint8_t*)0x7fff001fefe2 = t381;
    *(uint8_t*)0x7fff001fefe1 = t382;
    *(uint64_t*)0x7fff001fefe0 = v5762;

    // 0x18019730e: push rbp
    *(uint8_t*)0x7fff001fefdf = t383;
    *(uint8_t*)0x7fff001fefde = t384;
    *(uint8_t*)0x7fff001fefdd = t385;
    *(uint8_t*)0x7fff001fefdc = t386;
    *(uint8_t*)0x7fff001fefdb = t387;
    *(uint8_t*)0x7fff001fefda = t388;
    *(uint8_t*)0x7fff001fefd9 = t389;
    *(uint64_t*)0x7fff001fefd8 = v5818;

    // 0x18019730f: push rbx
    *(uint8_t*)0x7fff001fefd7 = t390;
    *(uint8_t*)0x7fff001fefd6 = t391;
    *(uint8_t*)0x7fff001fefd5 = t392;
    *(uint8_t*)0x7fff001fefd4 = t393;
    *(uint8_t*)0x7fff001fefd3 = t394;
    *(uint8_t*)0x7fff001fefd2 = t395;
    *(uint8_t*)0x7fff001fefd1 = t396;
    *(uint64_t*)0x7fff001fefd0 = v5796;

    // 0x18019733f: mov ebx, r8d
    *(bytes<0>*)<sym> = t397;

    // 0x18019736d: imul ecx, r14d, 0x76529438
    *(bytes<0>*)<sym> = t398;

    // 0x180197374: xor ecx, 0x3e0f6eb4
    *(bytes<0>*)<sym> = t399;

    // 0x18019739a: call r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0x19;
    *(uint8_t*)0x7fff001fed99 = 0x73;
    *(uint64_t*)0x7fff001fed98 = 0x18019739d;

    // 0xca4c469eea28a3aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xca4c469eea28a3ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xca4c469eea28a3ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xca4c469eea28a3b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xca4c469eea28a3b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0xca4c469eea28a3b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0xca4c469eea28a3b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0xca4c469eea28a3b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0xca4c469eea28a3ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xca4c469eea28a3bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xca4c469eea28a3be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xca4c469eea28a3c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xca4c469eea28a3c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xca4c469eea28a3c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xca4c469eea28a3c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xca4c469eea28a3c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xca4c469eea28a3ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xca4c469eea28a3cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xca4c469eea28a3ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xca4c469eea28a3d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xca4c469eea28a3d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xca4c469eea28a3d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xca4c469eea28a3d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xca4c469eea28a3d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xca4c469eea28a3da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xca4c469eea28a3dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xca4c469eea28a3de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xca4c469eea28a3e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xca4c469eea28a3e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xca4c469eea28a3e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xca4c469eea28a3e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xca4c469eea28a3e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xca4c469eea28a3ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xca4c469eea28a3ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xca4c469eea28a3ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xca4c469eea28a3f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xca4c469eea28a3f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xca4c469eea28a3f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xca4c469eea28a3f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xca4c469eea28a3f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xca4c469eea28a3fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xca4c469eea28a3fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xca4c469eea28a3fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;
```

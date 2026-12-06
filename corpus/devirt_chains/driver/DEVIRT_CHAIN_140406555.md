# Devirtualized pseudocode — chain driver_140406555

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140406555` |
| seed | `0xa5ef0699614506ed` |
| insns_emulated | `1241` |
| expected_insns | `1027` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1112 |
| raw mem_writes | 1457 |
| stmts after lifting | 2569 |
| constant-only writes before fold | 1303 |
| constant-only writes after fold  | 1303 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 792 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (0x1c + v2794)
    t2 = (v2794 >> 0x28)
    t3 = (v2820 & v2811)
    t4 = zext<?>(v2837)
    t5 = (v2838 << 0x28)
    t6 = (v2846 | v2822)
    t7 = (v2920 - v2853)
    t8 = (v3411 ^ v3409)
    t9 = (v3415 * v3409)
   t10 = (v3426 >> 0x3c)
   t11 = (v3452 >> 0xc)
   t12 = zext<?>(v3463)
   t13 = (v3456 >> (zext<64>(extract<7:0>(v3428)) & 0x3f))
   t14 = (v3466 ^ v3422)
   t15 = (v3473 * v3409)
   t16 = (v3486 ^ v3484)
   t17 = (v3490 * v3484)
   t18 = (v3501 >> 0x3c)
   t19 = (v3510 >> 0xc)
   t20 = zext<?>(v3521)
   t21 = (v3514 >> (zext<64>(extract<7:0>(v3503)) & 0x3f))
   t22 = (v3524 ^ v3497)
   t23 = (v3531 * v3484)
   t24 = (v3480 ^ v3538)
   t25 = (v3551 ^ v3542)
   t26 = (v3575 ^ v3560)
   t27 = (v3577 * v3560)
   t28 = (v3588 >> 0x3c)
   t29 = (v3597 >> 0xc)
   t30 = zext<?>(v3614)
   t31 = (v3607 >> (zext<64>(extract<7:0>(v3590)) & 0x3f))
   t32 = (v3617 ^ v3584)
   t33 = (v3624 * v3560)
   t34 = (v3631 ^ v3549)
   t35 = (v3655 ^ v3635)
   t36 = (v3657 | v3553)
   t37 = concat(extract<63:8>(v3684), ((v3689 == 1) ? 0x1 : 0x0))
   t38 = (v3695 ^ v3693)
   t39 = (v3697 * v3693)
   t40 = (v3708 >> 0x3c)
   t41 = (v3717 >> 0xc)
   t42 = zext<?>(v3728)
   t43 = (v3721 >> (zext<64>(extract<7:0>(v3710)) & 0x3f))
   t44 = (v3731 ^ v3704)
   t45 = (v3738 * v3693)
   t46 = concat(extract<63:8>(v3684), (((v3689 == 1) ? 0x1 : 0x0) & 0x1))
   t47 = (v3745 ^ v3642)
   t48 = concat(0x0, ((v3771 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3778)
   t50 = zext<?>(v3781)
   t51 = concat(extract<63:8>(v3562), 0x0)
   t52 = (v4219 | v4175)
   t53 = (v4226 | v3275)
   t54 = (v4258 * v4251)
   t55 = (v4264 + v4260)
   t56 = (v4304 * v4291)
   t57 = zext<?>(v4416)
   t58 = zext<?>(v4448)
   t59 = zext<?>(v4456)
   t60 = zext<?>(v4482)
   t61 = zext<?>(v4485)
   t62 = concat(0x0, (((~(v4519) & ~(v4523)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4544)
   t64 = zext<?>(v4555)
   t65 = zext<?>(v4579)
   t66 = zext<?>(v4587)
   t67 = zext<?>(v4595)
   t68 = zext<?>(v4610)
   t69 = zext<?>(v4613)
   t70 = concat(0x0, (((~(v4630) & ~(v4634)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4638)
   t72 = concat(extract<63:8>(v4639), ((v4652 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, ((((~(v4519) & ~(v4523)) == 1) ? 0x1 : 0x0) & ((v4652 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, (((((~(v4519) & ~(v4523)) == 1) ? 0x1 : 0x0) & ((v4652 == 1) ? 0x1 : 0x0)) | (((~(v4630) & ~(v4634)) == 1) ? 0x1 : 0x0)))
   t75 = concat(extract<63:8>(v4639), 0x0)
   t76 = concat(extract<63:8>(v4614), extract<7:0>(v4613))
   t77 = concat(extract<63:8>(v4614), (extract<7:0>(v4613) + (((((~(v4519) & ~(v4523)) == 1) ? 0x1 : 0x0) & ((v4652 == 1) ? 0x1 : 0x0)) | (((~(v4630) & ~(v4634)) == 1) ? 0x1 : 0x0))))
   t78 = zext<?>(v4752)
   t79 = zext<?>(v4755)
   t80 = zext<?>(v4763)
   t81 = zext<?>(v4771)
   t82 = (v5095 ^ v5093)
   t83 = (v5097 * v5093)
   t84 = (v5108 >> 0x3c)
   t85 = (v5134 >> 0x28)
   t86 = zext<?>(v5145)
   t87 = (v5138 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
   t88 = (v5148 ^ v5104)
   t89 = (v5164 ^ v5162)
   t90 = (v5166 * v5162)
   t91 = (v5177 >> 0x3c)
   t92 = (v5186 >> 0x28)
   t93 = zext<?>(v5197)
   t94 = (v5190 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
   t95 = (v5155 * v5093)
   t96 = (v5213 ^ v5211)
   t97 = (v5215 * v5211)
   t98 = (v5226 >> 0x3c)
   t99 = (v5235 >> 0x28)
  t100 = zext<?>(v5246)
  t101 = (v5239 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
  t102 = (v5200 ^ v5173)
  t103 = (v5256 * v5162)
  t104 = (v5249 ^ v5222)
  t105 = (v5269 * v5211)
  t106 = (v5276 ^ v5207)
  t107 = (v5289 ^ v5287)
  t108 = (v5291 * v5287)
  t109 = (v5302 >> 0x3c)
  t110 = (v5311 >> 0x28)
  t111 = zext<?>(v5322)
  t112 = (v5315 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
  t113 = (v5332 ^ v5280)
  t114 = (v5325 ^ v5298)
  t115 = (v5341 * v5287)
  t116 = (v5348 ^ v5207)
  t117 = (v5359 ^ v5352)
  t118 = (v5267 ^ v5207)
  t119 = (v5386 + v5368)
  t120 = (v5361 | v5334)
  t121 = concat(0x0, ((v5408 == 1) ? 0x1 : 0x0))
  t122 = (v4306 ^ v5412)
  t123 = (v5414 * v5412)
  t124 = (v5425 >> 0x3c)
  t125 = (v5434 >> 0x28)
  t126 = zext<?>(v5445)
  t127 = (v5438 >> (zext<64>(extract<7:0>(v5427)) & 0x3f))
  t128 = (v5448 ^ v5421)
  t129 = (v5455 * v5412)
  t130 = (v5462 ^ v5207)
  t131 = concat(0x0, ((v5488 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5551)
  t133 = (v5388 * v5552)
  t134 = (v5605 - v5588)
  t135 = (v5615 + v5588)
  t136 = (v5627 - v5619)
  t137 = (v5637 + v5629)
  t138 = (v5649 ^ v5647)
  t139 = (v5651 * v5647)
  t140 = (v5662 >> 0x3c)
  t141 = concat(extract<63:8>(v5658), 0x8c)
  t142 = (v5671 >> 0xc)
  t143 = zext<?>(v5684)
  t144 = (v5677 >> (zext<64>(extract<7:0>(v5664)) & 0x3f))
  t145 = (v5687 ^ v5673)
  t146 = (v5708 * v5647)
  t147 = (v5715 ^ v3549)
  t148 = (v5726 - v5700)
  t149 = (v5719 - v5700)
  t150 = (v5742 - v5738)
  t151 = (v5758 + v5750)
  t152 = concat(extract<63:8>(v5685), 0x20)
  t153 = (v5760 * v5843)
  t154 = (v5738 + v5845)
  t155 = (v5849 + v5700)
  t156 = (v5859 - v5700)
  t157 = (v5861 - v5738)
  t158 = (v5869 - v5845)
  t159 = (v5885 - v5851)
  t160 = (v5851 + v4310)
  t161 = (v5895 + v5905)
  t162 = (v5877 - v5905)
  t163 = (v5925 + v5917)
  t164 = (v6050 - v6082)
  t165 = (v6117 >> 0x1c)
  t166 = (v6139 - v6078)
  t167 = (v6163 * v5843)
  t168 = (v6147 - v6165)
  t169 = (v6090 - v6165)
  t170 = (v6155 + v6165)
  t171 = (v6197 - v6193)
  t172 = (v6185 + v6193)
  t173 = (v6251 * v6253)
  t174 = (v6259 * v6253)
  t175 = (v6265 * v6261)
  t176 = (v6267 + v6255)
  t177 = (v6279 * v6261)
  t178 = (v6296 * v6294)
  t179 = (v6287 + v6298)
  t180 = (v6310 + v6302)
  t181 = (v6320 * v6253)
  t182 = (v6326 * v6253)
  t183 = zext<?>(v6403)
  t184 = zext<?>(v6406)
  t185 = (v6407 + v6298)
  t186 = (v6312 + v6281)
  t187 = (v6281 - v6430)
  t188 = (v6322 + v6434)
  t189 = (v6333 + v6434)
  t190 = (v6414 + v6434)
  t191 = (v6430 + v6271)
  t192 = (v6504 | v6506)
  t193 = (v6526 * v6508)
  t194 = (v6488 - v6528)
  t195 = (v6480 - v6528)
  t196 = (v6496 + v6528)
  t197 = (v6540 - v6558)
  t198 = (v6548 + v6558)
  t199 = (v6707 - v6709)
  t200 = (v6719 + v6711)
  t201 = (v6738 | v4175)
  t202 = (v6752 * v6721)
  t203 = (v6767 + v6761)
  t204 = (v6844 * v6846)
  t205 = (v6846 - v6852)
  t206 = (v6848 - v6852)
  t207 = (v6852 + v6870)
  t208 = (v6862 - v6870)
  t209 = (v6935 * v6937)
  t210 = (v6943 * v6937)
  t211 = (v6939 * v6949)
  t212 = (v6945 + v6953)
  t213 = (v6984 * v6937)
  t214 = (v6953 - v6969)
  t215 = (v6986 + v6990)
  t216 = (v6903 + v6998)
  t217 = (v7031 * v6937)
  t218 = (v6937 * v6982)
  t219 = (v7053 + v6990)
  t220 = (v6379 + v6998)
  t221 = (v7057 - v7014)
  t222 = (v7092 * v7073)
  t223 = (v7065 - v7014)
  t224 = (v7109 - v7094)
  t225 = (v7125 + v7117)
  t226 = (v7137 + v5368)
  t227 = (v7139 * v6933)
  t228 = (v7153 - v7149)
  t229 = (v7163 + v7155)
  t230 = (v7190 - v7149)
  t231 = (v7208 + v7200)
  t232 = (v7229 * v7147)
  t233 = (v7235 + v7231)
  t234 = (v7231 - v7245)
  t235 = (v7338 + v7330)
  t236 = (v7340 * v7301)
  t237 = (v7330 - v7348)
  t238 = (v7360 + v7352)
  t239 = (v7352 - v7372)
  t240 = (v7384 + v7376)
  t241 = (v7417 - v7094)
  t242 = (v7419 - v7402)
  t243 = (v7558 * v7560)
  t244 = (v6951 * v7688)
  t245 = (v7690 + v7038)
  t246 = (v7694 + v6965)
  t247 = (v7702 + v7014)
  t248 = (v7710 + v7094)
  t249 = (v7718 + v7402)
  t250 = (v7149 + v4310)
  t251 = (v7771 + v7763)
  t252 = (v7562 + v4362)
  t253 = (v7800 + v7245)
  t254 = (v7816 + v7348)
  t255 = (v7824 + v7372)
  t256 = (v7848 + v7840)
  t257 = (v7850 + v5941)
  t258 = (v8008 * v8006)
  t259 = (v8014 >> 0x20)
  t260 = (v8023 >> 0x3c)
  t261 = (v8016 >> (zext<64>(extract<7:0>(v8025)) & 0x3f))
  t262 = (v8032 ^ v8010)
  t263 = (v8039 * v8006)
  t264 = (v8046 ^ v7950)
  t265 = (v8004 << 0x1c)
  t266 = (v8057 | v7900)
  t267 = concat(extract<63:8>(v7944), 0x0)
  t268 = (v8075 * v8050)
  t269 = (v8081 ^ v7950)
  t270 = (v8083 ^ v8077)
  t271 = (v8097 * v8050)
  t272 = (v8103 - v8099)
  t273 = (v8233 * v8231)
  t274 = (v8239 >> 0x20)
  t275 = (v8248 >> 0x3c)
  t276 = (v8241 >> (zext<64>(extract<7:0>(v8250)) & 0x3f))
  t277 = (v8257 ^ v8235)
  t278 = (v8266 * v8231)
  t279 = (v8273 ^ v8229)
  t280 = (v8264 * v8277)
  t281 = -(v8284)
  t282 = zext<?>(v8300)
  t283 = zext<?>(v8307)
  t284 = (v8324 * v8277)
  t285 = -(v8326)
  t286 = (v8342 * v8277)
  t287 = -(v8344)
  t288 = (v8360 * v8277)
  t289 = (v8366 ^ v8229)
  t290 = (v8368 ^ v8362)
  t291 = (v8398 * v8277)
  t292 = (v8404 - v8400)
  t293 = (v8488 * v8486)
  t294 = (v8494 >> 0x20)
  t295 = (v8503 >> 0x3c)
  t296 = (v8496 >> (zext<64>(extract<7:0>(v8505)) & 0x3f))
  t297 = (v8512 ^ v8490)
  t298 = (v8521 * v8486)
  t299 = (v8528 ^ v8482)
  t300 = (v8553 * v8532)
  t301 = -(v8555)
  t302 = (v8571 * v8532)
  t303 = (v8577 ^ v8482)
  t304 = (v8579 ^ v8573)
  t305 = (v8593 * v8532)
  t306 = (v8599 - v8595)
  t307 = (v8665 * v8663)
  t308 = (v8671 >> 0x20)
  t309 = (v8680 >> 0x3c)
  t310 = (v8673 >> (zext<64>(extract<7:0>(v8682)) & 0x3f))
  t311 = (v8689 ^ v8667)
  t312 = (v8696 * v8663)
  t313 = (v8703 ^ v8661)
  t314 = (v8714 * v8707)
  t315 = (v8720 ^ v8716)
  t316 = (v8729 * v8707)
  t317 = (v8735 ^ v8731)
  t318 = (v8744 * v8707)
  t319 = (v8750 ^ v8746)
  t320 = extract<63:56>(v2048)
  t321 = extract<55:48>(v2048)
  t322 = extract<47:40>(v2048)
  t323 = extract<39:32>(v2048)
  t324 = extract<31:24>(v2048)
  t325 = extract<23:16>(v2048)
  t326 = extract<15:8>(v2048)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2054)
  t335 = extract<55:48>(v2054)
  t336 = extract<47:40>(v2054)
  t337 = extract<39:32>(v2054)
  t338 = extract<31:24>(v2054)
  t339 = extract<23:16>(v2054)
  t340 = extract<15:8>(v2054)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2051)
  t356 = extract<55:48>(v2051)
  t357 = extract<47:40>(v2051)
  t358 = extract<39:32>(v2051)
  t359 = extract<31:24>(v2051)
  t360 = extract<23:16>(v2051)
  t361 = extract<15:8>(v2051)
  t362 = extract<63:56>(v2053)
  t363 = extract<55:48>(v2053)
  t364 = extract<47:40>(v2053)
  t365 = extract<39:32>(v2053)
  t366 = extract<31:24>(v2053)
  t367 = extract<23:16>(v2053)
  t368 = extract<15:8>(v2053)
  t369 = extract<63:56>(v2055)
  t370 = extract<55:48>(v2055)
  t371 = extract<47:40>(v2055)
  t372 = extract<39:32>(v2055)
  t373 = extract<31:24>(v2055)
  t374 = extract<23:16>(v2055)
  t375 = extract<15:8>(v2055)
  t376 = extract<63:56>(v2057)
  t377 = extract<55:48>(v2057)
  t378 = extract<47:40>(v2057)
  t379 = extract<39:32>(v2057)
  t380 = extract<31:24>(v2057)
  t381 = extract<23:16>(v2057)
  t382 = extract<15:8>(v2057)
  t383 = extract<63:56>(v2403)
  t384 = extract<55:48>(v2403)
  t385 = extract<47:40>(v2403)
  t386 = extract<39:32>(v2403)
  t387 = extract<31:24>(v2403)
  t388 = extract<23:16>(v2403)
  t389 = extract<15:8>(v2403)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v2794)
  t405 = extract<55:48>(v2794)
  t406 = extract<47:40>(v2794)
  t407 = extract<39:32>(v2794)
  t408 = extract<31:24>(v2794)
  t409 = extract<23:16>(v2794)
  t410 = extract<15:8>(v2794)
  t411 = (v2822 - 0x1c)
  t412 = (extract<31:0>(v2813) + zext<?>(v2831))
  t413 = extract<63:56>(v2853)
  t414 = extract<55:48>(v2853)
  t415 = extract<47:40>(v2853)
  t416 = extract<39:32>(v2853)
  t417 = extract<31:24>(v2853)
  t418 = extract<23:16>(v2853)
  t419 = extract<15:8>(v2853)
  t420 = extract<63:56>(v2930)
  t421 = extract<55:48>(v2930)
  t422 = extract<47:40>(v2930)
  t423 = extract<39:32>(v2930)
  t424 = extract<31:24>(v2930)
  t425 = extract<23:16>(v2930)
  t426 = extract<15:8>(v2930)
  t427 = extract<31:0>(v3428)
  t428 = extract<31:0>(v3503)
  t429 = extract<63:56>(v3488)
  t430 = extract<55:48>(v3488)
  t431 = extract<47:40>(v3488)
  t432 = extract<39:32>(v3488)
  t433 = extract<31:24>(v3488)
  t434 = extract<23:16>(v3488)
  t435 = extract<15:8>(v3488)
  t436 = extract<31:0>(v3590)
  t437 = extract<63:56>(v3549)
  t438 = extract<55:48>(v3549)
  t439 = extract<47:40>(v3549)
  t440 = extract<39:32>(v3549)
  t441 = extract<31:24>(v3549)
  t442 = extract<23:16>(v3549)
  t443 = extract<15:8>(v3549)
  t444 = extract<31:0>(v3710)
  t445 = (v3756 - v3763)
  t446 = (((v3689 == 1) ? 0x1 : 0x0) & 0x1)
  t447 = zext<?>(v3777)
  t448 = (extract<31:0>(v3775) & v3778)
  t449 = extract<63:56>(v3782)
  t450 = extract<55:48>(v3782)
  t451 = extract<47:40>(v3782)
  t452 = extract<39:32>(v3782)
  t453 = extract<31:24>(v3781)
  t454 = extract<23:16>(v3781)
  t455 = extract<15:8>(v3781)
  t456 = extract<63:56>(v4175)
  t457 = extract<55:48>(v4175)
  t458 = extract<47:40>(v4175)
  t459 = extract<39:32>(v4175)
  t460 = extract<63:56>(v4226)
  t461 = extract<55:48>(v4226)
  t462 = extract<47:40>(v4226)
  t463 = extract<39:32>(v4226)
  t464 = extract<31:24>(v4226)
  t465 = extract<23:16>(v4226)
  t466 = extract<15:8>(v4226)
  t467 = extract<63:56>(v4291)
  t468 = extract<55:48>(v4291)
  t469 = extract<47:40>(v4291)
  t470 = extract<39:32>(v4291)
  t471 = extract<31:24>(v4291)
  t472 = extract<23:16>(v4291)
  t473 = extract<15:8>(v4291)
  t474 = extract<63:56>(v4323)
  t475 = extract<55:48>(v4323)
  t476 = extract<47:40>(v4323)
  t477 = extract<39:32>(v4323)
  t478 = extract<31:24>(v4323)
  t479 = extract<23:16>(v4323)
  t480 = extract<15:8>(v4323)
  t481 = extract<63:56>(v4336)
  t482 = extract<55:48>(v4336)
  t483 = extract<47:40>(v4336)
  t484 = extract<39:32>(v4336)
  t485 = extract<31:24>(v4336)
  t486 = extract<23:16>(v4336)
  t487 = extract<15:8>(v4336)
  t488 = extract<63:56>(v4375)
  t489 = extract<55:48>(v4375)
  t490 = extract<47:40>(v4375)
  t491 = extract<39:32>(v4375)
  t492 = extract<31:24>(v4375)
  t493 = extract<23:16>(v4375)
  t494 = extract<15:8>(v4375)
  t495 = extract<63:56>(v4388)
  t496 = extract<55:48>(v4388)
  t497 = extract<47:40>(v4388)
  t498 = extract<39:32>(v4388)
  t499 = extract<31:24>(v4388)
  t500 = extract<23:16>(v4388)
  t501 = extract<15:8>(v4388)
  t502 = extract<31:0>(v4306)
  t503 = (v4416 & 0x1fff)
  t504 = (v4482 >> 0xd)
  t505 = -(extract<15:0>(v4448))
  t506 = (v4485 + extract<31:0>(v4525))
  t507 = (v4544 & 0x1fff)
  t508 = (0x1fff & v4544)
  t509 = (v4544 << 0xd)
  t510 = (v4587 | v4456)
  t511 = (v4610 >> 0x1a)
  t512 = -(extract<15:0>(v4555))
  t513 = (v4638 & 0x1fff)
  t514 = (extract<7:0>(v4613) + (((((~(v4519) & ~(v4523)) == 1) ? 0x1 : 0x0) & ((v4652 == 1) ? 0x1 : 0x0)) | (((~(v4630) & ~(v4634)) == 1) ? 0x1 : 0x0)))
  t515 = zext<?>(v4751)
  t516 = (v4752 << 0x1a)
  t517 = (v4595 & 0x3ffffff)
  t518 = (v4763 | v4755)
  t519 = extract<31:24>(v4771)
  t520 = extract<23:16>(v4771)
  t521 = extract<15:8>(v4771)
  t522 = extract<7:0>(v4771)
  t523 = extract<31:0>(v5110)
  t524 = extract<31:0>(v5179)
  t525 = extract<31:0>(v5228)
  t526 = extract<31:0>(v5304)
  t527 = extract<63:56>(v5368)
  t528 = extract<55:48>(v5368)
  t529 = extract<47:40>(v5368)
  t530 = extract<39:32>(v5368)
  t531 = extract<31:24>(v5368)
  t532 = extract<23:16>(v5368)
  t533 = extract<15:8>(v5368)
  t534 = extract<31:0>(v5427)
  t535 = (v5466 - v5473)
  t536 = (extract<31:0>(v5490) & extract<31:0>(v5410))
  t537 = extract<63:56>(v5552)
  t538 = extract<55:48>(v5552)
  t539 = extract<47:40>(v5552)
  t540 = extract<39:32>(v5552)
  t541 = extract<31:24>(v5551)
  t542 = extract<23:16>(v5551)
  t543 = extract<15:8>(v5551)
  t544 = extract<31:0>(v5664)
  t545 = extract<63:56>(v5941)
  t546 = extract<55:48>(v5941)
  t547 = extract<47:40>(v5941)
  t548 = extract<39:32>(v5941)
  t549 = extract<31:24>(v5941)
  t550 = extract<23:16>(v5941)
  t551 = extract<15:8>(v5941)
  t552 = extract<63:56>(v6119)
  t553 = extract<55:48>(v6119)
  t554 = extract<47:40>(v6119)
  t555 = extract<39:32>(v6119)
  t556 = extract<31:24>(v6119)
  t557 = extract<23:16>(v6119)
  t558 = extract<15:8>(v6119)
  t559 = extract<63:56>(v5949)
  t560 = extract<55:48>(v5949)
  t561 = extract<47:40>(v5949)
  t562 = extract<39:32>(v5949)
  t563 = extract<31:24>(v5949)
  t564 = extract<23:16>(v5949)
  t565 = extract<15:8>(v5949)
  t566 = extract<63:56>(v6219)
  t567 = extract<55:48>(v6219)
  t568 = extract<47:40>(v6219)
  t569 = extract<39:32>(v6219)
  t570 = extract<31:24>(v6219)
  t571 = extract<23:16>(v6219)
  t572 = extract<15:8>(v6219)
  t573 = extract<31:0>(v6115)
  t574 = (v6403 & 0xfffffff)
  t575 = extract<63:56>(v6508)
  t576 = extract<55:48>(v6508)
  t577 = extract<47:40>(v6508)
  t578 = extract<39:32>(v6508)
  t579 = extract<31:24>(v6508)
  t580 = extract<23:16>(v6508)
  t581 = extract<15:8>(v6508)
  t582 = extract<63:56>(v6584)
  t583 = extract<55:48>(v6584)
  t584 = extract<47:40>(v6584)
  t585 = extract<39:32>(v6584)
  t586 = extract<31:24>(v6584)
  t587 = extract<23:16>(v6584)
  t588 = extract<15:8>(v6584)
  t589 = extract<63:56>(v6775)
  t590 = extract<55:48>(v6775)
  t591 = extract<47:40>(v6775)
  t592 = extract<39:32>(v6775)
  t593 = extract<31:24>(v6775)
  t594 = extract<23:16>(v6775)
  t595 = extract<15:8>(v6775)
  t596 = extract<63:56>(v6874)
  t597 = extract<55:48>(v6874)
  t598 = extract<47:40>(v6874)
  t599 = extract<39:32>(v6874)
  t600 = extract<31:24>(v6874)
  t601 = extract<23:16>(v6874)
  t602 = extract<15:8>(v6874)
  t603 = extract<63:56>(v6965)
  t604 = extract<55:48>(v6965)
  t605 = extract<47:40>(v6965)
  t606 = extract<39:32>(v6965)
  t607 = extract<31:24>(v6965)
  t608 = extract<23:16>(v6965)
  t609 = extract<15:8>(v6965)
  t610 = extract<63:56>(v7014)
  t611 = extract<55:48>(v7014)
  t612 = extract<47:40>(v7014)
  t613 = extract<39:32>(v7014)
  t614 = extract<31:24>(v7014)
  t615 = extract<23:16>(v7014)
  t616 = extract<15:8>(v7014)
  t617 = extract<63:56>(v7038)
  t618 = extract<55:48>(v7038)
  t619 = extract<47:40>(v7038)
  t620 = extract<39:32>(v7038)
  t621 = extract<31:24>(v7038)
  t622 = extract<23:16>(v7038)
  t623 = extract<15:8>(v7038)
  t624 = extract<63:56>(v7073)
  t625 = extract<55:48>(v7073)
  t626 = extract<47:40>(v7073)
  t627 = extract<39:32>(v7073)
  t628 = extract<31:24>(v7073)
  t629 = extract<23:16>(v7073)
  t630 = extract<15:8>(v7073)
  t631 = extract<63:56>(v7094)
  t632 = extract<55:48>(v7094)
  t633 = extract<47:40>(v7094)
  t634 = extract<39:32>(v7094)
  t635 = extract<31:24>(v7094)
  t636 = extract<23:16>(v7094)
  t637 = extract<15:8>(v7094)
  t638 = extract<63:56>(v7210)
  t639 = extract<55:48>(v7210)
  t640 = extract<47:40>(v7210)
  t641 = extract<39:32>(v7210)
  t642 = extract<31:24>(v7210)
  t643 = extract<23:16>(v7210)
  t644 = extract<15:8>(v7210)
  t645 = extract<63:56>(v7245)
  t646 = extract<55:48>(v7245)
  t647 = extract<47:40>(v7245)
  t648 = extract<39:32>(v7245)
  t649 = extract<31:24>(v7245)
  t650 = extract<23:16>(v7245)
  t651 = extract<15:8>(v7245)
  t652 = extract<63:56>(v7402)
  t653 = extract<55:48>(v7402)
  t654 = extract<47:40>(v7402)
  t655 = extract<39:32>(v7402)
  t656 = extract<31:24>(v7402)
  t657 = extract<23:16>(v7402)
  t658 = extract<15:8>(v7402)
  t659 = extract<63:56>(v7669)
  t660 = extract<55:48>(v7669)
  t661 = extract<47:40>(v7669)
  t662 = extract<39:32>(v7669)
  t663 = extract<31:24>(v7669)
  t664 = extract<23:16>(v7669)
  t665 = extract<15:8>(v7669)
  t666 = extract<63:56>(v7736)
  t667 = extract<55:48>(v7736)
  t668 = extract<47:40>(v7736)
  t669 = extract<39:32>(v7736)
  t670 = extract<31:24>(v7736)
  t671 = extract<23:16>(v7736)
  t672 = extract<15:8>(v7736)
  t673 = extract<63:56>(v7781)
  t674 = extract<55:48>(v7781)
  t675 = extract<47:40>(v7781)
  t676 = extract<39:32>(v7781)
  t677 = extract<31:24>(v7781)
  t678 = extract<23:16>(v7781)
  t679 = extract<15:8>(v7781)
  t680 = extract<63:56>(v7944)
  t681 = extract<55:48>(v7944)
  t682 = extract<47:40>(v7944)
  t683 = extract<39:32>(v7944)
  t684 = extract<31:24>(v7944)
  t685 = extract<23:16>(v7944)
  t686 = extract<15:8>(v7944)
  t687 = extract<63:56>(v7930)
  t688 = extract<55:48>(v7930)
  t689 = extract<47:40>(v7930)
  t690 = extract<39:32>(v7930)
  t691 = extract<31:24>(v7930)
  t692 = extract<23:16>(v7930)
  t693 = extract<15:8>(v7930)
  t694 = extract<63:56>(v7906)
  t695 = extract<55:48>(v7906)
  t696 = extract<47:40>(v7906)
  t697 = extract<39:32>(v7906)
  t698 = extract<31:24>(v7906)
  t699 = extract<23:16>(v7906)
  t700 = extract<15:8>(v7906)
  t701 = extract<63:56>(v7928)
  t702 = extract<55:48>(v7928)
  t703 = extract<47:40>(v7928)
  t704 = extract<39:32>(v7928)
  t705 = extract<31:24>(v7928)
  t706 = extract<23:16>(v7928)
  t707 = extract<15:8>(v7928)
  t708 = extract<63:56>(v7946)
  t709 = extract<55:48>(v7946)
  t710 = extract<47:40>(v7946)
  t711 = extract<39:32>(v7946)
  t712 = extract<31:24>(v7946)
  t713 = extract<23:16>(v7946)
  t714 = extract<15:8>(v7946)
  t715 = extract<63:56>(v7936)
  t716 = extract<55:48>(v7936)
  t717 = extract<47:40>(v7936)
  t718 = extract<39:32>(v7936)
  t719 = extract<31:24>(v7936)
  t720 = extract<23:16>(v7936)
  t721 = extract<15:8>(v7936)
  t722 = (extract<31:0>(v8277) * 0xcdddc476)
  t723 = (v8300 ^ 0xffffffff)
  t724 = (v8307 - 0xe2eaae55)
  t725 = extract<63:56>(v8290)
  t726 = extract<55:48>(v8290)
  t727 = extract<47:40>(v8290)
  t728 = extract<39:32>(v8290)
  t729 = extract<31:24>(v8290)
  t730 = extract<23:16>(v8290)
  t731 = extract<15:8>(v8290)
  t732 = extract<63:56>(v8229)
  t733 = extract<55:48>(v8229)
  t734 = extract<47:40>(v8229)
  t735 = extract<39:32>(v8229)
  t736 = extract<31:24>(v8229)
  t737 = extract<23:16>(v8229)
  t738 = extract<15:8>(v8229)
  t739 = extract<63:56>(v8301)
  t740 = extract<55:48>(v8301)
  t741 = extract<47:40>(v8301)
  t742 = extract<39:32>(v8301)
  t743 = extract<31:24>(v8300)
  t744 = extract<23:16>(v8300)
  t745 = extract<15:8>(v8300)
  t746 = extract<63:56>(v8482)
  t747 = extract<55:48>(v8482)
  t748 = extract<47:40>(v8482)
  t749 = extract<39:32>(v8482)
  t750 = extract<31:24>(v8482)
  t751 = extract<23:16>(v8482)
  t752 = extract<15:8>(v8482)
  t753 = extract<63:56>(v8532)
  t754 = extract<55:48>(v8532)
  t755 = extract<47:40>(v8532)
  t756 = extract<39:32>(v8532)
  t757 = extract<31:24>(v8532)
  t758 = extract<23:16>(v8532)
  t759 = extract<15:8>(v8532)
  t760 = (v8737 & v8722)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e9fb7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426ea5be: mov rbp, rsp
    rbp = v2770;

    // 0x1426ea5c8: mov rax, r12
    rax = v2673;

    // 0x1426ea5cb: mov r13, qword ptr [r12 + 0xe8]
    r13 = v2051;

    // 0x1426ea5da: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1426ea5e2: mov rdx, rax
    rdx = v2792;

    // 0x1426ea5e5: lea rax, [r13 + 0x1c]
    rax = t1;

    // 0x1426ea5e9: shr r13, 0x28
    r13 = t2;

    // 0x1426ea5f7: and rcx, rax
    rcx = t3;

    // 0x1426ea5fe: adc r13d, 0
    r13 = t4;

    // 0x1426ea602: shl r13, 0x28
    r13 = t5;

    // 0x1426ea606: or r13, rcx
    r13 = t6;

    // 0x1426ea63f: sub rax, r13
    rax = t7;

    // 0x1426ea642: imul rax, rcx
    rax = v2922;

    // 0x1426ea64a: mov r10, rcx
    r10 = v2918;

    // 0x1426ea67e: mov r15, rdx
    r15 = v2809;

    // 0x1426ea6a4: mov rsi, rcx
    rsi = v3024;

    // 0x1426ea6a7: mov r8, rcx
    r8 = v3024;

    // 0x1426ea6aa: xor rsi, rax
    rsi = v3028;

    // 0x1426ea6b1: mov rdx, rsi
    rdx = v3041;

    // 0x1426ea6bd: mov rdi, rsi
    rdi = v3041;

    // 0x1426ea6d2: mov r9, rdi
    r9 = v3083;

    // 0x1426ea6df: mov rsi, r8
    rsi = v3032;

    // 0x1426ea6e2: xor rsi, rax
    rsi = v3089;

    // 0x1426ea6e9: mov rdx, rsi
    rdx = v3100;

    // 0x1426ea6f0: mov rdi, rsi
    rdi = v3100;

    // 0x1426ea71f: mov rbx, r8
    rbx = v3032;

    // 0x1426ea729: mov rdi, r8
    rdi = v3032;

    // 0x1426ea72c: xor rdi, rsi
    rdi = v3160;

    // 0x1426ea733: mov rdx, rdi
    rdx = v3184;

    // 0x1426ea73a: mov r8, rdi
    r8 = v3184;

    // 0x1426ea78e: mov rdi, rbx
    rdi = v3162;

    // 0x1426ea791: xor rdi, rsi
    rdi = v3302;

    // 0x1426ea798: mov rdx, rdi
    rdx = v3313;

    // 0x1426ea79f: mov r8, rdi
    r8 = v3313;

    // 0x1426ea7da: mov rax, qword ptr [r15 + 0x158]
    rax = v2059;

    // 0x1426ea7eb: mov rdi, rax
    rdi = v3407;

    // 0x1426ea7ee: mov r8, rax
    r8 = v3407;

    // 0x1426ea7f1: xor rdi, rdx
    rdi = t8;

    // 0x1426ea7f4: imul rdi, rdx
    rdi = t9;

    // 0x1426ea7f8: mov rsi, rdi
    rsi = v3422;

    // 0x1426ea7fb: shr rsi, 0x3c
    rsi = t10;

    // 0x1426ea80a: mov rax, rdi
    rax = v3422;

    // 0x1426ea810: shr rax, cl
    rax = t11;

    // 0x1426ea813: mov ecx, esi
    rcx = t12;

    // 0x1426ea815: shr rax, cl
    rax = t13;

    // 0x1426ea818: xor rax, rdi
    rax = t14;

    // 0x1426ea81b: imul rax, rdx
    rax = t15;

    // 0x1426ea829: mov rdi, r8
    rdi = v3413;

    // 0x1426ea82c: mov r14, r8
    r14 = v3413;

    // 0x1426ea82f: xor rdi, rdx
    rdi = t16;

    // 0x1426ea832: imul rdi, rdx
    rdi = t17;

    // 0x1426ea836: mov rsi, rdi
    rsi = v3497;

    // 0x1426ea839: shr rsi, 0x3c
    rsi = t18;

    // 0x1426ea83d: mov r8, rdi
    r8 = v3497;

    // 0x1426ea843: shr r8, cl
    r8 = t19;

    // 0x1426ea846: mov ecx, esi
    rcx = t20;

    // 0x1426ea848: shr r8, cl
    r8 = t21;

    // 0x1426ea84b: xor r8, rdi
    r8 = t22;

    // 0x1426ea84e: imul r8, rdx
    r8 = t23;

    // 0x1426ea852: xor rax, r8
    rax = t24;

    // 0x1426ea855: mov r9, r8
    r9 = v3538;

    // 0x1426ea862: xor rdi, rax
    rdi = t25;

    // 0x1426ea86f: mov rbx, r14
    rbx = v3488;

    // 0x1426ea876: mov rdx, r14
    rdx = v3488;

    // 0x1426ea879: xor rdx, rax
    rdx = t26;

    // 0x1426ea87c: imul rdx, rax
    rdx = t27;

    // 0x1426ea880: mov rsi, rdx
    rsi = v3584;

    // 0x1426ea883: shr rsi, 0x3c
    rsi = t28;

    // 0x1426ea887: mov r8, rdx
    r8 = v3584;

    // 0x1426ea894: shr r8, cl
    r8 = t29;

    // 0x1426ea897: mov ecx, esi
    rcx = t30;

    // 0x1426ea899: shr r8, cl
    r8 = t31;

    // 0x1426ea89c: xor r8, rdx
    r8 = t32;

    // 0x1426ea89f: imul r8, rax
    r8 = t33;

    // 0x1426ea8a3: xor r8, r9
    r8 = t34;

    // 0x1426ea8a6: mov r10, r9
    r10 = v3549;

    // 0x1426ea8ba: xor rax, r8
    rax = t35;

    // 0x1426ea8ca: or rax, rdi
    rax = t36;

    // 0x1426ea8cd: sete al
    rax = t37;

    // 0x1426ea8da: mov r8, rbx
    r8 = v3562;

    // 0x1426ea8dd: xor r8, rdi
    r8 = t38;

    // 0x1426ea8e0: imul r8, rdi
    r8 = t39;

    // 0x1426ea8e4: mov rsi, r8
    rsi = v3704;

    // 0x1426ea8e7: shr rsi, 0x3c
    rsi = t40;

    // 0x1426ea8eb: mov r9, r8
    r9 = v3704;

    // 0x1426ea8f1: shr r9, cl
    r9 = t41;

    // 0x1426ea8f4: mov ecx, esi
    rcx = t42;

    // 0x1426ea8f6: shr r9, cl
    r9 = t43;

    // 0x1426ea8f9: xor r9, r8
    r9 = t44;

    // 0x1426ea8fc: imul r9, rdi
    r9 = t45;

    // 0x1426ea900: and al, r13b
    rax = t46;

    // 0x1426ea903: xor r9, r10
    r9 = t47;

    // 0x1426ea919: sete r15b
    r15 = t48;

    // 0x1426ea91d: movzx eax, al
    rax = t49;

    // 0x1426ea920: and r15d, eax
    r15 = t50;

    // 0x1426ea927: mov rax, qword ptr [rbp - 0x50]
    rax = v2809;

    // 0x1426ea92b: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x1426ea93c: mov rdi, rcx
    rdi = v3802;

    // 0x1426ea93f: mov r8, rcx
    r8 = v3802;

    // 0x1426ea942: xor rdi, rax
    rdi = v3804;

    // 0x1426ea949: mov rsi, rdi
    rsi = v3817;

    // 0x1426ea959: mov r10, rdi
    r10 = v3817;

    // 0x1426ea977: mov rdi, r8
    rdi = v3808;

    // 0x1426ea97a: mov r9, r8
    r9 = v3808;

    // 0x1426ea97d: xor rdi, rax
    rdi = v3878;

    // 0x1426ea984: mov rsi, rdi
    rsi = v3891;

    // 0x1426ea98b: mov r8, rdi
    r8 = v3891;

    // 0x1426ea9b9: mov r8, r9
    r8 = v3882;

    // 0x1426ea9bc: mov r14, r9
    r14 = v3882;

    // 0x1426ea9c3: xor r8, rax
    r8 = v3951;

    // 0x1426ea9ca: mov rsi, r8
    rsi = v3975;

    // 0x1426ea9d1: mov r9, r8
    r9 = v3975;

    // 0x1426eaa02: mov r13, qword ptr [rbp - 0x28]
    r13 = v2983;

    // 0x1426eaa0c: sete bl
    rbx = t51;

    // 0x1426eaa19: mov r8, r14
    r8 = v3955;

    // 0x1426eaa1c: xor r8, rdi
    r8 = v4070;

    // 0x1426eaa23: mov rsi, r8
    rsi = v4081;

    // 0x1426eaa2a: mov r9, r8
    r9 = v4081;

    // 0x1426eaa3e: and bl, r13b
    rbx = t51;

    // 0x1426eaa65: mov rdi, rdx
    rdi = v4155;

    // 0x1426eaa68: or rdi, r15
    rdi = v3782;

    // 0x1426eaa84: or rax, rcx
    rax = v4206;

    // 0x1426eaa87: or rax, rdi
    rax = t52;

    // 0x1426eaa91: or rax, qword ptr [rbp - 0x20]
    rax = t53;

    // 0x1426eaa95: or rax, qword ptr [rbp - 0x40]
    rax = v4244;

    // 0x1426eaaa3: imul rcx, rax
    rcx = t54;

    // 0x1426eaab1: add rax, rcx
    rax = t55;

    // 0x1426eaab4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2809;

    // 0x1426eaac7: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1426eaadc: imul r15, rax
    r15 = t56;

    // 0x1426eaae0: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1426eaaea: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1426eaaf2: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x1426eab00: mov rax, qword ptr [rcx + 0xa8]
    rax = v2315;

    // 0x1426eab0b: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x1426eab19: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x1426eab24: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1426eab2f: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2853;

    // 0x1426eab36: mov rax, qword ptr [rbp - 0x10]
    rax = v2930;

    // 0x1426eab44: lea ecx, [r11 + r15]
    rcx = t57;

    // 0x1426eab48: mov edi, ecx
    rdi = t57;

    // 0x1426eab4a: sub ecx, r8d
    rcx = t57;

    // 0x1426eab4d: sub ecx, r8d
    rcx = t57;

    // 0x1426eab5c: and edi, r9d
    rdi = t58;

    // 0x1426eab5f: and ecx, r9d
    rcx = t59;

    // 0x1426eab6e: mov edx, r15d
    rdx = t60;

    // 0x1426eab71: shr edx, 0xd
    rdx = t61;

    // 0x1426eab74: add esi, edx
    rsi = t61;

    // 0x1426eab82: seta al
    rax = t62;

    // 0x1426eab8f: add esi, eax
    rsi = t63;

    // 0x1426eab91: mov edi, esi
    rdi = t63;

    // 0x1426eab93: and edi, r9d
    rdi = t64;

    // 0x1426eab96: sub esi, ebx
    rsi = t63;

    // 0x1426eab98: sub esi, r10d
    rsi = t63;

    // 0x1426eab9b: and r9d, esi
    r9 = t65;

    // 0x1426eab9e: shl esi, 0xd
    rsi = t66;

    // 0x1426eaba1: or esi, ecx
    rsi = t67;

    // 0x1426eaba7: mov ecx, r15d
    rcx = t68;

    // 0x1426eabaa: shr ecx, 0x1a
    rcx = t69;

    // 0x1426eabb5: seta r14b
    r14 = t70;

    // 0x1426eabb9: add edx, eax
    rdx = t71;

    // 0x1426eabc1: sete dl
    rdx = t72;

    // 0x1426eabc4: and al, dl
    rax = t73;

    // 0x1426eabc6: or al, r14b
    rax = t74;

    // 0x1426eabcd: seta dl
    rdx = t75;

    // 0x1426eabe7: add cl, r11b
    rcx = t76;

    // 0x1426eabea: add cl, al
    rcx = t77;

    // 0x1426eabec: sub cl, r10b
    rcx = t77;

    // 0x1426eabef: movzx eax, cl
    rax = t78;

    // 0x1426eabf2: shl eax, 0x1a
    rax = t79;

    // 0x1426eabf5: and esi, 0x3ffffff
    rsi = t80;

    // 0x1426eabfb: or esi, eax
    rsi = t81;

    // 0x1426eabfd: mov rax, qword ptr [rbp - 0x10]
    rax = v2930;

    // 0x1426eac05: mov rax, qword ptr [rbp - 0x30]
    rax = v4349;

    // 0x1426eac30: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v4819;

    // 0x1426eac58: mov rdx, r13
    rdx = v4790;

    // 0x1426eac5e: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2964;

    // 0x1426eac65: imul rsi, r8
    rsi = v4858;

    // 0x1426eacd7: imul rdx, r8
    rdx = v5002;

    // 0x1426eacfb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2983;

    // 0x1426eacff: imul r13, rcx
    r13 = v4966;

    // 0x1426ead03: imul rsi, rcx
    rsi = v5041;

    // 0x1426ead2b: mov rax, r15
    rax = v4306;

    // 0x1426ead2e: xor rax, r11
    rax = t82;

    // 0x1426ead31: imul rax, r11
    rax = t83;

    // 0x1426ead35: mov rdi, rax
    rdi = v5104;

    // 0x1426ead38: shr rdi, 0x3c
    rdi = t84;

    // 0x1426ead47: mov rdx, rax
    rdx = v5104;

    // 0x1426ead4c: shr rdx, cl
    rdx = t85;

    // 0x1426ead4f: mov ecx, edi
    rcx = t86;

    // 0x1426ead51: shr rdx, cl
    rdx = t87;

    // 0x1426ead54: xor rdx, rax
    rdx = t88;

    // 0x1426ead61: mov r8, r15
    r8 = v4306;

    // 0x1426ead64: xor r8, r10
    r8 = t89;

    // 0x1426ead67: imul r8, r10
    r8 = t90;

    // 0x1426ead6b: mov rdi, r8
    rdi = v5173;

    // 0x1426ead6e: shr rdi, 0x3c
    rdi = t91;

    // 0x1426ead72: mov rax, r8
    rax = v5173;

    // 0x1426ead77: shr rax, cl
    rax = t92;

    // 0x1426ead7a: mov ecx, edi
    rcx = t93;

    // 0x1426ead7c: shr rax, cl
    rax = t94;

    // 0x1426ead7f: imul rdx, r11
    rdx = t95;

    // 0x1426ead8d: mov r14, r15
    r14 = v4306;

    // 0x1426ead90: xor r14, rbx
    r14 = t96;

    // 0x1426ead93: imul r14, rbx
    r14 = t97;

    // 0x1426ead97: mov rdi, r14
    rdi = v5222;

    // 0x1426ead9a: shr rdi, 0x3c
    rdi = t98;

    // 0x1426ead9e: mov r11, r14
    r11 = v5222;

    // 0x1426eada3: shr r11, cl
    r11 = t99;

    // 0x1426eada6: mov ecx, edi
    rcx = t100;

    // 0x1426eada8: shr r11, cl
    r11 = t101;

    // 0x1426eadab: xor rax, r8
    rax = t102;

    // 0x1426eadae: imul rax, r10
    rax = t103;

    // 0x1426eadb2: mov r10, rax
    r10 = v5263;

    // 0x1426eadb5: xor r11, r14
    r11 = t104;

    // 0x1426eadb8: imul r11, rbx
    r11 = t105;

    // 0x1426eadbc: xor r11, rdx
    r11 = t106;

    // 0x1426eadc9: mov r8, r15
    r8 = v4306;

    // 0x1426eadcc: xor r8, rax
    r8 = t107;

    // 0x1426eadcf: imul r8, rax
    r8 = t108;

    // 0x1426eadd3: mov rdi, r8
    rdi = v5298;

    // 0x1426eadd6: shr rdi, 0x3c
    rdi = t109;

    // 0x1426eadda: mov rbx, r8
    rbx = v5298;

    // 0x1426eaddf: shr rbx, cl
    rbx = t110;

    // 0x1426eade2: mov ecx, edi
    rcx = t111;

    // 0x1426eade4: shr rbx, cl
    rbx = t112;

    // 0x1426eadf1: xor rcx, r11
    rcx = t113;

    // 0x1426eadf4: xor rbx, r8
    rbx = t114;

    // 0x1426eadf7: imul rbx, rax
    rbx = t115;

    // 0x1426eadfb: xor rbx, rdx
    rbx = t116;

    // 0x1426eae08: xor rdi, rbx
    rdi = t117;

    // 0x1426eae0b: xor r10, rdx
    r10 = t118;

    // 0x1426eae1c: add rax, r10
    rax = t119;

    // 0x1426eae21: or rdi, rcx
    rdi = t120;

    // 0x1426eae24: sete bl
    rbx = t121;

    // 0x1426eae31: xor r15, r8
    r15 = t122;

    // 0x1426eae34: imul r15, r8
    r15 = t123;

    // 0x1426eae38: mov rdi, r15
    rdi = v5421;

    // 0x1426eae3b: shr rdi, 0x3c
    rdi = t124;

    // 0x1426eae3f: mov r11, r15
    r11 = v5421;

    // 0x1426eae44: shr r11, cl
    r11 = t125;

    // 0x1426eae47: mov ecx, edi
    rcx = t126;

    // 0x1426eae49: shr r11, cl
    r11 = t127;

    // 0x1426eae4c: xor r11, r15
    r11 = t128;

    // 0x1426eae4f: imul r11, r8
    r11 = t129;

    // 0x1426eae53: xor r11, rdx
    r11 = t130;

    // 0x1426eae65: sete dil
    rdi = t131;

    // 0x1426eae73: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3032;

    // 0x1426eae7a: xor rcx, rdx
    rcx = v5492;

    // 0x1426eae81: mov rsi, rcx
    rsi = v5503;

    // 0x1426eae88: mov r10, rcx
    r10 = v5503;

    // 0x1426eae8b: mov r8, rcx
    r8 = v5503;

    // 0x1426eae9c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4882;

    // 0x1426eaea5: and edi, ebx
    rdi = t132;

    // 0x1426eaebc: imul rax, rdi
    rax = t133;

    // 0x1426eaec0: mov r15, rdi
    r15 = v5552;

    // 0x1426eaed1: sub rsi, rax
    rsi = t134;

    // 0x1426eaed4: imul rsi, qword ptr [rbp - 0x20]
    rsi = v5607;

    // 0x1426eaed9: add rsi, rax
    rsi = t135;

    // 0x1426eaedc: mov rax, r10
    rax = v5570;

    // 0x1426eaedf: sub rax, rsi
    rax = t136;

    // 0x1426eaeec: add rdx, rax
    rdx = t137;

    // 0x1426eaef9: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3488;

    // 0x1426eaefd: xor rcx, rdi
    rcx = t138;

    // 0x1426eaf00: imul rcx, rdi
    rcx = t139;

    // 0x1426eaf04: mov rax, rcx
    rax = v5658;

    // 0x1426eaf07: shr rax, 0x3c
    rax = t140;

    // 0x1426eaf0b: mov r8, rcx
    r8 = v5658;

    // 0x1426eaf0e: mov r9, rcx
    r9 = v5658;

    // 0x1426eaf11: mov cl, byte ptr [rbp - 0x78]
    rcx = t141;

    // 0x1426eaf14: shr r8, cl
    r8 = t142;

    // 0x1426eaf17: mov ecx, eax
    rcx = t143;

    // 0x1426eaf19: shr r8, cl
    r8 = t144;

    // 0x1426eaf1c: mov r10, qword ptr [rbp - 0x40]
    r10 = v3389;

    // 0x1426eaf24: add rdx, rsi
    rdx = v5619;

    // 0x1426eaf27: xor r8, r9
    r8 = t145;

    // 0x1426eaf2a: imul r8, rdi
    r8 = t146;

    // 0x1426eaf2e: xor r8, qword ptr [rbp - 0x88]
    r8 = t147;

    // 0x1426eaf3f: sub rsi, rdx
    rsi = t148;

    // 0x1426eaf42: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4193;

    // 0x1426eaf46: imul rsi, rbx
    rsi = v5728;

    // 0x1426eaf4a: sub r8, rdx
    r8 = t149;

    // 0x1426eaf4d: sub r8, rsi
    r8 = t150;

    // 0x1426eaf5a: add rdi, r8
    rdi = t151;

    // 0x1426eaf67: mov r11, qword ptr [rbp - 0x60]
    r11 = v3882;

    // 0x1426eaf6b: mov r9, r11
    r9 = v5770;

    // 0x1426eaf6e: xor r9, r8
    r9 = v5768;

    // 0x1426eaf75: mov rax, r9
    rax = v5781;

    // 0x1426eaf7c: mov r14, r9
    r14 = v5781;

    // 0x1426eaf7f: mov cl, byte ptr [rbp - 1]
    rcx = t152;

    // 0x1426eaf9f: mov r8, qword ptr [rbp - 0x38]
    r8 = v3782;

    // 0x1426eafa3: imul rdi, r8
    rdi = t153;

    // 0x1426eafa7: lea rax, [rsi + rdi]
    rax = t154;

    // 0x1426eafab: add rax, rdx
    rax = t155;

    // 0x1426eafae: mov rcx, r14
    rcx = v5825;

    // 0x1426eafb1: sub rcx, rdx
    rcx = t156;

    // 0x1426eafb4: sub rcx, rsi
    rcx = t157;

    // 0x1426eafb7: sub rcx, rdi
    rcx = t158;

    // 0x1426eafc4: sub rdx, rax
    rdx = t159;

    // 0x1426eafc7: add rax, qword ptr [rbp - 0xe0]
    rax = t160;

    // 0x1426eafce: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4206;

    // 0x1426eafd5: imul rdx, r9
    rdx = v5887;

    // 0x1426eafd9: add rax, rdx
    rax = t161;

    // 0x1426eafdc: sub rcx, rdx
    rcx = t162;

    // 0x1426eafe9: add rdx, rcx
    rdx = t163;

    // 0x1426eafec: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4155;

    // 0x1426eaff7: add rdx, rax
    rdx = v5909;

    // 0x1426eaffa: mov r14, rdx
    r14 = v5941;

    // 0x1426eb02a: mov r11, qword ptr [rbp - 0x70]
    r11 = v4323;

    // 0x1426eb02e: sub r11, rdx
    r11 = v5989;

    // 0x1426eb03b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2888;

    // 0x1426eb03f: or rcx, rsi
    rcx = v6001;

    // 0x1426eb046: or rcx, r10
    rcx = v5694;

    // 0x1426eb04d: mov r10, r11
    r10 = v5991;

    // 0x1426eb050: add rdx, rcx
    rdx = v6046;

    // 0x1426eb053: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4349;

    // 0x1426eb057: sub rsi, rdx
    rsi = v6060;

    // 0x1426eb05d: imul rax, rbx
    rax = v6070;

    // 0x1426eb061: add rcx, rax
    rcx = v6078;

    // 0x1426eb064: sub r10, rcx
    r10 = t164;

    // 0x1426eb070: mov r13, qword ptr [rbp - 0x68]
    r13 = v4375;

    // 0x1426eb074: mov r11, r13
    r11 = v6115;

    // 0x1426eb077: shr r11, cl
    r11 = t165;

    // 0x1426eb081: mov rcx, r11
    rcx = v6119;

    // 0x1426eb084: sub rcx, rdx
    rcx = v6137;

    // 0x1426eb087: sub rcx, rax
    rcx = t166;

    // 0x1426eb08a: add rax, rdx
    rax = v6078;

    // 0x1426eb08d: mov rdx, r10
    rdx = v6090;

    // 0x1426eb090: imul rdx, r8
    rdx = t167;

    // 0x1426eb094: sub rcx, rdx
    rcx = t168;

    // 0x1426eb097: sub r10, rdx
    r10 = t169;

    // 0x1426eb09a: add rax, rdx
    rax = t170;

    // 0x1426eb09d: imul rcx, r9
    rcx = v6169;

    // 0x1426eb0a1: mov rdx, r10
    rdx = v6177;

    // 0x1426eb0a4: sub rdx, rcx
    rdx = t171;

    // 0x1426eb0a7: add rax, rcx
    rax = t172;

    // 0x1426eb0ae: add rax, rdx
    rax = v6207;

    // 0x1426eb0b1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2809;

    // 0x1426eb0c6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4291;

    // 0x1426eb0cd: imul rax, rdx
    rax = t173;

    // 0x1426eb0d1: mov rcx, r15
    rcx = v5592;

    // 0x1426eb0d4: imul rcx, rdx
    rcx = t174;

    // 0x1426eb0e2: imul r8, rcx
    r8 = t175;

    // 0x1426eb0e6: add r8, rax
    r8 = t176;

    // 0x1426eb0f3: imul rbx, rcx
    rbx = t177;

    // 0x1426eb10e: mov r10, rdx
    r10 = v6253;

    // 0x1426eb111: imul r10, rsi
    r10 = t178;

    // 0x1426eb115: add rax, r10
    rax = t179;

    // 0x1426eb122: add r11, rax
    r11 = t180;

    // 0x1426eb12f: imul rax, rdx
    rax = t181;

    // 0x1426eb136: imul rsi, rdx
    rsi = t182;

    // 0x1426eb17d: mov r15d, r13d
    r15 = t183;

    // 0x1426eb180: and r15d, r14d
    r15 = t184;

    // 0x1426eb183: add r15, r10
    r15 = t185;

    // 0x1426eb186: add r11, rbx
    r11 = t186;

    // 0x1426eb189: imul r11, qword ptr [rbp - 0x20]
    r11 = v6422;

    // 0x1426eb18e: sub rbx, r11
    rbx = t187;

    // 0x1426eb191: add rax, rbx
    rax = t188;

    // 0x1426eb194: add rsi, rbx
    rsi = t189;

    // 0x1426eb197: add r15, rbx
    r15 = t190;

    // 0x1426eb19a: add r11, r8
    r11 = t191;

    // 0x1426eb19d: mov r12, qword ptr [rbp - 0x40]
    r12 = v3389;

    // 0x1426eb1a5: sub rsi, rax
    rsi = v6450;

    // 0x1426eb1a8: sub r15, rax
    r15 = v6458;

    // 0x1426eb1ab: add r11, rax
    r11 = v6466;

    // 0x1426eb1ae: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3782;

    // 0x1426eb1b2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4193;

    // 0x1426eb1b6: or rcx, rdi
    rcx = t192;

    // 0x1426eb1bd: mov rax, rsi
    rax = v6480;

    // 0x1426eb1c0: imul rax, rcx
    rax = t193;

    // 0x1426eb1c4: sub r15, rax
    r15 = t194;

    // 0x1426eb1c7: sub rsi, rax
    rsi = t195;

    // 0x1426eb1ca: add r11, rax
    r11 = t196;

    // 0x1426eb1cd: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4206;

    // 0x1426eb1d4: imul r15, r13
    r15 = v6532;

    // 0x1426eb1d8: sub rsi, r15
    rsi = t197;

    // 0x1426eb1db: add r11, r15
    r11 = t198;

    // 0x1426eb1de: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4155;

    // 0x1426eb1e9: add r11, rsi
    r11 = v6570;

    // 0x1426eb1ec: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2809;

    // 0x1426eb1f4: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4918;

    // 0x1426eb1fb: or r14, qword ptr [rbp - 0x80]
    r14 = v6001;

    // 0x1426eb209: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3882;

    // 0x1426eb211: mov r10, qword ptr [rbp - 0x10]
    r10 = v5552;

    // 0x1426eb257: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4336;

    // 0x1426eb25e: sub r15, rbx
    r15 = v6665;

    // 0x1426eb261: or r14, rcx
    r14 = v6578;

    // 0x1426eb268: add r14, rbx
    r14 = v6663;

    // 0x1426eb26b: mov rcx, rsi
    rcx = v6592;

    // 0x1426eb275: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2794;

    // 0x1426eb27c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6339;

    // 0x1426eb283: sub r14, rsi
    r14 = t199;

    // 0x1426eb290: add rbx, r14
    rbx = t200;

    // 0x1426eb293: mov r14, qword ptr [rbp - 0x18]
    r14 = v6021;

    // 0x1426eb297: or r14, rdi
    r14 = v6506;

    // 0x1426eb29d: or r14, qword ptr [rbp - 0xc0]
    r14 = t201;

    // 0x1426eb2a4: or r14, r12
    r14 = v6745;

    // 0x1426eb2a7: mov rdi, r12
    rdi = v6474;

    // 0x1426eb2aa: imul r14, rbx
    r14 = t202;

    // 0x1426eb2bb: add rbx, r14
    rbx = t203;

    // 0x1426eb2d3: add r12, rdx
    r12 = v6618;

    // 0x1426eb2e4: add rax, r14
    rax = v6810;

    // 0x1426eb2e7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3275;

    // 0x1426eb2ef: add r12, rax
    r12 = v6824;

    // 0x1426eb2f2: sub r14, rax
    r14 = v6810;

    // 0x1426eb2ff: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6119;

    // 0x1426eb306: imul r10, rsi
    r10 = t204;

    // 0x1426eb30a: mov rax, qword ptr [rbp - 0x68]
    rax = v4375;

    // 0x1426eb30e: sub rsi, rax
    rsi = t205;

    // 0x1426eb311: sub r10, rax
    r10 = t206;

    // 0x1426eb314: imul rsi, r13
    rsi = v6854;

    // 0x1426eb318: add rax, rsi
    rax = t207;

    // 0x1426eb31f: sub r10, rsi
    r10 = t208;

    // 0x1426eb330: mov rax, rdi
    rax = v6759;

    // 0x1426eb333: or rax, rcx
    rax = v6822;

    // 0x1426eb336: mov rcx, rax
    rcx = v6913;

    // 0x1426eb340: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5552;

    // 0x1426eb344: mov rax, rdi
    rax = v6933;

    // 0x1426eb347: mov r15, qword ptr [rbp - 0x58]
    r15 = v4388;

    // 0x1426eb34b: imul rax, r15
    rax = t209;

    // 0x1426eb359: imul rsi, r15
    rsi = t210;

    // 0x1426eb367: mov rbx, rax
    rbx = v6939;

    // 0x1426eb36a: imul rax, rdx
    rax = t211;

    // 0x1426eb36e: add rsi, rax
    rsi = t212;

    // 0x1426eb371: imul rsi, rcx
    rsi = v6957;

    // 0x1426eb375: mov rcx, rsi
    rcx = v6965;

    // 0x1426eb38a: imul rsi, r15
    rsi = t213;

    // 0x1426eb38e: sub rax, rcx
    rax = t214;

    // 0x1426eb391: add rsi, rax
    rsi = t215;

    // 0x1426eb394: add r13, rsi
    r13 = t216;

    // 0x1426eb397: imul r13, qword ptr [rbp - 0x48]
    r13 = v7006;

    // 0x1426eb3b0: imul rcx, r15
    rcx = t217;

    // 0x1426eb3b8: imul r15, rdx
    r15 = t218;

    // 0x1426eb3bc: add r15, rax
    r15 = t219;

    // 0x1426eb3bf: add r9, rsi
    r9 = t220;

    // 0x1426eb3c2: sub r15, r13
    r15 = t221;

    // 0x1426eb3c9: mov rax, qword ptr [rbp - 0x38]
    rax = v3782;

    // 0x1426eb3cd: imul rax, r15
    rax = t222;

    // 0x1426eb3d5: sub r9, r13
    r9 = t223;

    // 0x1426eb3d8: sub r9, rax
    r9 = t224;

    // 0x1426eb3e5: add rax, r9
    rax = t225;

    // 0x1426eb3e8: mov r13, rax
    r13 = v7127;

    // 0x1426eb3f5: add rdx, qword ptr [rbp - 0x28]
    rdx = t226;

    // 0x1426eb3f9: mov rcx, rdi
    rcx = v6933;

    // 0x1426eb3fc: imul rdx, rdi
    rdx = t227;

    // 0x1426eb400: mov rax, qword ptr [rbp - 0xa8]
    rax = v5570;

    // 0x1426eb407: sub rax, rdx
    rax = t228;

    // 0x1426eb414: add rdi, rax
    rdi = t229;

    // 0x1426eb417: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3389;

    // 0x1426eb423: mov rax, qword ptr [rbp - 0x98]
    rax = v5825;

    // 0x1426eb42a: sub rax, rdx
    rax = t230;

    // 0x1426eb42d: sub rax, rdi
    rax = v7192;

    // 0x1426eb43a: add rdi, rax
    rdi = t231;

    // 0x1426eb44b: imul rax, rcx
    rax = t232;

    // 0x1426eb459: add r9, rax
    r9 = t233;

    // 0x1426eb45c: imul r9, qword ptr [rbp - 0x20]
    r9 = v7237;

    // 0x1426eb465: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6636;

    // 0x1426eb469: add rcx, r14
    rcx = v6836;

    // 0x1426eb474: add r11, r14
    r11 = v6836;

    // 0x1426eb477: sub r11, rcx
    r11 = v7285;

    // 0x1426eb47a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6508;

    // 0x1426eb482: sub rax, r9
    rax = t234;

    // 0x1426eb48d: sub rax, rsi
    rax = v7307;

    // 0x1426eb49a: add r9, rax
    r9 = t235;

    // 0x1426eb49d: imul r9, rdi
    r9 = t236;

    // 0x1426eb4a1: sub rax, r9
    rax = t237;

    // 0x1426eb4ae: add rdi, rax
    rdi = t238;

    // 0x1426eb4b1: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4206;

    // 0x1426eb4b8: imul rdi, rsi
    rdi = v7362;

    // 0x1426eb4bc: sub rax, rdi
    rax = t239;

    // 0x1426eb4c9: add r15, rax
    r15 = t240;

    // 0x1426eb4cc: mov rax, qword ptr [rbp - 0xd8]
    rax = v4155;

    // 0x1426eb4d7: mov rcx, r13
    rcx = v7135;

    // 0x1426eb4da: imul rcx, rsi
    rcx = v7400;

    // 0x1426eb4e5: mov r13, qword ptr [rbp - 0x58]
    r13 = v7073;

    // 0x1426eb4e9: sub r13, qword ptr [rbp - 0x38]
    r13 = t241;

    // 0x1426eb4ed: sub r13, rcx
    r13 = t242;

    // 0x1426eb4f8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7210;

    // 0x1426eb508: or rax, rsi
    rax = v7370;

    // 0x1426eb50b: add r8, r14
    r8 = v6836;

    // 0x1426eb50e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7270;

    // 0x1426eb512: add r12, rcx
    r12 = v7486;

    // 0x1426eb515: sub r8, rcx
    r8 = v7478;

    // 0x1426eb518: add r12, r11
    r12 = v7303;

    // 0x1426eb51b: sub r8, r11
    r8 = v7496;

    // 0x1426eb522: add r8, r12
    r8 = v7504;

    // 0x1426eb525: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2809;

    // 0x1426eb530: mov rax, qword ptr [rbp - 0x108]
    rax = v4276;

    // 0x1426eb548: mov rax, qword ptr [rbp - 0x10]
    rax = v5552;

    // 0x1426eb54c: imul rcx, rax
    rcx = t243;

    // 0x1426eb55a: mov r13, qword ptr [rbp - 0x118]
    r13 = v2996;

    // 0x1426eb577: add r14, r11
    r14 = v7570;

    // 0x1426eb596: add rax, r11
    rax = v7594;

    // 0x1426eb5af: add r12, r11
    r12 = v7594;

    // 0x1426eb5b2: add r14, rax
    r14 = v7612;

    // 0x1426eb5b5: sub r12, rax
    r12 = v7622;

    // 0x1426eb5c0: add r12, r14
    r12 = v7630;

    // 0x1426eb5ca: add r10, qword ptr [rbp - 0x68]
    r10 = v6874;

    // 0x1426eb5df: imul rbx, rax
    rbx = t244;

    // 0x1426eb5e3: add rbx, qword ptr [rbp - 0x48]
    rbx = t245;

    // 0x1426eb5e7: add rbx, qword ptr [rbp - 0x60]
    rbx = t246;

    // 0x1426eb5eb: add rbx, qword ptr [rbp - 0xc0]
    rbx = t247;

    // 0x1426eb5f2: add rbx, qword ptr [rbp - 0x38]
    rbx = t248;

    // 0x1426eb5f6: add rbx, qword ptr [rbp - 0xb8]
    rbx = t249;

    // 0x1426eb5fd: mov rax, qword ptr [rbp - 0x58]
    rax = v7435;

    // 0x1426eb601: add rax, rbx
    rax = v7726;

    // 0x1426eb60b: add rdx, qword ptr [rbp - 0xe0]
    rdx = t250;

    // 0x1426eb612: add rdx, qword ptr [rbp - 0x28]
    rdx = v7755;

    // 0x1426eb620: add rax, rdx
    rax = t251;

    // 0x1426eb623: add rax, qword ptr [rbp - 0x18]
    rax = v7773;

    // 0x1426eb62e: add rcx, qword ptr [rbp - 0xe8]
    rcx = t252;

    // 0x1426eb635: add rcx, qword ptr [rbp - 0x20]
    rcx = t253;

    // 0x1426eb639: add rcx, qword ptr [rbp - 0x40]
    rcx = v7808;

    // 0x1426eb63d: add rcx, r9
    rcx = t254;

    // 0x1426eb640: add rcx, rdi
    rcx = t255;

    // 0x1426eb643: add rcx, r15
    rcx = v7832;

    // 0x1426eb650: add rax, rcx
    rax = t256;

    // 0x1426eb653: add rax, qword ptr [rbp - 0xa0]
    rax = t257;

    // 0x1426eb65a: mov r12, rsi
    r12 = v7532;

    // 0x1426eb664: pop rbp
    rbp = v2057;

    // 0x140393c9f: mov rsp, r12
    rsp = v7866;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6219;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6584;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6686;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6775;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7524;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7545;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7650;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7669;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7736;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008ed4e: mov rax, rcx
    rax = v7894;

    // 0x14008ed5b: mov r10, rdx
    r10 = v7950;

    // 0x14008ed5e: imul r10, r9
    r10 = t258;

    // 0x14008ed62: mov r11, r10
    r11 = v8010;

    // 0x14008ed65: shr r11, 0x20
    r11 = t259;

    // 0x14008ed69: mov rcx, r10
    rcx = v8010;

    // 0x14008ed6c: shr rcx, 0x3c
    rcx = t260;

    // 0x14008ed70: shr r11, cl
    r11 = t261;

    // 0x14008ed73: xor r11, r10
    r11 = t262;

    // 0x14008ed76: imul r11, r9
    r11 = t263;

    // 0x14008ed7a: xor r11, rdx
    r11 = t264;

    // 0x14008ed7d: shl rax, 0x1c
    rax = t265;

    // 0x14008ed81: or rax, r8
    rax = t266;

    // 0x14008ed84: mov bl, byte ptr [rax + 8]
    rbx = t267;

    // 0x14008ed9a: imul rax, r11
    rax = t268;

    // 0x14008eda8: xor rcx, rdx
    rcx = t269;

    // 0x14008edab: xor rcx, rax
    rcx = t270;

    // 0x14008edb8: imul rax, r11
    rax = t271;

    // 0x14008edc3: sub rdx, rax
    rdx = t272;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8090;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8090;

    // 0x1400bd978: imul rdx, rax
    rdx = t273;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8235;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t274;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8235;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t275;

    // 0x1400bd98a: shr r15, cl
    r15 = t276;

    // 0x1400bd997: xor r15, rdx
    r15 = t277;

    // 0x1400bd99a: imul r15, rax
    r15 = t278;

    // 0x1400bd99e: xor r15, rsi
    r15 = t279;

    // 0x1400bd9a1: imul r14, r15
    r14 = t280;

    // 0x1400bd9ac: neg r14
    r14 = t281;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t282;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t282;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t283;

    // 0x1400bd9d4: imul rax, r15
    rax = t284;

    // 0x1400bd9df: neg rax
    rax = t285;

    // 0x1400bd9f0: imul rax, r15
    rax = t286;

    // 0x1400bd9fb: neg rax
    rax = t287;

    // 0x1400bda0c: imul rax, r15
    rax = t288;

    // 0x1400bda1a: xor r8, rsi
    r8 = t289;

    // 0x1400bda1d: xor r8, rax
    r8 = t290;

    // 0x1400bda3b: imul rax, r15
    rax = t291;

    // 0x1400bda46: sub r10, rax
    r10 = t292;

    // 0x14014ff78: mov rsi, r8
    rsi = v8375;

    // 0x14014ff7b: mov rax, rcx
    rax = v8391;

    // 0x14014ff88: mov r10, rsi
    r10 = v8482;

    // 0x14014ff8b: imul r10, r8
    r10 = t293;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8490;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t294;

    // 0x14014ff96: mov rcx, r10
    rcx = v8490;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t295;

    // 0x14014ff9d: shr rbx, cl
    rbx = t296;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8358;

    // 0x14014ffa3: xor rbx, r10
    rbx = t297;

    // 0x14014ffa6: imul rbx, r8
    rbx = t298;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t299;

    // 0x14014ffb1: or rax, r9
    rax = v8384;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t300;

    // 0x14014ffc9: neg rcx
    rcx = t301;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t302;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t303;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t304;

    // 0x14014fff8: imul rdx, rbx
    rdx = t305;

    // 0x140150003: sub r9, rdx
    r9 = t306;

    // 0x140150006: mov rdx, rax
    rdx = v8546;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v8609;

    // 0x140097d94: mov rax, rcx
    rax = v8586;

    // 0x140097da1: mov r10, rcx
    r10 = v8586;

    // 0x140097da4: imul r10, rdx
    r10 = t307;

    // 0x140097da8: mov rsi, r10
    rsi = v8667;

    // 0x140097dab: shr rsi, 0x20
    rsi = t308;

    // 0x140097daf: mov rcx, r10
    rcx = v8667;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t309;

    // 0x140097db6: shr rsi, cl
    rsi = t310;

    // 0x140097db9: xor rsi, r10
    rsi = t311;

    // 0x140097dbc: imul rsi, rdx
    rsi = t312;

    // 0x140097dc0: xor rsi, rax
    rsi = t313;

    // 0x140097dcd: imul rax, rsi
    rax = t314;

    // 0x140097ddb: xor rcx, rax
    rcx = t315;

    // 0x140097de8: imul rax, rsi
    rax = t316;

    // 0x140097df6: xor r11, rax
    r11 = t317;

    // 0x140097e03: imul rax, rsi
    rax = t318;

    // 0x140097e11: xor rsi, rax
    rsi = t319;

    // 0x140097e14: mov r10, rcx
    r10 = v8722;

    // 0x140097e1c: mov rax, r10
    rax = v8759;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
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
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t334;
    *(uint8_t*)0x7fff001fee96 = t335;
    *(uint8_t*)0x7fff001fee95 = t336;
    *(uint8_t*)0x7fff001fee94 = t337;
    *(uint8_t*)0x7fff001fee93 = t338;
    *(uint8_t*)0x7fff001fee92 = t339;
    *(uint8_t*)0x7fff001fee91 = t340;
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
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t341;
    *(uint8_t*)0x7fff001feece = t342;
    *(uint8_t*)0x7fff001feecd = t343;
    *(uint8_t*)0x7fff001feecc = t344;
    *(uint8_t*)0x7fff001feecb = t345;
    *(uint8_t*)0x7fff001feeca = t346;
    *(uint8_t*)0x7fff001feec9 = t347;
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
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t355;
    *(uint8_t*)0x7fff001fef2e = t356;
    *(uint8_t*)0x7fff001fef2d = t357;
    *(uint8_t*)0x7fff001fef2c = t358;
    *(uint8_t*)0x7fff001fef2b = t359;
    *(uint8_t*)0x7fff001fef2a = t360;
    *(uint8_t*)0x7fff001fef29 = t361;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t362;
    *(uint8_t*)0x7fff001fef3e = t363;
    *(uint8_t*)0x7fff001fef3d = t364;
    *(uint8_t*)0x7fff001fef3c = t365;
    *(uint8_t*)0x7fff001fef3b = t366;
    *(uint8_t*)0x7fff001fef3a = t367;
    *(uint8_t*)0x7fff001fef39 = t368;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t369;
    *(uint8_t*)0x7fff001fef46 = t370;
    *(uint8_t*)0x7fff001fef45 = t371;
    *(uint8_t*)0x7fff001fef44 = t372;
    *(uint8_t*)0x7fff001fef43 = t373;
    *(uint8_t*)0x7fff001fef42 = t374;
    *(uint8_t*)0x7fff001fef41 = t375;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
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

    // 0x14040656c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e9fc8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e9fd9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426ea5bd: push rbp
    *(uint8_t*)0x7fff001fee37 = t376;
    *(uint8_t*)0x7fff001fee36 = t377;
    *(uint8_t*)0x7fff001fee35 = t378;
    *(uint8_t*)0x7fff001fee34 = t379;
    *(uint8_t*)0x7fff001fee33 = t380;
    *(uint8_t*)0x7fff001fee32 = t381;
    *(uint8_t*)0x7fff001fee31 = t382;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426ea5d3: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t404;
    *(uint8_t*)0x7fff001fed6e = t405;
    *(uint8_t*)0x7fff001fed6d = t406;
    *(uint8_t*)0x7fff001fed6c = t407;
    *(uint8_t*)0x7fff001fed6b = t408;
    *(uint8_t*)0x7fff001fed6a = t409;
    *(uint8_t*)0x7fff001fed69 = t410;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x1426ea5fa: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = t411;

    // 0x1426ea5fe: adc r13d, 0
    *(bytes<0>*)<sym> = t412;

    // 0x1426ea609: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t413;
    *(uint8_t*)0x7fff001fed3e = t414;
    *(uint8_t*)0x7fff001fed3d = t415;
    *(uint8_t*)0x7fff001fed3c = t416;
    *(uint8_t*)0x7fff001fed3b = t417;
    *(uint8_t*)0x7fff001fed3a = t418;
    *(uint8_t*)0x7fff001fed39 = t419;
    *(uint64_t*)0x7fff001fed38 = v2853;

    // 0x1426ea61c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x722c87731f16cfcd;

    // 0x1426ea622: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2888;

    // 0x1426ea632: cmp r12, rax
    *(bytes<0>*)<sym> = 0x722c87731f16cfce;

    // 0x1426ea646: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t420;
    *(uint8_t*)0x7fff001fee26 = t421;
    *(uint8_t*)0x7fff001fee25 = t422;
    *(uint8_t*)0x7fff001fee24 = t423;
    *(uint8_t*)0x7fff001fee23 = t424;
    *(uint8_t*)0x7fff001fee22 = t425;
    *(uint8_t*)0x7fff001fee21 = t426;
    *(uint64_t*)0x7fff001fee20 = v2930;

    // 0x1426ea65a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x310e2e9e955d6e06;

    // 0x1426ea66d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x16f69cceded8f5f4;

    // 0x1426ea673: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2983;

    // 0x1426ea681: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x1426ea685: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2996;

    // 0x1426ea722: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3032;

    // 0x1426ea740: mov dword ptr [rbp - 0x98], r11d
    *(uint32_t*)0x7fff001fed98 = 0xe544a48e;

    // 0x1426ea759: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3087;

    // 0x1426ea770: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v2945;

    // 0x1426ea77a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3275;

    // 0x1426ea7c6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf81436672d87e8d4;

    // 0x1426ea7d6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3389;

    // 0x1426ea813: mov ecx, esi
    *(bytes<0>*)<sym> = t427;

    // 0x1426ea846: mov ecx, esi
    *(bytes<0>*)<sym> = t428;

    // 0x1426ea872: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t429;
    *(uint8_t*)0x7fff001fedb6 = t430;
    *(uint8_t*)0x7fff001fedb5 = t431;
    *(uint8_t*)0x7fff001fedb4 = t432;
    *(uint8_t*)0x7fff001fedb3 = t433;
    *(uint8_t*)0x7fff001fedb2 = t434;
    *(uint8_t*)0x7fff001fedb1 = t435;
    *(uint64_t*)0x7fff001fedb0 = v3488;

    // 0x1426ea897: mov ecx, esi
    *(bytes<0>*)<sym> = t436;

    // 0x1426ea8a9: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t437;
    *(uint8_t*)0x7fff001fedae = t438;
    *(uint8_t*)0x7fff001fedad = t439;
    *(uint8_t*)0x7fff001fedac = t440;
    *(uint8_t*)0x7fff001fedab = t441;
    *(uint8_t*)0x7fff001fedaa = t442;
    *(uint8_t*)0x7fff001feda9 = t443;
    *(uint64_t*)0x7fff001feda8 = v3549;

    // 0x1426ea8c0: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2964;

    // 0x1426ea8f4: mov ecx, esi
    *(bytes<0>*)<sym> = t444;

    // 0x1426ea910: cmp r9, rcx
    *(bytes<0>*)<sym> = t445;

    // 0x1426ea91d: movzx eax, al
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x1426ea920: and r15d, eax
    *(bytes<0>*)<sym> = t448;

    // 0x1426ea923: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t449;
    *(uint8_t*)0x7fff001fedfe = t450;
    *(uint8_t*)0x7fff001fedfd = t451;
    *(uint8_t*)0x7fff001fedfc = t452;
    *(uint8_t*)0x7fff001fedfb = t453;
    *(uint8_t*)0x7fff001fedfa = t454;
    *(uint8_t*)0x7fff001fedf9 = t455;
    *(uint64_t*)0x7fff001fedf8 = v3782;

    // 0x1426ea9bf: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3882;

    // 0x1426ea9d6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x1426ea9eb: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xbf;
    *(uint8_t*)0x7fff001fed36 = 0x63;
    *(uint8_t*)0x7fff001fed35 = 0xbb;
    *(uint8_t*)0x7fff001fed34 = 0x9e;
    *(uint8_t*)0x7fff001fed33 = 0xf6;
    *(uint8_t*)0x7fff001fed32 = 0x22;
    *(uint8_t*)0x7fff001fed31 = 0xa7;
    *(uint64_t*)0x7fff001fed30 = v3874;

    // 0x1426eaa4e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x986dbb6ecee62921;

    // 0x1426eaa5e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4155;

    // 0x1426eaa6b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t456;
    *(uint8_t*)0x7fff001fed76 = t457;
    *(uint8_t*)0x7fff001fed75 = t458;
    *(uint8_t*)0x7fff001fed74 = t459;
    *(uint8_t*)0x7fff001fed73 = t453;
    *(uint8_t*)0x7fff001fed72 = t454;
    *(uint8_t*)0x7fff001fed71 = t455;
    *(uint64_t*)0x7fff001fed70 = v4175;

    // 0x1426eaa76: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4193;

    // 0x1426eaa7d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4206;

    // 0x1426eaa8a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t460;
    *(uint8_t*)0x7fff001fed26 = t461;
    *(uint8_t*)0x7fff001fed25 = t462;
    *(uint8_t*)0x7fff001fed24 = t463;
    *(uint8_t*)0x7fff001fed23 = t464;
    *(uint8_t*)0x7fff001fed22 = t465;
    *(uint8_t*)0x7fff001fed21 = t466;
    *(uint64_t*)0x7fff001fed20 = v4226;

    // 0x1426eaac0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4276;

    // 0x1426eaacb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t467;
    *(uint8_t*)0x7fff001feda6 = t468;
    *(uint8_t*)0x7fff001feda5 = t469;
    *(uint8_t*)0x7fff001feda4 = t470;
    *(uint8_t*)0x7fff001feda3 = t471;
    *(uint8_t*)0x7fff001feda2 = t472;
    *(uint8_t*)0x7fff001feda1 = t473;
    *(uint64_t*)0x7fff001feda0 = v4291;

    // 0x1426eaae3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xcf;
    *(uint8_t*)0x7fff001fed56 = 0xaf;
    *(uint8_t*)0x7fff001fed55 = 0x83;
    *(uint8_t*)0x7fff001fed54 = 0x41;
    *(uint8_t*)0x7fff001fed53 = 0x20;
    *(uint8_t*)0x7fff001fed52 = 0x9b;
    *(uint8_t*)0x7fff001fed51 = 0x53;
    *(uint64_t*)0x7fff001fed50 = v4310;

    // 0x1426eaaee: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t474;
    *(uint8_t*)0x7fff001fedc6 = t475;
    *(uint8_t*)0x7fff001fedc5 = t476;
    *(uint8_t*)0x7fff001fedc4 = t477;
    *(uint8_t*)0x7fff001fedc3 = t478;
    *(uint8_t*)0x7fff001fedc2 = t479;
    *(uint8_t*)0x7fff001fedc1 = t480;
    *(uint64_t*)0x7fff001fedc0 = v4323;

    // 0x1426eaaf9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t481;
    *(uint8_t*)0x7fff001fed7e = t482;
    *(uint8_t*)0x7fff001fed7d = t483;
    *(uint8_t*)0x7fff001fed7c = t484;
    *(uint8_t*)0x7fff001fed7b = t485;
    *(uint8_t*)0x7fff001fed7a = t486;
    *(uint8_t*)0x7fff001fed79 = t487;
    *(uint64_t*)0x7fff001fed78 = v4336;

    // 0x1426eab07: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4349;

    // 0x1426eab12: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v4362;

    // 0x1426eab20: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t488;
    *(uint8_t*)0x7fff001fedce = t489;
    *(uint8_t*)0x7fff001fedcd = t490;
    *(uint8_t*)0x7fff001fedcc = t491;
    *(uint8_t*)0x7fff001fedcb = t492;
    *(uint8_t*)0x7fff001fedca = t493;
    *(uint8_t*)0x7fff001fedc9 = t494;
    *(uint64_t*)0x7fff001fedc8 = v4375;

    // 0x1426eab2b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t495;
    *(uint8_t*)0x7fff001fedde = t496;
    *(uint8_t*)0x7fff001feddd = t497;
    *(uint8_t*)0x7fff001feddc = t498;
    *(uint8_t*)0x7fff001feddb = t499;
    *(uint8_t*)0x7fff001fedda = t500;
    *(uint8_t*)0x7fff001fedd9 = t501;
    *(uint64_t*)0x7fff001fedd8 = v4388;

    // 0x1426eab44: lea ecx, [r11 + r15]
    *(bytes<0>*)<sym> = t502;

    // 0x1426eab5c: and edi, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x1426eab5f: and ecx, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x1426eab6e: mov edx, r15d
    *(bytes<0>*)<sym> = t502;

    // 0x1426eab71: shr edx, 0xd
    *(bytes<0>*)<sym> = t504;

    // 0x1426eab7e: cmp r10w, di
    *(bytes<0>*)<sym> = t505;

    // 0x1426eab88: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426eab8f: add esi, eax
    *(bytes<0>*)<sym> = t506;

    // 0x1426eab93: and edi, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x1426eab9b: and r9d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x1426eab9e: shl esi, 0xd
    *(bytes<0>*)<sym> = t509;

    // 0x1426eaba1: or esi, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x1426eaba7: mov ecx, r15d
    *(bytes<0>*)<sym> = t502;

    // 0x1426eabaa: shr ecx, 0x1a
    *(bytes<0>*)<sym> = t511;

    // 0x1426eabb1: cmp r14w, di
    *(bytes<0>*)<sym> = t512;

    // 0x1426eabb9: add edx, eax
    *(bytes<0>*)<sym> = t506;

    // 0x1426eabbb: test edx, 0x1fff
    *(bytes<0>*)<sym> = t513;

    // 0x1426eabc9: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426eabd5: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426eabef: movzx eax, cl
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x1426eabf2: shl eax, 0x1a
    *(bytes<0>*)<sym> = t516;

    // 0x1426eabf5: and esi, 0x3ffffff
    *(bytes<0>*)<sym> = t517;

    // 0x1426eabfb: or esi, eax
    *(bytes<0>*)<sym> = t518;

    // 0x1426eac01: mov dword ptr [rax + r13], esi
    *(uint8_t*)0x7fff001fed13 = t519;
    *(uint8_t*)0x7fff001fed12 = t520;
    *(uint8_t*)0x7fff001fed11 = t521;
    *(uint8_t*)0x7fff001fed10 = t522;
    *(uint32_t*)0x7fff001fed10 = v4771;

    // 0x1426eac6c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4882;

    // 0x1426eac7c: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x16f69cceded8f5f3;

    // 0x1426eac83: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4918;

    // 0x1426ead4f: mov ecx, edi
    *(bytes<0>*)<sym> = t523;

    // 0x1426ead7a: mov ecx, edi
    *(bytes<0>*)<sym> = t524;

    // 0x1426eada6: mov ecx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x1426eade2: mov ecx, edi
    *(bytes<0>*)<sym> = t526;

    // 0x1426eae0e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t527;
    *(uint8_t*)0x7fff001fee0e = t528;
    *(uint8_t*)0x7fff001fee0d = t529;
    *(uint8_t*)0x7fff001fee0c = t530;
    *(uint8_t*)0x7fff001fee0b = t531;
    *(uint8_t*)0x7fff001fee0a = t532;
    *(uint8_t*)0x7fff001fee09 = t533;
    *(uint64_t*)0x7fff001fee08 = v5368;

    // 0x1426eae47: mov ecx, edi
    *(bytes<0>*)<sym> = t534;

    // 0x1426eae62: cmp r11, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x1426eaea0: mov qword ptr [r13 + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xed;
    *(uint64_t*)0x7fff001ff008 = v5085;

    // 0x1426eaea5: and edi, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x1426eaeb5: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x38;
    *(uint8_t*)0x7fff001fed8d = 0xdf;
    *(uint8_t*)0x7fff001fed8c = 0x54;
    *(uint8_t*)0x7fff001fed8b = 0xa9;
    *(uint8_t*)0x7fff001fed8a = 0xbc;
    *(uint8_t*)0x7fff001fed89 = 0xc4;
    *(uint64_t*)0x7fff001fed88 = v5570;

    // 0x1426eaec3: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t537;
    *(uint8_t*)0x7fff001fee26 = t538;
    *(uint8_t*)0x7fff001fee25 = t539;
    *(uint8_t*)0x7fff001fee24 = t540;
    *(uint8_t*)0x7fff001fee23 = t541;
    *(uint8_t*)0x7fff001fee22 = t542;
    *(uint8_t*)0x7fff001fee21 = t543;
    *(uint64_t*)0x7fff001fee20 = v5552;

    // 0x1426eaf17: mov ecx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x1426eaf98: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x20;
    *(uint8_t*)0x7fff001fed9e = 0xfc;
    *(uint8_t*)0x7fff001fed9d = 0x34;
    *(uint8_t*)0x7fff001fed9c = 0xdf;
    *(uint8_t*)0x7fff001fed9b = 0xf8;
    *(uint8_t*)0x7fff001fed9a = 0x2c;
    *(uint8_t*)0x7fff001fed99 = 0xf3;
    *(uint64_t*)0x7fff001fed98 = v5825;

    // 0x1426eaffd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t545;
    *(uint8_t*)0x7fff001fed96 = t546;
    *(uint8_t*)0x7fff001fed95 = t547;
    *(uint8_t*)0x7fff001fed94 = t548;
    *(uint8_t*)0x7fff001fed93 = t549;
    *(uint8_t*)0x7fff001fed92 = t550;
    *(uint8_t*)0x7fff001fed91 = t551;
    *(uint64_t*)0x7fff001fed90 = v5941;

    // 0x1426eb037: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6001;

    // 0x1426eb042: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6021;

    // 0x1426eb07a: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t552;
    *(uint8_t*)0x7fff001fedae = t553;
    *(uint8_t*)0x7fff001fedad = t554;
    *(uint8_t*)0x7fff001fedac = t555;
    *(uint8_t*)0x7fff001fedab = t556;
    *(uint8_t*)0x7fff001fedaa = t557;
    *(uint8_t*)0x7fff001feda9 = t558;
    *(uint64_t*)0x7fff001feda8 = v6119;

    // 0x1426eb0b5: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v5949;

    // 0x1426eb0b8: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v6219;

    // 0x1426eb147: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x8;
    *(uint8_t*)0x7fff001feda6 = 0xf1;
    *(uint8_t*)0x7fff001feda5 = 0xf2;
    *(uint8_t*)0x7fff001feda4 = 0xa1;
    *(uint8_t*)0x7fff001feda3 = 0x99;
    *(uint8_t*)0x7fff001feda2 = 0x8b;
    *(uint8_t*)0x7fff001feda1 = 0xe9;
    *(uint64_t*)0x7fff001feda0 = v6339;

    // 0x1426eb15b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x40;
    *(uint8_t*)0x7fff001fedc6 = 0xcb;
    *(uint8_t*)0x7fff001fedc5 = 0xee;
    *(uint8_t*)0x7fff001fedc4 = 0xa6;
    *(uint8_t*)0x7fff001fedc3 = 0xea;
    *(uint8_t*)0x7fff001fedc2 = 0x92;
    *(uint8_t*)0x7fff001fedc1 = 0x65;
    *(uint64_t*)0x7fff001fedc0 = v6359;

    // 0x1426eb17d: mov r15d, r13d
    *(bytes<0>*)<sym> = t573;

    // 0x1426eb180: and r15d, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x1426eb1b9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t575;
    *(uint8_t*)0x7fff001fedbe = t576;
    *(uint8_t*)0x7fff001fedbd = t577;
    *(uint8_t*)0x7fff001fedbc = t578;
    *(uint8_t*)0x7fff001fedbb = t579;
    *(uint8_t*)0x7fff001fedba = t580;
    *(uint8_t*)0x7fff001fedb9 = t581;
    *(uint64_t*)0x7fff001fedb8 = v6508;

    // 0x1426eb1f0: mov qword ptr [rsi + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t582;
    *(uint8_t*)0x7fff001fee76 = t583;
    *(uint8_t*)0x7fff001fee75 = t584;
    *(uint8_t*)0x7fff001fee74 = t585;
    *(uint8_t*)0x7fff001fee73 = t586;
    *(uint8_t*)0x7fff001fee72 = t587;
    *(uint8_t*)0x7fff001fee71 = t588;
    *(uint64_t*)0x7fff001fee70 = v6584;

    // 0x1426eb235: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6636;

    // 0x1426eb26e: mov qword ptr [rsi + 0x88], r14
    *(uint64_t*)0x7fff001feec8 = v6686;

    // 0x1426eb2be: mov qword ptr [rcx + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v6775;

    // 0x1426eb31b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t596;
    *(uint8_t*)0x7fff001fedce = t597;
    *(uint8_t*)0x7fff001fedcd = t598;
    *(uint8_t*)0x7fff001fedcc = t599;
    *(uint8_t*)0x7fff001fedcb = t600;
    *(uint8_t*)0x7fff001fedca = t601;
    *(uint8_t*)0x7fff001fedc9 = t602;
    *(uint64_t*)0x7fff001fedc8 = v6874;

    // 0x1426eb339: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6913;

    // 0x1426eb378: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t603;
    *(uint8_t*)0x7fff001fedd6 = t604;
    *(uint8_t*)0x7fff001fedd5 = t605;
    *(uint8_t*)0x7fff001fedd4 = t606;
    *(uint8_t*)0x7fff001fedd3 = t607;
    *(uint8_t*)0x7fff001fedd2 = t608;
    *(uint8_t*)0x7fff001fedd1 = t609;
    *(uint64_t*)0x7fff001fedd0 = v6965;

    // 0x1426eb39c: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t610;
    *(uint8_t*)0x7fff001fed76 = t611;
    *(uint8_t*)0x7fff001fed75 = t612;
    *(uint8_t*)0x7fff001fed74 = t613;
    *(uint8_t*)0x7fff001fed73 = t614;
    *(uint8_t*)0x7fff001fed72 = t615;
    *(uint8_t*)0x7fff001fed71 = t616;
    *(uint64_t*)0x7fff001fed70 = v7014;

    // 0x1426eb3b4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t617;
    *(uint8_t*)0x7fff001fedee = t618;
    *(uint8_t*)0x7fff001feded = t619;
    *(uint8_t*)0x7fff001fedec = t620;
    *(uint8_t*)0x7fff001fedeb = t621;
    *(uint8_t*)0x7fff001fedea = t622;
    *(uint8_t*)0x7fff001fede9 = t623;
    *(uint64_t*)0x7fff001fede8 = v7038;

    // 0x1426eb3c5: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t624;
    *(uint8_t*)0x7fff001fedde = t625;
    *(uint8_t*)0x7fff001feddd = t626;
    *(uint8_t*)0x7fff001feddc = t627;
    *(uint8_t*)0x7fff001feddb = t628;
    *(uint8_t*)0x7fff001fedda = t629;
    *(uint8_t*)0x7fff001fedd9 = t630;
    *(uint64_t*)0x7fff001fedd8 = v7073;

    // 0x1426eb3d1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t631;
    *(uint8_t*)0x7fff001fedfe = t632;
    *(uint8_t*)0x7fff001fedfd = t633;
    *(uint8_t*)0x7fff001fedfc = t634;
    *(uint8_t*)0x7fff001fedfb = t635;
    *(uint8_t*)0x7fff001fedfa = t636;
    *(uint8_t*)0x7fff001fedf9 = t637;
    *(uint64_t*)0x7fff001fedf8 = v7094;

    // 0x1426eb41f: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7175;

    // 0x1426eb43d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t638;
    *(uint8_t*)0x7fff001fee1e = t639;
    *(uint8_t*)0x7fff001fee1d = t640;
    *(uint8_t*)0x7fff001fee1c = t641;
    *(uint8_t*)0x7fff001fee1b = t642;
    *(uint8_t*)0x7fff001fee1a = t643;
    *(uint8_t*)0x7fff001fee19 = t644;
    *(uint64_t*)0x7fff001fee18 = v7210;

    // 0x1426eb461: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t645;
    *(uint8_t*)0x7fff001fee16 = t646;
    *(uint8_t*)0x7fff001fee15 = t647;
    *(uint8_t*)0x7fff001fee14 = t648;
    *(uint8_t*)0x7fff001fee13 = t649;
    *(uint8_t*)0x7fff001fee12 = t650;
    *(uint8_t*)0x7fff001fee11 = t651;
    *(uint64_t*)0x7fff001fee10 = v7245;

    // 0x1426eb470: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7270;

    // 0x1426eb489: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7315;

    // 0x1426eb4de: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t652;
    *(uint8_t*)0x7fff001fed7e = t653;
    *(uint8_t*)0x7fff001fed7d = t654;
    *(uint8_t*)0x7fff001fed7c = t655;
    *(uint8_t*)0x7fff001fed7b = t656;
    *(uint8_t*)0x7fff001fed7a = t657;
    *(uint8_t*)0x7fff001fed79 = t658;
    *(uint64_t*)0x7fff001fed78 = v7402;

    // 0x1426eb4f4: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7435;

    // 0x1426eb500: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7452;

    // 0x1426eb529: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7524;

    // 0x1426eb537: mov qword ptr [rsi + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7545;

    // 0x1426eb5c3: mov qword ptr [rsi + 0x128], r12
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7650;

    // 0x1426eb5ce: mov qword ptr [rsi + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t659;
    *(uint8_t*)0x7fff001fef96 = t660;
    *(uint8_t*)0x7fff001fef95 = t661;
    *(uint8_t*)0x7fff001fef94 = t662;
    *(uint8_t*)0x7fff001fef93 = t663;
    *(uint8_t*)0x7fff001fef92 = t664;
    *(uint8_t*)0x7fff001fef91 = t665;
    *(uint64_t*)0x7fff001fef90 = v7669;

    // 0x1426eb604: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t666;
    *(uint8_t*)0x7fff001fefb6 = t667;
    *(uint8_t*)0x7fff001fefb5 = t668;
    *(uint8_t*)0x7fff001fefb4 = t669;
    *(uint8_t*)0x7fff001fefb3 = t670;
    *(uint8_t*)0x7fff001fefb2 = t671;
    *(uint8_t*)0x7fff001fefb1 = t672;
    *(uint64_t*)0x7fff001fefb0 = v7736;

    // 0x1426eb627: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v7781;

    // 0x140393ca2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x140393ca7;

    // 0x140393caf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x140393cb3;

    // 0x14008ed48: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v7914;

    // 0x14008ed49: push rbx
    *(uint8_t*)0x7fff001fefef = t680;
    *(uint8_t*)0x7fff001fefee = t681;
    *(uint8_t*)0x7fff001fefed = t682;
    *(uint8_t*)0x7fff001fefec = t683;
    *(uint8_t*)0x7fff001fefeb = t684;
    *(uint8_t*)0x7fff001fefea = t685;
    *(uint8_t*)0x7fff001fefe9 = t686;
    *(uint64_t*)0x7fff001fefe8 = v7944;

    // 0x14008edc6: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xed;
    *(uint64_t*)0x7fff001fefb8 = 0x14008edc8;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefb7 = t687;
    *(uint8_t*)0x7fff001fefb6 = t688;
    *(uint8_t*)0x7fff001fefb5 = t689;
    *(uint8_t*)0x7fff001fefb4 = t690;
    *(uint8_t*)0x7fff001fefb3 = t691;
    *(uint8_t*)0x7fff001fefb2 = t692;
    *(uint8_t*)0x7fff001fefb1 = t693;
    *(uint64_t*)0x7fff001fefb0 = v7930;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fefaf = t694;
    *(uint8_t*)0x7fff001fefae = t695;
    *(uint8_t*)0x7fff001fefad = t696;
    *(uint8_t*)0x7fff001fefac = t697;
    *(uint8_t*)0x7fff001fefab = t698;
    *(uint8_t*)0x7fff001fefaa = t699;
    *(uint8_t*)0x7fff001fefa9 = t700;
    *(uint64_t*)0x7fff001fefa8 = v7906;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fefa7 = t701;
    *(uint8_t*)0x7fff001fefa6 = t702;
    *(uint8_t*)0x7fff001fefa5 = t703;
    *(uint8_t*)0x7fff001fefa4 = t704;
    *(uint8_t*)0x7fff001fefa3 = t705;
    *(uint8_t*)0x7fff001fefa2 = t706;
    *(uint8_t*)0x7fff001fefa1 = t707;
    *(uint64_t*)0x7fff001fefa0 = v7928;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v7904;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8073;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef8f = t708;
    *(uint8_t*)0x7fff001fef8e = t709;
    *(uint8_t*)0x7fff001fef8d = t710;
    *(uint8_t*)0x7fff001fef8c = t711;
    *(uint8_t*)0x7fff001fef8b = t712;
    *(uint8_t*)0x7fff001fef8a = t713;
    *(uint8_t*)0x7fff001fef89 = t714;
    *(uint64_t*)0x7fff001fef88 = v7946;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef87 = t715;
    *(uint8_t*)0x7fff001fef86 = t716;
    *(uint8_t*)0x7fff001fef85 = t717;
    *(uint8_t*)0x7fff001fef84 = t718;
    *(uint8_t*)0x7fff001fef83 = t719;
    *(uint8_t*)0x7fff001fef82 = t720;
    *(uint8_t*)0x7fff001fef81 = t721;
    *(uint64_t*)0x7fff001fef80 = v7936;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef7f = t680;
    *(uint8_t*)0x7fff001fef7e = t681;
    *(uint8_t*)0x7fff001fef7d = t682;
    *(uint8_t*)0x7fff001fef7c = t683;
    *(uint8_t*)0x7fff001fef7b = t684;
    *(uint8_t*)0x7fff001fef7a = t685;
    *(uint8_t*)0x7fff001fef79 = t686;
    *(uint64_t*)0x7fff001fef78 = v8071;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t722;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t723;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t724;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xb;
    *(uint8_t*)0x7fff001fef19 = 0xda;
    *(uint64_t*)0x7fff001fef18 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = t725;
    *(uint8_t*)0x7fff001fef16 = t726;
    *(uint8_t*)0x7fff001fef15 = t727;
    *(uint8_t*)0x7fff001fef14 = t728;
    *(uint8_t*)0x7fff001fef13 = t729;
    *(uint8_t*)0x7fff001fef12 = t730;
    *(uint8_t*)0x7fff001fef11 = t731;
    *(uint64_t*)0x7fff001fef10 = v8290;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = t732;
    *(uint8_t*)0x7fff001fef0e = t733;
    *(uint8_t*)0x7fff001fef0d = t734;
    *(uint8_t*)0x7fff001fef0c = t735;
    *(uint8_t*)0x7fff001fef0b = t736;
    *(uint8_t*)0x7fff001fef0a = t737;
    *(uint8_t*)0x7fff001fef09 = t738;
    *(uint64_t*)0x7fff001fef08 = v8229;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = t708;
    *(uint8_t*)0x7fff001fef06 = t709;
    *(uint8_t*)0x7fff001fef05 = t710;
    *(uint8_t*)0x7fff001fef04 = t711;
    *(uint8_t*)0x7fff001fef03 = t712;
    *(uint8_t*)0x7fff001fef02 = t713;
    *(uint8_t*)0x7fff001fef01 = t714;
    *(uint64_t*)0x7fff001fef00 = v7946;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = t739;
    *(uint8_t*)0x7fff001feefe = t740;
    *(uint8_t*)0x7fff001feefd = t741;
    *(uint8_t*)0x7fff001feefc = t742;
    *(uint8_t*)0x7fff001feefb = t743;
    *(uint8_t*)0x7fff001feefa = t744;
    *(uint8_t*)0x7fff001feef9 = t745;
    *(uint64_t*)0x7fff001feef8 = v8301;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = t746;
    *(uint8_t*)0x7fff001feec6 = t747;
    *(uint8_t*)0x7fff001feec5 = t748;
    *(uint8_t*)0x7fff001feec4 = t749;
    *(uint8_t*)0x7fff001feec3 = t750;
    *(uint8_t*)0x7fff001feec2 = t751;
    *(uint8_t*)0x7fff001feec1 = t752;
    *(uint64_t*)0x7fff001feec0 = v8482;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8519;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = t753;
    *(uint8_t*)0x7fff001feeb6 = t754;
    *(uint8_t*)0x7fff001feeb5 = t755;
    *(uint8_t*)0x7fff001feeb4 = t756;
    *(uint8_t*)0x7fff001feeb3 = t757;
    *(uint8_t*)0x7fff001feeb2 = t758;
    *(uint8_t*)0x7fff001feeb1 = t759;
    *(uint64_t*)0x7fff001feeb0 = v8532;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t760;
```

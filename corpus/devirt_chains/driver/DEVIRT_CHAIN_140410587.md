# Devirtualized pseudocode — chain driver_140410587

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140410587` |
| seed | `0xb38af599fb33b3b3` |
| insns_emulated | `3394` |
| expected_insns | `688` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc21aa0e2de68c7d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 694 |
| raw mem_writes | 6159 |
| stmts after lifting | 1703 |
| constant-only writes before fold | 890 |
| constant-only writes after fold  | 890 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 385 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x203e7b6b0ec27c
   rcx = 0xd83126716f6442e2
   rdx = 0xc21aa0e2de68b364
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc21aa0e2de68c7d8
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v2908 ^ v2403)
    t3 = (v3329 ^ v3327)
    t4 = (v3331 * v3327)
    t5 = (v3342 >> 0x3c)
    t6 = (v3351 >> 0x20)
    t7 = (v3353 >> (zext<64>(extract<7:0>(v3344)) & 0x3f))
    t8 = (v3360 ^ v3338)
    t9 = (v3376 ^ v3374)
   t10 = (v3378 * v3374)
   t11 = (v3389 >> 0x3c)
   t12 = (v3398 >> 0x20)
   t13 = (v3400 >> (zext<64>(extract<7:0>(v3391)) & 0x3f))
   t14 = (v3367 * v3327)
   t15 = (v3407 ^ v3385)
   t16 = (v3418 * v3374)
   t17 = (v3425 ^ v3414)
   t18 = (v3438 ^ v3436)
   t19 = (v3440 * v3436)
   t20 = (v3451 >> 0x3c)
   t21 = (v3460 >> 0x20)
   t22 = (v3462 >> (zext<64>(extract<7:0>(v3453)) & 0x3f))
   t23 = (v3476 + v3429)
   t24 = (v3469 ^ v3447)
   t25 = (v3486 * v3436)
   t26 = (v3493 ^ v3414)
   t27 = (v3504 ^ v3497)
   t28 = (v3515 ^ v3513)
   t29 = (v3528 * v3513)
   t30 = (v3539 >> 0x3c)
   t31 = (v3548 >> 0x20)
   t32 = (v3550 >> (zext<64>(extract<7:0>(v3541)) & 0x3f))
   t33 = (v3557 ^ v3535)
   t34 = (v3564 * v3513)
   t35 = (v3571 ^ v3414)
   t36 = (v3582 ^ v3575)
   t37 = (v3584 | v3506)
   t38 = concat(0x0, ((v3618 == 1) ? 0x1 : 0x0))
   t39 = (v3624 ^ v3622)
   t40 = (v3626 * v3622)
   t41 = (v3637 >> 0x3c)
   t42 = (v3646 >> 0x20)
   t43 = (v3648 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t44 = (v3655 ^ v3633)
   t45 = (v3662 * v3622)
   t46 = (v3669 ^ v3414)
   t47 = concat(0x0, ((v3695 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3699)
   t49 = (v3700 * v3478)
   t50 = (v3920 - v3707)
   t51 = (v3922 + 0x83056)
   t52 = (v4128 + v3707)
   t53 = (v3707 + v3938)
   t54 = (v4157 - v4149)
   t55 = (v4167 + v4159)
   t56 = (v4179 ^ v4177)
   t57 = (v4181 * v4177)
   t58 = (v4192 >> 0x3c)
   t59 = (v4201 >> 0x20)
   t60 = (v4203 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
   t61 = (v4210 ^ v4188)
   t62 = (v4226 ^ v4224)
   t63 = (v4228 * v4224)
   t64 = (v4239 >> 0x3c)
   t65 = (v4248 >> 0x20)
   t66 = (v4250 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
   t67 = (v4217 * v4177)
   t68 = (v4257 ^ v4235)
   t69 = (v4268 * v4224)
   t70 = (v4275 ^ v4264)
   t71 = (v4288 ^ v4286)
   t72 = (v4290 * v4286)
   t73 = (v4301 >> 0x3c)
   t74 = (v4310 >> 0x20)
   t75 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t76 = (v4326 ^ v4279)
   t77 = (v4319 ^ v4297)
   t78 = (v4335 * v4286)
   t79 = (v4342 ^ v4264)
   t80 = (v4353 ^ v4346)
   t81 = (v4355 | v4328)
   t82 = (v4371 ^ v4369)
   t83 = (v4373 * v4369)
   t84 = (v4384 >> 0x3c)
   t85 = (v4393 >> 0x20)
   t86 = (v4395 >> (zext<64>(extract<7:0>(v4386)) & 0x3f))
   t87 = (v4402 ^ v4380)
   t88 = (v4409 * v4369)
   t89 = (v4416 ^ v4264)
   t90 = (v4427 ^ v4420)
   t91 = (v4470 - v4462)
   t92 = (v4429 | v4362)
   t93 = concat(0x0, ((v4509 == 1) ? 0x1 : 0x0))
   t94 = (v4517 ^ v4515)
   t95 = (v4519 * v4515)
   t96 = (v4530 >> 0x3c)
   t97 = (v4539 >> 0x20)
   t98 = (v4541 >> (zext<64>(extract<7:0>(v4532)) & 0x3f))
   t99 = zext<?>(v4555)
  t100 = (v4548 ^ v4526)
  t101 = (v4574 * v4515)
  t102 = (v4581 ^ v4264)
  t103 = (v4603 - v4462)
  t104 = (v4605 - v4493)
  t105 = (v4621 + v4613)
  t106 = (v4623 * v4556)
  t107 = (v4493 + v4631)
  t108 = (v4635 + v4462)
  t109 = (v4656 - v4648)
  t110 = (v4668 ^ v4666)
  t111 = (v4670 * v4666)
  t112 = (v4681 >> 0x3c)
  t113 = (v4690 >> 0x20)
  t114 = (v4692 >> (zext<64>(extract<7:0>(v4683)) & 0x3f))
  t115 = (v4699 ^ v4677)
  t116 = (v4715 ^ v4713)
  t117 = (v4717 * v4713)
  t118 = (v4728 >> 0x3c)
  t119 = (v4737 >> 0x20)
  t120 = (v4739 >> (zext<64>(extract<7:0>(v4730)) & 0x3f))
  t121 = (v4706 * v4666)
  t122 = (v4746 ^ v4724)
  t123 = (v4757 * v4713)
  t124 = (v4764 ^ v4753)
  t125 = (v4777 ^ v4775)
  t126 = (v4779 * v4775)
  t127 = (v4790 >> 0x3c)
  t128 = (v4799 >> 0x20)
  t129 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
  t130 = (v4815 ^ v4768)
  t131 = (v4808 ^ v4786)
  t132 = (v4824 * v4775)
  t133 = (v4831 ^ v4753)
  t134 = (v4842 ^ v4835)
  t135 = (v4844 | v4817)
  t136 = (v4860 ^ v4858)
  t137 = (v4862 * v4858)
  t138 = (v4873 >> 0x3c)
  t139 = (v4882 >> 0x20)
  t140 = (v4884 >> (zext<64>(extract<7:0>(v4875)) & 0x3f))
  t141 = (v4891 ^ v4869)
  t142 = (v4898 * v4858)
  t143 = (v4905 ^ v4753)
  t144 = (v4916 ^ v4909)
  t145 = (v4918 | v4851)
  t146 = concat(0x0, ((v4965 == 1) ? 0x1 : 0x0))
  t147 = (v4973 ^ v4971)
  t148 = (v4975 * v4971)
  t149 = (v4986 >> 0x3c)
  t150 = (v4995 >> 0x20)
  t151 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
  t152 = (v5004 ^ v4982)
  t153 = (v5018 * v4971)
  t154 = (v5025 ^ v4753)
  t155 = (v5029 - v4462)
  t156 = (v5036 - v4493)
  t157 = (v5044 - v4631)
  t158 = (v5068 + v5060)
  t159 = (v3938 + v4130)
  t160 = (v5086 + v4635)
  t161 = (v5110 + v5102)
  t162 = (v3174 - v5156)
  t163 = (v5175 + v5156)
  t164 = (v5366 | v4480)
  t165 = (v5375 - v5179)
  t166 = (v5377 * v5368)
  t167 = (v5544 - v5179)
  t168 = (v5582 - v5385)
  t169 = (v5590 + v5575)
  t170 = (v5385 + v5179)
  t171 = (v5679 - v5681)
  t172 = (v5671 - v5714)
  t173 = (v5760 ^ v5714)
  t174 = (v5775 - v5777)
  t175 = (v5777 - v5810)
  t176 = (v5812 * v5368)
  t177 = (v5768 - v5810)
  t178 = (v5810 + v5820)
  t179 = (v5824 - v5820)
  t180 = (v5882 + v4585)
  t181 = (v5932 + v5930)
  t182 = (v5934 * v5960)
  t183 = (v5952 + v5962)
  t184 = (v5989 + v4130)
  t185 = (v6064 * v5960)
  t186 = (v6056 - v6072)
  t187 = (v6084 + v6076)
  t188 = (v6104 + v6098)
  t189 = (v6140 + v6072)
  t190 = (v6172 + v6164)
  t191 = (v6174 + v5626)
  t192 = (v6330 * v6328)
  t193 = (v6336 >> 0x20)
  t194 = (v6345 >> 0x3c)
  t195 = (v6338 >> (zext<64>(extract<7:0>(v6347)) & 0x3f))
  t196 = (v6354 ^ v6332)
  t197 = (v6361 * v6328)
  t198 = (v6368 ^ v6326)
  t199 = concat(extract<63:8>(v6266), 0x0)
  t200 = (v6383 * v6372)
  t201 = (v6389 ^ v6326)
  t202 = (v6391 ^ v6385)
  t203 = (v6405 * v6372)
  t204 = (v6411 - v6407)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2805)
  t290 = extract<55:48>(v2805)
  t291 = extract<47:40>(v2805)
  t292 = extract<39:32>(v2805)
  t293 = extract<31:24>(v2805)
  t294 = extract<23:16>(v2805)
  t295 = extract<15:8>(v2805)
  t296 = extract<63:56>(v2916)
  t297 = extract<55:48>(v2916)
  t298 = extract<47:40>(v2916)
  t299 = extract<39:32>(v2916)
  t300 = extract<31:24>(v2916)
  t301 = extract<23:16>(v2916)
  t302 = extract<15:8>(v2916)
  t303 = extract<63:56>(v3161)
  t304 = extract<55:48>(v3161)
  t305 = extract<47:40>(v3161)
  t306 = extract<39:32>(v3161)
  t307 = extract<31:24>(v3161)
  t308 = extract<23:16>(v3161)
  t309 = extract<15:8>(v3161)
  t310 = extract<63:56>(v3202)
  t311 = extract<55:48>(v3202)
  t312 = extract<47:40>(v3202)
  t313 = extract<39:32>(v3202)
  t314 = extract<31:24>(v3202)
  t315 = extract<23:16>(v3202)
  t316 = extract<15:8>(v3202)
  t317 = extract<63:56>(v3215)
  t318 = extract<55:48>(v3215)
  t319 = extract<47:40>(v3215)
  t320 = extract<39:32>(v3215)
  t321 = extract<31:24>(v3215)
  t322 = extract<23:16>(v3215)
  t323 = extract<15:8>(v3215)
  t324 = extract<63:56>(v3159)
  t325 = extract<55:48>(v3159)
  t326 = extract<47:40>(v3159)
  t327 = extract<39:32>(v3159)
  t328 = extract<31:24>(v3159)
  t329 = extract<23:16>(v3159)
  t330 = extract<15:8>(v3159)
  t331 = (v3673 - v3680)
  t332 = (extract<31:0>(v3697) & extract<31:0>(v3620))
  t333 = extract<63:56>(v4130)
  t334 = extract<55:48>(v4130)
  t335 = extract<47:40>(v4130)
  t336 = extract<39:32>(v4130)
  t337 = extract<31:24>(v4130)
  t338 = extract<23:16>(v4130)
  t339 = extract<15:8>(v4130)
  t340 = (extract<31:0>(v4513) & 0x1)
  t341 = extract<63:56>(v4556)
  t342 = extract<55:48>(v4556)
  t343 = extract<47:40>(v4556)
  t344 = extract<39:32>(v4556)
  t345 = extract<31:24>(v4555)
  t346 = extract<23:16>(v4555)
  t347 = extract<15:8>(v4555)
  t348 = extract<63:56>(v4585)
  t349 = extract<55:48>(v4585)
  t350 = extract<47:40>(v4585)
  t351 = extract<39:32>(v4585)
  t352 = extract<31:24>(v4585)
  t353 = extract<23:16>(v4585)
  t354 = extract<15:8>(v4585)
  t355 = extract<63:56>(v4635)
  t356 = extract<55:48>(v4635)
  t357 = extract<47:40>(v4635)
  t358 = extract<39:32>(v4635)
  t359 = extract<31:24>(v4635)
  t360 = extract<23:16>(v4635)
  t361 = extract<15:8>(v4635)
  t362 = extract<63:56>(v5137)
  t363 = extract<55:48>(v5137)
  t364 = extract<47:40>(v5137)
  t365 = extract<39:32>(v5137)
  t366 = extract<31:24>(v5137)
  t367 = extract<23:16>(v5137)
  t368 = extract<15:8>(v5137)
  t369 = extract<63:56>(v5626)
  t370 = extract<55:48>(v5626)
  t371 = extract<47:40>(v5626)
  t372 = extract<39:32>(v5626)
  t373 = extract<31:24>(v5626)
  t374 = extract<23:16>(v5626)
  t375 = extract<15:8>(v5626)
  t376 = extract<63:56>(v5618)
  t377 = extract<55:48>(v5618)
  t378 = extract<47:40>(v5618)
  t379 = extract<39:32>(v5618)
  t380 = extract<31:24>(v5618)
  t381 = extract<23:16>(v5618)
  t382 = extract<15:8>(v5618)
  t383 = extract<63:56>(v5695)
  t384 = extract<55:48>(v5695)
  t385 = extract<47:40>(v5695)
  t386 = extract<39:32>(v5695)
  t387 = extract<31:24>(v5695)
  t388 = extract<23:16>(v5695)
  t389 = extract<15:8>(v5695)
  t390 = extract<63:56>(v5728)
  t391 = extract<55:48>(v5728)
  t392 = extract<47:40>(v5728)
  t393 = extract<39:32>(v5728)
  t394 = extract<31:24>(v5728)
  t395 = extract<23:16>(v5728)
  t396 = extract<15:8>(v5728)
  t397 = extract<63:56>(v5791)
  t398 = extract<55:48>(v5791)
  t399 = extract<47:40>(v5791)
  t400 = extract<39:32>(v5791)
  t401 = extract<31:24>(v5791)
  t402 = extract<23:16>(v5791)
  t403 = extract<15:8>(v5791)
  t404 = extract<63:56>(v5852)
  t405 = extract<55:48>(v5852)
  t406 = extract<47:40>(v5852)
  t407 = extract<39:32>(v5852)
  t408 = extract<31:24>(v5852)
  t409 = extract<23:16>(v5852)
  t410 = extract<15:8>(v5852)
  t411 = extract<63:56>(v5966)
  t412 = extract<55:48>(v5966)
  t413 = extract<47:40>(v5966)
  t414 = extract<39:32>(v5966)
  t415 = extract<31:24>(v5966)
  t416 = extract<23:16>(v5966)
  t417 = extract<15:8>(v5966)
  t418 = extract<63:56>(v5997)
  t419 = extract<55:48>(v5997)
  t420 = extract<47:40>(v5997)
  t421 = extract<39:32>(v5997)
  t422 = extract<31:24>(v5997)
  t423 = extract<23:16>(v5997)
  t424 = extract<15:8>(v5997)
  t425 = extract<63:56>(v6236)
  t426 = extract<55:48>(v6236)
  t427 = extract<47:40>(v6236)
  t428 = extract<39:32>(v6236)
  t429 = extract<31:24>(v6236)
  t430 = extract<23:16>(v6236)
  t431 = extract<15:8>(v6236)
  t432 = extract<63:56>(v6266)
  t433 = extract<55:48>(v6266)
  t434 = extract<47:40>(v6266)
  t435 = extract<39:32>(v6266)
  t436 = extract<31:24>(v6266)
  t437 = extract<23:16>(v6266)
  t438 = extract<15:8>(v6266)
  t439 = extract<7:0>(v6407)
  t440 = (0x2 * extract<7:0>(v6407))
  t441 = (0x3 * extract<7:0>(v6407))
  t442 = (0x4 * extract<7:0>(v6407))
  t443 = (0x5 * extract<7:0>(v6407))
  t444 = (0x6 * extract<7:0>(v6407))
  t445 = (0x7 * extract<7:0>(v6407))
  t446 = (0x8 * extract<7:0>(v6407))
  t447 = (0x9 * extract<7:0>(v6407))
  t448 = (0xa * extract<7:0>(v6407))
  t449 = (0xb * extract<7:0>(v6407))
  t450 = (0xc * extract<7:0>(v6407))
  t451 = (0xd * extract<7:0>(v6407))
  t452 = (0xe * extract<7:0>(v6407))
  t453 = (0xf * extract<7:0>(v6407))
  t454 = (0x10 * extract<7:0>(v6407))
  t455 = (0x11 * extract<7:0>(v6407))
  t456 = (0x12 * extract<7:0>(v6407))
  t457 = (0x13 * extract<7:0>(v6407))
  t458 = (0x14 * extract<7:0>(v6407))
  t459 = (0x15 * extract<7:0>(v6407))
  t460 = (0x16 * extract<7:0>(v6407))
  t461 = (0x17 * extract<7:0>(v6407))
  t462 = (0x18 * extract<7:0>(v6407))
  t463 = (0x19 * extract<7:0>(v6407))
  t464 = (0x1a * extract<7:0>(v6407))
  t465 = (0x1b * extract<7:0>(v6407))
  t466 = (0x1c * extract<7:0>(v6407))
  t467 = (0x1d * extract<7:0>(v6407))
  t468 = (0x1e * extract<7:0>(v6407))
  t469 = (0x1f * extract<7:0>(v6407))
  t470 = (0x20 * extract<7:0>(v6407))
  t471 = (0x21 * extract<7:0>(v6407))
  t472 = (0x22 * extract<7:0>(v6407))
  t473 = (0x23 * extract<7:0>(v6407))
  t474 = (0x24 * extract<7:0>(v6407))
  t475 = (0x25 * extract<7:0>(v6407))
  t476 = (0x26 * extract<7:0>(v6407))
  t477 = (0x27 * extract<7:0>(v6407))
  t478 = (0x28 * extract<7:0>(v6407))
  t479 = (0x29 * extract<7:0>(v6407))
  t480 = (0x2a * extract<7:0>(v6407))
  t481 = (0x2b * extract<7:0>(v6407))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429ac263: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14232c2c3: mov rbp, rsp
    rbp = v2770;

    // 0x14232c2cd: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14232c2dc: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14232c2e4: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14232c2f3: mov rcx, rdx
    rcx = v2809;

    // 0x14232c2f6: mov r11, rdx
    r11 = v2809;

    // 0x14232c2f9: sub rcx, r10
    rcx = t1;

    // 0x14232c341: imul rax, rcx
    rax = v2815;

    // 0x14232c35f: xor rsi, qword ptr [r12 + 0x150]
    rsi = t2;

    // 0x14232c37b: mov rcx, r8
    rcx = v2792;

    // 0x14232c391: imul rsi, r15
    rsi = v2963;

    // 0x14232c3b8: imul r8, r13
    r8 = v3010;

    // 0x14232c41b: mov r8, r12
    r8 = v2673;

    // 0x14232c425: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14232c42d: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x14232c432: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14232c43e: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x14232c443: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2390;

    // 0x14232c451: mov rdx, qword ptr [r8 + 0xf0]
    rdx = v2406;

    // 0x14232c45c: mov rdi, qword ptr [r8 + 0x120]
    rdi = v2057;

    // 0x14232c46a: mov rdi, qword ptr [r8 + 0x170]
    rdi = v2049;

    // 0x14232c47c: sub rcx, rax
    rcx = v3176;

    // 0x14232c492: imul rsi, r13
    rsi = v3238;

    // 0x14232c496: add rax, rsi
    rax = v3263;

    // 0x14232c4b1: add rcx, rax
    rcx = v3267;

    // 0x14232c4c5: mov rdi, rbx
    rdi = v3159;

    // 0x14232c4c8: xor rdi, rsi
    rdi = t3;

    // 0x14232c4cb: imul rdi, rsi
    rdi = t4;

    // 0x14232c4cf: mov rcx, rdi
    rcx = v3338;

    // 0x14232c4d2: shr rcx, 0x3c
    rcx = t5;

    // 0x14232c4d6: mov rax, rdi
    rax = v3338;

    // 0x14232c4d9: shr rax, 0x20
    rax = t6;

    // 0x14232c4dd: shr rax, cl
    rax = t7;

    // 0x14232c4e0: xor rax, rdi
    rax = t8;

    // 0x14232c4ed: mov r9, rbx
    r9 = v3159;

    // 0x14232c4f0: xor r9, r8
    r9 = t9;

    // 0x14232c4f3: imul r9, r8
    r9 = t10;

    // 0x14232c4f7: mov rcx, r9
    rcx = v3385;

    // 0x14232c4fa: shr rcx, 0x3c
    rcx = t11;

    // 0x14232c4fe: mov rdi, r9
    rdi = v3385;

    // 0x14232c501: shr rdi, 0x20
    rdi = t12;

    // 0x14232c505: shr rdi, cl
    rdi = t13;

    // 0x14232c508: imul rax, rsi
    rax = t14;

    // 0x14232c50c: xor rdi, r9
    rdi = t15;

    // 0x14232c50f: imul rdi, r8
    rdi = t16;

    // 0x14232c513: xor rdi, rax
    rdi = t17;

    // 0x14232c520: mov r9, rbx
    r9 = v3159;

    // 0x14232c523: xor r9, r8
    r9 = t18;

    // 0x14232c526: imul r9, r8
    r9 = t19;

    // 0x14232c52a: mov rcx, r9
    rcx = v3447;

    // 0x14232c52d: shr rcx, 0x3c
    rcx = t20;

    // 0x14232c531: mov r10, r9
    r10 = v3447;

    // 0x14232c534: shr r10, 0x20
    r10 = t21;

    // 0x14232c538: shr r10, cl
    r10 = t22;

    // 0x14232c545: add rsi, rdi
    rsi = t23;

    // 0x14232c548: xor r10, r9
    r10 = t24;

    // 0x14232c54b: imul r10, r8
    r10 = t25;

    // 0x14232c54f: xor r10, rax
    r10 = t26;

    // 0x14232c55c: xor r8, r10
    r8 = t27;

    // 0x14232c569: mov r9, rbx
    r9 = v3159;

    // 0x14232c570: xor r9, rdi
    r9 = t28;

    // 0x14232c573: imul r9, rdi
    r9 = t29;

    // 0x14232c577: mov rcx, r9
    rcx = v3535;

    // 0x14232c57a: shr rcx, 0x3c
    rcx = t30;

    // 0x14232c57e: mov r10, r9
    r10 = v3535;

    // 0x14232c581: shr r10, 0x20
    r10 = t31;

    // 0x14232c585: shr r10, cl
    r10 = t32;

    // 0x14232c588: xor r10, r9
    r10 = t33;

    // 0x14232c58b: imul r10, rdi
    r10 = t34;

    // 0x14232c58f: xor r10, rax
    r10 = t35;

    // 0x14232c59c: xor rcx, r10
    rcx = t36;

    // 0x14232c5a9: or rcx, r8
    rcx = t37;

    // 0x14232c5ac: sete dil
    rdi = t38;

    // 0x14232c5ba: mov r9, rbx
    r9 = v3159;

    // 0x14232c5bd: xor r9, r8
    r9 = t39;

    // 0x14232c5c0: imul r9, r8
    r9 = t40;

    // 0x14232c5c4: mov rcx, r9
    rcx = v3633;

    // 0x14232c5c7: shr rcx, 0x3c
    rcx = t41;

    // 0x14232c5cb: mov r10, r9
    r10 = v3633;

    // 0x14232c5ce: shr r10, 0x20
    r10 = t42;

    // 0x14232c5d2: shr r10, cl
    r10 = t43;

    // 0x14232c5d5: xor r10, r9
    r10 = t44;

    // 0x14232c5d8: imul r10, r8
    r10 = t45;

    // 0x14232c5dc: xor r10, rax
    r10 = t46;

    // 0x14232c5ee: sete bl
    rbx = t47;

    // 0x14232c5f1: and ebx, edi
    rbx = t48;

    // 0x14232c5f3: imul rbx, rsi
    rbx = t49;

    // 0x14232c601: mov r9, qword ptr [rbp - 0x28]
    r9 = v3189;

    // 0x14232c605: mov rdi, r9
    rdi = v3713;

    // 0x14232c608: xor rdi, rax
    rdi = v3711;

    // 0x14232c60f: mov rcx, rdi
    rcx = v3724;

    // 0x14232c616: mov rsi, rdi
    rsi = v3724;

    // 0x14232c62d: mov r10, r9
    r10 = v3713;

    // 0x14232c630: xor r10, r8
    r10 = v3760;

    // 0x14232c637: mov rcx, r10
    rcx = v3771;

    // 0x14232c63e: mov rdi, r10
    rdi = v3771;

    // 0x14232c660: mov r8, r9
    r8 = v3713;

    // 0x14232c663: xor r8, rax
    r8 = v3822;

    // 0x14232c66a: mov rcx, r8
    rcx = v3833;

    // 0x14232c671: mov r10, r8
    r10 = v3833;

    // 0x14232c69f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2807;

    // 0x14232c6b7: sub rdi, rbx
    rdi = t50;

    // 0x14232c6ba: add rdi, 0x83056
    rdi = t51;

    // 0x14232c6c1: imul rdi, r8
    rdi = v3930;

    // 0x14232c6d5: mov r10, r9
    r10 = v3713;

    // 0x14232c6d8: mov rdx, r9
    rdx = v3713;

    // 0x14232c6db: xor r10, r8
    r10 = v3951;

    // 0x14232c6e2: mov rcx, r10
    rcx = v3964;

    // 0x14232c6e9: mov r11, r10
    r11 = v3964;

    // 0x14232c712: mov r9, rcx
    r9 = v4035;

    // 0x14232c71f: mov r8, rdx
    r8 = v3955;

    // 0x14232c722: xor r8, rax
    r8 = v4039;

    // 0x14232c729: mov rcx, r8
    rcx = v4050;

    // 0x14232c730: mov rdx, r8
    rdx = v4050;

    // 0x14232c753: mov rax, qword ptr [rbp - 0x50]
    rax = v3146;

    // 0x14232c757: add rax, rbx
    rax = t52;

    // 0x14232c75e: add rbx, rdi
    rbx = t53;

    // 0x14232c761: mov rax, rdx
    rax = v4110;

    // 0x14232c764: sub rax, rbx
    rax = t54;

    // 0x14232c771: add r11, rax
    r11 = t55;

    // 0x14232c77e: mov rsi, r12
    rsi = v3174;

    // 0x14232c781: xor rsi, rax
    rsi = t56;

    // 0x14232c784: imul rsi, rax
    rsi = t57;

    // 0x14232c788: mov rcx, rsi
    rcx = v4188;

    // 0x14232c78b: shr rcx, 0x3c
    rcx = t58;

    // 0x14232c78f: mov rdx, rsi
    rdx = v4188;

    // 0x14232c792: shr rdx, 0x20
    rdx = t59;

    // 0x14232c796: shr rdx, cl
    rdx = t60;

    // 0x14232c799: xor rdx, rsi
    rdx = t61;

    // 0x14232c7a6: mov r10, r12
    r10 = v3174;

    // 0x14232c7a9: xor r10, r8
    r10 = t62;

    // 0x14232c7ac: imul r10, r8
    r10 = t63;

    // 0x14232c7b0: mov rcx, r10
    rcx = v4235;

    // 0x14232c7b3: shr rcx, 0x3c
    rcx = t64;

    // 0x14232c7b7: mov rsi, r10
    rsi = v4235;

    // 0x14232c7ba: shr rsi, 0x20
    rsi = t65;

    // 0x14232c7be: shr rsi, cl
    rsi = t66;

    // 0x14232c7c1: imul rdx, rax
    rdx = t67;

    // 0x14232c7c5: xor rsi, r10
    rsi = t68;

    // 0x14232c7c8: imul rsi, r8
    rsi = t69;

    // 0x14232c7cc: xor rsi, rdx
    rsi = t70;

    // 0x14232c7d9: mov r8, r12
    r8 = v3174;

    // 0x14232c7dc: xor r8, rax
    r8 = t71;

    // 0x14232c7df: imul r8, rax
    r8 = t72;

    // 0x14232c7e3: mov rcx, r8
    rcx = v4297;

    // 0x14232c7e6: shr rcx, 0x3c
    rcx = t73;

    // 0x14232c7ea: mov r10, r8
    r10 = v4297;

    // 0x14232c7ed: shr r10, 0x20
    r10 = t74;

    // 0x14232c7f1: shr r10, cl
    r10 = t75;

    // 0x14232c7fe: xor rcx, rsi
    rcx = t76;

    // 0x14232c801: xor r10, r8
    r10 = t77;

    // 0x14232c804: imul r10, rax
    r10 = t78;

    // 0x14232c808: xor r10, rdx
    r10 = t79;

    // 0x14232c815: xor rax, r10
    rax = t80;

    // 0x14232c818: or rax, rcx
    rax = t81;

    // 0x14232c825: mov r8, r12
    r8 = v3174;

    // 0x14232c828: xor r8, rsi
    r8 = t82;

    // 0x14232c82b: imul r8, rsi
    r8 = t83;

    // 0x14232c82f: mov rcx, r8
    rcx = v4380;

    // 0x14232c832: shr rcx, 0x3c
    rcx = t84;

    // 0x14232c836: mov r10, r8
    r10 = v4380;

    // 0x14232c839: shr r10, 0x20
    r10 = t85;

    // 0x14232c83d: shr r10, cl
    r10 = t86;

    // 0x14232c840: xor r10, r8
    r10 = t87;

    // 0x14232c843: imul r10, rsi
    r10 = t88;

    // 0x14232c847: xor r10, rdx
    r10 = t89;

    // 0x14232c854: xor rcx, r10
    rcx = t90;

    // 0x14232c85f: mov r15, r14
    r15 = v3898;

    // 0x14232c868: add rbx, r11
    rbx = v4149;

    // 0x14232c875: sub r9, rbx
    r9 = t91;

    // 0x14232c880: imul r9, rsi
    r9 = v4472;

    // 0x14232c886: or rcx, rax
    rcx = t92;

    // 0x14232c889: sete sil
    rsi = t93;

    // 0x14232c88d: mov r8, rsi
    r8 = v4511;

    // 0x14232c89a: mov rsi, r12
    rsi = v3174;

    // 0x14232c89d: xor rsi, rax
    rsi = t94;

    // 0x14232c8a0: imul rsi, rax
    rsi = t95;

    // 0x14232c8a4: mov rcx, rsi
    rcx = v4526;

    // 0x14232c8a7: shr rcx, 0x3c
    rcx = t96;

    // 0x14232c8ab: mov r10, rsi
    r10 = v4526;

    // 0x14232c8ae: shr r10, 0x20
    r10 = t97;

    // 0x14232c8b2: shr r10, cl
    r10 = t98;

    // 0x14232c8b5: and r8d, r13d
    r8 = t99;

    // 0x14232c8bc: xor r10, rsi
    r10 = t100;

    // 0x14232c8bf: imul r10, rax
    r10 = t101;

    // 0x14232c8c3: xor r10, rdx
    r10 = t102;

    // 0x14232c8ca: mov rax, r10
    rax = v4585;

    // 0x14232c8cd: sub rax, rbx
    rax = t103;

    // 0x14232c8d0: sub rax, r9
    rax = t104;

    // 0x14232c8dd: add rsi, rax
    rsi = t105;

    // 0x14232c8e0: imul rsi, r8
    rsi = t106;

    // 0x14232c8e4: lea rax, [r9 + rsi]
    rax = t107;

    // 0x14232c8ec: add rax, rbx
    rax = t108;

    // 0x14232c8f9: sub r8, rax
    r8 = t109;

    // 0x14232c906: mov r13, r12
    r13 = v3174;

    // 0x14232c909: xor r13, r10
    r13 = t110;

    // 0x14232c90c: imul r13, r10
    r13 = t111;

    // 0x14232c910: mov rcx, r13
    rcx = v4677;

    // 0x14232c913: shr rcx, 0x3c
    rcx = t112;

    // 0x14232c917: mov rax, r13
    rax = v4677;

    // 0x14232c91a: shr rax, 0x20
    rax = t113;

    // 0x14232c91e: shr rax, cl
    rax = t114;

    // 0x14232c921: xor rax, r13
    rax = t115;

    // 0x14232c92e: mov r14, r12
    r14 = v3174;

    // 0x14232c931: xor r14, rdx
    r14 = t116;

    // 0x14232c934: imul r14, rdx
    r14 = t117;

    // 0x14232c938: mov rcx, r14
    rcx = v4724;

    // 0x14232c93b: shr rcx, 0x3c
    rcx = t118;

    // 0x14232c93f: mov r13, r14
    r13 = v4724;

    // 0x14232c942: shr r13, 0x20
    r13 = t119;

    // 0x14232c946: shr r13, cl
    r13 = t120;

    // 0x14232c949: imul rax, r10
    rax = t121;

    // 0x14232c94d: xor r13, r14
    r13 = t122;

    // 0x14232c950: imul r13, rdx
    r13 = t123;

    // 0x14232c954: xor r13, rax
    r13 = t124;

    // 0x14232c961: mov r10, r12
    r10 = v3174;

    // 0x14232c964: xor r10, rdx
    r10 = t125;

    // 0x14232c967: imul r10, rdx
    r10 = t126;

    // 0x14232c96b: mov rcx, r10
    rcx = v4786;

    // 0x14232c96e: shr rcx, 0x3c
    rcx = t127;

    // 0x14232c972: mov r14, r10
    r14 = v4786;

    // 0x14232c975: shr r14, 0x20
    r14 = t128;

    // 0x14232c979: shr r14, cl
    r14 = t129;

    // 0x14232c986: xor rcx, r13
    rcx = t130;

    // 0x14232c989: xor r14, r10
    r14 = t131;

    // 0x14232c98c: imul r14, rdx
    r14 = t132;

    // 0x14232c990: xor r14, rax
    r14 = t133;

    // 0x14232c99d: xor r10, r14
    r10 = t134;

    // 0x14232c9a0: or r10, rcx
    r10 = t135;

    // 0x14232c9ad: mov r14, r12
    r14 = v3174;

    // 0x14232c9b0: xor r14, rdx
    r14 = t136;

    // 0x14232c9b3: imul r14, rdx
    r14 = t137;

    // 0x14232c9b7: mov rcx, r14
    rcx = v4869;

    // 0x14232c9ba: shr rcx, 0x3c
    rcx = t138;

    // 0x14232c9be: mov r13, r14
    r13 = v4869;

    // 0x14232c9c1: shr r13, 0x20
    r13 = t139;

    // 0x14232c9c5: shr r13, cl
    r13 = t140;

    // 0x14232c9c8: xor r13, r14
    r13 = t141;

    // 0x14232c9cb: imul r13, rdx
    r13 = t142;

    // 0x14232c9cf: xor r13, rax
    r13 = t143;

    // 0x14232c9dc: xor rcx, r13
    rcx = t144;

    // 0x14232c9df: mov r11, qword ptr [rbp - 0x10]
    r11 = v3058;

    // 0x14232c9f6: or rcx, r10
    rcx = t145;

    // 0x14232c9f9: sete dl
    rdx = t146;

    // 0x14232c9fc: mov r15, rdx
    r15 = v4967;

    // 0x14232ca09: mov r10, r12
    r10 = v3174;

    // 0x14232ca0c: xor r10, rdx
    r10 = t147;

    // 0x14232ca0f: imul r10, rdx
    r10 = t148;

    // 0x14232ca13: mov rcx, r10
    rcx = v4982;

    // 0x14232ca16: shr rcx, 0x3c
    rcx = t149;

    // 0x14232ca1a: mov r14, r10
    r14 = v4982;

    // 0x14232ca1d: shr r14, 0x20
    r14 = t150;

    // 0x14232ca21: shr r14, cl
    r14 = t151;

    // 0x14232ca27: xor r14, r10
    r14 = t152;

    // 0x14232ca2a: imul r14, rdx
    r14 = t153;

    // 0x14232ca2e: xor r14, rax
    r14 = t154;

    // 0x14232ca31: sub r14, rbx
    r14 = t155;

    // 0x14232ca34: sub r14, r9
    r14 = t156;

    // 0x14232ca37: sub r14, rsi
    r14 = t157;

    // 0x14232ca3a: sub r14, r8
    r14 = v5052;

    // 0x14232ca47: add rax, r14
    rax = t158;

    // 0x14232ca4a: add rdi, qword ptr [rbp - 0x48]
    rdi = t159;

    // 0x14232ca4e: add rdi, qword ptr [rbp - 8]
    rdi = v5078;

    // 0x14232ca52: add rdi, qword ptr [rbp - 0x60]
    rdi = t160;

    // 0x14232ca56: add rdi, r8
    rdi = v5094;

    // 0x14232ca63: add rcx, rdi
    rcx = t161;

    // 0x14232ca6a: mov r10, r15
    r10 = v5011;

    // 0x14232ca71: add rcx, rax
    rcx = v5112;

    // 0x14232ca78: mov rax, qword ptr [rbp - 0x70]
    rax = v3159;

    // 0x14232ca7c: sub r12, rax
    r12 = t162;

    // 0x14232ca7f: mov r9, qword ptr [rbp - 0x38]
    r9 = v4081;

    // 0x14232ca83: or r9, qword ptr [rbp - 0x58]
    r9 = v3902;

    // 0x14232ca87: imul r9, r12
    r9 = v5158;

    // 0x14232ca8b: add r9, rax
    r9 = t163;

    // 0x14232ca93: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3189;

    // 0x14232ca97: mov rdx, rsi
    rdx = v5189;

    // 0x14232ca9d: mov rcx, rsi
    rcx = v5189;

    // 0x14232caae: mov rdi, r8
    rdi = v5216;

    // 0x14232cabc: mov r14, r11
    r14 = v5229;

    // 0x14232caca: add r14, r13
    r14 = v5242;

    // 0x14232cacd: mov rbx, r14
    rbx = v5246;

    // 0x14232cad0: add r14, rdi
    r14 = v5222;

    // 0x14232cae0: add rax, rax
    rax = v5266;

    // 0x14232caed: add rdi, r14
    rdi = v5281;

    // 0x14232caf0: mov r15, rdi
    r15 = v5283;

    // 0x14232caf3: sub rdi, rax
    rdi = v5283;

    // 0x14232cb1f: mov r11, qword ptr [rbp - 0x30]
    r11 = v4556;

    // 0x14232cb23: or r11, qword ptr [rbp - 0x40]
    r11 = t164;

    // 0x14232cb27: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2916;

    // 0x14232cb2e: sub r8, r9
    r8 = t165;

    // 0x14232cb31: imul r8, r11
    r8 = t166;

    // 0x14232cb35: or r10, qword ptr [rbp - 0x20]
    r10 = v4936;

    // 0x14232cb49: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x14232cb60: mov rdx, rcx
    rdx = v5405;

    // 0x14232cb74: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3022;

    // 0x14232cb7b: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3308;

    // 0x14232cb82: mov r13, qword ptr [rbp - 0x80]
    r13 = v3591;

    // 0x14232cbc0: sub rdi, r9
    rdi = t167;

    // 0x14232cbc3: sub rdi, r8
    rdi = t168;

    // 0x14232cbc6: add rdi, rdx
    rdi = t169;

    // 0x14232cbc9: add r8, r9
    r8 = t170;

    // 0x14232cbd0: add r8, rdi
    r8 = v5606;

    // 0x14232cbd3: mov rbx, qword ptr [rbp - 8]
    rbx = v5137;

    // 0x14232cbfb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2807;

    // 0x14232cc05: mov rcx, rax
    rcx = v5671;

    // 0x14232cc08: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3161;

    // 0x14232cc0f: sub rcx, rsi
    rcx = t171;

    // 0x14232cc16: add rcx, rsi
    rcx = v5681;

    // 0x14232cc1e: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3202;

    // 0x14232cc25: sub rax, rdi
    rax = t172;

    // 0x14232cc2c: add rax, rdi
    rax = v5714;

    // 0x14232cc44: mov rsi, rdx
    rsi = v5662;

    // 0x14232cc54: xor rcx, rdi
    rcx = t173;

    // 0x14232cc57: mov rax, rdi
    rax = v5714;

    // 0x14232cc5a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2805;

    // 0x14232cc61: sub rax, rdx
    rax = t174;

    // 0x14232cc68: add rax, rdx
    rax = v5777;

    // 0x14232cc73: mov rax, qword ptr [rbp - 0xc0]
    rax = v3215;

    // 0x14232cc7a: sub rdx, rax
    rdx = t175;

    // 0x14232cc7d: imul rdx, r11
    rdx = t176;

    // 0x14232cc81: sub rcx, rax
    rcx = t177;

    // 0x14232cc84: add rax, rdx
    rax = t178;

    // 0x14232cc87: sub rcx, rdx
    rcx = t179;

    // 0x14232cc8e: add rcx, rax
    rcx = v5832;

    // 0x14232cca6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3146;

    // 0x14232ccbe: add rdx, qword ptr [rbp - 0x68]
    rdx = t180;

    // 0x14232ccc2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4081;

    // 0x14232ccca: sub rdx, rcx
    rdx = v5908;

    // 0x14232cccd: mov rsi, rdx
    rsi = v5922;

    // 0x14232ccda: add rdx, rsi
    rdx = t181;

    // 0x14232ccdd: add rcx, rax
    rcx = v5873;

    // 0x14232cced: mov r8, qword ptr [rbp - 0x30]
    r8 = v4556;

    // 0x14232ccf1: imul rdx, r8
    rdx = t182;

    // 0x14232ccf5: add rax, rdx
    rax = t183;

    // 0x14232cd0a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3176;

    // 0x14232cd14: add rax, qword ptr [rbp - 0x48]
    rax = t184;

    // 0x14232cd20: mov r10, qword ptr [rbp - 0x58]
    r10 = v3902;

    // 0x14232cd24: mov rax, r10
    rax = v6016;

    // 0x14232cd31: imul r10, rcx
    r10 = v6020;

    // 0x14232cd47: sub r10, rdx
    r10 = v6022;

    // 0x14232cd57: imul rsi, qword ptr [rbp - 0x40]
    rsi = v6044;

    // 0x14232cd62: imul rcx, r8
    rcx = t185;

    // 0x14232cd66: sub r10, rcx
    r10 = t186;

    // 0x14232cd73: add rdi, r10
    rdi = t187;

    // 0x14232cd85: imul rax, r8
    rax = v6098;

    // 0x14232cd89: sub r10, rdi
    r10 = v6076;

    // 0x14232cd8c: add r10, r8
    r10 = t188;

    // 0x14232cd97: add rax, rdx
    rax = v6124;

    // 0x14232cd9d: add rax, rcx
    rax = t189;

    // 0x14232cda0: add rax, rdi
    rax = v6148;

    // 0x14232cda3: add rax, r10
    rax = v6156;

    // 0x14232cdb0: add rcx, rax
    rcx = t190;

    // 0x14232cdb3: add rcx, rbx
    rcx = t191;

    // 0x14232cdbd: pop rbp
    rbp = v2057;

    // 0x1403d4ef8: mov rsp, r12
    rsp = v5412;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5618;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5695;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5728;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5791;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5852;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6216;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6216;

    // 0x140016112: imul r9, r8
    r9 = t192;

    // 0x140016116: mov r10, r9
    r10 = v6332;

    // 0x140016119: shr r10, 0x20
    r10 = t193;

    // 0x14001611d: mov rcx, r9
    rcx = v6332;

    // 0x140016120: shr rcx, 0x3c
    rcx = t194;

    // 0x140016124: shr r10, cl
    r10 = t195;

    // 0x140016127: xor r10, r9
    r10 = t196;

    // 0x14001612a: imul r10, r8
    r10 = t197;

    // 0x14001612e: xor r10, rax
    r10 = t198;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t199;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t200;

    // 0x140016155: xor rcx, rax
    rcx = t201;

    // 0x140016158: xor rcx, rdx
    rcx = t202;

    // 0x140016165: imul rax, r10
    rax = t203;

    // 0x140016170: sub rdx, rax
    rdx = t204;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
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
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x14041059e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429ac274: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429ac285: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14232c2c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14232c2d5: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x14232c2fc: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t289;
    *(uint8_t*)0x7fff001fed7e = t290;
    *(uint8_t*)0x7fff001fed7d = t291;
    *(uint8_t*)0x7fff001fed7c = t292;
    *(uint8_t*)0x7fff001fed7b = t293;
    *(uint8_t*)0x7fff001fed7a = t294;
    *(uint8_t*)0x7fff001fed79 = t295;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x14232c310: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2e9712229fd191a8;

    // 0x14232c324: cmp r9, rax
    *(bytes<0>*)<sym> = 0x82edcebe0f6c4c9e;

    // 0x14232c335: cmp r9, rax
    *(bytes<0>*)<sym> = 0x82edcebe0f6c4c9d;

    // 0x14232c367: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t296;
    *(uint8_t*)0x7fff001fed96 = t297;
    *(uint8_t*)0x7fff001fed95 = t298;
    *(uint8_t*)0x7fff001fed94 = t299;
    *(uint8_t*)0x7fff001fed93 = t300;
    *(uint8_t*)0x7fff001fed92 = t301;
    *(uint8_t*)0x7fff001fed91 = t302;
    *(uint64_t*)0x7fff001fed90 = v2916;

    // 0x14232c3bf: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3022;

    // 0x14232c3d3: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xfe333a35058470d4;

    // 0x14232c407: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0xfc;
    *(uint8_t*)0x7fff001fee1e = 0xce;
    *(uint8_t*)0x7fff001fee1d = 0x4a;
    *(uint8_t*)0x7fff001fee1c = 0xbb;
    *(uint8_t*)0x7fff001fee1b = 0x25;
    *(uint8_t*)0x7fff001fee1a = 0xc0;
    *(uint8_t*)0x7fff001fee19 = 0xf8;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x14232c41e: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x14232c429: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x5f;
    *(uint8_t*)0x7fff001fede6 = 0xff;
    *(uint8_t*)0x7fff001fede5 = 0xe3;
    *(uint8_t*)0x7fff001fede4 = 0xfd;
    *(uint8_t*)0x7fff001fede3 = 0x80;
    *(uint8_t*)0x7fff001fede2 = 0x43;
    *(uint8_t*)0x7fff001fede1 = 0x55;
    *(uint64_t*)0x7fff001fede0 = v3146;

    // 0x14232c437: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t303;
    *(uint8_t*)0x7fff001fed8e = t304;
    *(uint8_t*)0x7fff001fed8d = t305;
    *(uint8_t*)0x7fff001fed8c = t306;
    *(uint8_t*)0x7fff001fed8b = t307;
    *(uint8_t*)0x7fff001fed8a = t308;
    *(uint8_t*)0x7fff001fed89 = t309;
    *(uint64_t*)0x7fff001fed88 = v3161;

    // 0x14232c44a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3176;

    // 0x14232c458: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3189;

    // 0x14232c463: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t310;
    *(uint8_t*)0x7fff001fed86 = t311;
    *(uint8_t*)0x7fff001fed85 = t312;
    *(uint8_t*)0x7fff001fed84 = t313;
    *(uint8_t*)0x7fff001fed83 = t314;
    *(uint8_t*)0x7fff001fed82 = t315;
    *(uint8_t*)0x7fff001fed81 = t316;
    *(uint64_t*)0x7fff001fed80 = v3202;

    // 0x14232c471: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t317;
    *(uint8_t*)0x7fff001fed76 = t318;
    *(uint8_t*)0x7fff001fed75 = t319;
    *(uint8_t*)0x7fff001fed74 = t320;
    *(uint8_t*)0x7fff001fed73 = t321;
    *(uint8_t*)0x7fff001fed72 = t322;
    *(uint8_t*)0x7fff001fed71 = t323;
    *(uint64_t*)0x7fff001fed70 = v3215;

    // 0x14232c4ad: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3058;

    // 0x14232c4b4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x1;
    *(uint8_t*)0x7fff001feda1 = 0x60;
    *(uint64_t*)0x7fff001feda0 = v3308;

    // 0x14232c56c: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t324;
    *(uint8_t*)0x7fff001fedc6 = t325;
    *(uint8_t*)0x7fff001fedc5 = t326;
    *(uint8_t*)0x7fff001fedc4 = t327;
    *(uint8_t*)0x7fff001fedc3 = t328;
    *(uint8_t*)0x7fff001fedc2 = t329;
    *(uint8_t*)0x7fff001fedc1 = t330;
    *(uint64_t*)0x7fff001fedc0 = v3159;

    // 0x14232c5a3: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3591;

    // 0x14232c5eb: cmp r10, rax
    *(bytes<0>*)<sym> = t331;

    // 0x14232c5f1: and ebx, edi
    *(bytes<0>*)<sym> = t332;

    // 0x14232c6a9: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3902;

    // 0x14232c70c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2c58565979b0f252;

    // 0x14232c741: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4081;

    // 0x14232c74f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xaa;
    *(uint8_t*)0x7fff001fedbe = 0xf8;
    *(uint8_t*)0x7fff001fedbd = 0xe1;
    *(uint8_t*)0x7fff001fedbc = 0x51;
    *(uint8_t*)0x7fff001fedbb = 0x39;
    *(uint8_t*)0x7fff001fedba = 0xfd;
    *(uint8_t*)0x7fff001fedb9 = 0x51;
    *(uint64_t*)0x7fff001fedb8 = v4110;

    // 0x14232c75a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t333;
    *(uint8_t*)0x7fff001fedee = t334;
    *(uint8_t*)0x7fff001feded = t335;
    *(uint8_t*)0x7fff001fedec = t336;
    *(uint8_t*)0x7fff001fedeb = t337;
    *(uint8_t*)0x7fff001fedea = t338;
    *(uint8_t*)0x7fff001fede9 = t339;
    *(uint64_t*)0x7fff001fede8 = v4130;

    // 0x14232c85b: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4436;

    // 0x14232c87c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4480;

    // 0x14232c8b5: and r8d, r13d
    *(bytes<0>*)<sym> = t340;

    // 0x14232c8b8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t341;
    *(uint8_t*)0x7fff001fee06 = t342;
    *(uint8_t*)0x7fff001fee05 = t343;
    *(uint8_t*)0x7fff001fee04 = t344;
    *(uint8_t*)0x7fff001fee03 = t345;
    *(uint8_t*)0x7fff001fee02 = t346;
    *(uint8_t*)0x7fff001fee01 = t347;
    *(uint64_t*)0x7fff001fee00 = v4556;

    // 0x14232c8c6: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t348;
    *(uint8_t*)0x7fff001fedce = t349;
    *(uint8_t*)0x7fff001fedcd = t350;
    *(uint8_t*)0x7fff001fedcc = t351;
    *(uint8_t*)0x7fff001fedcb = t352;
    *(uint8_t*)0x7fff001fedca = t353;
    *(uint8_t*)0x7fff001fedc9 = t354;
    *(uint64_t*)0x7fff001fedc8 = v4585;

    // 0x14232c8e8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t355;
    *(uint8_t*)0x7fff001fedd6 = t356;
    *(uint8_t*)0x7fff001fedd5 = t357;
    *(uint8_t*)0x7fff001fedd4 = t358;
    *(uint8_t*)0x7fff001fedd3 = t359;
    *(uint8_t*)0x7fff001fedd2 = t360;
    *(uint8_t*)0x7fff001fedd1 = t361;
    *(uint64_t*)0x7fff001fedd0 = v4635;

    // 0x14232c9ec: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4936;

    // 0x14232ca6d: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5011;

    // 0x14232ca74: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t362;
    *(uint8_t*)0x7fff001fee2e = t363;
    *(uint8_t*)0x7fff001fee2d = t364;
    *(uint8_t*)0x7fff001fee2c = t365;
    *(uint8_t*)0x7fff001fee2b = t366;
    *(uint8_t*)0x7fff001fee2a = t367;
    *(uint8_t*)0x7fff001fee29 = t368;
    *(uint64_t*)0x7fff001fee28 = v5137;

    // 0x14232cb69: cmp r13, rbx
    *(bytes<0>*)<sym> = v5242;

    // 0x14232cb6f: cmp rcx, rbx
    *(bytes<0>*)<sym> = v5405;

    // 0x14232cb86: mov qword ptr [r13 + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5474;

    // 0x14232cb9f: cmp r15, r14
    *(bytes<0>*)<sym> = v5423;

    // 0x14232cbb1: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14232cbd7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t369;
    *(uint8_t*)0x7fff001fee46 = t370;
    *(uint8_t*)0x7fff001fee45 = t371;
    *(uint8_t*)0x7fff001fee44 = t372;
    *(uint8_t*)0x7fff001fee43 = t373;
    *(uint8_t*)0x7fff001fee42 = t374;
    *(uint8_t*)0x7fff001fee41 = t375;
    *(uint64_t*)0x7fff001fee40 = v5626;

    // 0x14232cbdb: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
    *(uint64_t*)0x7fff001fee48 = v5618;

    // 0x14232cc19: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
    *(uint64_t*)0x7fff001fee70 = v5695;

    // 0x14232cc2f: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
    *(uint64_t*)0x7fff001fef60 = v5728;

    // 0x14232cc6b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
    *(uint64_t*)0x7fff001fef98 = v5791;

    // 0x14232cc91: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
    *(uint64_t*)0x7fff001fefb0 = v5852;

    // 0x14232ccf8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t411;
    *(uint8_t*)0x7fff001fefde = t412;
    *(uint8_t*)0x7fff001fefdd = t413;
    *(uint8_t*)0x7fff001fefdc = t414;
    *(uint8_t*)0x7fff001fefdb = t415;
    *(uint8_t*)0x7fff001fefda = t416;
    *(uint8_t*)0x7fff001fefd9 = t417;
    *(uint64_t*)0x7fff001fefd8 = v5966;

    // 0x14232cd18: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t418;
    *(uint8_t*)0x7fff001fefe6 = t419;
    *(uint8_t*)0x7fff001fefe5 = t420;
    *(uint8_t*)0x7fff001fefe4 = t421;
    *(uint8_t*)0x7fff001fefe3 = t422;
    *(uint8_t*)0x7fff001fefe2 = t423;
    *(uint8_t*)0x7fff001fefe1 = t424;
    *(uint64_t*)0x7fff001fefe0 = v5997;

    // 0x1403d4efb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d4f00;

    // 0x1403d4f08: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x1403d4f0c;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t425;
    *(uint8_t*)0x7fff001feff6 = t426;
    *(uint8_t*)0x7fff001feff5 = t427;
    *(uint8_t*)0x7fff001feff4 = t428;
    *(uint8_t*)0x7fff001feff3 = t429;
    *(uint8_t*)0x7fff001feff2 = t430;
    *(uint8_t*)0x7fff001feff1 = t431;
    *(uint64_t*)0x7fff001feff0 = v6236;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t432;
    *(uint8_t*)0x7fff001fefee = t433;
    *(uint8_t*)0x7fff001fefed = t434;
    *(uint8_t*)0x7fff001fefec = t435;
    *(uint8_t*)0x7fff001fefeb = t436;
    *(uint8_t*)0x7fff001fefea = t437;
    *(uint8_t*)0x7fff001fefe9 = t438;
    *(uint64_t*)0x7fff001fefe8 = v6266;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xc21aa0e2de68b364: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t439;
    *(uint8_t*)0x203e7b6b0ec27c = t439;

    // 0xc21aa0e2de68b366: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t440;
    *(uint8_t*)0x203e7b6b0ec27c = t440;

    // 0xc21aa0e2de68b368: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t441;
    *(uint8_t*)0x203e7b6b0ec27c = t441;

    // 0xc21aa0e2de68b36a: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t442;
    *(uint8_t*)0x203e7b6b0ec27c = t442;

    // 0xc21aa0e2de68b36c: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t443;
    *(uint8_t*)0x203e7b6b0ec27c = t443;

    // 0xc21aa0e2de68b36e: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t444;
    *(uint8_t*)0x203e7b6b0ec27c = t444;

    // 0xc21aa0e2de68b370: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t445;
    *(uint8_t*)0x203e7b6b0ec27c = t445;

    // 0xc21aa0e2de68b372: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t446;
    *(uint8_t*)0x203e7b6b0ec27c = t446;

    // 0xc21aa0e2de68b374: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t447;
    *(uint8_t*)0x203e7b6b0ec27c = t447;

    // 0xc21aa0e2de68b376: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t448;
    *(uint8_t*)0x203e7b6b0ec27c = t448;

    // 0xc21aa0e2de68b378: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t449;
    *(uint8_t*)0x203e7b6b0ec27c = t449;

    // 0xc21aa0e2de68b37a: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t450;
    *(uint8_t*)0x203e7b6b0ec27c = t450;

    // 0xc21aa0e2de68b37c: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t451;
    *(uint8_t*)0x203e7b6b0ec27c = t451;

    // 0xc21aa0e2de68b37e: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t452;
    *(uint8_t*)0x203e7b6b0ec27c = t452;

    // 0xc21aa0e2de68b380: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t453;
    *(uint8_t*)0x203e7b6b0ec27c = t453;

    // 0xc21aa0e2de68b382: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t454;
    *(uint8_t*)0x203e7b6b0ec27c = t454;

    // 0xc21aa0e2de68b384: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t455;
    *(uint8_t*)0x203e7b6b0ec27c = t455;

    // 0xc21aa0e2de68b386: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t456;
    *(uint8_t*)0x203e7b6b0ec27c = t456;

    // 0xc21aa0e2de68b388: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t457;
    *(uint8_t*)0x203e7b6b0ec27c = t457;

    // 0xc21aa0e2de68b38a: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t458;
    *(uint8_t*)0x203e7b6b0ec27c = t458;

    // 0xc21aa0e2de68b38c: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t459;
    *(uint8_t*)0x203e7b6b0ec27c = t459;

    // 0xc21aa0e2de68b38e: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t460;
    *(uint8_t*)0x203e7b6b0ec27c = t460;

    // 0xc21aa0e2de68b390: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t461;
    *(uint8_t*)0x203e7b6b0ec27c = t461;

    // 0xc21aa0e2de68b392: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t462;
    *(uint8_t*)0x203e7b6b0ec27c = t462;

    // 0xc21aa0e2de68b394: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t463;
    *(uint8_t*)0x203e7b6b0ec27c = t463;

    // 0xc21aa0e2de68b396: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t464;
    *(uint8_t*)0x203e7b6b0ec27c = t464;

    // 0xc21aa0e2de68b398: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t465;
    *(uint8_t*)0x203e7b6b0ec27c = t465;

    // 0xc21aa0e2de68b39a: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t466;
    *(uint8_t*)0x203e7b6b0ec27c = t466;

    // 0xc21aa0e2de68b39c: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t467;
    *(uint8_t*)0x203e7b6b0ec27c = t467;

    // 0xc21aa0e2de68b39e: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t468;
    *(uint8_t*)0x203e7b6b0ec27c = t468;

    // 0xc21aa0e2de68b3a0: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t469;
    *(uint8_t*)0x203e7b6b0ec27c = t469;

    // 0xc21aa0e2de68b3a2: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t470;
    *(uint8_t*)0x203e7b6b0ec27c = t470;

    // 0xc21aa0e2de68b3a4: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t471;
    *(uint8_t*)0x203e7b6b0ec27c = t471;

    // 0xc21aa0e2de68b3a6: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t472;
    *(uint8_t*)0x203e7b6b0ec27c = t472;

    // 0xc21aa0e2de68b3a8: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t473;
    *(uint8_t*)0x203e7b6b0ec27c = t473;

    // 0xc21aa0e2de68b3aa: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t474;
    *(uint8_t*)0x203e7b6b0ec27c = t474;

    // 0xc21aa0e2de68b3ac: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t475;
    *(uint8_t*)0x203e7b6b0ec27c = t475;

    // 0xc21aa0e2de68b3ae: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t476;
    *(uint8_t*)0x203e7b6b0ec27c = t476;

    // 0xc21aa0e2de68b3b0: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t477;
    *(uint8_t*)0x203e7b6b0ec27c = t477;

    // 0xc21aa0e2de68b3b2: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t478;
    *(uint8_t*)0x203e7b6b0ec27c = t478;

    // 0xc21aa0e2de68b3b4: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t479;
    *(uint8_t*)0x203e7b6b0ec27c = t479;

    // 0xc21aa0e2de68b3b6: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t480;
    *(uint8_t*)0x203e7b6b0ec27c = t480;

    // 0xc21aa0e2de68b3b8: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t481;
    *(uint8_t*)0x203e7b6b0ec27c = t481;
```

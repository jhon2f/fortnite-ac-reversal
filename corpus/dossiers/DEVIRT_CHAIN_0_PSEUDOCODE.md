# Devirtualized pseudocode — chain 0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038d288` |
| seed | `0xcb588fdc8c7fd61` |
| insns_emulated | `1001` |
| expected_insns | `940` |
| halt_reason | `outside_pe=0x2ed822d5d1cf330c` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ed822d5d1cf330c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 887 |
| raw mem_writes | 1148 |
| stmts after lifting | 2035 |
| constant-only writes before fold | 1110 |
| constant-only writes after fold  | 1110 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 533 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0x2ed822d5d1cf330c
   rbx = 0x0
   rcx = 0x0
   rdx = 0x0
   rsi = 0x0
   rdi = 0x0
   rbp = 0x0
   rsp = 0x7fff001feff8
    r8 = 0x0
    r9 = 0x0
   r10 = 0x0
   r11 = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   r14 = 0x0
   r15 = 0x0
   rip = 0x2ed822d5d1cf330c
```

## CSE common sub-expressions

```
    t1 = (v3668 ^ v3666)
    t2 = (v3672 * v3666)
    t3 = (v3683 >> 0x3c)
    t4 = (v3692 >> 0x20)
    t5 = (v3694 >> (zext<64>(extract<7:0>(v3685)) & 0x3f))
    t6 = (v3710 ^ v3708)
    t7 = (v3712 * v3708)
    t8 = (v3723 >> 0x3c)
    t9 = (v3732 >> 0x20)
   t10 = (v3734 >> (zext<64>(extract<7:0>(v3725)) & 0x3f))
   t11 = (v3701 ^ v3679)
   t12 = (v3748 * v3666)
   t13 = (v3741 ^ v3719)
   t14 = (v3759 * v3708)
   t15 = (v3772 ^ v3770)
   t16 = (v3774 * v3770)
   t17 = (v3785 >> 0x3c)
   t18 = (v3794 >> 0x20)
   t19 = (v3796 >> (zext<64>(extract<7:0>(v3787)) & 0x3f))
   t20 = (v3803 ^ v3781)
   t21 = (v3810 * v3770)
   t22 = (v3817 ^ v3755)
   t23 = (v3830 ^ v3828)
   t24 = (v3843 * v3828)
   t25 = (v3854 >> 0x3c)
   t26 = (v3863 >> 0x20)
   t27 = (v3865 >> (zext<64>(extract<7:0>(v3856)) & 0x3f))
   t28 = (v3879 ^ v3821)
   t29 = (v3872 ^ v3850)
   t30 = (v3888 * v3828)
   t31 = (v3895 ^ v3755)
   t32 = (v3906 ^ v3899)
   t33 = (v3766 ^ v3755)
   t34 = (v3933 + v3915)
   t35 = (v3908 | v3881)
   t36 = concat(0x0, ((v3955 == 1) ? 0x1 : 0x0))
   t37 = (v3961 ^ v3959)
   t38 = (v3963 * v3959)
   t39 = (v3974 >> 0x3c)
   t40 = (v3983 >> 0x20)
   t41 = (v3985 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
   t42 = (v3992 ^ v3970)
   t43 = (v3999 * v3959)
   t44 = (v4006 ^ v3755)
   t45 = concat(0x0, ((v4032 == 1) ? 0x1 : 0x0))
   t46 = (v4055 ^ v4053)
   t47 = (v4059 * v4053)
   t48 = (v4070 >> 0x3c)
   t49 = (v4079 >> 0x20)
   t50 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
   t51 = zext<?>(v4095)
   t52 = (v4088 ^ v4066)
   t53 = (v4116 * v4053)
   t54 = (v4129 ^ v4127)
   t55 = (v4131 * v4127)
   t56 = (v4142 >> 0x3c)
   t57 = (v4151 >> 0x20)
   t58 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t59 = (v4160 ^ v4138)
   t60 = (v4167 * v4127)
   t61 = (v4174 ^ v4123)
   t62 = (v4185 ^ v4178)
   t63 = (v4196 ^ v4194)
   t64 = (v4198 * v4194)
   t65 = (v4209 >> 0x3c)
   t66 = (v4218 >> 0x20)
   t67 = (v4220 >> (zext<64>(extract<7:0>(v4211)) & 0x3f))
   t68 = (v4227 ^ v4205)
   t69 = (v4234 * v4194)
   t70 = (v4241 ^ v4123)
   t71 = (v4254 ^ v4252)
   t72 = (v4269 * v4252)
   t73 = (v4280 >> 0x3c)
   t74 = (v4289 >> 0x20)
   t75 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
   t76 = (v4305 ^ v4245)
   t77 = (v4307 | v4187)
   t78 = (v4298 ^ v4276)
   t79 = (v4321 * v4252)
   t80 = (v4328 ^ v4123)
   t81 = (v4339 ^ v4332)
   t82 = (v3935 * v4103)
   t83 = (v4372 - v4348)
   t84 = (v4341 | v4314)
   t85 = concat(0x0, ((v4398 == 1) ? 0x1 : 0x0))
   t86 = (v4406 ^ v4404)
   t87 = (v4408 * v4404)
   t88 = (v4419 >> 0x3c)
   t89 = (v4428 >> 0x20)
   t90 = (v4430 >> (zext<64>(extract<7:0>(v4421)) & 0x3f))
   t91 = (v4437 ^ v4415)
   t92 = (v4462 * v4404)
   t93 = (v4469 ^ v4123)
   t94 = (v4499 - v4491)
   t95 = (v4509 + v4501)
   t96 = (v4825 - v4523)
   t97 = (v4952 - v4523)
   t98 = (v4970 + v4962)
   t99 = (v5194 - v5186)
  t100 = (v5559 - v4523)
  t101 = (v5609 + v5601)
  t102 = (v5186 + v5316)
  t103 = (v5635 + v5627)
  t104 = -(v5698)
  t105 = (v5720 & v5722)
  t106 = (v5724 + v5724)
  t107 = (v5739 + v5722)
  t108 = (v5741 - v5731)
  t109 = (v5761 - v5712)
  t110 = (v5790 & v5792)
  t111 = (v5749 & v5792)
  t112 = (v5808 >> 0x26)
  t113 = (v5722 >> 0x25)
  t114 = zext<?>(v5824)
  t115 = zext<?>(v5840)
  t116 = (v5751 & v5792)
  t117 = zext<?>(v5864)
  t118 = zext<?>(v5890)
  t119 = (v5891 << 0x26)
  t120 = (v5849 - v5712)
  t121 = (v5906 + v5899)
  t122 = (v5922 * v5759)
  t123 = (v5924 - v5712)
  t124 = (v6033 - v6035)
  t125 = (v6134 + v6035)
  t126 = (v6193 >> 0x26)
  t127 = zext<?>(v6202)
  t128 = (v6211 & v5792)
  t129 = (v6244 & v5792)
  t130 = (v6284 << 0x26)
  t131 = (v6292 | v6246)
  t132 = (v6306 * v6299)
  t133 = (v6312 * v6299)
  t134 = (v6314 + v4537)
  t135 = (v6342 + v6308)
  t136 = zext<?>(v6371)
  t137 = zext<?>(v6379)
  t138 = zext<?>(v6403)
  t139 = (v6436 >> 0x19)
  t140 = zext<?>(v6445)
  t141 = zext<?>(v6448)
  t142 = concat(0x0, (((~(v6465) & ~(v6469)) == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((~(v6482) & ~(v6486)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6490)
  t145 = zext<?>(v6501)
  t146 = zext<?>(v6509)
  t147 = zext<?>(v6518)
  t148 = zext<?>(v6527)
  t149 = (v6519 << 0x19)
  t150 = (v6369 >> 0x32)
  t151 = zext<?>(v6565)
  t152 = concat(0x0, (((~(v6582) & ~(v6586)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6590)
  t154 = concat(0x0, ((v6611 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6615)
  t156 = zext<?>(v6623)
  t157 = concat(0x0, (((~(v6640) & ~(v6644)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6702)
  t159 = zext<?>(v6711)
  t160 = concat(0x0, ((v6732 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6736)
  t162 = zext<?>(v6744)
  t163 = zext<?>(v6752)
  t164 = zext<?>(v6761)
  t165 = zext<?>(v6770)
  t166 = zext<?>(v6779)
  t167 = (v6788 & v6542)
  t168 = (v6780 << 0x32)
  t169 = (v6790 | v6797)
  t170 = (v6820 * v6822)
  t171 = (v6822 - v6804)
  t172 = (v6824 - v6804)
  t173 = (v6804 + v6836)
  t174 = (v6840 - v6836)
  t175 = (v6828 - v6836)
  t176 = (v6923 - v6921)
  t177 = (v6933 + v6925)
  t178 = (v6957 - v6949)
  t179 = (v6967 + v6959)
  t180 = (v6977 * v6979)
  t181 = (v6985 + v6981)
  t182 = (v7020 + v7012)
  t183 = (v7055 + v7047)
  t184 = (v6979 * v7097)
  t185 = (v7097 + v7103)
  t186 = (v7125 - v7123)
  t187 = (v7147 + v7139)
  t188 = -(v7302)
  t189 = (v7324 - v7316)
  t190 = (v7265 - v7316)
  t191 = (v7415 - v6949)
  t192 = (v7441 + v7433)
  t193 = (v7123 + v5316)
  t194 = (v7467 + v7459)
  t195 = (v7510 + v7502)
  t196 = (v7099 + v2875)
  t197 = (v7580 + v7572)
  t198 = (v7582 + v5679)
  t199 = extract<63:56>(v2048)
  t200 = extract<55:48>(v2048)
  t201 = extract<47:40>(v2048)
  t202 = extract<39:32>(v2048)
  t203 = extract<31:24>(v2048)
  t204 = extract<23:16>(v2048)
  t205 = extract<15:8>(v2048)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2057)
  t256 = extract<55:48>(v2057)
  t257 = extract<47:40>(v2057)
  t258 = extract<39:32>(v2057)
  t259 = extract<31:24>(v2057)
  t260 = extract<23:16>(v2057)
  t261 = extract<15:8>(v2057)
  t262 = extract<63:56>(v2403)
  t263 = extract<55:48>(v2403)
  t264 = extract<47:40>(v2403)
  t265 = extract<39:32>(v2403)
  t266 = extract<31:24>(v2403)
  t267 = extract<23:16>(v2403)
  t268 = extract<15:8>(v2403)
  t269 = extract<63:56>(v2059)
  t270 = extract<55:48>(v2059)
  t271 = extract<47:40>(v2059)
  t272 = extract<39:32>(v2059)
  t273 = extract<31:24>(v2059)
  t274 = extract<23:16>(v2059)
  t275 = extract<15:8>(v2059)
  t276 = extract<63:56>(v2049)
  t277 = extract<55:48>(v2049)
  t278 = extract<47:40>(v2049)
  t279 = extract<39:32>(v2049)
  t280 = extract<31:24>(v2049)
  t281 = extract<23:16>(v2049)
  t282 = extract<15:8>(v2049)
  t283 = extract<63:56>(v3670)
  t284 = extract<55:48>(v3670)
  t285 = extract<47:40>(v3670)
  t286 = extract<39:32>(v3670)
  t287 = extract<31:24>(v3670)
  t288 = extract<23:16>(v3670)
  t289 = extract<15:8>(v3670)
  t290 = extract<63:56>(v3915)
  t291 = extract<55:48>(v3915)
  t292 = extract<47:40>(v3915)
  t293 = extract<39:32>(v3915)
  t294 = extract<31:24>(v3915)
  t295 = extract<23:16>(v3915)
  t296 = extract<15:8>(v3915)
  t297 = (v4010 - v4017)
  t298 = (extract<31:0>(v4036) & extract<31:0>(v3957))
  t299 = extract<63:56>(v4096)
  t300 = extract<55:48>(v4096)
  t301 = extract<47:40>(v4096)
  t302 = extract<39:32>(v4096)
  t303 = extract<31:24>(v4095)
  t304 = extract<23:16>(v4095)
  t305 = extract<15:8>(v4095)
  t306 = extract<63:56>(v4057)
  t307 = extract<55:48>(v4057)
  t308 = extract<47:40>(v4057)
  t309 = extract<39:32>(v4057)
  t310 = extract<31:24>(v4057)
  t311 = extract<23:16>(v4057)
  t312 = extract<15:8>(v4057)
  t313 = extract<63:56>(v4473)
  t314 = extract<55:48>(v4473)
  t315 = extract<47:40>(v4473)
  t316 = extract<39:32>(v4473)
  t317 = extract<31:24>(v4473)
  t318 = extract<23:16>(v4473)
  t319 = extract<15:8>(v4473)
  t320 = extract<63:56>(v5329)
  t321 = extract<55:48>(v5329)
  t322 = extract<47:40>(v5329)
  t323 = extract<39:32>(v5329)
  t324 = extract<31:24>(v5329)
  t325 = extract<23:16>(v5329)
  t326 = extract<15:8>(v5329)
  t327 = extract<63:56>(v5342)
  t328 = extract<55:48>(v5342)
  t329 = extract<47:40>(v5342)
  t330 = extract<39:32>(v5342)
  t331 = extract<31:24>(v5342)
  t332 = extract<23:16>(v5342)
  t333 = extract<15:8>(v5342)
  t334 = extract<63:56>(v5355)
  t335 = extract<55:48>(v5355)
  t336 = extract<47:40>(v5355)
  t337 = extract<39:32>(v5355)
  t338 = extract<31:24>(v5355)
  t339 = extract<23:16>(v5355)
  t340 = extract<15:8>(v5355)
  t341 = extract<63:56>(v5368)
  t342 = extract<55:48>(v5368)
  t343 = extract<47:40>(v5368)
  t344 = extract<39:32>(v5368)
  t345 = extract<31:24>(v5368)
  t346 = extract<23:16>(v5368)
  t347 = extract<15:8>(v5368)
  t348 = extract<63:56>(v5381)
  t349 = extract<55:48>(v5381)
  t350 = extract<47:40>(v5381)
  t351 = extract<39:32>(v5381)
  t352 = extract<31:24>(v5381)
  t353 = extract<23:16>(v5381)
  t354 = extract<15:8>(v5381)
  t355 = extract<63:56>(v5394)
  t356 = extract<55:48>(v5394)
  t357 = extract<47:40>(v5394)
  t358 = extract<39:32>(v5394)
  t359 = extract<31:24>(v5394)
  t360 = extract<23:16>(v5394)
  t361 = extract<15:8>(v5394)
  t362 = extract<63:56>(v5407)
  t363 = extract<55:48>(v5407)
  t364 = extract<47:40>(v5407)
  t365 = extract<39:32>(v5407)
  t366 = extract<31:24>(v5407)
  t367 = extract<23:16>(v5407)
  t368 = extract<15:8>(v5407)
  t369 = extract<63:56>(v5420)
  t370 = extract<55:48>(v5420)
  t371 = extract<47:40>(v5420)
  t372 = extract<39:32>(v5420)
  t373 = extract<31:24>(v5420)
  t374 = extract<23:16>(v5420)
  t375 = extract<15:8>(v5420)
  t376 = extract<63:56>(v5433)
  t377 = extract<55:48>(v5433)
  t378 = extract<47:40>(v5433)
  t379 = extract<39:32>(v5433)
  t380 = extract<31:24>(v5433)
  t381 = extract<23:16>(v5433)
  t382 = extract<15:8>(v5433)
  t383 = extract<63:56>(v5679)
  t384 = extract<55:48>(v5679)
  t385 = extract<47:40>(v5679)
  t386 = extract<39:32>(v5679)
  t387 = extract<31:24>(v5679)
  t388 = extract<23:16>(v5679)
  t389 = extract<15:8>(v5679)
  t390 = (extract<31:0>(v5817) & 0x37354fd)
  t391 = (v5801 - v5794)
  t392 = (extract<31:0>(v5810) + zext<?>(v5834))
  t393 = (v5801 - v5849)
  t394 = (v5840 - (v5824 + zext<?>(v5858)))
  t395 = (v5864 + 0x3b9aa7e)
  t396 = extract<63:56>(v6138)
  t397 = extract<55:48>(v6138)
  t398 = extract<47:40>(v6138)
  t399 = extract<39:32>(v6138)
  t400 = extract<31:24>(v6138)
  t401 = extract<23:16>(v6138)
  t402 = extract<15:8>(v6138)
  t403 = extract<31:0>(v6195)
  t404 = extract<63:56>(v6346)
  t405 = extract<55:48>(v6346)
  t406 = extract<47:40>(v6346)
  t407 = extract<39:32>(v6346)
  t408 = extract<31:24>(v6346)
  t409 = extract<23:16>(v6346)
  t410 = extract<15:8>(v6346)
  t411 = extract<31:0>(v6369)
  t412 = (v6379 & 0x1ffffff)
  t413 = extract<31:0>(v6438)
  t414 = -(v6403)
  t415 = (v6445 + extract<31:0>(v6471))
  t416 = (v6490 & 0x1ffffff)
  t417 = (v6490 - v6448)
  t418 = (v6509 - extract<31:0>(v6488))
  t419 = (0x1ffffff & v6518)
  t420 = extract<31:0>(v6556)
  t421 = -(v6501)
  t422 = (extract<31:0>(v6438) + extract<31:0>(v6471))
  t423 = (v6590 & 0x1ffffff)
  t424 = (extract<31:0>(v6613) & extract<31:0>(v6471))
  t425 = (v6615 | extract<31:0>(v6588))
  t426 = (v6527 - v6501)
  t427 = extract<63:56>(v6648)
  t428 = extract<55:48>(v6648)
  t429 = extract<47:40>(v6648)
  t430 = extract<39:32>(v6648)
  t431 = extract<31:24>(v6648)
  t432 = extract<23:16>(v6648)
  t433 = extract<15:8>(v6648)
  t434 = extract<63:56>(v6025)
  t435 = extract<55:48>(v6025)
  t436 = extract<47:40>(v6025)
  t437 = extract<39:32>(v6025)
  t438 = extract<31:24>(v6025)
  t439 = extract<23:16>(v6025)
  t440 = extract<15:8>(v6025)
  t441 = extract<63:56>(v6672)
  t442 = extract<55:48>(v6672)
  t443 = extract<47:40>(v6672)
  t444 = extract<39:32>(v6672)
  t445 = extract<31:24>(v6672)
  t446 = extract<23:16>(v6672)
  t447 = extract<15:8>(v6672)
  t448 = extract<63:56>(v6685)
  t449 = extract<55:48>(v6685)
  t450 = extract<47:40>(v6685)
  t451 = extract<39:32>(v6685)
  t452 = extract<31:24>(v6685)
  t453 = extract<23:16>(v6685)
  t454 = extract<15:8>(v6685)
  t455 = (v6448 + extract<31:0>(v6488))
  t456 = -(v6702)
  t457 = (v6711 & 0x1ffffff)
  t458 = (extract<31:0>(v6734) & extract<31:0>(v6488))
  t459 = (v6736 | extract<31:0>(v6700))
  t460 = (v6744 + v6565)
  t461 = (v6761 + v6623)
  t462 = (v6770 - v6752)
  t463 = extract<63:56>(v6900)
  t464 = extract<55:48>(v6900)
  t465 = extract<47:40>(v6900)
  t466 = extract<39:32>(v6900)
  t467 = extract<31:24>(v6900)
  t468 = extract<23:16>(v6900)
  t469 = extract<15:8>(v6900)
  t470 = extract<63:56>(v7244)
  t471 = extract<55:48>(v7244)
  t472 = extract<47:40>(v7244)
  t473 = extract<39:32>(v7244)
  t474 = extract<31:24>(v7244)
  t475 = extract<23:16>(v7244)
  t476 = extract<15:8>(v7244)
  t477 = extract<63:56>(v7281)
  t478 = extract<55:48>(v7281)
  t479 = extract<47:40>(v7281)
  t480 = extract<39:32>(v7281)
  t481 = extract<31:24>(v7281)
  t482 = extract<23:16>(v7281)
  t483 = extract<15:8>(v7281)
  t484 = extract<63:56>(v7396)
  t485 = extract<55:48>(v7396)
  t486 = extract<47:40>(v7396)
  t487 = extract<39:32>(v7396)
  t488 = extract<31:24>(v7396)
  t489 = extract<23:16>(v7396)
  t490 = extract<15:8>(v7396)
  t491 = extract<63:56>(v7483)
  t492 = extract<55:48>(v7483)
  t493 = extract<47:40>(v7483)
  t494 = extract<39:32>(v7483)
  t495 = extract<31:24>(v7483)
  t496 = extract<23:16>(v7483)
  t497 = extract<15:8>(v7483)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141390df0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141433ba7: mov rbp, rsp
    rbp = v2770;

    // 0x141433bb1: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141433bb9: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141433bd5: mov rcx, rdx
    rcx = v2805;

    // 0x141433bdb: mov rsi, rcx
    rsi = v2809;

    // 0x141433c15: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141433c35: mov rsi, r9
    rsi = v2894;

    // 0x141433c38: or rsi, r10
    rsi = v2907;

    // 0x141433c3b: imul r8, rsi
    r8 = v2829;

    // 0x141433c59: mov r8, rdx
    r8 = v2956;

    // 0x141433c6c: imul r9, rsi
    r9 = v2976;

    // 0x141433c97: imul r8, rsi
    r8 = v3034;

    // 0x141433cda: add r8, rdx
    r8 = v3086;

    // 0x141433ced: mov r9, r8
    r9 = v3124;

    // 0x141433d34: sub rcx, rsi
    rcx = v3225;

    // 0x141433d47: add r9, rsi
    r9 = v3251;

    // 0x141433d4e: add r9, rdx
    r9 = v3259;

    // 0x141433d55: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141433d5d: mov rsi, r8
    rsi = v3290;

    // 0x141433d6e: mov rax, rsi
    rax = v3294;

    // 0x141433d74: mov rcx, rax
    rcx = v3305;

    // 0x141433da5: add rax, rcx
    rax = v3310;

    // 0x141433db4: mov r8, rax
    r8 = v3376;

    // 0x141433dba: add r8, r8
    r8 = v3396;

    // 0x141433dbd: lea rcx, [rax + rsi]
    rcx = v3392;

    // 0x141433dc1: mov r9, rcx
    r9 = v3411;

    // 0x141433dc4: sub rcx, r8
    rcx = v3411;

    // 0x141433dca: mov r8, rax
    r8 = v3376;

    // 0x141433e29: mov rax, r11
    rax = v2875;

    // 0x141433e4d: sub rdx, rcx
    rdx = v3603;

    // 0x141433e61: add rsi, r8
    rsi = v3539;

    // 0x141433e64: add rsi, rcx
    rsi = v3637;

    // 0x141433e6e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141433e80: mov rsi, rcx
    rsi = v3664;

    // 0x141433e83: mov rbx, rcx
    rbx = v3664;

    // 0x141433e86: xor rsi, rax
    rsi = t1;

    // 0x141433e89: imul rsi, rax
    rsi = t2;

    // 0x141433e8d: mov rcx, rsi
    rcx = v3679;

    // 0x141433e90: shr rcx, 0x3c
    rcx = t3;

    // 0x141433e94: mov rdx, rsi
    rdx = v3679;

    // 0x141433e97: shr rdx, 0x20
    rdx = t4;

    // 0x141433e9b: shr rdx, cl
    rdx = t5;

    // 0x141433ea8: mov r9, rbx
    r9 = v3670;

    // 0x141433eab: xor r9, r8
    r9 = t6;

    // 0x141433eae: imul r9, r8
    r9 = t7;

    // 0x141433eb2: mov rcx, r9
    rcx = v3719;

    // 0x141433eb5: shr rcx, 0x3c
    rcx = t8;

    // 0x141433eb9: mov r11, r9
    r11 = v3719;

    // 0x141433ebc: shr r11, 0x20
    r11 = t9;

    // 0x141433ec0: shr r11, cl
    r11 = t10;

    // 0x141433ec3: xor rdx, rsi
    rdx = t11;

    // 0x141433ec6: imul rdx, rax
    rdx = t12;

    // 0x141433eca: xor r11, r9
    r11 = t13;

    // 0x141433ecd: imul r11, r8
    r11 = t14;

    // 0x141433edb: mov r8, rbx
    r8 = v3670;

    // 0x141433ede: xor r8, rsi
    r8 = t15;

    // 0x141433ee1: imul r8, rsi
    r8 = t16;

    // 0x141433ee5: mov rcx, r8
    rcx = v3781;

    // 0x141433ee8: shr rcx, 0x3c
    rcx = t17;

    // 0x141433eec: mov rax, r8
    rax = v3781;

    // 0x141433eef: shr rax, 0x20
    rax = t18;

    // 0x141433ef3: shr rax, cl
    rax = t19;

    // 0x141433ef6: xor rax, r8
    rax = t20;

    // 0x141433ef9: imul rax, rsi
    rax = t21;

    // 0x141433efd: xor rax, rdx
    rax = t22;

    // 0x141433f0a: mov r8, rbx
    r8 = v3670;

    // 0x141433f14: xor r8, rsi
    r8 = t23;

    // 0x141433f17: imul r8, rsi
    r8 = t24;

    // 0x141433f1b: mov rcx, r8
    rcx = v3850;

    // 0x141433f1e: shr rcx, 0x3c
    rcx = t25;

    // 0x141433f22: mov r9, r8
    r9 = v3850;

    // 0x141433f25: shr r9, 0x20
    r9 = t26;

    // 0x141433f29: shr r9, cl
    r9 = t27;

    // 0x141433f36: xor rcx, rax
    rcx = t28;

    // 0x141433f39: xor r9, r8
    r9 = t29;

    // 0x141433f3c: imul r9, rsi
    r9 = t30;

    // 0x141433f40: xor r9, rdx
    r9 = t31;

    // 0x141433f4d: xor r8, r9
    r8 = t32;

    // 0x141433f50: xor r11, rdx
    r11 = t33;

    // 0x141433f61: add rax, r11
    rax = t34;

    // 0x141433f66: or r8, rcx
    r8 = t35;

    // 0x141433f69: sete sil
    rsi = t36;

    // 0x141433f77: mov r9, rbx
    r9 = v3670;

    // 0x141433f7a: xor r9, r8
    r9 = t37;

    // 0x141433f7d: imul r9, r8
    r9 = t38;

    // 0x141433f81: mov rcx, r9
    rcx = v3970;

    // 0x141433f84: shr rcx, 0x3c
    rcx = t39;

    // 0x141433f88: mov r11, r9
    r11 = v3970;

    // 0x141433f8b: shr r11, 0x20
    r11 = t40;

    // 0x141433f8f: shr r11, cl
    r11 = t41;

    // 0x141433f92: xor r11, r9
    r11 = t42;

    // 0x141433f95: imul r11, r8
    r11 = t43;

    // 0x141433f99: xor r11, rdx
    r11 = t44;

    // 0x141433fab: sete dl
    rdx = t45;

    // 0x141433fae: mov r11, rdx
    r11 = v4034;

    // 0x141433fb1: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141433fb6: mov r13, r12
    r13 = v2673;

    // 0x141433fc7: mov r9, rcx
    r9 = v4038;

    // 0x141433fca: mov rbx, rcx
    rbx = v4038;

    // 0x141433fcd: xor r9, r8
    r9 = t46;

    // 0x141433fd0: imul r9, r8
    r9 = t47;

    // 0x141433fd4: mov rcx, r9
    rcx = v4066;

    // 0x141433fd7: shr rcx, 0x3c
    rcx = t48;

    // 0x141433fdb: mov rdx, r9
    rdx = v4066;

    // 0x141433fde: shr rdx, 0x20
    rdx = t49;

    // 0x141433fe2: shr rdx, cl
    rdx = t50;

    // 0x141433fe5: and r11d, esi
    r11 = t51;

    // 0x141433fe8: mov r14, r11
    r14 = v4096;

    // 0x141433ff2: xor rdx, r9
    rdx = t52;

    // 0x141433ff5: imul rdx, r8
    rdx = t53;

    // 0x141434003: mov r8, rbx
    r8 = v4057;

    // 0x141434006: xor r8, rsi
    r8 = t54;

    // 0x141434009: imul r8, rsi
    r8 = t55;

    // 0x14143400d: mov rcx, r8
    rcx = v4138;

    // 0x141434010: shr rcx, 0x3c
    rcx = t56;

    // 0x141434014: mov r9, r8
    r9 = v4138;

    // 0x141434017: shr r9, 0x20
    r9 = t57;

    // 0x14143401b: shr r9, cl
    r9 = t58;

    // 0x14143401e: xor r9, r8
    r9 = t59;

    // 0x141434021: imul r9, rsi
    r9 = t60;

    // 0x141434025: xor r9, rdx
    r9 = t61;

    // 0x141434032: xor rsi, r9
    rsi = t62;

    // 0x14143403f: mov r11, rbx
    r11 = v4057;

    // 0x141434042: xor r11, r9
    r11 = t63;

    // 0x141434045: imul r11, r9
    r11 = t64;

    // 0x141434049: mov rcx, r11
    rcx = v4205;

    // 0x14143404c: shr rcx, 0x3c
    rcx = t65;

    // 0x141434050: mov r8, r11
    r8 = v4205;

    // 0x141434053: shr r8, 0x20
    r8 = t66;

    // 0x141434057: shr r8, cl
    r8 = t67;

    // 0x14143405a: xor r8, r11
    r8 = t68;

    // 0x14143405d: imul r8, r9
    r8 = t69;

    // 0x141434061: xor r8, rdx
    r8 = t70;

    // 0x14143406e: mov r11, rbx
    r11 = v4057;

    // 0x141434071: mov r12, rbx
    r12 = v4057;

    // 0x14143407b: xor r11, r9
    r11 = t71;

    // 0x14143407e: imul r11, r9
    r11 = t72;

    // 0x141434082: mov rcx, r11
    rcx = v4276;

    // 0x141434085: shr rcx, 0x3c
    rcx = t73;

    // 0x141434089: mov rbx, r11
    rbx = v4276;

    // 0x14143408c: shr rbx, 0x20
    rbx = t74;

    // 0x141434090: shr rbx, cl
    rbx = t75;

    // 0x14143409d: xor rcx, r8
    rcx = t76;

    // 0x1414340a0: or rcx, rsi
    rcx = t77;

    // 0x1414340a3: xor rbx, r11
    rbx = t78;

    // 0x1414340a6: imul rbx, r9
    rbx = t79;

    // 0x1414340aa: xor rbx, rdx
    rbx = t80;

    // 0x1414340b7: xor r8, rbx
    r8 = t81;

    // 0x1414340ba: imul rax, r14
    rax = t82;

    // 0x1414340d2: sub rsi, rax
    rsi = t83;

    // 0x1414340dc: or r8, rcx
    r8 = t84;

    // 0x1414340df: sete r9b
    r9 = t85;

    // 0x1414340e3: mov r11, r9
    r11 = v4400;

    // 0x1414340f0: mov r9, r12
    r9 = v4256;

    // 0x1414340f3: xor r9, r8
    r9 = t86;

    // 0x1414340f6: imul r9, r8
    r9 = t87;

    // 0x1414340fa: mov rcx, r9
    rcx = v4415;

    // 0x1414340fd: shr rcx, 0x3c
    rcx = t88;

    // 0x141434101: mov rbx, r9
    rbx = v4415;

    // 0x141434104: shr rbx, 0x20
    rbx = t89;

    // 0x141434108: shr rbx, cl
    rbx = t90;

    // 0x141434112: xor rbx, r9
    rbx = t91;

    // 0x141434115: imul rbx, r8
    rbx = t92;

    // 0x141434119: xor rbx, rdx
    rbx = t93;

    // 0x141434123: add rsi, rax
    rsi = v4348;

    // 0x141434126: mov rax, rbx
    rax = v4473;

    // 0x141434129: sub rax, rsi
    rax = t94;

    // 0x141434136: add r12, rax
    r12 = t95;

    // 0x14143413d: add r12, rsi
    r12 = v4491;

    // 0x14143414e: mov rdi, rax
    rdi = v4531;

    // 0x141434151: mov r9, rax
    r9 = v4531;

    // 0x14143415b: mov rcx, rdi
    rcx = v4546;

    // 0x141434162: mov rsi, rdi
    rsi = v4546;

    // 0x141434169: shr rsi, cl
    rsi = v4561;

    // 0x141434176: mov r11, rax
    r11 = v4531;

    // 0x141434180: mov rcx, r11
    rcx = v4586;

    // 0x141434187: mov rax, r11
    rax = v4586;

    // 0x1414341b9: mov rdi, r9
    rdi = v4537;

    // 0x1414341c3: mov rcx, rdi
    rcx = v4664;

    // 0x1414341ca: mov r8, rdi
    r8 = v4664;

    // 0x1414341f5: mov r8, r9
    r8 = v4537;

    // 0x141434206: mov rcx, r8
    rcx = v4742;

    // 0x14143420d: mov r11, r8
    r11 = v4742;

    // 0x141434248: sub r14, r12
    r14 = t96;

    // 0x141434264: mov r8, rcx
    r8 = v4863;

    // 0x141434275: mov rsi, r9
    rsi = v4537;

    // 0x14143427f: mov rcx, rsi
    rcx = v4894;

    // 0x141434286: mov rdi, rsi
    rdi = v4894;

    // 0x1414342a1: mov rax, rdi
    rax = v4934;

    // 0x1414342a4: sub rax, r12
    rax = t97;

    // 0x1414342a7: sub rax, r14
    rax = v4954;

    // 0x1414342b4: add r13, rax
    r13 = t98;

    // 0x1414342b7: mov rax, qword ptr [rbp - 0x58]
    rax = v3290;

    // 0x1414342bb: mov rdi, rax
    rdi = v4980;

    // 0x1414342c8: xor rdi, r9
    rdi = v4984;

    // 0x1414342cf: mov rcx, rdi
    rcx = v4993;

    // 0x1414342d6: mov rdx, rdi
    rdx = v4993;

    // 0x1414342e0: mov r10, rax
    r10 = v4980;

    // 0x1414342ed: xor r10, r11
    r10 = v5024;

    // 0x1414342f4: mov rcx, r10
    rcx = v5033;

    // 0x1414342fb: mov rsi, r10
    rsi = v5033;

    // 0x141434323: mov r11, rax
    r11 = v4980;

    // 0x141434326: mov rdx, rax
    rdx = v4980;

    // 0x141434333: xor rdx, rax
    rdx = v5104;

    // 0x14143433a: mov rcx, rdx
    rcx = v5113;

    // 0x141434341: mov r10, rdx
    r10 = v5113;

    // 0x141434369: mov r8, qword ptr [rbp - 8]
    r8 = v3212;

    // 0x141434374: add rdx, r12
    rdx = v4523;

    // 0x141434381: sub r9, rdx
    r9 = t99;

    // 0x141434398: mov rdi, r11
    rdi = v5100;

    // 0x14143439b: mov r8, r11
    r8 = v5100;

    // 0x1414343a8: xor rdi, r10
    rdi = v5241;

    // 0x1414343af: mov rcx, rdi
    rcx = v5250;

    // 0x1414343b6: mov r11, rdi
    r11 = v5250;

    // 0x1414343da: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x1414343de: mov r11, qword ptr [rcx]
    r11 = v2710;

    // 0x1414343e8: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1414343f3: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1414343fb: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x141434409: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x141434414: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x141434422: mov rax, qword ptr [rcx + 0x120]
    rax = v2057;

    // 0x141434430: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x14143443e: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x14143444c: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x141434464: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2928;

    // 0x14143447d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2996;

    // 0x141434496: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3065;

    // 0x1414344a9: mov rdi, r8
    rdi = v5239;

    // 0x1414344b6: xor rdi, r8
    rdi = v5501;

    // 0x1414344bd: mov rcx, rdi
    rcx = v5510;

    // 0x1414344c4: mov rax, rdi
    rax = v5510;

    // 0x1414344e5: sub rax, r12
    rax = t100;

    // 0x1414344e8: sub rax, r14
    rax = v5577;

    // 0x1414344eb: sub rax, r13
    rax = v5585;

    // 0x1414344ee: sub rax, r9
    rax = v5593;

    // 0x1414344fb: add rdi, rax
    rdi = t101;

    // 0x1414344fe: add rdx, r11
    rdx = t102;

    // 0x141434501: add rdx, r9
    rdx = v5619;

    // 0x14143450e: add rax, rdx
    rax = t103;

    // 0x141434511: mov rdx, rax
    rdx = v5637;

    // 0x141434518: mov r13, qword ptr [rbp - 0x90]
    r13 = v2794;

    // 0x141434528: mov rax, r10
    rax = v5467;

    // 0x14143452e: add rdx, rdi
    rdx = v5645;

    // 0x141434535: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4057;

    // 0x14143453c: sub rax, rcx
    rax = t104;

    // 0x141434544: add rax, rcx
    rax = v5698;

    // 0x141434551: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3670;

    // 0x141434558: and rcx, rbx
    rcx = t105;

    // 0x14143455b: add rcx, rcx
    rcx = t106;

    // 0x141434568: add rdx, rbx
    rdx = t107;

    // 0x14143456b: mov rdi, rdx
    rdi = v5741;

    // 0x14143456e: sub rdx, rcx
    rdx = t108;

    // 0x141434571: mov r14, qword ptr [rbp - 0x88]
    r14 = v5329;

    // 0x141434578: mov rsi, r14
    rsi = v5759;

    // 0x14143457b: sub rsi, rax
    rsi = t109;

    // 0x14143457e: mov r10, qword ptr [rbp - 0x50]
    r10 = v4444;

    // 0x141434582: mov rcx, r10
    rcx = v5771;

    // 0x141434589: mov r8, qword ptr [rbp - 0x80]
    r8 = v4863;

    // 0x14143458d: or r8, qword ptr [rbp - 0x30]
    r8 = v4835;

    // 0x141434591: mov r12, r8
    r12 = v5781;

    // 0x141434594: mov r8, rbx
    r8 = v5722;

    // 0x1414345a1: and r8, r11
    r8 = t110;

    // 0x1414345a4: and rdi, r11
    rdi = t111;

    // 0x1414345a7: mov r9, rbx
    r9 = v5722;

    // 0x1414345aa: shr r9, 0x26
    r9 = t112;

    // 0x1414345ae: shr rbx, 0x25
    rbx = t113;

    // 0x1414345b2: and ebx, 0x37354fd
    rbx = t114;

    // 0x1414345bb: adc r9d, 0
    r9 = t115;

    // 0x1414345bf: and rdx, r11
    rdx = t116;

    // 0x1414345c5: sbb r9d, ebx
    r9 = t117;

    // 0x1414345d2: mov r8, qword ptr [rbp - 0x38]
    r8 = v3271;

    // 0x1414345d6: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3645;

    // 0x1414345e1: add r9d, 0x3b9aa7e
    r9 = t118;

    // 0x1414345e8: shl r9, 0x26
    r9 = t119;

    // 0x1414345ec: sub rdx, rax
    rdx = t120;

    // 0x1414345ef: add rdx, r9
    rdx = t121;

    // 0x1414345fc: imul rdi, r14
    rdi = t122;

    // 0x141434600: sub rdx, rcx
    rdx = v5914;

    // 0x14143460b: sub rdi, rax
    rdi = t123;

    // 0x14143460e: sub rdi, rcx
    rdi = v5951;

    // 0x141434611: sub rdi, rdx
    rdi = v5959;

    // 0x141434614: add rdx, rcx
    rdx = v5775;

    // 0x141434617: sub rsi, rdx
    rsi = v5763;

    // 0x14143461a: add rdx, rax
    rdx = v5712;

    // 0x14143461d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5204;

    // 0x141434625: sub rsi, rdi
    rsi = v5983;

    // 0x141434628: add rdx, rdi
    rdx = v5991;

    // 0x14143462f: add rdx, rsi
    rdx = v6013;

    // 0x141434632: mov rdi, qword ptr [rbp - 8]
    rdi = v5342;

    // 0x141434636: mov r8, qword ptr [rbp - 0x98]
    r8 = v5407;

    // 0x14143463d: sub rdi, r8
    rdi = t124;

    // 0x141434640: mov rax, r13
    rax = v5651;

    // 0x14143464b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2894;

    // 0x14143464f: or rbx, rax
    rbx = v6058;

    // 0x141434652: or rbx, r12
    rbx = v6060;

    // 0x141434655: mov rsi, rcx
    rsi = v5999;

    // 0x141434658: or rsi, r15
    rsi = v5541;

    // 0x14143465f: mov r12, r15
    r12 = v5541;

    // 0x141434666: or rsi, r10
    rsi = v5771;

    // 0x141434669: or rsi, rbx
    rsi = v6067;

    // 0x141434670: mov rcx, rdi
    rcx = v6037;

    // 0x141434673: imul rcx, rsi
    rcx = v6132;

    // 0x141434677: add rcx, r8
    rcx = t125;

    // 0x14143467e: mov r9, qword ptr [rbp - 0x58]
    r9 = v3290;

    // 0x141434682: mov rdi, r9
    rdi = v6157;

    // 0x14143468f: or rdi, r8
    rdi = v6161;

    // 0x141434692: lea rcx, [r9 + r8]
    rcx = v6161;

    // 0x141434696: mov rsi, rcx
    rsi = v6170;

    // 0x14143469c: mov rdi, r9
    rdi = v6157;

    // 0x1414346a3: mov r15, qword ptr [rbp - 0x78]
    r15 = v5368;

    // 0x1414346a7: mov r9, r15
    r9 = v6191;

    // 0x1414346aa: shr r9, 0x26
    r9 = t126;

    // 0x1414346ae: add r9d, edi
    r9 = t127;

    // 0x1414346b1: mov rdi, r15
    rdi = v6191;

    // 0x1414346b4: and rdi, r11
    rdi = t128;

    // 0x1414346c4: lea r8, [rcx + r15]
    r8 = v6191;

    // 0x1414346c8: and r8, r11
    r8 = t129;

    // 0x1414346ce: adc r14d, r9d
    r14 = t127;

    // 0x1414346d7: sbb r14d, 0
    r14 = t127;

    // 0x1414346db: shl r14, 0x26
    r14 = t130;

    // 0x1414346df: or r14, r8
    r14 = t131;

    // 0x1414346ec: imul rcx, r14
    rcx = t132;

    // 0x1414346fa: imul rsi, r14
    rsi = t133;

    // 0x1414346fe: add rsi, qword ptr [rbp - 0xc0]
    rsi = t134;

    // 0x141434705: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3182;

    // 0x141434709: or rdi, rax
    rdi = v6326;

    // 0x14143470c: or rdi, r12
    rdi = v6328;

    // 0x14143470f: imul rdi, rsi
    rdi = v6318;

    // 0x141434713: add rdi, rcx
    rdi = t135;

    // 0x14143471a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5467;

    // 0x141434724: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5420;

    // 0x14143472b: or eax, r10d
    rax = t136;

    // 0x14143472e: lea edi, [r11 + r10]
    rdi = t137;

    // 0x141434732: mov r14d, edi
    r14 = t137;

    // 0x141434743: and r14d, r9d
    r14 = t138;

    // 0x141434749: mov rsi, r11
    rsi = v6365;

    // 0x141434756: mov rcx, r10
    rcx = v6369;

    // 0x141434759: shr rcx, 0x19
    rcx = t139;

    // 0x14143475d: lea r13d, [rsi + rcx]
    r13 = t140;

    // 0x141434761: or esi, ecx
    rsi = t141;

    // 0x141434769: seta r8b
    r8 = t142;

    // 0x141434773: seta r15b
    r15 = t143;

    // 0x141434777: add r13d, r8d
    r13 = t144;

    // 0x14143477a: mov eax, r13d
    rax = t144;

    // 0x14143477d: and eax, r9d
    rax = t145;

    // 0x141434780: sub r13d, esi
    r13 = t146;

    // 0x141434783: sub r13d, r15d
    r13 = t147;

    // 0x141434786: and r9d, r13d
    r9 = t148;

    // 0x141434789: shl r13, 0x19
    r13 = t149;

    // 0x14143478d: or rdi, r13
    rdi = v6535;

    // 0x141434794: shr r10, 0x32
    r10 = t150;

    // 0x14143479b: or r13d, r10d
    r13 = t151;

    // 0x1414347a4: seta r14b
    r14 = t152;

    // 0x1414347a8: add ecx, r8d
    rcx = t153;

    // 0x1414347b4: sete r12b
    r12 = t154;

    // 0x1414347b8: and r12d, r8d
    r12 = t155;

    // 0x1414347bb: or r12d, r14d
    r12 = t156;

    // 0x1414347c3: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x1414347c7: mov r8, qword ptr [rbp - 0x28]
    r8 = v5679;

    // 0x1414347d2: mov rdx, qword ptr [rbp - 8]
    rdx = v6138;

    // 0x1414347da: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6346;

    // 0x1414347e2: mov r8, rax
    r8 = v6646;

    // 0x1414347e5: seta cl
    rcx = t157;

    // 0x1414347e8: add esi, r15d
    rsi = t158;

    // 0x1414347eb: neg esi
    rsi = t159;

    // 0x1414347f5: sete al
    rax = t160;

    // 0x1414347f8: and eax, r15d
    rax = t161;

    // 0x1414347fb: or eax, ecx
    rax = t162;

    // 0x1414347fd: add eax, r13d
    rax = t163;

    // 0x141434800: add r11d, r10d
    r11 = t164;

    // 0x141434803: add r11d, r12d
    r11 = t165;

    // 0x141434806: sub r11d, eax
    r11 = t166;

    // 0x141434813: and rax, rdi
    rax = t167;

    // 0x141434816: shl r11, 0x32
    r11 = t168;

    // 0x14143481a: or rax, r11
    rax = t169;

    // 0x14143481d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4444;

    // 0x141434821: or rbx, rsi
    rbx = v6067;

    // 0x14143482e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5355;

    // 0x141434835: imul rcx, rdx
    rcx = t170;

    // 0x141434839: sub rdx, rax
    rdx = t171;

    // 0x14143483c: imul rbx, rdx
    rbx = v6828;

    // 0x141434840: sub rcx, rax
    rcx = t172;

    // 0x141434843: add rax, rbx
    rax = t173;

    // 0x141434846: sub rcx, rbx
    rcx = t174;

    // 0x141434849: sub rdx, rbx
    rdx = t175;

    // 0x14143484c: mov r14, qword ptr [rbp - 0x68]
    r14 = v5204;

    // 0x141434854: add rax, rcx
    rax = v6848;

    // 0x141434857: sub rdx, rcx
    rdx = v6864;

    // 0x14143485a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5541;

    // 0x141434862: add rdx, rax
    rdx = v6878;

    // 0x14143486c: mov r15, r8
    r15 = v6698;

    // 0x14143486f: mov rax, qword ptr [rbp - 0x40]
    rax = v3915;

    // 0x141434873: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4473;

    // 0x14143487a: sub rcx, rax
    rcx = t176;

    // 0x141434887: add r11, rcx
    r11 = t177;

    // 0x14143488a: mov rcx, rsi
    rcx = v6811;

    // 0x141434891: add r11, rax
    r11 = v6921;

    // 0x141434894: mov rax, qword ptr [rbp - 0x108]
    rax = v4934;

    // 0x14143489b: sub rax, r11
    rax = t178;

    // 0x1414348a8: add rsi, rax
    rsi = t179;

    // 0x1414348b5: mov r9, qword ptr [rbp - 0x120]
    r9 = v4096;

    // 0x1414348bc: imul r10, r9
    r10 = t180;

    // 0x1414348ca: add r8, r10
    r8 = t181;

    // 0x1414348cd: mov rax, qword ptr [rbp - 0x60]
    rax = v4354;

    // 0x1414348d9: sub r10, r8
    r10 = v6981;

    // 0x1414348e6: add r8, r10
    r8 = t182;

    // 0x1414348f1: mov rbx, rcx
    rbx = v6943;

    // 0x1414348f4: sub r10, r8
    r10 = v7012;

    // 0x141434901: add r8, r10
    r8 = t183;

    // 0x14143490d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4863;

    // 0x141434923: imul r9, r12
    r9 = t184;

    // 0x141434927: sub r10, r8
    r10 = v7047;

    // 0x14143492a: add r12, r10
    r12 = t185;

    // 0x141434931: lea r8, [r11 + rsi]
    r8 = v6949;

    // 0x14143493f: sub rsi, r8
    rsi = t186;

    // 0x141434946: sub r10, r12
    r10 = v7103;

    // 0x141434953: add r13, r10
    r13 = t187;

    // 0x14143495a: or r14, rax
    r14 = v6995;

    // 0x14143495d: or r14, rdi
    r14 = v6894;

    // 0x141434960: or r14, qword ptr [rbp - 0x20]
    r14 = v5788;

    // 0x141434964: or r14, rbx
    r14 = v7045;

    // 0x141434967: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3290;

    // 0x14143496b: mov rbx, rdi
    rbx = v7189;

    // 0x14143496e: mov rax, qword ptr [rbp - 0x128]
    rax = v3539;

    // 0x14143497c: add rbx, rax
    rbx = v7193;

    // 0x141434986: mov rax, qword ptr [rbp - 0xe8]
    rax = v5381;

    // 0x14143498d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5450;

    // 0x141434994: sub rax, rcx
    rax = v7226;

    // 0x141434997: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6114;

    // 0x14143499b: imul rax, rdx
    rax = v7230;

    // 0x14143499f: add rax, rcx
    rax = v7240;

    // 0x1414349ab: mov rax, qword ptr [rbp - 0xf8]
    rax = v5394;

    // 0x1414349b2: mov r14, rax
    r14 = v7265;

    // 0x1414349b5: sub r14, rbx
    r14 = v7267;

    // 0x1414349b8: imul r14, rdx
    r14 = v7269;

    // 0x1414349bc: add r14, rbx
    r14 = v7277;

    // 0x1414349c6: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5484;

    // 0x1414349cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5368;

    // 0x1414349d1: sub rbx, rcx
    rbx = t188;

    // 0x1414349d9: add rbx, rcx
    rbx = v7302;

    // 0x1414349dc: mov r14, qword ptr [rbp - 0x100]
    r14 = v5433;

    // 0x1414349e3: sub r14, rbx
    r14 = t189;

    // 0x1414349e6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4444;

    // 0x1414349ee: sub rax, rbx
    rax = t190;

    // 0x1414349f1: sub rax, rcx
    rax = v7340;

    // 0x1414349f9: add rbx, rcx
    rbx = v7316;

    // 0x1414349fc: sub r14, rcx
    r14 = v7326;

    // 0x1414349ff: add rbx, rax
    rbx = v7360;

    // 0x141434a02: sub r14, rax
    r14 = v7368;

    // 0x141434a0a: add r14, rbx
    r14 = v7376;

    // 0x141434a14: mov rax, qword ptr [rbp - 0xd8]
    rax = v5559;

    // 0x141434a1b: sub rax, r11
    rax = t191;

    // 0x141434a1e: sub rax, qword ptr [rbp - 0x40]
    rax = v7417;

    // 0x141434a22: sub rax, rsi
    rax = v7425;

    // 0x141434a2f: add rdx, rax
    rdx = t192;

    // 0x141434a32: add r8, qword ptr [rbp - 0xd0]
    r8 = t193;

    // 0x141434a39: add r8, rsi
    r8 = v7451;

    // 0x141434a46: add rax, r8
    rax = t194;

    // 0x141434a49: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5541;

    // 0x141434a51: add rax, rdx
    rax = v7469;

    // 0x141434a5b: sub r10, r13
    r10 = v7139;

    // 0x141434a68: add rax, r10
    rax = t195;

    // 0x141434a6f: add r9, qword ptr [rbp - 0x130]
    r9 = t196;

    // 0x141434a76: add r9, qword ptr [rbp - 0x10]
    r9 = v7524;

    // 0x141434a7a: add r9, qword ptr [rbp - 8]
    r9 = v7532;

    // 0x141434a7e: add r9, qword ptr [rbp - 0x30]
    r9 = v7540;

    // 0x141434a82: add r9, r12
    r9 = v7548;

    // 0x141434a85: add r9, r13
    r9 = v7556;

    // 0x141434a88: add r9, rax
    r9 = v7564;

    // 0x141434a95: add rax, r9
    rax = t197;

    // 0x141434a98: add rax, qword ptr [rbp - 0x28]
    rax = t198;

    // 0x141434a9c: mov r12, r15
    r12 = v6919;

    // 0x141434aa6: pop rbp
    rbp = v2057;

    // 0x140422935: mov rsp, r12
    rsp = v7598;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6025;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6672;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6685;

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
    r9 = v6900;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7207;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7244;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7281;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7396;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140422945: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee77 = t206;
    *(uint8_t*)0x7fff001fee76 = t207;
    *(uint8_t*)0x7fff001fee75 = t208;
    *(uint8_t*)0x7fff001fee74 = t209;
    *(uint8_t*)0x7fff001fee73 = t210;
    *(uint8_t*)0x7fff001fee72 = t211;
    *(uint8_t*)0x7fff001fee71 = t212;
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
    *(uint8_t*)0x7fff001fee97 = t213;
    *(uint8_t*)0x7fff001fee96 = t214;
    *(uint8_t*)0x7fff001fee95 = t215;
    *(uint8_t*)0x7fff001fee94 = t216;
    *(uint8_t*)0x7fff001fee93 = t217;
    *(uint8_t*)0x7fff001fee92 = t218;
    *(uint8_t*)0x7fff001fee91 = t219;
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
    *(uint8_t*)0x7fff001feecf = t220;
    *(uint8_t*)0x7fff001feece = t221;
    *(uint8_t*)0x7fff001feecd = t222;
    *(uint8_t*)0x7fff001feecc = t223;
    *(uint8_t*)0x7fff001feecb = t224;
    *(uint8_t*)0x7fff001feeca = t225;
    *(uint8_t*)0x7fff001feec9 = t226;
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
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001fef2f = t234;
    *(uint8_t*)0x7fff001fef2e = t235;
    *(uint8_t*)0x7fff001fef2d = t236;
    *(uint8_t*)0x7fff001fef2c = t237;
    *(uint8_t*)0x7fff001fef2b = t238;
    *(uint8_t*)0x7fff001fef2a = t239;
    *(uint8_t*)0x7fff001fef29 = t240;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t241;
    *(uint8_t*)0x7fff001fef3e = t242;
    *(uint8_t*)0x7fff001fef3d = t243;
    *(uint8_t*)0x7fff001fef3c = t244;
    *(uint8_t*)0x7fff001fef3b = t245;
    *(uint8_t*)0x7fff001fef3a = t246;
    *(uint8_t*)0x7fff001fef39 = t247;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t248;
    *(uint8_t*)0x7fff001fef46 = t249;
    *(uint8_t*)0x7fff001fef45 = t250;
    *(uint8_t*)0x7fff001fef44 = t251;
    *(uint8_t*)0x7fff001fef43 = t252;
    *(uint8_t*)0x7fff001fef42 = t253;
    *(uint8_t*)0x7fff001fef41 = t254;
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
    *(uint8_t*)0x7fff001fef67 = t255;
    *(uint8_t*)0x7fff001fef66 = t256;
    *(uint8_t*)0x7fff001fef65 = t257;
    *(uint8_t*)0x7fff001fef64 = t258;
    *(uint8_t*)0x7fff001fef63 = t259;
    *(uint8_t*)0x7fff001fef62 = t260;
    *(uint8_t*)0x7fff001fef61 = t261;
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
    *(uint8_t*)0x7fff001fef97 = t262;
    *(uint8_t*)0x7fff001fef96 = t263;
    *(uint8_t*)0x7fff001fef95 = t264;
    *(uint8_t*)0x7fff001fef94 = t265;
    *(uint8_t*)0x7fff001fef93 = t266;
    *(uint8_t*)0x7fff001fef92 = t267;
    *(uint8_t*)0x7fff001fef91 = t268;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t269;
    *(uint8_t*)0x7fff001fef9e = t270;
    *(uint8_t*)0x7fff001fef9d = t271;
    *(uint8_t*)0x7fff001fef9c = t272;
    *(uint8_t*)0x7fff001fef9b = t273;
    *(uint8_t*)0x7fff001fef9a = t274;
    *(uint8_t*)0x7fff001fef99 = t275;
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
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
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

    // 0x14038d29f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141390e01: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141390e12: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141433ba6: push rbp
    *(uint8_t*)0x7fff001fee37 = t255;
    *(uint8_t*)0x7fff001fee36 = t256;
    *(uint8_t*)0x7fff001fee35 = t257;
    *(uint8_t*)0x7fff001fee34 = t258;
    *(uint8_t*)0x7fff001fee33 = t259;
    *(uint8_t*)0x7fff001fee32 = t260;
    *(uint8_t*)0x7fff001fee31 = t261;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141433bfb: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x81ef351b40962f1e;

    // 0x141433c0e: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xffd0019ca1074860;

    // 0x141433c2a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xffd0019ca107485f;

    // 0x141433c31: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2894;

    // 0x141433c45: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2928;

    // 0x141433c76: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2996;

    // 0x141433c9e: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v2875;

    // 0x141433ca8: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3065;

    // 0x141433d0e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5e81f781fc0fe09b;

    // 0x141433d15: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3182;

    // 0x141433d26: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5e81f781fc0fe09c;

    // 0x141433d2d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3212;

    // 0x141433d51: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3271;

    // 0x141433d86: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3290;

    // 0x141433def: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141433df7: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141433e2f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x2e;
    *(uint8_t*)0x7fff001fed0e = 0xd8;
    *(uint8_t*)0x7fff001fed0d = 0x22;
    *(uint8_t*)0x7fff001fed0c = 0xd5;
    *(uint8_t*)0x7fff001fed0b = 0xd1;
    *(uint8_t*)0x7fff001fed0a = 0xcf;
    *(uint8_t*)0x7fff001fed09 = 0x33;
    *(uint64_t*)0x7fff001fed08 = v3539;

    // 0x141433e67: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x2e;
    *(uint8_t*)0x7fff001fed26 = 0xd8;
    *(uint8_t*)0x7fff001fed25 = 0x22;
    *(uint8_t*)0x7fff001fed24 = 0xd5;
    *(uint8_t*)0x7fff001fed23 = 0xd1;
    *(uint8_t*)0x7fff001fed22 = 0xcf;
    *(uint8_t*)0x7fff001fed21 = 0x33;
    *(uint64_t*)0x7fff001fed20 = v3645;

    // 0x141433f0d: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t283;
    *(uint8_t*)0x7fff001fed6e = t284;
    *(uint8_t*)0x7fff001fed6d = t285;
    *(uint8_t*)0x7fff001fed6c = t286;
    *(uint8_t*)0x7fff001fed6b = t287;
    *(uint8_t*)0x7fff001fed6a = t288;
    *(uint8_t*)0x7fff001fed69 = t289;
    *(uint64_t*)0x7fff001fed68 = v3670;

    // 0x141433f53: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t290;
    *(uint8_t*)0x7fff001fedf6 = t291;
    *(uint8_t*)0x7fff001fedf5 = t292;
    *(uint8_t*)0x7fff001fedf4 = t293;
    *(uint8_t*)0x7fff001fedf3 = t294;
    *(uint8_t*)0x7fff001fedf2 = t295;
    *(uint8_t*)0x7fff001fedf1 = t296;
    *(uint64_t*)0x7fff001fedf0 = v3915;

    // 0x141433fa8: cmp r11, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x141433fb9: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141433fe5: and r11d, esi
    *(bytes<0>*)<sym> = t298;

    // 0x141433feb: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t299;
    *(uint8_t*)0x7fff001fed16 = t300;
    *(uint8_t*)0x7fff001fed15 = t301;
    *(uint8_t*)0x7fff001fed14 = t302;
    *(uint8_t*)0x7fff001fed13 = t303;
    *(uint8_t*)0x7fff001fed12 = t304;
    *(uint8_t*)0x7fff001fed11 = t305;
    *(uint64_t*)0x7fff001fed10 = v4096;

    // 0x141434074: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t306;
    *(uint8_t*)0x7fff001fed86 = t307;
    *(uint8_t*)0x7fff001fed85 = t308;
    *(uint8_t*)0x7fff001fed84 = t309;
    *(uint8_t*)0x7fff001fed83 = t310;
    *(uint8_t*)0x7fff001fed82 = t311;
    *(uint8_t*)0x7fff001fed81 = t312;
    *(uint64_t*)0x7fff001fed80 = v4057;

    // 0x1414340c4: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4354;

    // 0x14143410e: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4444;

    // 0x14143411c: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t313;
    *(uint8_t*)0x7fff001fed1e = t314;
    *(uint8_t*)0x7fff001fed1d = t315;
    *(uint8_t*)0x7fff001fed1c = t316;
    *(uint8_t*)0x7fff001fed1b = t317;
    *(uint8_t*)0x7fff001fed1a = t318;
    *(uint8_t*)0x7fff001fed19 = t319;
    *(uint64_t*)0x7fff001fed18 = v4473;

    // 0x1414341f8: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v4537;

    // 0x141434237: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xc;
    *(uint8_t*)0x7fff001feda6 = 0x3c;
    *(uint8_t*)0x7fff001feda5 = 0x59;
    *(uint8_t*)0x7fff001feda4 = 0xae;
    *(uint8_t*)0x7fff001feda3 = 0xbf;
    *(uint8_t*)0x7fff001feda2 = 0xc9;
    *(uint8_t*)0x7fff001feda1 = 0xa7;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x14143424e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4835;

    // 0x141434267: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4863;

    // 0x14143429a: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x5d;
    *(uint8_t*)0x7fff001fed2e = 0x95;
    *(uint8_t*)0x7fff001fed2d = 0xa5;
    *(uint8_t*)0x7fff001fed2c = 0x5e;
    *(uint8_t*)0x7fff001fed2b = 0x49;
    *(uint8_t*)0x7fff001fed2a = 0x55;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4934;

    // 0x141434387: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5204;

    // 0x1414343d7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe2e19e061a5e6561;

    // 0x1414343e1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x85;
    *(uint8_t*)0x7fff001fed66 = 0xe4;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0x6e;
    *(uint8_t*)0x7fff001fed63 = 0x3;
    *(uint8_t*)0x7fff001fed62 = 0x3;
    *(uint8_t*)0x7fff001fed61 = 0x5b;
    *(uint64_t*)0x7fff001fed60 = v5316;

    // 0x1414343ec: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t320;
    *(uint8_t*)0x7fff001fedae = t321;
    *(uint8_t*)0x7fff001fedad = t322;
    *(uint8_t*)0x7fff001fedac = t323;
    *(uint8_t*)0x7fff001fedab = t324;
    *(uint8_t*)0x7fff001fedaa = t325;
    *(uint8_t*)0x7fff001feda9 = t326;
    *(uint64_t*)0x7fff001feda8 = v5329;

    // 0x1414343f7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t327;
    *(uint8_t*)0x7fff001fee2e = t328;
    *(uint8_t*)0x7fff001fee2d = t329;
    *(uint8_t*)0x7fff001fee2c = t330;
    *(uint8_t*)0x7fff001fee2b = t331;
    *(uint8_t*)0x7fff001fee2a = t332;
    *(uint8_t*)0x7fff001fee29 = t333;
    *(uint64_t*)0x7fff001fee28 = v5342;

    // 0x141434402: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t334;
    *(uint8_t*)0x7fff001fed7e = t335;
    *(uint8_t*)0x7fff001fed7d = t336;
    *(uint8_t*)0x7fff001fed7c = t337;
    *(uint8_t*)0x7fff001fed7b = t338;
    *(uint8_t*)0x7fff001fed7a = t339;
    *(uint8_t*)0x7fff001fed79 = t340;
    *(uint64_t*)0x7fff001fed78 = v5355;

    // 0x141434410: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t341;
    *(uint8_t*)0x7fff001fedbe = t342;
    *(uint8_t*)0x7fff001fedbd = t343;
    *(uint8_t*)0x7fff001fedbc = t344;
    *(uint8_t*)0x7fff001fedbb = t345;
    *(uint8_t*)0x7fff001fedba = t346;
    *(uint8_t*)0x7fff001fedb9 = t347;
    *(uint64_t*)0x7fff001fedb8 = v5368;

    // 0x14143441b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t348;
    *(uint8_t*)0x7fff001fed4e = t349;
    *(uint8_t*)0x7fff001fed4d = t350;
    *(uint8_t*)0x7fff001fed4c = t351;
    *(uint8_t*)0x7fff001fed4b = t352;
    *(uint8_t*)0x7fff001fed4a = t353;
    *(uint8_t*)0x7fff001fed49 = t354;
    *(uint64_t*)0x7fff001fed48 = v5381;

    // 0x141434429: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t355;
    *(uint8_t*)0x7fff001fed3e = t356;
    *(uint8_t*)0x7fff001fed3d = t357;
    *(uint8_t*)0x7fff001fed3c = t358;
    *(uint8_t*)0x7fff001fed3b = t359;
    *(uint8_t*)0x7fff001fed3a = t360;
    *(uint8_t*)0x7fff001fed39 = t361;
    *(uint64_t*)0x7fff001fed38 = v5394;

    // 0x141434437: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t362;
    *(uint8_t*)0x7fff001fed9e = t363;
    *(uint8_t*)0x7fff001fed9d = t364;
    *(uint8_t*)0x7fff001fed9c = t365;
    *(uint8_t*)0x7fff001fed9b = t366;
    *(uint8_t*)0x7fff001fed9a = t367;
    *(uint8_t*)0x7fff001fed99 = t368;
    *(uint64_t*)0x7fff001fed98 = v5407;

    // 0x141434445: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t369;
    *(uint8_t*)0x7fff001fed8e = t370;
    *(uint8_t*)0x7fff001fed8d = t371;
    *(uint8_t*)0x7fff001fed8c = t372;
    *(uint8_t*)0x7fff001fed8b = t373;
    *(uint8_t*)0x7fff001fed8a = t374;
    *(uint8_t*)0x7fff001fed89 = t375;
    *(uint64_t*)0x7fff001fed88 = v5420;

    // 0x141434453: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t376;
    *(uint8_t*)0x7fff001fed36 = t377;
    *(uint8_t*)0x7fff001fed35 = t378;
    *(uint8_t*)0x7fff001fed34 = t379;
    *(uint8_t*)0x7fff001fed33 = t380;
    *(uint8_t*)0x7fff001fed32 = t381;
    *(uint8_t*)0x7fff001fed31 = t382;
    *(uint64_t*)0x7fff001fed30 = v5433;

    // 0x14143446c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5450;

    // 0x141434485: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5467;

    // 0x14143449e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5484;

    // 0x1414344de: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x3b;
    *(uint8_t*)0x7fff001fed5e = 0xf3;
    *(uint8_t*)0x7fff001fed5d = 0x7b;
    *(uint8_t*)0x7fff001fed5c = 0x5;
    *(uint8_t*)0x7fff001fed5b = 0x69;
    *(uint8_t*)0x7fff001fed5a = 0xe5;
    *(uint8_t*)0x7fff001fed59 = 0x32;
    *(uint64_t*)0x7fff001fed58 = v5559;

    // 0x141434531: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t383;
    *(uint8_t*)0x7fff001fee0e = t384;
    *(uint8_t*)0x7fff001fee0d = t385;
    *(uint8_t*)0x7fff001fee0c = t386;
    *(uint8_t*)0x7fff001fee0b = t387;
    *(uint8_t*)0x7fff001fee0a = t388;
    *(uint8_t*)0x7fff001fee09 = t389;
    *(uint64_t*)0x7fff001fee08 = v5679;

    // 0x1414345b2: and ebx, 0x37354fd
    *(bytes<0>*)<sym> = t390;

    // 0x1414345b8: cmp rdi, r8
    *(bytes<0>*)<sym> = t391;

    // 0x1414345bb: adc r9d, 0
    *(bytes<0>*)<sym> = t392;

    // 0x1414345c2: cmp rdi, rdx
    *(bytes<0>*)<sym> = t393;

    // 0x1414345c5: sbb r9d, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x1414345dd: mov qword ptr [rdi + r8], rbx
    *(uint8_t*)0x7fff001ff00f = 0x2e;
    *(uint8_t*)0x7fff001ff00e = 0xd8;
    *(uint8_t*)0x7fff001ff00d = 0x22;
    *(uint8_t*)0x7fff001ff00c = 0xd5;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x33;
    *(uint64_t*)0x7fff001ff008 = v5877;

    // 0x1414345e1: add r9d, 0x3b9aa7e
    *(bytes<0>*)<sym> = t395;

    // 0x141434603: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5788;

    // 0x14143465b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6076;

    // 0x141434662: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5541;

    // 0x14143466c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6114;

    // 0x14143467a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t396;
    *(uint8_t*)0x7fff001fee2e = t397;
    *(uint8_t*)0x7fff001fee2d = t398;
    *(uint8_t*)0x7fff001fee2c = t399;
    *(uint8_t*)0x7fff001fee2b = t400;
    *(uint8_t*)0x7fff001fee2a = t401;
    *(uint8_t*)0x7fff001fee29 = t402;
    *(uint64_t*)0x7fff001fee28 = v6138;

    // 0x1414346ae: add r9d, edi
    *(bytes<0>*)<sym> = t403;

    // 0x1414346bd: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414346cb: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414346d4: cmp rsi, rcx
    *(bytes<0>*)<sym> = v6220;

    // 0x141434716: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v6346;

    // 0x14143472b: or eax, r10d
    *(bytes<0>*)<sym> = t411;

    // 0x14143472e: lea edi, [r11 + r10]
    *(bytes<0>*)<sym> = t411;

    // 0x141434743: and r14d, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x14143475d: lea r13d, [rsi + rcx]
    *(bytes<0>*)<sym> = t413;

    // 0x141434761: or esi, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x141434766: cmp eax, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x141434770: cmp edi, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x141434777: add r13d, r8d
    *(bytes<0>*)<sym> = t415;

    // 0x14143477d: and eax, r9d
    *(bytes<0>*)<sym> = t416;

    // 0x141434780: sub r13d, esi
    *(bytes<0>*)<sym> = t417;

    // 0x141434783: sub r13d, r15d
    *(bytes<0>*)<sym> = t418;

    // 0x141434786: and r9d, r13d
    *(bytes<0>*)<sym> = t419;

    // 0x14143479b: or r13d, r10d
    *(bytes<0>*)<sym> = t420;

    // 0x1414347a1: cmp r12d, eax
    *(bytes<0>*)<sym> = t421;

    // 0x1414347a8: add ecx, r8d
    *(bytes<0>*)<sym> = t422;

    // 0x1414347ae: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t423;

    // 0x1414347b8: and r12d, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x1414347bb: or r12d, r14d
    *(bytes<0>*)<sym> = t425;

    // 0x1414347c0: cmp r9d, eax
    *(bytes<0>*)<sym> = t426;

    // 0x1414347cb: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t427;
    *(uint8_t*)0x7fff001fee46 = t428;
    *(uint8_t*)0x7fff001fee45 = t429;
    *(uint8_t*)0x7fff001fee44 = t430;
    *(uint8_t*)0x7fff001fee43 = t431;
    *(uint8_t*)0x7fff001fee42 = t432;
    *(uint8_t*)0x7fff001fee41 = t433;
    *(uint64_t*)0x7fff001fee40 = v6648;

    // 0x1414347ce: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
    *(uint64_t*)0x7fff001fee48 = v6025;

    // 0x1414347d6: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t441;
    *(uint8_t*)0x7fff001fee76 = t442;
    *(uint8_t*)0x7fff001fee75 = t443;
    *(uint8_t*)0x7fff001fee74 = t444;
    *(uint8_t*)0x7fff001fee73 = t445;
    *(uint8_t*)0x7fff001fee72 = t446;
    *(uint8_t*)0x7fff001fee71 = t447;
    *(uint64_t*)0x7fff001fee70 = v6672;

    // 0x1414347de: mov qword ptr [rax + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t448;
    *(uint8_t*)0x7fff001fee8e = t449;
    *(uint8_t*)0x7fff001fee8d = t450;
    *(uint8_t*)0x7fff001fee8c = t451;
    *(uint8_t*)0x7fff001fee8b = t452;
    *(uint8_t*)0x7fff001fee8a = t453;
    *(uint8_t*)0x7fff001fee89 = t454;
    *(uint64_t*)0x7fff001fee88 = v6685;

    // 0x1414347e8: add esi, r15d
    *(bytes<0>*)<sym> = t455;

    // 0x1414347eb: neg esi
    *(bytes<0>*)<sym> = t456;

    // 0x1414347ef: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t457;

    // 0x1414347f8: and eax, r15d
    *(bytes<0>*)<sym> = t458;

    // 0x1414347fb: or eax, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x1414347fd: add eax, r13d
    *(bytes<0>*)<sym> = t460;

    // 0x141434800: add r11d, r10d
    *(bytes<0>*)<sym> = t420;

    // 0x141434803: add r11d, r12d
    *(bytes<0>*)<sym> = t461;

    // 0x141434806: sub r11d, eax
    *(bytes<0>*)<sym> = t462;

    // 0x141434865: mov qword ptr [r8 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t463;
    *(uint8_t*)0x7fff001fef2e = t464;
    *(uint8_t*)0x7fff001fef2d = t465;
    *(uint8_t*)0x7fff001fef2c = t466;
    *(uint8_t*)0x7fff001fef2b = t467;
    *(uint8_t*)0x7fff001fef2a = t468;
    *(uint8_t*)0x7fff001fef29 = t469;
    *(uint64_t*)0x7fff001fef28 = v6900;

    // 0x1414348d5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6997;

    // 0x1414348ed: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7030;

    // 0x141434909: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7065;

    // 0x141434915: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7082;

    // 0x14143497f: mov qword ptr [r15 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x2e;
    *(uint8_t*)0x7fff001fef36 = 0xd8;
    *(uint8_t*)0x7fff001fef35 = 0x22;
    *(uint8_t*)0x7fff001fef34 = 0xd5;
    *(uint8_t*)0x7fff001fef33 = 0xd1;
    *(uint8_t*)0x7fff001fef32 = 0xcf;
    *(uint8_t*)0x7fff001fef31 = 0x33;
    *(uint64_t*)0x7fff001fef30 = v7207;

    // 0x1414349a2: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t470;
    *(uint8_t*)0x7fff001fef46 = t471;
    *(uint8_t*)0x7fff001fef45 = t472;
    *(uint8_t*)0x7fff001fef44 = t473;
    *(uint8_t*)0x7fff001fef43 = t474;
    *(uint8_t*)0x7fff001fef42 = t475;
    *(uint8_t*)0x7fff001fef41 = t476;
    *(uint64_t*)0x7fff001fef40 = v7244;

    // 0x1414349bf: mov qword ptr [r15 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t477;
    *(uint8_t*)0x7fff001fef66 = t478;
    *(uint8_t*)0x7fff001fef65 = t479;
    *(uint8_t*)0x7fff001fef64 = t480;
    *(uint8_t*)0x7fff001fef63 = t481;
    *(uint8_t*)0x7fff001fef62 = t482;
    *(uint8_t*)0x7fff001fef61 = t483;
    *(uint64_t*)0x7fff001fef60 = v7281;

    // 0x141434a0d: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
    *(uint64_t*)0x7fff001fefb0 = v7396;

    // 0x141434a54: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t491;
    *(uint8_t*)0x7fff001fefde = t492;
    *(uint8_t*)0x7fff001fefdd = t493;
    *(uint8_t*)0x7fff001fefdc = t494;
    *(uint8_t*)0x7fff001fefdb = t495;
    *(uint8_t*)0x7fff001fefda = t496;
    *(uint8_t*)0x7fff001fefd9 = t497;
    *(uint64_t*)0x7fff001fefd8 = v7483;

    // 0x140422938: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x14042293d;

    // 0x140422945: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x140422949;
```

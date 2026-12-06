# Devirtualized pseudocode — chain bdll_1803c1978

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c1978` |
| seed | `0x28c83bb855af85b5` |
| insns_emulated | `4000` |
| expected_insns | `1363` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d302f593a2b3897` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1297 |
| raw mem_writes | 6545 |
| stmts after lifting | 2860 |
| constant-only writes before fold | 1596 |
| constant-only writes after fold  | 1596 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 878 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8d302f593a2b3899
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = zext<?>(v2805)
    t3 = zext<?>(v2808)
    t4 = zext<?>(v2816)
    t5 = (v2801 >> 0x1f)
    t6 = zext<?>(v2831)
    t7 = zext<?>(v2834)
    t8 = zext<?>(v2850)
    t9 = zext<?>(v2861)
   t10 = (v2851 << 0x1f)
   t11 = (v2817 | v2869)
   t12 = (v2803 >> 0x3e)
   t13 = concat(extract<63:8>(v2883), (extract<7:0>(v2883) + zext<?>(v2892)))
   t14 = zext<?>(v2907)
   t15 = (v2908 << 0x3e)
   t16 = (v2876 & v2917)
   t17 = (v2919 | v2910)
   t18 = (v3004 - v2926)
   t19 = zext<?>(v3490)
   t20 = (v3495 ^ v3493)
   t21 = (v3499 * v3493)
   t22 = (v3510 >> 0x3c)
   t23 = (v3519 >> 0x20)
   t24 = (v3521 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t25 = (v3537 ^ v3535)
   t26 = (v3539 * v3535)
   t27 = (v3550 >> 0x3c)
   t28 = (v3559 >> 0x20)
   t29 = (v3561 >> (zext<64>(extract<7:0>(v3552)) & 0x3f))
   t30 = (v3528 ^ v3506)
   t31 = (v3575 * v3493)
   t32 = (v3568 ^ v3546)
   t33 = (v3586 * v3535)
   t34 = (v3599 ^ v3597)
   t35 = (v3612 * v3597)
   t36 = (v3623 >> 0x3c)
   t37 = (v3632 >> 0x20)
   t38 = (v3634 >> (zext<64>(extract<7:0>(v3625)) & 0x3f))
   t39 = (v3497 ^ v3648)
   t40 = (v3650 * v3648)
   t41 = (v3661 >> 0x3c)
   t42 = (v3670 >> 0x20)
   t43 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t44 = (v3641 ^ v3619)
   t45 = (v3686 * v3597)
   t46 = (v3679 ^ v3657)
   t47 = (v3697 * v3648)
   t48 = (v3582 ^ v3593)
   t49 = (v3693 ^ v3593)
   t50 = (v3704 ^ v3593)
   t51 = concat(0x0, ((v3762 == 0) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v3762 == 1) ? 0x1 : 0x0))
   t53 = (v3779 ^ v3726)
   t54 = concat(0x0, ((v3793 == 0) ? 0x1 : 0x0))
   t55 = (v3808 ^ v3719)
   t56 = concat(0x0, ((v3822 == 0) ? 0x1 : 0x0))
   t57 = (v3817 | v3788)
   t58 = concat(extract<63:8>(v3719), ((v3842 == 1) ? 0x1 : 0x0))
   t59 = concat(extract<63:8>(v3593), 0x0)
   t60 = zext<?>(v4801)
   t61 = zext<?>(v4806)
   t62 = zext<?>(v4816)
   t63 = zext<?>(v4819)
   t64 = (v4827 >> 0x1f)
   t65 = zext<?>(v4838)
   t66 = zext<?>(v4841)
   t67 = concat(0x0, ((v4860 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4868)
   t69 = (v4871 << 0x1f)
   t70 = (v4873 | v4820)
   t71 = (v4887 >> 0x3e)
   t72 = concat(0x7b3fd, ((v4912 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, (((v4860 == 1) ? 0x1 : 0x0) & ((v4912 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, ((((v4860 == 1) ? 0x1 : 0x0) & ((v4912 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4900)))
   t75 = zext<?>(v4932)
   t76 = (v4933 << 0x3e)
   t77 = (v4880 & v4942)
   t78 = (v4944 | v4935)
   t79 = (v4960 - v4951)
   t80 = zext<?>(v4976)
   t81 = zext<?>(v4979)
   t82 = zext<?>(v4995)
   t83 = (v4996 << 0x1f)
   t84 = (v5006 | v4980)
   t85 = zext<?>(v5020)
   t86 = concat(extract<63:8>(v4900), (extract<7:0>(v4900) + zext<?>(v5030)))
   t87 = zext<?>(v5194)
   t88 = (v5195 << 0x3e)
   t89 = (v5013 & v4942)
   t90 = (v5204 | v5197)
   t91 = (v5311 - v5218)
   t92 = (v6706 ^ v6704)
   t93 = (v6708 * v6704)
   t94 = (v6719 >> 0x3c)
   t95 = (v6728 >> 0x20)
   t96 = (v6730 >> (zext<64>(extract<7:0>(v6721)) & 0x3f))
   t97 = (v6737 ^ v6715)
   t98 = (v6744 * v6704)
   t99 = (v6751 ^ v3593)
  t100 = (v6792 + v6784)
  t101 = concat(0x0, (((v3762 == 0) ? 0x1 : 0x0) | v3805))
  t102 = concat(0x0, (((v3822 == 0) ? 0x1 : 0x0) | 0x1))
  t103 = concat(0x0, ((((v3822 == 0) ? 0x1 : 0x0) | 0x1) | (((v3762 == 0) ? 0x1 : 0x0) | v3805)))
  t104 = zext<?>(v7209)
  t105 = zext<?>(v7212)
  t106 = (v7220 * v7132)
  t107 = (v7244 * v7246)
  t108 = (v7263 * v7259)
  t109 = (v7281 * v7279)
  t110 = (v7283 + v7248)
  t111 = (v7295 * v7246)
  t112 = (v7303 + v7297)
  t113 = (v7275 * v7242)
  t114 = (v7322 + v7310)
  t115 = (v7332 * v7279)
  t116 = (v7324 + v7318)
  t117 = (v7334 + v7318)
  t118 = (v7431 + v7265)
  t119 = (v7446 * v7261)
  t120 = (v7452 * v7261)
  t121 = (v7448 + v7271)
  t122 = (v7438 - v7271)
  t123 = (v7459 - v7271)
  t124 = (v7530 * v5099)
  t125 = (v7532 - v7536)
  t126 = (v7556 ^ v7552)
  t127 = (v7558 * v7552)
  t128 = (v7569 >> 0x3c)
  t129 = (v7578 >> 0x20)
  t130 = (v7580 >> (zext<64>(extract<7:0>(v7571)) & 0x3f))
  t131 = (v7554 ^ v7613)
  t132 = (v7615 * v7613)
  t133 = (v7626 >> 0x3c)
  t134 = (v7635 >> 0x20)
  t135 = (v7637 >> (zext<64>(extract<7:0>(v7628)) & 0x3f))
  t136 = (v7587 ^ v7565)
  t137 = (v7651 * v7552)
  t138 = (v7644 ^ v7622)
  t139 = (v7662 * v7613)
  t140 = (v7669 ^ v7658)
  t141 = (v7680 ^ v7673)
  t142 = (v7689 + v7682)
  t143 = zext<?>(v7699)
  t144 = zext<?>(v7702)
  t145 = zext<?>(v7710)
  t146 = zext<?>(v7719)
  t147 = zext<?>(v7726)
  t148 = (v7691 >> 0x14)
  t149 = zext<?>(v7751)
  t150 = zext<?>(v7789)
  t151 = zext<?>(v7797)
  t152 = (v7814 >> 0x15)
  t153 = zext<?>(v7825)
  t154 = concat(0x0, (((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, (((~(v7863) & ~(v7867)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7878)
  t157 = zext<?>(v7889)
  t158 = zext<?>(v7898)
  t159 = (v7899 << 0x15)
  t160 = (v7798 | v7909)
  t161 = (v7943 >> 0x29)
  t162 = zext<?>(v7952)
  t163 = zext<?>(v7971)
  t164 = zext<?>(v7979)
  t165 = (v7994 >> 0x2a)
  t166 = zext<?>(v8014)
  t167 = concat(0x0, (((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v8054)
  t169 = concat(0x0, ((v8075 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v8079)
  t171 = zext<?>(v8082)
  t172 = zext<?>(v8090)
  t173 = concat(0x0, (((~(v8107) & ~(v8111)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v8115)
  t175 = zext<?>(v8118)
  t176 = zext<?>(v8127)
  t177 = concat(0x0, ((v8148 == 1) ? 0x1 : 0x0))
  t178 = (v8152 & v7916)
  t179 = zext<?>(v8161)
  t180 = zext<?>(v8164)
  t181 = zext<?>(v8172)
  t182 = zext<?>(v8180)
  t183 = zext<?>(v8191)
  t184 = zext<?>(v8200)
  t185 = (v8201 << 0x2a)
  t186 = (v8154 | v8211)
  t187 = (v8238 >> 0x3f)
  t188 = zext<?>(v8247)
  t189 = (v8236 >> 0x3e)
  t190 = zext<?>(v8287)
  t191 = zext<?>(v8295)
  t192 = concat(0x1fff, (((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, (((v8075 == 1) ? 0x1 : 0x0) & v8051))
  t194 = concat(0x0, ((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) | (((v8075 == 1) ? 0x1 : 0x0) & v8051)))
  t195 = zext<?>(v8327)
  t196 = concat(0x6000000004, ((v8341 == 1) ? 0x1 : 0x0))
  t197 = concat(0x6000000004, (((v8341 == 1) ? 0x1 : 0x0) & ((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) | (((v8075 == 1) ? 0x1 : 0x0) & v8051))))
  t198 = concat(0x6000000004, ((((v8341 == 1) ? 0x1 : 0x0) & ((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) | (((v8075 == 1) ? 0x1 : 0x0) & v8051))) | (((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0)))
  t199 = concat(0x6000000004, (((((v8341 == 1) ? 0x1 : 0x0) & ((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) | (((v8075 == 1) ? 0x1 : 0x0) & v8051))) | (((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8240)))
  t200 = concat(extract<63:8>(v8278), (((~(v8368) & ~(v8372)) == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, (((v8148 == 1) ? 0x1 : 0x0) & v7875))
  t202 = concat(0x0, ((((~(v8107) & ~(v8111)) == 1) ? 0x1 : 0x0) | (((v8148 == 1) ? 0x1 : 0x0) & v7875)))
  t203 = zext<?>(v8390)
  t204 = zext<?>(v8399)
  t205 = concat(0x1fff, ((v8413 == 1) ? 0x1 : 0x0))
  t206 = concat(0x1fff, (((v8413 == 1) ? 0x1 : 0x0) & ((((~(v8107) & ~(v8111)) == 1) ? 0x1 : 0x0) | (((v8148 == 1) ? 0x1 : 0x0) & v7875))))
  t207 = concat(0x1fff, ((((v8413 == 1) ? 0x1 : 0x0) & ((((~(v8107) & ~(v8111)) == 1) ? 0x1 : 0x0) | (((v8148 == 1) ? 0x1 : 0x0) & v7875))) | (((~(v8368) & ~(v8372)) == 1) ? 0x1 : 0x0)))
  t208 = concat(0x1fff, (((((v8413 == 1) ? 0x1 : 0x0) & ((((~(v8107) & ~(v8111)) == 1) ? 0x1 : 0x0) | (((v8148 == 1) ? 0x1 : 0x0) & v7875))) | (((~(v8368) & ~(v8372)) == 1) ? 0x1 : 0x0)) ^ (((((v8341 == 1) ? 0x1 : 0x0) & ((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) | (((v8075 == 1) ? 0x1 : 0x0) & v8051))) | (((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8240))))
  t209 = zext<?>(v8439)
  t210 = (v8440 << 0x3f)
  t211 = ((extract<0:0>((v8218 >> 0x3f)) == 0) ? v8218 : (v8218 & (v8218 - 0x8000000000000000)))
  t212 = (v8450 | v8442)
  t213 = (v8459 - v8461)
  t214 = -(v8461)
  t215 = (v8489 - v8461)
  t216 = (v8581 - v8574)
  t217 = (v8591 + v8583)
  t218 = (v8663 * v8665)
  t219 = (v8665 - v8654)
  t220 = (v8671 + v8679)
  t221 = (v8700 - v8654)
  t222 = (v8708 + v8679)
  t223 = (v8786 | v3764)
  t224 = (v8788 | v3824)
  t225 = (v8795 | v4640)
  t226 = (v8809 - v8452)
  t227 = (v8811 * v8802)
  t228 = -(v8452)
  t229 = (v8825 - v8819)
  t230 = (v8845 + v8452)
  t231 = (v8943 - v8927)
  t232 = (v9991 * v9989)
  t233 = (v9997 >> 0x20)
  t234 = (v10006 >> 0x3c)
  t235 = (v9999 >> (zext<64>(extract<7:0>(v10008)) & 0x3f))
  t236 = (v10015 ^ v9993)
  t237 = (v10024 * v9989)
  t238 = (v10031 ^ v9987)
  t239 = (v10042 * v10035)
  t240 = -(v10044)
  t241 = (v10060 * v10035)
  t242 = -(v10062)
  t243 = (v10078 * v10035)
  t244 = -(v10080)
  t245 = (v10096 * v10035)
  t246 = (v10102 ^ v9987)
  t247 = (v10104 ^ v10098)
  t248 = (v10118 * v10035)
  t249 = (v10124 - v10120)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2048)
  t272 = extract<55:48>(v2048)
  t273 = extract<47:40>(v2048)
  t274 = extract<39:32>(v2048)
  t275 = extract<31:24>(v2048)
  t276 = extract<23:16>(v2048)
  t277 = extract<15:8>(v2048)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2247)
  t307 = extract<55:48>(v2247)
  t308 = extract<47:40>(v2247)
  t309 = extract<39:32>(v2247)
  t310 = extract<31:24>(v2247)
  t311 = extract<23:16>(v2247)
  t312 = extract<15:8>(v2247)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2057)
  t328 = extract<55:48>(v2057)
  t329 = extract<47:40>(v2057)
  t330 = extract<39:32>(v2057)
  t331 = extract<31:24>(v2057)
  t332 = extract<23:16>(v2057)
  t333 = extract<15:8>(v2057)
  t334 = extract<31:0>((0x50 + v2792))
  t335 = extract<31:0>(v2792)
  t336 = (v2805 & 0x7fffffff)
  t337 = (v2798 & 0x7fffffff)
  t338 = extract<31:0>(v2824)
  t339 = (v2831 & 0x7fffffff)
  t340 = (v2816 - v2808)
  t341 = (extract<31:0>(v2824) + zext<?>(v2844))
  t342 = (v2850 & 0x7fffffff)
  t343 = (v2861 - v2834)
  t344 = (extract<7:0>(v2883) + zext<?>(v2892))
  t345 = zext<?>(v2906)
  t346 = extract<63:56>(v2926)
  t347 = extract<55:48>(v2926)
  t348 = extract<47:40>(v2926)
  t349 = extract<39:32>(v2926)
  t350 = extract<31:24>(v2926)
  t351 = extract<23:16>(v2926)
  t352 = extract<15:8>(v2926)
  t353 = extract<7:0>(v2792)
  t354 = zext<?>(v3489)
  t355 = extract<63:56>(v3497)
  t356 = extract<55:48>(v3497)
  t357 = extract<47:40>(v3497)
  t358 = extract<39:32>(v3497)
  t359 = extract<31:24>(v3490)
  t360 = extract<23:16>(v3490)
  t361 = extract<15:8>(v3490)
  t362 = extract<63:56>(v3593)
  t363 = extract<55:48>(v3593)
  t364 = extract<47:40>(v3593)
  t365 = extract<39:32>(v3593)
  t366 = extract<31:24>(v3593)
  t367 = extract<23:16>(v3593)
  t368 = extract<15:8>(v3593)
  t369 = (v3733 - v3740)
  t370 = extract<63:56>(v4769)
  t371 = extract<55:48>(v4769)
  t372 = extract<47:40>(v4769)
  t373 = extract<39:32>(v4769)
  t374 = extract<31:24>(v4769)
  t375 = extract<23:16>(v4769)
  t376 = extract<15:8>(v4769)
  t377 = extract<63:56>(v4784)
  t378 = extract<55:48>(v4784)
  t379 = extract<47:40>(v4784)
  t380 = extract<39:32>(v4784)
  t381 = extract<31:24>(v4784)
  t382 = extract<23:16>(v4784)
  t383 = extract<15:8>(v4784)
  t384 = extract<31:0>(v4799)
  t385 = (v4801 & 0x7fffffff)
  t386 = extract<31:0>((v4799 + v4814))
  t387 = (v4816 & 0x7fffffff)
  t388 = extract<31:0>(v4831)
  t389 = (v4838 & 0x7fffffff)
  t390 = (v4819 - 0xd8)
  t391 = extract<31:0>((v4866 + v4831))
  t392 = extract<63:56>(v4829)
  t393 = extract<55:48>(v4829)
  t394 = extract<47:40>(v4829)
  t395 = extract<39:32>(v4829)
  t396 = extract<31:24>(v4829)
  t397 = extract<23:16>(v4829)
  t398 = extract<15:8>(v4829)
  t399 = (v4868 & 0x7fffffff)
  t400 = ((((v4860 == 1) ? 0x1 : 0x0) & ((v4912 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4900))
  t401 = zext<?>(v4931)
  t402 = extract<31:0>((0xf0 + v4829))
  t403 = (v4976 & 0x7fffffff)
  t404 = (v4979 - v4806)
  t405 = (extract<31:0>(v4831) + zext<?>(v4989))
  t406 = (v4995 & 0x7fffffff)
  t407 = (v5020 - v4841)
  t408 = extract<63:56>(v5060)
  t409 = extract<55:48>(v5060)
  t410 = extract<47:40>(v5060)
  t411 = extract<39:32>(v5060)
  t412 = extract<31:24>(v5060)
  t413 = extract<23:16>(v5060)
  t414 = extract<15:8>(v5060)
  t415 = extract<63:56>(v5086)
  t416 = extract<55:48>(v5086)
  t417 = extract<47:40>(v5086)
  t418 = extract<39:32>(v5086)
  t419 = extract<31:24>(v5086)
  t420 = extract<23:16>(v5086)
  t421 = extract<15:8>(v5086)
  t422 = extract<63:56>(v5099)
  t423 = extract<55:48>(v5099)
  t424 = extract<47:40>(v5099)
  t425 = extract<39:32>(v5099)
  t426 = extract<31:24>(v5099)
  t427 = extract<23:16>(v5099)
  t428 = extract<15:8>(v5099)
  t429 = extract<63:56>(v5112)
  t430 = extract<55:48>(v5112)
  t431 = extract<47:40>(v5112)
  t432 = extract<39:32>(v5112)
  t433 = extract<31:24>(v5112)
  t434 = extract<23:16>(v5112)
  t435 = extract<15:8>(v5112)
  t436 = extract<63:56>(v5125)
  t437 = extract<55:48>(v5125)
  t438 = extract<47:40>(v5125)
  t439 = extract<39:32>(v5125)
  t440 = extract<31:24>(v5125)
  t441 = extract<23:16>(v5125)
  t442 = extract<15:8>(v5125)
  t443 = extract<63:56>(v5151)
  t444 = extract<55:48>(v5151)
  t445 = extract<47:40>(v5151)
  t446 = extract<39:32>(v5151)
  t447 = extract<31:24>(v5151)
  t448 = extract<23:16>(v5151)
  t449 = extract<15:8>(v5151)
  t450 = extract<63:56>(v5164)
  t451 = extract<55:48>(v5164)
  t452 = extract<47:40>(v5164)
  t453 = extract<39:32>(v5164)
  t454 = extract<31:24>(v5164)
  t455 = extract<23:16>(v5164)
  t456 = extract<15:8>(v5164)
  t457 = (extract<7:0>(v4900) + zext<?>(v5030))
  t458 = zext<?>(v5193)
  t459 = extract<63:56>(v5211)
  t460 = extract<55:48>(v5211)
  t461 = extract<47:40>(v5211)
  t462 = extract<39:32>(v5211)
  t463 = extract<31:24>(v5211)
  t464 = extract<23:16>(v5211)
  t465 = extract<15:8>(v5211)
  t466 = ((((v3822 == 0) ? 0x1 : 0x0) | 0x1) | (((v3762 == 0) ? 0x1 : 0x0) | v3805))
  t467 = zext<?>(v7208)
  t468 = (v7209 & 0x1)
  t469 = extract<63:56>(v7391)
  t470 = extract<55:48>(v7391)
  t471 = extract<47:40>(v7391)
  t472 = extract<39:32>(v7391)
  t473 = extract<31:24>(v7391)
  t474 = extract<23:16>(v7391)
  t475 = extract<15:8>(v7391)
  t476 = extract<63:56>(v7511)
  t477 = extract<55:48>(v7511)
  t478 = extract<47:40>(v7511)
  t479 = extract<39:32>(v7511)
  t480 = extract<31:24>(v7511)
  t481 = extract<23:16>(v7511)
  t482 = extract<15:8>(v7511)
  t483 = extract<63:56>(v7594)
  t484 = extract<55:48>(v7594)
  t485 = extract<47:40>(v7594)
  t486 = extract<39:32>(v7594)
  t487 = extract<31:24>(v7594)
  t488 = extract<23:16>(v7594)
  t489 = extract<15:8>(v7594)
  t490 = extract<31:0>(v7691)
  t491 = (v7699 & 0x400)
  t492 = (v7702 + v7702)
  t493 = extract<31:0>((v7691 + v7429))
  t494 = (v7719 - v7710)
  t495 = (0x6000000 & extract<31:0>(v7744))
  t496 = extract<63:56>(v7759)
  t497 = extract<55:48>(v7759)
  t498 = extract<47:40>(v7759)
  t499 = extract<39:32>(v7759)
  t500 = extract<31:24>(v7759)
  t501 = extract<23:16>(v7759)
  t502 = extract<15:8>(v7759)
  t503 = (v7719 & 0x1fffff)
  t504 = (v7726 & 0x1fffff)
  t505 = extract<31:0>((v7818 + v7807))
  t506 = (0x400 - v7789)
  t507 = (v7797 - v7789)
  t508 = extract<31:0>(v7869)
  t509 = (v7825 + extract<31:0>(v7852))
  t510 = (v7878 - v7751)
  t511 = (v7889 - extract<31:0>(v7869))
  t512 = extract<63:56>(v7816)
  t513 = extract<55:48>(v7816)
  t514 = extract<47:40>(v7816)
  t515 = extract<39:32>(v7816)
  t516 = extract<31:24>(v7816)
  t517 = extract<23:16>(v7816)
  t518 = extract<15:8>(v7816)
  t519 = (0x30 & extract<31:0>(v7945))
  t520 = extract<63:56>(v7953)
  t521 = extract<55:48>(v7953)
  t522 = extract<47:40>(v7953)
  t523 = extract<39:32>(v7953)
  t524 = extract<31:24>(v7952)
  t525 = extract<23:16>(v7952)
  t526 = extract<15:8>(v7952)
  t527 = (v7878 & 0x1fffff)
  t528 = (v7898 & 0x1fffff)
  t529 = extract<63:56>(v7996)
  t530 = extract<55:48>(v7996)
  t531 = extract<47:40>(v7996)
  t532 = extract<39:32>(v7996)
  t533 = extract<31:24>(v7996)
  t534 = extract<23:16>(v7996)
  t535 = extract<15:8>(v7996)
  t536 = (extract<31:0>(v7996) + 0x18)
  t537 = -(v7971)
  t538 = extract<31:0>(v7852)
  t539 = (extract<31:0>(v7818) + extract<31:0>(v7852))
  t540 = (v8054 & 0x1fffff)
  t541 = extract<31:0>(v8077)
  t542 = (v8079 & extract<31:0>(v7852))
  t543 = (v8082 | extract<31:0>(v8045))
  t544 = (v7979 - v7971)
  t545 = (v7751 + v8115)
  t546 = -(v8118)
  t547 = (v8127 & 0x1fffff)
  t548 = extract<31:0>(v8150)
  t549 = (v8161 & v8115)
  t550 = (v8164 | extract<31:0>(v8113))
  t551 = (v8014 + v8090)
  t552 = (v8180 - v7952)
  t553 = (v8191 - v8172)
  t554 = extract<31:0>(v8240)
  t555 = (v8180 & 0x1fffff)
  t556 = (v8200 & 0x1fffff)
  t557 = (0x18 - v8287)
  t558 = (v8090 + extract<31:0>(v7996))
  t559 = (v8327 & 0x1fffff)
  t560 = (v8295 - v8287)
  t561 = (v8172 + v7952)
  t562 = -(v8390)
  t563 = (v8399 & 0x1fffff)
  t564 = (((((v8413 == 1) ? 0x1 : 0x0) & ((((~(v8107) & ~(v8111)) == 1) ? 0x1 : 0x0) | (((v8148 == 1) ? 0x1 : 0x0) & v7875))) | (((~(v8368) & ~(v8372)) == 1) ? 0x1 : 0x0)) ^ (((((v8341 == 1) ? 0x1 : 0x0) & ((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) | (((v8075 == 1) ? 0x1 : 0x0) & v8051))) | (((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8240)))
  t565 = zext<?>(v8438)
  t566 = extract<63:56>(v8551)
  t567 = extract<55:48>(v8551)
  t568 = extract<47:40>(v8551)
  t569 = extract<39:32>(v8551)
  t570 = extract<31:24>(v8551)
  t571 = extract<23:16>(v8551)
  t572 = extract<15:8>(v8551)
  t573 = extract<63:56>(v8853)
  t574 = extract<55:48>(v8853)
  t575 = extract<47:40>(v8853)
  t576 = extract<39:32>(v8853)
  t577 = extract<31:24>(v8853)
  t578 = extract<23:16>(v8853)
  t579 = extract<15:8>(v8853)
  t580 = extract<63:56>(v9342)
  t581 = extract<55:48>(v9342)
  t582 = extract<47:40>(v9342)
  t583 = extract<39:32>(v9342)
  t584 = extract<31:24>(v9342)
  t585 = extract<23:16>(v9342)
  t586 = extract<15:8>(v9342)
  t587 = extract<63:56>(v9355)
  t588 = extract<55:48>(v9355)
  t589 = extract<47:40>(v9355)
  t590 = extract<39:32>(v9355)
  t591 = extract<31:24>(v9355)
  t592 = extract<23:16>(v9355)
  t593 = extract<15:8>(v9355)
  t594 = extract<63:56>(v9368)
  t595 = extract<55:48>(v9368)
  t596 = extract<47:40>(v9368)
  t597 = extract<39:32>(v9368)
  t598 = extract<31:24>(v9368)
  t599 = extract<23:16>(v9368)
  t600 = extract<15:8>(v9368)
  t601 = extract<63:56>(v9381)
  t602 = extract<55:48>(v9381)
  t603 = extract<47:40>(v9381)
  t604 = extract<39:32>(v9381)
  t605 = extract<31:24>(v9381)
  t606 = extract<23:16>(v9381)
  t607 = extract<15:8>(v9381)
  t608 = extract<63:56>(v9416)
  t609 = extract<55:48>(v9416)
  t610 = extract<47:40>(v9416)
  t611 = extract<39:32>(v9416)
  t612 = extract<31:24>(v9416)
  t613 = extract<23:16>(v9416)
  t614 = extract<15:8>(v9416)
  t615 = extract<63:56>(v9429)
  t616 = extract<55:48>(v9429)
  t617 = extract<47:40>(v9429)
  t618 = extract<39:32>(v9429)
  t619 = extract<31:24>(v9429)
  t620 = extract<23:16>(v9429)
  t621 = extract<15:8>(v9429)
  t622 = extract<63:56>(v9442)
  t623 = extract<55:48>(v9442)
  t624 = extract<47:40>(v9442)
  t625 = extract<39:32>(v9442)
  t626 = extract<31:24>(v9442)
  t627 = extract<23:16>(v9442)
  t628 = extract<15:8>(v9442)
  t629 = extract<63:56>(v9883)
  t630 = extract<55:48>(v9883)
  t631 = extract<47:40>(v9883)
  t632 = extract<39:32>(v9883)
  t633 = extract<31:24>(v9883)
  t634 = extract<23:16>(v9883)
  t635 = extract<15:8>(v9883)
  t636 = extract<63:56>(v9841)
  t637 = extract<55:48>(v9841)
  t638 = extract<47:40>(v9841)
  t639 = extract<39:32>(v9841)
  t640 = extract<31:24>(v9841)
  t641 = extract<23:16>(v9841)
  t642 = extract<15:8>(v9841)
  t643 = extract<63:56>(v9875)
  t644 = extract<55:48>(v9875)
  t645 = extract<47:40>(v9875)
  t646 = extract<39:32>(v9875)
  t647 = extract<31:24>(v9875)
  t648 = extract<23:16>(v9875)
  t649 = extract<15:8>(v9875)
  t650 = extract<7:0>(v10120)
  t651 = (0x2 * extract<7:0>(v10120))
  t652 = (0x3 * extract<7:0>(v10120))
  t653 = (0x4 * extract<7:0>(v10120))
  t654 = (0x5 * extract<7:0>(v10120))
  t655 = (0x6 * extract<7:0>(v10120))
  t656 = (0x7 * extract<7:0>(v10120))
  t657 = (0x8 * extract<7:0>(v10120))
  t658 = (0x9 * extract<7:0>(v10120))
  t659 = (0xa * extract<7:0>(v10120))
  t660 = (0xb * extract<7:0>(v10120))
  t661 = (0xc * extract<7:0>(v10120))
  t662 = (0xd * extract<7:0>(v10120))
  t663 = (0xe * extract<7:0>(v10120))
  t664 = (0xf * extract<7:0>(v10120))
  t665 = (0x10 * extract<7:0>(v10120))
  t666 = (0x11 * extract<7:0>(v10120))
  t667 = (0x12 * extract<7:0>(v10120))
  t668 = (0x13 * extract<7:0>(v10120))
  t669 = (0x14 * extract<7:0>(v10120))
  t670 = (0x15 * extract<7:0>(v10120))
  t671 = (0x16 * extract<7:0>(v10120))
  t672 = (0x17 * extract<7:0>(v10120))
  t673 = (0x18 * extract<7:0>(v10120))
  t674 = (0x19 * extract<7:0>(v10120))
  t675 = (0x1a * extract<7:0>(v10120))
  t676 = (0x1b * extract<7:0>(v10120))
  t677 = (0x1c * extract<7:0>(v10120))
  t678 = (0x1d * extract<7:0>(v10120))
  t679 = (0x1e * extract<7:0>(v10120))
  t680 = (0x1f * extract<7:0>(v10120))
  t681 = (0x20 * extract<7:0>(v10120))
  t682 = (0x21 * extract<7:0>(v10120))
  t683 = (0x22 * extract<7:0>(v10120))
  t684 = (0x23 * extract<7:0>(v10120))
  t685 = (0x24 * extract<7:0>(v10120))
  t686 = (0x25 * extract<7:0>(v10120))
  t687 = (0x26 * extract<7:0>(v10120))
  t688 = (0x27 * extract<7:0>(v10120))
  t689 = (0x28 * extract<7:0>(v10120))
  t690 = (0x29 * extract<7:0>(v10120))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ef1a8d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809c6cc9: mov rbp, rsp
    rbp = v2770;

    // 0x1809c6cd3: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1809c6cdb: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1809c6ce8: lea r9d, [rax + 0x50]
    r9 = t1;

    // 0x1809c6cec: mov rcx, rax
    rcx = v2792;

    // 0x1809c6cef: mov rdx, rax
    rdx = v2792;

    // 0x1809c6cf2: mov esi, eax
    rsi = t2;

    // 0x1809c6cf4: and esi, ebx
    rsi = t3;

    // 0x1809c6cf6: and r9d, ebx
    r9 = t4;

    // 0x1809c6cf9: shr rcx, 0x1f
    rcx = t5;

    // 0x1809c6cfd: mov edi, ecx
    rdi = t6;

    // 0x1809c6cff: and edi, ebx
    rdi = t7;

    // 0x1809c6d04: adc ecx, 0
    rcx = t8;

    // 0x1809c6d07: mov esi, ecx
    rsi = t8;

    // 0x1809c6d09: and esi, ebx
    rsi = t9;

    // 0x1809c6d0b: shl rcx, 0x1f
    rcx = t10;

    // 0x1809c6d0f: or r9, rcx
    r9 = t11;

    // 0x1809c6d12: shr rdx, 0x3e
    rdx = t12;

    // 0x1809c6d18: adc dl, 0
    rdx = t13;

    // 0x1809c6d1b: movzx ecx, dl
    rcx = t14;

    // 0x1809c6d1e: shl rcx, 0x3e
    rcx = t15;

    // 0x1809c6d2c: and r9, rdx
    r9 = t16;

    // 0x1809c6d2f: or r9, rcx
    r9 = t17;

    // 0x1809c6d6c: sub rcx, r9
    rcx = t18;

    // 0x1809c6d77: mov rsi, rdx
    rsi = v3002;

    // 0x1809c6da8: mov r14, rsi
    r14 = v3029;

    // 0x1809c6dc2: mov r15, rsi
    r15 = v3101;

    // 0x1809c6dc5: add rdi, rcx
    rdi = v3033;

    // 0x1809c6dc8: mov rbx, rdi
    rbx = v3105;

    // 0x1809c6df6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1809c6e08: mov r9, rcx
    r9 = v3170;

    // 0x1809c6e0b: mov r13, rcx
    r13 = v3170;

    // 0x1809c6e0e: xor r9, r8
    r9 = v3172;

    // 0x1809c6e15: mov rcx, r9
    rcx = v3185;

    // 0x1809c6e1c: mov rdi, r9
    rdi = v3185;

    // 0x1809c6e30: mov r11, r13
    r11 = v3176;

    // 0x1809c6e33: xor r11, r10
    r11 = v3214;

    // 0x1809c6e3a: mov rcx, r11
    rcx = v3225;

    // 0x1809c6e41: mov rsi, r11
    rsi = v3225;

    // 0x1809c6e77: mov r8, r13
    r8 = v3176;

    // 0x1809c6e7a: xor r8, rdi
    r8 = v3303;

    // 0x1809c6e81: mov rcx, r8
    rcx = v3314;

    // 0x1809c6e88: mov r9, r8
    r9 = v3314;

    // 0x1809c6e99: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1809c6ece: mov r8, r13
    r8 = v3176;

    // 0x1809c6ed1: xor r8, rdi
    r8 = v3411;

    // 0x1809c6ed8: mov rcx, r8
    rcx = v3422;

    // 0x1809c6edf: mov r9, r8
    r9 = v3422;

    // 0x1809c6f04: movzx eax, al
    rax = t19;

    // 0x1809c6f11: mov rdi, rax
    rdi = v3491;

    // 0x1809c6f14: mov r10, rax
    r10 = v3491;

    // 0x1809c6f17: xor rdi, rsi
    rdi = t20;

    // 0x1809c6f1a: imul rdi, rsi
    rdi = t21;

    // 0x1809c6f1e: mov rcx, rdi
    rcx = v3506;

    // 0x1809c6f21: shr rcx, 0x3c
    rcx = t22;

    // 0x1809c6f25: mov rax, rdi
    rax = v3506;

    // 0x1809c6f28: shr rax, 0x20
    rax = t23;

    // 0x1809c6f2c: shr rax, cl
    rax = t24;

    // 0x1809c6f39: mov r9, r10
    r9 = v3497;

    // 0x1809c6f3c: xor r9, r8
    r9 = t25;

    // 0x1809c6f3f: imul r9, r8
    r9 = t26;

    // 0x1809c6f43: mov rcx, r9
    rcx = v3546;

    // 0x1809c6f46: shr rcx, 0x3c
    rcx = t27;

    // 0x1809c6f4a: mov rbx, r9
    rbx = v3546;

    // 0x1809c6f4d: shr rbx, 0x20
    rbx = t28;

    // 0x1809c6f51: shr rbx, cl
    rbx = t29;

    // 0x1809c6f54: xor rax, rdi
    rax = t30;

    // 0x1809c6f57: imul rax, rsi
    rax = t31;

    // 0x1809c6f5b: xor rbx, r9
    rbx = t32;

    // 0x1809c6f5e: imul rbx, r8
    rbx = t33;

    // 0x1809c6f6c: mov r8, r10
    r8 = v3497;

    // 0x1809c6f73: xor r8, rdi
    r8 = t34;

    // 0x1809c6f76: imul r8, rdi
    r8 = t35;

    // 0x1809c6f7a: mov rcx, r8
    rcx = v3619;

    // 0x1809c6f7d: shr rcx, 0x3c
    rcx = t36;

    // 0x1809c6f81: mov rsi, r8
    rsi = v3619;

    // 0x1809c6f84: shr rsi, 0x20
    rsi = t37;

    // 0x1809c6f88: shr rsi, cl
    rsi = t38;

    // 0x1809c6f95: xor r10, r9
    r10 = t39;

    // 0x1809c6f98: imul r10, r9
    r10 = t40;

    // 0x1809c6f9c: mov rcx, r10
    rcx = v3657;

    // 0x1809c6f9f: shr rcx, 0x3c
    rcx = t41;

    // 0x1809c6fa3: mov r11, r10
    r11 = v3657;

    // 0x1809c6fa6: shr r11, 0x20
    r11 = t42;

    // 0x1809c6faa: shr r11, cl
    r11 = t43;

    // 0x1809c6fad: xor rsi, r8
    rsi = t44;

    // 0x1809c6fb0: imul rsi, rdi
    rsi = t45;

    // 0x1809c6fb4: xor r11, r10
    r11 = t46;

    // 0x1809c6fb7: imul r11, r9
    r11 = t47;

    // 0x1809c6fbf: xor rax, rbx
    rax = t48;

    // 0x1809c6fc2: xor rsi, rbx
    rsi = t49;

    // 0x1809c6fc5: xor r11, rbx
    r11 = t50;

    // 0x1809c6fda: setne r8b
    r8 = t51;

    // 0x1809c6fe5: sete dil
    rdi = t52;

    // 0x1809c6ff6: xor rcx, rsi
    rcx = t53;

    // 0x1809c6ff9: setne r8b
    r8 = t54;

    // 0x1809c7011: xor rsi, rax
    rsi = t55;

    // 0x1809c7014: setne r8b
    r8 = t56;

    // 0x1809c701f: or rsi, rcx
    rsi = t57;

    // 0x1809c7022: sete al
    rax = t58;

    // 0x1809c703d: mov rsi, r13
    rsi = v3176;

    // 0x1809c7040: xor rsi, rax
    rsi = v3875;

    // 0x1809c7047: mov rcx, rsi
    rcx = v3886;

    // 0x1809c704e: mov rdi, rsi
    rdi = v3886;

    // 0x1809c705b: mov r9, rdi
    r9 = v3915;

    // 0x1809c7068: mov r8, r13
    r8 = v3176;

    // 0x1809c706b: xor r8, rdi
    r8 = v3924;

    // 0x1809c7072: mov rcx, r8
    rcx = v3935;

    // 0x1809c7079: mov rsi, r8
    rsi = v3935;

    // 0x1809c709b: mov rdi, r13
    rdi = v3176;

    // 0x1809c709e: xor rdi, rax
    rdi = v3986;

    // 0x1809c70a5: mov rcx, rdi
    rcx = v3997;

    // 0x1809c70ac: mov r8, rdi
    r8 = v3997;

    // 0x1809c70d4: mov r10, r9
    r10 = v3964;

    // 0x1809c70f2: mov r9, r15
    r9 = v3103;

    // 0x1809c70ff: mov rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x1809c710c: sete bl
    rbx = t59;

    // 0x1809c7119: mov rdi, r13
    rdi = v3176;

    // 0x1809c711c: xor rdi, rsi
    rdi = v4130;

    // 0x1809c7123: mov rcx, rdi
    rcx = v4141;

    // 0x1809c712a: mov r8, rdi
    r8 = v4141;

    // 0x1809c713b: and bl, r9b
    rbx = t59;

    // 0x1809c7173: mov r8, r13
    r8 = v3176;

    // 0x1809c7176: xor r8, rdi
    r8 = v4239;

    // 0x1809c717d: mov rcx, r8
    rcx = v4250;

    // 0x1809c7184: mov rsi, r8
    rsi = v4250;

    // 0x1809c7198: mov r10, r13
    r10 = v3176;

    // 0x1809c719b: xor r10, r9
    r10 = v4279;

    // 0x1809c71a2: mov rcx, r10
    rcx = v4290;

    // 0x1809c71a9: mov rbx, r10
    rbx = v4290;

    // 0x1809c71db: mov r10, r13
    r10 = v3176;

    // 0x1809c71e5: mov r8, r13
    r8 = v3176;

    // 0x1809c71e8: xor r8, rsi
    r8 = v4357;

    // 0x1809c71ef: mov rcx, r8
    rcx = v4381;

    // 0x1809c71f6: mov r9, r8
    r9 = v4381;

    // 0x1809c7221: mov r13, rax
    r13 = v4112;

    // 0x1809c7224: mov rax, qword ptr [rbp - 0x48]
    rax = v3157;

    // 0x1809c723c: mov r8, r10
    r8 = v4359;

    // 0x1809c723f: xor r8, rdi
    r8 = v4470;

    // 0x1809c7246: mov rcx, r8
    rcx = v4481;

    // 0x1809c724d: mov r9, r8
    r9 = v4481;

    // 0x1809c728c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3471;

    // 0x1809c72ab: or r15, rax
    r15 = v4609;

    // 0x1809c72b5: or r15, qword ptr [rbp - 0x38]
    r15 = v2972;

    // 0x1809c72cb: or rax, rdx
    rax = v4591;

    // 0x1809c72d5: or rax, rdi
    rax = v4551;

    // 0x1809c72d8: or rax, qword ptr [rbp - 0x58]
    rax = v3857;

    // 0x1809c72dc: or rax, r15
    rax = v4640;

    // 0x1809c72e9: imul rcx, rax
    rcx = v4710;

    // 0x1809c72fa: mov rsi, rax
    rsi = v4718;

    // 0x1809c7308: or rax, rdi
    rax = v4739;

    // 0x1809c7315: imul rcx, rax
    rcx = v4753;

    // 0x1809c7326: imul rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1809c7336: imul rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1809c7346: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1809c734b: mov ecx, eax
    rcx = t60;

    // 0x1809c7352: and ecx, edi
    rcx = t61;

    // 0x1809c7359: lea esi, [rax + rdx]
    rsi = t62;

    // 0x1809c735c: and esi, edi
    rsi = t63;

    // 0x1809c735e: mov r11, rax
    r11 = v4799;

    // 0x1809c7361: mov r9, rax
    r9 = v4799;

    // 0x1809c7364: shr r11, 0x1f
    r11 = t64;

    // 0x1809c7368: mov eax, r11d
    rax = t65;

    // 0x1809c736b: and eax, edi
    rax = t66;

    // 0x1809c7377: setb dil
    rdi = t67;

    // 0x1809c737b: lea r8d, [rdi + r11]
    r8 = t68;

    // 0x1809c737f: mov rdx, r8
    rdx = v4869;

    // 0x1809c7382: shl rdx, 0x1f
    rdx = t69;

    // 0x1809c7386: or rdx, rsi
    rdx = t70;

    // 0x1809c7389: mov rsi, r9
    rsi = v4829;

    // 0x1809c7393: shr rsi, 0x3e
    rsi = t71;

    // 0x1809c739e: sete bl
    rbx = t72;

    // 0x1809c73a1: and dil, bl
    rdi = t73;

    // 0x1809c73a4: add dil, sil
    rdi = t74;

    // 0x1809c73a7: movzx edi, dil
    rdi = t75;

    // 0x1809c73ab: shl rdi, 0x3e
    rdi = t76;

    // 0x1809c73b9: and rdx, r15
    rdx = t77;

    // 0x1809c73bc: or rdx, rdi
    rdx = t78;

    // 0x1809c73c6: mov rdi, r14
    rdi = v4958;

    // 0x1809c73c9: sub rdi, rdx
    rdi = t79;

    // 0x1809c73cc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3029;

    // 0x1809c73d4: lea r8d, [r9 + 0xf0]
    r8 = t80;

    // 0x1809c73db: and r8d, r10d
    r8 = t81;

    // 0x1809c73e1: adc r11d, 0
    r11 = t82;

    // 0x1809c73e5: mov ecx, r11d
    rcx = t82;

    // 0x1809c73e8: shl r11, 0x1f
    r11 = t83;

    // 0x1809c73ec: or r11, r8
    r11 = t84;

    // 0x1809c73ef: and ecx, r10d
    rcx = t85;

    // 0x1809c73fb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809c7406: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1809c7412: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1809c741e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1809c742a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1809c7436: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1809c7445: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1809c7463: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1809c7472: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1809c7481: mov rax, qword ptr [rbp - 0x10]
    rax = v2926;

    // 0x1809c7485: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3014;

    // 0x1809c7490: adc sil, 0
    rsi = t86;

    // 0x1809c7494: movzx eax, sil
    rax = t87;

    // 0x1809c7498: shl rax, 0x3e
    rax = t88;

    // 0x1809c749c: and r11, r15
    r11 = t89;

    // 0x1809c749f: or r11, rax
    r11 = t90;

    // 0x1809c74a2: mov rsi, r11
    rsi = v5211;

    // 0x1809c74bc: mov r8, rdx
    r8 = v5183;

    // 0x1809c74e9: mov rdx, r14
    rdx = v4958;

    // 0x1809c74ec: sub rdx, rsi
    rdx = t91;

    // 0x1809c750e: mov rdx, r8
    rdx = v5252;

    // 0x1809c7518: mov r14, r8
    r14 = v5252;

    // 0x1809c75f1: mov r13, qword ptr [rbp - 0x128]
    r13 = v5252;

    // 0x1809c75f8: mov rdx, r13
    rdx = v5728;

    // 0x1809c7634: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5385;

    // 0x1809c7704: or rcx, rax
    rcx = v6100;

    // 0x1809c7737: mov r10, rcx
    r10 = v6142;

    // 0x1809c7748: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2794;

    // 0x1809c7763: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3105;

    // 0x1809c778f: sub rax, r15
    rax = v6219;

    // 0x1809c77a4: add r15, qword ptr [rbp - 0x70]
    r15 = v3356;

    // 0x1809c77b2: mov rdi, r13
    rdi = v5728;

    // 0x1809c77b5: xor rdi, rax
    rdi = v6257;

    // 0x1809c77bc: mov rcx, rdi
    rcx = v6268;

    // 0x1809c77c3: mov rsi, rdi
    rsi = v6268;

    // 0x1809c77cd: add r15, rdx
    r15 = v6249;

    // 0x1809c77e1: mov rdi, r13
    rdi = v5728;

    // 0x1809c77e4: xor rdi, rax
    rdi = v6316;

    // 0x1809c77eb: mov rcx, rdi
    rcx = v6327;

    // 0x1809c77f2: mov rdx, rdi
    rdx = v6327;

    // 0x1809c781d: mov rdi, r13
    rdi = v5728;

    // 0x1809c7820: xor rdi, rsi
    rdi = v6384;

    // 0x1809c7827: mov rcx, rdi
    rcx = v6395;

    // 0x1809c782e: mov r8, rdi
    r8 = v6395;

    // 0x1809c784c: mov rdi, r13
    rdi = v5728;

    // 0x1809c784f: xor rdi, rsi
    rdi = v6442;

    // 0x1809c7856: mov rcx, rdi
    rcx = v6453;

    // 0x1809c785d: mov r9, rdi
    r9 = v6453;

    // 0x1809c789e: mov r9, r13
    r9 = v5728;

    // 0x1809c78a1: xor r9, rdi
    r9 = v6534;

    // 0x1809c78a8: mov rcx, r9
    rcx = v6545;

    // 0x1809c78af: mov r8, r9
    r8 = v6545;

    // 0x1809c78b9: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5211;

    // 0x1809c78c0: mov r11, qword ptr [rbp - 0x130]
    r11 = v5321;

    // 0x1809c78f0: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3391;

    // 0x1809c7903: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2926;

    // 0x1809c7907: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3014;

    // 0x1809c792b: mov r8, rcx
    r8 = v6684;

    // 0x1809c793c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3497;

    // 0x1809c7940: xor rsi, rdx
    rsi = t92;

    // 0x1809c7943: imul rsi, rdx
    rsi = t93;

    // 0x1809c7947: mov rcx, rsi
    rcx = v6715;

    // 0x1809c794a: shr rcx, 0x3c
    rcx = t94;

    // 0x1809c794e: mov rdi, rsi
    rdi = v6715;

    // 0x1809c7951: shr rdi, 0x20
    rdi = t95;

    // 0x1809c7955: shr rdi, cl
    rdi = t96;

    // 0x1809c7958: xor rdi, rsi
    rdi = t97;

    // 0x1809c795b: imul rdi, rdx
    rdi = t98;

    // 0x1809c795f: xor rdi, qword ptr [rbp - 0x80]
    rdi = t99;

    // 0x1809c796d: sub rcx, rax
    rcx = v6762;

    // 0x1809c7974: add rcx, rax
    rcx = v6648;

    // 0x1809c7977: sub rdi, rcx
    rdi = v6755;

    // 0x1809c7984: add rax, rdi
    rax = t100;

    // 0x1809c7987: mov r9, qword ptr [rbp - 0x58]
    r9 = v3857;

    // 0x1809c798f: add rax, rcx
    rax = v6776;

    // 0x1809c799c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3176;

    // 0x1809c79a3: mov rdi, r8
    rdi = v6818;

    // 0x1809c79a6: xor rdi, rdx
    rdi = v6816;

    // 0x1809c79ad: mov rcx, rdi
    rcx = v6829;

    // 0x1809c79b4: mov rsi, rdi
    rsi = v6829;

    // 0x1809c79bb: shr rsi, cl
    rsi = v6844;

    // 0x1809c79d6: sub rdx, rax
    rdx = v6876;

    // 0x1809c79e1: sub rsi, rax
    rsi = v6869;

    // 0x1809c79e4: sub rsi, rdx
    rsi = v6890;

    // 0x1809c79f1: xor r8, rdi
    r8 = v6906;

    // 0x1809c79f8: mov rcx, r8
    rcx = v6915;

    // 0x1809c79ff: mov r10, r8
    r10 = v6915;

    // 0x1809c7a34: add rsi, rax
    rsi = v6808;

    // 0x1809c7a37: mov rdi, r10
    rdi = v6965;

    // 0x1809c7a3a: sub rdi, rax
    rdi = v6997;

    // 0x1809c7a3d: sub rdi, rdx
    rdi = v6999;

    // 0x1809c7a40: sub rdi, rcx
    rdi = v7007;

    // 0x1809c7a4d: sub rax, rsi
    rax = v7023;

    // 0x1809c7a50: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4658;

    // 0x1809c7a5b: sub rdi, rax
    rdi = v7015;

    // 0x1809c7a6b: add rsi, qword ptr [rbp - 0xe8]
    rsi = v5047;

    // 0x1809c7a72: add rsi, rax
    rsi = v7057;

    // 0x1809c7a82: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4551;

    // 0x1809c7a8d: add rdi, rcx
    rdi = v7075;

    // 0x1809c7a97: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4197;

    // 0x1809c7aa2: mov r8, r14
    r8 = v6678;

    // 0x1809c7aa9: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4829;

    // 0x1809c7ab0: sub rdi, r14
    rdi = v7130;

    // 0x1809c7ab3: or r11, rdx
    r11 = v7033;

    // 0x1809c7acb: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3764;

    // 0x1809c7ad2: or cl, byte ptr [rbp - 0x100]
    rcx = t101;

    // 0x1809c7ad8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3824;

    // 0x1809c7adf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2972;

    // 0x1809c7ae3: or dl, sil
    rdx = t102;

    // 0x1809c7ae6: or dl, cl
    rdx = t103;

    // 0x1809c7aeb: movzx ecx, dl
    rcx = t104;

    // 0x1809c7aee: and ecx, eax
    rcx = t105;

    // 0x1809c7af0: or rcx, r11
    rcx = v7213;

    // 0x1809c7af3: imul rcx, rdi
    rcx = t106;

    // 0x1809c7af7: mov r12, rcx
    r12 = v7227;

    // 0x1809c7afa: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4591;

    // 0x1809c7b01: or rdi, rsi
    rdi = v7190;

    // 0x1809c7b12: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5060;

    // 0x1809c7b19: imul rcx, r15
    rcx = t107;

    // 0x1809c7b1d: or rdi, r9
    rdi = v7235;

    // 0x1809c7b2a: mov r14, qword ptr [rbp - 0x150]
    r14 = v5086;

    // 0x1809c7b31: mov rsi, r14
    rsi = v7261;

    // 0x1809c7b34: imul rsi, r13
    rsi = t108;

    // 0x1809c7b38: lea rdx, [r8 + rsi]
    rdx = v7265;

    // 0x1809c7b3c: imul rdx, rdi
    rdx = v7269;

    // 0x1809c7b40: imul rdi, r15
    rdi = v7246;

    // 0x1809c7b4e: mov r9, rdi
    r9 = v7275;

    // 0x1809c7b51: imul r9, r8
    r9 = t109;

    // 0x1809c7b55: add r9, rcx
    r9 = t110;

    // 0x1809c7b5c: imul rcx, r15
    rcx = t111;

    // 0x1809c7b6d: add r10, rcx
    r10 = t112;

    // 0x1809c7b70: imul rdi, rax
    rdi = t113;

    // 0x1809c7b7e: add rax, r10
    rax = t114;

    // 0x1809c7b81: mov rcx, r15
    rcx = v7246;

    // 0x1809c7b84: imul rcx, r8
    rcx = t115;

    // 0x1809c7b88: add rax, rdi
    rax = t116;

    // 0x1809c7b8b: add rcx, rdi
    rcx = t117;

    // 0x1809c7b8e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4622;

    // 0x1809c7b99: add r9, rax
    r9 = v7287;

    // 0x1809c7b9c: sub rcx, rax
    rcx = v7346;

    // 0x1809c7ba7: add rcx, r9
    rcx = v7360;

    // 0x1809c7bcb: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5138;

    // 0x1809c7bd5: add rcx, rsi
    rcx = t118;

    // 0x1809c7be2: imul rax, r14
    rax = t119;

    // 0x1809c7be9: imul r13, r14
    r13 = t120;

    // 0x1809c7bed: add rax, rdx
    rax = t121;

    // 0x1809c7bf0: sub rcx, rdx
    rcx = t122;

    // 0x1809c7bf3: sub r13, rdx
    r13 = t123;

    // 0x1809c7bfa: add rax, rcx
    rax = v7463;

    // 0x1809c7bfd: sub r13, rcx
    r13 = v7479;

    // 0x1809c7c04: add r13, rax
    r13 = v7491;

    // 0x1809c7c18: imul rax, qword ptr [rbp - 0x20]
    rax = t124;

    // 0x1809c7c1d: mov rdi, qword ptr [rbp - 0x168]
    rdi = v5151;

    // 0x1809c7c24: sub rax, rdi
    rax = t125;

    // 0x1809c7c2c: mov r8, rax
    r8 = v7546;

    // 0x1809c7c39: mov r9, qword ptr [rbp - 0x28]
    r9 = v3497;

    // 0x1809c7c3d: mov rsi, r9
    rsi = v7554;

    // 0x1809c7c40: xor rsi, rax
    rsi = t126;

    // 0x1809c7c43: imul rsi, rax
    rsi = t127;

    // 0x1809c7c47: mov rcx, rsi
    rcx = v7565;

    // 0x1809c7c4a: shr rcx, 0x3c
    rcx = t128;

    // 0x1809c7c4e: mov rdx, rsi
    rdx = v7565;

    // 0x1809c7c51: shr rdx, 0x20
    rdx = t129;

    // 0x1809c7c55: shr rdx, cl
    rdx = t130;

    // 0x1809c7c58: add r8, rdi
    r8 = v7536;

    // 0x1809c7c69: xor r9, rdi
    r9 = t131;

    // 0x1809c7c6c: imul r9, rdi
    r9 = t132;

    // 0x1809c7c70: mov rcx, r9
    rcx = v7622;

    // 0x1809c7c73: shr rcx, 0x3c
    rcx = t133;

    // 0x1809c7c77: mov r8, r9
    r8 = v7622;

    // 0x1809c7c7a: shr r8, 0x20
    r8 = t134;

    // 0x1809c7c7e: shr r8, cl
    r8 = t135;

    // 0x1809c7c81: xor rdx, rsi
    rdx = t136;

    // 0x1809c7c84: imul rdx, rax
    rdx = t137;

    // 0x1809c7c88: xor r8, r9
    r8 = t138;

    // 0x1809c7c8b: imul r8, rdi
    r8 = t139;

    // 0x1809c7c8f: xor r8, rdx
    r8 = t140;

    // 0x1809c7c9c: xor rax, r8
    rax = t141;

    // 0x1809c7ca9: add rdx, rax
    rdx = t142;

    // 0x1809c7cac: mov ecx, edx
    rcx = t143;

    // 0x1809c7cae: and ecx, r15d
    rcx = t144;

    // 0x1809c7cb1: add ecx, ecx
    rcx = t145;

    // 0x1809c7cb3: lea r8d, [rdx + r15]
    r8 = t146;

    // 0x1809c7cb7: mov r9, rdx
    r9 = v7691;

    // 0x1809c7cba: mov eax, r8d
    rax = t146;

    // 0x1809c7cbd: sub r8d, ecx
    r8 = t147;

    // 0x1809c7cc0: mov rcx, r15
    rcx = v7429;

    // 0x1809c7cc7: shr rdx, 0x14
    rdx = t148;

    // 0x1809c7ccb: and ecx, edx
    rcx = t149;

    // 0x1809c7ccd: add r12, qword ptr [rbp - 0x10]
    r12 = v7231;

    // 0x1809c7ce2: and eax, ebx
    rax = t150;

    // 0x1809c7ce4: and r8d, ebx
    r8 = t151;

    // 0x1809c7ce7: mov rsi, r15
    rsi = v7429;

    // 0x1809c7cee: mov rdx, r9
    rdx = v7722;

    // 0x1809c7cf1: mov r11, r9
    r11 = v7722;

    // 0x1809c7cf4: shr rdx, 0x15
    rdx = t152;

    // 0x1809c7cf8: lea r9d, [rdx + rsi]
    r9 = t153;

    // 0x1809c7d08: seta bl
    rbx = t154;

    // 0x1809c7d10: seta dil
    rdi = t155;

    // 0x1809c7d17: add r9d, ebx
    r9 = t156;

    // 0x1809c7d1a: mov r10d, r9d
    r10 = t156;

    // 0x1809c7d1d: sub r9d, ecx
    r9 = t157;

    // 0x1809c7d20: sub r9d, edi
    r9 = t158;

    // 0x1809c7d23: mov r13d, r9d
    r13 = t158;

    // 0x1809c7d26: shl r9, 0x15
    r9 = t159;

    // 0x1809c7d2a: or r8, r9
    r8 = t160;

    // 0x1809c7d2d: mov rdi, r15
    rdi = v7429;

    // 0x1809c7d38: mov rax, r11
    rax = v7816;

    // 0x1809c7d3b: shr rax, 0x29
    rax = t161;

    // 0x1809c7d3f: and edi, eax
    rdi = t162;

    // 0x1809c7d45: and r10d, r12d
    r10 = t163;

    // 0x1809c7d48: and r13d, r12d
    r13 = t164;

    // 0x1809c7d4f: mov rax, r11
    rax = v7816;

    // 0x1809c7d52: shr rax, 0x2a
    rax = t165;

    // 0x1809c7d5a: add eax, r15d
    rax = t166;

    // 0x1809c7d66: seta r12b
    r12 = t167;

    // 0x1809c7d6d: add edx, ebx
    rdx = t168;

    // 0x1809c7d78: sete r9b
    r9 = t169;

    // 0x1809c7d7c: mov edi, r9d
    rdi = t170;

    // 0x1809c7d7f: and edi, ebx
    rdi = t171;

    // 0x1809c7d81: or edi, r12d
    rdi = t172;

    // 0x1809c7d89: seta sil
    rsi = t173;

    // 0x1809c7d8d: mov edx, dword ptr [rbp - 0x28]
    rdx = t174;

    // 0x1809c7d90: add ecx, edx
    rcx = t175;

    // 0x1809c7d92: neg ecx
    rcx = t176;

    // 0x1809c7d9d: sete r10b
    r10 = t177;

    // 0x1809c7dab: and r11, r8
    r11 = t178;

    // 0x1809c7dae: mov r8d, r10d
    r8 = t179;

    // 0x1809c7db1: and r8d, edx
    r8 = t180;

    // 0x1809c7db4: or r8d, esi
    r8 = t181;

    // 0x1809c7db7: add eax, edi
    rax = t182;

    // 0x1809c7db9: mov ebx, eax
    rbx = t182;

    // 0x1809c7dbb: sub eax, dword ptr [rbp - 0x30]
    rax = t183;

    // 0x1809c7dbe: sub eax, r8d
    rax = t184;

    // 0x1809c7dc1: mov r14d, eax
    r14 = t184;

    // 0x1809c7dc4: shl rax, 0x2a
    rax = t185;

    // 0x1809c7dc8: or r11, rax
    r11 = t186;

    // 0x1809c7dcb: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5138;

    // 0x1809c7dd2: mov rcx, rdx
    rcx = v8225;

    // 0x1809c7dd9: mov r13, qword ptr [rbp - 0x38]
    r13 = v7816;

    // 0x1809c7ddd: mov rax, r13
    rax = v8236;

    // 0x1809c7de0: shr rax, 0x3f
    rax = t187;

    // 0x1809c7de4: xor ecx, eax
    rcx = t188;

    // 0x1809c7de6: mov rax, rdx
    rax = v8225;

    // 0x1809c7ded: shr r13, 0x3e
    r13 = t189;

    // 0x1809c7df4: xor eax, ecx
    rax = t188;

    // 0x1809c7dfb: and ebx, ecx
    rbx = t190;

    // 0x1809c7dfd: and r14d, ecx
    r14 = t191;

    // 0x1809c7e03: seta cl
    rcx = t192;

    // 0x1809c7e06: and r9b, byte ptr [rbp - 0x68]
    r9 = t193;

    // 0x1809c7e0a: or r12b, r9b
    r12 = t194;

    // 0x1809c7e0d: add edi, dword ptr [rbp - 0x70]
    rdi = t195;

    // 0x1809c7e16: sete dl
    rdx = t196;

    // 0x1809c7e19: and dl, r12b
    rdx = t197;

    // 0x1809c7e1c: or dl, cl
    rdx = t198;

    // 0x1809c7e1e: xor dl, al
    rdx = t199;

    // 0x1809c7e23: seta al
    rax = t200;

    // 0x1809c7e26: and r10b, byte ptr [rbp - 0x28]
    r10 = t201;

    // 0x1809c7e2a: or sil, r10b
    rsi = t202;

    // 0x1809c7e2d: add r8d, dword ptr [rbp - 0x30]
    r8 = t203;

    // 0x1809c7e31: neg r8d
    r8 = t204;

    // 0x1809c7e3b: sete cl
    rcx = t205;

    // 0x1809c7e3e: and cl, sil
    rcx = t206;

    // 0x1809c7e41: or cl, al
    rcx = t207;

    // 0x1809c7e43: xor cl, dl
    rcx = t208;

    // 0x1809c7e45: movzx eax, cl
    rax = t209;

    // 0x1809c7e48: shl rax, 0x3f
    rax = t210;

    // 0x1809c7e4c: btr r11, 0x3f
    r11 = t211;

    // 0x1809c7e51: or r11, rax
    r11 = t212;

    // 0x1809c7e54: mov rax, r11
    rax = v8452;

    // 0x1809c7e57: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7594;

    // 0x1809c7e5b: sub rax, rdx
    rax = t213;

    // 0x1809c7e5e: mov r8, qword ptr [rbp - 0x58]
    r8 = v3857;

    // 0x1809c7e66: mov r13, qword ptr [rbp - 0x10]
    r13 = v6678;

    // 0x1809c7e6a: mov rcx, r13
    rcx = v8477;

    // 0x1809c7e6d: sub rcx, rdx
    rcx = t214;

    // 0x1809c7e70: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5099;

    // 0x1809c7e74: sub rsi, rdx
    rsi = t215;

    // 0x1809c7e77: add rdx, rax
    rdx = v8461;

    // 0x1809c7e7a: sub rcx, rax
    rcx = v8481;

    // 0x1809c7e7d: sub rsi, rax
    rsi = v8491;

    // 0x1809c7e80: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4622;

    // 0x1809c7e8b: add rdx, rcx
    rdx = v8499;

    // 0x1809c7e8e: sub rsi, rcx
    rsi = v8515;

    // 0x1809c7e91: mov r12, qword ptr [rbp - 0x80]
    r12 = v7140;

    // 0x1809c7e99: add rsi, rdx
    rsi = v8529;

    // 0x1809c7eaa: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2794;

    // 0x1809c7eb4: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5112;

    // 0x1809c7ebb: sub rdx, rax
    rdx = t216;

    // 0x1809c7ec8: add rcx, rdx
    rcx = t217;

    // 0x1809c7ed8: mov rbx, r9
    rbx = v8523;

    // 0x1809c7edb: mov r10, r9
    r10 = v8523;

    // 0x1809c7ede: or rbx, r12
    rbx = v8545;

    // 0x1809c7ee1: mov r15, qword ptr [rbp - 0x18]
    r15 = v6684;

    // 0x1809c7ee5: mov rdx, r15
    rdx = v8622;

    // 0x1809c7ee8: or rdx, r8
    rdx = v8471;

    // 0x1809c7eeb: or rbx, rdx
    rbx = v8626;

    // 0x1809c7ef2: add rdi, rcx
    rdi = v8603;

    // 0x1809c7f02: mov r9, rsi
    r9 = v8572;

    // 0x1809c7f0f: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5125;

    // 0x1809c7f16: imul rcx, rsi
    rcx = t218;

    // 0x1809c7f1a: sub rsi, rax
    rsi = t219;

    // 0x1809c7f27: add rsi, r8
    rsi = t220;

    // 0x1809c7f2a: or rdx, r10
    rdx = v8613;

    // 0x1809c7f31: sub rcx, rdx
    rcx = v8667;

    // 0x1809c7f34: sub rcx, rax
    rcx = t221;

    // 0x1809c7f37: add rcx, r8
    rcx = t222;

    // 0x1809c7f3a: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4658;

    // 0x1809c7f45: sub rsi, rcx
    rsi = v8681;

    // 0x1809c7f48: sub rsi, rdx
    rsi = v8730;

    // 0x1809c7f4b: add rdx, rax
    rdx = v8654;

    // 0x1809c7f4e: add rdx, rcx
    rdx = v8746;

    // 0x1809c7f5e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4551;

    // 0x1809c7f69: add rax, rsi
    rax = v8764;

    // 0x1809c7f6c: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3795;

    // 0x1809c7f73: or rcx, qword ptr [rbp - 0x110]
    rcx = t223;

    // 0x1809c7f7a: or rcx, qword ptr [rbp - 0xf8]
    rcx = t224;

    // 0x1809c7f81: or rcx, qword ptr [rbp - 0x190]
    rcx = t225;

    // 0x1809c7f88: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5138;

    // 0x1809c7f8f: sub rdx, r11
    rdx = t226;

    // 0x1809c7f92: imul rdx, rcx
    rdx = t227;

    // 0x1809c7f96: mov rsi, r13
    rsi = v8477;

    // 0x1809c7f99: sub rsi, r11
    rsi = t228;

    // 0x1809c7f9c: sub rsi, rdx
    rsi = t229;

    // 0x1809c7fa3: add rsi, rdx
    rsi = v8819;

    // 0x1809c7fa6: add rsi, r11
    rsi = t230;

    // 0x1809c7fb5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3176;

    // 0x1809c7fbc: mov rcx, r8
    rcx = v8887;

    // 0x1809c7fca: or rsi, rcx
    rsi = v8898;

    // 0x1809c7fdb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6142;

    // 0x1809c7fe6: add rdx, rcx
    rdx = v8913;

    // 0x1809c7ff3: mov rcx, r8
    rcx = v8887;

    // 0x1809c7ffa: mov r8, qword ptr [rbp - 0x38]
    r8 = v7816;

    // 0x1809c7ffe: sub r8, rdx
    r8 = t231;

    // 0x1809c8001: mov r15, qword ptr [rbp - 0x58]
    r15 = v3857;

    // 0x1809c800f: add rdx, r8
    rdx = v8927;

    // 0x1809c8012: sub rcx, r8
    rcx = v8959;

    // 0x1809c8015: sub rsi, r8
    rsi = v8967;

    // 0x1809c8018: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4622;

    // 0x1809c8023: add rdx, r8
    rdx = v8975;

    // 0x1809c8026: sub rsi, r8
    rsi = v8991;

    // 0x1809c8029: sub rcx, r8
    rcx = v8983;

    // 0x1809c8030: mov r13, r10
    r13 = v8724;

    // 0x1809c8033: add rdx, rsi
    rdx = v9005;

    // 0x1809c8036: sub rcx, rsi
    rcx = v9021;

    // 0x1809c803d: add rcx, rdx
    rcx = v9035;

    // 0x1809c8045: mov r10, qword ptr [rbp - 0x50]
    r10 = v6663;

    // 0x1809c805d: mov r11, r10
    r11 = v9065;

    // 0x1809c80d9: mov r8, rsi
    r8 = v9286;

    // 0x1809c80e0: or rdx, r8
    rdx = v9296;

    // 0x1809c80ed: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x1809c80f4: mov r11, qword ptr [rbp - 0x98]
    r11 = v7089;

    // 0x1809c80ff: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7759;

    // 0x1809c810b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7391;

    // 0x1809c8117: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7511;

    // 0x1809c8123: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8551;

    // 0x1809c813f: mov rax, qword ptr [rbp - 0x1b0]
    rax = v4769;

    // 0x1809c814e: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4784;

    // 0x1809c815d: mov rax, qword ptr [rbp - 0x10]
    rax = v8853;

    // 0x1809c818a: or rdx, rax
    rdx = v9485;

    // 0x1809c818d: mov rax, qword ptr [rbp - 0x198]
    rax = v5164;

    // 0x1809c8194: sub rax, rdx
    rax = v9499;

    // 0x1809c819b: add rax, rdx
    rax = v9492;

    // 0x1809c81be: add rcx, rax
    rcx = v9538;

    // 0x1809c81d3: add rax, qword ptr [rbp - 0xe8]
    rax = v5047;

    // 0x1809c81eb: add rdx, rcx
    rdx = v9572;

    // 0x1809c8200: mov rax, qword ptr [rbp - 0x48]
    rax = v6621;

    // 0x1809c8208: add rcx, qword ptr [rbp - 0x1a0]
    rcx = v5073;

    // 0x1809c8227: add rax, rdx
    rax = v9625;

    // 0x1809c822f: sub rdx, rax
    rdx = v9621;

    // 0x1809c823c: add rsi, rdx
    rsi = v9647;

    // 0x1809c8243: sub rdx, rsi
    rdx = v9639;

    // 0x1809c8250: add rdi, rdx
    rdi = v9669;

    // 0x1809c825b: sub rdx, rdi
    rdx = v9661;

    // 0x1809c8268: add r8, rdx
    r8 = v9691;

    // 0x1809c8273: sub rdx, r8
    rdx = v9683;

    // 0x1809c8280: add r9, rdx
    r9 = v9713;

    // 0x1809c8287: sub rdx, r9
    rdx = v9705;

    // 0x1809c8294: add r10, rdx
    r10 = v9735;

    // 0x1809c829b: add rax, rcx
    rax = v9611;

    // 0x1809c829e: add rax, rsi
    rax = v9749;

    // 0x1809c82a1: add rax, rdi
    rax = v9757;

    // 0x1809c82a4: add rax, r8
    rax = v9765;

    // 0x1809c82a7: add rax, r9
    rax = v9773;

    // 0x1809c82aa: add rax, r10
    rax = v9781;

    // 0x1809c82c4: pop rbp
    rbp = v2057;

    // 0x180404cb6: mov rsp, r12
    rsp = v9327;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9342;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9355;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9368;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9381;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8644;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8778;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9416;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9429;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9442;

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
    rax = v9055;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9513;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v9855;

    // 0x180198803: mov r8, rcx
    r8 = v9855;

    // 0x180198806: imul r8, rax
    r8 = t232;

    // 0x18019880a: mov r14, r8
    r14 = v9993;

    // 0x18019880d: shr r14, 0x20
    r14 = t233;

    // 0x180198811: mov rcx, r8
    rcx = v9993;

    // 0x180198814: shr rcx, 0x3c
    rcx = t234;

    // 0x180198818: shr r14, cl
    r14 = t235;

    // 0x18019881b: mov rsi, rdx
    rsi = v9857;

    // 0x18019881e: xor r14, r8
    r14 = t236;

    // 0x180198821: imul r14, rax
    r14 = t237;

    // 0x180198825: xor r14, rdi
    r14 = t238;

    // 0x180198832: imul rax, r14
    rax = t239;

    // 0x18019883d: neg rax
    rax = t240;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t241;

    // 0x180198859: neg rax
    rax = t242;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t243;

    // 0x180198875: neg rax
    rax = t244;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t245;

    // 0x180198894: xor r8, rdi
    r8 = t246;

    // 0x180198897: xor r8, rax
    r8 = t247;

    // 0x1801988a4: imul rax, r14
    rax = t248;

    // 0x1801988af: sub r9, rax
    r9 = t249;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee7f = t257;
    *(uint8_t*)0x7fff001fee7e = t258;
    *(uint8_t*)0x7fff001fee7d = t259;
    *(uint8_t*)0x7fff001fee7c = t260;
    *(uint8_t*)0x7fff001fee7b = t261;
    *(uint8_t*)0x7fff001fee7a = t262;
    *(uint8_t*)0x7fff001fee79 = t263;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001feebf = t271;
    *(uint8_t*)0x7fff001feebe = t272;
    *(uint8_t*)0x7fff001feebd = t273;
    *(uint8_t*)0x7fff001feebc = t274;
    *(uint8_t*)0x7fff001feebb = t275;
    *(uint8_t*)0x7fff001feeba = t276;
    *(uint8_t*)0x7fff001feeb9 = t277;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t278;
    *(uint8_t*)0x7fff001feec6 = t279;
    *(uint8_t*)0x7fff001feec5 = t280;
    *(uint8_t*)0x7fff001feec4 = t281;
    *(uint8_t*)0x7fff001feec3 = t282;
    *(uint8_t*)0x7fff001feec2 = t283;
    *(uint8_t*)0x7fff001feec1 = t284;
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
    *(uint8_t*)0x7fff001feee7 = t285;
    *(uint8_t*)0x7fff001feee6 = t286;
    *(uint8_t*)0x7fff001feee5 = t287;
    *(uint8_t*)0x7fff001feee4 = t288;
    *(uint8_t*)0x7fff001feee3 = t289;
    *(uint8_t*)0x7fff001feee2 = t290;
    *(uint8_t*)0x7fff001feee1 = t291;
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
    *(uint8_t*)0x7fff001feeff = t292;
    *(uint8_t*)0x7fff001feefe = t293;
    *(uint8_t*)0x7fff001feefd = t294;
    *(uint8_t*)0x7fff001feefc = t295;
    *(uint8_t*)0x7fff001feefb = t296;
    *(uint8_t*)0x7fff001feefa = t297;
    *(uint8_t*)0x7fff001feef9 = t298;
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
    *(uint8_t*)0x7fff001fef0f = t299;
    *(uint8_t*)0x7fff001fef0e = t300;
    *(uint8_t*)0x7fff001fef0d = t301;
    *(uint8_t*)0x7fff001fef0c = t302;
    *(uint8_t*)0x7fff001fef0b = t303;
    *(uint8_t*)0x7fff001fef0a = t304;
    *(uint8_t*)0x7fff001fef09 = t305;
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
    *(uint8_t*)0x7fff001fef37 = t306;
    *(uint8_t*)0x7fff001fef36 = t307;
    *(uint8_t*)0x7fff001fef35 = t308;
    *(uint8_t*)0x7fff001fef34 = t309;
    *(uint8_t*)0x7fff001fef33 = t310;
    *(uint8_t*)0x7fff001fef32 = t311;
    *(uint8_t*)0x7fff001fef31 = t312;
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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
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
    *(uint8_t*)0x7fff001fef7f = t320;
    *(uint8_t*)0x7fff001fef7e = t321;
    *(uint8_t*)0x7fff001fef7d = t322;
    *(uint8_t*)0x7fff001fef7c = t323;
    *(uint8_t*)0x7fff001fef7b = t324;
    *(uint8_t*)0x7fff001fef7a = t325;
    *(uint8_t*)0x7fff001fef79 = t326;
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
    *(uint8_t*)0x7fff001fefbf = t327;
    *(uint8_t*)0x7fff001fefbe = t328;
    *(uint8_t*)0x7fff001fefbd = t329;
    *(uint8_t*)0x7fff001fefbc = t330;
    *(uint8_t*)0x7fff001fefbb = t331;
    *(uint8_t*)0x7fff001fefba = t332;
    *(uint8_t*)0x7fff001fefb9 = t333;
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

    // 0x1803c198f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ef1a9e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ef1aaf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809c6cc8: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809c6ce8: lea r9d, [rax + 0x50]
    *(bytes<0>*)<sym> = t334;

    // 0x1809c6cf2: mov esi, eax
    *(bytes<0>*)<sym> = t335;

    // 0x1809c6cf4: and esi, ebx
    *(bytes<0>*)<sym> = t336;

    // 0x1809c6cf6: and r9d, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x1809c6cfd: mov edi, ecx
    *(bytes<0>*)<sym> = t338;

    // 0x1809c6cff: and edi, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x1809c6d01: cmp r9d, esi
    *(bytes<0>*)<sym> = t340;

    // 0x1809c6d04: adc ecx, 0
    *(bytes<0>*)<sym> = t341;

    // 0x1809c6d09: and esi, ebx
    *(bytes<0>*)<sym> = t342;

    // 0x1809c6d16: cmp esi, edi
    *(bytes<0>*)<sym> = t343;

    // 0x1809c6d1b: movzx ecx, dl
    *(bytes<0>*)<sym> = t344;
    *(bytes<0>*)<sym> = t345;

    // 0x1809c6d32: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x1809c6d42: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x40;
    *(uint8_t*)0x7fff001fed96 = 0x20;
    *(uint8_t*)0x7fff001fed95 = 0xe7;
    *(uint8_t*)0x7fff001fed94 = 0xa4;
    *(uint8_t*)0x7fff001fed93 = 0x7;
    *(uint8_t*)0x7fff001fed92 = 0xb3;
    *(uint8_t*)0x7fff001fed91 = 0xfd;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1809c6d49: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xea5eaae65c49ddb9;

    // 0x1809c6d4f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2972;

    // 0x1809c6d5f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xea5eaae65c49ddba;

    // 0x1809c6d73: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3014;

    // 0x1809c6dab: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3029;

    // 0x1809c6dbb: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xb0948a2d258845e0;

    // 0x1809c6dcb: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x9;
    *(uint8_t*)0x7fff001fedce = 0xbf;
    *(uint8_t*)0x7fff001fedcd = 0xea;
    *(uint8_t*)0x7fff001fedcc = 0xe9;
    *(uint64_t*)0x7fff001fedc8 = v3105;

    // 0x1809c6dd9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x955921aa69201bfb;

    // 0x1809c6dec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x955921aa69201bfc;

    // 0x1809c6df2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3157;

    // 0x1809c6e69: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3285;

    // 0x1809c6ea4: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3356;

    // 0x1809c6eba: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3391;

    // 0x1809c6f00: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3471;

    // 0x1809c6f04: movzx eax, al
    *(bytes<0>*)<sym> = t353;
    *(bytes<0>*)<sym> = t354;

    // 0x1809c6f6f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t355;
    *(uint8_t*)0x7fff001fee0e = t356;
    *(uint8_t*)0x7fff001fee0d = t357;
    *(uint8_t*)0x7fff001fee0c = t358;
    *(uint8_t*)0x7fff001fee0b = t359;
    *(uint8_t*)0x7fff001fee0a = t360;
    *(uint8_t*)0x7fff001fee09 = t361;
    *(uint64_t*)0x7fff001fee08 = v3497;

    // 0x1809c6fbb: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t362;
    *(uint8_t*)0x7fff001fedb6 = t363;
    *(uint8_t*)0x7fff001fedb5 = t364;
    *(uint8_t*)0x7fff001fedb4 = t365;
    *(uint8_t*)0x7fff001fedb3 = t366;
    *(uint8_t*)0x7fff001fedb2 = t367;
    *(uint8_t*)0x7fff001fedb1 = t368;
    *(uint64_t*)0x7fff001fedb0 = v3593;

    // 0x1809c6fd7: cmp r11, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x1809c6fde: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3764;

    // 0x1809c6ffd: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3795;

    // 0x1809c7018: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3824;

    // 0x1809c702f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3857;

    // 0x1809c70c3: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4028;

    // 0x1809c70d7: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0xae;
    *(uint8_t*)0x7fff001fecc6 = 0x59;
    *(uint8_t*)0x7fff001fecc5 = 0x25;
    *(uint8_t*)0x7fff001fecc4 = 0x9c;
    *(uint8_t*)0x7fff001fecc3 = 0x1c;
    *(uint8_t*)0x7fff001fecc2 = 0x51;
    *(uint8_t*)0x7fff001fecc1 = 0x37;
    *(uint64_t*)0x7fff001fecc0 = v3964;

    // 0x1809c70eb: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4079;

    // 0x1809c70f5: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3103;

    // 0x1809c714e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4197;

    // 0x1809c7162: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4221;

    // 0x1809c71de: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3176;

    // 0x1809c720a: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0xfc;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x3e;
    *(uint8_t*)0x7fff001fecdc = 0x90;
    *(uint8_t*)0x7fff001fecdb = 0x6b;
    *(uint8_t*)0x7fff001fecda = 0xb4;
    *(uint8_t*)0x7fff001fecd9 = 0xe9;
    *(uint64_t*)0x7fff001fecd8 = v4337;

    // 0x1809c726e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf05e59c3a7c14141;

    // 0x1809c7287: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1809c7299: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4591;

    // 0x1809c72a4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4609;

    // 0x1809c72ae: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4622;

    // 0x1809c72b9: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4640;

    // 0x1809c72c4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4658;

    // 0x1809c72ce: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4551;

    // 0x1809c732f: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t370;
    *(uint8_t*)0x7fff001fec86 = t371;
    *(uint8_t*)0x7fff001fec85 = t372;
    *(uint8_t*)0x7fff001fec84 = t373;
    *(uint8_t*)0x7fff001fec83 = t374;
    *(uint8_t*)0x7fff001fec82 = t375;
    *(uint8_t*)0x7fff001fec81 = t376;
    *(uint64_t*)0x7fff001fec80 = v4769;

    // 0x1809c733f: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t377;
    *(uint8_t*)0x7fff001fec8e = t378;
    *(uint8_t*)0x7fff001fec8d = t379;
    *(uint8_t*)0x7fff001fec8c = t380;
    *(uint8_t*)0x7fff001fec8b = t381;
    *(uint8_t*)0x7fff001fec8a = t382;
    *(uint8_t*)0x7fff001fec89 = t383;
    *(uint64_t*)0x7fff001fec88 = v4784;

    // 0x1809c734b: mov ecx, eax
    *(bytes<0>*)<sym> = t384;

    // 0x1809c7352: and ecx, edi
    *(bytes<0>*)<sym> = t385;

    // 0x1809c7359: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t386;

    // 0x1809c735c: and esi, edi
    *(bytes<0>*)<sym> = t387;

    // 0x1809c7368: mov eax, r11d
    *(bytes<0>*)<sym> = t388;

    // 0x1809c736b: and eax, edi
    *(bytes<0>*)<sym> = t389;

    // 0x1809c7375: cmp esi, edx
    *(bytes<0>*)<sym> = t390;

    // 0x1809c737b: lea r8d, [rdi + r11]
    *(bytes<0>*)<sym> = t391;

    // 0x1809c738c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t392;
    *(uint8_t*)0x7fff001fecee = t393;
    *(uint8_t*)0x7fff001feced = t394;
    *(uint8_t*)0x7fff001fecec = t395;
    *(uint8_t*)0x7fff001feceb = t396;
    *(uint8_t*)0x7fff001fecea = t397;
    *(uint8_t*)0x7fff001fece9 = t398;
    *(uint64_t*)0x7fff001fece8 = v4829;

    // 0x1809c7397: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t399;

    // 0x1809c73a7: movzx edi, dil
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x1809c73d4: lea r8d, [r9 + 0xf0]
    *(bytes<0>*)<sym> = t402;

    // 0x1809c73db: and r8d, r10d
    *(bytes<0>*)<sym> = t403;

    // 0x1809c73de: cmp r8d, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x1809c73e1: adc r11d, 0
    *(bytes<0>*)<sym> = t405;

    // 0x1809c73ef: and ecx, r10d
    *(bytes<0>*)<sym> = t406;

    // 0x1809c73f2: cmp ecx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x1809c73f4: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x1809c73ff: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xf;
    *(uint8_t*)0x7fff001fed4e = 0xb;
    *(uint8_t*)0x7fff001fed4d = 0x21;
    *(uint8_t*)0x7fff001fed4c = 0x4a;
    *(uint8_t*)0x7fff001fed4b = 0x64;
    *(uint8_t*)0x7fff001fed4a = 0x4f;
    *(uint8_t*)0x7fff001fed49 = 0x65;
    *(uint64_t*)0x7fff001fed48 = v5047;

    // 0x1809c740b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t408;
    *(uint8_t*)0x7fff001fed8e = t409;
    *(uint8_t*)0x7fff001fed8d = t410;
    *(uint8_t*)0x7fff001fed8c = t411;
    *(uint8_t*)0x7fff001fed8b = t412;
    *(uint8_t*)0x7fff001fed8a = t413;
    *(uint8_t*)0x7fff001fed89 = t414;
    *(uint64_t*)0x7fff001fed88 = v5060;

    // 0x1809c7417: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v5073;

    // 0x1809c7423: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t415;
    *(uint8_t*)0x7fff001fece6 = t416;
    *(uint8_t*)0x7fff001fece5 = t417;
    *(uint8_t*)0x7fff001fece4 = t418;
    *(uint8_t*)0x7fff001fece3 = t419;
    *(uint8_t*)0x7fff001fece2 = t420;
    *(uint8_t*)0x7fff001fece1 = t421;
    *(uint64_t*)0x7fff001fece0 = v5086;

    // 0x1809c7432: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t422;
    *(uint8_t*)0x7fff001fee16 = t423;
    *(uint8_t*)0x7fff001fee15 = t424;
    *(uint8_t*)0x7fff001fee14 = t425;
    *(uint8_t*)0x7fff001fee13 = t426;
    *(uint8_t*)0x7fff001fee12 = t427;
    *(uint8_t*)0x7fff001fee11 = t428;
    *(uint64_t*)0x7fff001fee10 = v5099;

    // 0x1809c743e: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t429;
    *(uint8_t*)0x7fff001fecbe = t430;
    *(uint8_t*)0x7fff001fecbd = t431;
    *(uint8_t*)0x7fff001fecbc = t432;
    *(uint8_t*)0x7fff001fecbb = t433;
    *(uint8_t*)0x7fff001fecba = t434;
    *(uint8_t*)0x7fff001fecb9 = t435;
    *(uint64_t*)0x7fff001fecb8 = v5112;

    // 0x1809c744d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t436;
    *(uint8_t*)0x7fff001fecb6 = t437;
    *(uint8_t*)0x7fff001fecb5 = t438;
    *(uint8_t*)0x7fff001fecb4 = t439;
    *(uint8_t*)0x7fff001fecb3 = t440;
    *(uint8_t*)0x7fff001fecb2 = t441;
    *(uint8_t*)0x7fff001fecb1 = t442;
    *(uint64_t*)0x7fff001fecb0 = v5125;

    // 0x1809c745c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v5138;

    // 0x1809c746b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t443;
    *(uint8_t*)0x7fff001fecce = t444;
    *(uint8_t*)0x7fff001feccd = t445;
    *(uint8_t*)0x7fff001feccc = t446;
    *(uint8_t*)0x7fff001feccb = t447;
    *(uint8_t*)0x7fff001fecca = t448;
    *(uint8_t*)0x7fff001fecc9 = t449;
    *(uint64_t*)0x7fff001fecc8 = v5151;

    // 0x1809c747a: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t450;
    *(uint8_t*)0x7fff001fec9e = t451;
    *(uint8_t*)0x7fff001fec9d = t452;
    *(uint8_t*)0x7fff001fec9c = t453;
    *(uint8_t*)0x7fff001fec9b = t454;
    *(uint8_t*)0x7fff001fec9a = t455;
    *(uint8_t*)0x7fff001fec99 = t456;
    *(uint64_t*)0x7fff001fec98 = v5164;

    // 0x1809c7494: movzx eax, sil
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x1809c74a5: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t459;
    *(uint8_t*)0x7fff001fecfe = t460;
    *(uint8_t*)0x7fff001fecfd = t461;
    *(uint8_t*)0x7fff001fecfc = t462;
    *(uint8_t*)0x7fff001fecfb = t463;
    *(uint8_t*)0x7fff001fecfa = t464;
    *(uint8_t*)0x7fff001fecf9 = t465;
    *(uint64_t*)0x7fff001fecf8 = v5211;

    // 0x1809c74f3: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5321;

    // 0x1809c7511: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5252;

    // 0x1809c7524: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5385;

    // 0x1809c7541: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c755f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c756f: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x3ba68be2;

    // 0x1809c7581: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x5898d524;

    // 0x1809c758a: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c7599: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1809c759f: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0xfeffd7f8;

    // 0x1809c75d8: mov dword ptr [rbp - 0xc4], ebx
    *(uint8_t*)0x7fff001fed6f = 0x68;
    *(uint8_t*)0x7fff001fed6e = 0xa5;
    *(uint8_t*)0x7fff001fed6d = 0x1e;
    *(uint8_t*)0x7fff001fed6c = 0x45;
    *(uint32_t*)0x7fff001fed6c = 0x68a51e45;

    // 0x1809c75e1: mov dword ptr [rbp - 0xbc], r13d
    *(uint8_t*)0x7fff001fed77 = 0x50;
    *(uint8_t*)0x7fff001fed76 = 0xd6;
    *(uint8_t*)0x7fff001fed75 = 0xea;
    *(uint8_t*)0x7fff001fed74 = 0xc2;
    *(uint32_t*)0x7fff001fed74 = 0x50d6eac2;

    // 0x1809c75eb: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x94;
    *(uint8_t*)0x7fff001fed71 = 0xd2;
    *(uint8_t*)0x7fff001fed70 = 0x38;
    *(uint32_t*)0x7fff001fed70 = 0x94d238;

    // 0x1809c75ff: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5732;

    // 0x1809c761e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c7623: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c7661: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c766b: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c7677: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c768e: cmp r8d, 0x6831cc7d
    *(bytes<0>*)<sym> = 0xe8a51e45;

    // 0x1809c7698: cmp dword ptr [rbp - 0x60], 0x175ae1bb
    *(bytes<0>*)<sym> = 0xe8a51e45;

    // 0x1809c76ad: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x2fbde776;

    // 0x1809c76b8: cmp dword ptr [rbp - 0xc0], r8d
    *(bytes<0>*)<sym> = 0xafbde776;

    // 0x1809c76e1: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xf176f5d5;

    // 0x1809c773a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xeb;
    *(uint8_t*)0x7fff001fedd6 = 0xfa;
    *(uint8_t*)0x7fff001fedd5 = 0x30;
    *(uint8_t*)0x7fff001fedd4 = 0xe7;
    *(uint8_t*)0x7fff001fedd3 = 0x77;
    *(uint8_t*)0x7fff001fedd2 = 0x2e;
    *(uint8_t*)0x7fff001fedd1 = 0x64;
    *(uint64_t*)0x7fff001fedd0 = v6142;

    // 0x1809c774f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb0948a2d258845df;

    // 0x1809c78c7: mov qword ptr [r11 + rcx], r10
    *(uint8_t*)0xf7 = 0xeb;
    *(uint8_t*)0xf6 = 0xfa;
    *(uint8_t*)0xf5 = 0x30;
    *(uint8_t*)0xf4 = 0xe7;
    *(uint8_t*)0xf3 = 0x77;
    *(uint8_t*)0xf2 = 0x2e;
    *(uint8_t*)0xf1 = 0x64;
    *(uint64_t*)0xf0 = v6150;

    // 0x1809c78df: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1646ab5dba352149;

    // 0x1809c78ec: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6621;

    // 0x1809c790e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6663;

    // 0x1809c792e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6684;

    // 0x1809c7a24: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x39;
    *(uint8_t*)0x7fff001fedf6 = 0x82;
    *(uint8_t*)0x7fff001fedf5 = 0x94;
    *(uint8_t*)0x7fff001fedf4 = 0xe5;
    *(uint8_t*)0x7fff001fedf3 = 0xec;
    *(uint8_t*)0x7fff001fedf2 = 0x8;
    *(uint8_t*)0x7fff001fedf1 = 0x87;
    *(uint64_t*)0x7fff001fedf0 = v6965;

    // 0x1809c7a90: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x3b;
    *(uint8_t*)0x7fff001fed9e = 0xf0;
    *(uint8_t*)0x7fff001fed9d = 0x87;
    *(uint8_t*)0x7fff001fed9c = 0xc9;
    *(uint8_t*)0x7fff001fed9b = 0x9c;
    *(uint8_t*)0x7fff001fed9a = 0x66;
    *(uint8_t*)0x7fff001fed99 = 0x45;
    *(uint64_t*)0x7fff001fed98 = v7089;

    // 0x1809c7aa5: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6678;

    // 0x1809c7aeb: movzx ecx, dl
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x1809c7aee: and ecx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x1809c7b9f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7140;

    // 0x1809c7baa: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t469;
    *(uint8_t*)0x7fff001fed8e = t470;
    *(uint8_t*)0x7fff001fed8d = t471;
    *(uint8_t*)0x7fff001fed8c = t472;
    *(uint8_t*)0x7fff001fed8b = t473;
    *(uint8_t*)0x7fff001fed8a = t474;
    *(uint8_t*)0x7fff001fed89 = t475;
    *(uint64_t*)0x7fff001fed88 = v7391;

    // 0x1809c7c07: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t476;
    *(uint8_t*)0x7fff001feda6 = t477;
    *(uint8_t*)0x7fff001feda5 = t478;
    *(uint8_t*)0x7fff001feda4 = t479;
    *(uint8_t*)0x7fff001feda3 = t480;
    *(uint8_t*)0x7fff001feda2 = t481;
    *(uint8_t*)0x7fff001feda1 = t482;
    *(uint64_t*)0x7fff001feda0 = v7511;

    // 0x1809c7c5b: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t483;
    *(uint8_t*)0x7fff001fedbe = t484;
    *(uint8_t*)0x7fff001fedbd = t485;
    *(uint8_t*)0x7fff001fedbc = t486;
    *(uint8_t*)0x7fff001fedbb = t487;
    *(uint8_t*)0x7fff001fedba = t488;
    *(uint8_t*)0x7fff001fedb9 = t489;
    *(uint64_t*)0x7fff001fedb8 = v7594;

    // 0x1809c7cac: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1809c7cae: and ecx, r15d
    *(bytes<0>*)<sym> = t491;

    // 0x1809c7cb1: add ecx, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1809c7cb3: lea r8d, [rdx + r15]
    *(bytes<0>*)<sym> = t493;

    // 0x1809c7cbd: sub r8d, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x1809c7ccb: and ecx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x1809c7cd1: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t496;
    *(uint8_t*)0x7fff001fedae = t497;
    *(uint8_t*)0x7fff001fedad = t498;
    *(uint8_t*)0x7fff001fedac = t499;
    *(uint8_t*)0x7fff001fedab = t500;
    *(uint8_t*)0x7fff001fedaa = t501;
    *(uint8_t*)0x7fff001feda9 = t502;
    *(uint64_t*)0x7fff001feda8 = v7759;

    // 0x1809c7ce2: and eax, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x1809c7ce4: and r8d, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x1809c7cf8: lea r9d, [rdx + rsi]
    *(bytes<0>*)<sym> = t505;

    // 0x1809c7d06: cmp edi, eax
    *(bytes<0>*)<sym> = t506;

    // 0x1809c7d0d: cmp r8d, eax
    *(bytes<0>*)<sym> = t507;

    // 0x1809c7d14: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t508;

    // 0x1809c7d17: add r9d, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x1809c7d1d: sub r9d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x1809c7d20: sub r9d, edi
    *(bytes<0>*)<sym> = t511;

    // 0x1809c7d34: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t512;
    *(uint8_t*)0x7fff001fedfe = t513;
    *(uint8_t*)0x7fff001fedfd = t514;
    *(uint8_t*)0x7fff001fedfc = t515;
    *(uint8_t*)0x7fff001fedfb = t516;
    *(uint8_t*)0x7fff001fedfa = t517;
    *(uint8_t*)0x7fff001fedf9 = t518;
    *(uint64_t*)0x7fff001fedf8 = v7816;

    // 0x1809c7d3f: and edi, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1809c7d41: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t520;
    *(uint8_t*)0x7fff001fee06 = t521;
    *(uint8_t*)0x7fff001fee05 = t522;
    *(uint8_t*)0x7fff001fee04 = t523;
    *(uint8_t*)0x7fff001fee03 = t524;
    *(uint8_t*)0x7fff001fee02 = t525;
    *(uint8_t*)0x7fff001fee01 = t526;
    *(uint64_t*)0x7fff001fee00 = v7953;

    // 0x1809c7d45: and r10d, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x1809c7d48: and r13d, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x1809c7d56: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t529;
    *(uint8_t*)0x7fff001fedc6 = t530;
    *(uint8_t*)0x7fff001fedc5 = t531;
    *(uint8_t*)0x7fff001fedc4 = t532;
    *(uint8_t*)0x7fff001fedc3 = t533;
    *(uint8_t*)0x7fff001fedc2 = t534;
    *(uint8_t*)0x7fff001fedc1 = t535;
    *(uint64_t*)0x7fff001fedc0 = v7996;

    // 0x1809c7d5a: add eax, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x1809c7d63: cmp esi, r10d
    *(bytes<0>*)<sym> = t537;

    // 0x1809c7d6a: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = t538;

    // 0x1809c7d6d: add edx, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x1809c7d72: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t540;

    // 0x1809c7d7c: mov edi, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x1809c7d7f: and edi, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x1809c7d81: or edi, r12d
    *(bytes<0>*)<sym> = t543;

    // 0x1809c7d86: cmp r13d, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x1809c7d8d: mov edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t508;

    // 0x1809c7d90: add ecx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x1809c7d92: neg ecx
    *(bytes<0>*)<sym> = t546;

    // 0x1809c7d97: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t547;

    // 0x1809c7dae: mov r8d, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x1809c7db1: and r8d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x1809c7db4: or r8d, esi
    *(bytes<0>*)<sym> = t550;

    // 0x1809c7db7: add eax, edi
    *(bytes<0>*)<sym> = t551;

    // 0x1809c7dbb: sub eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t552;

    // 0x1809c7dbe: sub eax, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x1809c7de4: xor ecx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1809c7dfb: and ebx, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x1809c7dfd: and r14d, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x1809c7e00: cmp r15d, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x1809c7e0d: add edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t558;

    // 0x1809c7e10: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t559;

    // 0x1809c7e20: cmp r14d, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x1809c7e2d: add r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t561;

    // 0x1809c7e31: neg r8d
    *(bytes<0>*)<sym> = t562;

    // 0x1809c7e34: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t563;

    // 0x1809c7e45: movzx eax, cl
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x1809c7e9c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t566;
    *(uint8_t*)0x7fff001fee16 = t567;
    *(uint8_t*)0x7fff001fee15 = t568;
    *(uint8_t*)0x7fff001fee14 = t569;
    *(uint8_t*)0x7fff001fee13 = t570;
    *(uint8_t*)0x7fff001fee12 = t571;
    *(uint8_t*)0x7fff001fee11 = t572;
    *(uint64_t*)0x7fff001fee10 = v8551;

    // 0x1809c7fa9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t573;
    *(uint8_t*)0x7fff001fee26 = t574;
    *(uint8_t*)0x7fff001fee25 = t575;
    *(uint8_t*)0x7fff001fee24 = t576;
    *(uint8_t*)0x7fff001fee23 = t577;
    *(uint8_t*)0x7fff001fee22 = t578;
    *(uint8_t*)0x7fff001fee21 = t579;
    *(uint64_t*)0x7fff001fee20 = v8853;

    // 0x1809c8067: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c807d: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c80ca: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x7;

    // 0x1809c80d1: cmp esi, edx
    *(bytes<0>*)<sym> = 0x7fffffff;

    // 0x1809c80ea: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1809c80fb: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x3b;
    *(uint8_t*)0x7fff001fee46 = 0xf0;
    *(uint8_t*)0x7fff001fee45 = 0x87;
    *(uint8_t*)0x7fff001fee44 = 0xc9;
    *(uint8_t*)0x7fff001fee43 = 0x9c;
    *(uint8_t*)0x7fff001fee42 = 0x66;
    *(uint8_t*)0x7fff001fee41 = 0x45;
    *(uint64_t*)0x7fff001fee40 = v9329;

    // 0x1809c8106: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v9342;

    // 0x1809c8112: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t587;
    *(uint8_t*)0x7fff001fee7e = t588;
    *(uint8_t*)0x7fff001fee7d = t589;
    *(uint8_t*)0x7fff001fee7c = t590;
    *(uint8_t*)0x7fff001fee7b = t591;
    *(uint8_t*)0x7fff001fee7a = t592;
    *(uint8_t*)0x7fff001fee79 = t593;
    *(uint64_t*)0x7fff001fee78 = v9355;

    // 0x1809c811e: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t594;
    *(uint8_t*)0x7fff001feebe = t595;
    *(uint8_t*)0x7fff001feebd = t596;
    *(uint8_t*)0x7fff001feebc = t597;
    *(uint8_t*)0x7fff001feebb = t598;
    *(uint8_t*)0x7fff001feeba = t599;
    *(uint8_t*)0x7fff001feeb9 = t600;
    *(uint64_t*)0x7fff001feeb8 = v9368;

    // 0x1809c8127: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t601;
    *(uint8_t*)0x7fff001feec6 = t602;
    *(uint8_t*)0x7fff001feec5 = t603;
    *(uint8_t*)0x7fff001feec4 = t604;
    *(uint8_t*)0x7fff001feec3 = t605;
    *(uint8_t*)0x7fff001feec2 = t606;
    *(uint8_t*)0x7fff001feec1 = t607;
    *(uint64_t*)0x7fff001feec0 = v9381;

    // 0x1809c812f: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x34;
    *(uint8_t*)0x7fff001feee6 = 0x18;
    *(uint8_t*)0x7fff001feee5 = 0xe6;
    *(uint8_t*)0x7fff001feee4 = 0x3e;
    *(uint8_t*)0x7fff001feee3 = 0xa4;
    *(uint8_t*)0x7fff001feee2 = 0xc1;
    *(uint8_t*)0x7fff001feee1 = 0x14;
    *(uint64_t*)0x7fff001feee0 = v8644;

    // 0x1809c8137: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0xbb;
    *(uint8_t*)0x7fff001feefe = 0x97;
    *(uint8_t*)0x7fff001feefd = 0x14;
    *(uint8_t*)0x7fff001feefc = 0x38;
    *(uint8_t*)0x7fff001feefb = 0x1c;
    *(uint8_t*)0x7fff001feefa = 0xf2;
    *(uint8_t*)0x7fff001feef9 = 0x49;
    *(uint64_t*)0x7fff001feef8 = v8778;

    // 0x1809c8146: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t608;
    *(uint8_t*)0x7fff001fef0e = t609;
    *(uint8_t*)0x7fff001fef0d = t610;
    *(uint8_t*)0x7fff001fef0c = t611;
    *(uint8_t*)0x7fff001fef0b = t612;
    *(uint8_t*)0x7fff001fef0a = t613;
    *(uint8_t*)0x7fff001fef09 = t614;
    *(uint64_t*)0x7fff001fef08 = v9416;

    // 0x1809c8155: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t615;
    *(uint8_t*)0x7fff001fef36 = t616;
    *(uint8_t*)0x7fff001fef35 = t617;
    *(uint8_t*)0x7fff001fef34 = t618;
    *(uint8_t*)0x7fff001fef33 = t619;
    *(uint8_t*)0x7fff001fef32 = t620;
    *(uint8_t*)0x7fff001fef31 = t621;
    *(uint64_t*)0x7fff001fef30 = v9429;

    // 0x1809c8161: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t622;
    *(uint8_t*)0x7fff001fef3e = t623;
    *(uint8_t*)0x7fff001fef3d = t624;
    *(uint8_t*)0x7fff001fef3c = t625;
    *(uint8_t*)0x7fff001fef3b = t626;
    *(uint8_t*)0x7fff001fef3a = t627;
    *(uint8_t*)0x7fff001fef39 = t628;
    *(uint64_t*)0x7fff001fef38 = v9442;

    // 0x1809c816d: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0xeb;
    *(uint8_t*)0x7fff001fefb6 = 0xfa;
    *(uint8_t*)0x7fff001fefb5 = 0x30;
    *(uint8_t*)0x7fff001fefb4 = 0xe7;
    *(uint8_t*)0x7fff001fefb3 = 0x77;
    *(uint8_t*)0x7fff001fefb2 = 0x2e;
    *(uint8_t*)0x7fff001fefb1 = 0x64;
    *(uint64_t*)0x7fff001fefb0 = v9055;

    // 0x1809c819e: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9513;

    // 0x1809c81ee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9584;

    // 0x180404cb9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x180404cbe;

    // 0x180404cc6: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x180404ccb;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = 0x34;
    *(uint8_t*)0x7fff001feff6 = 0x18;
    *(uint8_t*)0x7fff001feff5 = 0xe6;
    *(uint8_t*)0x7fff001feff4 = 0x3e;
    *(uint8_t*)0x7fff001feff3 = 0xa4;
    *(uint8_t*)0x7fff001feff2 = 0xc1;
    *(uint8_t*)0x7fff001feff1 = 0x14;
    *(uint64_t*)0x7fff001feff0 = v9863;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = 0xbb;
    *(uint8_t*)0x7fff001fefee = 0x97;
    *(uint8_t*)0x7fff001fefed = 0x14;
    *(uint8_t*)0x7fff001fefec = 0x38;
    *(uint8_t*)0x7fff001fefeb = 0x1c;
    *(uint8_t*)0x7fff001fefea = 0xf2;
    *(uint8_t*)0x7fff001fefe9 = 0x49;
    *(uint64_t*)0x7fff001fefe8 = v9867;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t629;
    *(uint8_t*)0x7fff001fefe6 = t630;
    *(uint8_t*)0x7fff001fefe5 = t631;
    *(uint8_t*)0x7fff001fefe4 = t632;
    *(uint8_t*)0x7fff001fefe3 = t633;
    *(uint8_t*)0x7fff001fefe2 = t634;
    *(uint8_t*)0x7fff001fefe1 = t635;
    *(uint64_t*)0x7fff001fefe0 = v9883;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t636;
    *(uint8_t*)0x7fff001fefde = t637;
    *(uint8_t*)0x7fff001fefdd = t638;
    *(uint8_t*)0x7fff001fefdc = t639;
    *(uint8_t*)0x7fff001fefdb = t640;
    *(uint8_t*)0x7fff001fefda = t641;
    *(uint8_t*)0x7fff001fefd9 = t642;
    *(uint64_t*)0x7fff001fefd8 = v9841;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t643;
    *(uint8_t*)0x7fff001fefd6 = t644;
    *(uint8_t*)0x7fff001fefd5 = t645;
    *(uint8_t*)0x7fff001fefd4 = t646;
    *(uint8_t*)0x7fff001fefd3 = t647;
    *(uint8_t*)0x7fff001fefd2 = t648;
    *(uint8_t*)0x7fff001fefd1 = t649;
    *(uint64_t*)0x7fff001fefd0 = v9875;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x8d302f593a2b24d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x8d302f593a2b24d3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x8d302f593a2b24d5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x8d302f593a2b24d7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x8d302f593a2b24d9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x8d302f593a2b24db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x8d302f593a2b24dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x8d302f593a2b24df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x8d302f593a2b24e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x8d302f593a2b24e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x8d302f593a2b24e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x8d302f593a2b24e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x8d302f593a2b24e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x8d302f593a2b24eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x8d302f593a2b24ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x8d302f593a2b24ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x8d302f593a2b24f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x8d302f593a2b24f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x8d302f593a2b24f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x8d302f593a2b24f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x8d302f593a2b24f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x8d302f593a2b24fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x8d302f593a2b24fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x8d302f593a2b24ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x8d302f593a2b2501: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x8d302f593a2b2503: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x8d302f593a2b2505: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x8d302f593a2b2507: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x8d302f593a2b2509: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x8d302f593a2b250b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x8d302f593a2b250d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x8d302f593a2b250f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x8d302f593a2b2511: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x8d302f593a2b2513: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x8d302f593a2b2515: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x8d302f593a2b2517: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x8d302f593a2b2519: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x8d302f593a2b251b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x8d302f593a2b251d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x8d302f593a2b251f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x8d302f593a2b2521: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;
```

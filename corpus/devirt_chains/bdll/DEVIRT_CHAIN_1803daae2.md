# Devirtualized pseudocode — chain bdll_1803daae2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803daae2` |
| seed | `0x21e0585bf058ed87` |
| insns_emulated | `3875` |
| expected_insns | `1201` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd6de` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1156 |
| raw mem_writes | 6579 |
| stmts after lifting | 2695 |
| constant-only writes before fold | 1407 |
| constant-only writes after fold  | 1407 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 745 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd6e0
```

## CSE common sub-expressions

```
    t1 = (v3512 + v3562)
    t2 = (v3679 - v3458)
    t3 = (v3681 - v3659)
    t4 = (v3708 + v3700)
    t5 = (v3659 + v3458)
    t6 = (v3733 + v3729)
    t7 = zext<?>(v3776)
    t8 = zext<?>(v3779)
    t9 = zext<?>(v3796)
   t10 = zext<?>(v3799)
   t11 = (v3818 >> 0x15)
   t12 = zext<?>(v3829)
   t13 = zext<?>(v3843)
   t14 = concat(0x0, ((v3867 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3875)
   t16 = zext<?>(v3878)
   t17 = (v3881 << 0x15)
   t18 = (v3800 | v3883)
   t19 = (v3897 >> 0x2a)
   t20 = zext<?>(v3919)
   t21 = zext<?>(v3922)
   t22 = concat(0x0, ((v3949 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3953)
   t24 = zext<?>(v3956)
   t25 = zext<?>(v3964)
   t26 = concat(0x0, ((v3979 == 0) ? 0x1 : 0x0))
   t27 = zext<?>(v3983)
   t28 = zext<?>(v3991)
   t29 = zext<?>(v4000)
   t30 = (v4003 << 0x2a)
   t31 = (v3890 & v4012)
   t32 = (v4014 | v4005)
   t33 = concat(0x0, (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0))))
   t35 = (v4042 >> 0x3f)
   t36 = zext<?>(v4051)
   t37 = concat(0x0, ((v4064 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, (((v4064 == 1) ? 0x1 : 0x0) & (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0)))))
   t39 = zext<?>(v4075)
   t40 = concat(extract<63:8>(v4076), ((v4083 == 0) ? 0x1 : 0x0))
   t41 = concat(extract<63:8>(v4076), (((v4083 == 0) ? 0x1 : 0x0) | (((v4064 == 1) ? 0x1 : 0x0) & (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0))))))
   t42 = concat(extract<63:8>(v4076), ((((v4083 == 0) ? 0x1 : 0x0) | (((v4064 == 1) ? 0x1 : 0x0) & (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0))))) ^ extract<7:0>(v4051)))
   t43 = zext<?>(v4102)
   t44 = (v4103 << 0x3f)
   t45 = ((extract<0:0>((v4021 >> 0x3f)) == 0) ? v4021 : (v4021 & (v4021 - 0x8000000000000000)))
   t46 = (v4113 - v4115)
   t47 = (v4117 + v4105)
   t48 = (v4404 - v4384)
   t49 = (v4427 + v4406)
   t50 = (v4442 + v4434)
   t51 = (v4458 + v4384)
   t52 = zext<?>(v4470)
   t53 = zext<?>(v4473)
   t54 = concat(0x0, (((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4500)
   t56 = zext<?>(v4509)
   t57 = (v4510 << 0x15)
   t58 = (v4474 | v4520)
   t59 = zext<?>(v4534)
   t60 = concat(extract<63:8>(v4535), (((~(v4544) & ~(v4548)) == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) | (((~(v4544) & ~(v4548)) == 1) ? 0x1 : 0x0)))
   t62 = zext<?>(v4560)
   t63 = zext<?>(v4563)
   t64 = zext<?>(v4572)
   t65 = (v4573 << 0x2a)
   t66 = (v4527 & v4590)
   t67 = (v4592 | v4583)
   t68 = zext<?>(v4606)
   t69 = concat(0xffff8000ffe012, (((~(v4616) & ~(v4620)) == 1) ? 0x1 : 0x0))
   t70 = concat(extract<63:8>(v4561), (v4559 | (((~(v4616) & ~(v4620)) == 1) ? 0x1 : 0x0)))
   t71 = concat(extract<63:8>(v4561), ((v4559 | (((~(v4616) & ~(v4620)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4051)))
   t72 = zext<?>(v4662)
   t73 = (v4663 << 0x3f)
   t74 = ((extract<0:0>((v4599 >> 0x3f)) == 0) ? v4599 : (v4599 & (v4599 - 0x8000000000000000)))
   t75 = (v4673 - v4462)
   t76 = (v4675 + v4665)
   t77 = (v4837 - v4462)
   t78 = (v4925 - v4918)
   t79 = (v4935 + v4927)
   t80 = (v4918 + v3820)
   t81 = (v4949 + v4945)
   t82 = (v5110 + v4406)
   t83 = (v5165 + v5117)
   t84 = (v5403 - v5405)
   t85 = (v5407 - v5399)
   t86 = (v5399 + v5544)
   t87 = (v6311 ^ v6307)
   t88 = (v6313 * v6307)
   t89 = (v6324 >> 0x3c)
   t90 = (v6333 >> 0x20)
   t91 = (v6335 >> (zext<64>(extract<7:0>(v6326)) & 0x3f))
   t92 = (v6342 ^ v6320)
   t93 = (v6361 * v6307)
   t94 = (v6374 ^ v6372)
   t95 = (v6376 * v6372)
   t96 = (v6387 >> 0x3c)
   t97 = (v6396 >> 0x20)
   t98 = (v6398 >> (zext<64>(extract<7:0>(v6389)) & 0x3f))
   t99 = (v6405 ^ v6383)
  t100 = (v6412 * v6372)
  t101 = (v6419 ^ v6368)
  t102 = (v6430 ^ v6423)
  t103 = (v6441 ^ v6439)
  t104 = (v6443 * v6439)
  t105 = (v6454 >> 0x3c)
  t106 = (v6463 >> 0x20)
  t107 = (v6465 >> (zext<64>(extract<7:0>(v6456)) & 0x3f))
  t108 = (v6472 ^ v6450)
  t109 = (v6479 * v6439)
  t110 = (v6486 ^ v6368)
  t111 = (v6497 ^ v6490)
  t112 = (v6499 | v6432)
  t113 = concat(extract<63:8>(v6432), ((v6515 == 1) ? 0x1 : 0x0))
  t114 = (v6521 ^ v6519)
  t115 = (v6523 * v6519)
  t116 = (v6534 >> 0x3c)
  t117 = (v6543 >> 0x20)
  t118 = (v6545 >> (zext<64>(extract<7:0>(v6536)) & 0x3f))
  t119 = concat(extract<63:8>(v6432), (((v6515 == 1) ? 0x1 : 0x0) & 0x1))
  t120 = (v6552 ^ v6530)
  t121 = (v6566 * v6519)
  t122 = (v6573 ^ v6368)
  t123 = concat(0x0, ((v6599 == 1) ? 0x1 : 0x0))
  t124 = (v6607 ^ v6605)
  t125 = (v6609 * v6605)
  t126 = (v6620 >> 0x3c)
  t127 = (v6629 >> 0x20)
  t128 = (v6631 >> (zext<64>(extract<7:0>(v6622)) & 0x3f))
  t129 = zext<?>(v6646)
  t130 = zext<?>(v6649)
  t131 = (v6638 ^ v6616)
  t132 = (v6668 * v6605)
  t133 = (v6675 ^ v6368)
  t134 = (v6699 - v5799)
  t135 = (v6718 - v6506)
  t136 = (v6745 + v6737)
  t137 = (v6747 * v6650)
  t138 = (v6772 + v6755)
  t139 = (v6788 - v6780)
  t140 = (v6802 ^ v6798)
  t141 = (v6804 * v6798)
  t142 = (v6815 >> 0x3c)
  t143 = (v6824 >> 0x20)
  t144 = (v6826 >> (zext<64>(extract<7:0>(v6817)) & 0x3f))
  t145 = (v6842 ^ v6840)
  t146 = (v6846 * v6840)
  t147 = (v6857 >> 0x3c)
  t148 = (v6866 >> 0x20)
  t149 = (v6868 >> (zext<64>(extract<7:0>(v6859)) & 0x3f))
  t150 = (v6833 ^ v6811)
  t151 = (v6882 * v6798)
  t152 = (v6875 ^ v6853)
  t153 = (v6893 * v6840)
  t154 = (v6900 ^ v6889)
  t155 = concat(extract<63:8>(v6800), ((v6947 == 1) ? 0x1 : 0x0))
  t156 = (v6957 ^ v6955)
  t157 = (v6959 * v6955)
  t158 = (v6970 >> 0x3c)
  t159 = (v6979 >> 0x20)
  t160 = (v6981 >> (zext<64>(extract<7:0>(v6972)) & 0x3f))
  t161 = (v6988 ^ v6966)
  t162 = (v6995 * v6955)
  t163 = (v7002 ^ v6889)
  t164 = concat(extract<63:8>(v6577), ((v7021 == 1) ? 0x1 : 0x0))
  t165 = (v7031 ^ v7029)
  t166 = (v7033 * v7029)
  t167 = (v7044 >> 0x3c)
  t168 = (v7053 >> 0x20)
  t169 = (v7055 >> (zext<64>(extract<7:0>(v7046)) & 0x3f))
  t170 = (v7062 ^ v7040)
  t171 = (v7069 * v7029)
  t172 = (v7076 ^ v6889)
  t173 = concat(extract<63:8>(v7080), ((v7095 == 1) ? 0x1 : 0x0))
  t174 = (v7105 ^ v7103)
  t175 = (v7107 * v7103)
  t176 = (v7118 >> 0x3c)
  t177 = (v7127 >> 0x20)
  t178 = (v7129 >> (zext<64>(extract<7:0>(v7120)) & 0x3f))
  t179 = (v7136 ^ v7114)
  t180 = (v7143 * v7103)
  t181 = (v7150 ^ v6889)
  t182 = (v7163 - v5799)
  t183 = (v7171 - v6506)
  t184 = (v7179 - v6755)
  t185 = (v7187 - v6928)
  t186 = (v7203 + v7195)
  t187 = (v7221 + v6755)
  t188 = (v7229 + v6928)
  t189 = (v7245 + v7237)
  t190 = concat(extract<63:8>(v6577), (((v7021 == 1) ? 0x1 : 0x0) & ((v6947 == 1) ? 0x1 : 0x0)))
  t191 = concat(extract<63:8>(v6577), ((((v7021 == 1) ? 0x1 : 0x0) & ((v6947 == 1) ? 0x1 : 0x0)) & ((v7095 == 1) ? 0x1 : 0x0)))
  t192 = zext<?>(v7270)
  t193 = zext<?>(v7273)
  t194 = (v7205 * v7274)
  t195 = (v7247 + v7292)
  t196 = (v7317 - v7319)
  t197 = (v7274 | v6915)
  t198 = (v7336 | v7338)
  t199 = (v7362 | v7340)
  t200 = (v7369 | v7376)
  t201 = (v7378 * v7321)
  t202 = (v7385 + v7319)
  t203 = (v7423 - v7421)
  t204 = -(v7446)
  t205 = (v7446 + v7458)
  t206 = (v7425 - v7470)
  t207 = (v7486 - v7470)
  t208 = -(v7470)
  t209 = (v7462 + v7504)
  t210 = (v7478 - v7504)
  t211 = (v7488 - v7421)
  t212 = (v7524 - v7504)
  t213 = (v7516 * v7338)
  t214 = (v7508 + v7540)
  t215 = (v7532 - v7540)
  t216 = (v7552 * v7329)
  t217 = (v7564 + v7544)
  t218 = (v7701 - v7694)
  t219 = (v7711 + v7703)
  t220 = (v7761 * v7713)
  t221 = (v7781 - v7768)
  t222 = (v7797 + v7789)
  t223 = (v7768 + v7694)
  t224 = (v7815 + v7807)
  t225 = (v7799 * v7329)
  t226 = (v7817 + v7825)
  t227 = (v7875 | v7868)
  t228 = (v7877 | v7884)
  t229 = (v7886 * v3581)
  t230 = (v7893 + v7899)
  t231 = (v7961 * v7953)
  t232 = (v7995 * v7329)
  t233 = (v8003 + v7993)
  t234 = (v8028 + v8026)
  t235 = (v7868 | v7884)
  t236 = (v8038 * v8030)
  t237 = (v8026 - v8047)
  t238 = (v8047 + v7899)
  t239 = (v8059 * v7329)
  t240 = (v8067 + v8075)
  t241 = concat(0x0, ((v7021 == 1) ? 0x1 : 0x0))
  t242 = concat(0x0, (((v7021 == 1) ? 0x1 : 0x0) & ((v7095 == 1) ? 0x1 : 0x0)))
  t243 = concat(0x0, ((((v7021 == 1) ? 0x1 : 0x0) & ((v7095 == 1) ? 0x1 : 0x0)) & ((v6947 == 1) ? 0x1 : 0x0)))
  t244 = zext<?>(v8202)
  t245 = zext<?>(v8205)
  t246 = (v8337 * v8108)
  t247 = (v8347 + v8327)
  t248 = (v8359 - v8351)
  t249 = (v8369 + v8351)
  t250 = (v8361 * v8379)
  t251 = (v8371 + v8381)
  t252 = (v8434 * v8345)
  t253 = (v8442 + v8424)
  t254 = (v8454 - v8446)
  t255 = (v8464 + v8446)
  t256 = (v8456 * v8379)
  t257 = (v8466 + v8474)
  t258 = (v8555 - v8539)
  t259 = (v8557 - v8551)
  t260 = (v8575 + v8573)
  t261 = (v7154 - v8539)
  t262 = (v8577 * v8345)
  t263 = (v8585 - v8551)
  t264 = (v8597 - v8593)
  t265 = (v8613 + v8605)
  t266 = (v8631 + v8593)
  t267 = (v8647 + v8639)
  t268 = (v8615 * v8379)
  t269 = (v8649 + v8657)
  t270 = (v8809 * v8345)
  t271 = (v8799 - v8817)
  t272 = (v8829 + v8821)
  t273 = (v8821 - v8839)
  t274 = (v8851 + v8843)
  t275 = (v8853 * v8379)
  t276 = (v8881 + v8817)
  t277 = (v8889 + v8839)
  t278 = (v8897 + v8861)
  t279 = (v8905 + v7296)
  t280 = (v8921 + v8913)
  t281 = (v9123 * v9121)
  t282 = (v9129 >> 0x20)
  t283 = (v9138 >> 0x3c)
  t284 = (v9131 >> (zext<64>(extract<7:0>(v9140)) & 0x3f))
  t285 = (v9147 ^ v9125)
  t286 = (v9154 * v9121)
  t287 = (v9161 ^ v9119)
  t288 = (v9172 * v9165)
  t289 = -(v9174)
  t290 = (v9190 * v9165)
  t291 = -(v9192)
  t292 = (v9208 * v9165)
  t293 = -(v9210)
  t294 = (v9226 * v9165)
  t295 = -(v9228)
  t296 = (v9244 * v9165)
  t297 = (v9250 ^ v9119)
  t298 = (v9252 ^ v9246)
  t299 = (v9266 * v9165)
  t300 = (v9272 - v9268)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2247)
  t358 = extract<55:48>(v2247)
  t359 = extract<47:40>(v2247)
  t360 = extract<39:32>(v2247)
  t361 = extract<31:24>(v2247)
  t362 = extract<23:16>(v2247)
  t363 = extract<15:8>(v2247)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v3354)
  t386 = extract<55:48>(v3354)
  t387 = extract<47:40>(v3354)
  t388 = extract<39:32>(v3354)
  t389 = extract<31:24>(v3354)
  t390 = extract<23:16>(v3354)
  t391 = extract<15:8>(v3354)
  t392 = extract<63:56>(v3367)
  t393 = extract<55:48>(v3367)
  t394 = extract<47:40>(v3367)
  t395 = extract<39:32>(v3367)
  t396 = extract<31:24>(v3367)
  t397 = extract<23:16>(v3367)
  t398 = extract<15:8>(v3367)
  t399 = extract<63:56>(v3380)
  t400 = extract<55:48>(v3380)
  t401 = extract<47:40>(v3380)
  t402 = extract<39:32>(v3380)
  t403 = extract<31:24>(v3380)
  t404 = extract<23:16>(v3380)
  t405 = extract<15:8>(v3380)
  t406 = extract<63:56>(v3393)
  t407 = extract<55:48>(v3393)
  t408 = extract<47:40>(v3393)
  t409 = extract<39:32>(v3393)
  t410 = extract<31:24>(v3393)
  t411 = extract<23:16>(v3393)
  t412 = extract<15:8>(v3393)
  t413 = extract<63:56>(v3406)
  t414 = extract<55:48>(v3406)
  t415 = extract<47:40>(v3406)
  t416 = extract<39:32>(v3406)
  t417 = extract<31:24>(v3406)
  t418 = extract<23:16>(v3406)
  t419 = extract<15:8>(v3406)
  t420 = extract<63:56>(v3432)
  t421 = extract<55:48>(v3432)
  t422 = extract<47:40>(v3432)
  t423 = extract<39:32>(v3432)
  t424 = extract<31:24>(v3432)
  t425 = extract<23:16>(v3432)
  t426 = extract<15:8>(v3432)
  t427 = extract<63:56>(v3445)
  t428 = extract<55:48>(v3445)
  t429 = extract<47:40>(v3445)
  t430 = extract<39:32>(v3445)
  t431 = extract<31:24>(v3445)
  t432 = extract<23:16>(v3445)
  t433 = extract<15:8>(v3445)
  t434 = extract<63:56>(v3581)
  t435 = extract<55:48>(v3581)
  t436 = extract<47:40>(v3581)
  t437 = extract<39:32>(v3581)
  t438 = extract<31:24>(v3581)
  t439 = extract<23:16>(v3581)
  t440 = extract<15:8>(v3581)
  t441 = extract<63:56>(v3681)
  t442 = extract<55:48>(v3681)
  t443 = extract<47:40>(v3681)
  t444 = extract<39:32>(v3681)
  t445 = extract<31:24>(v3681)
  t446 = extract<23:16>(v3681)
  t447 = extract<15:8>(v3681)
  t448 = extract<63:56>(v3741)
  t449 = extract<55:48>(v3741)
  t450 = extract<47:40>(v3741)
  t451 = extract<39:32>(v3741)
  t452 = extract<31:24>(v3741)
  t453 = extract<23:16>(v3741)
  t454 = extract<15:8>(v3741)
  t455 = extract<31:0>(v3774)
  t456 = (v3776 & 0x1fffff)
  t457 = extract<31:24>(v3779)
  t458 = extract<23:16>(v3779)
  t459 = extract<15:8>(v3779)
  t460 = extract<31:0>((v3458 + v3794))
  t461 = (v3796 & 0x1fffff)
  t462 = extract<31:0>(v3822)
  t463 = extract<63:56>(v3822)
  t464 = extract<55:48>(v3822)
  t465 = extract<47:40>(v3822)
  t466 = extract<39:32>(v3822)
  t467 = extract<31:24>(v3822)
  t468 = extract<23:16>(v3822)
  t469 = extract<15:8>(v3822)
  t470 = (v3829 & 0x1fffff)
  t471 = extract<31:24>(v3843)
  t472 = extract<23:16>(v3843)
  t473 = extract<15:8>(v3843)
  t474 = (v3799 - 0x1fffb0)
  t475 = extract<31:0>((v3873 + v3822))
  t476 = extract<31:0>((v3876 + v3772))
  t477 = extract<63:56>(v3820)
  t478 = extract<55:48>(v3820)
  t479 = extract<47:40>(v3820)
  t480 = extract<39:32>(v3820)
  t481 = extract<31:24>(v3820)
  t482 = extract<23:16>(v3820)
  t483 = extract<15:8>(v3820)
  t484 = extract<31:0>(v3912)
  t485 = (v3919 & 0x1fffff)
  t486 = extract<31:24>(v3922)
  t487 = extract<23:16>(v3922)
  t488 = extract<15:8>(v3922)
  t489 = (v3875 & 0x1fffff)
  t490 = extract<31:0>(v3951)
  t491 = (v3953 & extract<31:0>(v3873))
  t492 = ~(v3878)
  t493 = (v3964 & 0x1fffff)
  t494 = (v3956 | extract<31:0>(v3981))
  t495 = (v3983 + extract<31:0>(v3912))
  t496 = extract<31:0>((v3992 + v3772))
  t497 = (extract<31:0>(v4044) ^ 0x76541fb3)
  t498 = (v3991 & 0x1fffff)
  t499 = ~(v4000)
  t500 = (v4075 & 0x1fffff)
  t501 = ((((v4083 == 0) ? 0x1 : 0x0) | (((v4064 == 1) ? 0x1 : 0x0) & (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0))))) ^ extract<7:0>(v4051))
  t502 = zext<?>(v4101)
  t503 = extract<63:56>(v4406)
  t504 = extract<55:48>(v4406)
  t505 = extract<47:40>(v4406)
  t506 = extract<39:32>(v4406)
  t507 = extract<31:24>(v4406)
  t508 = extract<23:16>(v4406)
  t509 = extract<15:8>(v4406)
  t510 = extract<31:0>((0x1fffc0 + v4402))
  t511 = (v4470 & 0x1fffff)
  t512 = (v3779 - v4473)
  t513 = (extract<31:0>(v4498) + 0x1fffff)
  t514 = (v4500 + extract<31:0>(v4496))
  t515 = (v4509 & 0x1fffff)
  t516 = (v3843 - v4534)
  t517 = ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) | (((~(v4544) & ~(v4548)) == 1) ? 0x1 : 0x0))
  t518 = zext<?>(v4559)
  t519 = (extract<31:0>(v3912) + 0x1fffff)
  t520 = (v4563 + v4560)
  t521 = (v4572 & 0x1fffff)
  t522 = (v3922 - v4606)
  t523 = ((v4559 | (((~(v4616) & ~(v4620)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4051))
  t524 = zext<?>(v4661)
  t525 = extract<63:56>(v4462)
  t526 = extract<55:48>(v4462)
  t527 = extract<47:40>(v4462)
  t528 = extract<39:32>(v4462)
  t529 = extract<31:24>(v4462)
  t530 = extract<23:16>(v4462)
  t531 = extract<15:8>(v4462)
  t532 = (v6577 - v6584)
  t533 = (((v6515 == 1) ? 0x1 : 0x0) & 0x1)
  t534 = zext<?>(v6645)
  t535 = (extract<31:0>(v6603) & v6646)
  t536 = extract<63:56>(v6650)
  t537 = extract<55:48>(v6650)
  t538 = extract<47:40>(v6650)
  t539 = extract<39:32>(v6650)
  t540 = extract<31:24>(v6649)
  t541 = extract<23:16>(v6649)
  t542 = extract<15:8>(v6649)
  t543 = extract<63:56>(v6679)
  t544 = extract<55:48>(v6679)
  t545 = extract<47:40>(v6679)
  t546 = extract<39:32>(v6679)
  t547 = extract<31:24>(v6679)
  t548 = extract<23:16>(v6679)
  t549 = extract<15:8>(v6679)
  t550 = (v6932 - v6939)
  t551 = (v7006 - v7013)
  t552 = ((v7021 == 1) ? 0x1 : 0x0)
  t553 = (v7080 - v7087)
  t554 = ((v7095 == 1) ? 0x1 : 0x0)
  t555 = ((((v7021 == 1) ? 0x1 : 0x0) & ((v6947 == 1) ? 0x1 : 0x0)) & ((v7095 == 1) ? 0x1 : 0x0))
  t556 = zext<?>(v7269)
  t557 = (v7270 & 0x1)
  t558 = extract<63:56>(v7274)
  t559 = extract<55:48>(v7274)
  t560 = extract<47:40>(v7274)
  t561 = extract<39:32>(v7274)
  t562 = extract<31:24>(v7273)
  t563 = extract<23:16>(v7273)
  t564 = extract<15:8>(v7273)
  t565 = extract<63:56>(v7296)
  t566 = extract<55:48>(v7296)
  t567 = extract<47:40>(v7296)
  t568 = extract<39:32>(v7296)
  t569 = extract<31:24>(v7296)
  t570 = extract<23:16>(v7296)
  t571 = extract<15:8>(v7296)
  t572 = extract<63:56>(v7304)
  t573 = extract<55:48>(v7304)
  t574 = extract<47:40>(v7304)
  t575 = extract<39:32>(v7304)
  t576 = extract<31:24>(v7304)
  t577 = extract<23:16>(v7304)
  t578 = extract<15:8>(v7304)
  t579 = extract<63:56>(v7402)
  t580 = extract<55:48>(v7402)
  t581 = extract<47:40>(v7402)
  t582 = extract<39:32>(v7402)
  t583 = extract<31:24>(v7402)
  t584 = extract<23:16>(v7402)
  t585 = extract<15:8>(v7402)
  t586 = extract<63:56>(v7606)
  t587 = extract<55:48>(v7606)
  t588 = extract<47:40>(v7606)
  t589 = extract<39:32>(v7606)
  t590 = extract<31:24>(v7606)
  t591 = extract<23:16>(v7606)
  t592 = extract<15:8>(v7606)
  t593 = extract<63:56>(v7829)
  t594 = extract<55:48>(v7829)
  t595 = extract<47:40>(v7829)
  t596 = extract<39:32>(v7829)
  t597 = extract<31:24>(v7829)
  t598 = extract<23:16>(v7829)
  t599 = extract<15:8>(v7829)
  t600 = extract<63:56>(v7907)
  t601 = extract<55:48>(v7907)
  t602 = extract<47:40>(v7907)
  t603 = extract<39:32>(v7907)
  t604 = extract<31:24>(v7907)
  t605 = extract<23:16>(v7907)
  t606 = extract<15:8>(v7907)
  t607 = extract<63:56>(v7972)
  t608 = extract<55:48>(v7972)
  t609 = extract<47:40>(v7972)
  t610 = extract<39:32>(v7972)
  t611 = extract<31:24>(v7972)
  t612 = extract<23:16>(v7972)
  t613 = extract<15:8>(v7972)
  t614 = extract<63:56>(v8007)
  t615 = extract<55:48>(v8007)
  t616 = extract<47:40>(v8007)
  t617 = extract<39:32>(v8007)
  t618 = extract<31:24>(v8007)
  t619 = extract<23:16>(v8007)
  t620 = extract<15:8>(v8007)
  t621 = extract<63:56>(v8079)
  t622 = extract<55:48>(v8079)
  t623 = extract<47:40>(v8079)
  t624 = extract<39:32>(v8079)
  t625 = extract<31:24>(v8079)
  t626 = extract<23:16>(v8079)
  t627 = extract<15:8>(v8079)
  t628 = ((((v7021 == 1) ? 0x1 : 0x0) & ((v7095 == 1) ? 0x1 : 0x0)) & ((v6947 == 1) ? 0x1 : 0x0))
  t629 = zext<?>(v8201)
  t630 = (v8202 & 0x1)
  t631 = extract<63:56>(v8385)
  t632 = extract<55:48>(v8385)
  t633 = extract<47:40>(v8385)
  t634 = extract<39:32>(v8385)
  t635 = extract<31:24>(v8385)
  t636 = extract<23:16>(v8385)
  t637 = extract<15:8>(v8385)
  t638 = extract<63:56>(v8478)
  t639 = extract<55:48>(v8478)
  t640 = extract<47:40>(v8478)
  t641 = extract<39:32>(v8478)
  t642 = extract<31:24>(v8478)
  t643 = extract<23:16>(v8478)
  t644 = extract<15:8>(v8478)
  t645 = extract<63:56>(v8661)
  t646 = extract<55:48>(v8661)
  t647 = extract<47:40>(v8661)
  t648 = extract<39:32>(v8661)
  t649 = extract<31:24>(v8661)
  t650 = extract<23:16>(v8661)
  t651 = extract<15:8>(v8661)
  t652 = extract<63:56>(v8981)
  t653 = extract<55:48>(v8981)
  t654 = extract<47:40>(v8981)
  t655 = extract<39:32>(v8981)
  t656 = extract<31:24>(v8981)
  t657 = extract<23:16>(v8981)
  t658 = extract<15:8>(v8981)
  t659 = extract<63:56>(v8985)
  t660 = extract<55:48>(v8985)
  t661 = extract<47:40>(v8985)
  t662 = extract<39:32>(v8985)
  t663 = extract<31:24>(v8985)
  t664 = extract<23:16>(v8985)
  t665 = extract<15:8>(v8985)
  t666 = extract<63:56>(v8995)
  t667 = extract<55:48>(v8995)
  t668 = extract<47:40>(v8995)
  t669 = extract<39:32>(v8995)
  t670 = extract<31:24>(v8995)
  t671 = extract<23:16>(v8995)
  t672 = extract<15:8>(v8995)
  t673 = extract<63:56>(v9001)
  t674 = extract<55:48>(v9001)
  t675 = extract<47:40>(v9001)
  t676 = extract<39:32>(v9001)
  t677 = extract<31:24>(v9001)
  t678 = extract<23:16>(v9001)
  t679 = extract<15:8>(v9001)
  t680 = extract<63:56>(v8959)
  t681 = extract<55:48>(v8959)
  t682 = extract<47:40>(v8959)
  t683 = extract<39:32>(v8959)
  t684 = extract<31:24>(v8959)
  t685 = extract<23:16>(v8959)
  t686 = extract<15:8>(v8959)
  t687 = extract<63:56>(v8993)
  t688 = extract<55:48>(v8993)
  t689 = extract<47:40>(v8993)
  t690 = extract<39:32>(v8993)
  t691 = extract<31:24>(v8993)
  t692 = extract<23:16>(v8993)
  t693 = extract<15:8>(v8993)
  t694 = extract<7:0>(v9268)
  t695 = (0x2 * extract<7:0>(v9268))
  t696 = (0x3 * extract<7:0>(v9268))
  t697 = (0x4 * extract<7:0>(v9268))
  t698 = (0x5 * extract<7:0>(v9268))
  t699 = (0x6 * extract<7:0>(v9268))
  t700 = (0x7 * extract<7:0>(v9268))
  t701 = (0x8 * extract<7:0>(v9268))
  t702 = (0x9 * extract<7:0>(v9268))
  t703 = (0xa * extract<7:0>(v9268))
  t704 = (0xb * extract<7:0>(v9268))
  t705 = (0xc * extract<7:0>(v9268))
  t706 = (0xd * extract<7:0>(v9268))
  t707 = (0xe * extract<7:0>(v9268))
  t708 = (0xf * extract<7:0>(v9268))
  t709 = (0x10 * extract<7:0>(v9268))
  t710 = (0x11 * extract<7:0>(v9268))
  t711 = (0x12 * extract<7:0>(v9268))
  t712 = (0x13 * extract<7:0>(v9268))
  t713 = (0x14 * extract<7:0>(v9268))
  t714 = (0x15 * extract<7:0>(v9268))
  t715 = (0x16 * extract<7:0>(v9268))
  t716 = (0x17 * extract<7:0>(v9268))
  t717 = (0x18 * extract<7:0>(v9268))
  t718 = (0x19 * extract<7:0>(v9268))
  t719 = (0x1a * extract<7:0>(v9268))
  t720 = (0x1b * extract<7:0>(v9268))
  t721 = (0x1c * extract<7:0>(v9268))
  t722 = (0x1d * extract<7:0>(v9268))
  t723 = (0x1e * extract<7:0>(v9268))
  t724 = (0x1f * extract<7:0>(v9268))
  t725 = (0x20 * extract<7:0>(v9268))
  t726 = (0x21 * extract<7:0>(v9268))
  t727 = (0x22 * extract<7:0>(v9268))
  t728 = (0x23 * extract<7:0>(v9268))
  t729 = (0x24 * extract<7:0>(v9268))
  t730 = (0x25 * extract<7:0>(v9268))
  t731 = (0x26 * extract<7:0>(v9268))
  t732 = (0x27 * extract<7:0>(v9268))
  t733 = (0x28 * extract<7:0>(v9268))
  t734 = (0x29 * extract<7:0>(v9268))
  t735 = (0x2a * extract<7:0>(v9268))
  t736 = (0x2b * extract<7:0>(v9268))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813345e0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c63aad: mov rbp, rsp
    rbp = v2809;

    // 0x180c63ab7: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180c63abf: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2755;

    // 0x180c63ac7: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x180c63ad6: mov rax, rcx
    rax = v2837;

    // 0x180c63ad9: mov r15, rcx
    r15 = v2837;

    // 0x180c63adc: sub rax, r13
    rax = v2839;

    // 0x180c63b02: mov r14, rdx
    r14 = v2882;

    // 0x180c63b31: mov r10, rdx
    r10 = v2944;

    // 0x180c63b45: mov rsi, rdi
    rsi = v2833;

    // 0x180c63b4f: mov rcx, rsi
    rcx = v2970;

    // 0x180c63b56: mov r8, rsi
    r8 = v2970;

    // 0x180c63b67: mov r9, r8
    r9 = v3006;

    // 0x180c63b74: mov rsi, rdi
    rsi = v2833;

    // 0x180c63b77: mov r8, rdi
    r8 = v2833;

    // 0x180c63b81: mov rcx, rsi
    rcx = v3025;

    // 0x180c63b88: mov rdi, rsi
    rdi = v3025;

    // 0x180c63b8f: shr rdi, cl
    rdi = v3040;

    // 0x180c63b9c: mov rbx, r9
    rbx = v3010;

    // 0x180c63bb6: mov rdi, r8
    rdi = v3016;

    // 0x180c63bb9: mov r9, r8
    r9 = v3016;

    // 0x180c63bca: mov rcx, rdi
    rcx = v3107;

    // 0x180c63bd1: mov r8, rdi
    r8 = v3107;

    // 0x180c63bf6: or r10, r14
    r10 = v2884;

    // 0x180c63bf9: imul rax, r10
    rax = v2843;

    // 0x180c63c0f: mov rdi, r9
    rdi = v3087;

    // 0x180c63c19: mov rcx, rdi
    rcx = v3212;

    // 0x180c63c20: mov r8, rdi
    r8 = v3212;

    // 0x180c63c4b: mov rdx, rcx
    rdx = v3273;

    // 0x180c63c82: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c63c8e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180c63c99: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180c63ca5: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c63cb1: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180c63cbd: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180c63ccc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180c63cea: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180c63cf9: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c63d05: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180c63d2b: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180c63d43: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180c63d4b: mov r9, r13
    r9 = v2831;

    // 0x180c63d63: mov rdi, r11
    rdi = v2835;

    // 0x180c63d84: add rdx, rax
    rdx = t1;

    // 0x180c63d98: mov rax, r13
    rax = v2831;

    // 0x180c63db4: or r9, rcx
    r9 = v3613;

    // 0x180c63dc8: mov rbx, r15
    rbx = v2841;

    // 0x180c63dcb: mov rax, r15
    rax = v2841;

    // 0x180c63dce: sub rax, rsi
    rax = t2;

    // 0x180c63dd5: sub rax, rdx
    rax = t3;

    // 0x180c63de2: add rcx, rax
    rcx = t4;

    // 0x180c63dec: imul rcx, r10
    rcx = v3710;

    // 0x180c63df0: add rdx, rsi
    rdx = t5;

    // 0x180c63df3: add rdx, rcx
    rdx = t6;

    // 0x180c63dfd: imul rbx, r10
    rbx = v3760;

    // 0x180c63e07: mov rcx, rsi
    rcx = v3458;

    // 0x180c63e0a: mov eax, ecx
    rax = t7;

    // 0x180c63e0c: and eax, r10d
    rax = t8;

    // 0x180c63e17: lea r14d, [rsi + rax]
    r14 = t9;

    // 0x180c63e1b: and r14d, r10d
    r14 = t10;

    // 0x180c63e25: mov rdx, rsi
    rdx = v3458;

    // 0x180c63e28: mov r8, rsi
    r8 = v3458;

    // 0x180c63e2b: shr rdx, 0x15
    rdx = t11;

    // 0x180c63e2f: mov ecx, edx
    rcx = t12;

    // 0x180c63e35: and ecx, r10d
    rcx = t13;

    // 0x180c63e43: setb cl
    rcx = t14;

    // 0x180c63e46: lea eax, [rcx + rdx]
    rax = t15;

    // 0x180c63e49: lea r11d, [rax + r10]
    r11 = t16;

    // 0x180c63e4d: mov rsi, r11
    rsi = v3879;

    // 0x180c63e50: shl rsi, 0x15
    rsi = t17;

    // 0x180c63e54: or r14, rsi
    r14 = t18;

    // 0x180c63e57: mov r12, r8
    r12 = v3820;

    // 0x180c63e5a: mov rsi, r8
    rsi = v3820;

    // 0x180c63e61: shr r12, 0x2a
    r12 = t19;

    // 0x180c63e65: mov edx, r12d
    rdx = t20;

    // 0x180c63e68: and edx, r10d
    rdx = t21;

    // 0x180c63e76: sete r8b
    r8 = t22;

    // 0x180c63e7a: mov r15d, r8d
    r15 = t23;

    // 0x180c63e7d: and r15d, ecx
    r15 = t24;

    // 0x180c63e80: not r11d
    r11 = t25;

    // 0x180c63e8d: setne r13b
    r13 = t26;

    // 0x180c63e91: or r15d, r13d
    r15 = t27;

    // 0x180c63e94: add r15d, r12d
    r15 = t28;

    // 0x180c63e97: lea eax, [r15 + r10]
    rax = t29;

    // 0x180c63e9b: mov r11, rax
    r11 = v4001;

    // 0x180c63e9e: shl r11, 0x2a
    r11 = t30;

    // 0x180c63eac: and r14, rdx
    r14 = t31;

    // 0x180c63eaf: or r14, r11
    r14 = t32;

    // 0x180c63eb2: and r8b, cl
    r8 = t33;

    // 0x180c63eb5: or r13b, r8b
    r13 = t34;

    // 0x180c63eb8: mov r11, rsi
    r11 = v3899;

    // 0x180c63ebb: shr r11, 0x3f
    r11 = t35;

    // 0x180c63ebf: xor r11d, edi
    r11 = t36;

    // 0x180c63ec9: sete cl
    rcx = t37;

    // 0x180c63ecc: and cl, r13b
    rcx = t38;

    // 0x180c63ecf: not eax
    rax = t39;

    // 0x180c63ed6: setne al
    rax = t40;

    // 0x180c63ed9: or al, cl
    rax = t41;

    // 0x180c63edb: xor al, r11b
    rax = t42;

    // 0x180c63ede: movzx eax, al
    rax = t43;

    // 0x180c63ee1: shl rax, 0x3f
    rax = t44;

    // 0x180c63ee5: btr r14, 0x3f
    r14 = t45;

    // 0x180c63ef1: sub r14, rcx
    r14 = t46;

    // 0x180c63ef4: add r14, rax
    r14 = t47;

    // 0x180c63ef7: imul r14, qword ptr [rbp - 0x40]
    r14 = v4125;

    // 0x180c63efc: mov rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x180c63f16: mov r13, rax
    r13 = v4137;

    // 0x180c63f19: mov rdx, rax
    rdx = v4137;

    // 0x180c63f38: or rcx, rax
    rcx = v4159;

    // 0x180c63f3e: mov r8, rdx
    r8 = v4168;

    // 0x180c63f6e: or rcx, rax
    rcx = v4299;

    // 0x180c63f74: mov rsi, rdx
    rsi = v4168;

    // 0x180c63f8e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3741;

    // 0x180c63fa0: btr rcx, 0x3f
    rcx = v4306;

    // 0x180c63faf: add rcx, rax
    rcx = v4386;

    // 0x180c63fb2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3820;

    // 0x180c63fb6: mov rsi, rdi
    rsi = v4402;

    // 0x180c63fb9: sub rsi, r9
    rsi = t48;

    // 0x180c63fce: add rax, rsi
    rax = t49;

    // 0x180c63fdb: add r15, rax
    r15 = t50;

    // 0x180c63fde: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2882;

    // 0x180c63fe2: imul rcx, rbx
    rcx = v4394;

    // 0x180c63fe6: imul r15, qword ptr [rbp - 0x18]
    r15 = v4444;

    // 0x180c63feb: add r15, r9
    r15 = t51;

    // 0x180c63fee: lea eax, [rdi + 0x1fffc0]
    rax = t52;

    // 0x180c63ff4: and eax, r10d
    rax = t53;

    // 0x180c63ffd: seta r9b
    r9 = t54;

    // 0x180c64001: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3822;

    // 0x180c64005: add esi, r10d
    rsi = t55;

    // 0x180c64008: add esi, r9d
    rsi = t56;

    // 0x180c6400b: mov edx, esi
    rdx = t56;

    // 0x180c6400d: shl rsi, 0x15
    rsi = t57;

    // 0x180c64011: or rax, rsi
    rax = t58;

    // 0x180c64014: and edx, r10d
    rdx = t59;

    // 0x180c6401d: seta dl
    rdx = t60;

    // 0x180c64020: or r9b, dl
    r9 = t61;

    // 0x180c64023: movzx edx, r9b
    rdx = t62;

    // 0x180c64027: add r12d, r10d
    r12 = t63;

    // 0x180c6402a: add r12d, edx
    r12 = t64;

    // 0x180c6402d: mov r9d, r12d
    r9 = t64;

    // 0x180c64030: shl r12, 0x2a
    r12 = t65;

    // 0x180c6403e: and rax, rdi
    rax = t66;

    // 0x180c64041: or rax, r12
    rax = t67;

    // 0x180c64044: and r9d, r10d
    r9 = t68;

    // 0x180c6405d: seta cl
    rcx = t69;

    // 0x180c64060: or dl, cl
    rdx = t70;

    // 0x180c64062: xor dl, r11b
    rdx = t71;

    // 0x180c64065: movzx ecx, dl
    rcx = t72;

    // 0x180c64068: shl rcx, 0x3f
    rcx = t73;

    // 0x180c6406c: btr rax, 0x3f
    rax = t74;

    // 0x180c64071: sub rax, r15
    rax = t75;

    // 0x180c64074: add rax, rcx
    rax = t76;

    // 0x180c64077: imul rax, rbx
    rax = v4683;

    // 0x180c6407b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2831;

    // 0x180c64096: mov rsi, rdx
    rsi = v4723;

    // 0x180c6409d: or r14, rsi
    r14 = v4699;

    // 0x180c640ba: mov r12, rdi
    r12 = v4590;

    // 0x180c640bd: or r14, rsi
    r14 = v4786;

    // 0x180c640cb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4322;

    // 0x180c640d9: btr r14, 0x3f
    r14 = v4795;

    // 0x180c640e2: sub r14, r15
    r14 = t77;

    // 0x180c640e5: add r14, rcx
    r14 = v4850;

    // 0x180c640f3: mov rax, qword ptr [rbp - 0x10]
    rax = v3499;

    // 0x180c640f7: sub rsi, rax
    rsi = v4866;

    // 0x180c640fa: mov rcx, rbx
    rcx = v4452;

    // 0x180c64101: add rsi, rax
    rsi = v4879;

    // 0x180c64112: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2835;

    // 0x180c64119: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3681;

    // 0x180c6411d: sub rdx, rbx
    rdx = t78;

    // 0x180c6412a: add rax, rdx
    rax = t79;

    // 0x180c6412d: imul rax, qword ptr [rbp - 0x90]
    rax = v4937;

    // 0x180c64135: add rbx, qword ptr [rbp - 0x38]
    rbx = t80;

    // 0x180c64139: add rbx, rax
    rbx = t81;

    // 0x180c6413c: imul r14, rcx
    r14 = v4858;

    // 0x180c64158: or rax, r13
    rax = v4971;

    // 0x180c6416f: or rax, r8
    rax = v5033;

    // 0x180c64183: btr rax, 0x3f
    rax = v5054;

    // 0x180c64192: add rax, rcx
    rax = v5092;

    // 0x180c641a2: add r8, qword ptr [rbp - 0x70]
    r8 = t82;

    // 0x180c641b0: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3016;

    // 0x180c641be: mov rcx, r10
    rcx = v5136;

    // 0x180c641c5: mov r11, r10
    r11 = v5136;

    // 0x180c641d9: add rdi, r8
    rdi = t83;

    // 0x180c641e7: mov r13, r11
    r13 = v5186;

    // 0x180c641fb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3486;

    // 0x180c64202: mov r11, rdx
    r11 = v5208;

    // 0x180c6420c: mov rcx, r11
    rcx = v5219;

    // 0x180c64213: mov r9, r11
    r9 = v5219;

    // 0x180c64227: mov r12, rdx
    r12 = v5208;

    // 0x180c64231: mov rcx, r12
    rcx = v5259;

    // 0x180c64238: mov r8, r12
    r8 = v5259;

    // 0x180c6423f: shr r8, cl
    r8 = v5274;

    // 0x180c6426a: mov r10, rdx
    r10 = v5208;

    // 0x180c64274: mov rcx, r10
    rcx = v5337;

    // 0x180c6427b: mov r11, r10
    r11 = v5337;

    // 0x180c6429c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2882;

    // 0x180c642a0: imul rax, rsi
    rax = v5100;

    // 0x180c642a4: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5167;

    // 0x180c642a9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3406;

    // 0x180c642b7: sub r10, r9
    r10 = t84;

    // 0x180c642ba: sub r10, rdi
    r10 = t85;

    // 0x180c642bd: imul r10, rsi
    r10 = v5415;

    // 0x180c642ea: mov r12, rdx
    r12 = v5208;

    // 0x180c642f4: mov rcx, r12
    rcx = v5468;

    // 0x180c642fb: mov r13, r12
    r13 = v5468;

    // 0x180c64305: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4462;

    // 0x180c64309: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4895;

    // 0x180c64332: mov r15, qword ptr [rcx + rbx]
    r15 = v4168;

    // 0x180c64341: lea rax, [rdi + rcx]
    rax = t86;

    // 0x180c64354: mov r11, rax
    r11 = v5573;

    // 0x180c6436c: mov rcx, rdx
    rcx = v5602;

    // 0x180c64373: mov rsi, rdx
    rsi = v5602;

    // 0x180c6438e: mov rax, rsi
    rax = v5642;

    // 0x180c64391: sub rax, r9
    rax = v5660;

    // 0x180c643a5: add rdi, r9
    rdi = v5437;

    // 0x180c643a8: mov rcx, r10
    rcx = v5567;

    // 0x180c643bf: mov rax, r15
    rax = v5542;

    // 0x180c643c2: sub rax, r10
    rax = v5722;

    // 0x180c643cc: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2835;

    // 0x180c643d8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2914;

    // 0x180c643ec: sub r8, rdi
    r8 = v5785;

    // 0x180c643ef: imul r8, rdx
    r8 = v5787;

    // 0x180c643f3: mov r14, r8
    r14 = v5795;

    // 0x180c643fa: mov rdx, r10
    rdx = v5567;

    // 0x180c64417: or r15, rax
    r15 = v5743;

    // 0x180c64424: mov r8, r15
    r8 = v5864;

    // 0x180c64427: xor r8, rax
    r8 = v5871;

    // 0x180c6442e: mov rcx, r8
    rcx = v5882;

    // 0x180c64435: mov rdx, r8
    rdx = v5882;

    // 0x180c64450: mov r8, r15
    r8 = v5864;

    // 0x180c64453: xor r8, rax
    r8 = v5922;

    // 0x180c6445a: mov rcx, r8
    rcx = v5933;

    // 0x180c64461: mov r9, r8
    r9 = v5933;

    // 0x180c64495: mov r9, r15
    r9 = v5864;

    // 0x180c64498: xor r9, r8
    r9 = v6009;

    // 0x180c6449f: mov rcx, r9
    rcx = v6020;

    // 0x180c644a6: mov r10, r9
    r10 = v6020;

    // 0x180c644d2: or rcx, rax
    rcx = v5989;

    // 0x180c644e2: mov r9, r15
    r9 = v5864;

    // 0x180c644e5: xor r9, r8
    r9 = v6105;

    // 0x180c644ec: mov rcx, r9
    rcx = v6116;

    // 0x180c644f3: mov r10, r9
    r10 = v6116;

    // 0x180c64529: mov r11, r8
    r11 = v6207;

    // 0x180c64536: mov r10, r15
    r10 = v5864;

    // 0x180c64539: xor r10, r9
    r10 = v6211;

    // 0x180c64540: mov rcx, r10
    rcx = v6222;

    // 0x180c64547: mov r8, r10
    r8 = v6222;

    // 0x180c64557: mov rbx, r11
    rbx = v6253;

    // 0x180c64568: sub r8, rdi
    r8 = v6284;

    // 0x180c64578: mov r9, qword ptr [rbp - 0x80]
    r9 = v3445;

    // 0x180c6457c: mov r10, r9
    r10 = v6309;

    // 0x180c6457f: xor r10, rax
    r10 = t87;

    // 0x180c64582: imul r10, rax
    r10 = t88;

    // 0x180c64586: mov rcx, r10
    rcx = v6320;

    // 0x180c64589: shr rcx, 0x3c
    rcx = t89;

    // 0x180c6458d: mov rdx, r10
    rdx = v6320;

    // 0x180c64590: shr rdx, 0x20
    rdx = t90;

    // 0x180c64594: shr rdx, cl
    rdx = t91;

    // 0x180c645a4: mov r12, rcx
    r12 = v6351;

    // 0x180c645a7: xor rdx, r10
    rdx = t92;

    // 0x180c645aa: imul rdx, rax
    rdx = t93;

    // 0x180c645b8: mov r8, r9
    r8 = v6309;

    // 0x180c645bb: xor r8, rax
    r8 = t94;

    // 0x180c645be: imul r8, rax
    r8 = t95;

    // 0x180c645c2: mov rcx, r8
    rcx = v6383;

    // 0x180c645c5: shr rcx, 0x3c
    rcx = t96;

    // 0x180c645c9: mov r10, r8
    r10 = v6383;

    // 0x180c645cc: shr r10, 0x20
    r10 = t97;

    // 0x180c645d0: shr r10, cl
    r10 = t98;

    // 0x180c645d3: xor r10, r8
    r10 = t99;

    // 0x180c645d6: imul r10, rax
    r10 = t100;

    // 0x180c645da: xor r10, rdx
    r10 = t101;

    // 0x180c645e7: xor rax, r10
    rax = t102;

    // 0x180c645f4: mov r10, r9
    r10 = v6309;

    // 0x180c645f7: xor r10, r8
    r10 = t103;

    // 0x180c645fa: imul r10, r8
    r10 = t104;

    // 0x180c645fe: mov rcx, r10
    rcx = v6450;

    // 0x180c64601: shr rcx, 0x3c
    rcx = t105;

    // 0x180c64605: mov r11, r10
    r11 = v6450;

    // 0x180c64608: shr r11, 0x20
    r11 = t106;

    // 0x180c6460c: shr r11, cl
    r11 = t107;

    // 0x180c6460f: xor r11, r10
    r11 = t108;

    // 0x180c64612: imul r11, r8
    r11 = t109;

    // 0x180c64616: xor r11, rdx
    r11 = t110;

    // 0x180c64623: xor rcx, r11
    rcx = t111;

    // 0x180c64626: imul r12, rbx
    r12 = v6359;

    // 0x180c6462a: or rcx, rax
    rcx = t112;

    // 0x180c6462d: sete al
    rax = t113;

    // 0x180c6463a: mov r10, r9
    r10 = v6309;

    // 0x180c6463d: xor r10, r8
    r10 = t114;

    // 0x180c64640: imul r10, r8
    r10 = t115;

    // 0x180c64644: mov rcx, r10
    rcx = v6530;

    // 0x180c64647: shr rcx, 0x3c
    rcx = t116;

    // 0x180c6464b: mov rbx, r10
    rbx = v6530;

    // 0x180c6464e: shr rbx, 0x20
    rbx = t117;

    // 0x180c64652: shr rbx, cl
    rbx = t118;

    // 0x180c64655: and al, sil
    rax = t119;

    // 0x180c64658: xor rbx, r10
    rbx = t120;

    // 0x180c6465b: imul rbx, r8
    rbx = t121;

    // 0x180c6465f: xor rbx, rdx
    rbx = t122;

    // 0x180c64671: sete sil
    rsi = t123;

    // 0x180c64675: mov r10, rsi
    r10 = v6601;

    // 0x180c64682: mov rsi, r9
    rsi = v6309;

    // 0x180c64685: xor rsi, r8
    rsi = t124;

    // 0x180c64688: imul rsi, r8
    rsi = t125;

    // 0x180c6468c: mov rcx, rsi
    rcx = v6616;

    // 0x180c6468f: shr rcx, 0x3c
    rcx = t126;

    // 0x180c64693: mov r9, rsi
    r9 = v6616;

    // 0x180c64696: shr r9, 0x20
    r9 = t127;

    // 0x180c6469a: shr r9, cl
    r9 = t128;

    // 0x180c6469d: movzx eax, al
    rax = t129;

    // 0x180c646a0: and r10d, eax
    r10 = t130;

    // 0x180c646aa: xor r9, rsi
    r9 = t131;

    // 0x180c646ad: imul r9, r8
    r9 = t132;

    // 0x180c646b1: xor r9, rdx
    r9 = t133;

    // 0x180c646b8: mov rax, r9
    rax = v6679;

    // 0x180c646bb: sub rax, rdi
    rax = v6697;

    // 0x180c646c5: sub rax, r14
    rax = t134;

    // 0x180c646cc: sub rax, r12
    rax = t135;

    // 0x180c646d9: add r13, rax
    r13 = t136;

    // 0x180c646dc: imul r13, r10
    r13 = t137;

    // 0x180c646e8: add rax, rdi
    rax = v6759;

    // 0x180c646eb: add rax, r13
    rax = t138;

    // 0x180c646f8: sub r8, rax
    r8 = t139;

    // 0x180c64705: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3432;

    // 0x180c6470c: mov r14, r10
    r14 = v6800;

    // 0x180c6470f: xor r14, r9
    r14 = t140;

    // 0x180c64712: imul r14, r9
    r14 = t141;

    // 0x180c64716: mov rcx, r14
    rcx = v6811;

    // 0x180c64719: shr rcx, 0x3c
    rcx = t142;

    // 0x180c6471d: mov rsi, r14
    rsi = v6811;

    // 0x180c64720: shr rsi, 0x20
    rsi = t143;

    // 0x180c64724: shr rsi, cl
    rsi = t144;

    // 0x180c64731: mov rdx, r10
    rdx = v6800;

    // 0x180c64734: mov r11, r10
    r11 = v6800;

    // 0x180c64737: xor rdx, r12
    rdx = t145;

    // 0x180c6473a: imul rdx, r12
    rdx = t146;

    // 0x180c6473e: mov rcx, rdx
    rcx = v6853;

    // 0x180c64741: shr rcx, 0x3c
    rcx = t147;

    // 0x180c64745: mov rax, rdx
    rax = v6853;

    // 0x180c64748: shr rax, 0x20
    rax = t148;

    // 0x180c6474c: shr rax, cl
    rax = t149;

    // 0x180c6474f: xor rsi, r14
    rsi = t150;

    // 0x180c64752: imul rsi, r9
    rsi = t151;

    // 0x180c64756: xor rax, rdx
    rax = t152;

    // 0x180c64759: imul rax, r12
    rax = t153;

    // 0x180c6475d: mov r14, qword ptr [rbp - 0x40]
    r14 = v2882;

    // 0x180c6476e: imul r8, rcx
    r8 = v6790;

    // 0x180c64772: xor rax, rsi
    rax = t154;

    // 0x180c64782: sete r10b
    r10 = t155;

    // 0x180c64794: mov rdx, r11
    rdx = v6844;

    // 0x180c64797: xor rdx, rax
    rdx = t156;

    // 0x180c6479a: imul rdx, rax
    rdx = t157;

    // 0x180c6479e: mov rcx, rdx
    rcx = v6966;

    // 0x180c647a1: shr rcx, 0x3c
    rcx = t158;

    // 0x180c647a5: mov r9, rdx
    r9 = v6966;

    // 0x180c647a8: shr r9, 0x20
    r9 = t159;

    // 0x180c647ac: shr r9, cl
    r9 = t160;

    // 0x180c647af: xor r9, rdx
    r9 = t161;

    // 0x180c647b2: imul r9, rax
    r9 = t162;

    // 0x180c647b6: xor r9, rsi
    r9 = t163;

    // 0x180c647c6: sete bl
    rbx = t164;

    // 0x180c647d6: mov rdx, r11
    rdx = v6844;

    // 0x180c647d9: xor rdx, rax
    rdx = t165;

    // 0x180c647dc: imul rdx, rax
    rdx = t166;

    // 0x180c647e0: mov rcx, rdx
    rcx = v7040;

    // 0x180c647e3: shr rcx, 0x3c
    rcx = t167;

    // 0x180c647e7: mov r9, rdx
    r9 = v7040;

    // 0x180c647ea: shr r9, 0x20
    r9 = t168;

    // 0x180c647ee: shr r9, cl
    r9 = t169;

    // 0x180c647f1: xor r9, rdx
    r9 = t170;

    // 0x180c647f4: imul r9, rax
    r9 = t171;

    // 0x180c647f8: xor r9, rsi
    r9 = t172;

    // 0x180c64808: sete r9b
    r9 = t173;

    // 0x180c6481a: mov rdx, r11
    rdx = v6844;

    // 0x180c6481d: xor rdx, rax
    rdx = t174;

    // 0x180c64820: imul rdx, rax
    rdx = t175;

    // 0x180c64824: mov rcx, rdx
    rcx = v7114;

    // 0x180c64827: shr rcx, 0x3c
    rcx = t176;

    // 0x180c6482b: mov r12, rdx
    r12 = v7114;

    // 0x180c6482e: shr r12, 0x20
    r12 = t177;

    // 0x180c64832: shr r12, cl
    r12 = t178;

    // 0x180c64835: xor r12, rdx
    r12 = t179;

    // 0x180c64838: imul r12, rax
    r12 = t180;

    // 0x180c6483c: xor r12, rsi
    r12 = t181;

    // 0x180c6483f: mov rax, r12
    rax = v7154;

    // 0x180c64842: sub rax, rdi
    rax = v7161;

    // 0x180c64845: sub rax, qword ptr [rbp - 0xf0]
    rax = t182;

    // 0x180c6484c: sub rax, qword ptr [rbp - 0x20]
    rax = t183;

    // 0x180c64850: sub rax, r13
    rax = t184;

    // 0x180c64853: sub rax, r8
    rax = t185;

    // 0x180c64860: add rcx, rax
    rcx = t186;

    // 0x180c64863: add rdi, qword ptr [rbp - 0xe0]
    rdi = v3341;

    // 0x180c6486e: add rdi, r13
    rdi = t187;

    // 0x180c64871: add rdi, r8
    rdi = t188;

    // 0x180c6487e: add rdx, rdi
    rdx = t189;

    // 0x180c64881: and bl, r10b
    rbx = t190;

    // 0x180c64884: and bl, r9b
    rbx = t191;

    // 0x180c64887: movzx r11d, bl
    r11 = t192;

    // 0x180c6488b: and r11d, r14d
    r11 = t193;

    // 0x180c64892: imul rcx, r11
    rcx = t194;

    // 0x180c64896: add rdx, rcx
    rdx = t195;

    // 0x180c64899: mov r8, rdx
    r8 = v7296;

    // 0x180c648a0: mov rax, qword ptr [rbp - 0x108]
    rax = v3367;

    // 0x180c648a7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3486;

    // 0x180c648ae: sub rax, rdi
    rax = t196;

    // 0x180c648b1: or r11, qword ptr [rbp - 0x18]
    r11 = t197;

    // 0x180c648b5: mov r13, r11
    r13 = v7329;

    // 0x180c648b8: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6650;

    // 0x180c648bf: or r13, r10
    r13 = t198;

    // 0x180c648c2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5767;

    // 0x180c648c6: mov rcx, rbx
    rcx = v7347;

    // 0x180c648c9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5573;

    // 0x180c648cd: or rcx, rsi
    rcx = v7349;

    // 0x180c648d0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3273;

    // 0x180c648d7: or rcx, rdx
    rcx = v7353;

    // 0x180c648da: or rcx, r13
    rcx = t199;

    // 0x180c648dd: mov r9, qword ptr [rbp - 0x50]
    r9 = v6253;

    // 0x180c648e1: or rcx, r9
    rcx = t200;

    // 0x180c648e4: imul rcx, rax
    rcx = t201;

    // 0x180c648e8: mov r14, qword ptr [rbp - 0x100]
    r14 = v2673;

    // 0x180c648f2: add rcx, rdi
    rcx = t202;

    // 0x180c648f9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3432;

    // 0x180c64900: mov rax, qword ptr [rbp - 0x110]
    rax = v3380;

    // 0x180c64907: sub rax, r8
    rax = t203;

    // 0x180c6490a: mov rcx, rdx
    rcx = v7360;

    // 0x180c6490d: or rcx, rsi
    rcx = v7351;

    // 0x180c64914: lea rdx, [rcx + r8]
    rdx = v7421;

    // 0x180c64918: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5567;

    // 0x180c6491c: sub rsi, rdx
    rsi = t204;

    // 0x180c6491f: imul rsi, rbx
    rsi = v7450;

    // 0x180c64923: add rdx, rsi
    rdx = t205;

    // 0x180c64926: add rsi, rcx
    rsi = v7458;

    // 0x180c64929: sub rax, rsi
    rax = t206;

    // 0x180c6492c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3354;

    // 0x180c64933: sub rcx, rsi
    rcx = t207;

    // 0x180c64936: neg rsi
    rsi = t208;

    // 0x180c64939: imul rsi, r9
    rsi = v7496;

    // 0x180c6493d: add rdx, rsi
    rdx = t209;

    // 0x180c64940: sub rax, rsi
    rax = t210;

    // 0x180c64943: sub rcx, r8
    rcx = t211;

    // 0x180c64946: sub rcx, rsi
    rcx = t212;

    // 0x180c64949: imul rax, r10
    rax = t213;

    // 0x180c6494d: add rdx, rax
    rdx = t214;

    // 0x180c64950: sub rcx, rax
    rcx = t215;

    // 0x180c64953: imul rcx, r11
    rcx = t216;

    // 0x180c64957: mov rax, rcx
    rax = v7560;

    // 0x180c64964: mov rbx, r15
    rbx = v5864;

    // 0x180c64967: xor rbx, rsi
    rbx = v7566;

    // 0x180c6496e: mov rcx, rbx
    rcx = v7577;

    // 0x180c64975: mov rdi, rbx
    rdi = v7577;

    // 0x180c6497f: add rax, rdx
    rax = t217;

    // 0x180c64997: xor r15, rdx
    r15 = v7636;

    // 0x180c6499e: mov rcx, r15
    rcx = v7645;

    // 0x180c649a5: mov rsi, r15
    rsi = v7645;

    // 0x180c649c6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3393;

    // 0x180c649cd: sub rsi, rcx
    rsi = t218;

    // 0x180c649da: add rdx, rsi
    rdx = t219;

    // 0x180c649dd: mov rsi, r10
    rsi = v7338;

    // 0x180c649e0: mov r15, qword ptr [rbp - 0x128]
    r15 = v2944;

    // 0x180c649e7: or rsi, r15
    rsi = v7721;

    // 0x180c649ea: mov r8, qword ptr [rbp - 0x68]
    r8 = v6194;

    // 0x180c649ee: mov rdi, r8
    rdi = v7732;

    // 0x180c649f1: mov rax, qword ptr [rbp - 0x70]
    rax = v6083;

    // 0x180c649f5: or rdi, rax
    rdi = v7736;

    // 0x180c649f8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5996;

    // 0x180c649fe: or rbx, rsi
    rbx = v7725;

    // 0x180c64a01: or rdi, rbx
    rdi = v7754;

    // 0x180c64a04: imul rdi, rdx
    rdi = t220;

    // 0x180c64a19: sub rdx, rdi
    rdx = t221;

    // 0x180c64a26: add rsi, rdx
    rsi = t222;

    // 0x180c64a29: add rdi, rcx
    rdi = t223;

    // 0x180c64a36: add rcx, rdi
    rcx = t224;

    // 0x180c64a39: imul rsi, r11
    rsi = t225;

    // 0x180c64a3d: add rcx, rsi
    rcx = t226;

    // 0x180c64a52: or rdx, r15
    rdx = v7723;

    // 0x180c64a55: mov rsi, rdx
    rsi = v7859;

    // 0x180c64a58: or rsi, r10
    rsi = v7338;

    // 0x180c64a5b: mov rbx, r11
    rbx = v7329;

    // 0x180c64a5e: or rbx, rsi
    rbx = t227;

    // 0x180c64a61: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6253;

    // 0x180c64a65: or rbx, rcx
    rbx = t228;

    // 0x180c64a68: imul rbx, qword ptr [rbp - 0x130]
    rbx = t229;

    // 0x180c64a81: add rbx, rdi
    rbx = t230;

    // 0x180c64a97: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3406;

    // 0x180c64a9e: mov rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x180c64aa5: sub rbx, rax
    rbx = v7949;

    // 0x180c64aa8: or r13, rdx
    r13 = v7340;

    // 0x180c64aab: imul r13, rbx
    r13 = t231;

    // 0x180c64aaf: add r13, rax
    r13 = v7968;

    // 0x180c64ab9: mov rbx, rax
    rbx = v7951;

    // 0x180c64abc: mov r15, qword ptr [rbp - 0x148]
    r15 = v3419;

    // 0x180c64ac6: imul rbx, r11
    rbx = t232;

    // 0x180c64aca: add rbx, r15
    rbx = t233;

    // 0x180c64ad4: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3562;

    // 0x180c64adb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3432;

    // 0x180c64ae2: add r8, rbx
    r8 = t234;

    // 0x180c64ae5: or rsi, rcx
    rsi = t235;

    // 0x180c64ae8: mov r15, rcx
    r15 = v7884;

    // 0x180c64aeb: imul rsi, r8
    rsi = t236;

    // 0x180c64aef: sub rbx, rsi
    rbx = t237;

    // 0x180c64af2: add rbx, qword ptr [rbp - 0x38]
    rbx = v8051;

    // 0x180c64af6: add rsi, rdi
    rsi = t238;

    // 0x180c64af9: imul rbx, r11
    rbx = t239;

    // 0x180c64afd: add rsi, rbx
    rsi = t240;

    // 0x180c64b07: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5542;

    // 0x180c64b0b: sub rax, rsi
    rax = v7951;

    // 0x180c64b0e: mov r13, r10
    r13 = v7338;

    // 0x180c64b11: or rdx, r10
    rdx = v7338;

    // 0x180c64b18: mov r8, qword ptr [rbp - 0x98]
    r8 = v4866;

    // 0x180c64b1f: sub r8, rsi
    r8 = v8121;

    // 0x180c64b22: add rsi, rdx
    rsi = v8117;

    // 0x180c64b25: sub r8, rdx
    r8 = v8123;

    // 0x180c64b2c: add r8, rsi
    r8 = v8131;

    // 0x180c64b39: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3473;

    // 0x180c64b40: sub rdi, rax
    rdi = v8163;

    // 0x180c64b48: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3460;

    // 0x180c64b4f: sbb rbx, rdx
    rbx = v8175;

    // 0x180c64b52: mov cl, byte ptr [rbp - 2]
    rcx = t241;

    // 0x180c64b55: and cl, byte ptr [rbp - 1]
    rcx = t242;

    // 0x180c64b58: and cl, byte ptr [rbp - 0x60]
    rcx = t243;

    // 0x180c64b5b: movzx esi, cl
    rsi = t244;

    // 0x180c64b5e: and esi, dword ptr [rbp - 0x40]
    rsi = t245;

    // 0x180c64b6c: or rsi, rcx
    rsi = v8206;

    // 0x180c64b6f: mov rcx, rbx
    rcx = v8177;

    // 0x180c64b7a: add rsi, rax
    rsi = v8161;

    // 0x180c64ba6: mov r10, qword ptr [rbp - 0x58]
    r10 = v5573;

    // 0x180c64bb8: sub rcx, rax
    rcx = v8311;

    // 0x180c64bbb: mov r11, qword ptr [rbp - 0x10]
    r11 = v5767;

    // 0x180c64bbf: imul rcx, r11
    rcx = v8313;

    // 0x180c64bc3: add rcx, rax
    rcx = v8323;

    // 0x180c64bd3: mov r8, r13
    r8 = v8108;

    // 0x180c64bd6: imul rax, r13
    rax = t246;

    // 0x180c64bda: add rax, rcx
    rax = t247;

    // 0x180c64be7: sub rcx, rax
    rcx = t248;

    // 0x180c64bf4: add rdx, rax
    rdx = t249;

    // 0x180c64bf7: mov r13, qword ptr [rbp - 0x20]
    r13 = v7274;

    // 0x180c64bfb: imul rcx, r13
    rcx = t250;

    // 0x180c64bff: add rdx, rcx
    rdx = t251;

    // 0x180c64c09: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3297;

    // 0x180c64c1e: sub rax, rcx
    rax = v8410;

    // 0x180c64c21: imul rax, r11
    rax = v8412;

    // 0x180c64c25: add rax, rcx
    rax = v8420;

    // 0x180c64c35: imul rcx, r8
    rcx = t252;

    // 0x180c64c39: add rcx, rax
    rcx = t253;

    // 0x180c64c46: sub rax, rcx
    rax = t254;

    // 0x180c64c53: add rdx, rcx
    rdx = t255;

    // 0x180c64c56: imul rax, r13
    rax = t256;

    // 0x180c64c5a: add rdx, rax
    rdx = t257;

    // 0x180c64c64: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3341;

    // 0x180c64c6b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5186;

    // 0x180c64c76: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3016;

    // 0x180c64c91: mov rdx, rsi
    rdx = v8499;

    // 0x180c64c94: add rdx, rax
    rdx = v8527;

    // 0x180c64c9b: mov rdi, rdx
    rdi = v8529;

    // 0x180c64cab: imul rdx, r11
    rdx = v8543;

    // 0x180c64caf: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6679;

    // 0x180c64cb3: sub rsi, rdi
    rsi = t258;

    // 0x180c64cb6: sub rsi, rdx
    rsi = t259;

    // 0x180c64cb9: mov r9, rsi
    r9 = v8565;

    // 0x180c64cc6: add rsi, r9
    rsi = t260;

    // 0x180c64cc9: sub r12, rdi
    r12 = t261;

    // 0x180c64ccc: imul rsi, r8
    rsi = t262;

    // 0x180c64cd0: sub r12, rdx
    r12 = t263;

    // 0x180c64cd3: sub r12, rsi
    r12 = t264;

    // 0x180c64ce0: add rdi, r12
    rdi = t265;

    // 0x180c64ce3: add rax, rcx
    rax = v8501;

    // 0x180c64ce9: add rax, rsi
    rax = t266;

    // 0x180c64cf6: add rcx, rax
    rcx = t267;

    // 0x180c64cf9: imul rdi, r13
    rdi = t268;

    // 0x180c64cfd: add rcx, rdi
    rcx = t269;

    // 0x180c64d11: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5642;

    // 0x180c64d1e: mov rdx, rcx
    rdx = v8692;

    // 0x180c64d2e: imul rax, r11
    rax = v8684;

    // 0x180c64d58: add rax, rcx
    rax = v8741;

    // 0x180c64d5f: sub rcx, rax
    rcx = v8737;

    // 0x180c64d6c: add rdx, rcx
    rdx = v8763;

    // 0x180c64d6f: imul rdx, r11
    rdx = v8765;

    // 0x180c64d83: imul rsi, r15
    rsi = v8787;

    // 0x180c64d97: imul rdi, r8
    rdi = t270;

    // 0x180c64d9b: sub rcx, rdi
    rcx = t271;

    // 0x180c64da8: add r10, rcx
    r10 = t272;

    // 0x180c64dab: imul r10, qword ptr [rbp - 0x18]
    r10 = v8831;

    // 0x180c64db0: sub rcx, r10
    rcx = t273;

    // 0x180c64dbd: add r11, rcx
    r11 = t274;

    // 0x180c64dc0: imul r11, r13
    r11 = t275;

    // 0x180c64dc4: add rax, qword ptr [rbp - 0x168]
    rax = v3322;

    // 0x180c64dd1: add rax, rdi
    rax = t276;

    // 0x180c64dd4: add rax, r10
    rax = t277;

    // 0x180c64dd7: add rax, r11
    rax = t278;

    // 0x180c64dda: add rax, qword ptr [rbp - 0x28]
    rax = t279;

    // 0x180c64de8: add rcx, rax
    rcx = t280;

    // 0x180c64deb: mov r12, r14
    r12 = v7389;

    // 0x180c64df5: pop rbp
    rbp = v2057;

    // 0x1803f425f: mov rsp, r12
    rsp = v8931;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7402;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7606;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7829;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7907;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7972;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8007;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8079;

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
    rax = v8151;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8975;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8973;

    // 0x180185aad: mov rdx, rcx
    rdx = v8973;

    // 0x180185ab0: imul rdx, rax
    rdx = t281;

    // 0x180185ab4: mov r15, rdx
    r15 = v9125;

    // 0x180185ab7: shr r15, 0x20
    r15 = t282;

    // 0x180185abb: mov rcx, rdx
    rcx = v9125;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t283;

    // 0x180185ac2: shr r15, cl
    r15 = t284;

    // 0x180185ac5: xor r15, rdx
    r15 = t285;

    // 0x180185ac8: imul r15, rax
    r15 = t286;

    // 0x180185acc: xor r15, rbx
    r15 = t287;

    // 0x180185ad9: imul rax, r15
    rax = t288;

    // 0x180185ae4: neg rax
    rax = t289;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t290;

    // 0x180185b00: neg rax
    rax = t291;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t292;

    // 0x180185b1c: neg rax
    rax = t293;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t294;

    // 0x180185b38: neg rax
    rax = t295;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t296;

    // 0x180185b57: xor r8, rbx
    r8 = t297;

    // 0x180185b5a: xor r8, rax
    r8 = t298;

    // 0x180185b67: imul rax, r15
    rax = t299;

    // 0x180185b72: sub r9, rax
    r9 = t300;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee7f = t308;
    *(uint8_t*)0x7fff001fee7e = t309;
    *(uint8_t*)0x7fff001fee7d = t310;
    *(uint8_t*)0x7fff001fee7c = t311;
    *(uint8_t*)0x7fff001fee7b = t312;
    *(uint8_t*)0x7fff001fee7a = t313;
    *(uint8_t*)0x7fff001fee79 = t314;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001feebf = t322;
    *(uint8_t*)0x7fff001feebe = t323;
    *(uint8_t*)0x7fff001feebd = t324;
    *(uint8_t*)0x7fff001feebc = t325;
    *(uint8_t*)0x7fff001feebb = t326;
    *(uint8_t*)0x7fff001feeba = t327;
    *(uint8_t*)0x7fff001feeb9 = t328;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t329;
    *(uint8_t*)0x7fff001feec6 = t330;
    *(uint8_t*)0x7fff001feec5 = t331;
    *(uint8_t*)0x7fff001feec4 = t332;
    *(uint8_t*)0x7fff001feec3 = t333;
    *(uint8_t*)0x7fff001feec2 = t334;
    *(uint8_t*)0x7fff001feec1 = t335;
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
    *(uint8_t*)0x7fff001feee7 = t336;
    *(uint8_t*)0x7fff001feee6 = t337;
    *(uint8_t*)0x7fff001feee5 = t338;
    *(uint8_t*)0x7fff001feee4 = t339;
    *(uint8_t*)0x7fff001feee3 = t340;
    *(uint8_t*)0x7fff001feee2 = t341;
    *(uint8_t*)0x7fff001feee1 = t342;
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
    *(uint8_t*)0x7fff001feeff = t343;
    *(uint8_t*)0x7fff001feefe = t344;
    *(uint8_t*)0x7fff001feefd = t345;
    *(uint8_t*)0x7fff001feefc = t346;
    *(uint8_t*)0x7fff001feefb = t347;
    *(uint8_t*)0x7fff001feefa = t348;
    *(uint8_t*)0x7fff001feef9 = t349;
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
    *(uint8_t*)0x7fff001fef0f = t350;
    *(uint8_t*)0x7fff001fef0e = t351;
    *(uint8_t*)0x7fff001fef0d = t352;
    *(uint8_t*)0x7fff001fef0c = t353;
    *(uint8_t*)0x7fff001fef0b = t354;
    *(uint8_t*)0x7fff001fef0a = t355;
    *(uint8_t*)0x7fff001fef09 = t356;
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
    *(uint8_t*)0x7fff001fef37 = t357;
    *(uint8_t*)0x7fff001fef36 = t358;
    *(uint8_t*)0x7fff001fef35 = t359;
    *(uint8_t*)0x7fff001fef34 = t360;
    *(uint8_t*)0x7fff001fef33 = t361;
    *(uint8_t*)0x7fff001fef32 = t362;
    *(uint8_t*)0x7fff001fef31 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef7f = t371;
    *(uint8_t*)0x7fff001fef7e = t372;
    *(uint8_t*)0x7fff001fef7d = t373;
    *(uint8_t*)0x7fff001fef7c = t374;
    *(uint8_t*)0x7fff001fef7b = t375;
    *(uint8_t*)0x7fff001fef7a = t376;
    *(uint8_t*)0x7fff001fef79 = t377;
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
    *(uint8_t*)0x7fff001fefbf = t378;
    *(uint8_t*)0x7fff001fefbe = t379;
    *(uint8_t*)0x7fff001fefbd = t380;
    *(uint8_t*)0x7fff001fefbc = t381;
    *(uint8_t*)0x7fff001fefbb = t382;
    *(uint8_t*)0x7fff001fefba = t383;
    *(uint8_t*)0x7fff001fefb9 = t384;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803daaf9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813345f1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813345ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181334611: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x181334623: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x181334638: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180c63aac: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c63ae9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5cdc5d8eb161bb8b;

    // 0x180c63aec: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180c63afc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5cdc5d8eb161bb8c;

    // 0x180c63b05: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2882;

    // 0x180c63b15: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xaede26a355008298;

    // 0x180c63b1b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2914;

    // 0x180c63b2b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xaede26a355008297;

    // 0x180c63b34: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2944;

    // 0x180c63bbc: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x18;
    *(uint8_t*)0x7fff001fed4e = 0xb2;
    *(uint8_t*)0x7fff001fed4d = 0x8f;
    *(uint8_t*)0x7fff001fed4c = 0x98;
    *(uint8_t*)0x7fff001fed4b = 0x25;
    *(uint8_t*)0x7fff001fed4a = 0xb0;
    *(uint8_t*)0x7fff001fed49 = 0xcc;
    *(uint64_t*)0x7fff001fed48 = v3016;

    // 0x180c63be5: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3072;

    // 0x180c63c3e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8df01980e433edca;

    // 0x180c63c4e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3273;

    // 0x180c63c6d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xc9;
    *(uint8_t*)0x7fff001fecd6 = 0xe5;
    *(uint8_t*)0x7fff001fecd5 = 0x9f;
    *(uint8_t*)0x7fff001fecd4 = 0x8d;
    *(uint8_t*)0x7fff001fecd3 = 0x23;
    *(uint8_t*)0x7fff001fecd2 = 0x5b;
    *(uint8_t*)0x7fff001fecd1 = 0x4b;
    *(uint64_t*)0x7fff001fecd0 = v3297;

    // 0x180c63c87: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3322;

    // 0x180c63c92: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x8;
    *(uint8_t*)0x7fff001fed56 = 0xdd;
    *(uint8_t*)0x7fff001fed55 = 0x37;
    *(uint8_t*)0x7fff001fed54 = 0x9;
    *(uint8_t*)0x7fff001fed53 = 0xee;
    *(uint8_t*)0x7fff001fed52 = 0xc;
    *(uint8_t*)0x7fff001fed51 = 0x2b;
    *(uint64_t*)0x7fff001fed50 = v3341;

    // 0x180c63c9e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t385;
    *(uint8_t*)0x7fff001fed1e = t386;
    *(uint8_t*)0x7fff001fed1d = t387;
    *(uint8_t*)0x7fff001fed1c = t388;
    *(uint8_t*)0x7fff001fed1b = t389;
    *(uint8_t*)0x7fff001fed1a = t390;
    *(uint8_t*)0x7fff001fed19 = t391;
    *(uint64_t*)0x7fff001fed18 = v3354;

    // 0x180c63caa: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t392;
    *(uint8_t*)0x7fff001fed2e = t393;
    *(uint8_t*)0x7fff001fed2d = t394;
    *(uint8_t*)0x7fff001fed2c = t395;
    *(uint8_t*)0x7fff001fed2b = t396;
    *(uint8_t*)0x7fff001fed2a = t397;
    *(uint8_t*)0x7fff001fed29 = t398;
    *(uint64_t*)0x7fff001fed28 = v3367;

    // 0x180c63cb6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t399;
    *(uint8_t*)0x7fff001fed26 = t400;
    *(uint8_t*)0x7fff001fed25 = t401;
    *(uint8_t*)0x7fff001fed24 = t402;
    *(uint8_t*)0x7fff001fed23 = t403;
    *(uint8_t*)0x7fff001fed22 = t404;
    *(uint8_t*)0x7fff001fed21 = t405;
    *(uint64_t*)0x7fff001fed20 = v3380;

    // 0x180c63cc5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t406;
    *(uint8_t*)0x7fff001fed16 = t407;
    *(uint8_t*)0x7fff001fed15 = t408;
    *(uint8_t*)0x7fff001fed14 = t409;
    *(uint8_t*)0x7fff001fed13 = t410;
    *(uint8_t*)0x7fff001fed12 = t411;
    *(uint8_t*)0x7fff001fed11 = t412;
    *(uint64_t*)0x7fff001fed10 = v3393;

    // 0x180c63cd4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t413;
    *(uint8_t*)0x7fff001fed5e = t414;
    *(uint8_t*)0x7fff001fed5d = t415;
    *(uint8_t*)0x7fff001fed5c = t416;
    *(uint8_t*)0x7fff001fed5b = t417;
    *(uint8_t*)0x7fff001fed5a = t418;
    *(uint8_t*)0x7fff001fed59 = t419;
    *(uint64_t*)0x7fff001fed58 = v3406;

    // 0x180c63ce3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3419;

    // 0x180c63cf2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t420;
    *(uint8_t*)0x7fff001fed86 = t421;
    *(uint8_t*)0x7fff001fed85 = t422;
    *(uint8_t*)0x7fff001fed84 = t423;
    *(uint8_t*)0x7fff001fed83 = t424;
    *(uint8_t*)0x7fff001fed82 = t425;
    *(uint8_t*)0x7fff001fed81 = t426;
    *(uint64_t*)0x7fff001fed80 = v3432;

    // 0x180c63d01: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v3445;

    // 0x180c63d15: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3460;

    // 0x180c63d24: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3473;

    // 0x180c63d33: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x72;
    *(uint8_t*)0x7fff001fed96 = 0x69;
    *(uint8_t*)0x7fff001fed95 = 0x63;
    *(uint8_t*)0x7fff001fed94 = 0x7e;
    *(uint8_t*)0x7fff001fed93 = 0x24;
    *(uint8_t*)0x7fff001fed92 = 0xd1;
    *(uint8_t*)0x7fff001fed91 = 0x91;
    *(uint64_t*)0x7fff001fed90 = v3486;

    // 0x180c63d3f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3499;

    // 0x180c63d4e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x180c63d55: mov qword ptr [rax + r13], r13
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x180c63d69: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xeb;
    *(uint8_t*)0x7fff001fecfe = 0xe0;
    *(uint8_t*)0x7fff001fecfd = 0x31;
    *(uint8_t*)0x7fff001fecfc = 0x7f;
    *(uint8_t*)0x7fff001fecfb = 0xdc;
    *(uint8_t*)0x7fff001fecfa = 0xcb;
    *(uint8_t*)0x7fff001fecf9 = 0xd;
    *(uint64_t*)0x7fff001fecf8 = v3542;

    // 0x180c63d7d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x17;
    *(uint8_t*)0x7fff001fecf6 = 0x9f;
    *(uint8_t*)0x7fff001fecf5 = 0x34;
    *(uint8_t*)0x7fff001fecf4 = 0x7b;
    *(uint8_t*)0x7fff001fecf3 = 0xac;
    *(uint8_t*)0x7fff001fecf2 = 0xd0;
    *(uint8_t*)0x7fff001fecf1 = 0x6e;
    *(uint64_t*)0x7fff001fecf0 = v3562;

    // 0x180c63d87: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t434;
    *(uint8_t*)0x7fff001fed06 = t435;
    *(uint8_t*)0x7fff001fed05 = t436;
    *(uint8_t*)0x7fff001fed04 = t437;
    *(uint8_t*)0x7fff001fed03 = t438;
    *(uint8_t*)0x7fff001fed02 = t439;
    *(uint8_t*)0x7fff001fed01 = t440;
    *(uint64_t*)0x7fff001fed00 = v3581;

    // 0x180c63da9: cmp rcx, rax
    *(bytes<0>*)<sym> = v3613;

    // 0x180c63dc4: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xde;
    *(uint8_t*)0x7fff001fedee = 0xd3;
    *(uint8_t*)0x7fff001feded = 0xdc;
    *(uint8_t*)0x7fff001fedec = 0xfa;
    *(uint8_t*)0x7fff001fedeb = 0x76;
    *(uint8_t*)0x7fff001fedea = 0x54;
    *(uint8_t*)0x7fff001fede9 = 0x1f;
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x180c63dd1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t441;
    *(uint8_t*)0x7fff001fede6 = t442;
    *(uint8_t*)0x7fff001fede5 = t443;
    *(uint8_t*)0x7fff001fede4 = t444;
    *(uint8_t*)0x7fff001fede3 = t445;
    *(uint8_t*)0x7fff001fede2 = t446;
    *(uint8_t*)0x7fff001fede1 = t447;
    *(uint64_t*)0x7fff001fede0 = v3681;

    // 0x180c63de5: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3174;

    // 0x180c63df6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t448;
    *(uint8_t*)0x7fff001fee06 = t449;
    *(uint8_t*)0x7fff001fee05 = t450;
    *(uint8_t*)0x7fff001fee04 = t451;
    *(uint8_t*)0x7fff001fee03 = t452;
    *(uint8_t*)0x7fff001fee02 = t453;
    *(uint8_t*)0x7fff001fee01 = t454;
    *(uint64_t*)0x7fff001fee00 = v3741;

    // 0x180c63e0a: mov eax, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x180c63e0c: and eax, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x180c63e0f: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t457;
    *(uint8_t*)0x7fff001fedca = t458;
    *(uint8_t*)0x7fff001fedc9 = t459;
    *(uint32_t*)0x7fff001fedc8 = v3779;

    // 0x180c63e17: lea r14d, [rsi + rax]
    *(bytes<0>*)<sym> = t460;

    // 0x180c63e1b: and r14d, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x180c63e1e: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x180c63e2f: mov ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x180c63e31: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t463;
    *(uint8_t*)0x7fff001fee16 = t464;
    *(uint8_t*)0x7fff001fee15 = t465;
    *(uint8_t*)0x7fff001fee14 = t466;
    *(uint8_t*)0x7fff001fee13 = t467;
    *(uint8_t*)0x7fff001fee12 = t468;
    *(uint8_t*)0x7fff001fee11 = t469;
    *(uint64_t*)0x7fff001fee10 = v3822;

    // 0x180c63e35: and ecx, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x180c63e38: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t471;
    *(uint8_t*)0x7fff001fed9a = t472;
    *(uint8_t*)0x7fff001fed99 = t473;
    *(uint32_t*)0x7fff001fed98 = v3843;

    // 0x180c63e40: cmp r14d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x180c63e46: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t475;

    // 0x180c63e49: lea r11d, [rax + r10]
    *(bytes<0>*)<sym> = t476;

    // 0x180c63e5d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t477;
    *(uint8_t*)0x7fff001fedfe = t478;
    *(uint8_t*)0x7fff001fedfd = t479;
    *(uint8_t*)0x7fff001fedfc = t480;
    *(uint8_t*)0x7fff001fedfb = t481;
    *(uint8_t*)0x7fff001fedfa = t482;
    *(uint8_t*)0x7fff001fedf9 = t483;
    *(uint64_t*)0x7fff001fedf8 = v3820;

    // 0x180c63e65: mov edx, r12d
    *(bytes<0>*)<sym> = t484;

    // 0x180c63e68: and edx, r10d
    *(bytes<0>*)<sym> = t485;

    // 0x180c63e6b: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = t486;
    *(uint8_t*)0x7fff001fee0a = t487;
    *(uint8_t*)0x7fff001fee09 = t488;
    *(uint32_t*)0x7fff001fee08 = v3922;

    // 0x180c63e71: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t489;

    // 0x180c63e7a: mov r15d, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x180c63e7d: and r15d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x180c63e80: not r11d
    *(bytes<0>*)<sym> = t492;

    // 0x180c63e86: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t493;

    // 0x180c63e91: or r15d, r13d
    *(bytes<0>*)<sym> = t494;

    // 0x180c63e94: add r15d, r12d
    *(bytes<0>*)<sym> = t495;

    // 0x180c63e97: lea eax, [r15 + r10]
    *(bytes<0>*)<sym> = t496;

    // 0x180c63ebf: xor r11d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x180c63ec2: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t498;

    // 0x180c63ecf: not eax
    *(bytes<0>*)<sym> = t499;

    // 0x180c63ed1: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t500;

    // 0x180c63ede: movzx eax, al
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x180c63f0a: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180c63f26: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180c63f29: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x10;

    // 0x180c63f4b: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180c63f4e: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c63f57: mov qword ptr [rbx + r9], rdx
    *(uint64_t*)0x7fff001fed60 = v4168;

    // 0x180c63f7b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4322;

    // 0x180c63f7f: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c63f92: mov qword ptr [rbx + rdi], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4168;

    // 0x180c63fbc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t503;
    *(uint8_t*)0x7fff001fedc6 = t504;
    *(uint8_t*)0x7fff001fedc5 = t505;
    *(uint8_t*)0x7fff001fedc4 = t506;
    *(uint8_t*)0x7fff001fedc3 = t507;
    *(uint8_t*)0x7fff001fedc2 = t508;
    *(uint8_t*)0x7fff001fedc1 = t509;
    *(uint64_t*)0x7fff001fedc0 = v4406;

    // 0x180c63fee: lea eax, [rdi + 0x1fffc0]
    *(bytes<0>*)<sym> = t510;

    // 0x180c63ff4: and eax, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x180c63ffa: cmp dword ptr [rbp - 0x68], eax
    *(bytes<0>*)<sym> = t512;

    // 0x180c64005: add esi, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x180c64008: add esi, r9d
    *(bytes<0>*)<sym> = t514;

    // 0x180c64014: and edx, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x180c64017: cmp dword ptr [rbp - 0x98], edx
    *(bytes<0>*)<sym> = t516;

    // 0x180c64023: movzx edx, r9b
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x180c64027: add r12d, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x180c6402a: add r12d, edx
    *(bytes<0>*)<sym> = t520;

    // 0x180c64044: and r9d, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x180c64047: cmp dword ptr [rbp - 0x28], r9d
    *(bytes<0>*)<sym> = t522;

    // 0x180c64058: movdqu xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x180c64065: movzx ecx, dl
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x180c6408b: cmp r14d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c640a2: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c640c0: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c640de: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t525;
    *(uint8_t*)0x7fff001fee06 = t526;
    *(uint8_t*)0x7fff001fee05 = t527;
    *(uint8_t*)0x7fff001fee04 = t528;
    *(uint8_t*)0x7fff001fee03 = t529;
    *(uint8_t*)0x7fff001fee02 = t530;
    *(uint8_t*)0x7fff001fee01 = t531;
    *(uint64_t*)0x7fff001fee00 = v4462;

    // 0x180c640ec: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4866;

    // 0x180c64104: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4895;

    // 0x180c64147: cmp eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180c6415e: cmp ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c64172: cmp dword ptr [rbp - 8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c641ea: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xc0;
    *(uint8_t*)0x7fff001feda6 = 0xd1;
    *(uint8_t*)0x7fff001feda5 = 0x3f;
    *(uint8_t*)0x7fff001feda4 = 0x17;
    *(uint8_t*)0x7fff001feda3 = 0xfb;
    *(uint8_t*)0x7fff001feda2 = 0x60;
    *(uint8_t*)0x7fff001feda1 = 0x1e;
    *(uint64_t*)0x7fff001feda0 = v5186;

    // 0x180c6430d: mov qword ptr [r14 + rcx], rsi
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v5499;

    // 0x180c64325: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xca6de2901e4a39eb;

    // 0x180c6433d: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint128_t*)0x28 = 0x0;

    // 0x180c64357: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5573;

    // 0x180c64387: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xf0;
    *(uint8_t*)0x7fff001fedae = 0x1e;
    *(uint8_t*)0x7fff001fedad = 0xc5;
    *(uint8_t*)0x7fff001fedac = 0x62;
    *(uint8_t*)0x7fff001fedab = 0x7a;
    *(uint8_t*)0x7fff001fedaa = 0xd2;
    *(uint8_t*)0x7fff001feda9 = 0x67;
    *(uint64_t*)0x7fff001feda8 = v5642;

    // 0x180c643bb: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5542;

    // 0x180c643c5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5567;

    // 0x180c643de: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5767;

    // 0x180c64401: cmp rax, rcx
    *(bytes<0>*)<sym> = v5743;

    // 0x180c64408: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c64487: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5996;

    // 0x180c644ce: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6083;

    // 0x180c6451a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c64521: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6194;

    // 0x180c6455a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6253;

    // 0x180c6466e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t532;

    // 0x180c6469d: movzx eax, al
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x180c646a0: and r10d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x180c646a3: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t536;
    *(uint8_t*)0x7fff001fed3e = t537;
    *(uint8_t*)0x7fff001fed3d = t538;
    *(uint8_t*)0x7fff001fed3c = t539;
    *(uint8_t*)0x7fff001fed3b = t540;
    *(uint8_t*)0x7fff001fed3a = t541;
    *(uint8_t*)0x7fff001fed39 = t542;
    *(uint64_t*)0x7fff001fed38 = v6650;

    // 0x180c646b4: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t543;
    *(uint8_t*)0x7fff001fedb6 = t544;
    *(uint8_t*)0x7fff001fedb5 = t545;
    *(uint8_t*)0x7fff001fedb4 = t546;
    *(uint8_t*)0x7fff001fedb3 = t547;
    *(uint8_t*)0x7fff001fedb2 = t548;
    *(uint8_t*)0x7fff001fedb1 = t549;
    *(uint64_t*)0x7fff001fedb0 = v6679;

    // 0x180c646be: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0xd9;
    *(uint8_t*)0x7fff001fed46 = 0xf;
    *(uint8_t*)0x7fff001fed45 = 0xd5;
    *(uint8_t*)0x7fff001fed44 = 0x59;
    *(uint8_t*)0x7fff001fed43 = 0xf8;
    *(uint8_t*)0x7fff001fed42 = 0x99;
    *(uint8_t*)0x7fff001fed41 = 0x33;
    *(uint64_t*)0x7fff001fed40 = v5799;

    // 0x180c646c8: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v6506;

    // 0x180c646e4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6759;

    // 0x180c6476a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6915;

    // 0x180c6477f: cmp rax, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x180c647c3: cmp r9, rax
    *(bytes<0>*)<sym> = t551;

    // 0x180c647c9: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t552;
    *(uint8_t*)0x7fff001fee2e = t552;

    // 0x180c64805: cmp r9, rax
    *(bytes<0>*)<sym> = t553;

    // 0x180c6480c: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t554;
    *(uint8_t*)0x7fff001fee2f = t554;

    // 0x180c64887: movzx r11d, bl
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x180c6488b: and r11d, r14d
    *(bytes<0>*)<sym> = t557;

    // 0x180c6488e: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t558;
    *(uint8_t*)0x7fff001fee16 = t559;
    *(uint8_t*)0x7fff001fee15 = t560;
    *(uint8_t*)0x7fff001fee14 = t561;
    *(uint8_t*)0x7fff001fee13 = t562;
    *(uint8_t*)0x7fff001fee12 = t563;
    *(uint8_t*)0x7fff001fee11 = t564;
    *(uint64_t*)0x7fff001fee10 = v7274;

    // 0x180c6489c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t565;
    *(uint8_t*)0x7fff001fee0e = t566;
    *(uint8_t*)0x7fff001fee0d = t567;
    *(uint8_t*)0x7fff001fee0c = t568;
    *(uint8_t*)0x7fff001fee0b = t569;
    *(uint8_t*)0x7fff001fee0a = t570;
    *(uint8_t*)0x7fff001fee09 = t571;
    *(uint64_t*)0x7fff001fee08 = v7296;

    // 0x180c648ef: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = t572;
    *(uint8_t*)0x7fff001fee46 = t573;
    *(uint8_t*)0x7fff001fee45 = t574;
    *(uint8_t*)0x7fff001fee44 = t575;
    *(uint8_t*)0x7fff001fee43 = t576;
    *(uint8_t*)0x7fff001fee42 = t577;
    *(uint8_t*)0x7fff001fee41 = t578;
    *(uint64_t*)0x7fff001fee40 = v7304;

    // 0x180c648f5: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t579;
    *(uint8_t*)0x7fff001fee7e = t580;
    *(uint8_t*)0x7fff001fee7d = t581;
    *(uint8_t*)0x7fff001fee7c = t582;
    *(uint8_t*)0x7fff001fee7b = t583;
    *(uint8_t*)0x7fff001fee7a = t584;
    *(uint8_t*)0x7fff001fee79 = t585;
    *(uint64_t*)0x7fff001fee78 = v7402;

    // 0x180c64982: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t586;
    *(uint8_t*)0x7fff001feebe = t587;
    *(uint8_t*)0x7fff001feebd = t588;
    *(uint8_t*)0x7fff001feebc = t589;
    *(uint8_t*)0x7fff001feebb = t590;
    *(uint8_t*)0x7fff001feeba = t591;
    *(uint8_t*)0x7fff001feeb9 = t592;
    *(uint64_t*)0x7fff001feeb8 = v7606;

    // 0x180c64a40: mov qword ptr [r14 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t593;
    *(uint8_t*)0x7fff001feec6 = t594;
    *(uint8_t*)0x7fff001feec5 = t595;
    *(uint8_t*)0x7fff001feec4 = t596;
    *(uint8_t*)0x7fff001feec3 = t597;
    *(uint8_t*)0x7fff001feec2 = t598;
    *(uint8_t*)0x7fff001feec1 = t599;
    *(uint64_t*)0x7fff001feec0 = v7829;

    // 0x180c64a84: mov qword ptr [r14 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t600;
    *(uint8_t*)0x7fff001feefe = t601;
    *(uint8_t*)0x7fff001feefd = t602;
    *(uint8_t*)0x7fff001feefc = t603;
    *(uint8_t*)0x7fff001feefb = t604;
    *(uint8_t*)0x7fff001feefa = t605;
    *(uint8_t*)0x7fff001feef9 = t606;
    *(uint64_t*)0x7fff001feef8 = v7907;

    // 0x180c64ab2: mov qword ptr [r14 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t607;
    *(uint8_t*)0x7fff001fef36 = t608;
    *(uint8_t*)0x7fff001fef35 = t609;
    *(uint8_t*)0x7fff001fef34 = t610;
    *(uint8_t*)0x7fff001fef33 = t611;
    *(uint8_t*)0x7fff001fef32 = t612;
    *(uint8_t*)0x7fff001fef31 = t613;
    *(uint64_t*)0x7fff001fef30 = v7972;

    // 0x180c64acd: mov qword ptr [r14 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t614;
    *(uint8_t*)0x7fff001fef3e = t615;
    *(uint8_t*)0x7fff001fef3d = t616;
    *(uint8_t*)0x7fff001fef3c = t617;
    *(uint8_t*)0x7fff001fef3b = t618;
    *(uint8_t*)0x7fff001fef3a = t619;
    *(uint8_t*)0x7fff001fef39 = t620;
    *(uint64_t*)0x7fff001fef38 = v8007;

    // 0x180c64b00: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t621;
    *(uint8_t*)0x7fff001fef66 = t622;
    *(uint8_t*)0x7fff001fef65 = t623;
    *(uint8_t*)0x7fff001fef64 = t624;
    *(uint8_t*)0x7fff001fef63 = t625;
    *(uint8_t*)0x7fff001fef62 = t626;
    *(uint8_t*)0x7fff001fef61 = t627;
    *(uint64_t*)0x7fff001fef60 = v8079;

    // 0x180c64b5b: movzx esi, cl
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x180c64b5e: and esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t630;

    // 0x180c64b80: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8151;

    // 0x180c64b87: mov qword ptr [r14 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v8254;

    // 0x180c64b8e: mov qword ptr [r14 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8246;

    // 0x180c64c02: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t631;
    *(uint8_t*)0x7fff001fefde = t632;
    *(uint8_t*)0x7fff001fefdd = t633;
    *(uint8_t*)0x7fff001fefdc = t634;
    *(uint8_t*)0x7fff001fefdb = t635;
    *(uint8_t*)0x7fff001fefda = t636;
    *(uint8_t*)0x7fff001fefd9 = t637;
    *(uint64_t*)0x7fff001fefd8 = v8385;

    // 0x180c64c5d: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t638;
    *(uint8_t*)0x7fff001fefe6 = t639;
    *(uint8_t*)0x7fff001fefe5 = t640;
    *(uint8_t*)0x7fff001fefe4 = t641;
    *(uint8_t*)0x7fff001fefe3 = t642;
    *(uint8_t*)0x7fff001fefe2 = t643;
    *(uint8_t*)0x7fff001fefe1 = t644;
    *(uint64_t*)0x7fff001fefe0 = v8478;

    // 0x180c64d00: mov qword ptr [r14 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t645;
    *(uint8_t*)0x7fff001fefee = t646;
    *(uint8_t*)0x7fff001fefed = t647;
    *(uint8_t*)0x7fff001fefec = t648;
    *(uint8_t*)0x7fff001fefeb = t649;
    *(uint8_t*)0x7fff001fefea = t650;
    *(uint8_t*)0x7fff001fefe9 = t651;
    *(uint64_t*)0x7fff001fefe8 = v8661;

    // 0x180c64d35: mov qword ptr [r14 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8716;

    // 0x1803f4262: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1803f4267;

    // 0x1803f426f: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1803f4274;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t652;
    *(uint8_t*)0x7fff001feff6 = t653;
    *(uint8_t*)0x7fff001feff5 = t654;
    *(uint8_t*)0x7fff001feff4 = t655;
    *(uint8_t*)0x7fff001feff3 = t656;
    *(uint8_t*)0x7fff001feff2 = t657;
    *(uint8_t*)0x7fff001feff1 = t658;
    *(uint64_t*)0x7fff001feff0 = v8981;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t659;
    *(uint8_t*)0x7fff001fefee = t660;
    *(uint8_t*)0x7fff001fefed = t661;
    *(uint8_t*)0x7fff001fefec = t662;
    *(uint8_t*)0x7fff001fefeb = t663;
    *(uint8_t*)0x7fff001fefea = t664;
    *(uint8_t*)0x7fff001fefe9 = t665;
    *(uint64_t*)0x7fff001fefe8 = v8985;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = t666;
    *(uint8_t*)0x7fff001fefe6 = t667;
    *(uint8_t*)0x7fff001fefe5 = t668;
    *(uint8_t*)0x7fff001fefe4 = t669;
    *(uint8_t*)0x7fff001fefe3 = t670;
    *(uint8_t*)0x7fff001fefe2 = t671;
    *(uint8_t*)0x7fff001fefe1 = t672;
    *(uint64_t*)0x7fff001fefe0 = v8995;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v9001;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t680;
    *(uint8_t*)0x7fff001fefd6 = t681;
    *(uint8_t*)0x7fff001fefd5 = t682;
    *(uint8_t*)0x7fff001fefd4 = t683;
    *(uint8_t*)0x7fff001fefd3 = t684;
    *(uint8_t*)0x7fff001fefd2 = t685;
    *(uint8_t*)0x7fff001fefd1 = t686;
    *(uint64_t*)0x7fff001fefd0 = v8959;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t687;
    *(uint8_t*)0x7fff001fefce = t688;
    *(uint8_t*)0x7fff001fefcd = t689;
    *(uint8_t*)0x7fff001fefcc = t690;
    *(uint8_t*)0x7fff001fefcb = t691;
    *(uint8_t*)0x7fff001fefca = t692;
    *(uint8_t*)0x7fff001fefc9 = t693;
    *(uint64_t*)0x7fff001fefc8 = v8993;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;
```

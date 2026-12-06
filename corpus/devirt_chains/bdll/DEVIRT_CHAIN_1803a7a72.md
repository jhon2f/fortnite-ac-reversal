# Devirtualized pseudocode — chain bdll_1803a7a72

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a7a72` |
| seed | `0x54aec601e3d8d686` |
| insns_emulated | `10000` |
| expected_insns | `1136` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x44c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1054 |
| raw mem_writes | 18894 |
| stmts after lifting | 19948 |
| constant-only writes before fold | 18925 |
| constant-only writes after fold  | 18925 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 18261 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x44c6
```

## CSE common sub-expressions

```
    t1 = (v2858 - v2792)
    t2 = (v2868 - v2800)
    t3 = (v2880 + v2872)
    t4 = (v2800 + v2792)
    t5 = (v3447 - v3440)
    t6 = (v3457 + v3449)
    t7 = (v3440 + v2792)
    t8 = (v3522 - v3515)
    t9 = (v3543 + v3535)
   t10 = (v3515 + v2792)
   t11 = (v3659 + v3565)
   t12 = (v3682 + v3581)
   t13 = (v3646 + v2870)
   t14 = (v4021 - v3669)
   t15 = (v4033 + v4023)
   t16 = (v4023 - v4336)
   t17 = (v4395 + v4345)
   t18 = (v4727 - v4628)
   t19 = (v4751 + v4735)
   t20 = (v4033 + v2870)
   t21 = (v4781 - v4628)
   t22 = (v4014 + v4797)
   t23 = (v4799 + v4628)
   t24 = (v4797 - v4857)
   t25 = (v4859 + v4850)
   t26 = (v4875 + v4867)
   t27 = (v5606 ^ v5602)
   t28 = (v5608 * v5602)
   t29 = (v5619 >> 0x3c)
   t30 = (v5628 >> 0x20)
   t31 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t32 = (v5637 ^ v5615)
   t33 = (v5653 ^ v5651)
   t34 = (v5655 * v5651)
   t35 = (v5666 >> 0x3c)
   t36 = (v5675 >> 0x20)
   t37 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t38 = (v5644 * v5602)
   t39 = (v5684 ^ v5662)
   t40 = (v5695 * v5651)
   t41 = (v5691 ^ v5702)
   t42 = (v5715 ^ v5713)
   t43 = (v5717 * v5713)
   t44 = (v5728 >> 0x3c)
   t45 = (v5737 >> 0x20)
   t46 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
   t47 = (v5753 ^ v5706)
   t48 = (v5746 ^ v5724)
   t49 = (v5762 * v5713)
   t50 = (v5769 ^ v5702)
   t51 = (v5780 ^ v5773)
   t52 = (v5782 | v5755)
   t53 = concat(0x7079fd, ((v5851 == 1) ? 0x1 : 0x0))
   t54 = (v5864 ^ v5862)
   t55 = (v5866 * v5862)
   t56 = (v5877 >> 0x3c)
   t57 = (v5886 >> 0x20)
   t58 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
   t59 = (v5895 ^ v5873)
   t60 = (v5902 * v5862)
   t61 = (v5909 ^ v5702)
   t62 = concat(0x0, ((v5928 == 1) ? 0x1 : 0x0))
   t63 = (v5958 ^ v5956)
   t64 = (v5960 * v5956)
   t65 = (v5971 >> 0x3c)
   t66 = (v5980 >> 0x20)
   t67 = (v5982 >> (zext<64>(extract<7:0>(v5973)) & 0x3f))
   t68 = (v5989 ^ v5967)
   t69 = (v5996 * v5956)
   t70 = (v6003 ^ v5702)
   t71 = (v6051 + v6043)
   t72 = zext<?>(v6102)
   t73 = zext<?>(v6107)
   t74 = zext<?>(v6115)
   t75 = zext<?>(v6124)
   t76 = zext<?>(v6129)
   t77 = (v6138 >> 0x16)
   t78 = (v6147 >> 0x16)
   t79 = zext<?>(v6156)
   t80 = zext<?>(v6166)
   t81 = zext<?>(v6169)
   t82 = zext<?>(v6177)
   t83 = zext<?>(v6185)
   t84 = (v6193 >> 0x17)
   t85 = zext<?>(v6202)
   t86 = zext<?>(v6205)
   t87 = (v6213 >> 0x17)
   t88 = zext<?>(v6222)
   t89 = concat(0x0, (((~(v6240) & ~(v6244)) == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((~(v6257) & ~(v6261)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v6265)
   t92 = zext<?>(v6276)
   t93 = zext<?>(v6284)
   t94 = zext<?>(v6293)
   t95 = zext<?>(v6302)
   t96 = (v6294 << 0x17)
   t97 = (v6186 | v6310)
   t98 = (v6324 >> 0x2d)
   t99 = (v6100 >> 0x2d)
  t100 = zext<?>(v6342)
  t101 = (v6350 >> 0x2e)
  t102 = (v6333 >> 0x2e)
  t103 = concat(0x0, (((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6383)
  t105 = concat(0x0, ((v6404 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v6408)
  t107 = zext<?>(v6416)
  t108 = concat(0x0, (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v6464)
  t110 = zext<?>(v6473)
  t111 = concat(0x0, ((v6494 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v6498)
  t113 = zext<?>(v6506)
  t114 = zext<?>(v6514)
  t115 = zext<?>(v6523)
  t116 = zext<?>(v6532)
  t117 = zext<?>(v6541)
  t118 = (v6550 & v6317)
  t119 = (v6542 << 0x2e)
  t120 = (v6552 | v6559)
  t121 = (v6720 - v6566)
  t122 = (v6730 + v6566)
  t123 = (v6566 - v6753)
  t124 = (v6769 - v6753)
  t125 = (v6877 - v6827)
  t126 = (v6926 + v6753)
  t127 = (v6928 - v3565)
  t128 = (v6944 + v6439)
  t129 = zext<?>(v6988)
  t130 = (v7003 >> 0x14)
  t131 = zext<?>(v7032)
  t132 = (v7049 & v7047)
  t133 = zext<?>(v7071)
  t134 = zext<?>(v7074)
  t135 = zext<?>(v7082)
  t136 = zext<?>(v7090)
  t137 = (v6991 >> 0x15)
  t138 = zext<?>(v7116)
  t139 = zext<?>(v7119)
  t140 = concat(0x0, (((~(v7136) & ~(v7140)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7161)
  t142 = (v7180 << 0x15)
  t143 = (v7091 | v7190)
  t144 = (v7098 >> 0x29)
  t145 = zext<?>(v7240)
  t146 = zext<?>(v7248)
  t147 = (v7256 >> 0x2a)
  t148 = zext<?>(v7285)
  t149 = zext<?>(v7294)
  t150 = concat(0x0, (((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v7326)
  t152 = concat(0x0, ((v7347 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7351)
  t154 = zext<?>(v7354)
  t155 = zext<?>(v7362)
  t156 = zext<?>(v7442)
  t157 = (v7461 << 0x2a)
  t158 = (v7197 & v7478)
  t159 = (v7480 | v7471)
  t160 = (v7505 >> 0x3f)
  t161 = zext<?>(v7514)
  t162 = (v7503 >> 0x3e)
  t163 = zext<?>(v7552)
  t164 = zext<?>(v7560)
  t165 = concat(0x1fff, (((~(v7572) & ~(v7576)) == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, (((v7347 == 1) ? 0x1 : 0x0) & v7323))
  t167 = concat(0x0, ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323)))
  t168 = concat(0x0, ((v7607 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((v7607 == 1) ? 0x1 : 0x0) & ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323))))
  t170 = concat(0x0, ((((v7607 == 1) ? 0x1 : 0x0) & ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323))) | (((~(v7572) & ~(v7576)) == 1) ? 0x1 : 0x0)))
  t171 = concat(0x0, (((((v7607 == 1) ? 0x1 : 0x0) & ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323))) | (((~(v7572) & ~(v7576)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7507)))
  t172 = zext<?>(v7709)
  t173 = (v7710 << 0x3f)
  t174 = ((extract<0:0>((v7487 >> 0x3f)) == 0) ? v7487 : (v7487 & (v7487 - 0x8000000000000000)))
  t175 = (v7720 | v7712)
  t176 = (v7729 & v7722)
  t177 = (v7738 >> 0x23)
  t178 = (v7740 * v7747)
  t179 = (v7747 >> 0x23)
  t180 = (v7753 * v7722)
  t181 = (v7760 + v7749)
  t182 = (v7731 * v7051)
  t183 = extract<127:64>((zext<?>(v7731) * zext<?>(v7051)))
  t184 = (v7777 << 0x23)
  t185 = (v7764 >> 0x1d)
  t186 = (v7779 + v7772)
  t187 = zext<?>(v7801)
  t188 = zext<?>(v7810)
  t189 = zext<?>(v7820)
  t190 = zext<?>(v7823)
  t191 = (v7831 >> 0x15)
  t192 = zext<?>(v7840)
  t193 = zext<?>(v7843)
  t194 = (v7851 >> 0x15)
  t195 = concat(0x0, (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7888)
  t197 = zext<?>(v7897)
  t198 = (v7898 << 0x15)
  t199 = (v7824 | v7908)
  t200 = zext<?>(v7924)
  t201 = (v7932 >> 0x2a)
  t202 = zext<?>(v7941)
  t203 = zext<?>(v7951)
  t204 = (v7959 >> 0x2a)
  t205 = zext<?>(v7968)
  t206 = zext<?>(v7971)
  t207 = concat(0x0, (((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, ((v8008 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v8012)
  t210 = zext<?>(v8015)
  t211 = zext<?>(v8023)
  t212 = zext<?>(v8031)
  t213 = (v7915 & v8040)
  t214 = zext<?>(v8049)
  t215 = zext<?>(v8058)
  t216 = (v8050 << 0x2a)
  t217 = (v8042 | v8066)
  t218 = (v7793 >> 0x3f)
  t219 = zext<?>(v8087)
  t220 = (v7818 >> 0x3f)
  t221 = concat(extract<63:8>(v8088), (extract<7:0>((v8080 + (v7811 * 0x2))) ^ extract<7:0>(v8090)))
  t222 = concat(extract<63:8>(v8183), (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))
  t224 = concat(0x0, ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0))))
  t225 = concat(0x0, ((v8217 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, (((v8217 == 1) ? 0x1 : 0x0) & ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))))
  t227 = concat(0x0, ((((v8217 == 1) ? 0x1 : 0x0) & ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))) | (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0)))
  t228 = concat(0x0, (((((v8217 == 1) ? 0x1 : 0x0) & ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))) | (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>((v8080 + (v7811 * 0x2))) ^ extract<7:0>(v8090))))
  t229 = zext<?>(v8243)
  t230 = (v8244 << 0x3f)
  t231 = ((extract<0:0>((v8073 >> 0x3f)) == 0) ? v8073 : (v8073 & (v8073 - 0x8000000000000000)))
  t232 = (v8254 | v8246)
  t233 = (v8263 - v8256)
  t234 = (v8423 - v8389)
  t235 = (v8465 + v8457)
  t236 = extract<63:56>(v2059)
  t237 = extract<55:48>(v2059)
  t238 = extract<47:40>(v2059)
  t239 = extract<39:32>(v2059)
  t240 = extract<31:24>(v2059)
  t241 = extract<23:16>(v2059)
  t242 = extract<15:8>(v2059)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2247)
  t293 = extract<55:48>(v2247)
  t294 = extract<47:40>(v2247)
  t295 = extract<39:32>(v2247)
  t296 = extract<31:24>(v2247)
  t297 = extract<23:16>(v2247)
  t298 = extract<15:8>(v2247)
  t299 = extract<63:56>(v2058)
  t300 = extract<55:48>(v2058)
  t301 = extract<47:40>(v2058)
  t302 = extract<39:32>(v2058)
  t303 = extract<31:24>(v2058)
  t304 = extract<23:16>(v2058)
  t305 = extract<15:8>(v2058)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v3293)
  t321 = extract<55:48>(v3293)
  t322 = extract<47:40>(v3293)
  t323 = extract<39:32>(v3293)
  t324 = extract<31:24>(v3293)
  t325 = extract<23:16>(v3293)
  t326 = extract<15:8>(v3293)
  t327 = extract<63:56>(v3306)
  t328 = extract<55:48>(v3306)
  t329 = extract<47:40>(v3306)
  t330 = extract<39:32>(v3306)
  t331 = extract<31:24>(v3306)
  t332 = extract<23:16>(v3306)
  t333 = extract<15:8>(v3306)
  t334 = extract<63:56>(v3319)
  t335 = extract<55:48>(v3319)
  t336 = extract<47:40>(v3319)
  t337 = extract<39:32>(v3319)
  t338 = extract<31:24>(v3319)
  t339 = extract<23:16>(v3319)
  t340 = extract<15:8>(v3319)
  t341 = extract<63:56>(v3332)
  t342 = extract<55:48>(v3332)
  t343 = extract<47:40>(v3332)
  t344 = extract<39:32>(v3332)
  t345 = extract<31:24>(v3332)
  t346 = extract<23:16>(v3332)
  t347 = extract<15:8>(v3332)
  t348 = extract<63:56>(v3345)
  t349 = extract<55:48>(v3345)
  t350 = extract<47:40>(v3345)
  t351 = extract<39:32>(v3345)
  t352 = extract<31:24>(v3345)
  t353 = extract<23:16>(v3345)
  t354 = extract<15:8>(v3345)
  t355 = extract<63:56>(v3358)
  t356 = extract<55:48>(v3358)
  t357 = extract<47:40>(v3358)
  t358 = extract<39:32>(v3358)
  t359 = extract<31:24>(v3358)
  t360 = extract<23:16>(v3358)
  t361 = extract<15:8>(v3358)
  t362 = extract<63:56>(v3371)
  t363 = extract<55:48>(v3371)
  t364 = extract<47:40>(v3371)
  t365 = extract<39:32>(v3371)
  t366 = extract<31:24>(v3371)
  t367 = extract<23:16>(v3371)
  t368 = extract<15:8>(v3371)
  t369 = extract<63:56>(v3397)
  t370 = extract<55:48>(v3397)
  t371 = extract<47:40>(v3397)
  t372 = extract<39:32>(v3397)
  t373 = extract<31:24>(v3397)
  t374 = extract<23:16>(v3397)
  t375 = extract<15:8>(v3397)
  t376 = extract<63:56>(v3410)
  t377 = extract<55:48>(v3410)
  t378 = extract<47:40>(v3410)
  t379 = extract<39:32>(v3410)
  t380 = extract<31:24>(v3410)
  t381 = extract<23:16>(v3410)
  t382 = extract<15:8>(v3410)
  t383 = extract<63:56>(v2870)
  t384 = extract<55:48>(v2870)
  t385 = extract<47:40>(v2870)
  t386 = extract<39:32>(v2870)
  t387 = extract<31:24>(v2870)
  t388 = extract<23:16>(v2870)
  t389 = extract<15:8>(v2870)
  t390 = extract<63:56>(v3565)
  t391 = extract<55:48>(v3565)
  t392 = extract<47:40>(v3565)
  t393 = extract<39:32>(v3565)
  t394 = extract<31:24>(v3565)
  t395 = extract<23:16>(v3565)
  t396 = extract<15:8>(v3565)
  t397 = extract<63:56>(v3724)
  t398 = extract<55:48>(v3724)
  t399 = extract<47:40>(v3724)
  t400 = extract<39:32>(v3724)
  t401 = extract<31:24>(v3724)
  t402 = extract<23:16>(v3724)
  t403 = extract<15:8>(v3724)
  t404 = extract<63:56>(v3984)
  t405 = extract<55:48>(v3984)
  t406 = extract<47:40>(v3984)
  t407 = extract<39:32>(v3984)
  t408 = extract<31:24>(v3984)
  t409 = extract<23:16>(v3984)
  t410 = extract<15:8>(v3984)
  t411 = extract<63:56>(v4827)
  t412 = extract<55:48>(v4827)
  t413 = extract<47:40>(v4827)
  t414 = extract<39:32>(v4827)
  t415 = extract<31:24>(v4827)
  t416 = extract<23:16>(v4827)
  t417 = extract<15:8>(v4827)
  t418 = (v5913 - v5920)
  t419 = extract<63:56>(v6007)
  t420 = extract<55:48>(v6007)
  t421 = extract<47:40>(v6007)
  t422 = extract<39:32>(v6007)
  t423 = extract<31:24>(v6007)
  t424 = extract<23:16>(v6007)
  t425 = extract<15:8>(v6007)
  t426 = extract<31:0>(v6100)
  t427 = (v6102 & extract<31:0>(v6105))
  t428 = (v6107 + v6107)
  t429 = extract<31:0>((v5604 + v6105))
  t430 = (v6124 - v6115)
  t431 = (extract<31:0>(v6149) & extract<31:0>(v6140))
  t432 = (v6166 & 0x7fffff)
  t433 = (v6124 & 0x7fffff)
  t434 = (v6129 & 0x7fffff)
  t435 = extract<31:0>(v6195)
  t436 = (v6202 & 0x7fffff)
  t437 = (extract<31:0>(v6195) + extract<31:0>(v6215))
  t438 = (v6169 - v6177)
  t439 = (v6185 - v6177)
  t440 = (v6222 + extract<31:0>(v6246))
  t441 = (v6265 & 0x7fffff)
  t442 = (v6265 - v6156)
  t443 = (v6284 - extract<31:0>(v6263))
  t444 = (0x7fffff & v6293)
  t445 = (extract<31:0>(v6335) & extract<31:0>(v6326))
  t446 = (v6205 - v6276)
  t447 = (extract<31:0>(v6215) + extract<31:0>(v6246))
  t448 = (v6383 & 0x7fffff)
  t449 = (extract<31:0>(v6406) & extract<31:0>(v6246))
  t450 = (v6408 | extract<31:0>(v6381))
  t451 = (v6302 - v6276)
  t452 = (v6156 + extract<31:0>(v6263))
  t453 = -(v6464)
  t454 = (v6473 & 0x7fffff)
  t455 = (extract<31:0>(v6496) & extract<31:0>(v6263))
  t456 = (v6498 | extract<31:0>(v6456))
  t457 = (v6506 + v6342)
  t458 = (extract<31:0>(v6359) + extract<31:0>(v6352))
  t459 = (v6523 + v6416)
  t460 = (v6532 - v6514)
  t461 = extract<63:56>(v6734)
  t462 = extract<55:48>(v6734)
  t463 = extract<47:40>(v6734)
  t464 = extract<39:32>(v6734)
  t465 = extract<31:24>(v6734)
  t466 = extract<23:16>(v6734)
  t467 = extract<15:8>(v6734)
  t468 = extract<63:56>(v6799)
  t469 = extract<55:48>(v6799)
  t470 = extract<47:40>(v6799)
  t471 = extract<39:32>(v6799)
  t472 = extract<31:24>(v6799)
  t473 = extract<23:16>(v6799)
  t474 = extract<15:8>(v6799)
  t475 = extract<63:56>(v6948)
  t476 = extract<55:48>(v6948)
  t477 = extract<47:40>(v6948)
  t478 = extract<39:32>(v6948)
  t479 = extract<31:24>(v6948)
  t480 = extract<23:16>(v6948)
  t481 = extract<15:8>(v6948)
  t482 = extract<31:0>(v6971)
  t483 = (extract<31:0>(v7028) & 0x1fffff)
  t484 = extract<31:24>(v7032)
  t485 = extract<23:16>(v7032)
  t486 = extract<15:8>(v7032)
  t487 = extract<63:56>(v7051)
  t488 = extract<55:48>(v7051)
  t489 = extract<47:40>(v7051)
  t490 = extract<39:32>(v7051)
  t491 = extract<31:24>(v7051)
  t492 = extract<23:16>(v7051)
  t493 = extract<15:8>(v7051)
  t494 = extract<31:0>(v7069)
  t495 = (v7071 & 0x1fffff)
  t496 = (v6988 & 0x1fffff)
  t497 = extract<31:0>(v7100)
  t498 = (extract<31:0>(v7100) & 0x1fffff)
  t499 = (v7074 - v7082)
  t500 = (v7116 + extract<31:0>(v7142))
  t501 = (v7161 & 0x1fffff)
  t502 = extract<31:0>(v7258)
  t503 = (extract<31:0>(v7258) & 0x1fffff)
  t504 = (v7119 - v7240)
  t505 = extract<31:0>(v7142)
  t506 = (v7326 & 0x1fffff)
  t507 = extract<31:0>(v7349)
  t508 = (v7351 & extract<31:0>(v7142))
  t509 = (v7354 | extract<31:0>(v7317))
  t510 = (v7285 + v7362)
  t511 = extract<31:0>(v7507)
  t512 = (v7442 & 0x1fffff)
  t513 = (v7294 - v7552)
  t514 = (v7362 & 0x1fffff)
  t515 = (((((v7607 == 1) ? 0x1 : 0x0) & ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323))) | (((~(v7572) & ~(v7576)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7507))
  t516 = zext<?>(v7708)
  t517 = ((extract<95:64>((zext<?>(v7731) * zext<?>(v7051))) + extract<31:0>(v7786)) + zext<?>(v7795))
  t518 = (v7801 & 0x3f)
  t519 = extract<31:0>((v7793 + v7818))
  t520 = (v7820 & 0x1fffff)
  t521 = extract<31:0>(v7833)
  t522 = (v7840 & 0x1fffff)
  t523 = (v7032 - v7823)
  t524 = (extract<31:0>(v7853) + extract<31:0>(v7875))
  t525 = (extract<31:0>(v7833) + v7888)
  t526 = (v7810 << 0x16)
  t527 = (extract<31:0>(v7934) | v7924)
  t528 = (v7897 & 0x1fffff)
  t529 = extract<31:0>(v7961)
  t530 = (v7968 & 0x1fffff)
  t531 = (v7843 - v7951)
  t532 = (v7888 & 0x1fffff)
  t533 = extract<31:0>(v8010)
  t534 = (v8012 & extract<31:0>(v7875))
  t535 = (v8015 | extract<31:0>(v7994))
  t536 = (v8023 + v7941)
  t537 = (extract<31:0>(v7961) + v8031)
  t538 = (0x1fffff & v8049)
  t539 = extract<31:0>((v8080 + (v7811 * 0x2)))
  t540 = (v7971 - v8058)
  t541 = extract<63:56>(v8131)
  t542 = extract<55:48>(v8131)
  t543 = extract<47:40>(v8131)
  t544 = extract<39:32>(v8131)
  t545 = extract<31:24>(v8131)
  t546 = extract<23:16>(v8131)
  t547 = extract<15:8>(v8131)
  t548 = extract<63:56>(v8157)
  t549 = extract<55:48>(v8157)
  t550 = extract<47:40>(v8157)
  t551 = extract<39:32>(v8157)
  t552 = extract<31:24>(v8157)
  t553 = extract<23:16>(v8157)
  t554 = extract<15:8>(v8157)
  t555 = extract<63:56>(v8183)
  t556 = extract<55:48>(v8183)
  t557 = extract<47:40>(v8183)
  t558 = extract<39:32>(v8183)
  t559 = extract<31:24>(v8183)
  t560 = extract<23:16>(v8183)
  t561 = extract<15:8>(v8183)
  t562 = (v8031 & 0x1fffff)
  t563 = (((((v8217 == 1) ? 0x1 : 0x0) & ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))) | (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>((v8080 + (v7811 * 0x2))) ^ extract<7:0>(v8090)))
  t564 = zext<?>(v8242)
  t565 = extract<63:56>(v8277)
  t566 = extract<55:48>(v8277)
  t567 = extract<47:40>(v8277)
  t568 = extract<39:32>(v8277)
  t569 = extract<31:24>(v8277)
  t570 = extract<23:16>(v8277)
  t571 = extract<15:8>(v8277)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801e1043: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805bbc6e: mov rbp, rsp
    rbp = v2770;

    // 0x1805bbc78: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x1805bbc80: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1805bbc88: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1805bbcc5: mov rbx, rdx
    rbx = v2854;

    // 0x1805bbccf: sub rdx, r15
    rdx = t1;

    // 0x1805bbcd2: mov rcx, rdx
    rcx = v2860;

    // 0x1805bbcd5: mov r13, rdx
    r13 = v2860;

    // 0x1805bbcd8: sub rcx, rax
    rcx = t2;

    // 0x1805bbce5: add rdx, rcx
    rdx = t3;

    // 0x1805bbcec: add rax, r15
    rax = t4;

    // 0x1805bbcef: add rax, rdx
    rax = v2894;

    // 0x1805bbcfc: mov rsi, r9
    rsi = v2794;

    // 0x1805bbcff: xor rsi, rdx
    rsi = v2910;

    // 0x1805bbd06: mov rcx, rsi
    rcx = v2921;

    // 0x1805bbd0d: mov r14, rsi
    r14 = v2921;

    // 0x1805bbd21: mov r8, r9
    r8 = v2794;

    // 0x1805bbd24: xor r8, rdi
    r8 = v2950;

    // 0x1805bbd2b: mov rcx, r8
    rcx = v2961;

    // 0x1805bbd32: mov r10, r8
    r10 = v2961;

    // 0x1805bbd5a: mov r8, rcx
    r8 = v3021;

    // 0x1805bbd75: mov rsi, r9
    rsi = v2794;

    // 0x1805bbd78: xor rsi, rdx
    rsi = v3041;

    // 0x1805bbd7f: mov rcx, rsi
    rcx = v3063;

    // 0x1805bbd86: mov rdi, rsi
    rdi = v3063;

    // 0x1805bbdc4: xor r9, rsi
    r9 = v3157;

    // 0x1805bbdcb: mov rcx, r9
    rcx = v3166;

    // 0x1805bbdd2: mov r8, r9
    r8 = v3166;

    // 0x1805bbe19: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1805bbe25: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1805bbe30: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1805bbe3c: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1805bbe48: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1805bbe54: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1805bbe63: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1805bbe72: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1805bbe7e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1805bbe99: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1805bbea8: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1805bbed9: mov rcx, r13
    rcx = v2870;

    // 0x1805bbedc: sub rcx, rax
    rcx = t5;

    // 0x1805bbee9: add rdx, rcx
    rdx = t6;

    // 0x1805bbef4: add rax, r15
    rax = t7;

    // 0x1805bbef7: add rax, rdx
    rax = v3482;

    // 0x1805bbf1c: mov rcx, r13
    rcx = v2870;

    // 0x1805bbf23: sub rcx, rax
    rcx = t8;

    // 0x1805bbf30: add rdx, rcx
    rdx = t9;

    // 0x1805bbf37: add rax, r15
    rax = t10;

    // 0x1805bbf3a: mov rsi, r15
    rsi = v2792;

    // 0x1805bbf3d: add rax, rdx
    rax = v3557;

    // 0x1805bbf7b: mov r15, r11
    r15 = v2796;

    // 0x1805bbf81: mov rbx, rdx
    rbx = v3621;

    // 0x1805bbf95: mov r11, rcx
    r11 = v3638;

    // 0x1805bbfa9: add rcx, rsi
    rcx = t11;

    // 0x1805bbfac: mov r9, rsi
    r9 = v3565;

    // 0x1805bbfb3: mov r8, rcx
    r8 = v3661;

    // 0x1805bbfc0: mov rdi, r14
    rdi = v3577;

    // 0x1805bbfc3: xor rdi, rdx
    rdi = v3684;

    // 0x1805bbfca: mov rcx, rdi
    rcx = v3695;

    // 0x1805bbfd1: mov rsi, rdi
    rsi = v3695;

    // 0x1805bbfdb: add r8, rax
    r8 = t12;

    // 0x1805bbff6: mov rdi, r14
    rdi = v3577;

    // 0x1805bbff9: xor rdi, rdx
    rdi = v3754;

    // 0x1805bc000: mov rcx, rdi
    rcx = v3765;

    // 0x1805bc007: mov rax, rdi
    rax = v3765;

    // 0x1805bc032: mov r8, r14
    r8 = v3577;

    // 0x1805bc035: xor r8, rdi
    r8 = v3821;

    // 0x1805bc03c: mov rcx, r8
    rcx = v3832;

    // 0x1805bc043: mov rsi, r8
    rsi = v3832;

    // 0x1805bc061: mov r8, r14
    r8 = v3577;

    // 0x1805bc064: xor r8, rdi
    r8 = v3879;

    // 0x1805bc06b: mov rcx, r8
    rcx = v3890;

    // 0x1805bc072: mov r10, r8
    r10 = v3890;

    // 0x1805bc0a3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2824;

    // 0x1805bc0a7: or rsi, rbx
    rsi = v3962;

    // 0x1805bc0ae: lea rdx, [r11 + r13]
    rdx = t13;

    // 0x1805bc0b2: imul rdx, rsi
    rdx = v3982;

    // 0x1805bc0c4: mov r10, r15
    r10 = v3619;

    // 0x1805bc0d5: sub rdi, r9
    rdi = t14;

    // 0x1805bc0ec: mov r15, r14
    r15 = v3577;

    // 0x1805bc0f3: mov rdx, r14
    rdx = v3577;

    // 0x1805bc0fa: mov rcx, r14
    rcx = v3577;

    // 0x1805bc193: lea r8, [r9 + rdi]
    r8 = t15;

    // 0x1805bc197: sub rdi, r12
    rdi = t16;

    // 0x1805bc1a4: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2794;

    // 0x1805bc1ab: mov r14, rbx
    r14 = v4355;

    // 0x1805bc1ae: xor r14, r11
    r14 = v4353;

    // 0x1805bc1b5: mov rcx, r14
    rcx = v4366;

    // 0x1805bc1bc: mov r10, r14
    r10 = v4366;

    // 0x1805bc1d0: add rsi, rdi
    rsi = t17;

    // 0x1805bc1e4: mov r11, rbx
    r11 = v4355;

    // 0x1805bc1e7: xor r11, rdi
    r11 = v4416;

    // 0x1805bc1ee: mov rcx, r11
    rcx = v4427;

    // 0x1805bc1f5: mov r14, r11
    r14 = v4427;

    // 0x1805bc220: mov rax, rbx
    rax = v4355;

    // 0x1805bc223: xor rax, r11
    rax = v4483;

    // 0x1805bc22a: mov rcx, rax
    rcx = v4494;

    // 0x1805bc231: mov r14, rax
    r14 = v4494;

    // 0x1805bc278: imul r8, rax
    r8 = v4343;

    // 0x1805bc28e: mov rdi, rbx
    rdi = v4355;

    // 0x1805bc291: xor rdi, rdx
    rdi = v4648;

    // 0x1805bc298: mov rcx, rdi
    rcx = v4659;

    // 0x1805bc29f: mov r11, rdi
    r11 = v4659;

    // 0x1805bc2cd: sub r12, r8
    r12 = t18;

    // 0x1805bc2d4: mov rdi, rcx
    rdi = v4720;

    // 0x1805bc2e1: add rax, rsi
    rax = v4749;

    // 0x1805bc2e4: add rax, r12
    rax = t19;

    // 0x1805bc2e7: add r9, qword ptr [rbp - 0x20]
    r9 = t20;

    // 0x1805bc2eb: mov r15, qword ptr [rbp - 0x38]
    r15 = v2856;

    // 0x1805bc2f3: sub r9, rax
    r9 = v4767;

    // 0x1805bc2f6: sub r9, r8
    r9 = t21;

    // 0x1805bc2f9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3565;

    // 0x1805bc2fd: add r13, rcx
    r13 = t22;

    // 0x1805bc300: add r13, r8
    r13 = t23;

    // 0x1805bc303: add r13, rax
    r13 = v4807;

    // 0x1805bc30b: add r13, r9
    r13 = v4815;

    // 0x1805bc31c: mov r12, qword ptr [rbp - 0x58]
    r12 = v3619;

    // 0x1805bc32a: sub rcx, rdx
    rcx = t24;

    // 0x1805bc32d: add rcx, rax
    rcx = t25;

    // 0x1805bc33a: add rsi, rcx
    rsi = t26;

    // 0x1805bc348: mov r11, rdi
    r11 = v4747;

    // 0x1805bc355: sub rax, rsi
    rax = v4904;

    // 0x1805bc358: imul rax, qword ptr [rbp - 0x28]
    rax = v4912;

    // 0x1805bc36b: mov rdx, rbx
    rdx = v4355;

    // 0x1805bc36e: xor rdx, rax
    rdx = v4935;

    // 0x1805bc375: mov rcx, rdx
    rcx = v4946;

    // 0x1805bc37c: mov rsi, rdx
    rsi = v4946;

    // 0x1805bc391: mov r9, rsi
    r9 = v4986;

    // 0x1805bc3a2: mov rax, rbx
    rax = v4355;

    // 0x1805bc3a5: xor rax, rsi
    rax = v5006;

    // 0x1805bc3ac: mov rcx, rax
    rcx = v5017;

    // 0x1805bc3b3: mov rdx, rax
    rdx = v5017;

    // 0x1805bc3ca: mov r8, rbx
    r8 = v4355;

    // 0x1805bc3cd: xor r8, rdi
    r8 = v5053;

    // 0x1805bc3d4: mov rcx, r8
    rcx = v5064;

    // 0x1805bc3db: mov rax, r8
    rax = v5064;

    // 0x1805bc3fd: mov rdi, rbx
    rdi = v4355;

    // 0x1805bc400: mov r14, rbx
    r14 = v4355;

    // 0x1805bc403: xor rdi, rsi
    rdi = v5115;

    // 0x1805bc40a: mov rcx, rdi
    rcx = v5128;

    // 0x1805bc411: mov r8, rdi
    r8 = v5128;

    // 0x1805bc46c: mov r13, r15
    r13 = v4775;

    // 0x1805bc480: sub rdx, rsi
    rdx = v5253;

    // 0x1805bc497: mov r8, r14
    r8 = v5119;

    // 0x1805bc49a: xor r8, rdi
    r8 = v5276;

    // 0x1805bc4a1: mov rcx, r8
    rcx = v5287;

    // 0x1805bc4a8: mov r9, r8
    r9 = v5287;

    // 0x1805bc4d6: mov rbx, r8
    rbx = v5360;

    // 0x1805bc4e3: mov r9, r14
    r9 = v5119;

    // 0x1805bc4e6: mov r15, r14
    r15 = v5119;

    // 0x1805bc4e9: xor r9, r8
    r9 = v5364;

    // 0x1805bc4f0: mov rcx, r9
    rcx = v5377;

    // 0x1805bc4f7: mov r14, r9
    r14 = v5377;

    // 0x1805bc519: add rdx, rsi
    rdx = v5227;

    // 0x1805bc51c: mov rsi, r14
    rsi = v5437;

    // 0x1805bc51f: sub rsi, rdx
    rsi = v5463;

    // 0x1805bc52c: mov r8, r15
    r8 = v5368;

    // 0x1805bc52f: xor r8, rdi
    r8 = v5473;

    // 0x1805bc536: mov rcx, r8
    rcx = v5484;

    // 0x1805bc53d: mov r9, r8
    r9 = v5484;

    // 0x1805bc570: add rax, rdx
    rax = v5455;

    // 0x1805bc573: mov rcx, r9
    rcx = v5552;

    // 0x1805bc576: sub rcx, rax
    rcx = v5582;

    // 0x1805bc590: mov r15, qword ptr [rbp - 0x50]
    r15 = v3358;

    // 0x1805bc594: mov r8, r15
    r8 = v5604;

    // 0x1805bc597: xor r8, rdi
    r8 = t27;

    // 0x1805bc59a: imul r8, rdi
    r8 = t28;

    // 0x1805bc59e: mov rcx, r8
    rcx = v5615;

    // 0x1805bc5a1: shr rcx, 0x3c
    rcx = t29;

    // 0x1805bc5a5: mov rsi, r8
    rsi = v5615;

    // 0x1805bc5a8: shr rsi, 0x20
    rsi = t30;

    // 0x1805bc5ac: shr rsi, cl
    rsi = t31;

    // 0x1805bc5af: xor rsi, r8
    rsi = t32;

    // 0x1805bc5bc: mov r9, r15
    r9 = v5604;

    // 0x1805bc5bf: xor r9, r8
    r9 = t33;

    // 0x1805bc5c2: imul r9, r8
    r9 = t34;

    // 0x1805bc5c6: mov rcx, r9
    rcx = v5662;

    // 0x1805bc5c9: shr rcx, 0x3c
    rcx = t35;

    // 0x1805bc5cd: mov r14, r9
    r14 = v5662;

    // 0x1805bc5d0: shr r14, 0x20
    r14 = t36;

    // 0x1805bc5d4: shr r14, cl
    r14 = t37;

    // 0x1805bc5d7: imul rsi, rdi
    rsi = t38;

    // 0x1805bc5db: xor r14, r9
    r14 = t39;

    // 0x1805bc5de: imul r14, r8
    r14 = t40;

    // 0x1805bc5e2: xor rsi, r14
    rsi = t41;

    // 0x1805bc5ef: mov r8, r15
    r8 = v5604;

    // 0x1805bc5f2: xor r8, rdi
    r8 = t42;

    // 0x1805bc5f5: imul r8, rdi
    r8 = t43;

    // 0x1805bc5f9: mov rcx, r8
    rcx = v5724;

    // 0x1805bc5fc: shr rcx, 0x3c
    rcx = t44;

    // 0x1805bc600: mov r9, r8
    r9 = v5724;

    // 0x1805bc603: shr r9, 0x20
    r9 = t45;

    // 0x1805bc607: shr r9, cl
    r9 = t46;

    // 0x1805bc614: xor rcx, rsi
    rcx = t47;

    // 0x1805bc617: xor r9, r8
    r9 = t48;

    // 0x1805bc61a: imul r9, rdi
    r9 = t49;

    // 0x1805bc61e: xor r9, r14
    r9 = t50;

    // 0x1805bc62b: xor r8, r9
    r8 = t51;

    // 0x1805bc632: mov rsi, r12
    rsi = v4848;

    // 0x1805bc63d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3621;

    // 0x1805bc65a: sub rsi, r11
    rsi = v5832;

    // 0x1805bc661: or r8, rcx
    r8 = t52;

    // 0x1805bc664: sete bl
    rbx = t53;

    // 0x1805bc674: mov r9, r15
    r9 = v5604;

    // 0x1805bc677: xor r9, r8
    r9 = t54;

    // 0x1805bc67a: imul r9, r8
    r9 = t55;

    // 0x1805bc67e: mov rcx, r9
    rcx = v5873;

    // 0x1805bc681: shr rcx, 0x3c
    rcx = t56;

    // 0x1805bc685: mov r10, r9
    r10 = v5873;

    // 0x1805bc688: shr r10, 0x20
    r10 = t57;

    // 0x1805bc68c: shr r10, cl
    r10 = t58;

    // 0x1805bc68f: xor r10, r9
    r10 = t59;

    // 0x1805bc692: imul r10, r8
    r10 = t60;

    // 0x1805bc696: xor r10, r14
    r10 = t61;

    // 0x1805bc6ab: sete dil
    rdi = t62;

    // 0x1805bc6b4: mov r10, rdi
    r10 = v5936;

    // 0x1805bc6c5: mov r9, r15
    r9 = v5604;

    // 0x1805bc6c8: xor r9, r8
    r9 = t63;

    // 0x1805bc6cb: imul r9, r8
    r9 = t64;

    // 0x1805bc6cf: mov rcx, r9
    rcx = v5967;

    // 0x1805bc6d2: shr rcx, 0x3c
    rcx = t65;

    // 0x1805bc6d6: mov rdi, r9
    rdi = v5967;

    // 0x1805bc6d9: shr rdi, 0x20
    rdi = t66;

    // 0x1805bc6dd: shr rdi, cl
    rdi = t67;

    // 0x1805bc6e0: xor rdi, r9
    rdi = t68;

    // 0x1805bc6e3: imul rdi, r8
    rdi = t69;

    // 0x1805bc6e7: xor rdi, r14
    rdi = t70;

    // 0x1805bc6ee: mov rcx, rdi
    rcx = v6007;

    // 0x1805bc6f1: sub rcx, rax
    rcx = v6025;

    // 0x1805bc6f4: sub rcx, rdx
    rcx = v6027;

    // 0x1805bc6f7: sub rcx, rsi
    rcx = v6035;

    // 0x1805bc704: add rax, rcx
    rax = t71;

    // 0x1805bc707: add r11, qword ptr [rbp - 0xf0]
    r11 = v3280;

    // 0x1805bc70e: add r11, rsi
    r11 = v6061;

    // 0x1805bc715: add r11, rax
    r11 = v6069;

    // 0x1805bc71f: mov rdi, r15
    rdi = v5604;

    // 0x1805bc722: mov ecx, edi
    rcx = t72;

    // 0x1805bc724: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3293;

    // 0x1805bc72b: and ecx, r13d
    rcx = t73;

    // 0x1805bc72e: add ecx, ecx
    rcx = t74;

    // 0x1805bc730: lea eax, [r15 + r13]
    rax = t75;

    // 0x1805bc734: mov r8d, eax
    r8 = t75;

    // 0x1805bc737: sub eax, ecx
    rax = t76;

    // 0x1805bc739: mov rcx, r13
    rcx = v6105;

    // 0x1805bc73c: shr rcx, 0x16
    rcx = t77;

    // 0x1805bc740: mov rdx, r15
    rdx = v5604;

    // 0x1805bc743: shr rdx, 0x16
    rdx = t78;

    // 0x1805bc747: and edx, ecx
    rdx = t79;

    // 0x1805bc74e: mov esi, edi
    rsi = t80;

    // 0x1805bc750: and esi, ecx
    rsi = t81;

    // 0x1805bc752: and r8d, ecx
    r8 = t82;

    // 0x1805bc755: and eax, ecx
    rax = t83;

    // 0x1805bc757: mov r12, r15
    r12 = v5604;

    // 0x1805bc75a: shr r12, 0x17
    r12 = t84;

    // 0x1805bc75e: mov r14d, r12d
    r14 = t85;

    // 0x1805bc761: and r14d, ecx
    r14 = t86;

    // 0x1805bc764: mov r11, r13
    r11 = v6105;

    // 0x1805bc767: shr r11, 0x17
    r11 = t87;

    // 0x1805bc76b: add r12d, r11d
    r12 = t88;

    // 0x1805bc774: seta r9b
    r9 = t89;

    // 0x1805bc77d: seta sil
    rsi = t90;

    // 0x1805bc781: add r12d, r9d
    r12 = t91;

    // 0x1805bc784: mov r15d, r12d
    r15 = t91;

    // 0x1805bc787: and r15d, ecx
    r15 = t92;

    // 0x1805bc78a: sub r12d, edx
    r12 = t93;

    // 0x1805bc78d: sub r12d, esi
    r12 = t94;

    // 0x1805bc790: and ecx, r12d
    rcx = t95;

    // 0x1805bc793: shl r12, 0x17
    r12 = t96;

    // 0x1805bc797: or rax, r12
    rax = t97;

    // 0x1805bc79a: mov r10, r13
    r10 = v6105;

    // 0x1805bc79d: shr r10, 0x2d
    r10 = t98;

    // 0x1805bc7a1: mov r8, rdi
    r8 = v6100;

    // 0x1805bc7a4: shr rdi, 0x2d
    rdi = t99;

    // 0x1805bc7a8: and edi, r10d
    rdi = t100;

    // 0x1805bc7ab: mov r12, r13
    r12 = v6105;

    // 0x1805bc7ae: shr r12, 0x2e
    r12 = t101;

    // 0x1805bc7b2: shr r8, 0x2e
    r8 = t102;

    // 0x1805bc7bb: seta bl
    rbx = t103;

    // 0x1805bc7be: add r11d, r9d
    r11 = t104;

    // 0x1805bc7cb: sete r14b
    r14 = t105;

    // 0x1805bc7cf: and r14d, r9d
    r14 = t106;

    // 0x1805bc7d2: or r14d, ebx
    r14 = t107;

    // 0x1805bc7da: mov r10, qword ptr [rbp - 0x128]
    r10 = v3724;

    // 0x1805bc7e1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2794;

    // 0x1805bc7e8: mov r9, qword ptr [rbp - 0x60]
    r9 = v3984;

    // 0x1805bc7f0: seta bl
    rbx = t108;

    // 0x1805bc7fd: mov r9, qword ptr [rbp - 0x48]
    r9 = v4827;

    // 0x1805bc805: add edx, esi
    rdx = t109;

    // 0x1805bc807: neg edx
    rdx = t110;

    // 0x1805bc812: sete r9b
    r9 = t111;

    // 0x1805bc816: and r9d, esi
    r9 = t112;

    // 0x1805bc819: or r9d, ebx
    r9 = t113;

    // 0x1805bc81c: add r9d, edi
    r9 = t114;

    // 0x1805bc81f: add r8d, r12d
    r8 = t115;

    // 0x1805bc822: add r8d, r14d
    r8 = t116;

    // 0x1805bc825: sub r8d, r9d
    r8 = t117;

    // 0x1805bc832: and rdx, rax
    rdx = t118;

    // 0x1805bc835: shl r8, 0x2e
    r8 = t119;

    // 0x1805bc839: or rdx, r8
    rdx = t120;

    // 0x1805bc847: or rax, qword ptr [rbp - 0x18]
    rax = v2824;

    // 0x1805bc84b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5523;

    // 0x1805bc84f: or rsi, qword ptr [rbp - 0x40]
    rsi = v5408;

    // 0x1805bc853: mov r14, rsi
    r14 = v6602;

    // 0x1805bc85a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3306;

    // 0x1805bc861: mov r8, qword ptr [rbp - 0x130]
    r8 = v3500;

    // 0x1805bc868: sub rdi, r8
    rdi = v6622;

    // 0x1805bc86b: mov r11, qword ptr [rbp - 0x28]
    r11 = v5817;

    // 0x1805bc86f: mov rsi, r11
    rsi = v6634;

    // 0x1805bc872: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5936;

    // 0x1805bc876: or rsi, rbx
    rsi = v6638;

    // 0x1805bc879: or rsi, r14
    rsi = v6609;

    // 0x1805bc87c: mov r15, rsi
    r15 = v6647;

    // 0x1805bc87f: mov r9, qword ptr [rbp - 0x20]
    r9 = v5235;

    // 0x1805bc883: or r15, r9
    r15 = v6656;

    // 0x1805bc88e: add rdi, r8
    rdi = v6624;

    // 0x1805bc898: or rax, r11
    rax = v6593;

    // 0x1805bc89b: or rax, rbx
    rax = v6699;

    // 0x1805bc89e: or rax, r14
    rax = v6706;

    // 0x1805bc8a1: mov rdi, r13
    rdi = v6105;

    // 0x1805bc8a4: sub rdi, rdx
    rdi = t121;

    // 0x1805bc8a7: imul rdi, rax
    rdi = v6722;

    // 0x1805bc8ab: add rdi, rdx
    rdi = t122;

    // 0x1805bc8b5: mov r8, qword ptr [rbp - 0x138]
    r8 = v3371;

    // 0x1805bc8bc: sub rdx, r8
    rdx = t123;

    // 0x1805bc8c3: mov r11, r9
    r11 = v6656;

    // 0x1805bc8c6: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3319;

    // 0x1805bc8cd: sub rdi, r8
    rdi = t124;

    // 0x1805bc8d0: sub rdi, rdx
    rdi = v6771;

    // 0x1805bc8d3: add rdx, r8
    rdx = v6753;

    // 0x1805bc8da: add rdi, rdx
    rdi = v6787;

    // 0x1805bc8e4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3215;

    // 0x1805bc8f2: mov r9, qword ptr [rbp - 0x80]
    r9 = v3384;

    // 0x1805bc905: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4615;

    // 0x1805bc91c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3332;

    // 0x1805bc923: sub rdi, r9
    rdi = t125;

    // 0x1805bc926: sub rdi, rdx
    rdi = v6879;

    // 0x1805bc92d: add rdi, rdx
    rdi = v6873;

    // 0x1805bc930: add rdi, r9
    rdi = v6827;

    // 0x1805bc93a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3638;

    // 0x1805bc941: add rcx, r8
    rcx = t126;

    // 0x1805bc944: sub rcx, qword ptr [rbp - 0x30]
    rcx = t127;

    // 0x1805bc948: imul rcx, rax
    rcx = v6936;

    // 0x1805bc94c: add rcx, r10
    rcx = t128;

    // 0x1805bc956: mov r13, qword ptr [rbp - 0x140]
    r13 = v3425;

    // 0x1805bc960: mov rax, qword ptr [rbp - 0xd0]
    rax = v3397;

    // 0x1805bc96b: lea r10d, [rax + r13]
    r10 = t129;

    // 0x1805bc96f: mov rsi, rax
    rsi = v6971;

    // 0x1805bc972: mov eax, r10d
    rax = t129;

    // 0x1805bc975: sub r10d, ecx
    r10 = t129;

    // 0x1805bc978: mov r9, rsi
    r9 = v6991;

    // 0x1805bc97b: shr r9, 0x14
    r9 = t130;

    // 0x1805bc97f: mov rcx, r13
    rcx = v6967;

    // 0x1805bc989: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3410;

    // 0x1805bc995: and ecx, ebx
    rcx = t131;

    // 0x1805bc9a4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3345;

    // 0x1805bc9ab: and rcx, rdx
    rcx = t132;

    // 0x1805bc9b5: mov rcx, rsi
    rcx = v6991;

    // 0x1805bc9b8: mov edi, ecx
    rdi = t133;

    // 0x1805bc9ba: and edi, ebx
    rdi = t134;

    // 0x1805bc9bc: and eax, ebx
    rax = t135;

    // 0x1805bc9be: and r10d, ebx
    r10 = t136;

    // 0x1805bc9c1: mov r11, rsi
    r11 = v6991;

    // 0x1805bc9c4: shr rsi, 0x15
    rsi = t137;

    // 0x1805bc9c8: mov rcx, r13
    rcx = v6967;

    // 0x1805bc9cf: lea r8d, [rcx + rsi]
    r8 = t138;

    // 0x1805bc9d3: and esi, ebx
    rsi = t139;

    // 0x1805bc9da: seta r12b
    r12 = t140;

    // 0x1805bc9e6: add r8d, r12d
    r8 = t141;

    // 0x1805bc9e9: mov edi, r8d
    rdi = t141;

    // 0x1805bc9ec: sub r8d, r9d
    r8 = t141;

    // 0x1805bc9ef: sub r8d, edx
    r8 = t141;

    // 0x1805bc9f2: mov r15d, r8d
    r15 = t141;

    // 0x1805bc9f5: shl r8, 0x15
    r8 = t142;

    // 0x1805bc9f9: or r10, r8
    r10 = t143;

    // 0x1805bc9fc: mov rax, r13
    rax = v6967;

    // 0x1805bca03: mov r8, r11
    r8 = v7098;

    // 0x1805bca06: shr r11, 0x29
    r11 = t144;

    // 0x1805bca11: and edi, ebx
    rdi = t145;

    // 0x1805bca13: and r15d, ebx
    r15 = t146;

    // 0x1805bca16: mov r11, r8
    r11 = v7213;

    // 0x1805bca19: shr r11, 0x2a
    r11 = t147;

    // 0x1805bca1d: mov rax, r13
    rax = v6967;

    // 0x1805bca2b: add eax, r11d
    rax = t148;

    // 0x1805bca2e: and r11d, ebx
    r11 = t149;

    // 0x1805bca36: seta r14b
    r14 = t150;

    // 0x1805bca3e: add ecx, r12d
    rcx = t151;

    // 0x1805bca49: sete bl
    rbx = t152;

    // 0x1805bca4c: mov esi, ebx
    rsi = t153;

    // 0x1805bca4e: and esi, r12d
    rsi = t154;

    // 0x1805bca51: or esi, r14d
    rsi = t155;

    // 0x1805bca80: add eax, esi
    rax = t156;

    // 0x1805bca82: mov r9d, eax
    r9 = t156;

    // 0x1805bca85: sub eax, dword ptr [rbp - 0x18]
    rax = t156;

    // 0x1805bca88: sub eax, edi
    rax = t156;

    // 0x1805bca8a: mov r15d, eax
    r15 = t156;

    // 0x1805bca8d: shl rax, 0x2a
    rax = t157;

    // 0x1805bca9b: and r10, rcx
    r10 = t158;

    // 0x1805bca9e: or r10, rax
    r10 = t159;

    // 0x1805bcaa1: mov rcx, r13
    rcx = v6967;

    // 0x1805bcaa8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3397;

    // 0x1805bcaaf: mov rax, rdx
    rax = v7503;

    // 0x1805bcab2: shr rax, 0x3f
    rax = t160;

    // 0x1805bcab6: xor eax, ecx
    rax = t161;

    // 0x1805bcabc: shr rdx, 0x3e
    rdx = t162;

    // 0x1805bcac3: xor edx, eax
    rdx = t161;

    // 0x1805bcaca: and r9d, eax
    r9 = t163;

    // 0x1805bcacd: and r15d, eax
    r15 = t164;

    // 0x1805bcad9: seta al
    rax = t165;

    // 0x1805bcadc: and bl, byte ptr [rbp - 0x80]
    rbx = t166;

    // 0x1805bcadf: or r14b, bl
    r14 = t167;

    // 0x1805bcae2: add esi, dword ptr [rbp - 0x90]
    rsi = t155;

    // 0x1805bcaee: sete bl
    rbx = t168;

    // 0x1805bcaf1: and bl, r14b
    rbx = t169;

    // 0x1805bcaf4: or bl, al
    rbx = t170;

    // 0x1805bcaf6: xor bl, dl
    rbx = t171;

    // 0x1805bcb02: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4885;

    // 0x1805bcb09: lea r15, [rcx + rax]
    r15 = v7640;

    // 0x1805bcb2d: xor cl, bl
    rcx = t171;

    // 0x1805bcb2f: movzx eax, cl
    rax = t172;

    // 0x1805bcb32: shl rax, 0x3f
    rax = t173;

    // 0x1805bcb36: btr r10, 0x3f
    r10 = t174;

    // 0x1805bcb3b: or r10, rax
    r10 = t175;

    // 0x1805bcb48: and rax, r10
    rax = t176;

    // 0x1805bcb4b: mov rdx, r10
    rdx = v7722;

    // 0x1805bcb4e: shr rdx, 0x23
    rdx = t177;

    // 0x1805bcb52: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3345;

    // 0x1805bcb59: imul rdx, rcx
    rdx = t178;

    // 0x1805bcb5d: shr rcx, 0x23
    rcx = t179;

    // 0x1805bcb61: imul rcx, r10
    rcx = t180;

    // 0x1805bcb65: add rcx, rdx
    rcx = t181;

    // 0x1805bcb68: mul qword ptr [rbp - 0x98]
    rax = t182;
    rdx = t183;

    // 0x1805bcb6f: mov rdi, rcx
    rdi = v7764;

    // 0x1805bcb72: shl rdi, 0x23
    rdi = t184;

    // 0x1805bcb76: shr rcx, 0x1d
    rcx = t185;

    // 0x1805bcb7a: add rdi, rax
    rdi = t186;

    // 0x1805bcb7d: adc edx, ecx
    rdx = t187;

    // 0x1805bcb7f: and edx, 0x3f
    rdx = t188;

    // 0x1805bcb82: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3410;

    // 0x1805bcb89: lea ecx, [rdi + r12]
    rcx = t189;

    // 0x1805bcb8d: and ecx, r13d
    rcx = t190;

    // 0x1805bcb90: mov r8, r12
    r8 = v7818;

    // 0x1805bcb93: shr r8, 0x15
    r8 = t191;

    // 0x1805bcb97: mov r9d, r8d
    r9 = t192;

    // 0x1805bcb9a: and r9d, r13d
    r9 = t193;

    // 0x1805bcb9d: mov rax, rdi
    rax = v7793;

    // 0x1805bcba0: shr rax, 0x15
    rax = t194;

    // 0x1805bcba9: seta sil
    rsi = t195;

    // 0x1805bcbad: mov r11, qword ptr [rbp - 0x70]
    r11 = v4920;

    // 0x1805bcbbb: add eax, esi
    rax = t196;

    // 0x1805bcbbd: add r8d, eax
    r8 = t197;

    // 0x1805bcbc0: mov r14d, r8d
    r14 = t197;

    // 0x1805bcbc3: shl r8, 0x15
    r8 = t198;

    // 0x1805bcbc7: or rcx, r8
    rcx = t199;

    // 0x1805bcbca: mov ebx, edx
    rbx = t188;

    // 0x1805bcbcc: shl ebx, 0x16
    rbx = t200;

    // 0x1805bcbcf: mov r15, rdi
    r15 = v7793;

    // 0x1805bcbd2: shr r15, 0x2a
    r15 = t201;

    // 0x1805bcbd6: or r15d, ebx
    r15 = t202;

    // 0x1805bcbde: and r14d, ebx
    r14 = t203;

    // 0x1805bcbe1: mov r11, r12
    r11 = v7818;

    // 0x1805bcbe4: shr r11, 0x2a
    r11 = t204;

    // 0x1805bcbe8: mov r10d, r11d
    r10 = t205;

    // 0x1805bcbeb: and r10d, ebx
    r10 = t206;

    // 0x1805bcbf3: seta bl
    rbx = t207;

    // 0x1805bcbfe: sete r8b
    r8 = t208;

    // 0x1805bcc02: mov r9d, r8d
    r9 = t209;

    // 0x1805bcc05: and r9d, esi
    r9 = t210;

    // 0x1805bcc08: or r9d, ebx
    r9 = t211;

    // 0x1805bcc0b: add r9d, r15d
    r9 = t212;

    // 0x1805bcc18: and rcx, rax
    rcx = t213;

    // 0x1805bcc1b: add r11d, r9d
    r11 = t214;

    // 0x1805bcc1e: and r13d, r11d
    r13 = t215;

    // 0x1805bcc21: shl r11, 0x2a
    r11 = t216;

    // 0x1805bcc25: or rcx, r11
    rcx = t217;

    // 0x1805bcc28: shr rdi, 0x3f
    rdi = t218;

    // 0x1805bcc2c: lea edx, [rdi + rdx*2]
    rdx = t219;

    // 0x1805bcc2f: shr r12, 0x3f
    r12 = t220;

    // 0x1805bcc33: xor dl, r12b
    rdx = t221;

    // 0x1805bcc43: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6081;

    // 0x1805bcc52: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x1805bcc5d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6734;

    // 0x1805bcc69: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6680;

    // 0x1805bcc75: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6799;

    // 0x1805bcc81: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6907;

    // 0x1805bcc90: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6948;

    // 0x1805bcc9f: seta dil
    rdi = t222;

    // 0x1805bcca3: and r8b, sil
    r8 = t223;

    // 0x1805bcca6: or bl, r8b
    rbx = t224;

    // 0x1805bccb0: sete sil
    rsi = t225;

    // 0x1805bccb4: and sil, bl
    rsi = t226;

    // 0x1805bccb7: or sil, dil
    rsi = t227;

    // 0x1805bccba: xor sil, dl
    rsi = t228;

    // 0x1805bccbd: movzx edx, sil
    rdx = t229;

    // 0x1805bccc1: shl rdx, 0x3f
    rdx = t230;

    // 0x1805bccc5: btr rcx, 0x3f
    rcx = t231;

    // 0x1805bccca: or rcx, rdx
    rcx = t232;

    // 0x1805bcccd: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3397;

    // 0x1805bccd4: sub rdx, rcx
    rdx = t233;

    // 0x1805bccdc: add rdx, rcx
    rdx = v8256;

    // 0x1805bcce7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6573;

    // 0x1805bccf1: mov r11, qword ptr [rbp - 0x50]
    r11 = v6602;

    // 0x1805bccfb: mov r8, qword ptr [rbp - 0x10]
    r8 = v5936;

    // 0x1805bcd0c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2794;

    // 0x1805bcd1b: add rdx, rsi
    rdx = v8334;

    // 0x1805bcd26: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4986;

    // 0x1805bcd2a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5437;

    // 0x1805bcd43: add rcx, rdx
    rcx = v8363;

    // 0x1805bcd46: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5552;

    // 0x1805bcd62: lea rsi, [rcx + rdx]
    rsi = v8389;

    // 0x1805bcd66: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6007;

    // 0x1805bcd6a: sub rdi, rcx
    rdi = t234;

    // 0x1805bcd7a: mov r10, qword ptr [rbp - 0x28]
    r10 = v5817;

    // 0x1805bcd82: sub rdi, rdx
    rdi = v8425;

    // 0x1805bcd85: sub rdi, rcx
    rdi = v8449;

    // 0x1805bcd92: add rdx, rdi
    rdx = t235;

    // 0x1805bcd9c: add rsi, rcx
    rsi = v8475;

    // 0x1805bcdb0: mov r9, r8
    r9 = v8323;

    // 0x1805bcdb3: add rcx, rdx
    rcx = v8493;

    // 0x1805bcdda: add rcx, rdx
    rcx = v8532;

    // 0x1805bcde2: sub rdx, rcx
    rdx = v8528;

    // 0x1805bcdef: lea rdi, [rdx + rsi]
    rdi = v8554;

    // 0x1805bcdf7: sub rdx, rdi
    rdx = v8546;

    // 0x1805bce04: add r8, rdx
    r8 = v8570;

    // 0x1805bce0b: sub rdx, r8
    rdx = v8562;

    // 0x1805bce0e: add rdx, rsi
    rdx = v8554;

    // 0x1805bce15: add rcx, qword ptr [rbp - 0x150]
    rcx = v3261;

    // 0x1805bce1c: add rcx, rdi
    rcx = v8604;

    // 0x1805bce1f: add rcx, r8
    rcx = v8612;

    // 0x1805bce22: add rcx, rdx
    rcx = v8620;

    // 0x1805bce3c: pop rbp
    rbp = v2057;

    // 0x1803b3b48: mov rsp, r12
    rsp = v8118;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8131;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8144;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8157;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8170;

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
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8183;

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
    r13 = v8277;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8344;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803b3b58: call r13
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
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
    *(uint8_t*)0x7fff001fee7f = t243;
    *(uint8_t*)0x7fff001fee7e = t244;
    *(uint8_t*)0x7fff001fee7d = t245;
    *(uint8_t*)0x7fff001fee7c = t246;
    *(uint8_t*)0x7fff001fee7b = t247;
    *(uint8_t*)0x7fff001fee7a = t248;
    *(uint8_t*)0x7fff001fee79 = t249;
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
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001feebf = t257;
    *(uint8_t*)0x7fff001feebe = t258;
    *(uint8_t*)0x7fff001feebd = t259;
    *(uint8_t*)0x7fff001feebc = t260;
    *(uint8_t*)0x7fff001feebb = t261;
    *(uint8_t*)0x7fff001feeba = t262;
    *(uint8_t*)0x7fff001feeb9 = t263;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t264;
    *(uint8_t*)0x7fff001feec6 = t265;
    *(uint8_t*)0x7fff001feec5 = t266;
    *(uint8_t*)0x7fff001feec4 = t267;
    *(uint8_t*)0x7fff001feec3 = t268;
    *(uint8_t*)0x7fff001feec2 = t269;
    *(uint8_t*)0x7fff001feec1 = t270;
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
    *(uint8_t*)0x7fff001feee7 = t271;
    *(uint8_t*)0x7fff001feee6 = t272;
    *(uint8_t*)0x7fff001feee5 = t273;
    *(uint8_t*)0x7fff001feee4 = t274;
    *(uint8_t*)0x7fff001feee3 = t275;
    *(uint8_t*)0x7fff001feee2 = t276;
    *(uint8_t*)0x7fff001feee1 = t277;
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
    *(uint8_t*)0x7fff001feeff = t278;
    *(uint8_t*)0x7fff001feefe = t279;
    *(uint8_t*)0x7fff001feefd = t280;
    *(uint8_t*)0x7fff001feefc = t281;
    *(uint8_t*)0x7fff001feefb = t282;
    *(uint8_t*)0x7fff001feefa = t283;
    *(uint8_t*)0x7fff001feef9 = t284;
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
    *(uint8_t*)0x7fff001fef0f = t285;
    *(uint8_t*)0x7fff001fef0e = t286;
    *(uint8_t*)0x7fff001fef0d = t287;
    *(uint8_t*)0x7fff001fef0c = t288;
    *(uint8_t*)0x7fff001fef0b = t289;
    *(uint8_t*)0x7fff001fef0a = t290;
    *(uint8_t*)0x7fff001fef09 = t291;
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
    *(uint8_t*)0x7fff001fef37 = t292;
    *(uint8_t*)0x7fff001fef36 = t293;
    *(uint8_t*)0x7fff001fef35 = t294;
    *(uint8_t*)0x7fff001fef34 = t295;
    *(uint8_t*)0x7fff001fef33 = t296;
    *(uint8_t*)0x7fff001fef32 = t297;
    *(uint8_t*)0x7fff001fef31 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint8_t*)0x7fff001fef7f = t306;
    *(uint8_t*)0x7fff001fef7e = t307;
    *(uint8_t*)0x7fff001fef7d = t308;
    *(uint8_t*)0x7fff001fef7c = t309;
    *(uint8_t*)0x7fff001fef7b = t310;
    *(uint8_t*)0x7fff001fef7a = t311;
    *(uint8_t*)0x7fff001fef79 = t312;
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
    *(uint8_t*)0x7fff001fefbf = t313;
    *(uint8_t*)0x7fff001fefbe = t314;
    *(uint8_t*)0x7fff001fefbd = t315;
    *(uint8_t*)0x7fff001fefbc = t316;
    *(uint8_t*)0x7fff001fefbb = t317;
    *(uint8_t*)0x7fff001fefba = t318;
    *(uint8_t*)0x7fff001fefb9 = t319;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a7a89: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801e1054: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801e1065: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805bbc6d: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805bbca9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf01cad03524021cf;

    // 0x1805bbcaf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2824;

    // 0x1805bbcbf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf01cad03524021d0;

    // 0x1805bbd5d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3021;

    // 0x1805bbd6e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x1805bbd97: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2997;

    // 0x1805bbdab: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3123;

    // 0x1805bbdf3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xaa;
    *(uint8_t*)0x7fff001fedae = 0x5;
    *(uint8_t*)0x7fff001fedad = 0x4a;
    *(uint8_t*)0x7fff001fedac = 0x83;
    *(uint64_t*)0x7fff001feda8 = v3215;

    // 0x1805bbe04: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3237;

    // 0x1805bbe1e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3261;

    // 0x1805bbe29: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xad;
    *(uint8_t*)0x7fff001fed46 = 0xa5;
    *(uint8_t*)0x7fff001fed45 = 0x40;
    *(uint8_t*)0x7fff001fed44 = 0x66;
    *(uint8_t*)0x7fff001fed43 = 0x43;
    *(uint8_t*)0x7fff001fed42 = 0xfb;
    *(uint8_t*)0x7fff001fed41 = 0x4b;
    *(uint64_t*)0x7fff001fed40 = v3280;

    // 0x1805bbe35: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t320;
    *(uint8_t*)0x7fff001fed96 = t321;
    *(uint8_t*)0x7fff001fed95 = t322;
    *(uint8_t*)0x7fff001fed94 = t323;
    *(uint8_t*)0x7fff001fed93 = t324;
    *(uint8_t*)0x7fff001fed92 = t325;
    *(uint8_t*)0x7fff001fed91 = t326;
    *(uint64_t*)0x7fff001fed90 = v3293;

    // 0x1805bbe41: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t327;
    *(uint8_t*)0x7fff001fed7e = t328;
    *(uint8_t*)0x7fff001fed7d = t329;
    *(uint8_t*)0x7fff001fed7c = t330;
    *(uint8_t*)0x7fff001fed7b = t331;
    *(uint8_t*)0x7fff001fed7a = t332;
    *(uint8_t*)0x7fff001fed79 = t333;
    *(uint64_t*)0x7fff001fed78 = v3306;

    // 0x1805bbe4d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t334;
    *(uint8_t*)0x7fff001fed76 = t335;
    *(uint8_t*)0x7fff001fed75 = t336;
    *(uint8_t*)0x7fff001fed74 = t337;
    *(uint8_t*)0x7fff001fed73 = t338;
    *(uint8_t*)0x7fff001fed72 = t339;
    *(uint8_t*)0x7fff001fed71 = t340;
    *(uint64_t*)0x7fff001fed70 = v3319;

    // 0x1805bbe5c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t341;
    *(uint8_t*)0x7fff001fed6e = t342;
    *(uint8_t*)0x7fff001fed6d = t343;
    *(uint8_t*)0x7fff001fed6c = t344;
    *(uint8_t*)0x7fff001fed6b = t345;
    *(uint8_t*)0x7fff001fed6a = t346;
    *(uint8_t*)0x7fff001fed69 = t347;
    *(uint64_t*)0x7fff001fed68 = v3332;

    // 0x1805bbe6b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t348;
    *(uint8_t*)0x7fff001fed56 = t349;
    *(uint8_t*)0x7fff001fed55 = t350;
    *(uint8_t*)0x7fff001fed54 = t351;
    *(uint8_t*)0x7fff001fed53 = t352;
    *(uint8_t*)0x7fff001fed52 = t353;
    *(uint8_t*)0x7fff001fed51 = t354;
    *(uint64_t*)0x7fff001fed50 = v3345;

    // 0x1805bbe7a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t355;
    *(uint8_t*)0x7fff001fede6 = t356;
    *(uint8_t*)0x7fff001fede5 = t357;
    *(uint8_t*)0x7fff001fede4 = t358;
    *(uint8_t*)0x7fff001fede3 = t359;
    *(uint8_t*)0x7fff001fede2 = t360;
    *(uint8_t*)0x7fff001fede1 = t361;
    *(uint64_t*)0x7fff001fede0 = v3358;

    // 0x1805bbe86: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t362;
    *(uint8_t*)0x7fff001fecfe = t363;
    *(uint8_t*)0x7fff001fecfd = t364;
    *(uint8_t*)0x7fff001fecfc = t365;
    *(uint8_t*)0x7fff001fecfb = t366;
    *(uint8_t*)0x7fff001fecfa = t367;
    *(uint8_t*)0x7fff001fecf9 = t368;
    *(uint64_t*)0x7fff001fecf8 = v3371;

    // 0x1805bbe95: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3384;

    // 0x1805bbea1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t369;
    *(uint8_t*)0x7fff001fed66 = t370;
    *(uint8_t*)0x7fff001fed65 = t371;
    *(uint8_t*)0x7fff001fed64 = t372;
    *(uint8_t*)0x7fff001fed63 = t373;
    *(uint8_t*)0x7fff001fed62 = t374;
    *(uint8_t*)0x7fff001fed61 = t375;
    *(uint64_t*)0x7fff001fed60 = v3397;

    // 0x1805bbeb0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t376;
    *(uint8_t*)0x7fff001fed4e = t377;
    *(uint8_t*)0x7fff001fed4d = t378;
    *(uint8_t*)0x7fff001fed4c = t379;
    *(uint8_t*)0x7fff001fed4b = t380;
    *(uint8_t*)0x7fff001fed4a = t381;
    *(uint8_t*)0x7fff001fed49 = t382;
    *(uint64_t*)0x7fff001fed48 = v3410;

    // 0x1805bbec5: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3425;

    // 0x1805bbeec: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2856;

    // 0x1805bbf08: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3500;

    // 0x1805bbf1f: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t383;
    *(uint8_t*)0x7fff001fee16 = t384;
    *(uint8_t*)0x7fff001fee15 = t385;
    *(uint8_t*)0x7fff001fee14 = t386;
    *(uint8_t*)0x7fff001fee13 = t387;
    *(uint8_t*)0x7fff001fee12 = t388;
    *(uint8_t*)0x7fff001fee11 = t389;
    *(uint64_t*)0x7fff001fee10 = v2870;

    // 0x1805bbf65: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8b1b51225c379319;

    // 0x1805bbf68: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1805bbf78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8b1b51225c37931a;

    // 0x1805bbf84: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3621;

    // 0x1805bbf98: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3638;

    // 0x1805bbfaf: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t390;
    *(uint8_t*)0x7fff001fee06 = t391;
    *(uint8_t*)0x7fff001fee05 = t392;
    *(uint8_t*)0x7fff001fee04 = t393;
    *(uint8_t*)0x7fff001fee03 = t394;
    *(uint8_t*)0x7fff001fee02 = t395;
    *(uint8_t*)0x7fff001fee01 = t396;
    *(uint64_t*)0x7fff001fee00 = v3565;

    // 0x1805bbfde: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t397;
    *(uint8_t*)0x7fff001fed0e = t398;
    *(uint8_t*)0x7fff001fed0d = t399;
    *(uint8_t*)0x7fff001fed0c = t400;
    *(uint8_t*)0x7fff001fed0b = t401;
    *(uint8_t*)0x7fff001fed0a = t402;
    *(uint8_t*)0x7fff001fed09 = t403;
    *(uint64_t*)0x7fff001fed08 = v3724;

    // 0x1805bc0aa: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3964;

    // 0x1805bc0b6: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t404;
    *(uint8_t*)0x7fff001fedd6 = t405;
    *(uint8_t*)0x7fff001fedd5 = t406;
    *(uint8_t*)0x7fff001fedd4 = t407;
    *(uint8_t*)0x7fff001fedd3 = t408;
    *(uint8_t*)0x7fff001fedd2 = t409;
    *(uint8_t*)0x7fff001fedd1 = t410;
    *(uint64_t*)0x7fff001fedd0 = v3984;

    // 0x1805bc0c7: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3619;

    // 0x1805bc12b: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1805bc13b: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bc146: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1805bc160: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bc16d: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bc17a: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bc271: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4615;

    // 0x1805bc2bd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd77f20e36368d3e8;

    // 0x1805bc30e: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t411;
    *(uint8_t*)0x7fff001fedee = t412;
    *(uint8_t*)0x7fff001feded = t413;
    *(uint8_t*)0x7fff001fedec = t414;
    *(uint8_t*)0x7fff001fedeb = t415;
    *(uint8_t*)0x7fff001fedea = t416;
    *(uint8_t*)0x7fff001fede9 = t417;
    *(uint64_t*)0x7fff001fede8 = v4827;

    // 0x1805bc341: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4885;

    // 0x1805bc35d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xff;
    *(uint8_t*)0x7fff001fedc6 = 0xff;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0xff;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint64_t*)0x7fff001fedc0 = v4920;

    // 0x1805bc394: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x97;
    *(uint8_t*)0x7fff001fedbe = 0xbd;
    *(uint8_t*)0x7fff001fedbd = 0x83;
    *(uint8_t*)0x7fff001fedbc = 0x86;
    *(uint8_t*)0x7fff001fedbb = 0x75;
    *(uint8_t*)0x7fff001fedba = 0x25;
    *(uint8_t*)0x7fff001fedb9 = 0x1d;
    *(uint64_t*)0x7fff001fedb8 = v4986;

    // 0x1805bc44e: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x6d;
    *(uint8_t*)0x7fff001fed5e = 0x6f;
    *(uint8_t*)0x7fff001fed5d = 0x3b;
    *(uint8_t*)0x7fff001fed5c = 0x86;
    *(uint32_t*)0x7fff001fed5c = 0x6d6f3b86;

    // 0x1805bc472: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5235;

    // 0x1805bc4cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcdf5231347c0ea08;

    // 0x1805bc507: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5408;

    // 0x1805bc515: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x6c;
    *(uint8_t*)0x7fff001fedce = 0xb4;
    *(uint8_t*)0x7fff001fedcd = 0x7c;
    *(uint8_t*)0x7fff001fedcc = 0x31;
    *(uint8_t*)0x7fff001fedcb = 0x76;
    *(uint8_t*)0x7fff001fedca = 0xfd;
    *(uint8_t*)0x7fff001fedc9 = 0xc9;
    *(uint64_t*)0x7fff001fedc8 = v5437;

    // 0x1805bc557: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5523;

    // 0x1805bc565: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x8c;
    *(uint8_t*)0x7fff001fed16 = 0x34;
    *(uint8_t*)0x7fff001fed15 = 0x23;
    *(uint8_t*)0x7fff001fed14 = 0xaa;
    *(uint8_t*)0x7fff001fed13 = 0x62;
    *(uint8_t*)0x7fff001fed12 = 0x1b;
    *(uint8_t*)0x7fff001fed11 = 0x72;
    *(uint64_t*)0x7fff001fed10 = v5552;

    // 0x1805bc63a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x42;

    // 0x1805bc648: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5817;

    // 0x1805bc6a3: cmp r10, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x1805bc6b7: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5936;

    // 0x1805bc6ea: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t419;
    *(uint8_t*)0x7fff001fedde = t420;
    *(uint8_t*)0x7fff001feddd = t421;
    *(uint8_t*)0x7fff001feddc = t422;
    *(uint8_t*)0x7fff001feddb = t423;
    *(uint8_t*)0x7fff001fedda = t424;
    *(uint8_t*)0x7fff001fedd9 = t425;
    *(uint64_t*)0x7fff001fedd8 = v6007;

    // 0x1805bc718: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0xad;
    *(uint8_t*)0x7fff001fed2e = 0xa5;
    *(uint8_t*)0x7fff001fed2d = 0x40;
    *(uint8_t*)0x7fff001fed2c = 0x66;
    *(uint8_t*)0x7fff001fed2b = 0x43;
    *(uint8_t*)0x7fff001fed2a = 0xfb;
    *(uint8_t*)0x7fff001fed29 = 0x4b;
    *(uint64_t*)0x7fff001fed28 = v6081;

    // 0x1805bc722: mov ecx, edi
    *(bytes<0>*)<sym> = t426;

    // 0x1805bc72b: and ecx, r13d
    *(bytes<0>*)<sym> = t427;

    // 0x1805bc72e: add ecx, ecx
    *(bytes<0>*)<sym> = t428;

    // 0x1805bc730: lea eax, [r15 + r13]
    *(bytes<0>*)<sym> = t429;

    // 0x1805bc737: sub eax, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x1805bc747: and edx, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x1805bc74e: mov esi, edi
    *(bytes<0>*)<sym> = t426;

    // 0x1805bc750: and esi, ecx
    *(bytes<0>*)<sym> = t432;

    // 0x1805bc752: and r8d, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x1805bc755: and eax, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x1805bc75e: mov r14d, r12d
    *(bytes<0>*)<sym> = t435;

    // 0x1805bc761: and r14d, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x1805bc76b: add r12d, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1805bc771: cmp esi, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x1805bc77a: cmp eax, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x1805bc781: add r12d, r9d
    *(bytes<0>*)<sym> = t440;

    // 0x1805bc787: and r15d, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x1805bc78a: sub r12d, edx
    *(bytes<0>*)<sym> = t442;

    // 0x1805bc78d: sub r12d, esi
    *(bytes<0>*)<sym> = t443;

    // 0x1805bc790: and ecx, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x1805bc7a8: and edi, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x1805bc7b8: cmp r14d, r15d
    *(bytes<0>*)<sym> = t446;

    // 0x1805bc7be: add r11d, r9d
    *(bytes<0>*)<sym> = t447;

    // 0x1805bc7c4: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t448;

    // 0x1805bc7cf: and r14d, r9d
    *(bytes<0>*)<sym> = t449;

    // 0x1805bc7d2: or r14d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x1805bc7d7: cmp ecx, r15d
    *(bytes<0>*)<sym> = t451;

    // 0x1805bc7ec: mov qword ptr [r9 + r10], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6441;

    // 0x1805bc805: add edx, esi
    *(bytes<0>*)<sym> = t452;

    // 0x1805bc807: neg edx
    *(bytes<0>*)<sym> = t453;

    // 0x1805bc80c: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t454;

    // 0x1805bc816: and r9d, esi
    *(bytes<0>*)<sym> = t455;

    // 0x1805bc819: or r9d, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x1805bc81c: add r9d, edi
    *(bytes<0>*)<sym> = t457;

    // 0x1805bc81f: add r8d, r12d
    *(bytes<0>*)<sym> = t458;

    // 0x1805bc822: add r8d, r14d
    *(bytes<0>*)<sym> = t459;

    // 0x1805bc825: sub r8d, r9d
    *(bytes<0>*)<sym> = t460;

    // 0x1805bc840: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6573;

    // 0x1805bc856: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6602;

    // 0x1805bc886: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6658;

    // 0x1805bc891: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6680;

    // 0x1805bc8ae: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t461;
    *(uint8_t*)0x7fff001fed96 = t462;
    *(uint8_t*)0x7fff001fed95 = t463;
    *(uint8_t*)0x7fff001fed94 = t464;
    *(uint8_t*)0x7fff001fed93 = t465;
    *(uint8_t*)0x7fff001fed92 = t466;
    *(uint8_t*)0x7fff001fed91 = t467;
    *(uint64_t*)0x7fff001fed90 = v6734;

    // 0x1805bc8dd: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t468;
    *(uint8_t*)0x7fff001fed76 = t469;
    *(uint8_t*)0x7fff001fed75 = t470;
    *(uint8_t*)0x7fff001fed74 = t471;
    *(uint8_t*)0x7fff001fed73 = t472;
    *(uint8_t*)0x7fff001fed72 = t473;
    *(uint8_t*)0x7fff001fed71 = t474;
    *(uint64_t*)0x7fff001fed70 = v6799;

    // 0x1805bc933: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v6907;

    // 0x1805bc94f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t475;
    *(uint8_t*)0x7fff001fed86 = t476;
    *(uint8_t*)0x7fff001fed85 = t477;
    *(uint8_t*)0x7fff001fed84 = t478;
    *(uint8_t*)0x7fff001fed83 = t479;
    *(uint8_t*)0x7fff001fed82 = t480;
    *(uint8_t*)0x7fff001fed81 = t481;
    *(uint64_t*)0x7fff001fed80 = v6948;

    // 0x1805bc96b: lea r10d, [rax + r13]
    *(bytes<0>*)<sym> = t482;

    // 0x1805bc995: and ecx, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x1805bc997: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t484;
    *(uint8_t*)0x7fff001fee02 = t485;
    *(uint8_t*)0x7fff001fee01 = t486;
    *(uint32_t*)0x7fff001fee00 = v7032;

    // 0x1805bc9ae: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t487;
    *(uint8_t*)0x7fff001fed9e = t488;
    *(uint8_t*)0x7fff001fed9d = t489;
    *(uint8_t*)0x7fff001fed9c = t490;
    *(uint8_t*)0x7fff001fed9b = t491;
    *(uint8_t*)0x7fff001fed9a = t492;
    *(uint8_t*)0x7fff001fed99 = t493;
    *(uint64_t*)0x7fff001fed98 = v7051;

    // 0x1805bc9b8: mov edi, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x1805bc9ba: and edi, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1805bc9bc: and eax, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x1805bc9be: and r10d, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x1805bc9cf: lea r8d, [rcx + rsi]
    *(bytes<0>*)<sym> = t497;

    // 0x1805bc9d3: and esi, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x1805bc9d8: cmp edi, eax
    *(bytes<0>*)<sym> = t499;

    // 0x1805bc9e0: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bc9e6: add r8d, r12d
    *(bytes<0>*)<sym> = t500;

    // 0x1805bca0d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7222;

    // 0x1805bca11: and edi, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x1805bca13: and r15d, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x1805bca24: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7267;

    // 0x1805bca2b: add eax, r11d
    *(bytes<0>*)<sym> = t502;

    // 0x1805bca2e: and r11d, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x1805bca34: cmp esi, edi
    *(bytes<0>*)<sym> = t504;

    // 0x1805bca3a: mov dword ptr [rbp - 0x80], r12d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t505;

    // 0x1805bca3e: add ecx, r12d
    *(bytes<0>*)<sym> = t505;

    // 0x1805bca43: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t506;

    // 0x1805bca4c: mov esi, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x1805bca4e: and esi, r12d
    *(bytes<0>*)<sym> = t508;

    // 0x1805bca51: or esi, r14d
    *(bytes<0>*)<sym> = t509;

    // 0x1805bca57: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bca5e: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1805bca6d: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bca80: add eax, esi
    *(bytes<0>*)<sym> = t510;

    // 0x1805bcab6: xor eax, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x1805bcaca: and r9d, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1805bcacd: and r15d, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1805bcad6: cmp r11d, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x1805bcae8: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t514;

    // 0x1805bcaf8: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bcb1f: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bcb2f: movzx eax, cl
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x1805bcb7d: adc edx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1805bcb7f: and edx, 0x3f
    *(bytes<0>*)<sym> = t518;

    // 0x1805bcb89: lea ecx, [rdi + r12]
    *(bytes<0>*)<sym> = t519;

    // 0x1805bcb8d: and ecx, r13d
    *(bytes<0>*)<sym> = t520;

    // 0x1805bcb97: mov r9d, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x1805bcb9a: and r9d, r13d
    *(bytes<0>*)<sym> = t522;

    // 0x1805bcba6: cmp dword ptr [rbp - 0x30], ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1805bcbb7: mov dword ptr [r11 + r15], ebx
    *(uint8_t*)0x7fff001fecdb = 0x6d;
    *(uint8_t*)0x7fff001fecda = 0x6f;
    *(uint8_t*)0x7fff001fecd9 = 0x3b;
    *(uint32_t*)0x7fff001fecd8 = 0x6d6f3b86;

    // 0x1805bcbbb: add eax, esi
    *(bytes<0>*)<sym> = t524;

    // 0x1805bcbbd: add r8d, eax
    *(bytes<0>*)<sym> = t525;

    // 0x1805bcbcc: shl ebx, 0x16
    *(bytes<0>*)<sym> = t526;

    // 0x1805bcbd6: or r15d, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x1805bcbde: and r14d, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x1805bcbe8: mov r10d, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x1805bcbeb: and r10d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x1805bcbf0: cmp r9d, r14d
    *(bytes<0>*)<sym> = t531;

    // 0x1805bcbf9: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t532;

    // 0x1805bcc02: mov r9d, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x1805bcc05: and r9d, esi
    *(bytes<0>*)<sym> = t534;

    // 0x1805bcc08: or r9d, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x1805bcc0b: add r9d, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x1805bcc1b: add r11d, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x1805bcc1e: and r13d, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x1805bcc2c: lea edx, [rdi + rdx*2]
    *(bytes<0>*)<sym> = t539;

    // 0x1805bcc36: cmp r10d, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x1805bcc59: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0x22;
    *(uint8_t*)0x7fff001fee45 = 0xda;
    *(uint8_t*)0x7fff001fee44 = 0xa3;
    *(uint8_t*)0x7fff001fee43 = 0xd0;
    *(uint8_t*)0x7fff001fee42 = 0x4e;
    *(uint8_t*)0x7fff001fee41 = 0x55;
    *(uint64_t*)0x7fff001fee40 = v8116;

    // 0x1805bcc64: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v8131;

    // 0x1805bcc70: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8144;

    // 0x1805bcc7c: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t548;
    *(uint8_t*)0x7fff001feebe = t549;
    *(uint8_t*)0x7fff001feebd = t550;
    *(uint8_t*)0x7fff001feebc = t551;
    *(uint8_t*)0x7fff001feebb = t552;
    *(uint8_t*)0x7fff001feeba = t553;
    *(uint8_t*)0x7fff001feeb9 = t554;
    *(uint64_t*)0x7fff001feeb8 = v8157;

    // 0x1805bcc88: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint64_t*)0x7fff001feec0 = v8170;

    // 0x1805bcc97: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t555;
    *(uint8_t*)0x7fff001fef36 = t556;
    *(uint8_t*)0x7fff001fef35 = t557;
    *(uint8_t*)0x7fff001fef34 = t558;
    *(uint8_t*)0x7fff001fef33 = t559;
    *(uint8_t*)0x7fff001fef32 = t560;
    *(uint8_t*)0x7fff001fef31 = t561;
    *(uint64_t*)0x7fff001fef30 = v8183;

    // 0x1805bcca9: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t562;

    // 0x1805bccbd: movzx edx, sil
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1805bccdf: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t565;
    *(uint8_t*)0x7fff001fef7e = t566;
    *(uint8_t*)0x7fff001fef7d = t567;
    *(uint8_t*)0x7fff001fef7c = t568;
    *(uint8_t*)0x7fff001fef7b = t569;
    *(uint8_t*)0x7fff001fef7a = t570;
    *(uint8_t*)0x7fff001fef79 = t571;
    *(uint64_t*)0x7fff001fef78 = v8277;

    // 0x1805bcd1e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8344;

    // 0x1805bcdb6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x58;
    *(uint8_t*)0x7fff001fefde = 0x65;
    *(uint8_t*)0x7fff001fefdd = 0x23;
    *(uint8_t*)0x7fff001fefdc = 0x81;
    *(uint8_t*)0x7fff001fefdb = 0x86;
    *(uint8_t*)0x7fff001fefda = 0xd8;
    *(uint8_t*)0x7fff001fefd9 = 0xea;
    *(uint64_t*)0x7fff001fefd8 = v8507;

    // 0x1803b3b4b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1803b3b50;

    // 0x1803b3b58: call r13
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1803b3b5b;

    // 0x44c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

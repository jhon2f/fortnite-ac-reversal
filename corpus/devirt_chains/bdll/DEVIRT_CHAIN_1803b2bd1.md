# Devirtualized pseudocode — chain bdll_1803b2bd1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b2bd1` |
| seed | `0xefd6e0947d80c585` |
| insns_emulated | `3638` |
| expected_insns | `1136` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2d693c433287236d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1102 |
| raw mem_writes | 6169 |
| stmts after lifting | 2575 |
| constant-only writes before fold | 1364 |
| constant-only writes after fold  | 1364 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 734 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x2d693c43328710c1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef78
   rip = 0x2d693c433287236f
```

## CSE common sub-expressions

```
    t1 = (v2858 - v2792)
    t2 = (v2868 - v2800)
    t3 = (v2880 + v2872)
    t4 = (v2800 + v2792)
    t5 = (v2894 + v2890)
    t6 = (v3447 - v3440)
    t7 = (v3457 + v3449)
    t8 = (v3440 + v2792)
    t9 = (v3482 + v3478)
   t10 = (v3522 - v3515)
   t11 = (v3543 + v3535)
   t12 = (v3515 + v2792)
   t13 = (v3557 + v3553)
   t14 = (v3659 + v3565)
   t15 = (v3682 + v3581)
   t16 = (v3646 + v2870)
   t17 = (v4021 - v3669)
   t18 = (v4033 + v4023)
   t19 = (v4023 - v4336)
   t20 = (v4395 + v4345)
   t21 = (v4727 - v4628)
   t22 = (v4751 + v4735)
   t23 = (v4033 + v2870)
   t24 = (v4767 - v4777)
   t25 = (v4781 - v4628)
   t26 = (v4014 + v4797)
   t27 = (v4799 + v4628)
   t28 = (v4807 + v4777)
   t29 = (v4797 - v4857)
   t30 = (v4859 + v4850)
   t31 = (v4875 + v4867)
   t32 = (v5606 ^ v5602)
   t33 = (v5608 * v5602)
   t34 = (v5619 >> 0x3c)
   t35 = (v5628 >> 0x20)
   t36 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t37 = (v5637 ^ v5615)
   t38 = (v5653 ^ v5651)
   t39 = (v5655 * v5651)
   t40 = (v5666 >> 0x3c)
   t41 = (v5675 >> 0x20)
   t42 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t43 = (v5644 * v5602)
   t44 = (v5684 ^ v5662)
   t45 = (v5695 * v5651)
   t46 = (v5691 ^ v5702)
   t47 = (v5715 ^ v5713)
   t48 = (v5717 * v5713)
   t49 = (v5728 >> 0x3c)
   t50 = (v5737 >> 0x20)
   t51 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
   t52 = (v5753 ^ v5706)
   t53 = (v5746 ^ v5724)
   t54 = (v5762 * v5713)
   t55 = (v5769 ^ v5702)
   t56 = (v5780 ^ v5773)
   t57 = (v5782 | v5755)
   t58 = concat(0xc3c838, ((v5851 == 1) ? 0x1 : 0x0))
   t59 = (v5864 ^ v5862)
   t60 = (v5866 * v5862)
   t61 = (v5877 >> 0x3c)
   t62 = (v5886 >> 0x20)
   t63 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
   t64 = (v5895 ^ v5873)
   t65 = (v5902 * v5862)
   t66 = (v5909 ^ v5702)
   t67 = concat(0x0, ((v5928 == 1) ? 0x1 : 0x0))
   t68 = (v5958 ^ v5956)
   t69 = (v5960 * v5956)
   t70 = (v5971 >> 0x3c)
   t71 = (v5980 >> 0x20)
   t72 = (v5982 >> (zext<64>(extract<7:0>(v5973)) & 0x3f))
   t73 = (v5989 ^ v5967)
   t74 = (v5996 * v5956)
   t75 = (v6003 ^ v5702)
   t76 = (v6025 - v5574)
   t77 = (v6051 + v6043)
   t78 = zext<?>(v6102)
   t79 = zext<?>(v6107)
   t80 = zext<?>(v6115)
   t81 = zext<?>(v6124)
   t82 = zext<?>(v6129)
   t83 = (v6138 >> 0x16)
   t84 = (v6147 >> 0x16)
   t85 = zext<?>(v6156)
   t86 = zext<?>(v6166)
   t87 = zext<?>(v6169)
   t88 = zext<?>(v6177)
   t89 = zext<?>(v6185)
   t90 = (v6193 >> 0x17)
   t91 = zext<?>(v6202)
   t92 = zext<?>(v6205)
   t93 = (v6213 >> 0x17)
   t94 = zext<?>(v6222)
   t95 = concat(0x0, (((~(v6240) & ~(v6244)) == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, (((~(v6257) & ~(v6261)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v6265)
   t98 = zext<?>(v6276)
   t99 = zext<?>(v6284)
  t100 = zext<?>(v6293)
  t101 = zext<?>(v6302)
  t102 = (v6294 << 0x17)
  t103 = (v6186 | v6310)
  t104 = (v6324 >> 0x2d)
  t105 = (v6100 >> 0x2d)
  t106 = zext<?>(v6342)
  t107 = (v6350 >> 0x2e)
  t108 = (v6333 >> 0x2e)
  t109 = concat(0x0, (((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6383)
  t111 = concat(0x0, ((v6404 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v6408)
  t113 = zext<?>(v6416)
  t114 = concat(0x0, (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6464)
  t116 = zext<?>(v6473)
  t117 = concat(0x0, ((v6494 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6498)
  t119 = zext<?>(v6506)
  t120 = zext<?>(v6514)
  t121 = zext<?>(v6523)
  t122 = zext<?>(v6532)
  t123 = zext<?>(v6541)
  t124 = (v6550 & v6317)
  t125 = (v6542 << 0x2e)
  t126 = (v6552 | v6559)
  t127 = (v6720 - v6566)
  t128 = (v6566 - v6753)
  t129 = (v6769 - v6753)
  t130 = (v6771 - v6763)
  t131 = (v6763 + v6753)
  t132 = (v6877 - v6827)
  t133 = (v6879 - v6873)
  t134 = (v6926 + v6753)
  t135 = (v6928 - v3565)
  t136 = zext<?>(v6988)
  t137 = (v7003 >> 0x14)
  t138 = zext<?>(v7032)
  t139 = (v7049 & v7047)
  t140 = zext<?>(v7071)
  t141 = zext<?>(v7074)
  t142 = zext<?>(v7082)
  t143 = zext<?>(v7090)
  t144 = (v6991 >> 0x15)
  t145 = zext<?>(v7116)
  t146 = zext<?>(v7119)
  t147 = concat(0x0, (((~(v7136) & ~(v7140)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v7161)
  t149 = (v7180 << 0x15)
  t150 = (v7091 | v7190)
  t151 = (v7098 >> 0x29)
  t152 = zext<?>(v7240)
  t153 = zext<?>(v7248)
  t154 = (v7256 >> 0x2a)
  t155 = zext<?>(v7285)
  t156 = zext<?>(v7294)
  t157 = concat(0x0, (((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v7326)
  t159 = concat(0x0, ((v7347 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7351)
  t161 = zext<?>(v7354)
  t162 = zext<?>(v7362)
  t163 = zext<?>(v7442)
  t164 = (v7461 << 0x2a)
  t165 = (v7197 & v7478)
  t166 = (v7480 | v7471)
  t167 = (v7505 >> 0x3f)
  t168 = zext<?>(v7514)
  t169 = (v7503 >> 0x3e)
  t170 = zext<?>(v7552)
  t171 = zext<?>(v7560)
  t172 = concat(0x1fff, (((~(v7572) & ~(v7576)) == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((v7347 == 1) ? 0x1 : 0x0) & v7323))
  t174 = concat(0x0, ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323)))
  t175 = concat(0x0, ((v7607 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v7607 == 1) ? 0x1 : 0x0) & ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323))))
  t177 = concat(0x0, ((((v7607 == 1) ? 0x1 : 0x0) & ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323))) | (((~(v7572) & ~(v7576)) == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, (((((v7607 == 1) ? 0x1 : 0x0) & ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323))) | (((~(v7572) & ~(v7576)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7507)))
  t179 = zext<?>(v7709)
  t180 = (v7710 << 0x3f)
  t181 = ((extract<0:0>((v7487 >> 0x3f)) == 0) ? v7487 : (v7487 & (v7487 - 0x8000000000000000)))
  t182 = (v7720 | v7712)
  t183 = (v7729 & v7722)
  t184 = (v7738 >> 0x23)
  t185 = (v7740 * v7747)
  t186 = (v7747 >> 0x23)
  t187 = (v7753 * v7722)
  t188 = (v7760 + v7749)
  t189 = (v7731 * v7051)
  t190 = extract<127:64>((zext<?>(v7731) * zext<?>(v7051)))
  t191 = (v7777 << 0x23)
  t192 = (v7764 >> 0x1d)
  t193 = (v7779 + v7772)
  t194 = zext<?>(v7801)
  t195 = zext<?>(v7810)
  t196 = zext<?>(v7820)
  t197 = zext<?>(v7823)
  t198 = (v7831 >> 0x15)
  t199 = zext<?>(v7840)
  t200 = zext<?>(v7843)
  t201 = (v7851 >> 0x15)
  t202 = concat(0x0, (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7888)
  t204 = zext<?>(v7897)
  t205 = (v7898 << 0x15)
  t206 = (v7824 | v7908)
  t207 = zext<?>(v7924)
  t208 = (v7932 >> 0x2a)
  t209 = zext<?>(v7941)
  t210 = zext<?>(v7951)
  t211 = (v7959 >> 0x2a)
  t212 = zext<?>(v7968)
  t213 = zext<?>(v7971)
  t214 = concat(0x0, (((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, ((v8008 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v8012)
  t217 = zext<?>(v8015)
  t218 = zext<?>(v8023)
  t219 = zext<?>(v8031)
  t220 = (v7915 & v8040)
  t221 = zext<?>(v8049)
  t222 = zext<?>(v8058)
  t223 = (v8050 << 0x2a)
  t224 = (v8042 | v8066)
  t225 = (v7793 >> 0x3f)
  t226 = zext<?>(v8087)
  t227 = (v7818 >> 0x3f)
  t228 = concat(extract<63:8>(v8088), (extract<7:0>((v8080 + (v7811 * 0x2))) ^ extract<7:0>(v8090)))
  t229 = concat(extract<63:8>(v8183), (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0))
  t230 = concat(0x0, (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))
  t231 = concat(0x0, ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0))))
  t232 = concat(0x0, ((v8217 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((v8217 == 1) ? 0x1 : 0x0) & ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))))
  t234 = concat(0x0, ((((v8217 == 1) ? 0x1 : 0x0) & ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))) | (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, (((((v8217 == 1) ? 0x1 : 0x0) & ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))) | (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>((v8080 + (v7811 * 0x2))) ^ extract<7:0>(v8090))))
  t236 = zext<?>(v8243)
  t237 = (v8244 << 0x3f)
  t238 = ((extract<0:0>((v8073 >> 0x3f)) == 0) ? v8073 : (v8073 & (v8073 - 0x8000000000000000)))
  t239 = (v8254 | v8246)
  t240 = (v8263 - v8256)
  t241 = (v8273 + v8256)
  t242 = (v8423 - v8389)
  t243 = (v8465 + v8457)
  t244 = (v8883 * v8881)
  t245 = (v8889 >> 0x20)
  t246 = (v8898 >> 0x3c)
  t247 = (v8891 >> (zext<64>(extract<7:0>(v8900)) & 0x3f))
  t248 = (v8907 ^ v8885)
  t249 = (v8914 * v8881)
  t250 = (v8921 ^ v8873)
  t251 = (v8932 * v8925)
  t252 = -(v8934)
  t253 = (v8950 * v8925)
  t254 = -(v8952)
  t255 = (v8875 * v8925)
  t256 = -(v8968)
  t257 = (v8984 * v8925)
  t258 = (v8990 ^ v8873)
  t259 = (v8992 ^ v8986)
  t260 = (v8877 * v8925)
  t261 = (v9010 - v9006)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2050)
  t270 = extract<55:48>(v2050)
  t271 = extract<47:40>(v2050)
  t272 = extract<39:32>(v2050)
  t273 = extract<31:24>(v2050)
  t274 = extract<23:16>(v2050)
  t275 = extract<15:8>(v2050)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2247)
  t319 = extract<55:48>(v2247)
  t320 = extract<47:40>(v2247)
  t321 = extract<39:32>(v2247)
  t322 = extract<31:24>(v2247)
  t323 = extract<23:16>(v2247)
  t324 = extract<15:8>(v2247)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v3293)
  t347 = extract<55:48>(v3293)
  t348 = extract<47:40>(v3293)
  t349 = extract<39:32>(v3293)
  t350 = extract<31:24>(v3293)
  t351 = extract<23:16>(v3293)
  t352 = extract<15:8>(v3293)
  t353 = extract<63:56>(v3306)
  t354 = extract<55:48>(v3306)
  t355 = extract<47:40>(v3306)
  t356 = extract<39:32>(v3306)
  t357 = extract<31:24>(v3306)
  t358 = extract<23:16>(v3306)
  t359 = extract<15:8>(v3306)
  t360 = extract<63:56>(v3319)
  t361 = extract<55:48>(v3319)
  t362 = extract<47:40>(v3319)
  t363 = extract<39:32>(v3319)
  t364 = extract<31:24>(v3319)
  t365 = extract<23:16>(v3319)
  t366 = extract<15:8>(v3319)
  t367 = extract<63:56>(v3332)
  t368 = extract<55:48>(v3332)
  t369 = extract<47:40>(v3332)
  t370 = extract<39:32>(v3332)
  t371 = extract<31:24>(v3332)
  t372 = extract<23:16>(v3332)
  t373 = extract<15:8>(v3332)
  t374 = extract<63:56>(v3345)
  t375 = extract<55:48>(v3345)
  t376 = extract<47:40>(v3345)
  t377 = extract<39:32>(v3345)
  t378 = extract<31:24>(v3345)
  t379 = extract<23:16>(v3345)
  t380 = extract<15:8>(v3345)
  t381 = extract<63:56>(v3358)
  t382 = extract<55:48>(v3358)
  t383 = extract<47:40>(v3358)
  t384 = extract<39:32>(v3358)
  t385 = extract<31:24>(v3358)
  t386 = extract<23:16>(v3358)
  t387 = extract<15:8>(v3358)
  t388 = extract<63:56>(v3371)
  t389 = extract<55:48>(v3371)
  t390 = extract<47:40>(v3371)
  t391 = extract<39:32>(v3371)
  t392 = extract<31:24>(v3371)
  t393 = extract<23:16>(v3371)
  t394 = extract<15:8>(v3371)
  t395 = extract<63:56>(v3397)
  t396 = extract<55:48>(v3397)
  t397 = extract<47:40>(v3397)
  t398 = extract<39:32>(v3397)
  t399 = extract<31:24>(v3397)
  t400 = extract<23:16>(v3397)
  t401 = extract<15:8>(v3397)
  t402 = extract<63:56>(v3410)
  t403 = extract<55:48>(v3410)
  t404 = extract<47:40>(v3410)
  t405 = extract<39:32>(v3410)
  t406 = extract<31:24>(v3410)
  t407 = extract<23:16>(v3410)
  t408 = extract<15:8>(v3410)
  t409 = extract<63:56>(v2870)
  t410 = extract<55:48>(v2870)
  t411 = extract<47:40>(v2870)
  t412 = extract<39:32>(v2870)
  t413 = extract<31:24>(v2870)
  t414 = extract<23:16>(v2870)
  t415 = extract<15:8>(v2870)
  t416 = extract<63:56>(v3565)
  t417 = extract<55:48>(v3565)
  t418 = extract<47:40>(v3565)
  t419 = extract<39:32>(v3565)
  t420 = extract<31:24>(v3565)
  t421 = extract<23:16>(v3565)
  t422 = extract<15:8>(v3565)
  t423 = extract<63:56>(v3724)
  t424 = extract<55:48>(v3724)
  t425 = extract<47:40>(v3724)
  t426 = extract<39:32>(v3724)
  t427 = extract<31:24>(v3724)
  t428 = extract<23:16>(v3724)
  t429 = extract<15:8>(v3724)
  t430 = extract<63:56>(v4827)
  t431 = extract<55:48>(v4827)
  t432 = extract<47:40>(v4827)
  t433 = extract<39:32>(v4827)
  t434 = extract<31:24>(v4827)
  t435 = extract<23:16>(v4827)
  t436 = extract<15:8>(v4827)
  t437 = (v5913 - v5920)
  t438 = extract<63:56>(v6007)
  t439 = extract<55:48>(v6007)
  t440 = extract<47:40>(v6007)
  t441 = extract<39:32>(v6007)
  t442 = extract<31:24>(v6007)
  t443 = extract<23:16>(v6007)
  t444 = extract<15:8>(v6007)
  t445 = extract<31:0>(v6100)
  t446 = (v6102 & extract<31:0>(v6105))
  t447 = (v6107 + v6107)
  t448 = extract<31:0>((v5604 + v6105))
  t449 = (v6124 - v6115)
  t450 = (extract<31:0>(v6149) & extract<31:0>(v6140))
  t451 = (v6166 & 0x7fffff)
  t452 = (v6124 & 0x7fffff)
  t453 = (v6129 & 0x7fffff)
  t454 = extract<31:0>(v6195)
  t455 = (v6202 & 0x7fffff)
  t456 = (extract<31:0>(v6195) + extract<31:0>(v6215))
  t457 = (v6169 - v6177)
  t458 = (v6185 - v6177)
  t459 = (v6222 + extract<31:0>(v6246))
  t460 = (v6265 & 0x7fffff)
  t461 = (v6265 - v6156)
  t462 = (v6284 - extract<31:0>(v6263))
  t463 = (0x7fffff & v6293)
  t464 = (extract<31:0>(v6335) & extract<31:0>(v6326))
  t465 = (v6205 - v6276)
  t466 = (extract<31:0>(v6215) + extract<31:0>(v6246))
  t467 = (v6383 & 0x7fffff)
  t468 = (extract<31:0>(v6406) & extract<31:0>(v6246))
  t469 = (v6408 | extract<31:0>(v6381))
  t470 = (v6302 - v6276)
  t471 = (v6156 + extract<31:0>(v6263))
  t472 = -(v6464)
  t473 = (v6473 & 0x7fffff)
  t474 = (extract<31:0>(v6496) & extract<31:0>(v6263))
  t475 = (v6498 | extract<31:0>(v6456))
  t476 = (v6506 + v6342)
  t477 = (extract<31:0>(v6359) + extract<31:0>(v6352))
  t478 = (v6523 + v6416)
  t479 = (v6532 - v6514)
  t480 = extract<63:56>(v6680)
  t481 = extract<55:48>(v6680)
  t482 = extract<47:40>(v6680)
  t483 = extract<39:32>(v6680)
  t484 = extract<31:24>(v6680)
  t485 = extract<23:16>(v6680)
  t486 = extract<15:8>(v6680)
  t487 = extract<63:56>(v6734)
  t488 = extract<55:48>(v6734)
  t489 = extract<47:40>(v6734)
  t490 = extract<39:32>(v6734)
  t491 = extract<31:24>(v6734)
  t492 = extract<23:16>(v6734)
  t493 = extract<15:8>(v6734)
  t494 = extract<63:56>(v6799)
  t495 = extract<55:48>(v6799)
  t496 = extract<47:40>(v6799)
  t497 = extract<39:32>(v6799)
  t498 = extract<31:24>(v6799)
  t499 = extract<23:16>(v6799)
  t500 = extract<15:8>(v6799)
  t501 = extract<63:56>(v6948)
  t502 = extract<55:48>(v6948)
  t503 = extract<47:40>(v6948)
  t504 = extract<39:32>(v6948)
  t505 = extract<31:24>(v6948)
  t506 = extract<23:16>(v6948)
  t507 = extract<15:8>(v6948)
  t508 = extract<31:0>(v6971)
  t509 = (extract<31:0>(v7028) & 0x1fffff)
  t510 = extract<31:24>(v7032)
  t511 = extract<23:16>(v7032)
  t512 = extract<15:8>(v7032)
  t513 = extract<63:56>(v7051)
  t514 = extract<55:48>(v7051)
  t515 = extract<47:40>(v7051)
  t516 = extract<39:32>(v7051)
  t517 = extract<31:24>(v7051)
  t518 = extract<23:16>(v7051)
  t519 = extract<15:8>(v7051)
  t520 = extract<31:0>(v7069)
  t521 = (v7071 & 0x1fffff)
  t522 = (v6988 & 0x1fffff)
  t523 = extract<31:0>(v7100)
  t524 = (extract<31:0>(v7100) & 0x1fffff)
  t525 = (v7074 - v7082)
  t526 = (v7116 + extract<31:0>(v7142))
  t527 = (v7161 & 0x1fffff)
  t528 = extract<31:0>(v7258)
  t529 = (extract<31:0>(v7258) & 0x1fffff)
  t530 = (v7119 - v7240)
  t531 = extract<31:0>(v7142)
  t532 = (v7326 & 0x1fffff)
  t533 = extract<31:0>(v7349)
  t534 = (v7351 & extract<31:0>(v7142))
  t535 = (v7354 | extract<31:0>(v7317))
  t536 = (v7285 + v7362)
  t537 = extract<31:0>(v7507)
  t538 = (v7442 & 0x1fffff)
  t539 = (v7294 - v7552)
  t540 = (v7362 & 0x1fffff)
  t541 = (((((v7607 == 1) ? 0x1 : 0x0) & ((((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0) | (((v7347 == 1) ? 0x1 : 0x0) & v7323))) | (((~(v7572) & ~(v7576)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7507))
  t542 = zext<?>(v7708)
  t543 = ((extract<95:64>((zext<?>(v7731) * zext<?>(v7051))) + extract<31:0>(v7786)) + zext<?>(v7795))
  t544 = (v7801 & 0x3f)
  t545 = extract<31:0>((v7793 + v7818))
  t546 = (v7820 & 0x1fffff)
  t547 = extract<31:0>(v7833)
  t548 = (v7840 & 0x1fffff)
  t549 = (v7032 - v7823)
  t550 = (extract<31:0>(v7853) + extract<31:0>(v7875))
  t551 = (extract<31:0>(v7833) + v7888)
  t552 = (v7810 << 0x16)
  t553 = (extract<31:0>(v7934) | v7924)
  t554 = (v7897 & 0x1fffff)
  t555 = extract<31:0>(v7961)
  t556 = (v7968 & 0x1fffff)
  t557 = (v7843 - v7951)
  t558 = (v7888 & 0x1fffff)
  t559 = extract<31:0>(v8010)
  t560 = (v8012 & extract<31:0>(v7875))
  t561 = (v8015 | extract<31:0>(v7994))
  t562 = (v8023 + v7941)
  t563 = (extract<31:0>(v7961) + v8031)
  t564 = (0x1fffff & v8049)
  t565 = extract<31:0>((v8080 + (v7811 * 0x2)))
  t566 = (v7971 - v8058)
  t567 = extract<63:56>(v8131)
  t568 = extract<55:48>(v8131)
  t569 = extract<47:40>(v8131)
  t570 = extract<39:32>(v8131)
  t571 = extract<31:24>(v8131)
  t572 = extract<23:16>(v8131)
  t573 = extract<15:8>(v8131)
  t574 = extract<63:56>(v8144)
  t575 = extract<55:48>(v8144)
  t576 = extract<47:40>(v8144)
  t577 = extract<39:32>(v8144)
  t578 = extract<31:24>(v8144)
  t579 = extract<23:16>(v8144)
  t580 = extract<15:8>(v8144)
  t581 = extract<63:56>(v8157)
  t582 = extract<55:48>(v8157)
  t583 = extract<47:40>(v8157)
  t584 = extract<39:32>(v8157)
  t585 = extract<31:24>(v8157)
  t586 = extract<23:16>(v8157)
  t587 = extract<15:8>(v8157)
  t588 = extract<63:56>(v8183)
  t589 = extract<55:48>(v8183)
  t590 = extract<47:40>(v8183)
  t591 = extract<39:32>(v8183)
  t592 = extract<31:24>(v8183)
  t593 = extract<23:16>(v8183)
  t594 = extract<15:8>(v8183)
  t595 = (v8031 & 0x1fffff)
  t596 = (((((v8217 == 1) ? 0x1 : 0x0) & ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) | (((v8008 == 1) ? 0x1 : 0x0) & (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0)))) | (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>((v8080 + (v7811 * 0x2))) ^ extract<7:0>(v8090)))
  t597 = zext<?>(v8242)
  t598 = extract<63:56>(v8277)
  t599 = extract<55:48>(v8277)
  t600 = extract<47:40>(v8277)
  t601 = extract<39:32>(v8277)
  t602 = extract<31:24>(v8277)
  t603 = extract<23:16>(v8277)
  t604 = extract<15:8>(v8277)
  t605 = extract<63:56>(v8702)
  t606 = extract<55:48>(v8702)
  t607 = extract<47:40>(v8702)
  t608 = extract<39:32>(v8702)
  t609 = extract<31:24>(v8702)
  t610 = extract<23:16>(v8702)
  t611 = extract<15:8>(v8702)
  t612 = extract<63:56>(v8706)
  t613 = extract<55:48>(v8706)
  t614 = extract<47:40>(v8706)
  t615 = extract<39:32>(v8706)
  t616 = extract<31:24>(v8706)
  t617 = extract<23:16>(v8706)
  t618 = extract<15:8>(v8706)
  t619 = extract<63:56>(v8726)
  t620 = extract<55:48>(v8726)
  t621 = extract<47:40>(v8726)
  t622 = extract<39:32>(v8726)
  t623 = extract<31:24>(v8726)
  t624 = extract<23:16>(v8726)
  t625 = extract<15:8>(v8726)
  t626 = extract<63:56>(v8722)
  t627 = extract<55:48>(v8722)
  t628 = extract<47:40>(v8722)
  t629 = extract<39:32>(v8722)
  t630 = extract<31:24>(v8722)
  t631 = extract<23:16>(v8722)
  t632 = extract<15:8>(v8722)
  t633 = extract<63:56>(v8680)
  t634 = extract<55:48>(v8680)
  t635 = extract<47:40>(v8680)
  t636 = extract<39:32>(v8680)
  t637 = extract<31:24>(v8680)
  t638 = extract<23:16>(v8680)
  t639 = extract<15:8>(v8680)
  t640 = extract<63:56>(v8736)
  t641 = extract<55:48>(v8736)
  t642 = extract<47:40>(v8736)
  t643 = extract<39:32>(v8736)
  t644 = extract<31:24>(v8736)
  t645 = extract<23:16>(v8736)
  t646 = extract<15:8>(v8736)
  t647 = extract<63:56>(v8714)
  t648 = extract<55:48>(v8714)
  t649 = extract<47:40>(v8714)
  t650 = extract<39:32>(v8714)
  t651 = extract<31:24>(v8714)
  t652 = extract<23:16>(v8714)
  t653 = extract<15:8>(v8714)
  t654 = extract<63:56>(v9006)
  t655 = extract<55:48>(v9006)
  t656 = extract<47:40>(v9006)
  t657 = extract<39:32>(v9006)
  t658 = extract<31:24>(v9006)
  t659 = extract<23:16>(v9006)
  t660 = extract<15:8>(v9006)
  t661 = extract<7:0>(v9023)
  t662 = (0x2 * extract<7:0>(v9023))
  t663 = (0x3 * extract<7:0>(v9023))
  t664 = (0x4 * extract<7:0>(v9023))
  t665 = (0x5 * extract<7:0>(v9023))
  t666 = (0x6 * extract<7:0>(v9023))
  t667 = (0x7 * extract<7:0>(v9023))
  t668 = (0x8 * extract<7:0>(v9023))
  t669 = (0x9 * extract<7:0>(v9023))
  t670 = (0xa * extract<7:0>(v9023))
  t671 = (0xb * extract<7:0>(v9023))
  t672 = (0xc * extract<7:0>(v9023))
  t673 = (0xd * extract<7:0>(v9023))
  t674 = (0xe * extract<7:0>(v9023))
  t675 = (0xf * extract<7:0>(v9023))
  t676 = (0x10 * extract<7:0>(v9023))
  t677 = (0x11 * extract<7:0>(v9023))
  t678 = (0x12 * extract<7:0>(v9023))
  t679 = (0x13 * extract<7:0>(v9023))
  t680 = (0x14 * extract<7:0>(v9023))
  t681 = (0x15 * extract<7:0>(v9023))
  t682 = (0x16 * extract<7:0>(v9023))
  t683 = (0x17 * extract<7:0>(v9023))
  t684 = (0x18 * extract<7:0>(v9023))
  t685 = (0x19 * extract<7:0>(v9023))
  t686 = (0x1a * extract<7:0>(v9023))
  t687 = (0x1b * extract<7:0>(v9023))
  t688 = (0x1c * extract<7:0>(v9023))
  t689 = (0x1d * extract<7:0>(v9023))
  t690 = (0x1e * extract<7:0>(v9023))
  t691 = (0x1f * extract<7:0>(v9023))
  t692 = (0x20 * extract<7:0>(v9023))
  t693 = (0x21 * extract<7:0>(v9023))
  t694 = (0x22 * extract<7:0>(v9023))
  t695 = (0x23 * extract<7:0>(v9023))
  t696 = (0x24 * extract<7:0>(v9023))
  t697 = (0x25 * extract<7:0>(v9023))
  t698 = (0x26 * extract<7:0>(v9023))
  t699 = (0x27 * extract<7:0>(v9023))
  t700 = (0x28 * extract<7:0>(v9023))
  t701 = (0x29 * extract<7:0>(v9023))
  t702 = (0x2a * extract<7:0>(v9023))
  t703 = (0x2b * extract<7:0>(v9023))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b4c855: mov rax, qword ptr [r12]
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

    // 0x1805bbce8: imul rdx, rbx
    rdx = v2882;

    // 0x1805bbcec: add rax, r15
    rax = t4;

    // 0x1805bbcef: add rax, rdx
    rax = t5;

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
    rcx = t6;

    // 0x1805bbee9: add rdx, rcx
    rdx = t7;

    // 0x1805bbef0: imul rdx, rbx
    rdx = v3459;

    // 0x1805bbef4: add rax, r15
    rax = t8;

    // 0x1805bbef7: add rax, rdx
    rax = t9;

    // 0x1805bbf1c: mov rcx, r13
    rcx = v2870;

    // 0x1805bbf23: sub rcx, rax
    rcx = t10;

    // 0x1805bbf30: add rdx, rcx
    rdx = t11;

    // 0x1805bbf33: imul rdx, rbx
    rdx = v3545;

    // 0x1805bbf37: add rax, r15
    rax = t12;

    // 0x1805bbf3a: mov rsi, r15
    rsi = v2792;

    // 0x1805bbf3d: add rax, rdx
    rax = t13;

    // 0x1805bbf7b: mov r15, r11
    r15 = v2796;

    // 0x1805bbf81: mov rbx, rdx
    rbx = v3621;

    // 0x1805bbf95: mov r11, rcx
    r11 = v3638;

    // 0x1805bbfa9: add rcx, rsi
    rcx = t14;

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
    r8 = t15;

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
    rsi = v3623;

    // 0x1805bc0ae: lea rdx, [r11 + r13]
    rdx = t16;

    // 0x1805bc0c4: mov r10, r15
    r10 = v3619;

    // 0x1805bc0d5: sub rdi, r9
    rdi = t17;

    // 0x1805bc0ec: mov r15, r14
    r15 = v3577;

    // 0x1805bc0f3: mov rdx, r14
    rdx = v3577;

    // 0x1805bc0fa: mov rcx, r14
    rcx = v3577;

    // 0x1805bc193: lea r8, [r9 + rdi]
    r8 = t18;

    // 0x1805bc197: sub rdi, r12
    rdi = t19;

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
    rsi = t20;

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
    r12 = t21;

    // 0x1805bc2d4: mov rdi, rcx
    rdi = v4720;

    // 0x1805bc2e1: add rax, rsi
    rax = v4749;

    // 0x1805bc2e4: add rax, r12
    rax = t22;

    // 0x1805bc2e7: add r9, qword ptr [rbp - 0x20]
    r9 = t23;

    // 0x1805bc2eb: mov r15, qword ptr [rbp - 0x38]
    r15 = v2856;

    // 0x1805bc2ef: imul rax, r15
    rax = v4759;

    // 0x1805bc2f3: sub r9, rax
    r9 = t24;

    // 0x1805bc2f6: sub r9, r8
    r9 = t25;

    // 0x1805bc2f9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3565;

    // 0x1805bc2fd: add r13, rcx
    r13 = t26;

    // 0x1805bc300: add r13, r8
    r13 = t27;

    // 0x1805bc303: add r13, rax
    r13 = t28;

    // 0x1805bc30b: add r13, r9
    r13 = v4815;

    // 0x1805bc31c: mov r12, qword ptr [rbp - 0x58]
    r12 = v3619;

    // 0x1805bc32a: sub rcx, rdx
    rcx = t29;

    // 0x1805bc32d: add rcx, rax
    rcx = t30;

    // 0x1805bc33a: add rsi, rcx
    rsi = t31;

    // 0x1805bc348: mov r11, rdi
    r11 = v4747;

    // 0x1805bc355: sub rax, rsi
    rax = v4904;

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

    // 0x1805bc483: imul rdx, r8
    rdx = v5255;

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
    rdx = v5263;

    // 0x1805bc51c: mov rsi, r14
    rsi = v5437;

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

    // 0x1805bc590: mov r15, qword ptr [rbp - 0x50]
    r15 = v3358;

    // 0x1805bc594: mov r8, r15
    r8 = v5604;

    // 0x1805bc597: xor r8, rdi
    r8 = t32;

    // 0x1805bc59a: imul r8, rdi
    r8 = t33;

    // 0x1805bc59e: mov rcx, r8
    rcx = v5615;

    // 0x1805bc5a1: shr rcx, 0x3c
    rcx = t34;

    // 0x1805bc5a5: mov rsi, r8
    rsi = v5615;

    // 0x1805bc5a8: shr rsi, 0x20
    rsi = t35;

    // 0x1805bc5ac: shr rsi, cl
    rsi = t36;

    // 0x1805bc5af: xor rsi, r8
    rsi = t37;

    // 0x1805bc5bc: mov r9, r15
    r9 = v5604;

    // 0x1805bc5bf: xor r9, r8
    r9 = t38;

    // 0x1805bc5c2: imul r9, r8
    r9 = t39;

    // 0x1805bc5c6: mov rcx, r9
    rcx = v5662;

    // 0x1805bc5c9: shr rcx, 0x3c
    rcx = t40;

    // 0x1805bc5cd: mov r14, r9
    r14 = v5662;

    // 0x1805bc5d0: shr r14, 0x20
    r14 = t41;

    // 0x1805bc5d4: shr r14, cl
    r14 = t42;

    // 0x1805bc5d7: imul rsi, rdi
    rsi = t43;

    // 0x1805bc5db: xor r14, r9
    r14 = t44;

    // 0x1805bc5de: imul r14, r8
    r14 = t45;

    // 0x1805bc5e2: xor rsi, r14
    rsi = t46;

    // 0x1805bc5ef: mov r8, r15
    r8 = v5604;

    // 0x1805bc5f2: xor r8, rdi
    r8 = t47;

    // 0x1805bc5f5: imul r8, rdi
    r8 = t48;

    // 0x1805bc5f9: mov rcx, r8
    rcx = v5724;

    // 0x1805bc5fc: shr rcx, 0x3c
    rcx = t49;

    // 0x1805bc600: mov r9, r8
    r9 = v5724;

    // 0x1805bc603: shr r9, 0x20
    r9 = t50;

    // 0x1805bc607: shr r9, cl
    r9 = t51;

    // 0x1805bc614: xor rcx, rsi
    rcx = t52;

    // 0x1805bc617: xor r9, r8
    r9 = t53;

    // 0x1805bc61a: imul r9, rdi
    r9 = t54;

    // 0x1805bc61e: xor r9, r14
    r9 = t55;

    // 0x1805bc62b: xor r8, r9
    r8 = t56;

    // 0x1805bc632: mov rsi, r12
    rsi = v4848;

    // 0x1805bc63d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3621;

    // 0x1805bc64c: lea r11, [rax + rdx]
    r11 = v5574;

    // 0x1805bc661: or r8, rcx
    r8 = t57;

    // 0x1805bc664: sete bl
    rbx = t58;

    // 0x1805bc674: mov r9, r15
    r9 = v5604;

    // 0x1805bc677: xor r9, r8
    r9 = t59;

    // 0x1805bc67a: imul r9, r8
    r9 = t60;

    // 0x1805bc67e: mov rcx, r9
    rcx = v5873;

    // 0x1805bc681: shr rcx, 0x3c
    rcx = t61;

    // 0x1805bc685: mov r10, r9
    r10 = v5873;

    // 0x1805bc688: shr r10, 0x20
    r10 = t62;

    // 0x1805bc68c: shr r10, cl
    r10 = t63;

    // 0x1805bc68f: xor r10, r9
    r10 = t64;

    // 0x1805bc692: imul r10, r8
    r10 = t65;

    // 0x1805bc696: xor r10, r14
    r10 = t66;

    // 0x1805bc6ab: sete dil
    rdi = t67;

    // 0x1805bc6b4: mov r10, rdi
    r10 = v5936;

    // 0x1805bc6c5: mov r9, r15
    r9 = v5604;

    // 0x1805bc6c8: xor r9, r8
    r9 = t68;

    // 0x1805bc6cb: imul r9, r8
    r9 = t69;

    // 0x1805bc6cf: mov rcx, r9
    rcx = v5967;

    // 0x1805bc6d2: shr rcx, 0x3c
    rcx = t70;

    // 0x1805bc6d6: mov rdi, r9
    rdi = v5967;

    // 0x1805bc6d9: shr rdi, 0x20
    rdi = t71;

    // 0x1805bc6dd: shr rdi, cl
    rdi = t72;

    // 0x1805bc6e0: xor rdi, r9
    rdi = t73;

    // 0x1805bc6e3: imul rdi, r8
    rdi = t74;

    // 0x1805bc6e7: xor rdi, r14
    rdi = t75;

    // 0x1805bc6ee: mov rcx, rdi
    rcx = v6007;

    // 0x1805bc6f1: sub rcx, rax
    rcx = t76;

    // 0x1805bc6f4: sub rcx, rdx
    rcx = v6027;

    // 0x1805bc6f7: sub rcx, rsi
    rcx = v6035;

    // 0x1805bc704: add rax, rcx
    rax = t77;

    // 0x1805bc70e: add r11, rsi
    r11 = v6061;

    // 0x1805bc715: add r11, rax
    r11 = v6069;

    // 0x1805bc71f: mov rdi, r15
    rdi = v5604;

    // 0x1805bc722: mov ecx, edi
    rcx = t78;

    // 0x1805bc724: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3293;

    // 0x1805bc72b: and ecx, r13d
    rcx = t79;

    // 0x1805bc72e: add ecx, ecx
    rcx = t80;

    // 0x1805bc730: lea eax, [r15 + r13]
    rax = t81;

    // 0x1805bc734: mov r8d, eax
    r8 = t81;

    // 0x1805bc737: sub eax, ecx
    rax = t82;

    // 0x1805bc739: mov rcx, r13
    rcx = v6105;

    // 0x1805bc73c: shr rcx, 0x16
    rcx = t83;

    // 0x1805bc740: mov rdx, r15
    rdx = v5604;

    // 0x1805bc743: shr rdx, 0x16
    rdx = t84;

    // 0x1805bc747: and edx, ecx
    rdx = t85;

    // 0x1805bc74e: mov esi, edi
    rsi = t86;

    // 0x1805bc750: and esi, ecx
    rsi = t87;

    // 0x1805bc752: and r8d, ecx
    r8 = t88;

    // 0x1805bc755: and eax, ecx
    rax = t89;

    // 0x1805bc757: mov r12, r15
    r12 = v5604;

    // 0x1805bc75a: shr r12, 0x17
    r12 = t90;

    // 0x1805bc75e: mov r14d, r12d
    r14 = t91;

    // 0x1805bc761: and r14d, ecx
    r14 = t92;

    // 0x1805bc764: mov r11, r13
    r11 = v6105;

    // 0x1805bc767: shr r11, 0x17
    r11 = t93;

    // 0x1805bc76b: add r12d, r11d
    r12 = t94;

    // 0x1805bc774: seta r9b
    r9 = t95;

    // 0x1805bc77d: seta sil
    rsi = t96;

    // 0x1805bc781: add r12d, r9d
    r12 = t97;

    // 0x1805bc784: mov r15d, r12d
    r15 = t97;

    // 0x1805bc787: and r15d, ecx
    r15 = t98;

    // 0x1805bc78a: sub r12d, edx
    r12 = t99;

    // 0x1805bc78d: sub r12d, esi
    r12 = t100;

    // 0x1805bc790: and ecx, r12d
    rcx = t101;

    // 0x1805bc793: shl r12, 0x17
    r12 = t102;

    // 0x1805bc797: or rax, r12
    rax = t103;

    // 0x1805bc79a: mov r10, r13
    r10 = v6105;

    // 0x1805bc79d: shr r10, 0x2d
    r10 = t104;

    // 0x1805bc7a1: mov r8, rdi
    r8 = v6100;

    // 0x1805bc7a4: shr rdi, 0x2d
    rdi = t105;

    // 0x1805bc7a8: and edi, r10d
    rdi = t106;

    // 0x1805bc7ab: mov r12, r13
    r12 = v6105;

    // 0x1805bc7ae: shr r12, 0x2e
    r12 = t107;

    // 0x1805bc7b2: shr r8, 0x2e
    r8 = t108;

    // 0x1805bc7bb: seta bl
    rbx = t109;

    // 0x1805bc7be: add r11d, r9d
    r11 = t110;

    // 0x1805bc7cb: sete r14b
    r14 = t111;

    // 0x1805bc7cf: and r14d, r9d
    r14 = t112;

    // 0x1805bc7d2: or r14d, ebx
    r14 = t113;

    // 0x1805bc7da: mov r10, qword ptr [rbp - 0x128]
    r10 = v3724;

    // 0x1805bc7e1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2794;

    // 0x1805bc7e8: mov r9, qword ptr [rbp - 0x60]
    r9 = v3984;

    // 0x1805bc7f0: seta bl
    rbx = t114;

    // 0x1805bc7fd: mov r9, qword ptr [rbp - 0x48]
    r9 = v4827;

    // 0x1805bc805: add edx, esi
    rdx = t115;

    // 0x1805bc807: neg edx
    rdx = t116;

    // 0x1805bc812: sete r9b
    r9 = t117;

    // 0x1805bc816: and r9d, esi
    r9 = t118;

    // 0x1805bc819: or r9d, ebx
    r9 = t119;

    // 0x1805bc81c: add r9d, edi
    r9 = t120;

    // 0x1805bc81f: add r8d, r12d
    r8 = t121;

    // 0x1805bc822: add r8d, r14d
    r8 = t122;

    // 0x1805bc825: sub r8d, r9d
    r8 = t123;

    // 0x1805bc832: and rdx, rax
    rdx = t124;

    // 0x1805bc835: shl r8, 0x2e
    r8 = t125;

    // 0x1805bc839: or rdx, r8
    rdx = t126;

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

    // 0x1805bc88a: imul rdi, r15
    rdi = v6626;

    // 0x1805bc88e: add rdi, r8
    rdi = v6676;

    // 0x1805bc898: or rax, r11
    rax = v6634;

    // 0x1805bc89b: or rax, rbx
    rax = v6638;

    // 0x1805bc89e: or rax, r14
    rax = v6609;

    // 0x1805bc8a1: mov rdi, r13
    rdi = v6105;

    // 0x1805bc8a4: sub rdi, rdx
    rdi = t127;

    // 0x1805bc8ab: add rdi, rdx
    rdi = v6566;

    // 0x1805bc8b5: mov r8, qword ptr [rbp - 0x138]
    r8 = v3371;

    // 0x1805bc8bc: sub rdx, r8
    rdx = t128;

    // 0x1805bc8bf: imul rdx, r9
    rdx = v6755;

    // 0x1805bc8c3: mov r11, r9
    r11 = v6656;

    // 0x1805bc8c6: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3319;

    // 0x1805bc8cd: sub rdi, r8
    rdi = t129;

    // 0x1805bc8d0: sub rdi, rdx
    rdi = t130;

    // 0x1805bc8d3: add rdx, r8
    rdx = t131;

    // 0x1805bc8da: add rdi, rdx
    rdi = v6787;

    // 0x1805bc8e4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3215;

    // 0x1805bc8f2: mov r9, qword ptr [rbp - 0x80]
    r9 = v3384;

    // 0x1805bc905: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4615;

    // 0x1805bc918: imul rdx, rcx
    rdx = v6829;

    // 0x1805bc91c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3332;

    // 0x1805bc923: sub rdi, r9
    rdi = t132;

    // 0x1805bc926: sub rdi, rdx
    rdi = t133;

    // 0x1805bc92d: add rdi, rdx
    rdi = v6873;

    // 0x1805bc93a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3638;

    // 0x1805bc941: add rcx, r8
    rcx = t134;

    // 0x1805bc944: sub rcx, qword ptr [rbp - 0x30]
    rcx = t135;

    // 0x1805bc94c: add rcx, r10
    rcx = v6439;

    // 0x1805bc956: mov r13, qword ptr [rbp - 0x140]
    r13 = v3425;

    // 0x1805bc960: mov rax, qword ptr [rbp - 0xd0]
    rax = v3397;

    // 0x1805bc96b: lea r10d, [rax + r13]
    r10 = t136;

    // 0x1805bc96f: mov rsi, rax
    rsi = v6971;

    // 0x1805bc972: mov eax, r10d
    rax = t136;

    // 0x1805bc975: sub r10d, ecx
    r10 = t136;

    // 0x1805bc978: mov r9, rsi
    r9 = v6991;

    // 0x1805bc97b: shr r9, 0x14
    r9 = t137;

    // 0x1805bc97f: mov rcx, r13
    rcx = v6967;

    // 0x1805bc989: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3410;

    // 0x1805bc995: and ecx, ebx
    rcx = t138;

    // 0x1805bc9a4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3345;

    // 0x1805bc9ab: and rcx, rdx
    rcx = t139;

    // 0x1805bc9b5: mov rcx, rsi
    rcx = v6991;

    // 0x1805bc9b8: mov edi, ecx
    rdi = t140;

    // 0x1805bc9ba: and edi, ebx
    rdi = t141;

    // 0x1805bc9bc: and eax, ebx
    rax = t142;

    // 0x1805bc9be: and r10d, ebx
    r10 = t143;

    // 0x1805bc9c1: mov r11, rsi
    r11 = v6991;

    // 0x1805bc9c4: shr rsi, 0x15
    rsi = t144;

    // 0x1805bc9c8: mov rcx, r13
    rcx = v6967;

    // 0x1805bc9cf: lea r8d, [rcx + rsi]
    r8 = t145;

    // 0x1805bc9d3: and esi, ebx
    rsi = t146;

    // 0x1805bc9da: seta r12b
    r12 = t147;

    // 0x1805bc9e6: add r8d, r12d
    r8 = t148;

    // 0x1805bc9e9: mov edi, r8d
    rdi = t148;

    // 0x1805bc9ec: sub r8d, r9d
    r8 = t148;

    // 0x1805bc9ef: sub r8d, edx
    r8 = t148;

    // 0x1805bc9f2: mov r15d, r8d
    r15 = t148;

    // 0x1805bc9f5: shl r8, 0x15
    r8 = t149;

    // 0x1805bc9f9: or r10, r8
    r10 = t150;

    // 0x1805bc9fc: mov rax, r13
    rax = v6967;

    // 0x1805bca03: mov r8, r11
    r8 = v7098;

    // 0x1805bca06: shr r11, 0x29
    r11 = t151;

    // 0x1805bca11: and edi, ebx
    rdi = t152;

    // 0x1805bca13: and r15d, ebx
    r15 = t153;

    // 0x1805bca16: mov r11, r8
    r11 = v7213;

    // 0x1805bca19: shr r11, 0x2a
    r11 = t154;

    // 0x1805bca1d: mov rax, r13
    rax = v6967;

    // 0x1805bca2b: add eax, r11d
    rax = t155;

    // 0x1805bca2e: and r11d, ebx
    r11 = t156;

    // 0x1805bca36: seta r14b
    r14 = t157;

    // 0x1805bca3e: add ecx, r12d
    rcx = t158;

    // 0x1805bca49: sete bl
    rbx = t159;

    // 0x1805bca4c: mov esi, ebx
    rsi = t160;

    // 0x1805bca4e: and esi, r12d
    rsi = t161;

    // 0x1805bca51: or esi, r14d
    rsi = t162;

    // 0x1805bca80: add eax, esi
    rax = t163;

    // 0x1805bca82: mov r9d, eax
    r9 = t163;

    // 0x1805bca85: sub eax, dword ptr [rbp - 0x18]
    rax = t163;

    // 0x1805bca88: sub eax, edi
    rax = t163;

    // 0x1805bca8a: mov r15d, eax
    r15 = t163;

    // 0x1805bca8d: shl rax, 0x2a
    rax = t164;

    // 0x1805bca9b: and r10, rcx
    r10 = t165;

    // 0x1805bca9e: or r10, rax
    r10 = t166;

    // 0x1805bcaa1: mov rcx, r13
    rcx = v6967;

    // 0x1805bcaa8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3397;

    // 0x1805bcaaf: mov rax, rdx
    rax = v7503;

    // 0x1805bcab2: shr rax, 0x3f
    rax = t167;

    // 0x1805bcab6: xor eax, ecx
    rax = t168;

    // 0x1805bcabc: shr rdx, 0x3e
    rdx = t169;

    // 0x1805bcac3: xor edx, eax
    rdx = t168;

    // 0x1805bcaca: and r9d, eax
    r9 = t170;

    // 0x1805bcacd: and r15d, eax
    r15 = t171;

    // 0x1805bcad9: seta al
    rax = t172;

    // 0x1805bcadc: and bl, byte ptr [rbp - 0x80]
    rbx = t173;

    // 0x1805bcadf: or r14b, bl
    r14 = t174;

    // 0x1805bcae2: add esi, dword ptr [rbp - 0x90]
    rsi = t162;

    // 0x1805bcaee: sete bl
    rbx = t175;

    // 0x1805bcaf1: and bl, r14b
    rbx = t176;

    // 0x1805bcaf4: or bl, al
    rbx = t177;

    // 0x1805bcaf6: xor bl, dl
    rbx = t178;

    // 0x1805bcb02: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4885;

    // 0x1805bcb09: lea r15, [rcx + rax]
    r15 = v7640;

    // 0x1805bcb2d: xor cl, bl
    rcx = t178;

    // 0x1805bcb2f: movzx eax, cl
    rax = t179;

    // 0x1805bcb32: shl rax, 0x3f
    rax = t180;

    // 0x1805bcb36: btr r10, 0x3f
    r10 = t181;

    // 0x1805bcb3b: or r10, rax
    r10 = t182;

    // 0x1805bcb48: and rax, r10
    rax = t183;

    // 0x1805bcb4b: mov rdx, r10
    rdx = v7722;

    // 0x1805bcb4e: shr rdx, 0x23
    rdx = t184;

    // 0x1805bcb52: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3345;

    // 0x1805bcb59: imul rdx, rcx
    rdx = t185;

    // 0x1805bcb5d: shr rcx, 0x23
    rcx = t186;

    // 0x1805bcb61: imul rcx, r10
    rcx = t187;

    // 0x1805bcb65: add rcx, rdx
    rcx = t188;

    // 0x1805bcb68: mul qword ptr [rbp - 0x98]
    rax = t189;
    rdx = t190;

    // 0x1805bcb6f: mov rdi, rcx
    rdi = v7764;

    // 0x1805bcb72: shl rdi, 0x23
    rdi = t191;

    // 0x1805bcb76: shr rcx, 0x1d
    rcx = t192;

    // 0x1805bcb7a: add rdi, rax
    rdi = t193;

    // 0x1805bcb7d: adc edx, ecx
    rdx = t194;

    // 0x1805bcb7f: and edx, 0x3f
    rdx = t195;

    // 0x1805bcb82: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3410;

    // 0x1805bcb89: lea ecx, [rdi + r12]
    rcx = t196;

    // 0x1805bcb8d: and ecx, r13d
    rcx = t197;

    // 0x1805bcb90: mov r8, r12
    r8 = v7818;

    // 0x1805bcb93: shr r8, 0x15
    r8 = t198;

    // 0x1805bcb97: mov r9d, r8d
    r9 = t199;

    // 0x1805bcb9a: and r9d, r13d
    r9 = t200;

    // 0x1805bcb9d: mov rax, rdi
    rax = v7793;

    // 0x1805bcba0: shr rax, 0x15
    rax = t201;

    // 0x1805bcba9: seta sil
    rsi = t202;

    // 0x1805bcbad: mov r11, qword ptr [rbp - 0x70]
    r11 = v4920;

    // 0x1805bcbbb: add eax, esi
    rax = t203;

    // 0x1805bcbbd: add r8d, eax
    r8 = t204;

    // 0x1805bcbc0: mov r14d, r8d
    r14 = t204;

    // 0x1805bcbc3: shl r8, 0x15
    r8 = t205;

    // 0x1805bcbc7: or rcx, r8
    rcx = t206;

    // 0x1805bcbca: mov ebx, edx
    rbx = t195;

    // 0x1805bcbcc: shl ebx, 0x16
    rbx = t207;

    // 0x1805bcbcf: mov r15, rdi
    r15 = v7793;

    // 0x1805bcbd2: shr r15, 0x2a
    r15 = t208;

    // 0x1805bcbd6: or r15d, ebx
    r15 = t209;

    // 0x1805bcbde: and r14d, ebx
    r14 = t210;

    // 0x1805bcbe1: mov r11, r12
    r11 = v7818;

    // 0x1805bcbe4: shr r11, 0x2a
    r11 = t211;

    // 0x1805bcbe8: mov r10d, r11d
    r10 = t212;

    // 0x1805bcbeb: and r10d, ebx
    r10 = t213;

    // 0x1805bcbf3: seta bl
    rbx = t214;

    // 0x1805bcbfe: sete r8b
    r8 = t215;

    // 0x1805bcc02: mov r9d, r8d
    r9 = t216;

    // 0x1805bcc05: and r9d, esi
    r9 = t217;

    // 0x1805bcc08: or r9d, ebx
    r9 = t218;

    // 0x1805bcc0b: add r9d, r15d
    r9 = t219;

    // 0x1805bcc18: and rcx, rax
    rcx = t220;

    // 0x1805bcc1b: add r11d, r9d
    r11 = t221;

    // 0x1805bcc1e: and r13d, r11d
    r13 = t222;

    // 0x1805bcc21: shl r11, 0x2a
    r11 = t223;

    // 0x1805bcc25: or rcx, r11
    rcx = t224;

    // 0x1805bcc28: shr rdi, 0x3f
    rdi = t225;

    // 0x1805bcc2c: lea edx, [rdi + rdx*2]
    rdx = t226;

    // 0x1805bcc2f: shr r12, 0x3f
    r12 = t227;

    // 0x1805bcc33: xor dl, r12b
    rdx = t228;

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
    rdi = t229;

    // 0x1805bcca3: and r8b, sil
    r8 = t230;

    // 0x1805bcca6: or bl, r8b
    rbx = t231;

    // 0x1805bccb0: sete sil
    rsi = t232;

    // 0x1805bccb4: and sil, bl
    rsi = t233;

    // 0x1805bccb7: or sil, dil
    rsi = t234;

    // 0x1805bccba: xor sil, dl
    rsi = t235;

    // 0x1805bccbd: movzx edx, sil
    rdx = t236;

    // 0x1805bccc1: shl rdx, 0x3f
    rdx = t237;

    // 0x1805bccc5: btr rcx, 0x3f
    rcx = t238;

    // 0x1805bccca: or rcx, rdx
    rcx = t239;

    // 0x1805bcccd: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3397;

    // 0x1805bccd4: sub rdx, rcx
    rdx = t240;

    // 0x1805bccd7: imul rdx, qword ptr [rbp - 0x48]
    rdx = v8265;

    // 0x1805bccdc: add rdx, rcx
    rdx = t241;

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
    rdi = t242;

    // 0x1805bcd7a: mov r10, qword ptr [rbp - 0x28]
    r10 = v5817;

    // 0x1805bcd82: sub rdi, rdx
    rdi = v8425;

    // 0x1805bcd85: sub rdi, rcx
    rdi = v8449;

    // 0x1805bcd92: add rdx, rdi
    rdx = t243;

    // 0x1805bcd9c: add rsi, rcx
    rsi = v8475;

    // 0x1805bcdb0: mov r9, r8
    r9 = v8323;

    // 0x1805bcdb3: add rcx, rdx
    rcx = v8493;

    // 0x1805bcdda: add rcx, rdx
    rcx = v8532;

    // 0x1805bcddd: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8534;

    // 0x1805bcdf7: sub rdx, rdi
    rdx = v8546;

    // 0x1805bce0b: sub rdx, r8
    rdx = v8562;

    // 0x1805bce1c: add rcx, rdi
    rcx = v8604;

    // 0x1805bce1f: add rcx, r8
    rcx = v8612;

    // 0x1805bce22: add rcx, rdx
    rcx = v8620;

    // 0x1805bce3c: pop rbp
    rbp = v2057;

    // 0x1803b2e8e: mov rsp, r12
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

    // 0x180198c48: mov r14, rcx
    r14 = v8694;

    // 0x180198c5f: movabs rsi, 0xda8f4fd2bb61da
    rsi = 0xda8f4fd2bb61da;

    // 0x180198c73: mov rdx, rcx
    rdx = v8694;

    // 0x180198c76: imul rdx, rax
    rdx = t244;

    // 0x180198c7a: mov r12, rdx
    r12 = v8885;

    // 0x180198c7d: shr r12, 0x20
    r12 = t245;

    // 0x180198c81: mov rcx, rdx
    rcx = v8885;

    // 0x180198c84: shr rcx, 0x3c
    rcx = t246;

    // 0x180198c88: shr r12, cl
    r12 = t247;

    // 0x180198c8b: xor r12, rdx
    r12 = t248;

    // 0x180198c8e: imul r12, rax
    r12 = t249;

    // 0x180198c92: xor r12, r14
    r12 = t250;

    // 0x180198c9f: imul rax, r12
    rax = t251;

    // 0x180198caa: neg rax
    rax = t252;

    // 0x180198cad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180198cbb: imul rax, r12
    rax = t253;

    // 0x180198cc6: neg rax
    rax = t254;

    // 0x180198cc9: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x180198ccd: imul r13, r12
    r13 = t255;

    // 0x180198cd8: neg r13
    r13 = t256;

    // 0x180198cdb: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180198ce9: imul rax, r12
    rax = t257;

    // 0x180198cf7: xor rdi, r14
    rdi = t258;

    // 0x180198cfa: xor rdi, rax
    rdi = t259;

    // 0x180198cfd: imul r8, r12
    r8 = t260;

    // 0x180198d0d: sub rax, r8
    rax = t261;

    // 0x180198d10: mov r8, rdi
    r8 = v8999;

    // 0x180198d13: call rax
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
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
    *(uint8_t*)0x7fff001fee7f = t269;
    *(uint8_t*)0x7fff001fee7e = t270;
    *(uint8_t*)0x7fff001fee7d = t271;
    *(uint8_t*)0x7fff001fee7c = t272;
    *(uint8_t*)0x7fff001fee7b = t273;
    *(uint8_t*)0x7fff001fee7a = t274;
    *(uint8_t*)0x7fff001fee79 = t275;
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
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001feebf = t283;
    *(uint8_t*)0x7fff001feebe = t284;
    *(uint8_t*)0x7fff001feebd = t285;
    *(uint8_t*)0x7fff001feebc = t286;
    *(uint8_t*)0x7fff001feebb = t287;
    *(uint8_t*)0x7fff001feeba = t288;
    *(uint8_t*)0x7fff001feeb9 = t289;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t290;
    *(uint8_t*)0x7fff001feec6 = t291;
    *(uint8_t*)0x7fff001feec5 = t292;
    *(uint8_t*)0x7fff001feec4 = t293;
    *(uint8_t*)0x7fff001feec3 = t294;
    *(uint8_t*)0x7fff001feec2 = t295;
    *(uint8_t*)0x7fff001feec1 = t296;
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
    *(uint8_t*)0x7fff001feee7 = t297;
    *(uint8_t*)0x7fff001feee6 = t298;
    *(uint8_t*)0x7fff001feee5 = t299;
    *(uint8_t*)0x7fff001feee4 = t300;
    *(uint8_t*)0x7fff001feee3 = t301;
    *(uint8_t*)0x7fff001feee2 = t302;
    *(uint8_t*)0x7fff001feee1 = t303;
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
    *(uint8_t*)0x7fff001feeff = t304;
    *(uint8_t*)0x7fff001feefe = t305;
    *(uint8_t*)0x7fff001feefd = t306;
    *(uint8_t*)0x7fff001feefc = t307;
    *(uint8_t*)0x7fff001feefb = t308;
    *(uint8_t*)0x7fff001feefa = t309;
    *(uint8_t*)0x7fff001feef9 = t310;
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
    *(uint8_t*)0x7fff001fef0f = t311;
    *(uint8_t*)0x7fff001fef0e = t312;
    *(uint8_t*)0x7fff001fef0d = t313;
    *(uint8_t*)0x7fff001fef0c = t314;
    *(uint8_t*)0x7fff001fef0b = t315;
    *(uint8_t*)0x7fff001fef0a = t316;
    *(uint8_t*)0x7fff001fef09 = t317;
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
    *(uint8_t*)0x7fff001fef37 = t318;
    *(uint8_t*)0x7fff001fef36 = t319;
    *(uint8_t*)0x7fff001fef35 = t320;
    *(uint8_t*)0x7fff001fef34 = t321;
    *(uint8_t*)0x7fff001fef33 = t322;
    *(uint8_t*)0x7fff001fef32 = t323;
    *(uint8_t*)0x7fff001fef31 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef7f = t332;
    *(uint8_t*)0x7fff001fef7e = t333;
    *(uint8_t*)0x7fff001fef7d = t334;
    *(uint8_t*)0x7fff001fef7c = t335;
    *(uint8_t*)0x7fff001fef7b = t336;
    *(uint8_t*)0x7fff001fef7a = t337;
    *(uint8_t*)0x7fff001fef79 = t338;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t339;
    *(uint8_t*)0x7fff001fefbe = t340;
    *(uint8_t*)0x7fff001fefbd = t341;
    *(uint8_t*)0x7fff001fefbc = t342;
    *(uint8_t*)0x7fff001fefbb = t343;
    *(uint8_t*)0x7fff001fefba = t344;
    *(uint8_t*)0x7fff001fefb9 = t345;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b2be8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b4c866: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b4c877: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805bbc6d: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805bbca9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x30c4cd70a58e5ce7;

    // 0x1805bbcaf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2824;

    // 0x1805bbcbf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x30c4cd70a58e5ce8;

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
    *(uint8_t*)0x7fff001fed97 = t346;
    *(uint8_t*)0x7fff001fed96 = t347;
    *(uint8_t*)0x7fff001fed95 = t348;
    *(uint8_t*)0x7fff001fed94 = t349;
    *(uint8_t*)0x7fff001fed93 = t350;
    *(uint8_t*)0x7fff001fed92 = t351;
    *(uint8_t*)0x7fff001fed91 = t352;
    *(uint64_t*)0x7fff001fed90 = v3293;

    // 0x1805bbe41: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t353;
    *(uint8_t*)0x7fff001fed7e = t354;
    *(uint8_t*)0x7fff001fed7d = t355;
    *(uint8_t*)0x7fff001fed7c = t356;
    *(uint8_t*)0x7fff001fed7b = t357;
    *(uint8_t*)0x7fff001fed7a = t358;
    *(uint8_t*)0x7fff001fed79 = t359;
    *(uint64_t*)0x7fff001fed78 = v3306;

    // 0x1805bbe4d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t360;
    *(uint8_t*)0x7fff001fed76 = t361;
    *(uint8_t*)0x7fff001fed75 = t362;
    *(uint8_t*)0x7fff001fed74 = t363;
    *(uint8_t*)0x7fff001fed73 = t364;
    *(uint8_t*)0x7fff001fed72 = t365;
    *(uint8_t*)0x7fff001fed71 = t366;
    *(uint64_t*)0x7fff001fed70 = v3319;

    // 0x1805bbe5c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t367;
    *(uint8_t*)0x7fff001fed6e = t368;
    *(uint8_t*)0x7fff001fed6d = t369;
    *(uint8_t*)0x7fff001fed6c = t370;
    *(uint8_t*)0x7fff001fed6b = t371;
    *(uint8_t*)0x7fff001fed6a = t372;
    *(uint8_t*)0x7fff001fed69 = t373;
    *(uint64_t*)0x7fff001fed68 = v3332;

    // 0x1805bbe6b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t374;
    *(uint8_t*)0x7fff001fed56 = t375;
    *(uint8_t*)0x7fff001fed55 = t376;
    *(uint8_t*)0x7fff001fed54 = t377;
    *(uint8_t*)0x7fff001fed53 = t378;
    *(uint8_t*)0x7fff001fed52 = t379;
    *(uint8_t*)0x7fff001fed51 = t380;
    *(uint64_t*)0x7fff001fed50 = v3345;

    // 0x1805bbe7a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t381;
    *(uint8_t*)0x7fff001fede6 = t382;
    *(uint8_t*)0x7fff001fede5 = t383;
    *(uint8_t*)0x7fff001fede4 = t384;
    *(uint8_t*)0x7fff001fede3 = t385;
    *(uint8_t*)0x7fff001fede2 = t386;
    *(uint8_t*)0x7fff001fede1 = t387;
    *(uint64_t*)0x7fff001fede0 = v3358;

    // 0x1805bbe86: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t388;
    *(uint8_t*)0x7fff001fecfe = t389;
    *(uint8_t*)0x7fff001fecfd = t390;
    *(uint8_t*)0x7fff001fecfc = t391;
    *(uint8_t*)0x7fff001fecfb = t392;
    *(uint8_t*)0x7fff001fecfa = t393;
    *(uint8_t*)0x7fff001fecf9 = t394;
    *(uint64_t*)0x7fff001fecf8 = v3371;

    // 0x1805bbe95: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3384;

    // 0x1805bbea1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t395;
    *(uint8_t*)0x7fff001fed66 = t396;
    *(uint8_t*)0x7fff001fed65 = t397;
    *(uint8_t*)0x7fff001fed64 = t398;
    *(uint8_t*)0x7fff001fed63 = t399;
    *(uint8_t*)0x7fff001fed62 = t400;
    *(uint8_t*)0x7fff001fed61 = t401;
    *(uint64_t*)0x7fff001fed60 = v3397;

    // 0x1805bbeb0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t402;
    *(uint8_t*)0x7fff001fed4e = t403;
    *(uint8_t*)0x7fff001fed4d = t404;
    *(uint8_t*)0x7fff001fed4c = t405;
    *(uint8_t*)0x7fff001fed4b = t406;
    *(uint8_t*)0x7fff001fed4a = t407;
    *(uint8_t*)0x7fff001fed49 = t408;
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
    *(uint8_t*)0x7fff001fee17 = t409;
    *(uint8_t*)0x7fff001fee16 = t410;
    *(uint8_t*)0x7fff001fee15 = t411;
    *(uint8_t*)0x7fff001fee14 = t412;
    *(uint8_t*)0x7fff001fee13 = t413;
    *(uint8_t*)0x7fff001fee12 = t414;
    *(uint8_t*)0x7fff001fee11 = t415;
    *(uint64_t*)0x7fff001fee10 = v2870;

    // 0x1805bbf65: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcbc3718faf85ce31;

    // 0x1805bbf68: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1805bbf78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcbc3718faf85ce32;

    // 0x1805bbf84: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3621;

    // 0x1805bbf98: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3638;

    // 0x1805bbfaf: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t416;
    *(uint8_t*)0x7fff001fee06 = t417;
    *(uint8_t*)0x7fff001fee05 = t418;
    *(uint8_t*)0x7fff001fee04 = t419;
    *(uint8_t*)0x7fff001fee03 = t420;
    *(uint8_t*)0x7fff001fee02 = t421;
    *(uint8_t*)0x7fff001fee01 = t422;
    *(uint64_t*)0x7fff001fee00 = v3565;

    // 0x1805bbfde: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t423;
    *(uint8_t*)0x7fff001fed0e = t424;
    *(uint8_t*)0x7fff001fed0d = t425;
    *(uint8_t*)0x7fff001fed0c = t426;
    *(uint8_t*)0x7fff001fed0b = t427;
    *(uint8_t*)0x7fff001fed0a = t428;
    *(uint8_t*)0x7fff001fed09 = t429;
    *(uint64_t*)0x7fff001fed08 = v3724;

    // 0x1805bc0aa: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3964;

    // 0x1805bc0b6: mov qword ptr [rbp - 0x60], rdx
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
    *(uint8_t*)0x7fff001fedef = t430;
    *(uint8_t*)0x7fff001fedee = t431;
    *(uint8_t*)0x7fff001feded = t432;
    *(uint8_t*)0x7fff001fedec = t433;
    *(uint8_t*)0x7fff001fedeb = t434;
    *(uint8_t*)0x7fff001fedea = t435;
    *(uint8_t*)0x7fff001fede9 = t436;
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
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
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
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x6e;
    *(uint32_t*)0x7fff001fed5c = 0x6e;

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
    *(uint8_t*)0x7fff001fee2f = 0x5a;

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
    *(bytes<0>*)<sym> = t437;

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
    *(uint8_t*)0x7fff001feddf = t438;
    *(uint8_t*)0x7fff001fedde = t439;
    *(uint8_t*)0x7fff001feddd = t440;
    *(uint8_t*)0x7fff001feddc = t441;
    *(uint8_t*)0x7fff001feddb = t442;
    *(uint8_t*)0x7fff001fedda = t443;
    *(uint8_t*)0x7fff001fedd9 = t444;
    *(uint64_t*)0x7fff001fedd8 = v6007;

    // 0x1805bc718: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x2c;
    *(uint8_t*)0x7fff001fed2e = 0x7d;
    *(uint8_t*)0x7fff001fed2d = 0x6e;
    *(uint8_t*)0x7fff001fed2c = 0x45;
    *(uint8_t*)0x7fff001fed2b = 0x84;
    *(uint8_t*)0x7fff001fed2a = 0xaa;
    *(uint8_t*)0x7fff001fed29 = 0x5;
    *(uint64_t*)0x7fff001fed28 = v6081;

    // 0x1805bc722: mov ecx, edi
    *(bytes<0>*)<sym> = t445;

    // 0x1805bc72b: and ecx, r13d
    *(bytes<0>*)<sym> = t446;

    // 0x1805bc72e: add ecx, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x1805bc730: lea eax, [r15 + r13]
    *(bytes<0>*)<sym> = t448;

    // 0x1805bc737: sub eax, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x1805bc747: and edx, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x1805bc74e: mov esi, edi
    *(bytes<0>*)<sym> = t445;

    // 0x1805bc750: and esi, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x1805bc752: and r8d, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x1805bc755: and eax, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x1805bc75e: mov r14d, r12d
    *(bytes<0>*)<sym> = t454;

    // 0x1805bc761: and r14d, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x1805bc76b: add r12d, r11d
    *(bytes<0>*)<sym> = t456;

    // 0x1805bc771: cmp esi, r8d
    *(bytes<0>*)<sym> = t457;

    // 0x1805bc77a: cmp eax, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x1805bc781: add r12d, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x1805bc787: and r15d, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x1805bc78a: sub r12d, edx
    *(bytes<0>*)<sym> = t461;

    // 0x1805bc78d: sub r12d, esi
    *(bytes<0>*)<sym> = t462;

    // 0x1805bc790: and ecx, r12d
    *(bytes<0>*)<sym> = t463;

    // 0x1805bc7a8: and edi, r10d
    *(bytes<0>*)<sym> = t464;

    // 0x1805bc7b8: cmp r14d, r15d
    *(bytes<0>*)<sym> = t465;

    // 0x1805bc7be: add r11d, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x1805bc7c4: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t467;

    // 0x1805bc7cf: and r14d, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x1805bc7d2: or r14d, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x1805bc7d7: cmp ecx, r15d
    *(bytes<0>*)<sym> = t470;

    // 0x1805bc7ec: mov qword ptr [r9 + r10], rcx
    *(uint8_t*)0xf7 = 0x0;
    *(uint8_t*)0xf6 = 0x0;
    *(uint8_t*)0xf5 = 0x0;
    *(uint8_t*)0xf4 = 0x0;
    *(uint8_t*)0xf3 = 0x0;
    *(uint8_t*)0xf2 = 0x0;
    *(uint8_t*)0xf1 = 0x0;
    *(uint64_t*)0xf0 = v6441;

    // 0x1805bc805: add edx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x1805bc807: neg edx
    *(bytes<0>*)<sym> = t472;

    // 0x1805bc80c: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t473;

    // 0x1805bc816: and r9d, esi
    *(bytes<0>*)<sym> = t474;

    // 0x1805bc819: or r9d, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1805bc81c: add r9d, edi
    *(bytes<0>*)<sym> = t476;

    // 0x1805bc81f: add r8d, r12d
    *(bytes<0>*)<sym> = t477;

    // 0x1805bc822: add r8d, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x1805bc825: sub r8d, r9d
    *(bytes<0>*)<sym> = t479;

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
    *(uint8_t*)0x7fff001fed7f = t480;
    *(uint8_t*)0x7fff001fed7e = t481;
    *(uint8_t*)0x7fff001fed7d = t482;
    *(uint8_t*)0x7fff001fed7c = t483;
    *(uint8_t*)0x7fff001fed7b = t484;
    *(uint8_t*)0x7fff001fed7a = t485;
    *(uint8_t*)0x7fff001fed79 = t486;
    *(uint64_t*)0x7fff001fed78 = v6680;

    // 0x1805bc8ae: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t487;
    *(uint8_t*)0x7fff001fed96 = t488;
    *(uint8_t*)0x7fff001fed95 = t489;
    *(uint8_t*)0x7fff001fed94 = t490;
    *(uint8_t*)0x7fff001fed93 = t491;
    *(uint8_t*)0x7fff001fed92 = t492;
    *(uint8_t*)0x7fff001fed91 = t493;
    *(uint64_t*)0x7fff001fed90 = v6734;

    // 0x1805bc8dd: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t494;
    *(uint8_t*)0x7fff001fed76 = t495;
    *(uint8_t*)0x7fff001fed75 = t496;
    *(uint8_t*)0x7fff001fed74 = t497;
    *(uint8_t*)0x7fff001fed73 = t498;
    *(uint8_t*)0x7fff001fed72 = t499;
    *(uint8_t*)0x7fff001fed71 = t500;
    *(uint64_t*)0x7fff001fed70 = v6799;

    // 0x1805bc933: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6907;

    // 0x1805bc94f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t501;
    *(uint8_t*)0x7fff001fed86 = t502;
    *(uint8_t*)0x7fff001fed85 = t503;
    *(uint8_t*)0x7fff001fed84 = t504;
    *(uint8_t*)0x7fff001fed83 = t505;
    *(uint8_t*)0x7fff001fed82 = t506;
    *(uint8_t*)0x7fff001fed81 = t507;
    *(uint64_t*)0x7fff001fed80 = v6948;

    // 0x1805bc96b: lea r10d, [rax + r13]
    *(bytes<0>*)<sym> = t508;

    // 0x1805bc995: and ecx, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x1805bc997: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t510;
    *(uint8_t*)0x7fff001fee02 = t511;
    *(uint8_t*)0x7fff001fee01 = t512;
    *(uint32_t*)0x7fff001fee00 = v7032;

    // 0x1805bc9ae: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t513;
    *(uint8_t*)0x7fff001fed9e = t514;
    *(uint8_t*)0x7fff001fed9d = t515;
    *(uint8_t*)0x7fff001fed9c = t516;
    *(uint8_t*)0x7fff001fed9b = t517;
    *(uint8_t*)0x7fff001fed9a = t518;
    *(uint8_t*)0x7fff001fed99 = t519;
    *(uint64_t*)0x7fff001fed98 = v7051;

    // 0x1805bc9b8: mov edi, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1805bc9ba: and edi, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x1805bc9bc: and eax, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x1805bc9be: and r10d, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x1805bc9cf: lea r8d, [rcx + rsi]
    *(bytes<0>*)<sym> = t523;

    // 0x1805bc9d3: and esi, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x1805bc9d8: cmp edi, eax
    *(bytes<0>*)<sym> = t525;

    // 0x1805bc9e0: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bc9e6: add r8d, r12d
    *(bytes<0>*)<sym> = t526;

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
    *(bytes<0>*)<sym> = t527;

    // 0x1805bca13: and r15d, ebx
    *(bytes<0>*)<sym> = t527;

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
    *(bytes<0>*)<sym> = t528;

    // 0x1805bca2e: and r11d, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x1805bca34: cmp esi, edi
    *(bytes<0>*)<sym> = t530;

    // 0x1805bca3a: mov dword ptr [rbp - 0x80], r12d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t531;

    // 0x1805bca3e: add ecx, r12d
    *(bytes<0>*)<sym> = t531;

    // 0x1805bca43: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t532;

    // 0x1805bca4c: mov esi, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x1805bca4e: and esi, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x1805bca51: or esi, r14d
    *(bytes<0>*)<sym> = t535;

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
    *(bytes<0>*)<sym> = t536;

    // 0x1805bcab6: xor eax, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x1805bcaca: and r9d, eax
    *(bytes<0>*)<sym> = t538;

    // 0x1805bcacd: and r15d, eax
    *(bytes<0>*)<sym> = t538;

    // 0x1805bcad6: cmp r11d, r9d
    *(bytes<0>*)<sym> = t539;

    // 0x1805bcae8: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t540;

    // 0x1805bcaf8: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bcb1f: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bcb2f: movzx eax, cl
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x1805bcb7d: adc edx, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x1805bcb7f: and edx, 0x3f
    *(bytes<0>*)<sym> = t544;

    // 0x1805bcb89: lea ecx, [rdi + r12]
    *(bytes<0>*)<sym> = t545;

    // 0x1805bcb8d: and ecx, r13d
    *(bytes<0>*)<sym> = t546;

    // 0x1805bcb97: mov r9d, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x1805bcb9a: and r9d, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x1805bcba6: cmp dword ptr [rbp - 0x30], ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1805bcbb7: mov dword ptr [r11 + r15], ebx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x6e;
    *(uint32_t*)0x7fff001fed30 = 0x6e;

    // 0x1805bcbbb: add eax, esi
    *(bytes<0>*)<sym> = t550;

    // 0x1805bcbbd: add r8d, eax
    *(bytes<0>*)<sym> = t551;

    // 0x1805bcbcc: shl ebx, 0x16
    *(bytes<0>*)<sym> = t552;

    // 0x1805bcbd6: or r15d, ebx
    *(bytes<0>*)<sym> = t553;

    // 0x1805bcbde: and r14d, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x1805bcbe8: mov r10d, r11d
    *(bytes<0>*)<sym> = t555;

    // 0x1805bcbeb: and r10d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x1805bcbf0: cmp r9d, r14d
    *(bytes<0>*)<sym> = t557;

    // 0x1805bcbf9: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t558;

    // 0x1805bcc02: mov r9d, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x1805bcc05: and r9d, esi
    *(bytes<0>*)<sym> = t560;

    // 0x1805bcc08: or r9d, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x1805bcc0b: add r9d, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x1805bcc1b: add r11d, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x1805bcc1e: and r13d, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x1805bcc2c: lea edx, [rdi + rdx*2]
    *(bytes<0>*)<sym> = t565;

    // 0x1805bcc36: cmp r10d, r13d
    *(bytes<0>*)<sym> = t566;

    // 0x1805bcc59: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x7a;
    *(uint8_t*)0x7fff001fee46 = 0xfb;
    *(uint8_t*)0x7fff001fee45 = 0x8;
    *(uint8_t*)0x7fff001fee44 = 0x83;
    *(uint8_t*)0x7fff001fee43 = 0x10;
    *(uint8_t*)0x7fff001fee42 = 0xfd;
    *(uint8_t*)0x7fff001fee41 = 0xe;
    *(uint64_t*)0x7fff001fee40 = v8116;

    // 0x1805bcc64: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t567;
    *(uint8_t*)0x7fff001fee4e = t568;
    *(uint8_t*)0x7fff001fee4d = t569;
    *(uint8_t*)0x7fff001fee4c = t570;
    *(uint8_t*)0x7fff001fee4b = t571;
    *(uint8_t*)0x7fff001fee4a = t572;
    *(uint8_t*)0x7fff001fee49 = t573;
    *(uint64_t*)0x7fff001fee48 = v8131;

    // 0x1805bcc70: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t574;
    *(uint8_t*)0x7fff001fee7e = t575;
    *(uint8_t*)0x7fff001fee7d = t576;
    *(uint8_t*)0x7fff001fee7c = t577;
    *(uint8_t*)0x7fff001fee7b = t578;
    *(uint8_t*)0x7fff001fee7a = t579;
    *(uint8_t*)0x7fff001fee79 = t580;
    *(uint64_t*)0x7fff001fee78 = v8144;

    // 0x1805bcc7c: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t581;
    *(uint8_t*)0x7fff001feebe = t582;
    *(uint8_t*)0x7fff001feebd = t583;
    *(uint8_t*)0x7fff001feebc = t584;
    *(uint8_t*)0x7fff001feebb = t585;
    *(uint8_t*)0x7fff001feeba = t586;
    *(uint8_t*)0x7fff001feeb9 = t587;
    *(uint64_t*)0x7fff001feeb8 = v8157;

    // 0x1805bcc88: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8170;

    // 0x1805bcc97: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t588;
    *(uint8_t*)0x7fff001fef36 = t589;
    *(uint8_t*)0x7fff001fef35 = t590;
    *(uint8_t*)0x7fff001fef34 = t591;
    *(uint8_t*)0x7fff001fef33 = t592;
    *(uint8_t*)0x7fff001fef32 = t593;
    *(uint8_t*)0x7fff001fef31 = t594;
    *(uint64_t*)0x7fff001fef30 = v8183;

    // 0x1805bcca9: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t595;

    // 0x1805bccbd: movzx edx, sil
    *(bytes<0>*)<sym> = t596;
    *(bytes<0>*)<sym> = t597;

    // 0x1805bccdf: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t598;
    *(uint8_t*)0x7fff001fef7e = t599;
    *(uint8_t*)0x7fff001fef7d = t600;
    *(uint8_t*)0x7fff001fef7c = t601;
    *(uint8_t*)0x7fff001fef7b = t602;
    *(uint8_t*)0x7fff001fef7a = t603;
    *(uint8_t*)0x7fff001fef79 = t604;
    *(uint64_t*)0x7fff001fef78 = v8277;

    // 0x1805bcd1e: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8344;

    // 0x1805bcdb6: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8507;

    // 0x1803b2e91: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x1803b2e96;

    // 0x1803b2e9e: call 0x180198c33
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x1803b2ea3;

    // 0x180198c33: push r15
    *(uint8_t*)0x7fff001feff7 = t605;
    *(uint8_t*)0x7fff001feff6 = t606;
    *(uint8_t*)0x7fff001feff5 = t607;
    *(uint8_t*)0x7fff001feff4 = t608;
    *(uint8_t*)0x7fff001feff3 = t609;
    *(uint8_t*)0x7fff001feff2 = t610;
    *(uint8_t*)0x7fff001feff1 = t611;
    *(uint64_t*)0x7fff001feff0 = v8702;

    // 0x180198c35: push r14
    *(uint8_t*)0x7fff001fefef = t612;
    *(uint8_t*)0x7fff001fefee = t613;
    *(uint8_t*)0x7fff001fefed = t614;
    *(uint8_t*)0x7fff001fefec = t615;
    *(uint8_t*)0x7fff001fefeb = t616;
    *(uint8_t*)0x7fff001fefea = t617;
    *(uint8_t*)0x7fff001fefe9 = t618;
    *(uint64_t*)0x7fff001fefe8 = v8706;

    // 0x180198c37: push r13
    *(uint8_t*)0x7fff001fefe7 = t619;
    *(uint8_t*)0x7fff001fefe6 = t620;
    *(uint8_t*)0x7fff001fefe5 = t621;
    *(uint8_t*)0x7fff001fefe4 = t622;
    *(uint8_t*)0x7fff001fefe3 = t623;
    *(uint8_t*)0x7fff001fefe2 = t624;
    *(uint8_t*)0x7fff001fefe1 = t625;
    *(uint64_t*)0x7fff001fefe0 = v8726;

    // 0x180198c39: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8716;

    // 0x180198c3b: push rsi
    *(uint8_t*)0x7fff001fefd7 = t626;
    *(uint8_t*)0x7fff001fefd6 = t627;
    *(uint8_t*)0x7fff001fefd5 = t628;
    *(uint8_t*)0x7fff001fefd4 = t629;
    *(uint8_t*)0x7fff001fefd3 = t630;
    *(uint8_t*)0x7fff001fefd2 = t631;
    *(uint8_t*)0x7fff001fefd1 = t632;
    *(uint64_t*)0x7fff001fefd0 = v8722;

    // 0x180198c3c: push rdi
    *(uint8_t*)0x7fff001fefcf = t633;
    *(uint8_t*)0x7fff001fefce = t634;
    *(uint8_t*)0x7fff001fefcd = t635;
    *(uint8_t*)0x7fff001fefcc = t636;
    *(uint8_t*)0x7fff001fefcb = t637;
    *(uint8_t*)0x7fff001fefca = t638;
    *(uint8_t*)0x7fff001fefc9 = t639;
    *(uint64_t*)0x7fff001fefc8 = v8680;

    // 0x180198c3d: push rbp
    *(uint8_t*)0x7fff001fefc7 = t640;
    *(uint8_t*)0x7fff001fefc6 = t641;
    *(uint8_t*)0x7fff001fefc5 = t642;
    *(uint8_t*)0x7fff001fefc4 = t643;
    *(uint8_t*)0x7fff001fefc3 = t644;
    *(uint8_t*)0x7fff001fefc2 = t645;
    *(uint8_t*)0x7fff001fefc1 = t646;
    *(uint64_t*)0x7fff001fefc0 = v8736;

    // 0x180198c3e: push rbx
    *(uint8_t*)0x7fff001fefbf = t647;
    *(uint8_t*)0x7fff001fefbe = t648;
    *(uint8_t*)0x7fff001fefbd = t649;
    *(uint8_t*)0x7fff001fefbc = t650;
    *(uint8_t*)0x7fff001fefbb = t651;
    *(uint8_t*)0x7fff001fefba = t652;
    *(uint8_t*)0x7fff001fefb9 = t653;
    *(uint64_t*)0x7fff001fefb8 = v8714;

    // 0x180198c43: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8696;

    // 0x180198d08: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefa7 = t654;
    *(uint8_t*)0x7fff001fefa6 = t655;
    *(uint8_t*)0x7fff001fefa5 = t656;
    *(uint8_t*)0x7fff001fefa4 = t657;
    *(uint8_t*)0x7fff001fefa3 = t658;
    *(uint8_t*)0x7fff001fefa2 = t659;
    *(uint8_t*)0x7fff001fefa1 = t660;
    *(uint64_t*)0x7fff001fefa0 = v9006;

    // 0x180198d13: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x19;
    *(uint8_t*)0x7fff001fef79 = 0x8d;
    *(uint64_t*)0x7fff001fef78 = 0x180198d15;

    // 0x2d693c43328710c1: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t661;
    *(uint8_t*)0x2d693c43328710c1 = t661;

    // 0x2d693c43328710c3: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t662;
    *(uint8_t*)0x2d693c43328710c1 = t662;

    // 0x2d693c43328710c5: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t663;
    *(uint8_t*)0x2d693c43328710c1 = t663;

    // 0x2d693c43328710c7: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t664;
    *(uint8_t*)0x2d693c43328710c1 = t664;

    // 0x2d693c43328710c9: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t665;
    *(uint8_t*)0x2d693c43328710c1 = t665;

    // 0x2d693c43328710cb: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t666;
    *(uint8_t*)0x2d693c43328710c1 = t666;

    // 0x2d693c43328710cd: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t667;
    *(uint8_t*)0x2d693c43328710c1 = t667;

    // 0x2d693c43328710cf: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t668;
    *(uint8_t*)0x2d693c43328710c1 = t668;

    // 0x2d693c43328710d1: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t669;
    *(uint8_t*)0x2d693c43328710c1 = t669;

    // 0x2d693c43328710d3: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t670;
    *(uint8_t*)0x2d693c43328710c1 = t670;

    // 0x2d693c43328710d5: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t671;
    *(uint8_t*)0x2d693c43328710c1 = t671;

    // 0x2d693c43328710d7: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t672;
    *(uint8_t*)0x2d693c43328710c1 = t672;

    // 0x2d693c43328710d9: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t673;
    *(uint8_t*)0x2d693c43328710c1 = t673;

    // 0x2d693c43328710db: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t674;
    *(uint8_t*)0x2d693c43328710c1 = t674;

    // 0x2d693c43328710dd: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t675;
    *(uint8_t*)0x2d693c43328710c1 = t675;

    // 0x2d693c43328710df: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t676;
    *(uint8_t*)0x2d693c43328710c1 = t676;

    // 0x2d693c43328710e1: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t677;
    *(uint8_t*)0x2d693c43328710c1 = t677;

    // 0x2d693c43328710e3: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t678;
    *(uint8_t*)0x2d693c43328710c1 = t678;

    // 0x2d693c43328710e5: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t679;
    *(uint8_t*)0x2d693c43328710c1 = t679;

    // 0x2d693c43328710e7: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t680;
    *(uint8_t*)0x2d693c43328710c1 = t680;

    // 0x2d693c43328710e9: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t681;
    *(uint8_t*)0x2d693c43328710c1 = t681;

    // 0x2d693c43328710eb: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t682;
    *(uint8_t*)0x2d693c43328710c1 = t682;

    // 0x2d693c43328710ed: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t683;
    *(uint8_t*)0x2d693c43328710c1 = t683;

    // 0x2d693c43328710ef: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t684;
    *(uint8_t*)0x2d693c43328710c1 = t684;

    // 0x2d693c43328710f1: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t685;
    *(uint8_t*)0x2d693c43328710c1 = t685;

    // 0x2d693c43328710f3: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t686;
    *(uint8_t*)0x2d693c43328710c1 = t686;

    // 0x2d693c43328710f5: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t687;
    *(uint8_t*)0x2d693c43328710c1 = t687;

    // 0x2d693c43328710f7: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t688;
    *(uint8_t*)0x2d693c43328710c1 = t688;

    // 0x2d693c43328710f9: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t689;
    *(uint8_t*)0x2d693c43328710c1 = t689;

    // 0x2d693c43328710fb: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t690;
    *(uint8_t*)0x2d693c43328710c1 = t690;

    // 0x2d693c43328710fd: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t691;
    *(uint8_t*)0x2d693c43328710c1 = t691;

    // 0x2d693c43328710ff: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t692;
    *(uint8_t*)0x2d693c43328710c1 = t692;

    // 0x2d693c4332871101: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t693;
    *(uint8_t*)0x2d693c43328710c1 = t693;

    // 0x2d693c4332871103: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t694;
    *(uint8_t*)0x2d693c43328710c1 = t694;

    // 0x2d693c4332871105: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t695;
    *(uint8_t*)0x2d693c43328710c1 = t695;

    // 0x2d693c4332871107: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t696;
    *(uint8_t*)0x2d693c43328710c1 = t696;

    // 0x2d693c4332871109: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t697;
    *(uint8_t*)0x2d693c43328710c1 = t697;

    // 0x2d693c433287110b: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t698;
    *(uint8_t*)0x2d693c43328710c1 = t698;

    // 0x2d693c433287110d: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t699;
    *(uint8_t*)0x2d693c43328710c1 = t699;

    // 0x2d693c433287110f: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t700;
    *(uint8_t*)0x2d693c43328710c1 = t700;

    // 0x2d693c4332871111: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t701;
    *(uint8_t*)0x2d693c43328710c1 = t701;

    // 0x2d693c4332871113: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t702;
    *(uint8_t*)0x2d693c43328710c1 = t702;

    // 0x2d693c4332871115: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t703;
    *(uint8_t*)0x2d693c43328710c1 = t703;
```

# Devirtualized pseudocode — chain driver_140445f84

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140445f84` |
| seed | `0x3281b595ff18b44f` |
| insns_emulated | `3655` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b7b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 6255 |
| stmts after lifting | 2101 |
| constant-only writes before fold | 1130 |
| constant-only writes after fold  | 1130 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 576 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b7b2
```

## CSE common sub-expressions

```
    t1 = (v2865 + v2857)
    t2 = (v2867 - v2792)
    t3 = (v2931 - v2896)
    t4 = (v2951 + v2896)
    t5 = (v2959 + v2947)
    t6 = (v3817 ^ v3815)
    t7 = (v3821 * v3815)
    t8 = (v3832 >> 0x3c)
    t9 = (v3841 >> 0x20)
   t10 = (v3843 >> (zext<64>(extract<7:0>(v3834)) & 0x3f))
   t11 = (v3859 ^ v3857)
   t12 = (v3861 * v3857)
   t13 = (v3872 >> 0x3c)
   t14 = (v3881 >> 0x20)
   t15 = (v3883 >> (zext<64>(extract<7:0>(v3874)) & 0x3f))
   t16 = (v3850 ^ v3828)
   t17 = (v3897 * v3815)
   t18 = (v3890 ^ v3868)
   t19 = (v3908 * v3857)
   t20 = (v3915 ^ v3904)
   t21 = (v3926 ^ v3919)
   t22 = (v3937 ^ v3935)
   t23 = (v3939 * v3935)
   t24 = (v3950 >> 0x3c)
   t25 = (v3959 >> 0x20)
   t26 = (v3961 >> (zext<64>(extract<7:0>(v3952)) & 0x3f))
   t27 = (v3968 ^ v3946)
   t28 = (v3975 * v3935)
   t29 = (v3982 ^ v3904)
   t30 = (v3993 ^ v3986)
   t31 = (v3995 | v3928)
   t32 = concat(0x0, ((v4045 == 1) ? 0x1 : 0x0))
   t33 = (v4051 ^ v4049)
   t34 = (v4064 * v4049)
   t35 = (v4075 >> 0x3c)
   t36 = (v4084 >> 0x20)
   t37 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
   t38 = (v4093 ^ v4071)
   t39 = (v4100 * v4049)
   t40 = concat(0x0, (((v4045 == 1) ? 0x1 : 0x0) & 0x1))
   t41 = (v4107 ^ v3904)
   t42 = concat(0x0, ((v4133 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4140)
   t44 = zext<?>(v4143)
   t45 = (v4164 ^ v4162)
   t46 = (v4166 * v4162)
   t47 = (v4177 >> 0x3c)
   t48 = (v4186 >> 0x20)
   t49 = (v4188 >> (zext<64>(extract<7:0>(v4179)) & 0x3f))
   t50 = (v4195 ^ v4173)
   t51 = (v4202 * v4162)
   t52 = (v4209 ^ v3904)
   t53 = (v4213 - v3809)
   t54 = (v4220 - v4038)
   t55 = (v4260 + v4239)
   t56 = (v4262 * v4144)
   t57 = (v4247 + v4544)
   t58 = (v4559 + v3809)
   t59 = (v4580 + v4561)
   t60 = (v5693 ^ v5689)
   t61 = (v5695 * v5689)
   t62 = (v5706 >> 0x3c)
   t63 = (v5715 >> 0x20)
   t64 = (v5717 >> (zext<64>(extract<7:0>(v5708)) & 0x3f))
   t65 = (v5731 - v4561)
   t66 = (v5724 ^ v5702)
   t67 = (v5741 * v5689)
   t68 = (v5754 ^ v5752)
   t69 = (v5756 * v5752)
   t70 = (v5767 >> 0x3c)
   t71 = (v5776 >> 0x20)
   t72 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
   t73 = (v5785 ^ v5763)
   t74 = (v5792 * v5752)
   t75 = (v5748 ^ v5799)
   t76 = (v5812 ^ v5810)
   t77 = (v5814 * v5810)
   t78 = (v5825 >> 0x3c)
   t79 = (v5834 >> 0x20)
   t80 = (v5836 >> (zext<64>(extract<7:0>(v5827)) & 0x3f))
   t81 = (v5850 ^ v5803)
   t82 = (v5843 ^ v5821)
   t83 = (v5859 * v5810)
   t84 = (v5866 ^ v5799)
   t85 = (v5877 ^ v5870)
   t86 = (v5879 | v5852)
   t87 = concat(0x0, ((v5923 == 1) ? 0x1 : 0x0))
   t88 = (v5929 ^ v5927)
   t89 = (v5931 * v5927)
   t90 = (v5942 >> 0x3c)
   t91 = (v5951 >> 0x20)
   t92 = (v5953 >> (zext<64>(extract<7:0>(v5944)) & 0x3f))
   t93 = (v5960 ^ v5938)
   t94 = (v5974 * v5927)
   t95 = (v5981 ^ v5799)
   t96 = concat(0x0, ((v6007 == 1) ? 0x1 : 0x0))
   t97 = (v6015 ^ v6013)
   t98 = (v6017 * v6013)
   t99 = (v6028 >> 0x3c)
  t100 = (v6037 >> 0x20)
  t101 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
  t102 = (v6046 ^ v6024)
  t103 = (v6062 * v6013)
  t104 = (v6069 ^ v5799)
  t105 = (v6073 - v3809)
  t106 = (v6080 - v4038)
  t107 = (v6088 - v4544)
  t108 = (v6112 + v6104)
  t109 = (v6130 + v6122)
  t110 = (v6270 - v6253)
  t111 = (v6191 - v6294)
  t112 = (v6310 | v4021)
  t113 = (v6286 * v6330)
  t114 = (v6278 + v6337)
  t115 = (v6302 - v6337)
  t116 = (v6402 - v6404)
  t117 = (v6406 + v6395)
  t118 = (v6422 - v6404)
  t119 = (v6446 + v6438)
  t120 = (v6456 + v6466)
  t121 = (v6458 - v6466)
  t122 = (v6478 * v6486)
  t123 = (v6504 + v6470)
  t124 = zext<?>(v6529)
  t125 = zext<?>(v6537)
  t126 = zext<?>(v6561)
  t127 = (v6576 >> 0x15)
  t128 = zext<?>(v6603)
  t129 = zext<?>(v6606)
  t130 = concat(0x0, (((~(v6623) & ~(v6627)) == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((~(v6640) & ~(v6644)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v6655)
  t133 = zext<?>(v6664)
  t134 = zext<?>(v6669)
  t135 = zext<?>(v6678)
  t136 = (v6679 << 0x15)
  t137 = zext<?>(v6703)
  t138 = zext<?>(v6711)
  t139 = (v6757 >> 0x2a)
  t140 = zext<?>(v6777)
  t141 = zext<?>(v6780)
  t142 = concat(0x0, (((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v6814)
  t144 = concat(0x0, ((v6835 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6839)
  t146 = zext<?>(v6842)
  t147 = zext<?>(v6850)
  t148 = concat(0x0, (((~(v6867) & ~(v6871)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v6875)
  t150 = zext<?>(v6878)
  t151 = zext<?>(v6887)
  t152 = concat(0x0, ((v6908 == 1) ? 0x1 : 0x0))
  t153 = (v6912 & v6696)
  t154 = zext<?>(v6921)
  t155 = zext<?>(v6924)
  t156 = zext<?>(v6932)
  t157 = zext<?>(v6940)
  t158 = zext<?>(v6951)
  t159 = zext<?>(v6959)
  t160 = zext<?>(v6968)
  t161 = zext<?>(v6977)
  t162 = (v6969 << 0x2a)
  t163 = (v6914 | v6985)
  t164 = (v5691 >> 0x3f)
  t165 = zext<?>(v7015)
  t166 = concat(extract<63:8>(v7016), extract<7:0>(v7008))
  t167 = concat(extract<63:8>(v7025), (extract<7:0>(v7025) ^ extract<7:0>(v7008)))
  t168 = concat(0x0, (((v6835 == 1) ? 0x1 : 0x0) & v6811))
  t169 = concat(0x0, ((((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0) | (((v6835 == 1) ? 0x1 : 0x0) & v6811)))
  t170 = zext<?>(v7082)
  t171 = concat(0xc422496beb1111, ((v7096 == 1) ? 0x1 : 0x0))
  t172 = concat(0xc422496beb1111, (((v7096 == 1) ? 0x1 : 0x0) & ((((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0) | (((v6835 == 1) ? 0x1 : 0x0) & v6811))))
  t173 = concat(0xc422496beb1111, ((((v7096 == 1) ? 0x1 : 0x0) & ((((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0) | (((v6835 == 1) ? 0x1 : 0x0) & v6811))) | (((~(v7041) & ~(v7045)) == 1) ? 0x1 : 0x0)))
  t174 = concat(0xc422496beb1111, (((((v7096 == 1) ? 0x1 : 0x0) & ((((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0) | (((v6835 == 1) ? 0x1 : 0x0) & v6811))) | (((~(v7041) & ~(v7045)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7025) ^ extract<7:0>(v7008))))
  t175 = concat(extract<63:8>(v7157), (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v6908 == 1) ? 0x1 : 0x0) & v6652))
  t177 = concat(0x0, ((((~(v6867) & ~(v6871)) == 1) ? 0x1 : 0x0) | (((v6908 == 1) ? 0x1 : 0x0) & v6652)))
  t178 = zext<?>(v7186)
  t179 = zext<?>(v7195)
  t180 = concat(0x0, ((v7209 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v7209 == 1) ? 0x1 : 0x0) & ((((~(v6867) & ~(v6871)) == 1) ? 0x1 : 0x0) | (((v6908 == 1) ? 0x1 : 0x0) & v6652))))
  t182 = concat(0x0, ((((v7209 == 1) ? 0x1 : 0x0) & ((((~(v6867) & ~(v6871)) == 1) ? 0x1 : 0x0) | (((v6908 == 1) ? 0x1 : 0x0) & v6652))) | (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, (((((v7209 == 1) ? 0x1 : 0x0) & ((((~(v6867) & ~(v6871)) == 1) ? 0x1 : 0x0) | (((v6908 == 1) ? 0x1 : 0x0) & v6652))) | (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0)) ^ (((((v7096 == 1) ? 0x1 : 0x0) & ((((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0) | (((v6835 == 1) ? 0x1 : 0x0) & v6811))) | (((~(v7041) & ~(v7045)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7025) ^ extract<7:0>(v7008)))))
  t184 = zext<?>(v7235)
  t185 = (v7236 << 0x3f)
  t186 = ((extract<0:0>((v6992 >> 0x3f)) == 0) ? v6992 : (v6992 & (v6992 - 0x8000000000000000)))
  t187 = (v7246 | v7238)
  t188 = (v7255 - v7248)
  t189 = -(v7248)
  t190 = (v7285 + v7311)
  t191 = (v7301 - v7311)
  t192 = (v7323 * v6486)
  t193 = (v7331 + v7315)
  t194 = (v7382 * v7390)
  t195 = (v7398 - v7392)
  t196 = -(v7444)
  t197 = (v7487 - v7556)
  t198 = (v7609 * v7564)
  t199 = (v7601 - v7611)
  t200 = (v7625 + v7623)
  t201 = (v7599 + v7611)
  t202 = (v7564 - v7611)
  t203 = (v7756 * v4144)
  t204 = (v7748 - v7758)
  t205 = (v7770 + v7762)
  t206 = (v7784 + v7718)
  t207 = (v7828 + v7758)
  t208 = (v7860 + v7852)
  t209 = (v7862 + v7131)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2054)
  t225 = extract<55:48>(v2054)
  t226 = extract<47:40>(v2054)
  t227 = extract<39:32>(v2054)
  t228 = extract<31:24>(v2054)
  t229 = extract<23:16>(v2054)
  t230 = extract<15:8>(v2054)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2051)
  t246 = extract<55:48>(v2051)
  t247 = extract<47:40>(v2051)
  t248 = extract<39:32>(v2051)
  t249 = extract<31:24>(v2051)
  t250 = extract<23:16>(v2051)
  t251 = extract<15:8>(v2051)
  t252 = extract<63:56>(v2053)
  t253 = extract<55:48>(v2053)
  t254 = extract<47:40>(v2053)
  t255 = extract<39:32>(v2053)
  t256 = extract<31:24>(v2053)
  t257 = extract<23:16>(v2053)
  t258 = extract<15:8>(v2053)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2057)
  t267 = extract<55:48>(v2057)
  t268 = extract<47:40>(v2057)
  t269 = extract<39:32>(v2057)
  t270 = extract<31:24>(v2057)
  t271 = extract<23:16>(v2057)
  t272 = extract<15:8>(v2057)
  t273 = extract<63:56>(v2403)
  t274 = extract<55:48>(v2403)
  t275 = extract<47:40>(v2403)
  t276 = extract<39:32>(v2403)
  t277 = extract<31:24>(v2403)
  t278 = extract<23:16>(v2403)
  t279 = extract<15:8>(v2403)
  t280 = extract<63:56>(v2059)
  t281 = extract<55:48>(v2059)
  t282 = extract<47:40>(v2059)
  t283 = extract<39:32>(v2059)
  t284 = extract<31:24>(v2059)
  t285 = extract<23:16>(v2059)
  t286 = extract<15:8>(v2059)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = extract<63:56>(v2967)
  t295 = extract<55:48>(v2967)
  t296 = extract<47:40>(v2967)
  t297 = extract<39:32>(v2967)
  t298 = extract<31:24>(v2967)
  t299 = extract<23:16>(v2967)
  t300 = extract<15:8>(v2967)
  t301 = extract<63:56>(v3819)
  t302 = extract<55:48>(v3819)
  t303 = extract<47:40>(v3819)
  t304 = extract<39:32>(v3819)
  t305 = extract<31:24>(v3819)
  t306 = extract<23:16>(v3819)
  t307 = extract<15:8>(v3819)
  t308 = (v4118 - v4125)
  t309 = (((v4045 == 1) ? 0x1 : 0x0) & 0x1)
  t310 = zext<?>(v4139)
  t311 = (extract<31:0>(v4137) & v4140)
  t312 = extract<63:56>(v4144)
  t313 = extract<55:48>(v4144)
  t314 = extract<47:40>(v4144)
  t315 = extract<39:32>(v4144)
  t316 = extract<31:24>(v4143)
  t317 = extract<23:16>(v4143)
  t318 = extract<15:8>(v4143)
  t319 = extract<63:56>(v4544)
  t320 = extract<55:48>(v4544)
  t321 = extract<47:40>(v4544)
  t322 = extract<39:32>(v4544)
  t323 = extract<31:24>(v4544)
  t324 = extract<23:16>(v4544)
  t325 = extract<15:8>(v4544)
  t326 = extract<63:56>(v4561)
  t327 = extract<55:48>(v4561)
  t328 = extract<47:40>(v4561)
  t329 = extract<39:32>(v4561)
  t330 = extract<31:24>(v4561)
  t331 = extract<23:16>(v4561)
  t332 = extract<15:8>(v4561)
  t333 = extract<63:56>(v4582)
  t334 = extract<55:48>(v4582)
  t335 = extract<47:40>(v4582)
  t336 = extract<39:32>(v4582)
  t337 = extract<31:24>(v4582)
  t338 = extract<23:16>(v4582)
  t339 = extract<15:8>(v4582)
  t340 = extract<63:56>(v5491)
  t341 = extract<55:48>(v5491)
  t342 = extract<47:40>(v5491)
  t343 = extract<39:32>(v5491)
  t344 = extract<31:24>(v5491)
  t345 = extract<23:16>(v5491)
  t346 = extract<15:8>(v5491)
  t347 = extract<63:56>(v5504)
  t348 = extract<55:48>(v5504)
  t349 = extract<47:40>(v5504)
  t350 = extract<39:32>(v5504)
  t351 = extract<31:24>(v5504)
  t352 = extract<23:16>(v5504)
  t353 = extract<15:8>(v5504)
  t354 = extract<63:56>(v5517)
  t355 = extract<55:48>(v5517)
  t356 = extract<47:40>(v5517)
  t357 = extract<39:32>(v5517)
  t358 = extract<31:24>(v5517)
  t359 = extract<23:16>(v5517)
  t360 = extract<15:8>(v5517)
  t361 = extract<63:56>(v5532)
  t362 = extract<55:48>(v5532)
  t363 = extract<47:40>(v5532)
  t364 = extract<39:32>(v5532)
  t365 = extract<31:24>(v5532)
  t366 = extract<23:16>(v5532)
  t367 = extract<15:8>(v5532)
  t368 = (v5985 - v5992)
  t369 = extract<63:56>(v6144)
  t370 = extract<55:48>(v6144)
  t371 = extract<47:40>(v6144)
  t372 = extract<39:32>(v6144)
  t373 = extract<31:24>(v6144)
  t374 = extract<23:16>(v6144)
  t375 = extract<15:8>(v6144)
  t376 = extract<63:56>(v6312)
  t377 = extract<55:48>(v6312)
  t378 = extract<47:40>(v6312)
  t379 = extract<39:32>(v6312)
  t380 = extract<31:24>(v6312)
  t381 = extract<23:16>(v6312)
  t382 = extract<15:8>(v6312)
  t383 = extract<63:56>(v6374)
  t384 = extract<55:48>(v6374)
  t385 = extract<47:40>(v6374)
  t386 = extract<39:32>(v6374)
  t387 = extract<31:24>(v6374)
  t388 = extract<23:16>(v6374)
  t389 = extract<15:8>(v6374)
  t390 = extract<63:56>(v6486)
  t391 = extract<55:48>(v6486)
  t392 = extract<47:40>(v6486)
  t393 = extract<39:32>(v6486)
  t394 = extract<31:24>(v6486)
  t395 = extract<23:16>(v6486)
  t396 = extract<15:8>(v6486)
  t397 = extract<63:56>(v6508)
  t398 = extract<55:48>(v6508)
  t399 = extract<47:40>(v6508)
  t400 = extract<39:32>(v6508)
  t401 = extract<31:24>(v6508)
  t402 = extract<23:16>(v6508)
  t403 = extract<15:8>(v6508)
  t404 = extract<31:0>(v5691)
  t405 = (v6537 & 0x1fffff)
  t406 = extract<31:0>(v6578)
  t407 = -(v6561)
  t408 = extract<31:0>(v6646)
  t409 = (v6603 + extract<31:0>(v6629))
  t410 = extract<31:0>(v6629)
  t411 = (v6655 - v6606)
  t412 = (v6669 - extract<31:0>(v6646))
  t413 = (v6655 & 0x1fffff)
  t414 = (v6678 & 0x1fffff)
  t415 = extract<63:56>(v6759)
  t416 = extract<55:48>(v6759)
  t417 = extract<47:40>(v6759)
  t418 = extract<39:32>(v6759)
  t419 = extract<31:24>(v6759)
  t420 = extract<23:16>(v6759)
  t421 = extract<15:8>(v6759)
  t422 = extract<31:0>(v6759)
  t423 = -(v6703)
  t424 = (((~(v6623) & ~(v6627)) == 1) ? 0x1 : 0x0)
  t425 = (extract<31:0>(v6578) + v6664)
  t426 = (v6814 & 0x1fffff)
  t427 = extract<31:0>(v6837)
  t428 = (v6839 & v6664)
  t429 = (v6842 | extract<31:0>(v6803))
  t430 = (v6711 - v6703)
  t431 = (v6606 + v6875)
  t432 = -(v6878)
  t433 = (v6887 & 0x1fffff)
  t434 = extract<31:0>(v6910)
  t435 = (v6921 & v6875)
  t436 = (v6924 | extract<31:0>(v6873))
  t437 = (v6777 + v6850)
  t438 = (v6940 & 0x1fffff)
  t439 = (v6940 - v6780)
  t440 = (v6959 - v6932)
  t441 = (0x1fffff & v6968)
  t442 = extract<31:0>(v7008)
  t443 = -(v6951)
  t444 = (v6850 + extract<31:0>(v6759))
  t445 = (v7082 & 0x1fffff)
  t446 = (v6977 - v6951)
  t447 = extract<63:56>(v7131)
  t448 = extract<55:48>(v7131)
  t449 = extract<47:40>(v7131)
  t450 = extract<39:32>(v7131)
  t451 = extract<31:24>(v7131)
  t452 = extract<23:16>(v7131)
  t453 = extract<15:8>(v7131)
  t454 = extract<63:56>(v7144)
  t455 = extract<55:48>(v7144)
  t456 = extract<47:40>(v7144)
  t457 = extract<39:32>(v7144)
  t458 = extract<31:24>(v7144)
  t459 = extract<23:16>(v7144)
  t460 = extract<15:8>(v7144)
  t461 = extract<63:56>(v7157)
  t462 = extract<55:48>(v7157)
  t463 = extract<47:40>(v7157)
  t464 = extract<39:32>(v7157)
  t465 = extract<31:24>(v7157)
  t466 = extract<23:16>(v7157)
  t467 = extract<15:8>(v7157)
  t468 = (v6932 + v6780)
  t469 = -(v7186)
  t470 = (v7195 & 0x1fffff)
  t471 = (((((v7209 == 1) ? 0x1 : 0x0) & ((((~(v6867) & ~(v6871)) == 1) ? 0x1 : 0x0) | (((v6908 == 1) ? 0x1 : 0x0) & v6652))) | (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0)) ^ (((((v7096 == 1) ? 0x1 : 0x0) & ((((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0) | (((v6835 == 1) ? 0x1 : 0x0) & v6811))) | (((~(v7041) & ~(v7045)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7025) ^ extract<7:0>(v7008))))
  t472 = zext<?>(v7234)
  t473 = extract<63:56>(v7335)
  t474 = extract<55:48>(v7335)
  t475 = extract<47:40>(v7335)
  t476 = extract<39:32>(v7335)
  t477 = extract<31:24>(v7335)
  t478 = extract<23:16>(v7335)
  t479 = extract<15:8>(v7335)
  t480 = extract<63:56>(v7466)
  t481 = extract<55:48>(v7466)
  t482 = extract<47:40>(v7466)
  t483 = extract<39:32>(v7466)
  t484 = extract<31:24>(v7466)
  t485 = extract<23:16>(v7466)
  t486 = extract<15:8>(v7466)
  t487 = extract<63:56>(v7677)
  t488 = extract<55:48>(v7677)
  t489 = extract<47:40>(v7677)
  t490 = extract<39:32>(v7677)
  t491 = extract<31:24>(v7677)
  t492 = extract<23:16>(v7677)
  t493 = extract<15:8>(v7677)
  t494 = extract<7:0>(v7936)
  t495 = (0x2 * extract<7:0>(v7936))
  t496 = (0x3 * extract<7:0>(v7936))
  t497 = (0x4 * extract<7:0>(v7936))
  t498 = (0x5 * extract<7:0>(v7936))
  t499 = (0x6 * extract<7:0>(v7936))
  t500 = (0x7 * extract<7:0>(v7936))
  t501 = (0x8 * extract<7:0>(v7936))
  t502 = (0x9 * extract<7:0>(v7936))
  t503 = (0xa * extract<7:0>(v7936))
  t504 = (0xb * extract<7:0>(v7936))
  t505 = (0xc * extract<7:0>(v7936))
  t506 = (0xd * extract<7:0>(v7936))
  t507 = (0xe * extract<7:0>(v7936))
  t508 = (0xf * extract<7:0>(v7936))
  t509 = (0x10 * extract<7:0>(v7936))
  t510 = (0x11 * extract<7:0>(v7936))
  t511 = (0x12 * extract<7:0>(v7936))
  t512 = (0x13 * extract<7:0>(v7936))
  t513 = (0x14 * extract<7:0>(v7936))
  t514 = (0x15 * extract<7:0>(v7936))
  t515 = (0x16 * extract<7:0>(v7936))
  t516 = (0x17 * extract<7:0>(v7936))
  t517 = (0x18 * extract<7:0>(v7936))
  t518 = (0x19 * extract<7:0>(v7936))
  t519 = (0x1a * extract<7:0>(v7936))
  t520 = (0x1b * extract<7:0>(v7936))
  t521 = (0x1c * extract<7:0>(v7936))
  t522 = (0x1d * extract<7:0>(v7936))
  t523 = (0x1e * extract<7:0>(v7936))
  t524 = (0x1f * extract<7:0>(v7936))
  t525 = (0x20 * extract<7:0>(v7936))
  t526 = (0x21 * extract<7:0>(v7936))
  t527 = (0x22 * extract<7:0>(v7936))
  t528 = (0x23 * extract<7:0>(v7936))
  t529 = (0x24 * extract<7:0>(v7936))
  t530 = (0x25 * extract<7:0>(v7936))
  t531 = (0x26 * extract<7:0>(v7936))
  t532 = (0x27 * extract<7:0>(v7936))
  t533 = (0x28 * extract<7:0>(v7936))
  t534 = (0x29 * extract<7:0>(v7936))
  t535 = (0x2a * extract<7:0>(v7936))
  t536 = (0x2b * extract<7:0>(v7936))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f406c7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410f7fa8: mov rbp, rsp
    rbp = v2770;

    // 0x1410f7fb2: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1410f7fba: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1410f7fc2: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1410f7fdb: mov r8, rax
    r8 = v2811;

    // 0x1410f800b: mov r10, r8
    r10 = v2818;

    // 0x1410f8011: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1410f8016: add r8, rcx
    r8 = t1;

    // 0x1410f8019: mov r9, rsi
    r9 = v2792;

    // 0x1410f8020: sub r8, rsi
    r8 = t2;

    // 0x1410f8023: imul r8, rax
    r8 = v2888;

    // 0x1410f803a: mov rsi, rdi
    rsi = v2917;

    // 0x1410f804a: sub rcx, r8
    rcx = t3;

    // 0x1410f804d: imul rcx, rsi
    rcx = v2939;

    // 0x1410f8054: add r10, r8
    r10 = t4;

    // 0x1410f8057: add r10, rcx
    r10 = t5;

    // 0x1410f8068: mov r9, r14
    r9 = v2794;

    // 0x1410f806b: xor r9, r8
    r9 = v2986;

    // 0x1410f8072: mov rcx, r9
    rcx = v2997;

    // 0x1410f8079: mov r10, r9
    r10 = v2997;

    // 0x1410f8090: mov rbx, r14
    rbx = v2794;

    // 0x1410f8093: xor rbx, r11
    rbx = v3033;

    // 0x1410f809a: mov rcx, rbx
    rcx = v3044;

    // 0x1410f80a1: mov r9, rbx
    r9 = v3044;

    // 0x1410f80c3: mov rbx, r14
    rbx = v2794;

    // 0x1410f80c6: mov r15, r14
    r15 = v2794;

    // 0x1410f80c9: xor rbx, r11
    rbx = v3095;

    // 0x1410f80d0: mov rcx, rbx
    rcx = v3108;

    // 0x1410f80d7: mov r14, rbx
    r14 = v3108;

    // 0x1410f810f: mov rbx, r15
    rbx = v3099;

    // 0x1410f8112: xor rbx, r11
    rbx = v3174;

    // 0x1410f8119: mov rcx, rbx
    rcx = v3185;

    // 0x1410f8120: mov r14, rbx
    r14 = v3185;

    // 0x1410f8153: mov r11, r15
    r11 = v3099;

    // 0x1410f8156: mov r12, r15
    r12 = v3099;

    // 0x1410f8159: xor r11, r10
    r11 = v3257;

    // 0x1410f8160: mov rcx, r11
    rcx = v3270;

    // 0x1410f8167: mov r14, r11
    r14 = v3270;

    // 0x1410f8192: mov r15, rcx
    r15 = v3331;

    // 0x1410f81a6: mov r9, r12
    r9 = v3261;

    // 0x1410f81a9: xor r9, r11
    r9 = v3351;

    // 0x1410f81b0: mov rcx, r9
    rcx = v3362;

    // 0x1410f81b7: mov r10, r9
    r10 = v3362;

    // 0x1410f81ce: mov r14, r12
    r14 = v3261;

    // 0x1410f81d1: xor r14, rbx
    r14 = v3398;

    // 0x1410f81d8: mov rcx, r14
    rcx = v3409;

    // 0x1410f81df: mov r9, r14
    r9 = v3409;

    // 0x1410f8201: mov rbx, r12
    rbx = v3261;

    // 0x1410f8204: xor rbx, r11
    rbx = v3460;

    // 0x1410f820b: mov rcx, rbx
    rcx = v3471;

    // 0x1410f8212: mov r14, rbx
    r14 = v3471;

    // 0x1410f8256: sub r10, r8
    r10 = v3560;

    // 0x1410f8263: imul r10, rbx
    r10 = v3562;

    // 0x1410f8278: mov r14, r12
    r14 = v3261;

    // 0x1410f827f: xor r14, rbx
    r14 = v3596;

    // 0x1410f8286: mov rcx, r14
    rcx = v3618;

    // 0x1410f828d: mov r15, r14
    r15 = v3618;

    // 0x1410f82b6: mov r13, rbx
    r13 = v3689;

    // 0x1410f82c3: mov r14, r12
    r14 = v3261;

    // 0x1410f82c6: xor r14, rbx
    r14 = v3693;

    // 0x1410f82cd: mov rcx, r14
    rcx = v3704;

    // 0x1410f82d4: mov r15, r14
    r15 = v3704;

    // 0x1410f82f6: add r10, r8
    r10 = v3583;

    // 0x1410f830d: add rcx, r10
    rcx = v3771;

    // 0x1410f8310: mov r15, rcx
    r15 = v3801;

    // 0x1410f8313: mov rax, qword ptr [rbp - 0x18]
    rax = v2673;

    // 0x1410f8317: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x1410f8328: mov r10, rcx
    r10 = v3813;

    // 0x1410f832b: mov rax, rcx
    rax = v3813;

    // 0x1410f832e: xor r10, r9
    r10 = t6;

    // 0x1410f8331: imul r10, r9
    r10 = t7;

    // 0x1410f8335: mov rcx, r10
    rcx = v3828;

    // 0x1410f8338: shr rcx, 0x3c
    rcx = t8;

    // 0x1410f833c: mov r8, r10
    r8 = v3828;

    // 0x1410f833f: shr r8, 0x20
    r8 = t9;

    // 0x1410f8343: shr r8, cl
    r8 = t10;

    // 0x1410f8350: mov rbx, rax
    rbx = v3819;

    // 0x1410f8353: xor rbx, r11
    rbx = t11;

    // 0x1410f8356: imul rbx, r11
    rbx = t12;

    // 0x1410f835a: mov rcx, rbx
    rcx = v3868;

    // 0x1410f835d: shr rcx, 0x3c
    rcx = t13;

    // 0x1410f8361: mov r14, rbx
    r14 = v3868;

    // 0x1410f8364: shr r14, 0x20
    r14 = t14;

    // 0x1410f8368: shr r14, cl
    r14 = t15;

    // 0x1410f836b: xor r8, r10
    r8 = t16;

    // 0x1410f836e: imul r8, r9
    r8 = t17;

    // 0x1410f8372: xor r14, rbx
    r14 = t18;

    // 0x1410f8375: imul r14, r11
    r14 = t19;

    // 0x1410f8379: xor r14, r8
    r14 = t20;

    // 0x1410f8386: xor r9, r14
    r9 = t21;

    // 0x1410f8393: mov r11, rax
    r11 = v3819;

    // 0x1410f8396: xor r11, r10
    r11 = t22;

    // 0x1410f8399: imul r11, r10
    r11 = t23;

    // 0x1410f839d: mov rcx, r11
    rcx = v3946;

    // 0x1410f83a0: shr rcx, 0x3c
    rcx = t24;

    // 0x1410f83a4: mov rbx, r11
    rbx = v3946;

    // 0x1410f83a7: shr rbx, 0x20
    rbx = t25;

    // 0x1410f83ab: shr rbx, cl
    rbx = t26;

    // 0x1410f83ae: xor rbx, r11
    rbx = t27;

    // 0x1410f83b1: imul rbx, r10
    rbx = t28;

    // 0x1410f83b5: xor rbx, r8
    rbx = t29;

    // 0x1410f83c2: xor rcx, rbx
    rcx = t30;

    // 0x1410f83e1: imul r11, r10
    r11 = v4013;

    // 0x1410f83e5: mov r14, r11
    r14 = v4034;

    // 0x1410f83e8: or rcx, r9
    rcx = t31;

    // 0x1410f83eb: sete bl
    rbx = t32;

    // 0x1410f83f8: mov r10, rax
    r10 = v3819;

    // 0x1410f83ff: xor r10, r9
    r10 = t33;

    // 0x1410f8402: imul r10, r9
    r10 = t34;

    // 0x1410f8406: mov rcx, r10
    rcx = v4071;

    // 0x1410f8409: shr rcx, 0x3c
    rcx = t35;

    // 0x1410f840d: mov r11, r10
    r11 = v4071;

    // 0x1410f8410: shr r11, 0x20
    r11 = t36;

    // 0x1410f8414: shr r11, cl
    r11 = t37;

    // 0x1410f8417: xor r11, r10
    r11 = t38;

    // 0x1410f841a: imul r11, r9
    r11 = t39;

    // 0x1410f841e: and bl, sil
    rbx = t40;

    // 0x1410f8421: xor r11, r8
    r11 = t41;

    // 0x1410f8437: sete r12b
    r12 = t42;

    // 0x1410f843b: movzx ecx, bl
    rcx = t43;

    // 0x1410f843e: and r12d, ecx
    r12 = t44;

    // 0x1410f8452: mov r10, rax
    r10 = v3819;

    // 0x1410f8455: xor r10, r9
    r10 = t45;

    // 0x1410f8458: imul r10, r9
    r10 = t46;

    // 0x1410f845c: mov rcx, r10
    rcx = v4173;

    // 0x1410f845f: shr rcx, 0x3c
    rcx = t47;

    // 0x1410f8463: mov r11, r10
    r11 = v4173;

    // 0x1410f8466: shr r11, 0x20
    r11 = t48;

    // 0x1410f846a: shr r11, cl
    r11 = t49;

    // 0x1410f846d: xor r11, r10
    r11 = t50;

    // 0x1410f8470: imul r11, r9
    r11 = t51;

    // 0x1410f8474: xor r11, r8
    r11 = t52;

    // 0x1410f8477: sub r11, r15
    r11 = t53;

    // 0x1410f847e: sub r11, r14
    r11 = t54;

    // 0x1410f8481: mov rax, r14
    rax = v4038;

    // 0x1410f8492: add r14, r11
    r14 = t55;

    // 0x1410f84af: mov r9, rdx
    r9 = v2796;

    // 0x1410f84c2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2851;

    // 0x1410f84c6: imul r8, rbx
    r8 = v4300;

    // 0x1410f84e4: imul rcx, rsi
    rcx = v4332;

    // 0x1410f84f8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2673;

    // 0x1410f84fc: mov rdi, qword ptr [r10 + 0xa8]
    rdi = v2315;

    // 0x1410f852a: mov r11, rsi
    r11 = v2919;

    // 0x1410f8534: imul r8, rdx
    r8 = v4412;

    // 0x1410f8569: imul rsi, rbx
    rsi = v4495;

    // 0x1410f8580: mov r8, rsi
    r8 = v4507;

    // 0x1410f8590: imul r14, r12
    r14 = t56;

    // 0x1410f8598: lea rdx, [rax + r14]
    rdx = t57;

    // 0x1410f859c: add rdx, r15
    rdx = t58;

    // 0x1410f85a3: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x1410f85a6: add rax, rdx
    rax = t59;

    // 0x1410f85ad: imul rcx, r11
    rcx = v4536;

    // 0x1410f85f1: add r8, rsi
    r8 = v4678;

    // 0x1410f862c: imul r10, rbx
    r10 = v4748;

    // 0x1410f863a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3261;

    // 0x1410f864f: mov rax, rdi
    rax = v4771;

    // 0x1410f8655: mov r14, rax
    r14 = v4782;

    // 0x1410f8658: mov rcx, rdx
    rcx = v4783;

    // 0x1410f866c: mov rax, rsi
    rax = v4764;

    // 0x1410f8672: mov r8, rax
    r8 = v4804;

    // 0x1410f8675: mov r9, rdx
    r9 = v4805;

    // 0x1410f867a: add r8, r14
    r8 = v4787;

    // 0x1410f86a7: mov rdx, r8
    rdx = v4821;

    // 0x1410f86ae: mov rsi, r8
    rsi = v4821;

    // 0x1410f86ef: mov rax, r8
    rax = v4821;

    // 0x1410f8762: mov rdi, rdx
    rdi = v5220;

    // 0x1410f877d: mov r9, qword ptr [rbp - 0x78]
    r9 = v3261;

    // 0x1410f8781: mov rsi, r9
    rsi = v5266;

    // 0x1410f8792: mov rax, rsi
    rax = v5270;

    // 0x1410f8798: mov r8, rax
    r8 = v5281;

    // 0x1410f879e: imul rdi, qword ptr [rbp - 0x68]
    rdi = v5288;

    // 0x1410f87b5: mov rdx, r9
    rdx = v5266;

    // 0x1410f87d1: add rax, r8
    rax = v5286;

    // 0x1410f87e9: lea rsi, [rax + r8]
    rsi = v5388;

    // 0x1410f87ed: mov r9, rsi
    r9 = v5390;

    // 0x1410f87f0: sub rsi, r10
    rsi = v5390;

    // 0x1410f87f6: mov r10, rax
    r10 = v5355;

    // 0x1410f8826: mov r8, qword ptr [rbp - 0x18]
    r8 = v2673;

    // 0x1410f882a: mov r12, qword ptr [r8 + 8]
    r12 = v2048;

    // 0x1410f882e: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x1410f8836: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x1410f8841: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x1410f884f: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x1410f8856: mov r9, qword ptr [r8 + 0x170]
    r9 = v2049;

    // 0x1410f886b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2967;

    // 0x1410f8896: mov r9, qword ptr [rbp - 0x60]
    r9 = v4448;

    // 0x1410f88c9: mov r11, qword ptr [rbp - 0x28]
    r11 = v4622;

    // 0x1410f88d1: add rdx, rcx
    rdx = v5656;

    // 0x1410f88e5: mov r15, qword ptr [rbp - 0x38]
    r15 = v3819;

    // 0x1410f88e9: mov rdi, r15
    rdi = v5691;

    // 0x1410f88ec: xor rdi, rdx
    rdi = t60;

    // 0x1410f88ef: imul rdi, rdx
    rdi = t61;

    // 0x1410f88f3: mov rcx, rdi
    rcx = v5702;

    // 0x1410f88f6: shr rcx, 0x3c
    rcx = t62;

    // 0x1410f88fa: mov rsi, rdi
    rsi = v5702;

    // 0x1410f88fd: shr rsi, 0x20
    rsi = t63;

    // 0x1410f8901: shr rsi, cl
    rsi = t64;

    // 0x1410f890e: sub r9, qword ptr [rbp - 0x30]
    r9 = t65;

    // 0x1410f8912: xor rsi, rdi
    rsi = t66;

    // 0x1410f8915: imul rsi, rdx
    rsi = t67;

    // 0x1410f8923: mov r8, r15
    r8 = v5691;

    // 0x1410f8926: xor r8, rdi
    r8 = t68;

    // 0x1410f8929: imul r8, rdi
    r8 = t69;

    // 0x1410f892d: mov rcx, r8
    rcx = v5763;

    // 0x1410f8930: shr rcx, 0x3c
    rcx = t70;

    // 0x1410f8934: mov rdx, r8
    rdx = v5763;

    // 0x1410f8937: shr rdx, 0x20
    rdx = t71;

    // 0x1410f893b: shr rdx, cl
    rdx = t72;

    // 0x1410f893e: xor rdx, r8
    rdx = t73;

    // 0x1410f8941: imul rdx, rdi
    rdx = t74;

    // 0x1410f8945: xor rsi, rdx
    rsi = t75;

    // 0x1410f8952: mov r8, r15
    r8 = v5691;

    // 0x1410f8955: xor r8, rdi
    r8 = t76;

    // 0x1410f8958: imul r8, rdi
    r8 = t77;

    // 0x1410f895c: mov rcx, r8
    rcx = v5821;

    // 0x1410f895f: shr rcx, 0x3c
    rcx = t78;

    // 0x1410f8963: mov r10, r8
    r10 = v5821;

    // 0x1410f8966: shr r10, 0x20
    r10 = t79;

    // 0x1410f896a: shr r10, cl
    r10 = t80;

    // 0x1410f8977: xor rcx, rsi
    rcx = t81;

    // 0x1410f897a: xor r10, r8
    r10 = t82;

    // 0x1410f897d: imul r10, rdi
    r10 = t83;

    // 0x1410f8981: xor r10, rdx
    r10 = t84;

    // 0x1410f898e: xor rsi, r10
    rsi = t85;

    // 0x1410f8991: mov r10, r11
    r10 = v5664;

    // 0x1410f8997: mov r11, qword ptr [rbp - 0x90]
    r11 = v4288;

    // 0x1410f89a8: mov r13, rdi
    r13 = v5899;

    // 0x1410f89af: or rsi, rcx
    rsi = t86;

    // 0x1410f89b2: sete bl
    rbx = t87;

    // 0x1410f89bf: mov rdi, r15
    rdi = v5691;

    // 0x1410f89c2: xor rdi, rsi
    rdi = t88;

    // 0x1410f89c5: imul rdi, rsi
    rdi = t89;

    // 0x1410f89c9: mov rcx, rdi
    rcx = v5938;

    // 0x1410f89cc: shr rcx, 0x3c
    rcx = t90;

    // 0x1410f89d0: mov r8, rdi
    r8 = v5938;

    // 0x1410f89d3: shr r8, 0x20
    r8 = t91;

    // 0x1410f89d7: shr r8, cl
    r8 = t92;

    // 0x1410f89dd: xor r8, rdi
    r8 = t93;

    // 0x1410f89e0: imul r8, rsi
    r8 = t94;

    // 0x1410f89e4: xor r8, rdx
    r8 = t95;

    // 0x1410f89f6: sete sil
    rsi = t96;

    // 0x1410f89fa: mov r10, rsi
    r10 = v6009;

    // 0x1410f8a07: mov rdi, r15
    rdi = v5691;

    // 0x1410f8a0a: xor rdi, rsi
    rdi = t97;

    // 0x1410f8a0d: imul rdi, rsi
    rdi = t98;

    // 0x1410f8a11: mov rcx, rdi
    rcx = v6024;

    // 0x1410f8a14: shr rcx, 0x3c
    rcx = t99;

    // 0x1410f8a18: mov r8, rdi
    r8 = v6024;

    // 0x1410f8a1b: shr r8, 0x20
    r8 = t100;

    // 0x1410f8a1f: shr r8, cl
    r8 = t101;

    // 0x1410f8a28: xor r8, rdi
    r8 = t102;

    // 0x1410f8a2b: imul r8, rsi
    r8 = t103;

    // 0x1410f8a2f: xor r8, rdx
    r8 = t104;

    // 0x1410f8a32: sub r8, qword ptr [rbp - 0x40]
    r8 = t105;

    // 0x1410f8a36: sub r8, qword ptr [rbp - 0x48]
    r8 = t106;

    // 0x1410f8a3a: sub r8, qword ptr [rbp - 0x50]
    r8 = t107;

    // 0x1410f8a3e: sub r8, r9
    r8 = v6096;

    // 0x1410f8a4b: add rcx, r8
    rcx = t108;

    // 0x1410f8a4e: add r9, qword ptr [rbp - 0x58]
    r9 = v4582;

    // 0x1410f8a5c: add rdx, r9
    rdx = t109;

    // 0x1410f8a63: add rdx, rcx
    rdx = v6132;

    // 0x1410f8a6a: mov rdi, r11
    rdi = v5890;

    // 0x1410f8a75: mov rdx, r14
    rdx = v5549;

    // 0x1410f8a7b: sub r12, rdx
    r12 = v5489;

    // 0x1410f8a7e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3331;

    // 0x1410f8a85: mov rcx, r8
    rcx = v6199;

    // 0x1410f8a8c: add rdx, rcx
    rdx = v6203;

    // 0x1410f8a9c: mov r9, r11
    r9 = v5890;

    // 0x1410f8a9f: sub rsi, rdx
    rsi = v6217;

    // 0x1410f8aaf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3735;

    // 0x1410f8ab6: or rsi, qword ptr [rbp - 0xc0]
    rsi = v3570;

    // 0x1410f8abd: imul rdi, rsi
    rdi = v6236;

    // 0x1410f8ac1: mov r11, rsi
    r11 = v6246;

    // 0x1410f8ac8: sub rax, rdx
    rax = v5530;

    // 0x1410f8acb: add rdx, rdi
    rdx = v6253;

    // 0x1410f8ace: sub rax, rdi
    rax = t110;

    // 0x1410f8ad1: add rdi, rcx
    rdi = v6253;

    // 0x1410f8ad4: sub r12, rdi
    r12 = t111;

    // 0x1410f8ad7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4144;

    // 0x1410f8ade: or rcx, qword ptr [rbp - 0xb0]
    rcx = t112;

    // 0x1410f8ae9: or rcx, r13
    rcx = v6312;

    // 0x1410f8aec: imul rax, rcx
    rax = t113;

    // 0x1410f8af0: mov rbx, rcx
    rbx = v6330;

    // 0x1410f8af3: add rdx, rax
    rdx = t114;

    // 0x1410f8af6: sub r12, rax
    r12 = t115;

    // 0x1410f8b01: add r12, rdx
    r12 = v6343;

    // 0x1410f8b18: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4379;

    // 0x1410f8b1f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5504;

    // 0x1410f8b23: sub rcx, rdi
    rcx = t116;

    // 0x1410f8b26: add rcx, rax
    rcx = t117;

    // 0x1410f8b29: mov rsi, qword ptr [rbp - 8]
    rsi = v5491;

    // 0x1410f8b2d: sub rsi, rdi
    rsi = t118;

    // 0x1410f8b30: mov rax, r8
    rax = v6199;

    // 0x1410f8b37: sub rcx, rax
    rcx = v6414;

    // 0x1410f8b44: add rdx, rcx
    rdx = t119;

    // 0x1410f8b47: lea rcx, [rax + rdi]
    rcx = v6404;

    // 0x1410f8b4b: sub rsi, rax
    rsi = v6424;

    // 0x1410f8b4e: imul rdx, r11
    rdx = v6448;

    // 0x1410f8b52: add rcx, rdx
    rcx = t120;

    // 0x1410f8b55: sub rsi, rdx
    rsi = t121;

    // 0x1410f8b58: or rbx, r10
    rbx = v6341;

    // 0x1410f8b5f: imul rsi, rbx
    rsi = t122;

    // 0x1410f8b63: add rsi, rcx
    rsi = t123;

    // 0x1410f8b6d: or eax, r15d
    rax = t124;

    // 0x1410f8b70: lea esi, [r14 + r15]
    rsi = t125;

    // 0x1410f8b74: mov edi, esi
    rdi = t125;

    // 0x1410f8b84: and edi, r11d
    rdi = t126;

    // 0x1410f8b8a: mov rdx, r15
    rdx = v5691;

    // 0x1410f8b8d: shr rdx, 0x15
    rdx = t127;

    // 0x1410f8b91: mov rcx, r14
    rcx = v5549;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    r10 = t128;

    // 0x1410f8ba2: or ecx, edx
    rcx = t129;

    // 0x1410f8ba8: seta bl
    rbx = t130;

    // 0x1410f8baf: seta al
    rax = t131;

    // 0x1410f8bb5: add r10d, ebx
    r10 = t132;

    // 0x1410f8bb8: mov r9d, ebx
    r9 = t133;

    // 0x1410f8bbb: mov ebx, r10d
    rbx = t132;

    // 0x1410f8bbe: sub r10d, ecx
    r10 = t134;

    // 0x1410f8bc1: sub r10d, eax
    r10 = t135;

    // 0x1410f8bc4: mov edi, r10d
    rdi = t135;

    // 0x1410f8bc7: shl r10, 0x15
    r10 = t136;

    // 0x1410f8bcb: or rsi, r10
    rsi = v6689;

    // 0x1410f8bce: and ebx, r11d
    rbx = t137;

    // 0x1410f8bd1: and edi, r11d
    rdi = t138;

    // 0x1410f8bd4: mov r13, r14
    r13 = v5549;

    // 0x1410f8bd7: mov r12, r14
    r12 = v5549;

    // 0x1410f8bf1: mov r10, r15
    r10 = v5691;

    // 0x1410f8bf4: shr r10, 0x2a
    r10 = t139;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    rax = t140;

    // 0x1410f8c00: or r13d, r10d
    r13 = t141;

    // 0x1410f8c09: seta r10b
    r10 = t142;

    // 0x1410f8c0d: mov r14d, r9d
    r14 = t133;

    // 0x1410f8c17: add edx, r9d
    rdx = t143;

    // 0x1410f8c23: sete r9b
    r9 = t144;

    // 0x1410f8c27: mov r8d, r9d
    r8 = t145;

    // 0x1410f8c2a: and r8d, r14d
    r8 = t146;

    // 0x1410f8c2d: or r8d, r10d
    r8 = t147;

    // 0x1410f8c35: seta r14b
    r14 = t148;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    rdi = t149;

    // 0x1410f8c3c: add ecx, edi
    rcx = t150;

    // 0x1410f8c3e: neg ecx
    rcx = t151;

    // 0x1410f8c48: sete bl
    rbx = t152;

    // 0x1410f8c55: and rdx, rsi
    rdx = t153;

    // 0x1410f8c58: mov esi, ebx
    rsi = t154;

    // 0x1410f8c5a: and esi, edi
    rsi = t155;

    // 0x1410f8c5c: or esi, r14d
    rsi = t156;

    // 0x1410f8c5f: add eax, r8d
    rax = t157;

    // 0x1410f8c62: mov edi, eax
    rdi = t157;

    // 0x1410f8c64: and edi, r11d
    rdi = t158;

    // 0x1410f8c67: sub eax, r13d
    rax = t159;

    // 0x1410f8c6a: sub eax, esi
    rax = t160;

    // 0x1410f8c6c: and r11d, eax
    r11 = t161;

    // 0x1410f8c6f: shl rax, 0x2a
    rax = t162;

    // 0x1410f8c73: or rdx, rax
    rdx = t163;

    // 0x1410f8c76: mov rax, r12
    rax = v6721;

    // 0x1410f8c7d: shr r15, 0x3f
    r15 = t164;

    // 0x1410f8c81: mov ecx, r15d
    rcx = t165;

    // 0x1410f8c84: xor cl, al
    rcx = t166;

    // 0x1410f8c86: or r15b, al
    r15 = v7008;

    // 0x1410f8c89: xor r15b, cl
    r15 = t167;

    // 0x1410f8ca0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4690;

    // 0x1410f8ca7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5670;

    // 0x1410f8cb2: and r9b, byte ptr [rbp - 0x84]
    r9 = t168;

    // 0x1410f8cb9: or r10b, r9b
    r10 = t169;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    r8 = t170;

    // 0x1410f8cc7: sete al
    rax = t171;

    // 0x1410f8cca: and al, r10b
    rax = t172;

    // 0x1410f8ccd: or al, byte ptr [rbp - 0x38]
    rax = t173;

    // 0x1410f8cd0: xor al, r15b
    rax = t174;

    // 0x1410f8cd6: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x1410f8cda: mov r15, qword ptr [rbp - 0x50]
    r15 = v6144;

    // 0x1410f8ce2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6374;

    // 0x1410f8cee: mov rcx, qword ptr [rbp - 8]
    rcx = v6508;

    // 0x1410f8cf7: seta cl
    rcx = t175;

    // 0x1410f8cfa: and bl, byte ptr [rbp - 0x10]
    rbx = t176;

    // 0x1410f8cfd: or r14b, bl
    r14 = t177;

    // 0x1410f8d00: add esi, r13d
    rsi = t178;

    // 0x1410f8d03: neg esi
    rsi = t179;

    // 0x1410f8d0b: sete bl
    rbx = t180;

    // 0x1410f8d0e: and bl, r14b
    rbx = t181;

    // 0x1410f8d11: or bl, cl
    rbx = t182;

    // 0x1410f8d13: xor bl, al
    rbx = t183;

    // 0x1410f8d15: movzx eax, bl
    rax = t184;

    // 0x1410f8d18: shl rax, 0x3f
    rax = t185;

    // 0x1410f8d1c: btr rdx, 0x3f
    rdx = t186;

    // 0x1410f8d21: or rdx, rax
    rdx = t187;

    // 0x1410f8d24: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5517;

    // 0x1410f8d2b: sub rdi, rdx
    rdi = t188;

    // 0x1410f8d2e: mov rax, rdi
    rax = v7257;

    // 0x1410f8d31: mov r8, qword ptr [rbp - 0x98]
    r8 = v3331;

    // 0x1410f8d3c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5553;

    // 0x1410f8d43: mov rcx, rsi
    rcx = v7273;

    // 0x1410f8d46: sub rcx, rdx
    rcx = t189;

    // 0x1410f8d49: add rdx, rax
    rdx = v7248;

    // 0x1410f8d4c: sub rcx, rax
    rcx = v7277;

    // 0x1410f8d4f: sub rdi, rax
    rdi = v7257;

    // 0x1410f8d52: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6246;

    // 0x1410f8d56: imul rcx, rbx
    rcx = v7293;

    // 0x1410f8d5a: add rdx, rcx
    rdx = t190;

    // 0x1410f8d5d: sub rdi, rcx
    rdi = t191;

    // 0x1410f8d60: imul rdi, qword ptr [rbp - 0x40]
    rdi = t192;

    // 0x1410f8d65: add rdi, rdx
    rdi = t193;

    // 0x1410f8d70: mov rax, qword ptr [rbp - 0x78]
    rax = v3261;

    // 0x1410f8d74: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5549;

    // 0x1410f8d7b: sub rcx, rax
    rcx = v7356;

    // 0x1410f8d82: add rax, rcx
    rax = v7366;

    // 0x1410f8d85: mov rdx, rcx
    rdx = v7366;

    // 0x1410f8d88: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5220;

    // 0x1410f8d8c: sub rcx, rax
    rcx = v7380;

    // 0x1410f8d8f: mov r13, qword ptr [rbp - 0x58]
    r13 = v6312;

    // 0x1410f8d93: imul rcx, r13
    rcx = t194;

    // 0x1410f8d97: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5612;

    // 0x1410f8d9b: sub rdi, rax
    rdi = v7396;

    // 0x1410f8d9e: add rax, rcx
    rax = v7392;

    // 0x1410f8da1: sub rdi, rcx
    rdi = t195;

    // 0x1410f8da4: add rcx, rdx
    rcx = v7392;

    // 0x1410f8da7: mov r11, qword ptr [rbp - 0x30]
    r11 = v5899;

    // 0x1410f8daf: add rax, rdi
    rax = v7406;

    // 0x1410f8db2: add rcx, rdi
    rcx = v7422;

    // 0x1410f8db5: neg rcx
    rcx = t196;

    // 0x1410f8db8: mov r14, qword ptr [rbp - 0x28]
    r14 = v6055;

    // 0x1410f8dc0: add rcx, rax
    rcx = v7436;

    // 0x1410f8dcb: mov r9, qword ptr [rbp - 0x68]
    r9 = v5532;

    // 0x1410f8dcf: sub r9, rsi
    r9 = v7485;

    // 0x1410f8dd2: mov r10, rsi
    r10 = v7273;

    // 0x1410f8ddf: mov rdx, r8
    rdx = v7267;

    // 0x1410f8df8: add r10, rdx
    r10 = v7511;

    // 0x1410f8e05: mov r8, qword ptr [rbp - 0x90]
    r8 = v4288;

    // 0x1410f8e0f: sub rsi, r10
    rsi = v7527;

    // 0x1410f8e1f: imul rdi, rbx
    rdi = v7544;

    // 0x1410f8e23: add rdx, rdi
    rdx = v7552;

    // 0x1410f8e26: sub r9, rdx
    r9 = t197;

    // 0x1410f8e36: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4379;

    // 0x1410f8e3d: sub rsi, r10
    rsi = v7581;

    // 0x1410f8e43: lea rdx, [r10 + rdi]
    rdx = v7552;

    // 0x1410f8e4a: mov r8, r13
    r8 = v7390;

    // 0x1410f8e4d: imul r8, r9
    r8 = t198;

    // 0x1410f8e51: sub rsi, r8
    rsi = t199;

    // 0x1410f8e54: mov rdi, rsi
    rdi = v7615;

    // 0x1410f8e61: add rsi, rdi
    rsi = t200;

    // 0x1410f8e64: add rdx, r8
    rdx = t201;

    // 0x1410f8e67: sub r9, r8
    r9 = t202;

    // 0x1410f8e6e: add rdx, rsi
    rdx = v7635;

    // 0x1410f8e71: sub r9, rsi
    r9 = v7643;

    // 0x1410f8e74: mov rsi, r9
    rsi = v7663;

    // 0x1410f8e7b: add rsi, rdx
    rsi = v7655;

    // 0x1410f8e90: add rdx, rcx
    rdx = v7696;

    // 0x1410f8e93: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v7698;

    // 0x1410f8eb4: sub rcx, rsi
    rcx = v7710;

    // 0x1410f8ec4: imul rdi, qword ptr [rbp - 0xb0]
    rdi = v7736;

    // 0x1410f8ed3: imul r9, qword ptr [rbp - 0xa8]
    r9 = t203;

    // 0x1410f8edb: sub rcx, r9
    rcx = t204;

    // 0x1410f8ee8: add r10, rcx
    r10 = t205;

    // 0x1410f8eef: sub rcx, r10
    rcx = v7762;

    // 0x1410f8ef2: add rcx, r8
    rcx = t206;

    // 0x1410f8ef9: add rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1410f8f00: add rax, rsi
    rax = v7812;

    // 0x1410f8f06: add rax, r9
    rax = t207;

    // 0x1410f8f09: add rax, r10
    rax = v7836;

    // 0x1410f8f0c: add rax, rcx
    rax = v7844;

    // 0x1410f8f19: add rcx, rax
    rcx = t208;

    // 0x1410f8f1c: add rcx, r15
    rcx = t209;

    // 0x1410f8f26: pop rbp
    rbp = v2057;

    // 0x140455ff6: mov rsp, r12
    rsp = v7129;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7144;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7157;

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
    r9 = v7335;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7466;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7677;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140456006: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee77 = t217;
    *(uint8_t*)0x7fff001fee76 = t218;
    *(uint8_t*)0x7fff001fee75 = t219;
    *(uint8_t*)0x7fff001fee74 = t220;
    *(uint8_t*)0x7fff001fee73 = t221;
    *(uint8_t*)0x7fff001fee72 = t222;
    *(uint8_t*)0x7fff001fee71 = t223;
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
    *(uint8_t*)0x7fff001fee97 = t224;
    *(uint8_t*)0x7fff001fee96 = t225;
    *(uint8_t*)0x7fff001fee95 = t226;
    *(uint8_t*)0x7fff001fee94 = t227;
    *(uint8_t*)0x7fff001fee93 = t228;
    *(uint8_t*)0x7fff001fee92 = t229;
    *(uint8_t*)0x7fff001fee91 = t230;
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
    *(uint8_t*)0x7fff001feecf = t231;
    *(uint8_t*)0x7fff001feece = t232;
    *(uint8_t*)0x7fff001feecd = t233;
    *(uint8_t*)0x7fff001feecc = t234;
    *(uint8_t*)0x7fff001feecb = t235;
    *(uint8_t*)0x7fff001feeca = t236;
    *(uint8_t*)0x7fff001feec9 = t237;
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
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001fef2f = t245;
    *(uint8_t*)0x7fff001fef2e = t246;
    *(uint8_t*)0x7fff001fef2d = t247;
    *(uint8_t*)0x7fff001fef2c = t248;
    *(uint8_t*)0x7fff001fef2b = t249;
    *(uint8_t*)0x7fff001fef2a = t250;
    *(uint8_t*)0x7fff001fef29 = t251;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t252;
    *(uint8_t*)0x7fff001fef3e = t253;
    *(uint8_t*)0x7fff001fef3d = t254;
    *(uint8_t*)0x7fff001fef3c = t255;
    *(uint8_t*)0x7fff001fef3b = t256;
    *(uint8_t*)0x7fff001fef3a = t257;
    *(uint8_t*)0x7fff001fef39 = t258;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t259;
    *(uint8_t*)0x7fff001fef46 = t260;
    *(uint8_t*)0x7fff001fef45 = t261;
    *(uint8_t*)0x7fff001fef44 = t262;
    *(uint8_t*)0x7fff001fef43 = t263;
    *(uint8_t*)0x7fff001fef42 = t264;
    *(uint8_t*)0x7fff001fef41 = t265;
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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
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
    *(uint8_t*)0x7fff001fef97 = t273;
    *(uint8_t*)0x7fff001fef96 = t274;
    *(uint8_t*)0x7fff001fef95 = t275;
    *(uint8_t*)0x7fff001fef94 = t276;
    *(uint8_t*)0x7fff001fef93 = t277;
    *(uint8_t*)0x7fff001fef92 = t278;
    *(uint8_t*)0x7fff001fef91 = t279;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t280;
    *(uint8_t*)0x7fff001fef9e = t281;
    *(uint8_t*)0x7fff001fef9d = t282;
    *(uint8_t*)0x7fff001fef9c = t283;
    *(uint8_t*)0x7fff001fef9b = t284;
    *(uint8_t*)0x7fff001fef9a = t285;
    *(uint8_t*)0x7fff001fef99 = t286;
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
    *(uint8_t*)0x7fff001fefb7 = t287;
    *(uint8_t*)0x7fff001fefb6 = t288;
    *(uint8_t*)0x7fff001fefb5 = t289;
    *(uint8_t*)0x7fff001fefb4 = t290;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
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

    // 0x140445f9b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f406d8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f406e9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xbe;
    *(uint8_t*)0x7fff001fefde = 0xca;
    *(uint8_t*)0x7fff001fefdd = 0x28;
    *(uint8_t*)0x7fff001fefdc = 0x6d;
    *(uint8_t*)0x7fff001fefdb = 0xdd;
    *(uint8_t*)0x7fff001fefda = 0x47;
    *(uint8_t*)0x7fff001fefd9 = 0x95;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410f7fa7: push rbp
    *(uint8_t*)0x7fff001fee37 = t266;
    *(uint8_t*)0x7fff001fee36 = t267;
    *(uint8_t*)0x7fff001fee35 = t268;
    *(uint8_t*)0x7fff001fee34 = t269;
    *(uint8_t*)0x7fff001fee33 = t270;
    *(uint8_t*)0x7fff001fee32 = t271;
    *(uint8_t*)0x7fff001fee31 = t272;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410f7fca: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x1410f7fe8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x24f45a1cd584364b;

    // 0x1410f7ffb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x24f45a1cd584364c;

    // 0x1410f801c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1410f8033: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x9c8a40dca22603a;

    // 0x1410f805a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x1410f8185: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x45a03dffded69163;

    // 0x1410f8195: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3331;

    // 0x1410f8244: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2851;

    // 0x1410f825c: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3570;

    // 0x1410f827b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3261;

    // 0x1410f82b0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeccda3b432c1cc81;

    // 0x1410f82e5: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3735;

    // 0x1410f83da: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4021;

    // 0x1410f83fb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t301;
    *(uint8_t*)0x7fff001fedfe = t302;
    *(uint8_t*)0x7fff001fedfd = t303;
    *(uint8_t*)0x7fff001fedfc = t304;
    *(uint8_t*)0x7fff001fedfb = t305;
    *(uint8_t*)0x7fff001fedfa = t306;
    *(uint8_t*)0x7fff001fedf9 = t307;
    *(uint64_t*)0x7fff001fedf8 = v3819;

    // 0x1410f842e: cmp r11, rcx
    *(bytes<0>*)<sym> = t308;

    // 0x1410f843b: movzx ecx, bl
    *(bytes<0>*)<sym> = t309;
    *(bytes<0>*)<sym> = t310;

    // 0x1410f843e: and r12d, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x1410f8441: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t312;
    *(uint8_t*)0x7fff001fed8e = t313;
    *(uint8_t*)0x7fff001fed8d = t314;
    *(uint8_t*)0x7fff001fed8c = t315;
    *(uint8_t*)0x7fff001fed8b = t316;
    *(uint8_t*)0x7fff001fed8a = t317;
    *(uint8_t*)0x7fff001fed89 = t318;
    *(uint64_t*)0x7fff001fed88 = v4144;

    // 0x1410f847a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3809;

    // 0x1410f8484: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v4038;

    // 0x1410f8506: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v4379;

    // 0x1410f852d: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2919;

    // 0x1410f853b: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4448;

    // 0x1410f8594: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t319;
    *(uint8_t*)0x7fff001fede6 = t320;
    *(uint8_t*)0x7fff001fede5 = t321;
    *(uint8_t*)0x7fff001fede4 = t322;
    *(uint8_t*)0x7fff001fede3 = t323;
    *(uint8_t*)0x7fff001fede2 = t324;
    *(uint8_t*)0x7fff001fede1 = t325;
    *(uint64_t*)0x7fff001fede0 = v4544;

    // 0x1410f859f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t326;
    *(uint8_t*)0x7fff001fee06 = t327;
    *(uint8_t*)0x7fff001fee05 = t328;
    *(uint8_t*)0x7fff001fee04 = t329;
    *(uint8_t*)0x7fff001fee03 = t330;
    *(uint8_t*)0x7fff001fee02 = t331;
    *(uint8_t*)0x7fff001fee01 = t332;
    *(uint64_t*)0x7fff001fee00 = v4561;

    // 0x1410f85a9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t333;
    *(uint8_t*)0x7fff001fedde = t334;
    *(uint8_t*)0x7fff001feddd = t335;
    *(uint8_t*)0x7fff001feddc = t336;
    *(uint8_t*)0x7fff001feddb = t337;
    *(uint8_t*)0x7fff001fedda = t338;
    *(uint8_t*)0x7fff001fedd9 = t339;
    *(uint64_t*)0x7fff001fedd8 = v4582;

    // 0x1410f85bd: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xfe724c108888c200;

    // 0x1410f85c3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4622;

    // 0x1410f85f4: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x3b;
    *(uint8_t*)0x7fff001fed46 = 0xde;
    *(uint8_t*)0x7fff001fed45 = 0x36;
    *(uint8_t*)0x7fff001fed44 = 0x93;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0xe;
    *(uint8_t*)0x7fff001fed41 = 0xde;
    *(uint64_t*)0x7fff001fed40 = v4690;

    // 0x1410f8605: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xbe;
    *(uint8_t*)0x7fff001feda6 = 0xca;
    *(uint8_t*)0x7fff001feda5 = 0x28;
    *(uint8_t*)0x7fff001feda4 = 0x6d;
    *(uint8_t*)0x7fff001feda3 = 0xdd;
    *(uint8_t*)0x7fff001feda2 = 0x47;
    *(uint8_t*)0x7fff001feda1 = 0x95;
    *(uint64_t*)0x7fff001feda0 = v4288;

    // 0x1410f86be: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f86c7: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f870f: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8717: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f872b: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8738: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8765: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x51;
    *(uint8_t*)0x7fff001fedc6 = 0x5a;
    *(uint8_t*)0x7fff001fedc5 = 0x8;
    *(uint8_t*)0x7fff001fedc4 = 0xd0;
    *(uint8_t*)0x7fff001fedc3 = 0x96;
    *(uint8_t*)0x7fff001fedc2 = 0x27;
    *(uint8_t*)0x7fff001fedc1 = 0xa3;
    *(uint64_t*)0x7fff001fedc0 = v5220;

    // 0x1410f881b: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8823: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8832: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t340;
    *(uint8_t*)0x7fff001fee2e = t341;
    *(uint8_t*)0x7fff001fee2d = t342;
    *(uint8_t*)0x7fff001fee2c = t343;
    *(uint8_t*)0x7fff001fee2b = t344;
    *(uint8_t*)0x7fff001fee2a = t345;
    *(uint8_t*)0x7fff001fee29 = t346;
    *(uint64_t*)0x7fff001fee28 = v5491;

    // 0x1410f883d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t347;
    *(uint8_t*)0x7fff001fee16 = t348;
    *(uint8_t*)0x7fff001fee15 = t349;
    *(uint8_t*)0x7fff001fee14 = t350;
    *(uint8_t*)0x7fff001fee13 = t351;
    *(uint8_t*)0x7fff001fee12 = t352;
    *(uint8_t*)0x7fff001fee11 = t353;
    *(uint64_t*)0x7fff001fee10 = v5504;

    // 0x1410f8848: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t354;
    *(uint8_t*)0x7fff001fed4e = t355;
    *(uint8_t*)0x7fff001fed4d = t356;
    *(uint8_t*)0x7fff001fed4c = t357;
    *(uint8_t*)0x7fff001fed4b = t358;
    *(uint8_t*)0x7fff001fed4a = t359;
    *(uint8_t*)0x7fff001fed49 = t360;
    *(uint64_t*)0x7fff001fed48 = v5517;

    // 0x1410f885d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t361;
    *(uint8_t*)0x7fff001fedce = t362;
    *(uint8_t*)0x7fff001fedcd = t363;
    *(uint8_t*)0x7fff001fedcc = t364;
    *(uint8_t*)0x7fff001fedcb = t365;
    *(uint8_t*)0x7fff001fedca = t366;
    *(uint8_t*)0x7fff001fedc9 = t367;
    *(uint64_t*)0x7fff001fedc8 = v5532;

    // 0x1410f8881: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5553;

    // 0x1410f889a: mov qword ptr [r8 + r9], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5549;

    // 0x1410f88af: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x88;
    *(uint8_t*)0x7fff001fedd6 = 0xfe;
    *(uint8_t*)0x7fff001fedd5 = 0x3a;
    *(uint8_t*)0x7fff001fedd4 = 0x78;
    *(uint8_t*)0x7fff001fedd3 = 0x2c;
    *(uint8_t*)0x7fff001fedd2 = 0xac;
    *(uint8_t*)0x7fff001fedd1 = 0xb7;
    *(uint64_t*)0x7fff001fedd0 = v5612;

    // 0x1410f88d4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0x5a;
    *(uint8_t*)0x7fff001fed5d = 0x8;
    *(uint8_t*)0x7fff001fed5c = 0xd0;
    *(uint8_t*)0x7fff001fed5b = 0x96;
    *(uint8_t*)0x7fff001fed5a = 0x27;
    *(uint8_t*)0x7fff001fed59 = 0xa3;
    *(uint64_t*)0x7fff001fed58 = v5670;

    // 0x1410f89ab: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5899;

    // 0x1410f89f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x1410f8a66: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t369;
    *(uint8_t*)0x7fff001fede6 = t370;
    *(uint8_t*)0x7fff001fede5 = t371;
    *(uint8_t*)0x7fff001fede4 = t372;
    *(uint8_t*)0x7fff001fede3 = t373;
    *(uint8_t*)0x7fff001fede2 = t374;
    *(uint8_t*)0x7fff001fede1 = t375;
    *(uint64_t*)0x7fff001fede0 = v6144;

    // 0x1410f8ac4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6246;

    // 0x1410f8ae5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t376;
    *(uint8_t*)0x7fff001fedde = t377;
    *(uint8_t*)0x7fff001feddd = t378;
    *(uint8_t*)0x7fff001feddc = t379;
    *(uint8_t*)0x7fff001feddb = t380;
    *(uint8_t*)0x7fff001fedda = t381;
    *(uint8_t*)0x7fff001fedd9 = t382;
    *(uint64_t*)0x7fff001fedd8 = v6312;

    // 0x1410f8af9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6055;

    // 0x1410f8b04: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t383;
    *(uint8_t*)0x7fff001fed66 = t384;
    *(uint8_t*)0x7fff001fed65 = t385;
    *(uint8_t*)0x7fff001fed64 = t386;
    *(uint8_t*)0x7fff001fed63 = t387;
    *(uint8_t*)0x7fff001fed62 = t388;
    *(uint8_t*)0x7fff001fed61 = t389;
    *(uint64_t*)0x7fff001fed60 = v6374;

    // 0x1410f8b5b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t390;
    *(uint8_t*)0x7fff001fedf6 = t391;
    *(uint8_t*)0x7fff001fedf5 = t392;
    *(uint8_t*)0x7fff001fedf4 = t393;
    *(uint8_t*)0x7fff001fedf3 = t394;
    *(uint8_t*)0x7fff001fedf2 = t395;
    *(uint8_t*)0x7fff001fedf1 = t396;
    *(uint64_t*)0x7fff001fedf0 = v6486;

    // 0x1410f8b66: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t397;
    *(uint8_t*)0x7fff001fee2e = t398;
    *(uint8_t*)0x7fff001fee2d = t399;
    *(uint8_t*)0x7fff001fee2c = t400;
    *(uint8_t*)0x7fff001fee2b = t401;
    *(uint8_t*)0x7fff001fee2a = t402;
    *(uint8_t*)0x7fff001fee29 = t403;
    *(uint64_t*)0x7fff001fee28 = v6508;

    // 0x1410f8b6d: or eax, r15d
    *(bytes<0>*)<sym> = t404;

    // 0x1410f8b70: lea esi, [r14 + r15]
    *(bytes<0>*)<sym> = t404;

    // 0x1410f8b84: and edi, r11d
    *(bytes<0>*)<sym> = t405;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t406;

    // 0x1410f8ba2: or ecx, edx
    *(bytes<0>*)<sym> = t406;

    // 0x1410f8ba6: cmp eax, edi
    *(bytes<0>*)<sym> = t407;

    // 0x1410f8bad: cmp esi, edi
    *(bytes<0>*)<sym> = t407;

    // 0x1410f8bb2: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t408;

    // 0x1410f8bb5: add r10d, ebx
    *(bytes<0>*)<sym> = t409;

    // 0x1410f8bb8: mov r9d, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1410f8bbe: sub r10d, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x1410f8bc1: sub r10d, eax
    *(bytes<0>*)<sym> = t412;

    // 0x1410f8bce: and ebx, r11d
    *(bytes<0>*)<sym> = t413;

    // 0x1410f8bd1: and edi, r11d
    *(bytes<0>*)<sym> = t414;

    // 0x1410f8bda: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5549;

    // 0x1410f8beb: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1410f8bf8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t415;
    *(uint8_t*)0x7fff001fee16 = t416;
    *(uint8_t*)0x7fff001fee15 = t417;
    *(uint8_t*)0x7fff001fee14 = t418;
    *(uint8_t*)0x7fff001fee13 = t419;
    *(uint8_t*)0x7fff001fee12 = t420;
    *(uint8_t*)0x7fff001fee11 = t421;
    *(uint64_t*)0x7fff001fee10 = v6759;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    *(bytes<0>*)<sym> = t422;

    // 0x1410f8c00: or r13d, r10d
    *(bytes<0>*)<sym> = t422;

    // 0x1410f8c06: cmp r8d, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x1410f8c10: mov dword ptr [rbp - 0x84], r9d
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t424;
    *(uint32_t*)0x7fff001fedac = v6664;

    // 0x1410f8c17: add edx, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x1410f8c1d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t426;

    // 0x1410f8c27: mov r8d, r9d
    *(bytes<0>*)<sym> = t427;

    // 0x1410f8c2a: and r8d, r14d
    *(bytes<0>*)<sym> = t428;

    // 0x1410f8c2d: or r8d, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x1410f8c33: cmp edi, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t408;

    // 0x1410f8c3c: add ecx, edi
    *(bytes<0>*)<sym> = t431;

    // 0x1410f8c3e: neg ecx
    *(bytes<0>*)<sym> = t432;

    // 0x1410f8c42: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t433;

    // 0x1410f8c58: mov esi, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x1410f8c5a: and esi, edi
    *(bytes<0>*)<sym> = t435;

    // 0x1410f8c5c: or esi, r14d
    *(bytes<0>*)<sym> = t436;

    // 0x1410f8c5f: add eax, r8d
    *(bytes<0>*)<sym> = t437;

    // 0x1410f8c64: and edi, r11d
    *(bytes<0>*)<sym> = t438;

    // 0x1410f8c67: sub eax, r13d
    *(bytes<0>*)<sym> = t439;

    // 0x1410f8c6a: sub eax, esi
    *(bytes<0>*)<sym> = t440;

    // 0x1410f8c6c: and r11d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x1410f8c81: mov ecx, r15d
    *(bytes<0>*)<sym> = t442;

    // 0x1410f8c8c: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = t443;

    // 0x1410f8cae: mov qword ptr [rax + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v7055;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t444;

    // 0x1410f8cc0: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t445;

    // 0x1410f8cd3: cmp r11d, edi
    *(bytes<0>*)<sym> = t446;

    // 0x1410f8cde: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t447;
    *(uint8_t*)0x7fff001fee46 = t448;
    *(uint8_t*)0x7fff001fee45 = t449;
    *(uint8_t*)0x7fff001fee44 = t450;
    *(uint8_t*)0x7fff001fee43 = t451;
    *(uint8_t*)0x7fff001fee42 = t452;
    *(uint8_t*)0x7fff001fee41 = t453;
    *(uint64_t*)0x7fff001fee40 = v7131;

    // 0x1410f8ce9: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t454;
    *(uint8_t*)0x7fff001fee4e = t455;
    *(uint8_t*)0x7fff001fee4d = t456;
    *(uint8_t*)0x7fff001fee4c = t457;
    *(uint8_t*)0x7fff001fee4b = t458;
    *(uint8_t*)0x7fff001fee4a = t459;
    *(uint8_t*)0x7fff001fee49 = t460;
    *(uint64_t*)0x7fff001fee48 = v7144;

    // 0x1410f8cf2: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v7157;

    // 0x1410f8d00: add esi, r13d
    *(bytes<0>*)<sym> = t468;

    // 0x1410f8d03: neg esi
    *(bytes<0>*)<sym> = t469;

    // 0x1410f8d05: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t470;

    // 0x1410f8d15: movzx eax, bl
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x1410f8d68: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v7335;

    // 0x1410f8dc3: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
    *(uint64_t*)0x7fff001fef30 = v7466;

    // 0x1410f8e7e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v7677;

    // 0x140455ff9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140455ffe;

    // 0x140456006: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x14045600a;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t494;
    *(uint8_t*)0x515a08d09627a36c = t494;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t495;
    *(uint8_t*)0x515a08d09627a36c = t495;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t496;
    *(uint8_t*)0x515a08d09627a36c = t496;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t497;
    *(uint8_t*)0x515a08d09627a36c = t497;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t498;
    *(uint8_t*)0x515a08d09627a36c = t498;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t499;
    *(uint8_t*)0x515a08d09627a36c = t499;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t500;
    *(uint8_t*)0x515a08d09627a36c = t500;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t501;
    *(uint8_t*)0x515a08d09627a36c = t501;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t502;
    *(uint8_t*)0x515a08d09627a36c = t502;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t503;
    *(uint8_t*)0x515a08d09627a36c = t503;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t504;
    *(uint8_t*)0x515a08d09627a36c = t504;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t505;
    *(uint8_t*)0x515a08d09627a36c = t505;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t506;
    *(uint8_t*)0x515a08d09627a36c = t506;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t507;
    *(uint8_t*)0x515a08d09627a36c = t507;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t508;
    *(uint8_t*)0x515a08d09627a36c = t508;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t509;
    *(uint8_t*)0x515a08d09627a36c = t509;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t510;
    *(uint8_t*)0x515a08d09627a36c = t510;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t511;
    *(uint8_t*)0x515a08d09627a36c = t511;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t512;
    *(uint8_t*)0x515a08d09627a36c = t512;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t513;
    *(uint8_t*)0x515a08d09627a36c = t513;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t514;
    *(uint8_t*)0x515a08d09627a36c = t514;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t515;
    *(uint8_t*)0x515a08d09627a36c = t515;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t516;
    *(uint8_t*)0x515a08d09627a36c = t516;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t517;
    *(uint8_t*)0x515a08d09627a36c = t517;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t518;
    *(uint8_t*)0x515a08d09627a36c = t518;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t519;
    *(uint8_t*)0x515a08d09627a36c = t519;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t520;
    *(uint8_t*)0x515a08d09627a36c = t520;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t521;
    *(uint8_t*)0x515a08d09627a36c = t521;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t522;
    *(uint8_t*)0x515a08d09627a36c = t522;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t523;
    *(uint8_t*)0x515a08d09627a36c = t523;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t524;
    *(uint8_t*)0x515a08d09627a36c = t524;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t525;
    *(uint8_t*)0x515a08d09627a36c = t525;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t526;
    *(uint8_t*)0x515a08d09627a36c = t526;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t527;
    *(uint8_t*)0x515a08d09627a36c = t527;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t528;
    *(uint8_t*)0x515a08d09627a36c = t528;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t529;
    *(uint8_t*)0x515a08d09627a36c = t529;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t530;
    *(uint8_t*)0x515a08d09627a36c = t530;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t531;
    *(uint8_t*)0x515a08d09627a36c = t531;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t532;
    *(uint8_t*)0x515a08d09627a36c = t532;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t533;
    *(uint8_t*)0x515a08d09627a36c = t533;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t534;
    *(uint8_t*)0x515a08d09627a36c = t534;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t535;
    *(uint8_t*)0x515a08d09627a36c = t535;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t536;
    *(uint8_t*)0x515a08d09627a36c = t536;
```

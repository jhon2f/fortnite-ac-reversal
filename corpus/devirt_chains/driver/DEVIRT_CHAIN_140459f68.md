# Devirtualized pseudocode — chain driver_140459f68

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140459f68` |
| seed | `0xc020275558560875` |
| insns_emulated | `3668` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88fe3a782caccb82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 6284 |
| stmts after lifting | 2104 |
| constant-only writes before fold | 1110 |
| constant-only writes after fold  | 1110 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 564 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x88fe3a782cacb724
   rcx = 0x0
   rdx = 0x7fff001ff028
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88fe3a782caccb84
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
   t93 = concat(0x0, (((v5923 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v5960 ^ v5938)
   t95 = (v5974 * v5927)
   t96 = (v5981 ^ v5799)
   t97 = concat(0x0, ((v6007 == 1) ? 0x1 : 0x0))
   t98 = (v6015 ^ v6013)
   t99 = (v6017 * v6013)
  t100 = (v6028 >> 0x3c)
  t101 = (v6037 >> 0x20)
  t102 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
  t103 = zext<?>(v6054)
  t104 = zext<?>(v6057)
  t105 = (v6046 ^ v6024)
  t106 = (v6065 * v6013)
  t107 = (v6072 ^ v5799)
  t108 = (v6076 - v3809)
  t109 = (v6083 - v4038)
  t110 = (v6091 - v4544)
  t111 = (v6099 - v5901)
  t112 = (v6115 + v6107)
  t113 = (v5901 + v4582)
  t114 = (v6133 + v6125)
  t115 = (v6117 * v6058)
  t116 = (v6135 + v6143)
  t117 = (v6273 - v6256)
  t118 = (v6194 - v6297)
  t119 = (v6313 | v4021)
  t120 = (v6315 | v5905)
  t121 = (v6289 * v6333)
  t122 = (v6281 + v6340)
  t123 = (v6305 - v6340)
  t124 = (v6354 * v6058)
  t125 = (v6373 + v6346)
  t126 = (v6405 - v6407)
  t127 = (v6409 + v6398)
  t128 = (v6425 - v6407)
  t129 = (v6449 + v6441)
  t130 = (v6459 + v6469)
  t131 = (v6461 - v6469)
  t132 = (v6344 | v6058)
  t133 = (v6481 * v6489)
  t134 = (v6507 + v6473)
  t135 = zext<?>(v6532)
  t136 = zext<?>(v6540)
  t137 = zext<?>(v6564)
  t138 = (v6579 >> 0x15)
  t139 = zext<?>(v6606)
  t140 = zext<?>(v6609)
  t141 = concat(0x0, (((~(v6626) & ~(v6630)) == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, (((~(v6643) & ~(v6647)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v6658)
  t144 = zext<?>(v6667)
  t145 = zext<?>(v6672)
  t146 = zext<?>(v6681)
  t147 = (v6682 << 0x15)
  t148 = zext<?>(v6706)
  t149 = zext<?>(v6714)
  t150 = (v6760 >> 0x2a)
  t151 = zext<?>(v6780)
  t152 = zext<?>(v6783)
  t153 = concat(0x0, (((~(v6800) & ~(v6804)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6817)
  t155 = concat(0x0, ((v6838 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6842)
  t157 = zext<?>(v6845)
  t158 = zext<?>(v6853)
  t159 = concat(0x0, (((~(v6870) & ~(v6874)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6878)
  t161 = zext<?>(v6881)
  t162 = zext<?>(v6890)
  t163 = concat(0x0, ((v6911 == 1) ? 0x1 : 0x0))
  t164 = (v6915 & v6699)
  t165 = zext<?>(v6924)
  t166 = zext<?>(v6927)
  t167 = zext<?>(v6935)
  t168 = zext<?>(v6943)
  t169 = zext<?>(v6954)
  t170 = zext<?>(v6962)
  t171 = zext<?>(v6971)
  t172 = zext<?>(v6980)
  t173 = (v6972 << 0x2a)
  t174 = (v6917 | v6988)
  t175 = (v5691 >> 0x3f)
  t176 = zext<?>(v7018)
  t177 = concat(extract<63:8>(v7019), extract<7:0>(v7011))
  t178 = concat(extract<63:8>(v7028), (extract<7:0>(v7028) ^ extract<7:0>(v7011)))
  t179 = concat(0x0, (((v6838 == 1) ? 0x1 : 0x0) & v6814))
  t180 = concat(0x0, ((((~(v6800) & ~(v6804)) == 1) ? 0x1 : 0x0) | (((v6838 == 1) ? 0x1 : 0x0) & v6814)))
  t181 = zext<?>(v7085)
  t182 = concat(0xc422496beb1111, ((v7099 == 1) ? 0x1 : 0x0))
  t183 = concat(0xc422496beb1111, (((v7099 == 1) ? 0x1 : 0x0) & ((((~(v6800) & ~(v6804)) == 1) ? 0x1 : 0x0) | (((v6838 == 1) ? 0x1 : 0x0) & v6814))))
  t184 = concat(0xc422496beb1111, ((((v7099 == 1) ? 0x1 : 0x0) & ((((~(v6800) & ~(v6804)) == 1) ? 0x1 : 0x0) | (((v6838 == 1) ? 0x1 : 0x0) & v6814))) | (((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0)))
  t185 = concat(0xc422496beb1111, (((((v7099 == 1) ? 0x1 : 0x0) & ((((~(v6800) & ~(v6804)) == 1) ? 0x1 : 0x0) | (((v6838 == 1) ? 0x1 : 0x0) & v6814))) | (((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7028) ^ extract<7:0>(v7011))))
  t186 = concat(extract<63:8>(v7160), (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((v6911 == 1) ? 0x1 : 0x0) & v6655))
  t188 = concat(0x0, ((((~(v6870) & ~(v6874)) == 1) ? 0x1 : 0x0) | (((v6911 == 1) ? 0x1 : 0x0) & v6655)))
  t189 = zext<?>(v7189)
  t190 = zext<?>(v7198)
  t191 = concat(0x0, ((v7212 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (((v7212 == 1) ? 0x1 : 0x0) & ((((~(v6870) & ~(v6874)) == 1) ? 0x1 : 0x0) | (((v6911 == 1) ? 0x1 : 0x0) & v6655))))
  t193 = concat(0x0, ((((v7212 == 1) ? 0x1 : 0x0) & ((((~(v6870) & ~(v6874)) == 1) ? 0x1 : 0x0) | (((v6911 == 1) ? 0x1 : 0x0) & v6655))) | (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, (((((v7212 == 1) ? 0x1 : 0x0) & ((((~(v6870) & ~(v6874)) == 1) ? 0x1 : 0x0) | (((v6911 == 1) ? 0x1 : 0x0) & v6655))) | (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0)) ^ (((((v7099 == 1) ? 0x1 : 0x0) & ((((~(v6800) & ~(v6804)) == 1) ? 0x1 : 0x0) | (((v6838 == 1) ? 0x1 : 0x0) & v6814))) | (((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7028) ^ extract<7:0>(v7011)))))
  t195 = zext<?>(v7238)
  t196 = (v7239 << 0x3f)
  t197 = ((extract<0:0>((v6995 >> 0x3f)) == 0) ? v6995 : (v6995 & (v6995 - 0x8000000000000000)))
  t198 = (v7249 | v7241)
  t199 = (v7258 - v7251)
  t200 = -(v7251)
  t201 = (v7288 + v7314)
  t202 = (v7304 - v7314)
  t203 = (v7326 * v6489)
  t204 = (v7334 + v7318)
  t205 = (v7385 * v7393)
  t206 = (v7401 - v7395)
  t207 = (v7409 + v7435)
  t208 = (v7425 + v7435)
  t209 = -(v7447)
  t210 = (v7455 * v7463)
  t211 = (v7465 + v7439)
  t212 = (v7490 - v7559)
  t213 = (v7612 * v7567)
  t214 = (v7604 - v7614)
  t215 = (v7628 + v7626)
  t216 = (v7602 + v7614)
  t217 = (v7567 - v7614)
  t218 = (v7638 + v7654)
  t219 = (v7646 - v7654)
  t220 = (v7674 * v7463)
  t221 = (v7676 + v7658)
  t222 = (v7759 * v4144)
  t223 = (v7751 - v7761)
  t224 = (v7773 + v7765)
  t225 = (v7765 - v7783)
  t226 = (v7787 + v7721)
  t227 = (v7795 * v7463)
  t228 = (v7831 + v7761)
  t229 = (v7839 + v7783)
  t230 = (v7847 + v7803)
  t231 = (v7863 + v7855)
  t232 = (v7865 + v7134)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2058)
  t255 = extract<55:48>(v2058)
  t256 = extract<47:40>(v2058)
  t257 = extract<39:32>(v2058)
  t258 = extract<31:24>(v2058)
  t259 = extract<23:16>(v2058)
  t260 = extract<15:8>(v2058)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2057)
  t290 = extract<55:48>(v2057)
  t291 = extract<47:40>(v2057)
  t292 = extract<39:32>(v2057)
  t293 = extract<31:24>(v2057)
  t294 = extract<23:16>(v2057)
  t295 = extract<15:8>(v2057)
  t296 = extract<63:56>(v2403)
  t297 = extract<55:48>(v2403)
  t298 = extract<47:40>(v2403)
  t299 = extract<39:32>(v2403)
  t300 = extract<31:24>(v2403)
  t301 = extract<23:16>(v2403)
  t302 = extract<15:8>(v2403)
  t303 = extract<63:56>(v2059)
  t304 = extract<55:48>(v2059)
  t305 = extract<47:40>(v2059)
  t306 = extract<39:32>(v2059)
  t307 = extract<31:24>(v2059)
  t308 = extract<23:16>(v2059)
  t309 = extract<15:8>(v2059)
  t310 = extract<63:56>(v2049)
  t311 = extract<55:48>(v2049)
  t312 = extract<47:40>(v2049)
  t313 = extract<39:32>(v2049)
  t314 = extract<31:24>(v2049)
  t315 = extract<23:16>(v2049)
  t316 = extract<15:8>(v2049)
  t317 = extract<63:56>(v2967)
  t318 = extract<55:48>(v2967)
  t319 = extract<47:40>(v2967)
  t320 = extract<39:32>(v2967)
  t321 = extract<31:24>(v2967)
  t322 = extract<23:16>(v2967)
  t323 = extract<15:8>(v2967)
  t324 = extract<63:56>(v3819)
  t325 = extract<55:48>(v3819)
  t326 = extract<47:40>(v3819)
  t327 = extract<39:32>(v3819)
  t328 = extract<31:24>(v3819)
  t329 = extract<23:16>(v3819)
  t330 = extract<15:8>(v3819)
  t331 = (v4118 - v4125)
  t332 = (((v4045 == 1) ? 0x1 : 0x0) & 0x1)
  t333 = zext<?>(v4139)
  t334 = (extract<31:0>(v4137) & v4140)
  t335 = extract<63:56>(v4144)
  t336 = extract<55:48>(v4144)
  t337 = extract<47:40>(v4144)
  t338 = extract<39:32>(v4144)
  t339 = extract<31:24>(v4143)
  t340 = extract<23:16>(v4143)
  t341 = extract<15:8>(v4143)
  t342 = extract<63:56>(v4544)
  t343 = extract<55:48>(v4544)
  t344 = extract<47:40>(v4544)
  t345 = extract<39:32>(v4544)
  t346 = extract<31:24>(v4544)
  t347 = extract<23:16>(v4544)
  t348 = extract<15:8>(v4544)
  t349 = extract<63:56>(v4561)
  t350 = extract<55:48>(v4561)
  t351 = extract<47:40>(v4561)
  t352 = extract<39:32>(v4561)
  t353 = extract<31:24>(v4561)
  t354 = extract<23:16>(v4561)
  t355 = extract<15:8>(v4561)
  t356 = extract<63:56>(v4582)
  t357 = extract<55:48>(v4582)
  t358 = extract<47:40>(v4582)
  t359 = extract<39:32>(v4582)
  t360 = extract<31:24>(v4582)
  t361 = extract<23:16>(v4582)
  t362 = extract<15:8>(v4582)
  t363 = extract<63:56>(v5491)
  t364 = extract<55:48>(v5491)
  t365 = extract<47:40>(v5491)
  t366 = extract<39:32>(v5491)
  t367 = extract<31:24>(v5491)
  t368 = extract<23:16>(v5491)
  t369 = extract<15:8>(v5491)
  t370 = extract<63:56>(v5504)
  t371 = extract<55:48>(v5504)
  t372 = extract<47:40>(v5504)
  t373 = extract<39:32>(v5504)
  t374 = extract<31:24>(v5504)
  t375 = extract<23:16>(v5504)
  t376 = extract<15:8>(v5504)
  t377 = extract<63:56>(v5517)
  t378 = extract<55:48>(v5517)
  t379 = extract<47:40>(v5517)
  t380 = extract<39:32>(v5517)
  t381 = extract<31:24>(v5517)
  t382 = extract<23:16>(v5517)
  t383 = extract<15:8>(v5517)
  t384 = extract<63:56>(v5532)
  t385 = extract<55:48>(v5532)
  t386 = extract<47:40>(v5532)
  t387 = extract<39:32>(v5532)
  t388 = extract<31:24>(v5532)
  t389 = extract<23:16>(v5532)
  t390 = extract<15:8>(v5532)
  t391 = (v5985 - v5992)
  t392 = (((v5923 == 1) ? 0x1 : 0x0) & 0x1)
  t393 = zext<?>(v6053)
  t394 = (extract<31:0>(v6011) & v6054)
  t395 = extract<63:56>(v6147)
  t396 = extract<55:48>(v6147)
  t397 = extract<47:40>(v6147)
  t398 = extract<39:32>(v6147)
  t399 = extract<31:24>(v6147)
  t400 = extract<23:16>(v6147)
  t401 = extract<15:8>(v6147)
  t402 = extract<63:56>(v6315)
  t403 = extract<55:48>(v6315)
  t404 = extract<47:40>(v6315)
  t405 = extract<39:32>(v6315)
  t406 = extract<31:24>(v6315)
  t407 = extract<23:16>(v6315)
  t408 = extract<15:8>(v6315)
  t409 = extract<63:56>(v6058)
  t410 = extract<55:48>(v6058)
  t411 = extract<47:40>(v6058)
  t412 = extract<39:32>(v6058)
  t413 = extract<31:24>(v6057)
  t414 = extract<23:16>(v6057)
  t415 = extract<15:8>(v6057)
  t416 = extract<63:56>(v6377)
  t417 = extract<55:48>(v6377)
  t418 = extract<47:40>(v6377)
  t419 = extract<39:32>(v6377)
  t420 = extract<31:24>(v6377)
  t421 = extract<23:16>(v6377)
  t422 = extract<15:8>(v6377)
  t423 = extract<63:56>(v6489)
  t424 = extract<55:48>(v6489)
  t425 = extract<47:40>(v6489)
  t426 = extract<39:32>(v6489)
  t427 = extract<31:24>(v6489)
  t428 = extract<23:16>(v6489)
  t429 = extract<15:8>(v6489)
  t430 = extract<63:56>(v6511)
  t431 = extract<55:48>(v6511)
  t432 = extract<47:40>(v6511)
  t433 = extract<39:32>(v6511)
  t434 = extract<31:24>(v6511)
  t435 = extract<23:16>(v6511)
  t436 = extract<15:8>(v6511)
  t437 = extract<31:0>(v5691)
  t438 = (v6540 & 0x1fffff)
  t439 = extract<31:0>(v6581)
  t440 = -(v6564)
  t441 = extract<31:0>(v6649)
  t442 = (v6606 + extract<31:0>(v6632))
  t443 = extract<31:0>(v6632)
  t444 = (v6658 - v6609)
  t445 = (v6672 - extract<31:0>(v6649))
  t446 = (v6658 & 0x1fffff)
  t447 = (v6681 & 0x1fffff)
  t448 = extract<63:56>(v6762)
  t449 = extract<55:48>(v6762)
  t450 = extract<47:40>(v6762)
  t451 = extract<39:32>(v6762)
  t452 = extract<31:24>(v6762)
  t453 = extract<23:16>(v6762)
  t454 = extract<15:8>(v6762)
  t455 = extract<31:0>(v6762)
  t456 = -(v6706)
  t457 = (((~(v6626) & ~(v6630)) == 1) ? 0x1 : 0x0)
  t458 = (extract<31:0>(v6581) + v6667)
  t459 = (v6817 & 0x1fffff)
  t460 = extract<31:0>(v6840)
  t461 = (v6842 & v6667)
  t462 = (v6845 | extract<31:0>(v6806))
  t463 = (v6714 - v6706)
  t464 = (v6609 + v6878)
  t465 = -(v6881)
  t466 = (v6890 & 0x1fffff)
  t467 = extract<31:0>(v6913)
  t468 = (v6924 & v6878)
  t469 = (v6927 | extract<31:0>(v6876))
  t470 = (v6780 + v6853)
  t471 = (v6943 & 0x1fffff)
  t472 = (v6943 - v6783)
  t473 = (v6962 - v6935)
  t474 = (0x1fffff & v6971)
  t475 = extract<31:0>(v7011)
  t476 = -(v6954)
  t477 = (v6853 + extract<31:0>(v6762))
  t478 = (v7085 & 0x1fffff)
  t479 = (v6980 - v6954)
  t480 = extract<63:56>(v7134)
  t481 = extract<55:48>(v7134)
  t482 = extract<47:40>(v7134)
  t483 = extract<39:32>(v7134)
  t484 = extract<31:24>(v7134)
  t485 = extract<23:16>(v7134)
  t486 = extract<15:8>(v7134)
  t487 = extract<63:56>(v7147)
  t488 = extract<55:48>(v7147)
  t489 = extract<47:40>(v7147)
  t490 = extract<39:32>(v7147)
  t491 = extract<31:24>(v7147)
  t492 = extract<23:16>(v7147)
  t493 = extract<15:8>(v7147)
  t494 = extract<63:56>(v7160)
  t495 = extract<55:48>(v7160)
  t496 = extract<47:40>(v7160)
  t497 = extract<39:32>(v7160)
  t498 = extract<31:24>(v7160)
  t499 = extract<23:16>(v7160)
  t500 = extract<15:8>(v7160)
  t501 = (v6935 + v6783)
  t502 = -(v7189)
  t503 = (v7198 & 0x1fffff)
  t504 = (((((v7212 == 1) ? 0x1 : 0x0) & ((((~(v6870) & ~(v6874)) == 1) ? 0x1 : 0x0) | (((v6911 == 1) ? 0x1 : 0x0) & v6655))) | (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0)) ^ (((((v7099 == 1) ? 0x1 : 0x0) & ((((~(v6800) & ~(v6804)) == 1) ? 0x1 : 0x0) | (((v6838 == 1) ? 0x1 : 0x0) & v6814))) | (((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7028) ^ extract<7:0>(v7011))))
  t505 = zext<?>(v7237)
  t506 = extract<63:56>(v7338)
  t507 = extract<55:48>(v7338)
  t508 = extract<47:40>(v7338)
  t509 = extract<39:32>(v7338)
  t510 = extract<31:24>(v7338)
  t511 = extract<23:16>(v7338)
  t512 = extract<15:8>(v7338)
  t513 = extract<63:56>(v7469)
  t514 = extract<55:48>(v7469)
  t515 = extract<47:40>(v7469)
  t516 = extract<39:32>(v7469)
  t517 = extract<31:24>(v7469)
  t518 = extract<23:16>(v7469)
  t519 = extract<15:8>(v7469)
  t520 = extract<63:56>(v7680)
  t521 = extract<55:48>(v7680)
  t522 = extract<47:40>(v7680)
  t523 = extract<39:32>(v7680)
  t524 = extract<31:24>(v7680)
  t525 = extract<23:16>(v7680)
  t526 = extract<15:8>(v7680)
  t527 = extract<7:0>(v7939)
  t528 = (0x2 * extract<7:0>(v7939))
  t529 = (0x3 * extract<7:0>(v7939))
  t530 = (0x4 * extract<7:0>(v7939))
  t531 = (0x5 * extract<7:0>(v7939))
  t532 = (0x6 * extract<7:0>(v7939))
  t533 = (0x7 * extract<7:0>(v7939))
  t534 = (0x8 * extract<7:0>(v7939))
  t535 = (0x9 * extract<7:0>(v7939))
  t536 = (0xa * extract<7:0>(v7939))
  t537 = (0xb * extract<7:0>(v7939))
  t538 = (0xc * extract<7:0>(v7939))
  t539 = (0xd * extract<7:0>(v7939))
  t540 = (0xe * extract<7:0>(v7939))
  t541 = (0xf * extract<7:0>(v7939))
  t542 = (0x10 * extract<7:0>(v7939))
  t543 = (0x11 * extract<7:0>(v7939))
  t544 = (0x12 * extract<7:0>(v7939))
  t545 = (0x13 * extract<7:0>(v7939))
  t546 = (0x14 * extract<7:0>(v7939))
  t547 = (0x15 * extract<7:0>(v7939))
  t548 = (0x16 * extract<7:0>(v7939))
  t549 = (0x17 * extract<7:0>(v7939))
  t550 = (0x18 * extract<7:0>(v7939))
  t551 = (0x19 * extract<7:0>(v7939))
  t552 = (0x1a * extract<7:0>(v7939))
  t553 = (0x1b * extract<7:0>(v7939))
  t554 = (0x1c * extract<7:0>(v7939))
  t555 = (0x1d * extract<7:0>(v7939))
  t556 = (0x1e * extract<7:0>(v7939))
  t557 = (0x1f * extract<7:0>(v7939))
  t558 = (0x20 * extract<7:0>(v7939))
  t559 = (0x21 * extract<7:0>(v7939))
  t560 = (0x22 * extract<7:0>(v7939))
  t561 = (0x23 * extract<7:0>(v7939))
  t562 = (0x24 * extract<7:0>(v7939))
  t563 = (0x25 * extract<7:0>(v7939))
  t564 = (0x26 * extract<7:0>(v7939))
  t565 = (0x27 * extract<7:0>(v7939))
  t566 = (0x28 * extract<7:0>(v7939))
  t567 = (0x29 * extract<7:0>(v7939))
  t568 = (0x2a * extract<7:0>(v7939))
  t569 = (0x2b * extract<7:0>(v7939))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f3c20a: mov rax, qword ptr [r12]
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

    // 0x1410f85ed: imul rsi, rax
    rsi = v4662;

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

    // 0x1410f88cd: imul rcx, r11
    rcx = v5638;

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

    // 0x1410f89a4: imul r9, rdi
    r9 = v5733;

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

    // 0x1410f89da: and bl, r10b
    rbx = t93;

    // 0x1410f89dd: xor r8, rdi
    r8 = t94;

    // 0x1410f89e0: imul r8, rsi
    r8 = t95;

    // 0x1410f89e4: xor r8, rdx
    r8 = t96;

    // 0x1410f89f6: sete sil
    rsi = t97;

    // 0x1410f89fa: mov r10, rsi
    r10 = v6009;

    // 0x1410f8a07: mov rdi, r15
    rdi = v5691;

    // 0x1410f8a0a: xor rdi, rsi
    rdi = t98;

    // 0x1410f8a0d: imul rdi, rsi
    rdi = t99;

    // 0x1410f8a11: mov rcx, rdi
    rcx = v6024;

    // 0x1410f8a14: shr rcx, 0x3c
    rcx = t100;

    // 0x1410f8a18: mov r8, rdi
    r8 = v6024;

    // 0x1410f8a1b: shr r8, 0x20
    r8 = t101;

    // 0x1410f8a1f: shr r8, cl
    r8 = t102;

    // 0x1410f8a22: movzx ecx, bl
    rcx = t103;

    // 0x1410f8a25: and r10d, ecx
    r10 = t104;

    // 0x1410f8a28: xor r8, rdi
    r8 = t105;

    // 0x1410f8a2b: imul r8, rsi
    r8 = t106;

    // 0x1410f8a2f: xor r8, rdx
    r8 = t107;

    // 0x1410f8a32: sub r8, qword ptr [rbp - 0x40]
    r8 = t108;

    // 0x1410f8a36: sub r8, qword ptr [rbp - 0x48]
    r8 = t109;

    // 0x1410f8a3a: sub r8, qword ptr [rbp - 0x50]
    r8 = t110;

    // 0x1410f8a3e: sub r8, r9
    r8 = t111;

    // 0x1410f8a4b: add rcx, r8
    rcx = t112;

    // 0x1410f8a4e: add r9, qword ptr [rbp - 0x58]
    r9 = t113;

    // 0x1410f8a5c: add rdx, r9
    rdx = t114;

    // 0x1410f8a5f: imul rcx, r10
    rcx = t115;

    // 0x1410f8a63: add rdx, rcx
    rdx = t116;

    // 0x1410f8a6a: mov rdi, r11
    rdi = v5890;

    // 0x1410f8a75: mov rdx, r14
    rdx = v5549;

    // 0x1410f8a7b: sub r12, rdx
    r12 = v5489;

    // 0x1410f8a7e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3331;

    // 0x1410f8a85: mov rcx, r8
    rcx = v6202;

    // 0x1410f8a8c: add rdx, rcx
    rdx = v6206;

    // 0x1410f8a9c: mov r9, r11
    r9 = v5890;

    // 0x1410f8a9f: sub rsi, rdx
    rsi = v6220;

    // 0x1410f8aaf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3735;

    // 0x1410f8ab6: or rsi, qword ptr [rbp - 0xc0]
    rsi = v3570;

    // 0x1410f8abd: imul rdi, rsi
    rdi = v6239;

    // 0x1410f8ac1: mov r11, rsi
    r11 = v6249;

    // 0x1410f8ac8: sub rax, rdx
    rax = v5530;

    // 0x1410f8acb: add rdx, rdi
    rdx = v6256;

    // 0x1410f8ace: sub rax, rdi
    rax = t117;

    // 0x1410f8ad1: add rdi, rcx
    rdi = v6256;

    // 0x1410f8ad4: sub r12, rdi
    r12 = t118;

    // 0x1410f8ad7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4144;

    // 0x1410f8ade: or rcx, qword ptr [rbp - 0xb0]
    rcx = t119;

    // 0x1410f8ae9: or rcx, r13
    rcx = t120;

    // 0x1410f8aec: imul rax, rcx
    rax = t121;

    // 0x1410f8af0: mov rbx, rcx
    rbx = v6333;

    // 0x1410f8af3: add rdx, rax
    rdx = t122;

    // 0x1410f8af6: sub r12, rax
    r12 = t123;

    // 0x1410f8afd: imul r12, r10
    r12 = t124;

    // 0x1410f8b01: add r12, rdx
    r12 = t125;

    // 0x1410f8b18: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4379;

    // 0x1410f8b1f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5504;

    // 0x1410f8b23: sub rcx, rdi
    rcx = t126;

    // 0x1410f8b26: add rcx, rax
    rcx = t127;

    // 0x1410f8b29: mov rsi, qword ptr [rbp - 8]
    rsi = v5491;

    // 0x1410f8b2d: sub rsi, rdi
    rsi = t128;

    // 0x1410f8b30: mov rax, r8
    rax = v6202;

    // 0x1410f8b37: sub rcx, rax
    rcx = v6417;

    // 0x1410f8b44: add rdx, rcx
    rdx = t129;

    // 0x1410f8b47: lea rcx, [rax + rdi]
    rcx = v6407;

    // 0x1410f8b4b: sub rsi, rax
    rsi = v6427;

    // 0x1410f8b4e: imul rdx, r11
    rdx = v6451;

    // 0x1410f8b52: add rcx, rdx
    rcx = t130;

    // 0x1410f8b55: sub rsi, rdx
    rsi = t131;

    // 0x1410f8b58: or rbx, r10
    rbx = t132;

    // 0x1410f8b5f: imul rsi, rbx
    rsi = t133;

    // 0x1410f8b63: add rsi, rcx
    rsi = t134;

    // 0x1410f8b6d: or eax, r15d
    rax = t135;

    // 0x1410f8b70: lea esi, [r14 + r15]
    rsi = t136;

    // 0x1410f8b74: mov edi, esi
    rdi = t136;

    // 0x1410f8b84: and edi, r11d
    rdi = t137;

    // 0x1410f8b8a: mov rdx, r15
    rdx = v5691;

    // 0x1410f8b8d: shr rdx, 0x15
    rdx = t138;

    // 0x1410f8b91: mov rcx, r14
    rcx = v5549;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    r10 = t139;

    // 0x1410f8ba2: or ecx, edx
    rcx = t140;

    // 0x1410f8ba8: seta bl
    rbx = t141;

    // 0x1410f8baf: seta al
    rax = t142;

    // 0x1410f8bb5: add r10d, ebx
    r10 = t143;

    // 0x1410f8bb8: mov r9d, ebx
    r9 = t144;

    // 0x1410f8bbb: mov ebx, r10d
    rbx = t143;

    // 0x1410f8bbe: sub r10d, ecx
    r10 = t145;

    // 0x1410f8bc1: sub r10d, eax
    r10 = t146;

    // 0x1410f8bc4: mov edi, r10d
    rdi = t146;

    // 0x1410f8bc7: shl r10, 0x15
    r10 = t147;

    // 0x1410f8bcb: or rsi, r10
    rsi = v6692;

    // 0x1410f8bce: and ebx, r11d
    rbx = t148;

    // 0x1410f8bd1: and edi, r11d
    rdi = t149;

    // 0x1410f8bd4: mov r13, r14
    r13 = v5549;

    // 0x1410f8bd7: mov r12, r14
    r12 = v5549;

    // 0x1410f8bf1: mov r10, r15
    r10 = v5691;

    // 0x1410f8bf4: shr r10, 0x2a
    r10 = t150;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    rax = t151;

    // 0x1410f8c00: or r13d, r10d
    r13 = t152;

    // 0x1410f8c09: seta r10b
    r10 = t153;

    // 0x1410f8c0d: mov r14d, r9d
    r14 = t144;

    // 0x1410f8c17: add edx, r9d
    rdx = t154;

    // 0x1410f8c23: sete r9b
    r9 = t155;

    // 0x1410f8c27: mov r8d, r9d
    r8 = t156;

    // 0x1410f8c2a: and r8d, r14d
    r8 = t157;

    // 0x1410f8c2d: or r8d, r10d
    r8 = t158;

    // 0x1410f8c35: seta r14b
    r14 = t159;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    rdi = t160;

    // 0x1410f8c3c: add ecx, edi
    rcx = t161;

    // 0x1410f8c3e: neg ecx
    rcx = t162;

    // 0x1410f8c48: sete bl
    rbx = t163;

    // 0x1410f8c55: and rdx, rsi
    rdx = t164;

    // 0x1410f8c58: mov esi, ebx
    rsi = t165;

    // 0x1410f8c5a: and esi, edi
    rsi = t166;

    // 0x1410f8c5c: or esi, r14d
    rsi = t167;

    // 0x1410f8c5f: add eax, r8d
    rax = t168;

    // 0x1410f8c62: mov edi, eax
    rdi = t168;

    // 0x1410f8c64: and edi, r11d
    rdi = t169;

    // 0x1410f8c67: sub eax, r13d
    rax = t170;

    // 0x1410f8c6a: sub eax, esi
    rax = t171;

    // 0x1410f8c6c: and r11d, eax
    r11 = t172;

    // 0x1410f8c6f: shl rax, 0x2a
    rax = t173;

    // 0x1410f8c73: or rdx, rax
    rdx = t174;

    // 0x1410f8c76: mov rax, r12
    rax = v6724;

    // 0x1410f8c7d: shr r15, 0x3f
    r15 = t175;

    // 0x1410f8c81: mov ecx, r15d
    rcx = t176;

    // 0x1410f8c84: xor cl, al
    rcx = t177;

    // 0x1410f8c86: or r15b, al
    r15 = v7011;

    // 0x1410f8c89: xor r15b, cl
    r15 = t178;

    // 0x1410f8ca0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4690;

    // 0x1410f8ca7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5670;

    // 0x1410f8cb2: and r9b, byte ptr [rbp - 0x84]
    r9 = t179;

    // 0x1410f8cb9: or r10b, r9b
    r10 = t180;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    r8 = t181;

    // 0x1410f8cc7: sete al
    rax = t182;

    // 0x1410f8cca: and al, r10b
    rax = t183;

    // 0x1410f8ccd: or al, byte ptr [rbp - 0x38]
    rax = t184;

    // 0x1410f8cd0: xor al, r15b
    rax = t185;

    // 0x1410f8cd6: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x1410f8cda: mov r15, qword ptr [rbp - 0x50]
    r15 = v6147;

    // 0x1410f8ce2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6377;

    // 0x1410f8cee: mov rcx, qword ptr [rbp - 8]
    rcx = v6511;

    // 0x1410f8cf7: seta cl
    rcx = t186;

    // 0x1410f8cfa: and bl, byte ptr [rbp - 0x10]
    rbx = t187;

    // 0x1410f8cfd: or r14b, bl
    r14 = t188;

    // 0x1410f8d00: add esi, r13d
    rsi = t189;

    // 0x1410f8d03: neg esi
    rsi = t190;

    // 0x1410f8d0b: sete bl
    rbx = t191;

    // 0x1410f8d0e: and bl, r14b
    rbx = t192;

    // 0x1410f8d11: or bl, cl
    rbx = t193;

    // 0x1410f8d13: xor bl, al
    rbx = t194;

    // 0x1410f8d15: movzx eax, bl
    rax = t195;

    // 0x1410f8d18: shl rax, 0x3f
    rax = t196;

    // 0x1410f8d1c: btr rdx, 0x3f
    rdx = t197;

    // 0x1410f8d21: or rdx, rax
    rdx = t198;

    // 0x1410f8d24: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5517;

    // 0x1410f8d2b: sub rdi, rdx
    rdi = t199;

    // 0x1410f8d2e: mov rax, rdi
    rax = v7260;

    // 0x1410f8d31: mov r8, qword ptr [rbp - 0x98]
    r8 = v3331;

    // 0x1410f8d3c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5553;

    // 0x1410f8d43: mov rcx, rsi
    rcx = v7276;

    // 0x1410f8d46: sub rcx, rdx
    rcx = t200;

    // 0x1410f8d49: add rdx, rax
    rdx = v7251;

    // 0x1410f8d4c: sub rcx, rax
    rcx = v7280;

    // 0x1410f8d4f: sub rdi, rax
    rdi = v7260;

    // 0x1410f8d52: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6249;

    // 0x1410f8d56: imul rcx, rbx
    rcx = v7296;

    // 0x1410f8d5a: add rdx, rcx
    rdx = t201;

    // 0x1410f8d5d: sub rdi, rcx
    rdi = t202;

    // 0x1410f8d60: imul rdi, qword ptr [rbp - 0x40]
    rdi = t203;

    // 0x1410f8d65: add rdi, rdx
    rdi = t204;

    // 0x1410f8d70: mov rax, qword ptr [rbp - 0x78]
    rax = v3261;

    // 0x1410f8d74: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5549;

    // 0x1410f8d7b: sub rcx, rax
    rcx = v7359;

    // 0x1410f8d82: add rax, rcx
    rax = v7369;

    // 0x1410f8d85: mov rdx, rcx
    rdx = v7369;

    // 0x1410f8d88: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5220;

    // 0x1410f8d8c: sub rcx, rax
    rcx = v7383;

    // 0x1410f8d8f: mov r13, qword ptr [rbp - 0x58]
    r13 = v6315;

    // 0x1410f8d93: imul rcx, r13
    rcx = t205;

    // 0x1410f8d97: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5612;

    // 0x1410f8d9b: sub rdi, rax
    rdi = v7399;

    // 0x1410f8d9e: add rax, rcx
    rax = v7395;

    // 0x1410f8da1: sub rdi, rcx
    rdi = t206;

    // 0x1410f8da4: add rcx, rdx
    rcx = v7395;

    // 0x1410f8da7: mov r11, qword ptr [rbp - 0x30]
    r11 = v5899;

    // 0x1410f8dab: imul rdi, r11
    rdi = v7417;

    // 0x1410f8daf: add rax, rdi
    rax = t207;

    // 0x1410f8db2: add rcx, rdi
    rcx = t208;

    // 0x1410f8db5: neg rcx
    rcx = t209;

    // 0x1410f8db8: mov r14, qword ptr [rbp - 0x28]
    r14 = v6058;

    // 0x1410f8dbc: imul rcx, r14
    rcx = t210;

    // 0x1410f8dc0: add rcx, rax
    rcx = t211;

    // 0x1410f8dcb: mov r9, qword ptr [rbp - 0x68]
    r9 = v5532;

    // 0x1410f8dcf: sub r9, rsi
    r9 = v7488;

    // 0x1410f8dd2: mov r10, rsi
    r10 = v7276;

    // 0x1410f8ddf: mov rdx, r8
    rdx = v7270;

    // 0x1410f8df8: add r10, rdx
    r10 = v7514;

    // 0x1410f8e05: mov r8, qword ptr [rbp - 0x90]
    r8 = v4288;

    // 0x1410f8e0f: sub rsi, r10
    rsi = v7530;

    // 0x1410f8e1f: imul rdi, rbx
    rdi = v7547;

    // 0x1410f8e23: add rdx, rdi
    rdx = v7555;

    // 0x1410f8e26: sub r9, rdx
    r9 = t212;

    // 0x1410f8e36: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4379;

    // 0x1410f8e3d: sub rsi, r10
    rsi = v7584;

    // 0x1410f8e43: lea rdx, [r10 + rdi]
    rdx = v7555;

    // 0x1410f8e4a: mov r8, r13
    r8 = v7393;

    // 0x1410f8e4d: imul r8, r9
    r8 = t213;

    // 0x1410f8e51: sub rsi, r8
    rsi = t214;

    // 0x1410f8e54: mov rdi, rsi
    rdi = v7618;

    // 0x1410f8e61: add rsi, rdi
    rsi = t215;

    // 0x1410f8e64: add rdx, r8
    rdx = t216;

    // 0x1410f8e67: sub r9, r8
    r9 = t217;

    // 0x1410f8e6a: imul rsi, r11
    rsi = v7630;

    // 0x1410f8e6e: add rdx, rsi
    rdx = t218;

    // 0x1410f8e71: sub r9, rsi
    r9 = t219;

    // 0x1410f8e74: mov rsi, r9
    rsi = v7666;

    // 0x1410f8e77: imul rsi, r14
    rsi = t220;

    // 0x1410f8e7b: add rsi, rdx
    rsi = t221;

    // 0x1410f8e90: add rdx, rcx
    rdx = v7699;

    // 0x1410f8e93: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v7701;

    // 0x1410f8eb4: sub rcx, rsi
    rcx = v7713;

    // 0x1410f8ec4: imul rdi, qword ptr [rbp - 0xb0]
    rdi = v7739;

    // 0x1410f8ed3: imul r9, qword ptr [rbp - 0xa8]
    r9 = t222;

    // 0x1410f8edb: sub rcx, r9
    rcx = t223;

    // 0x1410f8ee8: add r10, rcx
    r10 = t224;

    // 0x1410f8eeb: imul r10, r11
    r10 = v7775;

    // 0x1410f8eef: sub rcx, r10
    rcx = t225;

    // 0x1410f8ef2: add rcx, r8
    rcx = t226;

    // 0x1410f8ef5: imul rcx, r14
    rcx = t227;

    // 0x1410f8ef9: add rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1410f8f00: add rax, rsi
    rax = v7815;

    // 0x1410f8f06: add rax, r9
    rax = t228;

    // 0x1410f8f09: add rax, r10
    rax = t229;

    // 0x1410f8f0c: add rax, rcx
    rax = t230;

    // 0x1410f8f19: add rcx, rax
    rcx = t231;

    // 0x1410f8f1c: add rcx, r15
    rcx = t232;

    // 0x1410f8f26: pop rbp
    rbp = v2057;

    // 0x140442c78: mov rsp, r12
    rsp = v7132;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7147;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7160;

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
    r9 = v7338;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7469;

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
    rdx = v7680;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140442c88: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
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
    *(uint8_t*)0x7fff001fee97 = t247;
    *(uint8_t*)0x7fff001fee96 = t248;
    *(uint8_t*)0x7fff001fee95 = t249;
    *(uint8_t*)0x7fff001fee94 = t250;
    *(uint8_t*)0x7fff001fee93 = t251;
    *(uint8_t*)0x7fff001fee92 = t252;
    *(uint8_t*)0x7fff001fee91 = t253;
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
    *(uint8_t*)0x7fff001feecf = t254;
    *(uint8_t*)0x7fff001feece = t255;
    *(uint8_t*)0x7fff001feecd = t256;
    *(uint8_t*)0x7fff001feecc = t257;
    *(uint8_t*)0x7fff001feecb = t258;
    *(uint8_t*)0x7fff001feeca = t259;
    *(uint8_t*)0x7fff001feec9 = t260;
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
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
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
    *(uint8_t*)0x7fff001fef2f = t268;
    *(uint8_t*)0x7fff001fef2e = t269;
    *(uint8_t*)0x7fff001fef2d = t270;
    *(uint8_t*)0x7fff001fef2c = t271;
    *(uint8_t*)0x7fff001fef2b = t272;
    *(uint8_t*)0x7fff001fef2a = t273;
    *(uint8_t*)0x7fff001fef29 = t274;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t275;
    *(uint8_t*)0x7fff001fef3e = t276;
    *(uint8_t*)0x7fff001fef3d = t277;
    *(uint8_t*)0x7fff001fef3c = t278;
    *(uint8_t*)0x7fff001fef3b = t279;
    *(uint8_t*)0x7fff001fef3a = t280;
    *(uint8_t*)0x7fff001fef39 = t281;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t282;
    *(uint8_t*)0x7fff001fef46 = t283;
    *(uint8_t*)0x7fff001fef45 = t284;
    *(uint8_t*)0x7fff001fef44 = t285;
    *(uint8_t*)0x7fff001fef43 = t286;
    *(uint8_t*)0x7fff001fef42 = t287;
    *(uint8_t*)0x7fff001fef41 = t288;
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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint8_t*)0x7fff001fef97 = t296;
    *(uint8_t*)0x7fff001fef96 = t297;
    *(uint8_t*)0x7fff001fef95 = t298;
    *(uint8_t*)0x7fff001fef94 = t299;
    *(uint8_t*)0x7fff001fef93 = t300;
    *(uint8_t*)0x7fff001fef92 = t301;
    *(uint8_t*)0x7fff001fef91 = t302;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t303;
    *(uint8_t*)0x7fff001fef9e = t304;
    *(uint8_t*)0x7fff001fef9d = t305;
    *(uint8_t*)0x7fff001fef9c = t306;
    *(uint8_t*)0x7fff001fef9b = t307;
    *(uint8_t*)0x7fff001fef9a = t308;
    *(uint8_t*)0x7fff001fef99 = t309;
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
    *(uint8_t*)0x7fff001fefb7 = t310;
    *(uint8_t*)0x7fff001fefb6 = t311;
    *(uint8_t*)0x7fff001fefb5 = t312;
    *(uint8_t*)0x7fff001fefb4 = t313;
    *(uint8_t*)0x7fff001fefb3 = t314;
    *(uint8_t*)0x7fff001fefb2 = t315;
    *(uint8_t*)0x7fff001fefb1 = t316;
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

    // 0x140459f7f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f3c21b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f3c22c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe4;
    *(uint8_t*)0x7fff001fefde = 0x83;
    *(uint8_t*)0x7fff001fefdd = 0xfc;
    *(uint8_t*)0x7fff001fefdc = 0x72;
    *(uint8_t*)0x7fff001fefdb = 0x79;
    *(uint8_t*)0x7fff001fefda = 0x3;
    *(uint8_t*)0x7fff001fefd9 = 0xc5;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410f7fa7: push rbp
    *(uint8_t*)0x7fff001fee37 = t289;
    *(uint8_t*)0x7fff001fee36 = t290;
    *(uint8_t*)0x7fff001fee35 = t291;
    *(uint8_t*)0x7fff001fee34 = t292;
    *(uint8_t*)0x7fff001fee33 = t293;
    *(uint8_t*)0x7fff001fee32 = t294;
    *(uint8_t*)0x7fff001fee31 = t295;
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
    *(bytes<0>*)<sym> = 0x4aae2e2171406667;

    // 0x1410f7ffb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4aae2e2171406668;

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
    *(bytes<0>*)<sym> = 0x2f82781265de9056;

    // 0x1410f805a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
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
    *(uint8_t*)0x7fff001fedff = t324;
    *(uint8_t*)0x7fff001fedfe = t325;
    *(uint8_t*)0x7fff001fedfd = t326;
    *(uint8_t*)0x7fff001fedfc = t327;
    *(uint8_t*)0x7fff001fedfb = t328;
    *(uint8_t*)0x7fff001fedfa = t329;
    *(uint8_t*)0x7fff001fedf9 = t330;
    *(uint64_t*)0x7fff001fedf8 = v3819;

    // 0x1410f842e: cmp r11, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x1410f843b: movzx ecx, bl
    *(bytes<0>*)<sym> = t332;
    *(bytes<0>*)<sym> = t333;

    // 0x1410f843e: and r12d, ecx
    *(bytes<0>*)<sym> = t334;

    // 0x1410f8441: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t335;
    *(uint8_t*)0x7fff001fed8e = t336;
    *(uint8_t*)0x7fff001fed8d = t337;
    *(uint8_t*)0x7fff001fed8c = t338;
    *(uint8_t*)0x7fff001fed8b = t339;
    *(uint8_t*)0x7fff001fed8a = t340;
    *(uint8_t*)0x7fff001fed89 = t341;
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
    *(uint8_t*)0x7fff001fede7 = t342;
    *(uint8_t*)0x7fff001fede6 = t343;
    *(uint8_t*)0x7fff001fede5 = t344;
    *(uint8_t*)0x7fff001fede4 = t345;
    *(uint8_t*)0x7fff001fede3 = t346;
    *(uint8_t*)0x7fff001fede2 = t347;
    *(uint8_t*)0x7fff001fede1 = t348;
    *(uint64_t*)0x7fff001fede0 = v4544;

    // 0x1410f859f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t349;
    *(uint8_t*)0x7fff001fee06 = t350;
    *(uint8_t*)0x7fff001fee05 = t351;
    *(uint8_t*)0x7fff001fee04 = t352;
    *(uint8_t*)0x7fff001fee03 = t353;
    *(uint8_t*)0x7fff001fee02 = t354;
    *(uint8_t*)0x7fff001fee01 = t355;
    *(uint64_t*)0x7fff001fee00 = v4561;

    // 0x1410f85a9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t356;
    *(uint8_t*)0x7fff001fedde = t357;
    *(uint8_t*)0x7fff001feddd = t358;
    *(uint8_t*)0x7fff001feddc = t359;
    *(uint8_t*)0x7fff001feddb = t360;
    *(uint8_t*)0x7fff001fedda = t361;
    *(uint8_t*)0x7fff001fedd9 = t362;
    *(uint64_t*)0x7fff001fedd8 = v4582;

    // 0x1410f85bd: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x242c20152444f21c;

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
    *(uint8_t*)0x7fff001feda7 = 0xe4;
    *(uint8_t*)0x7fff001feda6 = 0x83;
    *(uint8_t*)0x7fff001feda5 = 0xfc;
    *(uint8_t*)0x7fff001feda4 = 0x72;
    *(uint8_t*)0x7fff001feda3 = 0x79;
    *(uint8_t*)0x7fff001feda2 = 0x3;
    *(uint8_t*)0x7fff001feda1 = 0xc5;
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
    *(uint8_t*)0x7fff001fee2f = t363;
    *(uint8_t*)0x7fff001fee2e = t364;
    *(uint8_t*)0x7fff001fee2d = t365;
    *(uint8_t*)0x7fff001fee2c = t366;
    *(uint8_t*)0x7fff001fee2b = t367;
    *(uint8_t*)0x7fff001fee2a = t368;
    *(uint8_t*)0x7fff001fee29 = t369;
    *(uint64_t*)0x7fff001fee28 = v5491;

    // 0x1410f883d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t370;
    *(uint8_t*)0x7fff001fee16 = t371;
    *(uint8_t*)0x7fff001fee15 = t372;
    *(uint8_t*)0x7fff001fee14 = t373;
    *(uint8_t*)0x7fff001fee13 = t374;
    *(uint8_t*)0x7fff001fee12 = t375;
    *(uint8_t*)0x7fff001fee11 = t376;
    *(uint64_t*)0x7fff001fee10 = v5504;

    // 0x1410f8848: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t377;
    *(uint8_t*)0x7fff001fed4e = t378;
    *(uint8_t*)0x7fff001fed4d = t379;
    *(uint8_t*)0x7fff001fed4c = t380;
    *(uint8_t*)0x7fff001fed4b = t381;
    *(uint8_t*)0x7fff001fed4a = t382;
    *(uint8_t*)0x7fff001fed49 = t383;
    *(uint64_t*)0x7fff001fed48 = v5517;

    // 0x1410f885d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t384;
    *(uint8_t*)0x7fff001fedce = t385;
    *(uint8_t*)0x7fff001fedcd = t386;
    *(uint8_t*)0x7fff001fedcc = t387;
    *(uint8_t*)0x7fff001fedcb = t388;
    *(uint8_t*)0x7fff001fedca = t389;
    *(uint8_t*)0x7fff001fedc9 = t390;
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
    *(uint8_t*)0x7fff001fed5f = 0x88;
    *(uint8_t*)0x7fff001fed5e = 0xfe;
    *(uint8_t*)0x7fff001fed5d = 0x3a;
    *(uint8_t*)0x7fff001fed5c = 0x78;
    *(uint8_t*)0x7fff001fed5b = 0x2c;
    *(uint8_t*)0x7fff001fed5a = 0xac;
    *(uint8_t*)0x7fff001fed59 = 0xb7;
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
    *(bytes<0>*)<sym> = t391;

    // 0x1410f8a22: movzx ecx, bl
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x1410f8a25: and r10d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x1410f8a66: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t395;
    *(uint8_t*)0x7fff001fede6 = t396;
    *(uint8_t*)0x7fff001fede5 = t397;
    *(uint8_t*)0x7fff001fede4 = t398;
    *(uint8_t*)0x7fff001fede3 = t399;
    *(uint8_t*)0x7fff001fede2 = t400;
    *(uint8_t*)0x7fff001fede1 = t401;
    *(uint64_t*)0x7fff001fede0 = v6147;

    // 0x1410f8ac4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6249;

    // 0x1410f8ae5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t402;
    *(uint8_t*)0x7fff001fedde = t403;
    *(uint8_t*)0x7fff001feddd = t404;
    *(uint8_t*)0x7fff001feddc = t405;
    *(uint8_t*)0x7fff001feddb = t406;
    *(uint8_t*)0x7fff001fedda = t407;
    *(uint8_t*)0x7fff001fedd9 = t408;
    *(uint64_t*)0x7fff001fedd8 = v6315;

    // 0x1410f8af9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t409;
    *(uint8_t*)0x7fff001fee0e = t410;
    *(uint8_t*)0x7fff001fee0d = t411;
    *(uint8_t*)0x7fff001fee0c = t412;
    *(uint8_t*)0x7fff001fee0b = t413;
    *(uint8_t*)0x7fff001fee0a = t414;
    *(uint8_t*)0x7fff001fee09 = t415;
    *(uint64_t*)0x7fff001fee08 = v6058;

    // 0x1410f8b04: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t416;
    *(uint8_t*)0x7fff001fed66 = t417;
    *(uint8_t*)0x7fff001fed65 = t418;
    *(uint8_t*)0x7fff001fed64 = t419;
    *(uint8_t*)0x7fff001fed63 = t420;
    *(uint8_t*)0x7fff001fed62 = t421;
    *(uint8_t*)0x7fff001fed61 = t422;
    *(uint64_t*)0x7fff001fed60 = v6377;

    // 0x1410f8b5b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t423;
    *(uint8_t*)0x7fff001fedf6 = t424;
    *(uint8_t*)0x7fff001fedf5 = t425;
    *(uint8_t*)0x7fff001fedf4 = t426;
    *(uint8_t*)0x7fff001fedf3 = t427;
    *(uint8_t*)0x7fff001fedf2 = t428;
    *(uint8_t*)0x7fff001fedf1 = t429;
    *(uint64_t*)0x7fff001fedf0 = v6489;

    // 0x1410f8b66: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t430;
    *(uint8_t*)0x7fff001fee2e = t431;
    *(uint8_t*)0x7fff001fee2d = t432;
    *(uint8_t*)0x7fff001fee2c = t433;
    *(uint8_t*)0x7fff001fee2b = t434;
    *(uint8_t*)0x7fff001fee2a = t435;
    *(uint8_t*)0x7fff001fee29 = t436;
    *(uint64_t*)0x7fff001fee28 = v6511;

    // 0x1410f8b6d: or eax, r15d
    *(bytes<0>*)<sym> = t437;

    // 0x1410f8b70: lea esi, [r14 + r15]
    *(bytes<0>*)<sym> = t437;

    // 0x1410f8b84: and edi, r11d
    *(bytes<0>*)<sym> = t438;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t439;

    // 0x1410f8ba2: or ecx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x1410f8ba6: cmp eax, edi
    *(bytes<0>*)<sym> = t440;

    // 0x1410f8bad: cmp esi, edi
    *(bytes<0>*)<sym> = t440;

    // 0x1410f8bb2: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t441;

    // 0x1410f8bb5: add r10d, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x1410f8bb8: mov r9d, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x1410f8bbe: sub r10d, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x1410f8bc1: sub r10d, eax
    *(bytes<0>*)<sym> = t445;

    // 0x1410f8bce: and ebx, r11d
    *(bytes<0>*)<sym> = t446;

    // 0x1410f8bd1: and edi, r11d
    *(bytes<0>*)<sym> = t447;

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
    *(uint8_t*)0x7fff001fee17 = t448;
    *(uint8_t*)0x7fff001fee16 = t449;
    *(uint8_t*)0x7fff001fee15 = t450;
    *(uint8_t*)0x7fff001fee14 = t451;
    *(uint8_t*)0x7fff001fee13 = t452;
    *(uint8_t*)0x7fff001fee12 = t453;
    *(uint8_t*)0x7fff001fee11 = t454;
    *(uint64_t*)0x7fff001fee10 = v6762;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    *(bytes<0>*)<sym> = t455;

    // 0x1410f8c00: or r13d, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1410f8c06: cmp r8d, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x1410f8c10: mov dword ptr [rbp - 0x84], r9d
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t457;
    *(uint32_t*)0x7fff001fedac = v6667;

    // 0x1410f8c17: add edx, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x1410f8c1d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t459;

    // 0x1410f8c27: mov r8d, r9d
    *(bytes<0>*)<sym> = t460;

    // 0x1410f8c2a: and r8d, r14d
    *(bytes<0>*)<sym> = t461;

    // 0x1410f8c2d: or r8d, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x1410f8c33: cmp edi, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t441;

    // 0x1410f8c3c: add ecx, edi
    *(bytes<0>*)<sym> = t464;

    // 0x1410f8c3e: neg ecx
    *(bytes<0>*)<sym> = t465;

    // 0x1410f8c42: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t466;

    // 0x1410f8c58: mov esi, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x1410f8c5a: and esi, edi
    *(bytes<0>*)<sym> = t468;

    // 0x1410f8c5c: or esi, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x1410f8c5f: add eax, r8d
    *(bytes<0>*)<sym> = t470;

    // 0x1410f8c64: and edi, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x1410f8c67: sub eax, r13d
    *(bytes<0>*)<sym> = t472;

    // 0x1410f8c6a: sub eax, esi
    *(bytes<0>*)<sym> = t473;

    // 0x1410f8c6c: and r11d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1410f8c81: mov ecx, r15d
    *(bytes<0>*)<sym> = t475;

    // 0x1410f8c8c: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = t476;

    // 0x1410f8cae: mov qword ptr [rax + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0xfe;
    *(uint8_t*)0x7fff001ff00d = 0x3a;
    *(uint8_t*)0x7fff001ff00c = 0x78;
    *(uint8_t*)0x7fff001ff00b = 0x2c;
    *(uint8_t*)0x7fff001ff00a = 0xac;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v7058;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t477;

    // 0x1410f8cc0: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t478;

    // 0x1410f8cd3: cmp r11d, edi
    *(bytes<0>*)<sym> = t479;

    // 0x1410f8cde: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t480;
    *(uint8_t*)0x7fff001fee46 = t481;
    *(uint8_t*)0x7fff001fee45 = t482;
    *(uint8_t*)0x7fff001fee44 = t483;
    *(uint8_t*)0x7fff001fee43 = t484;
    *(uint8_t*)0x7fff001fee42 = t485;
    *(uint8_t*)0x7fff001fee41 = t486;
    *(uint64_t*)0x7fff001fee40 = v7134;

    // 0x1410f8ce9: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
    *(uint64_t*)0x7fff001fee48 = v7147;

    // 0x1410f8cf2: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
    *(uint64_t*)0x7fff001fee70 = v7160;

    // 0x1410f8d00: add esi, r13d
    *(bytes<0>*)<sym> = t501;

    // 0x1410f8d03: neg esi
    *(bytes<0>*)<sym> = t502;

    // 0x1410f8d05: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t503;

    // 0x1410f8d15: movzx eax, bl
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x1410f8d68: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v7338;

    // 0x1410f8dc3: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
    *(uint64_t*)0x7fff001fef30 = v7469;

    // 0x1410f8e7e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
    *(uint64_t*)0x7fff001fefb0 = v7680;

    // 0x140442c7b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x140442c80;

    // 0x140442c88: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x140442c8c;

    // 0x88fe3a782cacb724: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t527;
    *(uint8_t*)0x88fe3a782cacb724 = t527;

    // 0x88fe3a782cacb726: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t528;
    *(uint8_t*)0x88fe3a782cacb724 = t528;

    // 0x88fe3a782cacb728: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t529;
    *(uint8_t*)0x88fe3a782cacb724 = t529;

    // 0x88fe3a782cacb72a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t530;
    *(uint8_t*)0x88fe3a782cacb724 = t530;

    // 0x88fe3a782cacb72c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t531;
    *(uint8_t*)0x88fe3a782cacb724 = t531;

    // 0x88fe3a782cacb72e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t532;
    *(uint8_t*)0x88fe3a782cacb724 = t532;

    // 0x88fe3a782cacb730: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t533;
    *(uint8_t*)0x88fe3a782cacb724 = t533;

    // 0x88fe3a782cacb732: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t534;
    *(uint8_t*)0x88fe3a782cacb724 = t534;

    // 0x88fe3a782cacb734: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t535;
    *(uint8_t*)0x88fe3a782cacb724 = t535;

    // 0x88fe3a782cacb736: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t536;
    *(uint8_t*)0x88fe3a782cacb724 = t536;

    // 0x88fe3a782cacb738: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t537;
    *(uint8_t*)0x88fe3a782cacb724 = t537;

    // 0x88fe3a782cacb73a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t538;
    *(uint8_t*)0x88fe3a782cacb724 = t538;

    // 0x88fe3a782cacb73c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t539;
    *(uint8_t*)0x88fe3a782cacb724 = t539;

    // 0x88fe3a782cacb73e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t540;
    *(uint8_t*)0x88fe3a782cacb724 = t540;

    // 0x88fe3a782cacb740: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t541;
    *(uint8_t*)0x88fe3a782cacb724 = t541;

    // 0x88fe3a782cacb742: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t542;
    *(uint8_t*)0x88fe3a782cacb724 = t542;

    // 0x88fe3a782cacb744: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t543;
    *(uint8_t*)0x88fe3a782cacb724 = t543;

    // 0x88fe3a782cacb746: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t544;
    *(uint8_t*)0x88fe3a782cacb724 = t544;

    // 0x88fe3a782cacb748: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t545;
    *(uint8_t*)0x88fe3a782cacb724 = t545;

    // 0x88fe3a782cacb74a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t546;
    *(uint8_t*)0x88fe3a782cacb724 = t546;

    // 0x88fe3a782cacb74c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t547;
    *(uint8_t*)0x88fe3a782cacb724 = t547;

    // 0x88fe3a782cacb74e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t548;
    *(uint8_t*)0x88fe3a782cacb724 = t548;

    // 0x88fe3a782cacb750: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t549;
    *(uint8_t*)0x88fe3a782cacb724 = t549;

    // 0x88fe3a782cacb752: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t550;
    *(uint8_t*)0x88fe3a782cacb724 = t550;

    // 0x88fe3a782cacb754: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t551;
    *(uint8_t*)0x88fe3a782cacb724 = t551;

    // 0x88fe3a782cacb756: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t552;
    *(uint8_t*)0x88fe3a782cacb724 = t552;

    // 0x88fe3a782cacb758: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t553;
    *(uint8_t*)0x88fe3a782cacb724 = t553;

    // 0x88fe3a782cacb75a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t554;
    *(uint8_t*)0x88fe3a782cacb724 = t554;

    // 0x88fe3a782cacb75c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t555;
    *(uint8_t*)0x88fe3a782cacb724 = t555;

    // 0x88fe3a782cacb75e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t556;
    *(uint8_t*)0x88fe3a782cacb724 = t556;

    // 0x88fe3a782cacb760: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t557;
    *(uint8_t*)0x88fe3a782cacb724 = t557;

    // 0x88fe3a782cacb762: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t558;
    *(uint8_t*)0x88fe3a782cacb724 = t558;

    // 0x88fe3a782cacb764: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t559;
    *(uint8_t*)0x88fe3a782cacb724 = t559;

    // 0x88fe3a782cacb766: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t560;
    *(uint8_t*)0x88fe3a782cacb724 = t560;

    // 0x88fe3a782cacb768: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t561;
    *(uint8_t*)0x88fe3a782cacb724 = t561;

    // 0x88fe3a782cacb76a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t562;
    *(uint8_t*)0x88fe3a782cacb724 = t562;

    // 0x88fe3a782cacb76c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t563;
    *(uint8_t*)0x88fe3a782cacb724 = t563;

    // 0x88fe3a782cacb76e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t564;
    *(uint8_t*)0x88fe3a782cacb724 = t564;

    // 0x88fe3a782cacb770: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t565;
    *(uint8_t*)0x88fe3a782cacb724 = t565;

    // 0x88fe3a782cacb772: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t566;
    *(uint8_t*)0x88fe3a782cacb724 = t566;

    // 0x88fe3a782cacb774: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t567;
    *(uint8_t*)0x88fe3a782cacb724 = t567;

    // 0x88fe3a782cacb776: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t568;
    *(uint8_t*)0x88fe3a782cacb724 = t568;

    // 0x88fe3a782cacb778: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t569;
    *(uint8_t*)0x88fe3a782cacb724 = t569;
```

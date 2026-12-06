# Devirtualized pseudocode — chain driver_140417095

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140417095` |
| seed | `0xaf374a8468cb5ee0` |
| insns_emulated | `3709` |
| expected_insns | `1004` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 978 |
| raw mem_writes | 6369 |
| stmts after lifting | 2219 |
| constant-only writes before fold | 1206 |
| constant-only writes after fold  | 1206 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 659 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a70
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3617)
    t2 = zext<?>(v3622)
    t3 = (v3630 >> 0x15)
    t4 = concat(0x0, ((v3648 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3656)
    t6 = (v3665 << 0x15)
    t7 = (v3623 | v3667)
    t8 = (v3681 >> 0x2a)
    t9 = concat(0x0, ((v3713 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3717)
   t11 = zext<?>(v3725)
   t12 = zext<?>(v3734)
   t13 = (v3726 << 0x2a)
   t14 = (v3674 & v3414)
   t15 = (v3749 | v3742)
   t16 = (v3763 >> 0x3f)
   t17 = concat(0x0, ((v3777 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((v3648 == 1) ? 0x1 : 0x0) & ((v3777 == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, ((((v3648 == 1) ? 0x1 : 0x0) & ((v3777 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3765)))
   t20 = zext<?>(v3796)
   t21 = (v3797 << 0x3f)
   t22 = ((extract<0:0>((v3756 >> 0x3f)) == 0) ? v3756 : (v3756 & (v3756 - 0x8000000000000000)))
   t23 = (v3807 - v3597)
   t24 = (v3811 + v3799)
   t25 = (v3850 - v3880)
   t26 = (v4002 - v3880)
   t27 = (v4026 + v3995)
   t28 = (v4034 - v3989)
   t29 = (v4050 + v4042)
   t30 = (v3989 + v3880)
   t31 = (v5730 ^ v5726)
   t32 = (v5732 * v5726)
   t33 = (v5743 >> 0x3c)
   t34 = (v5752 >> 0x20)
   t35 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
   t36 = (v5761 ^ v5739)
   t37 = (v5778 * v5726)
   t38 = (v5791 ^ v5789)
   t39 = (v5793 * v5789)
   t40 = (v5804 >> 0x3c)
   t41 = (v5813 >> 0x20)
   t42 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
   t43 = (v5822 ^ v5800)
   t44 = (v5829 * v5789)
   t45 = (v5785 ^ v5836)
   t46 = (v5849 ^ v5847)
   t47 = (v5851 * v5847)
   t48 = (v5862 >> 0x3c)
   t49 = (v5871 >> 0x20)
   t50 = (v5873 >> (zext<64>(extract<7:0>(v5864)) & 0x3f))
   t51 = (v5887 ^ v5840)
   t52 = (v5880 ^ v5858)
   t53 = (v5896 * v5847)
   t54 = (v5903 ^ v5836)
   t55 = (v5914 ^ v5907)
   t56 = (v5916 | v5889)
   t57 = (v5932 ^ v5930)
   t58 = (v5934 * v5930)
   t59 = (v5945 >> 0x3c)
   t60 = (v5954 >> 0x20)
   t61 = (v5956 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
   t62 = (v5963 ^ v5941)
   t63 = (v5970 * v5930)
   t64 = (v5977 ^ v5836)
   t65 = (v5988 ^ v5981)
   t66 = (v5990 | v5923)
   t67 = concat(0x0, ((v6043 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v6049)
   t69 = (v6059 ^ v6057)
   t70 = (v6061 * v6057)
   t71 = (v6072 >> 0x3c)
   t72 = (v6081 >> 0x20)
   t73 = (v6083 >> (zext<64>(extract<7:0>(v6074)) & 0x3f))
   t74 = (v6090 ^ v6068)
   t75 = (v6097 * v6057)
   t76 = (v6104 ^ v5836)
   t77 = (v6126 - v5336)
   t78 = (v6128 - v5599)
   t79 = (v6144 - v6034)
   t80 = (v6152 + v6186)
   t81 = (v6188 * v6050)
   t82 = (v6178 + v6196)
   t83 = (v6219 - v6221)
   t84 = concat(extract<63:8>(v6200), 0x0)
   t85 = concat(extract<63:8>(v6200), 0x54)
   t86 = (v6256 * v6249)
   t87 = (v6258 + v6221)
   t88 = (v6294 - v6296)
   t89 = (v6296 + v6326)
   t90 = (v6334 - v6341)
   t91 = (v6357 + v6349)
   t92 = (v6326 + v6367)
   t93 = -(v6341)
   t94 = (v6407 - v6367)
   t95 = (v6367 + v6341)
   t96 = -(v6371)
   t97 = (v6453 - v6480)
   t98 = (v6461 + v6480)
   t99 = (v6484 * v6050)
  t100 = (v6492 + v6511)
  t101 = (v6050 | v6032)
  t102 = (v6535 * v6527)
  t103 = (v6542 + v6525)
  t104 = (v6569 * v6262)
  t105 = zext<?>(v6604)
  t106 = zext<?>(v6612)
  t107 = zext<?>(v6636)
  t108 = (v6669 >> 0x15)
  t109 = zext<?>(v6678)
  t110 = zext<?>(v6681)
  t111 = concat(0x0, (((~(v6698) & ~(v6702)) == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, (((~(v6715) & ~(v6719)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6730)
  t114 = zext<?>(v6739)
  t115 = zext<?>(v6744)
  t116 = zext<?>(v6753)
  t117 = (v6754 << 0x15)
  t118 = zext<?>(v6780)
  t119 = zext<?>(v6788)
  t120 = (v6821 >> 0x2a)
  t121 = zext<?>(v6830)
  t122 = zext<?>(v6833)
  t123 = concat(0x0, (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6865)
  t125 = concat(0x0, ((v6886 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6890)
  t127 = zext<?>(v6893)
  t128 = zext<?>(v6901)
  t129 = concat(0x0, (((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v6943)
  t131 = zext<?>(v6946)
  t132 = zext<?>(v6955)
  t133 = concat(0x0, ((v6976 == 1) ? 0x1 : 0x0))
  t134 = (v6771 & v6980)
  t135 = zext<?>(v6989)
  t136 = zext<?>(v6992)
  t137 = zext<?>(v7000)
  t138 = zext<?>(v7008)
  t139 = zext<?>(v7021)
  t140 = zext<?>(v7029)
  t141 = zext<?>(v7038)
  t142 = zext<?>(v7047)
  t143 = (v7039 << 0x2a)
  t144 = (v6982 | v7062)
  t145 = (v6602 >> 0x3f)
  t146 = zext<?>(v7092)
  t147 = concat(extract<63:8>(v7093), extract<7:0>(v7085))
  t148 = concat(extract<63:8>(v7102), (extract<7:0>(v7102) ^ extract<7:0>(v7085)))
  t149 = concat(0x0, (((~(v7118) & ~(v7122)) == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, (((v6886 == 1) ? 0x1 : 0x0) & v6862))
  t151 = concat(0x0, ((((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0) | (((v6886 == 1) ? 0x1 : 0x0) & v6862)))
  t152 = zext<?>(v7140)
  t153 = concat(extract<63:8>(v7093), ((v7154 == 1) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v7093), (((v7154 == 1) ? 0x1 : 0x0) & ((((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0) | (((v6886 == 1) ? 0x1 : 0x0) & v6862))))
  t155 = concat(extract<63:8>(v7093), ((((v7154 == 1) ? 0x1 : 0x0) & ((((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0) | (((v6886 == 1) ? 0x1 : 0x0) & v6862))) | (((~(v7118) & ~(v7122)) == 1) ? 0x1 : 0x0)))
  t156 = concat(extract<63:8>(v7093), (((((v7154 == 1) ? 0x1 : 0x0) & ((((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0) | (((v6886 == 1) ? 0x1 : 0x0) & v6862))) | (((~(v7118) & ~(v7122)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7102) ^ extract<7:0>(v7085))))
  t157 = concat(extract<63:8>(v7239), (((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v6976 == 1) ? 0x1 : 0x0) & v6727))
  t159 = concat(0x0, ((((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0) | (((v6976 == 1) ? 0x1 : 0x0) & v6727)))
  t160 = zext<?>(v7268)
  t161 = zext<?>(v7277)
  t162 = concat(extract<63:8>(v7278), ((v7291 == 1) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v7278), (((v7291 == 1) ? 0x1 : 0x0) & ((((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0) | (((v6976 == 1) ? 0x1 : 0x0) & v6727))))
  t164 = concat(extract<63:8>(v7278), ((((v7291 == 1) ? 0x1 : 0x0) & ((((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0) | (((v6976 == 1) ? 0x1 : 0x0) & v6727))) | (((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v7278), (((((v7291 == 1) ? 0x1 : 0x0) & ((((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0) | (((v6976 == 1) ? 0x1 : 0x0) & v6727))) | (((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0)) ^ (((((v7154 == 1) ? 0x1 : 0x0) & ((((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0) | (((v6886 == 1) ? 0x1 : 0x0) & v6862))) | (((~(v7118) & ~(v7122)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7102) ^ extract<7:0>(v7085)))))
  t166 = zext<?>(v7317)
  t167 = (v7318 << 0x3f)
  t168 = ((extract<0:0>((v7069 >> 0x3f)) == 0) ? v7069 : (v7069 & (v7069 - 0x8000000000000000)))
  t169 = (v7328 | v7320)
  t170 = (v7337 - v7330)
  t171 = (v7339 * v6249)
  t172 = (v7347 + v7330)
  t173 = (v7487 * v7495)
  t174 = (v7497 + v7479)
  t175 = (v7531 - v7529)
  t176 = -(v7529)
  t177 = (v7573 + v7597)
  t178 = (v7589 - v7597)
  t179 = (v7609 * v7495)
  t180 = (v7617 + v7601)
  t181 = (v7656 + v7664)
  t182 = (v7666 * v7495)
  t183 = (v7684 + v7692)
  t184 = (v7817 * v7495)
  t185 = (v7869 + v7825)
  t186 = (v7885 + v7877)
  t187 = (v7887 + v7189)
  t188 = (v8069 * v8067)
  t189 = (v8075 >> 0x20)
  t190 = (v8084 >> 0x3c)
  t191 = (v8077 >> (zext<64>(extract<7:0>(v8086)) & 0x3f))
  t192 = (v8093 ^ v8071)
  t193 = (v8102 * v8067)
  t194 = (v8109 ^ v8063)
  t195 = (v8065 << 0x30)
  t196 = (v8120 | v7959)
  t197 = (v8134 * v8113)
  t198 = -(v8136)
  t199 = (v8152 * v8113)
  t200 = (v8158 ^ v8063)
  t201 = (v8160 ^ v8154)
  t202 = (v8174 * v8113)
  t203 = (v8180 - v8176)
  t204 = extract<63:56>(v2048)
  t205 = extract<55:48>(v2048)
  t206 = extract<47:40>(v2048)
  t207 = extract<39:32>(v2048)
  t208 = extract<31:24>(v2048)
  t209 = extract<23:16>(v2048)
  t210 = extract<15:8>(v2048)
  t211 = extract<63:56>(v2050)
  t212 = extract<55:48>(v2050)
  t213 = extract<47:40>(v2050)
  t214 = extract<39:32>(v2050)
  t215 = extract<31:24>(v2050)
  t216 = extract<23:16>(v2050)
  t217 = extract<15:8>(v2050)
  t218 = extract<63:56>(v2054)
  t219 = extract<55:48>(v2054)
  t220 = extract<47:40>(v2054)
  t221 = extract<39:32>(v2054)
  t222 = extract<31:24>(v2054)
  t223 = extract<23:16>(v2054)
  t224 = extract<15:8>(v2054)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2051)
  t240 = extract<55:48>(v2051)
  t241 = extract<47:40>(v2051)
  t242 = extract<39:32>(v2051)
  t243 = extract<31:24>(v2051)
  t244 = extract<23:16>(v2051)
  t245 = extract<15:8>(v2051)
  t246 = extract<63:56>(v2053)
  t247 = extract<55:48>(v2053)
  t248 = extract<47:40>(v2053)
  t249 = extract<39:32>(v2053)
  t250 = extract<31:24>(v2053)
  t251 = extract<23:16>(v2053)
  t252 = extract<15:8>(v2053)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v2403)
  t268 = extract<55:48>(v2403)
  t269 = extract<47:40>(v2403)
  t270 = extract<39:32>(v2403)
  t271 = extract<31:24>(v2403)
  t272 = extract<23:16>(v2403)
  t273 = extract<15:8>(v2403)
  t274 = extract<63:56>(v2059)
  t275 = extract<55:48>(v2059)
  t276 = extract<47:40>(v2059)
  t277 = extract<39:32>(v2059)
  t278 = extract<31:24>(v2059)
  t279 = extract<23:16>(v2059)
  t280 = extract<15:8>(v2059)
  t281 = extract<63:56>(v2049)
  t282 = extract<55:48>(v2049)
  t283 = extract<47:40>(v2049)
  t284 = extract<39:32>(v2049)
  t285 = extract<31:24>(v2049)
  t286 = extract<23:16>(v2049)
  t287 = extract<15:8>(v2049)
  t288 = extract<31:0>((v3530 + v3615))
  t289 = (v3617 & 0x1fffff)
  t290 = (v3622 - 0x598)
  t291 = (extract<31:0>(v3632) + extract<31:0>(v3654))
  t292 = extract<63:56>(v3530)
  t293 = extract<55:48>(v3530)
  t294 = extract<47:40>(v3530)
  t295 = extract<39:32>(v3530)
  t296 = extract<31:24>(v3530)
  t297 = extract<23:16>(v3530)
  t298 = extract<15:8>(v3530)
  t299 = (v3656 & 0x1fffff)
  t300 = (extract<31:0>(v3715) & extract<31:0>(v3654))
  t301 = (v3717 + extract<31:0>(v3694))
  t302 = (v3656 | v3725)
  t303 = (v3734 & 0x1fffff)
  t304 = ((((v3648 == 1) ? 0x1 : 0x0) & ((v3777 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3765))
  t305 = zext<?>(v3795)
  t306 = extract<63:56>(v3880)
  t307 = extract<55:48>(v3880)
  t308 = extract<47:40>(v3880)
  t309 = extract<39:32>(v3880)
  t310 = extract<31:24>(v3880)
  t311 = extract<23:16>(v3880)
  t312 = extract<15:8>(v3880)
  t313 = extract<63:56>(v4073)
  t314 = extract<55:48>(v4073)
  t315 = extract<47:40>(v4073)
  t316 = extract<39:32>(v4073)
  t317 = extract<31:24>(v4073)
  t318 = extract<23:16>(v4073)
  t319 = extract<15:8>(v4073)
  t320 = extract<63:56>(v4086)
  t321 = extract<55:48>(v4086)
  t322 = extract<47:40>(v4086)
  t323 = extract<39:32>(v4086)
  t324 = extract<31:24>(v4086)
  t325 = extract<23:16>(v4086)
  t326 = extract<15:8>(v4086)
  t327 = extract<63:56>(v4114)
  t328 = extract<55:48>(v4114)
  t329 = extract<47:40>(v4114)
  t330 = extract<39:32>(v4114)
  t331 = extract<31:24>(v4114)
  t332 = extract<23:16>(v4114)
  t333 = extract<15:8>(v4114)
  t334 = extract<63:56>(v4127)
  t335 = extract<55:48>(v4127)
  t336 = extract<47:40>(v4127)
  t337 = extract<39:32>(v4127)
  t338 = extract<31:24>(v4127)
  t339 = extract<23:16>(v4127)
  t340 = extract<15:8>(v4127)
  t341 = extract<63:56>(v4140)
  t342 = extract<55:48>(v4140)
  t343 = extract<47:40>(v4140)
  t344 = extract<39:32>(v4140)
  t345 = extract<31:24>(v4140)
  t346 = extract<23:16>(v4140)
  t347 = extract<15:8>(v4140)
  t348 = extract<63:56>(v4153)
  t349 = extract<55:48>(v4153)
  t350 = extract<47:40>(v4153)
  t351 = extract<39:32>(v4153)
  t352 = extract<31:24>(v4153)
  t353 = extract<23:16>(v4153)
  t354 = extract<15:8>(v4153)
  t355 = (extract<31:0>(v6047) & 0x1)
  t356 = extract<63:56>(v6108)
  t357 = extract<55:48>(v6108)
  t358 = extract<47:40>(v6108)
  t359 = extract<39:32>(v6108)
  t360 = extract<31:24>(v6108)
  t361 = extract<23:16>(v6108)
  t362 = extract<15:8>(v6108)
  t363 = extract<63:56>(v6200)
  t364 = extract<55:48>(v6200)
  t365 = extract<47:40>(v6200)
  t366 = extract<39:32>(v6200)
  t367 = extract<31:24>(v6200)
  t368 = extract<23:16>(v6200)
  t369 = extract<15:8>(v6200)
  t370 = extract<63:56>(v6249)
  t371 = extract<55:48>(v6249)
  t372 = extract<47:40>(v6249)
  t373 = extract<39:32>(v6249)
  t374 = extract<31:24>(v6049)
  t375 = extract<23:16>(v6049)
  t376 = extract<15:8>(v6049)
  t377 = extract<63:56>(v6275)
  t378 = extract<55:48>(v6275)
  t379 = extract<47:40>(v6275)
  t380 = extract<39:32>(v6275)
  t381 = extract<31:24>(v6275)
  t382 = extract<23:16>(v6275)
  t383 = extract<15:8>(v6275)
  t384 = extract<63:56>(v6050)
  t385 = extract<55:48>(v6050)
  t386 = extract<47:40>(v6050)
  t387 = extract<39:32>(v6050)
  t388 = extract<63:56>(v6546)
  t389 = extract<55:48>(v6546)
  t390 = extract<47:40>(v6546)
  t391 = extract<39:32>(v6546)
  t392 = extract<31:24>(v6546)
  t393 = extract<23:16>(v6546)
  t394 = extract<15:8>(v6546)
  t395 = extract<63:56>(v6581)
  t396 = extract<55:48>(v6581)
  t397 = extract<47:40>(v6581)
  t398 = extract<39:32>(v6581)
  t399 = extract<31:24>(v6581)
  t400 = extract<23:16>(v6581)
  t401 = extract<15:8>(v6581)
  t402 = extract<31:0>(v6602)
  t403 = (v6612 & 0x1fffff)
  t404 = extract<31:0>(v6671)
  t405 = -(v6636)
  t406 = extract<31:0>(v6721)
  t407 = (v6678 + extract<31:0>(v6704))
  t408 = extract<31:0>(v6704)
  t409 = (v6730 - v6681)
  t410 = (v6744 - extract<31:0>(v6721))
  t411 = (v6730 & 0x1fffff)
  t412 = (v6753 & 0x1fffff)
  t413 = extract<31:0>(v6823)
  t414 = -(v6780)
  t415 = (extract<31:0>(v6671) + v6739)
  t416 = (v6865 & 0x1fffff)
  t417 = extract<31:0>(v6888)
  t418 = (v6890 & v6739)
  t419 = (v6893 | extract<31:0>(v6856))
  t420 = (v6788 - v6780)
  t421 = (v6681 + v6943)
  t422 = -(v6946)
  t423 = (v6955 & 0x1fffff)
  t424 = extract<31:0>(v6978)
  t425 = (v6989 & v6943)
  t426 = (v6992 | extract<31:0>(v6924))
  t427 = (v6830 + v6901)
  t428 = (v7008 & 0x1fffff)
  t429 = (v7008 - v6833)
  t430 = (v7029 - v7000)
  t431 = (0x1fffff & v7038)
  t432 = extract<31:24>(v7047)
  t433 = extract<23:16>(v7047)
  t434 = extract<15:8>(v7047)
  t435 = extract<31:0>(v7085)
  t436 = -(v7021)
  t437 = (v6901 + extract<31:0>(v6823))
  t438 = (v7140 & 0x1fffff)
  t439 = (v7047 - v7021)
  t440 = extract<63:56>(v7189)
  t441 = extract<55:48>(v7189)
  t442 = extract<47:40>(v7189)
  t443 = extract<39:32>(v7189)
  t444 = extract<31:24>(v7189)
  t445 = extract<23:16>(v7189)
  t446 = extract<15:8>(v7189)
  t447 = extract<63:56>(v6515)
  t448 = extract<55:48>(v6515)
  t449 = extract<47:40>(v6515)
  t450 = extract<39:32>(v6515)
  t451 = extract<31:24>(v6515)
  t452 = extract<23:16>(v6515)
  t453 = extract<15:8>(v6515)
  t454 = extract<63:56>(v7213)
  t455 = extract<55:48>(v7213)
  t456 = extract<47:40>(v7213)
  t457 = extract<39:32>(v7213)
  t458 = extract<31:24>(v7213)
  t459 = extract<23:16>(v7213)
  t460 = extract<15:8>(v7213)
  t461 = extract<63:56>(v7226)
  t462 = extract<55:48>(v7226)
  t463 = extract<47:40>(v7226)
  t464 = extract<39:32>(v7226)
  t465 = extract<31:24>(v7226)
  t466 = extract<23:16>(v7226)
  t467 = extract<15:8>(v7226)
  t468 = extract<63:56>(v7239)
  t469 = extract<55:48>(v7239)
  t470 = extract<47:40>(v7239)
  t471 = extract<39:32>(v7239)
  t472 = extract<31:24>(v7239)
  t473 = extract<23:16>(v7239)
  t474 = extract<15:8>(v7239)
  t475 = (v7000 + v6833)
  t476 = -(v7268)
  t477 = (v7277 & 0x1fffff)
  t478 = (((((v7291 == 1) ? 0x1 : 0x0) & ((((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0) | (((v6976 == 1) ? 0x1 : 0x0) & v6727))) | (((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0)) ^ (((((v7154 == 1) ? 0x1 : 0x0) & ((((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0) | (((v6886 == 1) ? 0x1 : 0x0) & v6862))) | (((~(v7118) & ~(v7122)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7102) ^ extract<7:0>(v7085))))
  t479 = zext<?>(v7316)
  t480 = extract<63:56>(v7351)
  t481 = extract<55:48>(v7351)
  t482 = extract<47:40>(v7351)
  t483 = extract<39:32>(v7351)
  t484 = extract<31:24>(v7351)
  t485 = extract<23:16>(v7351)
  t486 = extract<15:8>(v7351)
  t487 = extract<63:56>(v7501)
  t488 = extract<55:48>(v7501)
  t489 = extract<47:40>(v7501)
  t490 = extract<39:32>(v7501)
  t491 = extract<31:24>(v7501)
  t492 = extract<23:16>(v7501)
  t493 = extract<15:8>(v7501)
  t494 = extract<63:56>(v7621)
  t495 = extract<55:48>(v7621)
  t496 = extract<47:40>(v7621)
  t497 = extract<39:32>(v7621)
  t498 = extract<31:24>(v7621)
  t499 = extract<23:16>(v7621)
  t500 = extract<15:8>(v7621)
  t501 = extract<63:56>(v7696)
  t502 = extract<55:48>(v7696)
  t503 = extract<47:40>(v7696)
  t504 = extract<39:32>(v7696)
  t505 = extract<31:24>(v7696)
  t506 = extract<23:16>(v7696)
  t507 = extract<15:8>(v7696)
  t508 = extract<63:56>(v7941)
  t509 = extract<55:48>(v7941)
  t510 = extract<47:40>(v7941)
  t511 = extract<39:32>(v7941)
  t512 = extract<31:24>(v7941)
  t513 = extract<23:16>(v7941)
  t514 = extract<15:8>(v7941)
  t515 = extract<63:56>(v7949)
  t516 = extract<55:48>(v7949)
  t517 = extract<47:40>(v7949)
  t518 = extract<39:32>(v7949)
  t519 = extract<31:24>(v7949)
  t520 = extract<23:16>(v7949)
  t521 = extract<15:8>(v7949)
  t522 = extract<63:56>(v7981)
  t523 = extract<55:48>(v7981)
  t524 = extract<47:40>(v7981)
  t525 = extract<39:32>(v7981)
  t526 = extract<31:24>(v7981)
  t527 = extract<23:16>(v7981)
  t528 = extract<15:8>(v7981)
  t529 = extract<63:56>(v7979)
  t530 = extract<55:48>(v7979)
  t531 = extract<47:40>(v7979)
  t532 = extract<39:32>(v7979)
  t533 = extract<31:24>(v7979)
  t534 = extract<23:16>(v7979)
  t535 = extract<15:8>(v7979)
  t536 = extract<7:0>(v8127)
  t537 = (0x2 * extract<7:0>(v8127))
  t538 = (0x3 * extract<7:0>(v8127))
  t539 = (0x4 * extract<7:0>(v8127))
  t540 = (0x5 * extract<7:0>(v8127))
  t541 = (0x6 * extract<7:0>(v8127))
  t542 = (0x7 * extract<7:0>(v8127))
  t543 = (0x8 * extract<7:0>(v8127))
  t544 = (0x9 * extract<7:0>(v8127))
  t545 = (0xa * extract<7:0>(v8127))
  t546 = (0xb * extract<7:0>(v8127))
  t547 = (0xc * extract<7:0>(v8127))
  t548 = (0xd * extract<7:0>(v8127))
  t549 = (0xe * extract<7:0>(v8127))
  t550 = (0xf * extract<7:0>(v8127))
  t551 = (0x10 * extract<7:0>(v8127))
  t552 = (0x11 * extract<7:0>(v8127))
  t553 = (0x12 * extract<7:0>(v8127))
  t554 = (0x13 * extract<7:0>(v8127))
  t555 = (0x14 * extract<7:0>(v8127))
  t556 = (0x15 * extract<7:0>(v8127))
  t557 = (0x16 * extract<7:0>(v8127))
  t558 = (0x17 * extract<7:0>(v8127))
  t559 = (0x18 * extract<7:0>(v8127))
  t560 = (0x19 * extract<7:0>(v8127))
  t561 = (0x1a * extract<7:0>(v8127))
  t562 = (0x1b * extract<7:0>(v8127))
  t563 = (0x1c * extract<7:0>(v8127))
  t564 = (0x1d * extract<7:0>(v8127))
  t565 = (0x1e * extract<7:0>(v8127))
  t566 = (0x1f * extract<7:0>(v8127))
  t567 = (0x20 * extract<7:0>(v8127))
  t568 = (0x21 * extract<7:0>(v8127))
  t569 = (0x22 * extract<7:0>(v8127))
  t570 = (0x23 * extract<7:0>(v8127))
  t571 = (0x24 * extract<7:0>(v8127))
  t572 = (0x25 * extract<7:0>(v8127))
  t573 = (0x26 * extract<7:0>(v8127))
  t574 = (0x27 * extract<7:0>(v8127))
  t575 = (0x28 * extract<7:0>(v8127))
  t576 = (0x29 * extract<7:0>(v8127))
  t577 = (0x2a * extract<7:0>(v8127))
  t578 = (0x2b * extract<7:0>(v8127))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ff275c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408ca9dc: mov rbp, rsp
    rbp = v2770;

    // 0x1408ca9e6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1408ca9ee: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1408caa29: mov rcx, rsi
    rcx = v2792;

    // 0x1408caa3a: mov rbx, rsi
    rbx = v2792;

    // 0x1408caa4b: mov rdi, r11
    rdi = v2893;

    // 0x1408caa59: mov rdx, r8
    rdx = v2906;

    // 0x1408caa60: add rdx, r9
    rdx = v2862;

    // 0x1408caa6d: mov r9, rdx
    r9 = v2919;

    // 0x1408caa73: add rdx, rdi
    rdx = v2899;

    // 0x1408caab0: mov r10, rdx
    r10 = v2938;

    // 0x1408cab29: mov r11, rax
    r11 = v2946;

    // 0x1408cabb5: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2794;

    // 0x1408cabea: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x1408cabf1: mov r8, qword ptr [r13 + 0x88]
    r8 = v2058;

    // 0x1408cac12: btr r15, 0x3f
    r15 = v3423;

    // 0x1408cac28: mov rax, r15
    rax = v3579;

    // 0x1408cac2e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2838;

    // 0x1408cac32: imul rax, r10
    rax = v3601;

    // 0x1408cac3b: lea ecx, [r8 + rdi]
    rcx = t1;

    // 0x1408cac44: and ecx, esi
    rcx = t2;

    // 0x1408cac46: mov rsi, r8
    rsi = v3530;

    // 0x1408cac49: shr rsi, 0x15
    rsi = t3;

    // 0x1408cac51: setb dl
    rdx = t4;

    // 0x1408cac54: add esi, edx
    rsi = t5;

    // 0x1408cac56: mov rdi, rsi
    rdi = v3657;

    // 0x1408cac59: shl rdi, 0x15
    rdi = t6;

    // 0x1408cac5d: or rcx, rdi
    rcx = t7;

    // 0x1408cac60: mov rdi, r8
    rdi = v3530;

    // 0x1408cac67: shr rdi, 0x2a
    rdi = t8;

    // 0x1408cac74: sete r9b
    r9 = t9;

    // 0x1408cac78: and r9d, edx
    r9 = t10;

    // 0x1408cac7b: add r9d, edi
    r9 = t11;

    // 0x1408cac7e: or esi, r9d
    rsi = t12;

    // 0x1408cac81: shl r9, 0x2a
    r9 = t13;

    // 0x1408cac85: and rcx, r14
    rcx = t14;

    // 0x1408cac88: or rcx, r9
    rcx = t15;

    // 0x1408cac8b: mov rdi, r8
    rdi = v3530;

    // 0x1408cac8e: shr rdi, 0x3f
    rdi = t16;

    // 0x1408cac98: sete bl
    rbx = t17;

    // 0x1408cac9b: and dl, bl
    rdx = t18;

    // 0x1408cac9d: xor dl, dil
    rdx = t19;

    // 0x1408caca0: movzx edx, dl
    rdx = t20;

    // 0x1408caca3: shl rdx, 0x3f
    rdx = t21;

    // 0x1408caca7: btr rcx, 0x3f
    rcx = t22;

    // 0x1408cacac: mov r8, r11
    r8 = v3597;

    // 0x1408cacaf: sub rcx, r11
    rcx = t23;

    // 0x1408cacb2: add rcx, rdx
    rcx = t24;

    // 0x1408cacbf: mov r11, r12
    r11 = v3446;

    // 0x1408cacc5: mov r14, qword ptr [r13 + 0xc0]
    r14 = v2390;

    // 0x1408caccc: mov rsi, r14
    rsi = v3838;

    // 0x1408cacd2: mov rdi, r8
    rdi = v3809;

    // 0x1408cace5: mov r9, r10
    r9 = v3609;

    // 0x1408cace8: imul rcx, r10
    rcx = v3819;

    // 0x1408cacec: imul rdx, r10
    rdx = v3862;

    // 0x1408cacf0: mov r12, qword ptr [r13 + 0x50]
    r12 = v2054;

    // 0x1408cacf4: sub rdi, r12
    rdi = t25;

    // 0x1408cad1c: mov rsi, r8
    rsi = v3921;

    // 0x1408cad48: mov r8, r11
    r8 = v3829;

    // 0x1408cad55: imul r10, rdi
    r10 = v3882;

    // 0x1408cad66: mov r11, r14
    r11 = v3838;

    // 0x1408cad77: sub r11, r12
    r11 = t26;

    // 0x1408cad7a: add r11, rdi
    r11 = t27;

    // 0x1408cad7d: sub r11, r10
    r11 = t28;

    // 0x1408cad8a: add rbx, r11
    rbx = t29;

    // 0x1408cad8d: mov rdi, qword ptr [r13]
    rdi = v2710;

    // 0x1408cad98: mov rsi, qword ptr [r13 + 8]
    rsi = v2048;

    // 0x1408cada0: mov rsi, qword ptr [r13 + 0x30]
    rsi = v2050;

    // 0x1408cadb0: mov rdi, qword ptr [r13 + 0xa8]
    rdi = v2315;

    // 0x1408cadb7: mov r11, qword ptr [r13 + 0xe8]
    r11 = v2051;

    // 0x1408cadc5: mov rsi, qword ptr [r13 + 0x150]
    rsi = v2403;

    // 0x1408cadd0: mov rsi, qword ptr [r13 + 0x158]
    rsi = v2059;

    // 0x1408cadde: mov r11, qword ptr [r13 + 0x170]
    r11 = v2049;

    // 0x1408cae0b: add r10, r12
    r10 = t30;

    // 0x1408cae0e: imul rbx, r9
    rbx = v4052;

    // 0x1408cae36: imul rcx, r15
    rcx = v4248;

    // 0x1408cae70: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3921;

    // 0x1408cae74: imul rdx, rdi
    rdx = v4287;

    // 0x1408cae8f: mov rsi, rcx
    rsi = v4363;

    // 0x1408caeac: sub r14, r10
    r14 = v3838;

    // 0x1408caec2: imul rcx, rdi
    rcx = v4400;

    // 0x1408caed6: add rcx, r10
    rcx = v4425;

    // 0x1408caed9: mov r15, r10
    r15 = v4219;

    // 0x1408caedc: imul rax, r9
    rax = v4439;

    // 0x1408caef4: mov r13, qword ptr [rbp - 0x10]
    r13 = v4099;

    // 0x1408caef8: mov rdx, r13
    rdx = v4482;

    // 0x1408caf02: mov rcx, rdx
    rcx = v4493;

    // 0x1408caf09: mov rdi, rdx
    rdi = v4493;

    // 0x1408caf20: mov r11, r13
    r11 = v4482;

    // 0x1408caf2a: mov rcx, r11
    rcx = v4540;

    // 0x1408caf31: mov rdx, r11
    rdx = v4540;

    // 0x1408caf53: mov r11, r13
    r11 = v4482;

    // 0x1408caf5d: mov rcx, r11
    rcx = v4602;

    // 0x1408caf64: mov rbx, r11
    rbx = v4602;

    // 0x1408caf9c: mov r11, r13
    r11 = v4482;

    // 0x1408cafa6: mov rcx, r11
    rcx = v4679;

    // 0x1408cafad: mov rbx, r11
    rbx = v4679;

    // 0x1408cafce: imul rsi, r9
    rsi = v4371;

    // 0x1408cafd2: mov r14, r9
    r14 = v3870;

    // 0x1408cafef: mov r11, r13
    r11 = v4482;

    // 0x1408caff9: mov rcx, r11
    rcx = v4779;

    // 0x1408cb000: mov rbx, r11
    rbx = v4779;

    // 0x1408cb03d: mov r10, r15
    r10 = v4455;

    // 0x1408cb040: xor r10, rdi
    r10 = v4858;

    // 0x1408cb047: mov rcx, r10
    rcx = v4869;

    // 0x1408cb04e: mov rdx, r10
    rdx = v4869;

    // 0x1408cb055: shr rdx, cl
    rdx = v4884;

    // 0x1408cb062: mov rbx, r15
    rbx = v4455;

    // 0x1408cb065: xor rbx, r11
    rbx = v4898;

    // 0x1408cb06c: mov rcx, rbx
    rcx = v4909;

    // 0x1408cb073: mov r12, rbx
    r12 = v4909;

    // 0x1408cb0a5: mov r11, r15
    r11 = v4455;

    // 0x1408cb0a8: xor r11, r10
    r11 = v4976;

    // 0x1408cb0af: mov rcx, r11
    rcx = v4987;

    // 0x1408cb0b6: mov rbx, r11
    rbx = v4987;

    // 0x1408cb0db: mov r9, r8
    r9 = v3976;

    // 0x1408cb0e1: mov r8, qword ptr [rbp - 0x28]
    r8 = v3953;

    // 0x1408cb0f6: sub r10, rax
    r10 = v5071;

    // 0x1408cb0f9: imul r10, rsi
    r10 = v5073;

    // 0x1408cb10d: mov r11, r15
    r11 = v4455;

    // 0x1408cb117: xor r11, rdi
    r11 = v5094;

    // 0x1408cb11e: mov rcx, r11
    rcx = v5116;

    // 0x1408cb125: mov r12, r11
    r12 = v5116;

    // 0x1408cb136: mov rdi, r8
    rdi = v5051;

    // 0x1408cb15b: mov r8, rsi
    r8 = v5188;

    // 0x1408cb16c: mov rdi, r15
    rdi = v4455;

    // 0x1408cb16f: xor rdi, rsi
    rdi = v5208;

    // 0x1408cb176: mov rcx, rdi
    rcx = v5219;

    // 0x1408cb17d: mov r11, rdi
    r11 = v5219;

    // 0x1408cb191: add r10, rax
    r10 = v5081;

    // 0x1408cb1b2: mov rdi, r13
    rdi = v4482;

    // 0x1408cb1bc: mov rcx, rdi
    rcx = v5307;

    // 0x1408cb1c3: mov rsi, rdi
    rsi = v5307;

    // 0x1408cb1cd: add rdx, r10
    rdx = v5266;

    // 0x1408cb1e1: mov rdi, r13
    rdi = v4482;

    // 0x1408cb1eb: mov rcx, rdi
    rcx = v5366;

    // 0x1408cb1f2: mov r10, rdi
    r10 = v5366;

    // 0x1408cb21d: mov r11, r13
    r11 = v4482;

    // 0x1408cb227: mov rcx, r11
    rcx = v5433;

    // 0x1408cb22e: mov rdi, r11
    rdi = v5433;

    // 0x1408cb24c: mov r11, r13
    r11 = v4482;

    // 0x1408cb256: mov rcx, r11
    rcx = v5491;

    // 0x1408cb25d: mov rbx, r11
    rbx = v5491;

    // 0x1408cb291: mov r8, r9
    r8 = v5047;

    // 0x1408cb294: mov r15, qword ptr [rbp - 0x18]
    r15 = v3921;

    // 0x1408cb2b0: imul rax, r9
    rax = v5578;

    // 0x1408cb2c8: mov r10, r13
    r10 = v4482;

    // 0x1408cb2d2: mov rcx, r10
    rcx = v5630;

    // 0x1408cb2d9: mov r11, r10
    r11 = v5630;

    // 0x1408cb2e6: mov r12, r9
    r12 = v5659;

    // 0x1408cb2fe: mov r9, r11
    r9 = v5690;

    // 0x1408cb311: mov r15, qword ptr [rbp - 0x38]
    r15 = v3530;

    // 0x1408cb315: mov r11, r15
    r11 = v5728;

    // 0x1408cb318: xor r11, r10
    r11 = t31;

    // 0x1408cb31b: imul r11, r10
    r11 = t32;

    // 0x1408cb31f: mov rcx, r11
    rcx = v5739;

    // 0x1408cb322: shr rcx, 0x3c
    rcx = t33;

    // 0x1408cb326: mov rdi, r11
    rdi = v5739;

    // 0x1408cb329: shr rdi, 0x20
    rdi = t34;

    // 0x1408cb32d: shr rdi, cl
    rdi = t35;

    // 0x1408cb33d: xor rdi, r11
    rdi = t36;

    // 0x1408cb340: imul rdi, r10
    rdi = t37;

    // 0x1408cb34e: mov r11, r15
    r11 = v5728;

    // 0x1408cb351: xor r11, r10
    r11 = t38;

    // 0x1408cb354: imul r11, r10
    r11 = t39;

    // 0x1408cb358: mov rcx, r11
    rcx = v5800;

    // 0x1408cb35b: shr rcx, 0x3c
    rcx = t40;

    // 0x1408cb35f: mov r9, r11
    r9 = v5800;

    // 0x1408cb362: shr r9, 0x20
    r9 = t41;

    // 0x1408cb366: shr r9, cl
    r9 = t42;

    // 0x1408cb369: xor r9, r11
    r9 = t43;

    // 0x1408cb36c: imul r9, r10
    r9 = t44;

    // 0x1408cb370: xor rdi, r9
    rdi = t45;

    // 0x1408cb37d: mov r11, r15
    r11 = v5728;

    // 0x1408cb380: xor r11, r10
    r11 = t46;

    // 0x1408cb383: imul r11, r10
    r11 = t47;

    // 0x1408cb387: mov rcx, r11
    rcx = v5858;

    // 0x1408cb38a: shr rcx, 0x3c
    rcx = t48;

    // 0x1408cb38e: mov rbx, r11
    rbx = v5858;

    // 0x1408cb391: shr rbx, 0x20
    rbx = t49;

    // 0x1408cb395: shr rbx, cl
    rbx = t50;

    // 0x1408cb3a2: xor rcx, rdi
    rcx = t51;

    // 0x1408cb3a5: xor rbx, r11
    rbx = t52;

    // 0x1408cb3a8: imul rbx, r10
    rbx = t53;

    // 0x1408cb3ac: xor rbx, r9
    rbx = t54;

    // 0x1408cb3b9: xor r11, rbx
    r11 = t55;

    // 0x1408cb3bc: or r11, rcx
    r11 = t56;

    // 0x1408cb3c9: mov r10, r15
    r10 = v5728;

    // 0x1408cb3cc: xor r10, rdi
    r10 = t57;

    // 0x1408cb3cf: imul r10, rdi
    r10 = t58;

    // 0x1408cb3d3: mov rcx, r10
    rcx = v5941;

    // 0x1408cb3d6: shr rcx, 0x3c
    rcx = t59;

    // 0x1408cb3da: mov rbx, r10
    rbx = v5941;

    // 0x1408cb3dd: shr rbx, 0x20
    rbx = t60;

    // 0x1408cb3e1: shr rbx, cl
    rbx = t61;

    // 0x1408cb3e4: xor rbx, r10
    rbx = t62;

    // 0x1408cb3e7: imul rbx, rdi
    rbx = t63;

    // 0x1408cb3eb: xor rbx, r9
    rbx = t64;

    // 0x1408cb3f8: xor rcx, rbx
    rcx = t65;

    // 0x1408cb3ff: mov r12, r14
    r12 = v4739;

    // 0x1408cb408: lea rdi, [rax + rsi]
    rdi = v5599;

    // 0x1408cb420: imul r10, r14
    r10 = v6024;

    // 0x1408cb424: or rcx, r11
    rcx = t66;

    // 0x1408cb42d: sete r13b
    r13 = t67;

    // 0x1408cb431: and r13d, r12d
    r13 = t68;

    // 0x1408cb43e: mov rbx, r15
    rbx = v5728;

    // 0x1408cb441: xor rbx, r11
    rbx = t69;

    // 0x1408cb444: imul rbx, r11
    rbx = t70;

    // 0x1408cb448: mov rcx, rbx
    rcx = v6068;

    // 0x1408cb44b: shr rcx, 0x3c
    rcx = t71;

    // 0x1408cb44f: mov r15, rbx
    r15 = v6068;

    // 0x1408cb452: shr r15, 0x20
    r15 = t72;

    // 0x1408cb456: shr r15, cl
    r15 = t73;

    // 0x1408cb459: xor r15, rbx
    r15 = t74;

    // 0x1408cb45c: imul r15, r11
    r15 = t75;

    // 0x1408cb460: xor r15, r9
    r15 = t76;

    // 0x1408cb467: mov rcx, r15
    rcx = v6108;

    // 0x1408cb46a: sub rcx, rdx
    rcx = t77;

    // 0x1408cb46d: sub rcx, rax
    rcx = t78;

    // 0x1408cb470: sub rcx, rsi
    rcx = v6136;

    // 0x1408cb473: sub rcx, r10
    rcx = t79;

    // 0x1408cb497: add rcx, rdx
    rcx = t80;

    // 0x1408cb49a: imul rcx, r13
    rcx = t81;

    // 0x1408cb49e: add rax, rcx
    rax = t82;

    // 0x1408cb4a8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4086;

    // 0x1408cb4ac: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4127;

    // 0x1408cb4b0: sub rcx, rdx
    rcx = t83;

    // 0x1408cb4b3: mov al, byte ptr [rbp - 0x68]
    rax = t84;

    // 0x1408cb4b6: or al, byte ptr [rbp - 1]
    rax = t85;

    // 0x1408cb4bf: or rsi, r13
    rsi = v6050;

    // 0x1408cb4c2: mov rax, rcx
    rax = v6223;

    // 0x1408cb4c5: imul rax, rsi
    rax = t86;

    // 0x1408cb4c9: mov rdi, rsi
    rdi = v6249;

    // 0x1408cb4d3: add rax, rdx
    rax = t87;

    // 0x1408cb4da: mov rax, rdx
    rax = v6221;

    // 0x1408cb4dd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4073;

    // 0x1408cb4e1: sub rax, rsi
    rax = t88;

    // 0x1408cb4e4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5188;

    // 0x1408cb4e8: or rcx, qword ptr [rbp - 0x80]
    rcx = v5053;

    // 0x1408cb4f0: imul rax, rcx
    rax = v6298;

    // 0x1408cb4fe: mov rdx, r8
    rdx = v5565;

    // 0x1408cb504: add rsi, rax
    rsi = t89;

    // 0x1408cb507: sub rcx, rsi
    rcx = t90;

    // 0x1408cb514: add r8, rcx
    r8 = t91;

    // 0x1408cb517: imul r8, qword ptr [rbp - 0x28]
    r8 = v6359;

    // 0x1408cb51c: add rax, r8
    rax = t92;

    // 0x1408cb525: mov rcx, rdx
    rcx = v6386;

    // 0x1408cb528: mov r12, qword ptr [rbp - 0x78]
    r12 = v4194;

    // 0x1408cb52c: mov rdx, r12
    rdx = v6396;

    // 0x1408cb532: sub rdx, rsi
    rdx = t93;

    // 0x1408cb535: sub rdx, r8
    rdx = t94;

    // 0x1408cb538: add r8, rsi
    r8 = t95;

    // 0x1408cb53b: neg rax
    rax = t96;

    // 0x1408cb53e: mov rcx, rax
    rcx = v6431;

    // 0x1408cb546: sub rdx, rcx
    rdx = v6415;

    // 0x1408cb549: sub rax, rcx
    rax = v6431;

    // 0x1408cb54c: add r8, rcx
    r8 = v6423;

    // 0x1408cb556: imul rdx, r14
    rdx = v6445;

    // 0x1408cb55a: sub rax, rdx
    rax = t97;

    // 0x1408cb55d: add r8, rdx
    r8 = t98;

    // 0x1408cb564: imul rax, r13
    rax = t99;

    // 0x1408cb568: add r8, rax
    r8 = t100;

    // 0x1408cb56b: mov rax, qword ptr [rbp - 0x50]
    rax = v4168;

    // 0x1408cb56f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4099;

    // 0x1408cb576: or r13, r14
    r13 = t101;

    // 0x1408cb579: imul r13, rax
    r13 = t102;

    // 0x1408cb57d: add r13, rcx
    r13 = t103;

    // 0x1408cb584: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3880;

    // 0x1408cb58b: mov rax, qword ptr [rbp - 0x58]
    rax = v4181;

    // 0x1408cb58f: sub rcx, rax
    rcx = v6565;

    // 0x1408cb592: imul rcx, rdi
    rcx = t104;

    // 0x1408cb596: add rcx, rax
    rcx = v6577;

    // 0x1408cb5a0: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4140;

    // 0x1408cb5a7: or eax, r14d
    rax = t105;

    // 0x1408cb5aa: lea esi, [r12 + r14]
    rsi = t106;

    // 0x1408cb5ae: mov ebx, esi
    rbx = t106;

    // 0x1408cb5bc: and ebx, edx
    rbx = t107;

    // 0x1408cb5c0: mov rcx, r12
    rcx = v6396;

    // 0x1408cb5cb: mov rdx, r14
    rdx = v6602;

    // 0x1408cb5ce: shr rdx, 0x15
    rdx = t108;

    // 0x1408cb5d2: lea r10d, [rcx + rdx]
    r10 = t109;

    // 0x1408cb5d6: or ecx, edx
    rcx = t110;

    // 0x1408cb5dd: seta r9b
    r9 = t111;

    // 0x1408cb5e5: seta al
    rax = t112;

    // 0x1408cb5eb: add r10d, r9d
    r10 = t113;

    // 0x1408cb5ee: mov r13d, r9d
    r13 = t114;

    // 0x1408cb5f1: mov ebx, r10d
    rbx = t113;

    // 0x1408cb5f4: sub r10d, ecx
    r10 = t115;

    // 0x1408cb5f7: sub r10d, eax
    r10 = t116;

    // 0x1408cb5fa: mov r9d, r10d
    r9 = t116;

    // 0x1408cb5fd: shl r10, 0x15
    r10 = t117;

    // 0x1408cb601: or rsi, r10
    rsi = v6764;

    // 0x1408cb609: and ebx, eax
    rbx = t118;

    // 0x1408cb60b: and r9d, eax
    r9 = t119;

    // 0x1408cb60e: mov r10, r12
    r10 = v6396;

    // 0x1408cb61f: mov r15, r14
    r15 = v6602;

    // 0x1408cb622: shr r15, 0x2a
    r15 = t120;

    // 0x1408cb626: lea eax, [r10 + r15]
    rax = t121;

    // 0x1408cb62a: or r10d, r15d
    r10 = t122;

    // 0x1408cb632: seta r11b
    r11 = t123;

    // 0x1408cb63a: add edx, r13d
    rdx = t124;

    // 0x1408cb645: sete dil
    rdi = t125;

    // 0x1408cb649: mov edx, edi
    rdx = t126;

    // 0x1408cb64b: and edx, r13d
    rdx = t127;

    // 0x1408cb64e: or edx, r11d
    rdx = t128;

    // 0x1408cb657: seta r13b
    r13 = t129;

    // 0x1408cb65b: mov r9, qword ptr [rbp - 0x60]
    r9 = v4334;

    // 0x1408cb65f: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4461;

    // 0x1408cb666: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4735;

    // 0x1408cb671: mov r9d, dword ptr [rbp - 0x10]
    r9 = t130;

    // 0x1408cb675: add ecx, r9d
    rcx = t131;

    // 0x1408cb678: neg ecx
    rcx = t132;

    // 0x1408cb682: sete bl
    rbx = t133;

    // 0x1408cb68f: and rsi, rcx
    rsi = t134;

    // 0x1408cb692: mov ecx, ebx
    rcx = t135;

    // 0x1408cb694: and ecx, r9d
    rcx = t136;

    // 0x1408cb697: or ecx, r13d
    rcx = t137;

    // 0x1408cb69a: add eax, edx
    rax = t138;

    // 0x1408cb69c: mov r9d, eax
    r9 = t138;

    // 0x1408cb6a5: and r9d, r12d
    r9 = t139;

    // 0x1408cb6a8: sub eax, r10d
    rax = t140;

    // 0x1408cb6ab: sub eax, ecx
    rax = t141;

    // 0x1408cb6ad: and r12d, eax
    r12 = t142;

    // 0x1408cb6b4: shl rax, 0x2a
    rax = t143;

    // 0x1408cb6b8: or rsi, rax
    rsi = t144;

    // 0x1408cb6bb: mov r12, qword ptr [rbp - 0x78]
    r12 = v4194;

    // 0x1408cb6c3: shr r14, 0x3f
    r14 = t145;

    // 0x1408cb6c7: mov eax, r14d
    rax = t146;

    // 0x1408cb6ca: xor al, r12b
    rax = t147;

    // 0x1408cb6cd: or r14b, r12b
    r14 = v7085;

    // 0x1408cb6d0: xor r14b, al
    r14 = t148;

    // 0x1408cb6d7: seta r12b
    r12 = t149;

    // 0x1408cb6db: and dil, byte ptr [rbp - 0x40]
    rdi = t150;

    // 0x1408cb6df: or r11b, dil
    r11 = t151;

    // 0x1408cb6e2: add edx, r15d
    rdx = t152;

    // 0x1408cb6eb: sete al
    rax = t153;

    // 0x1408cb6ee: and al, r11b
    rax = t154;

    // 0x1408cb6f1: or al, r12b
    rax = t155;

    // 0x1408cb6f4: xor al, r14b
    rax = t156;

    // 0x1408cb6fb: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1408cb702: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6200;

    // 0x1408cb712: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6275;

    // 0x1408cb71b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6546;

    // 0x1408cb724: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6581;

    // 0x1408cb72d: seta dl
    rdx = t157;

    // 0x1408cb730: and bl, byte ptr [rbp - 0x10]
    rbx = t158;

    // 0x1408cb733: or r13b, bl
    r13 = t159;

    // 0x1408cb736: add ecx, r10d
    rcx = t160;

    // 0x1408cb739: neg ecx
    rcx = t161;

    // 0x1408cb741: sete cl
    rcx = t162;

    // 0x1408cb744: and cl, r13b
    rcx = t163;

    // 0x1408cb747: or cl, dl
    rcx = t164;

    // 0x1408cb749: xor cl, al
    rcx = t165;

    // 0x1408cb74b: movzx eax, cl
    rax = t166;

    // 0x1408cb74e: shl rax, 0x3f
    rax = t167;

    // 0x1408cb752: btr rsi, 0x3f
    rsi = t168;

    // 0x1408cb757: or rsi, rax
    rsi = t169;

    // 0x1408cb75a: mov rax, qword ptr [rbp - 0xf0]
    rax = v4114;

    // 0x1408cb761: sub rax, rsi
    rax = t170;

    // 0x1408cb764: imul rax, qword ptr [rbp - 0xa8]
    rax = t171;

    // 0x1408cb76c: add rax, rsi
    rax = t172;

    // 0x1408cb781: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4840;

    // 0x1408cb79a: mov r11, qword ptr [rbp - 0x28]
    r11 = v5586;

    // 0x1408cb79e: or rdx, r11
    rdx = v7384;

    // 0x1408cb7a1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5659;

    // 0x1408cb7a5: or rdx, rbx
    rdx = v7386;

    // 0x1408cb7b6: mov r10, qword ptr [rbp - 0x110]
    r10 = v2792;

    // 0x1408cb7bd: mov rdi, r10
    rdi = v7411;

    // 0x1408cb7da: add r9, rdi
    r9 = v7415;

    // 0x1408cb7e9: add rdi, r10
    rdi = v7439;

    // 0x1408cb7ec: mov r8, qword ptr [rbp - 0x108]
    r8 = v3579;

    // 0x1408cb7f3: lea rdx, [r8 + rdi]
    rdx = v7457;

    // 0x1408cb7fb: add r8, rdi
    r8 = v7461;

    // 0x1408cb7fe: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6032;

    // 0x1408cb805: imul rdx, r10
    rdx = v7459;

    // 0x1408cb809: add r9, rdx
    r9 = v7475;

    // 0x1408cb80f: mov r15, qword ptr [rbp - 0x30]
    r15 = v6050;

    // 0x1408cb813: imul r8, r15
    r8 = t173;

    // 0x1408cb817: add r8, r9
    r8 = t174;

    // 0x1408cb828: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3880;

    // 0x1408cb82f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4153;

    // 0x1408cb836: sub rdi, rsi
    rdi = t175;

    // 0x1408cb83f: mov r9, rbx
    r9 = v7393;

    // 0x1408cb842: or rdx, rbx
    rdx = v7393;

    // 0x1408cb849: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4455;

    // 0x1408cb850: sub r8, rsi
    r8 = t176;

    // 0x1408cb853: add rsi, rdx
    rsi = v7529;

    // 0x1408cb856: sub r8, rdx
    r8 = v7565;

    // 0x1408cb859: sub rdi, rdx
    rdi = v7533;

    // 0x1408cb85c: imul r8, r10
    r8 = v7581;

    // 0x1408cb860: add rsi, r8
    rsi = t177;

    // 0x1408cb863: sub rdi, r8
    rdi = t178;

    // 0x1408cb866: imul rdi, r15
    rdi = t179;

    // 0x1408cb86a: add rdi, rsi
    rdi = t180;

    // 0x1408cb88a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6108;

    // 0x1408cb88e: sub rdi, rdx
    rdi = v7654;

    // 0x1408cb89b: add rdi, rsi
    rdi = t181;

    // 0x1408cb89e: add rdx, qword ptr [rbp - 0x98]
    rdx = v4060;

    // 0x1408cb8b2: imul rdi, r15
    rdi = t182;

    // 0x1408cb8b6: add rsi, rdi
    rsi = t183;

    // 0x1408cb8cb: add rdx, rcx
    rdx = v7715;

    // 0x1408cb8ce: imul rdx, qword ptr [rbp - 0x80]
    rdx = v7717;

    // 0x1408cb8e8: sub rcx, rsi
    rcx = v7729;

    // 0x1408cb8f8: imul rdi, r11
    rdi = v7761;

    // 0x1408cb910: sub rcx, r8
    rcx = v7773;

    // 0x1408cb920: imul r9, r10
    r9 = v7805;

    // 0x1408cb927: imul rcx, r15
    rcx = t184;

    // 0x1408cb92b: add rax, qword ptr [rbp - 0xf8]
    rax = v3838;

    // 0x1408cb935: add rax, rsi
    rax = v7837;

    // 0x1408cb93b: add rax, r8
    rax = v7853;

    // 0x1408cb941: add rax, rcx
    rax = t185;

    // 0x1408cb94e: add rcx, rax
    rcx = t186;

    // 0x1408cb951: add rcx, r14
    rcx = t187;

    // 0x1408cb95b: pop rbp
    rbp = v2057;

    // 0x14046eb55: mov rsp, r12
    rsp = v7187;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6515;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7213;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7226;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7239;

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
    r9 = v7351;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7501;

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
    rdx = v7621;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7935;

    // 0x14014ff7b: mov rax, rcx
    rax = v7929;

    // 0x14014ff88: mov r10, rsi
    r10 = v8063;

    // 0x14014ff8b: imul r10, r8
    r10 = t188;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8071;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t189;

    // 0x14014ff96: mov rcx, r10
    rcx = v8071;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t190;

    // 0x14014ff9d: shr rbx, cl
    rbx = t191;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7985;

    // 0x14014ffa3: xor rbx, r10
    rbx = t192;

    // 0x14014ffa6: imul rbx, r8
    rbx = t193;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t194;

    // 0x14014ffad: shl rax, 0x30
    rax = t195;

    // 0x14014ffb1: or rax, r9
    rax = t196;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t197;

    // 0x14014ffc9: neg rcx
    rcx = t198;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t199;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t200;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t201;

    // 0x14014fff8: imul rdx, rbx
    rdx = t202;

    // 0x140150003: sub r9, rdx
    r9 = t203;

    // 0x140150006: mov rdx, rax
    rdx = v8127;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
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
    *(uint8_t*)0x7fff001fee77 = t211;
    *(uint8_t*)0x7fff001fee76 = t212;
    *(uint8_t*)0x7fff001fee75 = t213;
    *(uint8_t*)0x7fff001fee74 = t214;
    *(uint8_t*)0x7fff001fee73 = t215;
    *(uint8_t*)0x7fff001fee72 = t216;
    *(uint8_t*)0x7fff001fee71 = t217;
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
    *(uint8_t*)0x7fff001fee97 = t218;
    *(uint8_t*)0x7fff001fee96 = t219;
    *(uint8_t*)0x7fff001fee95 = t220;
    *(uint8_t*)0x7fff001fee94 = t221;
    *(uint8_t*)0x7fff001fee93 = t222;
    *(uint8_t*)0x7fff001fee92 = t223;
    *(uint8_t*)0x7fff001fee91 = t224;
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
    *(uint8_t*)0x7fff001feecf = t225;
    *(uint8_t*)0x7fff001feece = t226;
    *(uint8_t*)0x7fff001feecd = t227;
    *(uint8_t*)0x7fff001feecc = t228;
    *(uint8_t*)0x7fff001feecb = t229;
    *(uint8_t*)0x7fff001feeca = t230;
    *(uint8_t*)0x7fff001feec9 = t231;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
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
    *(uint8_t*)0x7fff001fef2f = t239;
    *(uint8_t*)0x7fff001fef2e = t240;
    *(uint8_t*)0x7fff001fef2d = t241;
    *(uint8_t*)0x7fff001fef2c = t242;
    *(uint8_t*)0x7fff001fef2b = t243;
    *(uint8_t*)0x7fff001fef2a = t244;
    *(uint8_t*)0x7fff001fef29 = t245;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t246;
    *(uint8_t*)0x7fff001fef3e = t247;
    *(uint8_t*)0x7fff001fef3d = t248;
    *(uint8_t*)0x7fff001fef3c = t249;
    *(uint8_t*)0x7fff001fef3b = t250;
    *(uint8_t*)0x7fff001fef3a = t251;
    *(uint8_t*)0x7fff001fef39 = t252;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t253;
    *(uint8_t*)0x7fff001fef46 = t254;
    *(uint8_t*)0x7fff001fef45 = t255;
    *(uint8_t*)0x7fff001fef44 = t256;
    *(uint8_t*)0x7fff001fef43 = t257;
    *(uint8_t*)0x7fff001fef42 = t258;
    *(uint8_t*)0x7fff001fef41 = t259;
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
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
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
    *(uint8_t*)0x7fff001fef97 = t267;
    *(uint8_t*)0x7fff001fef96 = t268;
    *(uint8_t*)0x7fff001fef95 = t269;
    *(uint8_t*)0x7fff001fef94 = t270;
    *(uint8_t*)0x7fff001fef93 = t271;
    *(uint8_t*)0x7fff001fef92 = t272;
    *(uint8_t*)0x7fff001fef91 = t273;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t274;
    *(uint8_t*)0x7fff001fef9e = t275;
    *(uint8_t*)0x7fff001fef9d = t276;
    *(uint8_t*)0x7fff001fef9c = t277;
    *(uint8_t*)0x7fff001fef9b = t278;
    *(uint8_t*)0x7fff001fef9a = t279;
    *(uint8_t*)0x7fff001fef99 = t280;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t281;
    *(uint8_t*)0x7fff001fefb6 = t282;
    *(uint8_t*)0x7fff001fefb5 = t283;
    *(uint8_t*)0x7fff001fefb4 = t284;
    *(uint8_t*)0x7fff001fefb3 = t285;
    *(uint8_t*)0x7fff001fefb2 = t286;
    *(uint8_t*)0x7fff001fefb1 = t287;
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

    // 0x1404170ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ff276d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ff277e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408ca9db: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408ca9f6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xfd;
    *(uint8_t*)0x7fff001fed96 = 0xf6;
    *(uint8_t*)0x7fff001fed95 = 0x7d;
    *(uint8_t*)0x7fff001fed94 = 0xdf;
    *(uint8_t*)0x7fff001fed93 = 0xab;
    *(uint8_t*)0x7fff001fed92 = 0x51;
    *(uint8_t*)0x7fff001fed91 = 0xe;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1408caa07: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x871897e8ee7a037;

    // 0x1408caa1a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x871897e8ee7a038;

    // 0x1408caa20: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2838;

    // 0x1408caa36: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2862;

    // 0x1408caa8f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1408caac9: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408caacf: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x165797;

    // 0x1408caaf2: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x1408cab32: cmp qword ptr [rbp - 0x20], r9
    *(bytes<0>*)<sym> = v2862;

    // 0x1408cab39: cmp rax, r9
    *(bytes<0>*)<sym> = v2946;

    // 0x1408cab4d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xf68d3;

    // 0x1408cab69: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cab76: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cabc3: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x54;

    // 0x1408cabcd: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfff49373;

    // 0x1408cabe3: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cabfe: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cac1a: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0xad;
    *(uint8_t*)0x7fff001fed2e = 0xb2;
    *(uint8_t*)0x7fff001fed2d = 0x35;
    *(uint8_t*)0x7fff001fed2c = 0xed;
    *(uint8_t*)0x7fff001fed2b = 0x1a;
    *(uint8_t*)0x7fff001fed2a = 0x76;
    *(uint8_t*)0x7fff001fed29 = 0x57;
    *(uint64_t*)0x7fff001fed28 = v3579;

    // 0x1408cac3b: lea ecx, [r8 + rdi]
    *(bytes<0>*)<sym> = t288;

    // 0x1408cac44: and ecx, esi
    *(bytes<0>*)<sym> = t289;

    // 0x1408cac4f: cmp ecx, edi
    *(bytes<0>*)<sym> = t290;

    // 0x1408cac54: add esi, edx
    *(bytes<0>*)<sym> = t291;

    // 0x1408cac63: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t292;
    *(uint8_t*)0x7fff001fedfe = t293;
    *(uint8_t*)0x7fff001fedfd = t294;
    *(uint8_t*)0x7fff001fedfc = t295;
    *(uint8_t*)0x7fff001fedfb = t296;
    *(uint8_t*)0x7fff001fedfa = t297;
    *(uint8_t*)0x7fff001fedf9 = t298;
    *(uint64_t*)0x7fff001fedf8 = v3530;

    // 0x1408cac6e: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t299;

    // 0x1408cac78: and r9d, edx
    *(bytes<0>*)<sym> = t300;

    // 0x1408cac7b: add r9d, edi
    *(bytes<0>*)<sym> = t301;

    // 0x1408cac7e: or esi, r9d
    *(bytes<0>*)<sym> = t302;

    // 0x1408cac92: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t303;

    // 0x1408caca0: movzx edx, dl
    *(bytes<0>*)<sym> = t304;
    *(bytes<0>*)<sym> = t305;

    // 0x1408cad01: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x169a2d29d763ca5f;

    // 0x1408cad04: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1408cad15: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x169a2d29d763ca60;

    // 0x1408cad1f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3921;

    // 0x1408cad30: cmp r11, r10
    *(bytes<0>*)<sym> = 0x6c774d7231f021be;

    // 0x1408cad37: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3953;

    // 0x1408cad45: cmp r11, r10
    *(bytes<0>*)<sym> = 0x6c774d7231f021bd;

    // 0x1408cad69: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3838;

    // 0x1408cad70: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t306;
    *(uint8_t*)0x7fff001fedae = t307;
    *(uint8_t*)0x7fff001fedad = t308;
    *(uint8_t*)0x7fff001fedac = t309;
    *(uint8_t*)0x7fff001fedab = t310;
    *(uint8_t*)0x7fff001fedaa = t311;
    *(uint8_t*)0x7fff001feda9 = t312;
    *(uint64_t*)0x7fff001feda8 = v3880;

    // 0x1408cad91: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x45;
    *(uint8_t*)0x7fff001fed9e = 0xc6;
    *(uint8_t*)0x7fff001fed9d = 0x42;
    *(uint8_t*)0x7fff001fed9c = 0x25;
    *(uint8_t*)0x7fff001fed9b = 0x4f;
    *(uint8_t*)0x7fff001fed9a = 0xd7;
    *(uint8_t*)0x7fff001fed99 = 0x31;
    *(uint64_t*)0x7fff001fed98 = v4060;

    // 0x1408cad9c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t313;
    *(uint8_t*)0x7fff001fedee = t314;
    *(uint8_t*)0x7fff001feded = t315;
    *(uint8_t*)0x7fff001fedec = t316;
    *(uint8_t*)0x7fff001fedeb = t317;
    *(uint8_t*)0x7fff001fedea = t318;
    *(uint8_t*)0x7fff001fede9 = t319;
    *(uint64_t*)0x7fff001fede8 = v4073;

    // 0x1408cada4: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t320;
    *(uint8_t*)0x7fff001fee16 = t321;
    *(uint8_t*)0x7fff001fee15 = t322;
    *(uint8_t*)0x7fff001fee14 = t323;
    *(uint8_t*)0x7fff001fee13 = t324;
    *(uint8_t*)0x7fff001fee12 = t325;
    *(uint8_t*)0x7fff001fee11 = t326;
    *(uint64_t*)0x7fff001fee10 = v4086;

    // 0x1408cadac: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4099;

    // 0x1408cadbe: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t327;
    *(uint8_t*)0x7fff001fed46 = t328;
    *(uint8_t*)0x7fff001fed45 = t329;
    *(uint8_t*)0x7fff001fed44 = t330;
    *(uint8_t*)0x7fff001fed43 = t331;
    *(uint8_t*)0x7fff001fed42 = t332;
    *(uint8_t*)0x7fff001fed41 = t333;
    *(uint64_t*)0x7fff001fed40 = v4114;

    // 0x1408cadcc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t334;
    *(uint8_t*)0x7fff001fedf6 = t335;
    *(uint8_t*)0x7fff001fedf5 = t336;
    *(uint8_t*)0x7fff001fedf4 = t337;
    *(uint8_t*)0x7fff001fedf3 = t338;
    *(uint8_t*)0x7fff001fedf2 = t339;
    *(uint8_t*)0x7fff001fedf1 = t340;
    *(uint64_t*)0x7fff001fedf0 = v4127;

    // 0x1408cadd7: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t341;
    *(uint8_t*)0x7fff001fed56 = t342;
    *(uint8_t*)0x7fff001fed55 = t343;
    *(uint8_t*)0x7fff001fed54 = t344;
    *(uint8_t*)0x7fff001fed53 = t345;
    *(uint8_t*)0x7fff001fed52 = t346;
    *(uint8_t*)0x7fff001fed51 = t347;
    *(uint64_t*)0x7fff001fed50 = v4140;

    // 0x1408cade5: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t348;
    *(uint8_t*)0x7fff001fed36 = t349;
    *(uint8_t*)0x7fff001fed35 = t350;
    *(uint8_t*)0x7fff001fed34 = t351;
    *(uint8_t*)0x7fff001fed33 = t352;
    *(uint8_t*)0x7fff001fed32 = t353;
    *(uint8_t*)0x7fff001fed31 = t354;
    *(uint64_t*)0x7fff001fed30 = v4153;

    // 0x1408cadf7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4168;

    // 0x1408cadff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4181;

    // 0x1408cae07: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4194;

    // 0x1408cae7b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xb;
    *(uint8_t*)0x7fff001fedd6 = 0x5d;
    *(uint8_t*)0x7fff001fedd5 = 0x7b;
    *(uint8_t*)0x7fff001fedd4 = 0x96;
    *(uint64_t*)0x7fff001fedd0 = v4334;

    // 0x1408caee3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v4461;

    // 0x1408cafd5: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xf4;
    *(uint8_t*)0x7fff001fed6e = 0xa3;
    *(uint8_t*)0x7fff001fed6d = 0x4;
    *(uint8_t*)0x7fff001fed6c = 0x68;
    *(uint8_t*)0x7fff001fed6b = 0xc1;
    *(uint8_t*)0x7fff001fed6a = 0x2e;
    *(uint8_t*)0x7fff001fed69 = 0x48;
    *(uint64_t*)0x7fff001fed68 = v4735;

    // 0x1408cb01e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc5dc85bbafcc3507;

    // 0x1408cb02c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4840;

    // 0x1408cb0e8: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5053;

    // 0x1408cb110: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4455;

    // 0x1408cb149: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1ccb222801dd9020;

    // 0x1408cb15e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5188;

    // 0x1408cb2ac: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5586;

    // 0x1408cb2e9: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5659;

    // 0x1408cb2f7: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x4b;
    *(uint8_t*)0x7fff001fed76 = 0xdb;
    *(uint8_t*)0x7fff001fed75 = 0xf;
    *(uint8_t*)0x7fff001fed74 = 0xc9;
    *(uint8_t*)0x7fff001fed73 = 0x25;
    *(uint8_t*)0x7fff001fed72 = 0x3d;
    *(uint8_t*)0x7fff001fed71 = 0xce;
    *(uint64_t*)0x7fff001fed70 = v5690;

    // 0x1408cb431: and r13d, r12d
    *(bytes<0>*)<sym> = t355;

    // 0x1408cb463: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t356;
    *(uint8_t*)0x7fff001fedfe = t357;
    *(uint8_t*)0x7fff001fedfd = t358;
    *(uint8_t*)0x7fff001fedfc = t359;
    *(uint8_t*)0x7fff001fedfb = t360;
    *(uint8_t*)0x7fff001fedfa = t361;
    *(uint8_t*)0x7fff001fedf9 = t362;
    *(uint64_t*)0x7fff001fedf8 = v6108;

    // 0x1408cb4a1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t363;
    *(uint8_t*)0x7fff001fed86 = t364;
    *(uint8_t*)0x7fff001fed85 = t365;
    *(uint8_t*)0x7fff001fed84 = t366;
    *(uint8_t*)0x7fff001fed83 = t367;
    *(uint8_t*)0x7fff001fed82 = t368;
    *(uint8_t*)0x7fff001fed81 = t369;
    *(uint64_t*)0x7fff001fed80 = v6200;

    // 0x1408cb4cc: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t370;
    *(uint8_t*)0x7fff001fed8e = t371;
    *(uint8_t*)0x7fff001fed8d = t372;
    *(uint8_t*)0x7fff001fed8c = t373;
    *(uint8_t*)0x7fff001fed8b = t374;
    *(uint8_t*)0x7fff001fed8a = t375;
    *(uint8_t*)0x7fff001fed89 = t376;
    *(uint64_t*)0x7fff001fed88 = v6249;

    // 0x1408cb4d6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t377;
    *(uint8_t*)0x7fff001fee16 = t378;
    *(uint8_t*)0x7fff001fee15 = t379;
    *(uint8_t*)0x7fff001fee14 = t380;
    *(uint8_t*)0x7fff001fee13 = t381;
    *(uint8_t*)0x7fff001fee12 = t382;
    *(uint8_t*)0x7fff001fee11 = t383;
    *(uint64_t*)0x7fff001fee10 = v6275;

    // 0x1408cb4ec: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6308;

    // 0x1408cb54f: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6032;

    // 0x1408cb560: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t384;
    *(uint8_t*)0x7fff001fee06 = t385;
    *(uint8_t*)0x7fff001fee05 = t386;
    *(uint8_t*)0x7fff001fee04 = t387;
    *(uint8_t*)0x7fff001fee03 = t374;
    *(uint8_t*)0x7fff001fee02 = t375;
    *(uint8_t*)0x7fff001fee01 = t376;
    *(uint64_t*)0x7fff001fee00 = v6050;

    // 0x1408cb580: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t388;
    *(uint8_t*)0x7fff001fede6 = t389;
    *(uint8_t*)0x7fff001fede5 = t390;
    *(uint8_t*)0x7fff001fede4 = t391;
    *(uint8_t*)0x7fff001fede3 = t392;
    *(uint8_t*)0x7fff001fede2 = t393;
    *(uint8_t*)0x7fff001fede1 = t394;
    *(uint64_t*)0x7fff001fede0 = v6546;

    // 0x1408cb599: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t395;
    *(uint8_t*)0x7fff001fedde = t396;
    *(uint8_t*)0x7fff001feddd = t397;
    *(uint8_t*)0x7fff001feddc = t398;
    *(uint8_t*)0x7fff001feddb = t399;
    *(uint8_t*)0x7fff001fedda = t400;
    *(uint8_t*)0x7fff001fedd9 = t401;
    *(uint64_t*)0x7fff001fedd8 = v6581;

    // 0x1408cb5a7: or eax, r14d
    *(bytes<0>*)<sym> = t402;

    // 0x1408cb5aa: lea esi, [r12 + r14]
    *(bytes<0>*)<sym> = t402;

    // 0x1408cb5bc: and ebx, edx
    *(bytes<0>*)<sym> = t403;

    // 0x1408cb5d2: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t404;

    // 0x1408cb5d6: or ecx, edx
    *(bytes<0>*)<sym> = t404;

    // 0x1408cb5db: cmp eax, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x1408cb5e3: cmp esi, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x1408cb5e8: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t406;

    // 0x1408cb5eb: add r10d, r9d
    *(bytes<0>*)<sym> = t407;

    // 0x1408cb5ee: mov r13d, r9d
    *(bytes<0>*)<sym> = t408;

    // 0x1408cb5f4: sub r10d, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x1408cb5f7: sub r10d, eax
    *(bytes<0>*)<sym> = t410;

    // 0x1408cb609: and ebx, eax
    *(bytes<0>*)<sym> = t411;

    // 0x1408cb60b: and r9d, eax
    *(bytes<0>*)<sym> = t412;

    // 0x1408cb61b: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1408cb626: lea eax, [r10 + r15]
    *(bytes<0>*)<sym> = t413;

    // 0x1408cb62a: or r10d, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x1408cb630: cmp edi, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x1408cb636: mov dword ptr [rbp - 0x40], r13d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = v6739;

    // 0x1408cb63a: add edx, r13d
    *(bytes<0>*)<sym> = t415;

    // 0x1408cb63f: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t416;

    // 0x1408cb649: mov edx, edi
    *(bytes<0>*)<sym> = t417;

    // 0x1408cb64b: and edx, r13d
    *(bytes<0>*)<sym> = t418;

    // 0x1408cb64e: or edx, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x1408cb654: cmp r9d, ebx
    *(bytes<0>*)<sym> = t420;

    // 0x1408cb66d: mov qword ptr [r12 + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6928;

    // 0x1408cb671: mov r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t406;

    // 0x1408cb675: add ecx, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x1408cb678: neg ecx
    *(bytes<0>*)<sym> = t422;

    // 0x1408cb67c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t423;

    // 0x1408cb692: mov ecx, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x1408cb694: and ecx, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x1408cb697: or ecx, r13d
    *(bytes<0>*)<sym> = t426;

    // 0x1408cb69a: add eax, edx
    *(bytes<0>*)<sym> = t427;

    // 0x1408cb6a5: and r9d, r12d
    *(bytes<0>*)<sym> = t428;

    // 0x1408cb6a8: sub eax, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x1408cb6ab: sub eax, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x1408cb6ad: and r12d, eax
    *(bytes<0>*)<sym> = t431;

    // 0x1408cb6b0: mov dword ptr [rbp - 0x60], r12d
    *(uint8_t*)0x7fff001fedd3 = t432;
    *(uint8_t*)0x7fff001fedd2 = t433;
    *(uint8_t*)0x7fff001fedd1 = t434;
    *(uint32_t*)0x7fff001fedd0 = v7047;

    // 0x1408cb6c7: mov eax, r14d
    *(bytes<0>*)<sym> = t435;

    // 0x1408cb6d3: cmp dword ptr [rbp - 0x48], r9d
    *(bytes<0>*)<sym> = t436;

    // 0x1408cb6e2: add edx, r15d
    *(bytes<0>*)<sym> = t437;

    // 0x1408cb6e5: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t438;

    // 0x1408cb6f7: cmp dword ptr [rbp - 0x60], r9d
    *(bytes<0>*)<sym> = t439;

    // 0x1408cb709: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t440;
    *(uint8_t*)0x7fff001fee46 = t441;
    *(uint8_t*)0x7fff001fee45 = t442;
    *(uint8_t*)0x7fff001fee44 = t443;
    *(uint8_t*)0x7fff001fee43 = t444;
    *(uint8_t*)0x7fff001fee42 = t445;
    *(uint8_t*)0x7fff001fee41 = t446;
    *(uint64_t*)0x7fff001fee40 = v7189;

    // 0x1408cb70d: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v6515;

    // 0x1408cb716: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v7213;

    // 0x1408cb71f: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t461;
    *(uint8_t*)0x7fff001fee8e = t462;
    *(uint8_t*)0x7fff001fee8d = t463;
    *(uint8_t*)0x7fff001fee8c = t464;
    *(uint8_t*)0x7fff001fee8b = t465;
    *(uint8_t*)0x7fff001fee8a = t466;
    *(uint8_t*)0x7fff001fee89 = t467;
    *(uint64_t*)0x7fff001fee88 = v7226;

    // 0x1408cb728: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t468;
    *(uint8_t*)0x7fff001fee96 = t469;
    *(uint8_t*)0x7fff001fee95 = t470;
    *(uint8_t*)0x7fff001fee94 = t471;
    *(uint8_t*)0x7fff001fee93 = t472;
    *(uint8_t*)0x7fff001fee92 = t473;
    *(uint8_t*)0x7fff001fee91 = t474;
    *(uint64_t*)0x7fff001fee90 = v7239;

    // 0x1408cb736: add ecx, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x1408cb739: neg ecx
    *(bytes<0>*)<sym> = t476;

    // 0x1408cb73b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t477;

    // 0x1408cb74b: movzx eax, cl
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x1408cb76f: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t480;
    *(uint8_t*)0x7fff001fef2e = t481;
    *(uint8_t*)0x7fff001fef2d = t482;
    *(uint8_t*)0x7fff001fef2c = t483;
    *(uint8_t*)0x7fff001fef2b = t484;
    *(uint8_t*)0x7fff001fef2a = t485;
    *(uint8_t*)0x7fff001fef29 = t486;
    *(uint64_t*)0x7fff001fef28 = v7351;

    // 0x1408cb81a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v7501;

    // 0x1408cb86d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v7621;

    // 0x1408cb8b9: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t501;
    *(uint8_t*)0x7fff001fefde = t502;
    *(uint8_t*)0x7fff001fefdd = t503;
    *(uint8_t*)0x7fff001fefdc = t504;
    *(uint8_t*)0x7fff001fefdb = t505;
    *(uint8_t*)0x7fff001fefda = t506;
    *(uint8_t*)0x7fff001fefd9 = t507;
    *(uint64_t*)0x7fff001fefd8 = v7696;

    // 0x14046eb58: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x14046eb5d;

    // 0x14046eb65: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x14046eb69;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t508;
    *(uint8_t*)0x7fff001feff6 = t509;
    *(uint8_t*)0x7fff001feff5 = t510;
    *(uint8_t*)0x7fff001feff4 = t511;
    *(uint8_t*)0x7fff001feff3 = t512;
    *(uint8_t*)0x7fff001feff2 = t513;
    *(uint8_t*)0x7fff001feff1 = t514;
    *(uint64_t*)0x7fff001feff0 = v7941;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t515;
    *(uint8_t*)0x7fff001fefee = t516;
    *(uint8_t*)0x7fff001fefed = t517;
    *(uint8_t*)0x7fff001fefec = t518;
    *(uint8_t*)0x7fff001fefeb = t519;
    *(uint8_t*)0x7fff001fefea = t520;
    *(uint8_t*)0x7fff001fefe9 = t521;
    *(uint64_t*)0x7fff001fefe8 = v7949;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t522;
    *(uint8_t*)0x7fff001fefe6 = t523;
    *(uint8_t*)0x7fff001fefe5 = t524;
    *(uint8_t*)0x7fff001fefe4 = t525;
    *(uint8_t*)0x7fff001fefe3 = t526;
    *(uint8_t*)0x7fff001fefe2 = t527;
    *(uint8_t*)0x7fff001fefe1 = t528;
    *(uint64_t*)0x7fff001fefe0 = v7981;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t529;
    *(uint8_t*)0x7fff001fefde = t530;
    *(uint8_t*)0x7fff001fefdd = t531;
    *(uint8_t*)0x7fff001fefdc = t532;
    *(uint8_t*)0x7fff001fefdb = t533;
    *(uint8_t*)0x7fff001fefda = t534;
    *(uint8_t*)0x7fff001fefd9 = t535;
    *(uint64_t*)0x7fff001fefd8 = v7979;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;
```

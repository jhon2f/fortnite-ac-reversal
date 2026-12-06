# Devirtualized pseudocode — chain driver_1404970af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404970af` |
| seed | `0xc48e2d8aa5380ce6` |
| insns_emulated | `4000` |
| expected_insns | `1004` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16ec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 941 |
| raw mem_writes | 6979 |
| stmts after lifting | 7920 |
| constant-only writes before fold | 7133 |
| constant-only writes after fold  | 7133 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6522 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x16ee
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
   t28 = (v4050 + v4042)
   t29 = (v5730 ^ v5726)
   t30 = (v5732 * v5726)
   t31 = (v5743 >> 0x3c)
   t32 = (v5752 >> 0x20)
   t33 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
   t34 = (v5761 ^ v5739)
   t35 = (v5778 * v5726)
   t36 = (v5791 ^ v5789)
   t37 = (v5793 * v5789)
   t38 = (v5804 >> 0x3c)
   t39 = (v5813 >> 0x20)
   t40 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
   t41 = (v5822 ^ v5800)
   t42 = (v5829 * v5789)
   t43 = (v5785 ^ v5836)
   t44 = (v5849 ^ v5847)
   t45 = (v5851 * v5847)
   t46 = (v5862 >> 0x3c)
   t47 = (v5871 >> 0x20)
   t48 = (v5873 >> (zext<64>(extract<7:0>(v5864)) & 0x3f))
   t49 = (v5887 ^ v5840)
   t50 = (v5880 ^ v5858)
   t51 = (v5896 * v5847)
   t52 = (v5903 ^ v5836)
   t53 = (v5914 ^ v5907)
   t54 = (v5916 | v5889)
   t55 = (v5932 ^ v5930)
   t56 = (v5934 * v5930)
   t57 = (v5945 >> 0x3c)
   t58 = (v5954 >> 0x20)
   t59 = (v5956 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
   t60 = (v5963 ^ v5941)
   t61 = (v5970 * v5930)
   t62 = (v5977 ^ v5836)
   t63 = (v5988 ^ v5981)
   t64 = (v5990 | v5923)
   t65 = concat(0x0, ((v6043 == 1) ? 0x1 : 0x0))
   t66 = (v6058 ^ v6056)
   t67 = (v6060 * v6056)
   t68 = (v6071 >> 0x3c)
   t69 = (v6080 >> 0x20)
   t70 = (v6082 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
   t71 = (v6089 ^ v6067)
   t72 = (v6096 * v6056)
   t73 = (v6103 ^ v5836)
   t74 = (v6125 - v5336)
   t75 = (v6151 + v6185)
   t76 = (v6218 - v6220)
   t77 = (v6257 + v6220)
   t78 = (v6293 - v6295)
   t79 = (v6295 + v6325)
   t80 = (v6333 - v6340)
   t81 = (v6356 + v6348)
   t82 = -(v6340)
   t83 = -(v6370)
   t84 = zext<?>(v6603)
   t85 = zext<?>(v6611)
   t86 = zext<?>(v6635)
   t87 = (v6668 >> 0x15)
   t88 = zext<?>(v6677)
   t89 = zext<?>(v6680)
   t90 = concat(0x0, (((~(v6697) & ~(v6701)) == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v6729)
   t93 = zext<?>(v6738)
   t94 = zext<?>(v6743)
   t95 = zext<?>(v6752)
   t96 = (v6753 << 0x15)
   t97 = zext<?>(v6779)
   t98 = zext<?>(v6787)
   t99 = (v6820 >> 0x2a)
  t100 = zext<?>(v6829)
  t101 = zext<?>(v6832)
  t102 = concat(0x0, (((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6864)
  t104 = concat(0x0, ((v6885 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6889)
  t106 = zext<?>(v6892)
  t107 = zext<?>(v6900)
  t108 = concat(0x0, (((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v6942)
  t110 = zext<?>(v6945)
  t111 = zext<?>(v6954)
  t112 = concat(0x0, ((v6975 == 1) ? 0x1 : 0x0))
  t113 = (v6770 & v6979)
  t114 = zext<?>(v6988)
  t115 = zext<?>(v6991)
  t116 = zext<?>(v6999)
  t117 = zext<?>(v7007)
  t118 = zext<?>(v7020)
  t119 = zext<?>(v7028)
  t120 = zext<?>(v7037)
  t121 = zext<?>(v7046)
  t122 = (v7038 << 0x2a)
  t123 = (v6981 | v7061)
  t124 = (v6601 >> 0x3f)
  t125 = zext<?>(v7091)
  t126 = concat(extract<63:8>(v7092), extract<7:0>(v7084))
  t127 = concat(extract<63:8>(v7101), (extract<7:0>(v7101) ^ extract<7:0>(v7084)))
  t128 = concat(0x0, (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, (((v6885 == 1) ? 0x1 : 0x0) & v6861))
  t130 = concat(0x0, ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861)))
  t131 = zext<?>(v7139)
  t132 = concat(extract<63:8>(v7092), ((v7153 == 1) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v7092), (((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))))
  t134 = concat(extract<63:8>(v7092), ((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v7092), (((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7101) ^ extract<7:0>(v7084))))
  t136 = concat(extract<63:8>(v7238), (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((v6975 == 1) ? 0x1 : 0x0) & v6726))
  t138 = concat(0x0, ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726)))
  t139 = zext<?>(v7267)
  t140 = zext<?>(v7276)
  t141 = concat(extract<63:8>(v7277), ((v7290 == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v7277), (((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))))
  t143 = concat(extract<63:8>(v7277), ((((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v7277), (((((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) ^ (((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7101) ^ extract<7:0>(v7084)))))
  t145 = zext<?>(v7316)
  t146 = (v7317 << 0x3f)
  t147 = ((extract<0:0>((v7068 >> 0x3f)) == 0) ? v7068 : (v7068 & (v7068 - 0x8000000000000000)))
  t148 = (v7327 | v7319)
  t149 = (v7336 - v7329)
  t150 = (v7346 + v7329)
  t151 = (v7530 - v7528)
  t152 = -(v7528)
  t153 = (v7528 + v7558)
  t154 = (v7564 - v7558)
  t155 = (v7532 - v7558)
  t156 = (v7655 + v7663)
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2054)
  t172 = extract<55:48>(v2054)
  t173 = extract<47:40>(v2054)
  t174 = extract<39:32>(v2054)
  t175 = extract<31:24>(v2054)
  t176 = extract<23:16>(v2054)
  t177 = extract<15:8>(v2054)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2053)
  t200 = extract<55:48>(v2053)
  t201 = extract<47:40>(v2053)
  t202 = extract<39:32>(v2053)
  t203 = extract<31:24>(v2053)
  t204 = extract<23:16>(v2053)
  t205 = extract<15:8>(v2053)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2403)
  t221 = extract<55:48>(v2403)
  t222 = extract<47:40>(v2403)
  t223 = extract<39:32>(v2403)
  t224 = extract<31:24>(v2403)
  t225 = extract<23:16>(v2403)
  t226 = extract<15:8>(v2403)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<31:0>((v3530 + v3615))
  t242 = (v3617 & 0x1fffff)
  t243 = (v3622 - 0x598)
  t244 = (extract<31:0>(v3632) + extract<31:0>(v3654))
  t245 = extract<63:56>(v3530)
  t246 = extract<55:48>(v3530)
  t247 = extract<47:40>(v3530)
  t248 = extract<39:32>(v3530)
  t249 = extract<31:24>(v3530)
  t250 = extract<23:16>(v3530)
  t251 = extract<15:8>(v3530)
  t252 = (v3656 & 0x1fffff)
  t253 = (extract<31:0>(v3715) & extract<31:0>(v3654))
  t254 = (v3717 + extract<31:0>(v3694))
  t255 = (v3656 | v3725)
  t256 = (v3734 & 0x1fffff)
  t257 = ((((v3648 == 1) ? 0x1 : 0x0) & ((v3777 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3765))
  t258 = zext<?>(v3795)
  t259 = extract<63:56>(v3880)
  t260 = extract<55:48>(v3880)
  t261 = extract<47:40>(v3880)
  t262 = extract<39:32>(v3880)
  t263 = extract<31:24>(v3880)
  t264 = extract<23:16>(v3880)
  t265 = extract<15:8>(v3880)
  t266 = extract<63:56>(v4073)
  t267 = extract<55:48>(v4073)
  t268 = extract<47:40>(v4073)
  t269 = extract<39:32>(v4073)
  t270 = extract<31:24>(v4073)
  t271 = extract<23:16>(v4073)
  t272 = extract<15:8>(v4073)
  t273 = extract<63:56>(v4086)
  t274 = extract<55:48>(v4086)
  t275 = extract<47:40>(v4086)
  t276 = extract<39:32>(v4086)
  t277 = extract<31:24>(v4086)
  t278 = extract<23:16>(v4086)
  t279 = extract<15:8>(v4086)
  t280 = extract<63:56>(v4114)
  t281 = extract<55:48>(v4114)
  t282 = extract<47:40>(v4114)
  t283 = extract<39:32>(v4114)
  t284 = extract<31:24>(v4114)
  t285 = extract<23:16>(v4114)
  t286 = extract<15:8>(v4114)
  t287 = extract<63:56>(v4127)
  t288 = extract<55:48>(v4127)
  t289 = extract<47:40>(v4127)
  t290 = extract<39:32>(v4127)
  t291 = extract<31:24>(v4127)
  t292 = extract<23:16>(v4127)
  t293 = extract<15:8>(v4127)
  t294 = extract<63:56>(v4140)
  t295 = extract<55:48>(v4140)
  t296 = extract<47:40>(v4140)
  t297 = extract<39:32>(v4140)
  t298 = extract<31:24>(v4140)
  t299 = extract<23:16>(v4140)
  t300 = extract<15:8>(v4140)
  t301 = extract<63:56>(v4153)
  t302 = extract<55:48>(v4153)
  t303 = extract<47:40>(v4153)
  t304 = extract<39:32>(v4153)
  t305 = extract<31:24>(v4153)
  t306 = extract<23:16>(v4153)
  t307 = extract<15:8>(v4153)
  t308 = extract<63:56>(v6107)
  t309 = extract<55:48>(v6107)
  t310 = extract<47:40>(v6107)
  t311 = extract<39:32>(v6107)
  t312 = extract<31:24>(v6107)
  t313 = extract<23:16>(v6107)
  t314 = extract<15:8>(v6107)
  t315 = extract<63:56>(v6274)
  t316 = extract<55:48>(v6274)
  t317 = extract<47:40>(v6274)
  t318 = extract<39:32>(v6274)
  t319 = extract<31:24>(v6274)
  t320 = extract<23:16>(v6274)
  t321 = extract<15:8>(v6274)
  t322 = extract<63:56>(v6580)
  t323 = extract<55:48>(v6580)
  t324 = extract<47:40>(v6580)
  t325 = extract<39:32>(v6580)
  t326 = extract<31:24>(v6580)
  t327 = extract<23:16>(v6580)
  t328 = extract<15:8>(v6580)
  t329 = extract<31:0>(v6601)
  t330 = (v6611 & 0x1fffff)
  t331 = extract<31:0>(v6670)
  t332 = -(v6635)
  t333 = extract<31:0>(v6720)
  t334 = (v6677 + extract<31:0>(v6703))
  t335 = extract<31:0>(v6703)
  t336 = (v6729 - v6680)
  t337 = (v6743 - extract<31:0>(v6720))
  t338 = (v6729 & 0x1fffff)
  t339 = (v6752 & 0x1fffff)
  t340 = extract<31:0>(v6822)
  t341 = -(v6779)
  t342 = (extract<31:0>(v6670) + v6738)
  t343 = (v6864 & 0x1fffff)
  t344 = extract<31:0>(v6887)
  t345 = (v6889 & v6738)
  t346 = (v6892 | extract<31:0>(v6855))
  t347 = (v6787 - v6779)
  t348 = (v6680 + v6942)
  t349 = -(v6945)
  t350 = (v6954 & 0x1fffff)
  t351 = extract<31:0>(v6977)
  t352 = (v6988 & v6942)
  t353 = (v6991 | extract<31:0>(v6923))
  t354 = (v6829 + v6900)
  t355 = (v7007 & 0x1fffff)
  t356 = (v7007 - v6832)
  t357 = (v7028 - v6999)
  t358 = (0x1fffff & v7037)
  t359 = extract<31:24>(v7046)
  t360 = extract<23:16>(v7046)
  t361 = extract<15:8>(v7046)
  t362 = extract<31:0>(v7084)
  t363 = -(v7020)
  t364 = (v6900 + extract<31:0>(v6822))
  t365 = (v7139 & 0x1fffff)
  t366 = (v7046 - v7020)
  t367 = extract<63:56>(v6514)
  t368 = extract<55:48>(v6514)
  t369 = extract<47:40>(v6514)
  t370 = extract<39:32>(v6514)
  t371 = extract<31:24>(v6514)
  t372 = extract<23:16>(v6514)
  t373 = extract<15:8>(v6514)
  t374 = extract<63:56>(v7212)
  t375 = extract<55:48>(v7212)
  t376 = extract<47:40>(v7212)
  t377 = extract<39:32>(v7212)
  t378 = extract<31:24>(v7212)
  t379 = extract<23:16>(v7212)
  t380 = extract<15:8>(v7212)
  t381 = extract<63:56>(v7238)
  t382 = extract<55:48>(v7238)
  t383 = extract<47:40>(v7238)
  t384 = extract<39:32>(v7238)
  t385 = extract<31:24>(v7238)
  t386 = extract<23:16>(v7238)
  t387 = extract<15:8>(v7238)
  t388 = (v6999 + v6832)
  t389 = -(v7267)
  t390 = (v7276 & 0x1fffff)
  t391 = (((((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) ^ (((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7101) ^ extract<7:0>(v7084))))
  t392 = zext<?>(v7315)
  t393 = extract<63:56>(v7350)
  t394 = extract<55:48>(v7350)
  t395 = extract<47:40>(v7350)
  t396 = extract<39:32>(v7350)
  t397 = extract<31:24>(v7350)
  t398 = extract<23:16>(v7350)
  t399 = extract<15:8>(v7350)
  t400 = extract<63:56>(v7620)
  t401 = extract<55:48>(v7620)
  t402 = extract<47:40>(v7620)
  t403 = extract<39:32>(v7620)
  t404 = extract<31:24>(v7620)
  t405 = extract<23:16>(v7620)
  t406 = extract<15:8>(v7620)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142139bc2: mov rax, qword ptr [r12]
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

    // 0x1408cacf0: mov r12, qword ptr [r13 + 0x50]
    r12 = v2054;

    // 0x1408cacf4: sub rdi, r12
    rdi = t25;

    // 0x1408cad1c: mov rsi, r8
    rsi = v3921;

    // 0x1408cad48: mov r8, r11
    r8 = v3829;

    // 0x1408cad66: mov r11, r14
    r11 = v3838;

    // 0x1408cad77: sub r11, r12
    r11 = t26;

    // 0x1408cad7a: add r11, rdi
    r11 = t27;

    // 0x1408cad7d: sub r11, r10
    r11 = v4034;

    // 0x1408cad8a: add rbx, r11
    rbx = t28;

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
    r10 = v3880;

    // 0x1408cae36: imul rcx, r15
    rcx = v4248;

    // 0x1408cae70: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3921;

    // 0x1408cae78: add r11, rdx
    r11 = v4312;

    // 0x1408cae7f: sub rax, rdx
    rax = v4320;

    // 0x1408cae8f: mov rsi, rcx
    rsi = v4363;

    // 0x1408caeac: sub r14, r10
    r14 = v3838;

    // 0x1408caec6: sub rdx, rcx
    rdx = v4417;

    // 0x1408caed6: add rcx, r10
    rcx = v4219;

    // 0x1408caed9: mov r15, r10
    r15 = v4219;

    // 0x1408caee0: add rax, rcx
    rax = v4447;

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

    // 0x1408cb304: sub r9, rax
    r9 = v5710;

    // 0x1408cb311: mov r15, qword ptr [rbp - 0x38]
    r15 = v3530;

    // 0x1408cb315: mov r11, r15
    r11 = v5728;

    // 0x1408cb318: xor r11, r10
    r11 = t29;

    // 0x1408cb31b: imul r11, r10
    r11 = t30;

    // 0x1408cb31f: mov rcx, r11
    rcx = v5739;

    // 0x1408cb322: shr rcx, 0x3c
    rcx = t31;

    // 0x1408cb326: mov rdi, r11
    rdi = v5739;

    // 0x1408cb329: shr rdi, 0x20
    rdi = t32;

    // 0x1408cb32d: shr rdi, cl
    rdi = t33;

    // 0x1408cb33d: xor rdi, r11
    rdi = t34;

    // 0x1408cb340: imul rdi, r10
    rdi = t35;

    // 0x1408cb34e: mov r11, r15
    r11 = v5728;

    // 0x1408cb351: xor r11, r10
    r11 = t36;

    // 0x1408cb354: imul r11, r10
    r11 = t37;

    // 0x1408cb358: mov rcx, r11
    rcx = v5800;

    // 0x1408cb35b: shr rcx, 0x3c
    rcx = t38;

    // 0x1408cb35f: mov r9, r11
    r9 = v5800;

    // 0x1408cb362: shr r9, 0x20
    r9 = t39;

    // 0x1408cb366: shr r9, cl
    r9 = t40;

    // 0x1408cb369: xor r9, r11
    r9 = t41;

    // 0x1408cb36c: imul r9, r10
    r9 = t42;

    // 0x1408cb370: xor rdi, r9
    rdi = t43;

    // 0x1408cb37d: mov r11, r15
    r11 = v5728;

    // 0x1408cb380: xor r11, r10
    r11 = t44;

    // 0x1408cb383: imul r11, r10
    r11 = t45;

    // 0x1408cb387: mov rcx, r11
    rcx = v5858;

    // 0x1408cb38a: shr rcx, 0x3c
    rcx = t46;

    // 0x1408cb38e: mov rbx, r11
    rbx = v5858;

    // 0x1408cb391: shr rbx, 0x20
    rbx = t47;

    // 0x1408cb395: shr rbx, cl
    rbx = t48;

    // 0x1408cb3a2: xor rcx, rdi
    rcx = t49;

    // 0x1408cb3a5: xor rbx, r11
    rbx = t50;

    // 0x1408cb3a8: imul rbx, r10
    rbx = t51;

    // 0x1408cb3ac: xor rbx, r9
    rbx = t52;

    // 0x1408cb3b9: xor r11, rbx
    r11 = t53;

    // 0x1408cb3bc: or r11, rcx
    r11 = t54;

    // 0x1408cb3c9: mov r10, r15
    r10 = v5728;

    // 0x1408cb3cc: xor r10, rdi
    r10 = t55;

    // 0x1408cb3cf: imul r10, rdi
    r10 = t56;

    // 0x1408cb3d3: mov rcx, r10
    rcx = v5941;

    // 0x1408cb3d6: shr rcx, 0x3c
    rcx = t57;

    // 0x1408cb3da: mov rbx, r10
    rbx = v5941;

    // 0x1408cb3dd: shr rbx, 0x20
    rbx = t58;

    // 0x1408cb3e1: shr rbx, cl
    rbx = t59;

    // 0x1408cb3e4: xor rbx, r10
    rbx = t60;

    // 0x1408cb3e7: imul rbx, rdi
    rbx = t61;

    // 0x1408cb3eb: xor rbx, r9
    rbx = t62;

    // 0x1408cb3f8: xor rcx, rbx
    rcx = t63;

    // 0x1408cb3ff: mov r12, r14
    r12 = v4739;

    // 0x1408cb40c: add rdi, rdx
    rdi = v5336;

    // 0x1408cb424: or rcx, r11
    rcx = t64;

    // 0x1408cb42d: sete r13b
    r13 = t65;

    // 0x1408cb43e: mov rbx, r15
    rbx = v5728;

    // 0x1408cb441: xor rbx, r11
    rbx = t66;

    // 0x1408cb444: imul rbx, r11
    rbx = t67;

    // 0x1408cb448: mov rcx, rbx
    rcx = v6067;

    // 0x1408cb44b: shr rcx, 0x3c
    rcx = t68;

    // 0x1408cb44f: mov r15, rbx
    r15 = v6067;

    // 0x1408cb452: shr r15, 0x20
    r15 = t69;

    // 0x1408cb456: shr r15, cl
    r15 = t70;

    // 0x1408cb459: xor r15, rbx
    r15 = t71;

    // 0x1408cb45c: imul r15, r11
    r15 = t72;

    // 0x1408cb460: xor r15, r9
    r15 = t73;

    // 0x1408cb467: mov rcx, r15
    rcx = v6107;

    // 0x1408cb46a: sub rcx, rdx
    rcx = t74;

    // 0x1408cb46d: sub rcx, rax
    rcx = v6127;

    // 0x1408cb470: sub rcx, rsi
    rcx = v6135;

    // 0x1408cb473: sub rcx, r10
    rcx = v6143;

    // 0x1408cb47d: add rdi, r10
    rdi = v6159;

    // 0x1408cb497: add rcx, rdx
    rcx = t75;

    // 0x1408cb49e: add rax, rcx
    rax = v6177;

    // 0x1408cb4a8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4086;

    // 0x1408cb4ac: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4127;

    // 0x1408cb4b0: sub rcx, rdx
    rcx = t76;

    // 0x1408cb4bf: or rsi, r13
    rsi = v6241;

    // 0x1408cb4c2: mov rax, rcx
    rax = v6222;

    // 0x1408cb4c5: imul rax, rsi
    rax = v6255;

    // 0x1408cb4c9: mov rdi, rsi
    rdi = v6248;

    // 0x1408cb4d3: add rax, rdx
    rax = t77;

    // 0x1408cb4da: mov rax, rdx
    rax = v6220;

    // 0x1408cb4dd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4073;

    // 0x1408cb4e1: sub rax, rsi
    rax = t78;

    // 0x1408cb4e4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5188;

    // 0x1408cb4e8: or rcx, qword ptr [rbp - 0x80]
    rcx = v5053;

    // 0x1408cb4f0: imul rax, rcx
    rax = v6297;

    // 0x1408cb4fe: mov rdx, r8
    rdx = v5565;

    // 0x1408cb504: add rsi, rax
    rsi = t79;

    // 0x1408cb507: sub rcx, rsi
    rcx = t80;

    // 0x1408cb514: add r8, rcx
    r8 = t81;

    // 0x1408cb51c: add rax, r8
    rax = v6325;

    // 0x1408cb525: mov rcx, rdx
    rcx = v6385;

    // 0x1408cb528: mov r12, qword ptr [rbp - 0x78]
    r12 = v4194;

    // 0x1408cb52c: mov rdx, r12
    rdx = v6395;

    // 0x1408cb532: sub rdx, rsi
    rdx = t82;

    // 0x1408cb535: sub rdx, r8
    rdx = v6406;

    // 0x1408cb538: add r8, rsi
    r8 = v6340;

    // 0x1408cb53b: neg rax
    rax = t83;

    // 0x1408cb53e: mov rcx, rax
    rcx = v6430;

    // 0x1408cb546: sub rdx, rcx
    rdx = v6414;

    // 0x1408cb549: sub rax, rcx
    rax = v6430;

    // 0x1408cb54c: add r8, rcx
    r8 = v6422;

    // 0x1408cb55a: sub rax, rdx
    rax = v6452;

    // 0x1408cb55d: add r8, rdx
    r8 = v6460;

    // 0x1408cb568: add r8, rax
    r8 = v6491;

    // 0x1408cb56b: mov rax, qword ptr [rbp - 0x50]
    rax = v4168;

    // 0x1408cb56f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4099;

    // 0x1408cb576: or r13, r14
    r13 = v6032;

    // 0x1408cb57d: add r13, rcx
    r13 = v6524;

    // 0x1408cb584: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3880;

    // 0x1408cb58b: mov rax, qword ptr [rbp - 0x58]
    rax = v4181;

    // 0x1408cb58f: sub rcx, rax
    rcx = v6564;

    // 0x1408cb592: imul rcx, rdi
    rcx = v6568;

    // 0x1408cb596: add rcx, rax
    rcx = v6576;

    // 0x1408cb5a0: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4140;

    // 0x1408cb5a7: or eax, r14d
    rax = t84;

    // 0x1408cb5aa: lea esi, [r12 + r14]
    rsi = t85;

    // 0x1408cb5ae: mov ebx, esi
    rbx = t85;

    // 0x1408cb5bc: and ebx, edx
    rbx = t86;

    // 0x1408cb5c0: mov rcx, r12
    rcx = v6395;

    // 0x1408cb5cb: mov rdx, r14
    rdx = v6601;

    // 0x1408cb5ce: shr rdx, 0x15
    rdx = t87;

    // 0x1408cb5d2: lea r10d, [rcx + rdx]
    r10 = t88;

    // 0x1408cb5d6: or ecx, edx
    rcx = t89;

    // 0x1408cb5dd: seta r9b
    r9 = t90;

    // 0x1408cb5e5: seta al
    rax = t91;

    // 0x1408cb5eb: add r10d, r9d
    r10 = t92;

    // 0x1408cb5ee: mov r13d, r9d
    r13 = t93;

    // 0x1408cb5f1: mov ebx, r10d
    rbx = t92;

    // 0x1408cb5f4: sub r10d, ecx
    r10 = t94;

    // 0x1408cb5f7: sub r10d, eax
    r10 = t95;

    // 0x1408cb5fa: mov r9d, r10d
    r9 = t95;

    // 0x1408cb5fd: shl r10, 0x15
    r10 = t96;

    // 0x1408cb601: or rsi, r10
    rsi = v6763;

    // 0x1408cb609: and ebx, eax
    rbx = t97;

    // 0x1408cb60b: and r9d, eax
    r9 = t98;

    // 0x1408cb60e: mov r10, r12
    r10 = v6395;

    // 0x1408cb61f: mov r15, r14
    r15 = v6601;

    // 0x1408cb622: shr r15, 0x2a
    r15 = t99;

    // 0x1408cb626: lea eax, [r10 + r15]
    rax = t100;

    // 0x1408cb62a: or r10d, r15d
    r10 = t101;

    // 0x1408cb632: seta r11b
    r11 = t102;

    // 0x1408cb63a: add edx, r13d
    rdx = t103;

    // 0x1408cb645: sete dil
    rdi = t104;

    // 0x1408cb649: mov edx, edi
    rdx = t105;

    // 0x1408cb64b: and edx, r13d
    rdx = t106;

    // 0x1408cb64e: or edx, r11d
    rdx = t107;

    // 0x1408cb657: seta r13b
    r13 = t108;

    // 0x1408cb65b: mov r9, qword ptr [rbp - 0x60]
    r9 = v4334;

    // 0x1408cb65f: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4461;

    // 0x1408cb666: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4735;

    // 0x1408cb671: mov r9d, dword ptr [rbp - 0x10]
    r9 = t109;

    // 0x1408cb675: add ecx, r9d
    rcx = t110;

    // 0x1408cb678: neg ecx
    rcx = t111;

    // 0x1408cb682: sete bl
    rbx = t112;

    // 0x1408cb68f: and rsi, rcx
    rsi = t113;

    // 0x1408cb692: mov ecx, ebx
    rcx = t114;

    // 0x1408cb694: and ecx, r9d
    rcx = t115;

    // 0x1408cb697: or ecx, r13d
    rcx = t116;

    // 0x1408cb69a: add eax, edx
    rax = t117;

    // 0x1408cb69c: mov r9d, eax
    r9 = t117;

    // 0x1408cb6a5: and r9d, r12d
    r9 = t118;

    // 0x1408cb6a8: sub eax, r10d
    rax = t119;

    // 0x1408cb6ab: sub eax, ecx
    rax = t120;

    // 0x1408cb6ad: and r12d, eax
    r12 = t121;

    // 0x1408cb6b4: shl rax, 0x2a
    rax = t122;

    // 0x1408cb6b8: or rsi, rax
    rsi = t123;

    // 0x1408cb6bb: mov r12, qword ptr [rbp - 0x78]
    r12 = v4194;

    // 0x1408cb6c3: shr r14, 0x3f
    r14 = t124;

    // 0x1408cb6c7: mov eax, r14d
    rax = t125;

    // 0x1408cb6ca: xor al, r12b
    rax = t126;

    // 0x1408cb6cd: or r14b, r12b
    r14 = v7084;

    // 0x1408cb6d0: xor r14b, al
    r14 = t127;

    // 0x1408cb6d7: seta r12b
    r12 = t128;

    // 0x1408cb6db: and dil, byte ptr [rbp - 0x40]
    rdi = t129;

    // 0x1408cb6df: or r11b, dil
    r11 = t130;

    // 0x1408cb6e2: add edx, r15d
    rdx = t131;

    // 0x1408cb6eb: sete al
    rax = t132;

    // 0x1408cb6ee: and al, r11b
    rax = t133;

    // 0x1408cb6f1: or al, r12b
    rax = t134;

    // 0x1408cb6f4: xor al, r14b
    rax = t135;

    // 0x1408cb6fb: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1408cb702: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6199;

    // 0x1408cb712: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6274;

    // 0x1408cb71b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6545;

    // 0x1408cb724: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6580;

    // 0x1408cb72d: seta dl
    rdx = t136;

    // 0x1408cb730: and bl, byte ptr [rbp - 0x10]
    rbx = t137;

    // 0x1408cb733: or r13b, bl
    r13 = t138;

    // 0x1408cb736: add ecx, r10d
    rcx = t139;

    // 0x1408cb739: neg ecx
    rcx = t140;

    // 0x1408cb741: sete cl
    rcx = t141;

    // 0x1408cb744: and cl, r13b
    rcx = t142;

    // 0x1408cb747: or cl, dl
    rcx = t143;

    // 0x1408cb749: xor cl, al
    rcx = t144;

    // 0x1408cb74b: movzx eax, cl
    rax = t145;

    // 0x1408cb74e: shl rax, 0x3f
    rax = t146;

    // 0x1408cb752: btr rsi, 0x3f
    rsi = t147;

    // 0x1408cb757: or rsi, rax
    rsi = t148;

    // 0x1408cb75a: mov rax, qword ptr [rbp - 0xf0]
    rax = v4114;

    // 0x1408cb761: sub rax, rsi
    rax = t149;

    // 0x1408cb764: imul rax, qword ptr [rbp - 0xa8]
    rax = v7338;

    // 0x1408cb76c: add rax, rsi
    rax = t150;

    // 0x1408cb781: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4840;

    // 0x1408cb79a: mov r11, qword ptr [rbp - 0x28]
    r11 = v5586;

    // 0x1408cb79e: or rdx, r11
    rdx = v7383;

    // 0x1408cb7a1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5659;

    // 0x1408cb7a5: or rdx, rbx
    rdx = v7392;

    // 0x1408cb7a8: or rdx, qword ptr [rbp - 0x68]
    rdx = v6307;

    // 0x1408cb7b6: mov r10, qword ptr [rbp - 0x110]
    r10 = v2792;

    // 0x1408cb7bd: mov rdi, r10
    rdi = v7410;

    // 0x1408cb7da: add r9, rdi
    r9 = v7414;

    // 0x1408cb7e9: add rdi, r10
    rdi = v7438;

    // 0x1408cb7ec: mov r8, qword ptr [rbp - 0x108]
    r8 = v3579;

    // 0x1408cb7f3: lea rdx, [r8 + rdi]
    rdx = v7456;

    // 0x1408cb7fb: add r8, rdi
    r8 = v7460;

    // 0x1408cb7fe: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6032;

    // 0x1408cb809: add r9, rdx
    r9 = v7474;

    // 0x1408cb80c: sub r8, rdx
    r8 = v7464;

    // 0x1408cb80f: mov r15, qword ptr [rbp - 0x30]
    r15 = v6049;

    // 0x1408cb817: add r8, r9
    r8 = v7478;

    // 0x1408cb828: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3880;

    // 0x1408cb82f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4153;

    // 0x1408cb836: sub rdi, rsi
    rdi = t151;

    // 0x1408cb83f: mov r9, rbx
    r9 = v7392;

    // 0x1408cb842: or rdx, rbx
    rdx = v7542;

    // 0x1408cb845: imul rdx, rdi
    rdx = v7532;

    // 0x1408cb849: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4455;

    // 0x1408cb850: sub r8, rsi
    r8 = t152;

    // 0x1408cb853: add rsi, rdx
    rsi = t153;

    // 0x1408cb856: sub r8, rdx
    r8 = t154;

    // 0x1408cb859: sub rdi, rdx
    rdi = t155;

    // 0x1408cb860: add rsi, r8
    rsi = v7572;

    // 0x1408cb863: sub rdi, r8
    rdi = v7588;

    // 0x1408cb86a: add rdi, rsi
    rdi = v7600;

    // 0x1408cb88a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6107;

    // 0x1408cb88e: sub rdi, rdx
    rdi = v7653;

    // 0x1408cb89b: add rdi, rsi
    rdi = t156;

    // 0x1408cb89e: add rdx, qword ptr [rbp - 0x98]
    rdx = v4060;

    // 0x1408cb8b6: add rsi, rdi
    rsi = v7683;

    // 0x1408cb8cb: add rdx, rcx
    rdx = v7714;

    // 0x1408cb8ce: imul rdx, qword ptr [rbp - 0x80]
    rdx = v7716;

    // 0x1408cb8e8: sub rcx, rsi
    rcx = v7728;

    // 0x1408cb8fc: sub rcx, rdi
    rcx = v7750;

    // 0x1408cb910: sub rcx, r8
    rcx = v7772;

    // 0x1408cb924: sub rcx, r9
    rcx = v7794;

    // 0x1408cb92b: add rax, qword ptr [rbp - 0xf8]
    rax = v3838;

    // 0x1408cb935: add rax, rsi
    rax = v7836;

    // 0x1408cb938: add rax, rdi
    rax = v7844;

    // 0x1408cb93b: add rax, r8
    rax = v7852;

    // 0x1408cb93e: add rax, r9
    rax = v7860;

    // 0x1408cb941: add rax, rcx
    rax = v7868;

    // 0x1408cb95b: pop rbp
    rbp = v2057;

    // 0x14049997a: mov rsp, r12
    rsp = v7186;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6514;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7212;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7225;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7238;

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
    r9 = v7350;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7500;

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
    rdx = v7620;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049998a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee77 = t164;
    *(uint8_t*)0x7fff001fee76 = t165;
    *(uint8_t*)0x7fff001fee75 = t166;
    *(uint8_t*)0x7fff001fee74 = t167;
    *(uint8_t*)0x7fff001fee73 = t168;
    *(uint8_t*)0x7fff001fee72 = t169;
    *(uint8_t*)0x7fff001fee71 = t170;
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
    *(uint8_t*)0x7fff001fee97 = t171;
    *(uint8_t*)0x7fff001fee96 = t172;
    *(uint8_t*)0x7fff001fee95 = t173;
    *(uint8_t*)0x7fff001fee94 = t174;
    *(uint8_t*)0x7fff001fee93 = t175;
    *(uint8_t*)0x7fff001fee92 = t176;
    *(uint8_t*)0x7fff001fee91 = t177;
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
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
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
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001fef2f = t192;
    *(uint8_t*)0x7fff001fef2e = t193;
    *(uint8_t*)0x7fff001fef2d = t194;
    *(uint8_t*)0x7fff001fef2c = t195;
    *(uint8_t*)0x7fff001fef2b = t196;
    *(uint8_t*)0x7fff001fef2a = t197;
    *(uint8_t*)0x7fff001fef29 = t198;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t199;
    *(uint8_t*)0x7fff001fef3e = t200;
    *(uint8_t*)0x7fff001fef3d = t201;
    *(uint8_t*)0x7fff001fef3c = t202;
    *(uint8_t*)0x7fff001fef3b = t203;
    *(uint8_t*)0x7fff001fef3a = t204;
    *(uint8_t*)0x7fff001fef39 = t205;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t206;
    *(uint8_t*)0x7fff001fef46 = t207;
    *(uint8_t*)0x7fff001fef45 = t208;
    *(uint8_t*)0x7fff001fef44 = t209;
    *(uint8_t*)0x7fff001fef43 = t210;
    *(uint8_t*)0x7fff001fef42 = t211;
    *(uint8_t*)0x7fff001fef41 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef97 = t220;
    *(uint8_t*)0x7fff001fef96 = t221;
    *(uint8_t*)0x7fff001fef95 = t222;
    *(uint8_t*)0x7fff001fef94 = t223;
    *(uint8_t*)0x7fff001fef93 = t224;
    *(uint8_t*)0x7fff001fef92 = t225;
    *(uint8_t*)0x7fff001fef91 = t226;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t227;
    *(uint8_t*)0x7fff001fef9e = t228;
    *(uint8_t*)0x7fff001fef9d = t229;
    *(uint8_t*)0x7fff001fef9c = t230;
    *(uint8_t*)0x7fff001fef9b = t231;
    *(uint8_t*)0x7fff001fef9a = t232;
    *(uint8_t*)0x7fff001fef99 = t233;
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
    *(uint8_t*)0x7fff001fefb7 = t234;
    *(uint8_t*)0x7fff001fefb6 = t235;
    *(uint8_t*)0x7fff001fefb5 = t236;
    *(uint8_t*)0x7fff001fefb4 = t237;
    *(uint8_t*)0x7fff001fefb3 = t238;
    *(uint8_t*)0x7fff001fefb2 = t239;
    *(uint8_t*)0x7fff001fefb1 = t240;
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

    // 0x1404970c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142139bd3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142139be4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408ca9db: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408ca9f6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x9e;
    *(uint8_t*)0x7fff001fed96 = 0x84;
    *(uint8_t*)0x7fff001fed95 = 0x98;
    *(uint8_t*)0x7fff001fed94 = 0x13;
    *(uint8_t*)0x7fff001fed93 = 0x18;
    *(uint8_t*)0x7fff001fed92 = 0x53;
    *(uint8_t*)0x7fff001fed91 = 0x7c;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1408caa07: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa8ffa3b1fbea0e81;

    // 0x1408caa1a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa8ffa3b1fbea0e82;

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
    *(uint8_t*)0x7fff001fee2f = 0x9e;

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
    *(bytes<0>*)<sym> = t241;

    // 0x1408cac44: and ecx, esi
    *(bytes<0>*)<sym> = t242;

    // 0x1408cac4f: cmp ecx, edi
    *(bytes<0>*)<sym> = t243;

    // 0x1408cac54: add esi, edx
    *(bytes<0>*)<sym> = t244;

    // 0x1408cac63: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t245;
    *(uint8_t*)0x7fff001fedfe = t246;
    *(uint8_t*)0x7fff001fedfd = t247;
    *(uint8_t*)0x7fff001fedfc = t248;
    *(uint8_t*)0x7fff001fedfb = t249;
    *(uint8_t*)0x7fff001fedfa = t250;
    *(uint8_t*)0x7fff001fedf9 = t251;
    *(uint64_t*)0x7fff001fedf8 = v3530;

    // 0x1408cac6e: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t252;

    // 0x1408cac78: and r9d, edx
    *(bytes<0>*)<sym> = t253;

    // 0x1408cac7b: add r9d, edi
    *(bytes<0>*)<sym> = t254;

    // 0x1408cac7e: or esi, r9d
    *(bytes<0>*)<sym> = t255;

    // 0x1408cac92: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t256;

    // 0x1408caca0: movzx edx, dl
    *(bytes<0>*)<sym> = t257;
    *(bytes<0>*)<sym> = t258;

    // 0x1408cad01: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xb728475d446638a9;

    // 0x1408cad04: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1408cad15: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xb728475d446638aa;

    // 0x1408cad1f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3921;

    // 0x1408cad30: cmp r11, r10
    *(bytes<0>*)<sym> = 0xd0567a59ef29008;

    // 0x1408cad37: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3953;

    // 0x1408cad45: cmp r11, r10
    *(bytes<0>*)<sym> = 0xd0567a59ef29007;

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
    *(uint8_t*)0x7fff001fedaf = t259;
    *(uint8_t*)0x7fff001fedae = t260;
    *(uint8_t*)0x7fff001fedad = t261;
    *(uint8_t*)0x7fff001fedac = t262;
    *(uint8_t*)0x7fff001fedab = t263;
    *(uint8_t*)0x7fff001fedaa = t264;
    *(uint8_t*)0x7fff001feda9 = t265;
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
    *(uint8_t*)0x7fff001fedef = t266;
    *(uint8_t*)0x7fff001fedee = t267;
    *(uint8_t*)0x7fff001feded = t268;
    *(uint8_t*)0x7fff001fedec = t269;
    *(uint8_t*)0x7fff001fedeb = t270;
    *(uint8_t*)0x7fff001fedea = t271;
    *(uint8_t*)0x7fff001fede9 = t272;
    *(uint64_t*)0x7fff001fede8 = v4073;

    // 0x1408cada4: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t273;
    *(uint8_t*)0x7fff001fee16 = t274;
    *(uint8_t*)0x7fff001fee15 = t275;
    *(uint8_t*)0x7fff001fee14 = t276;
    *(uint8_t*)0x7fff001fee13 = t277;
    *(uint8_t*)0x7fff001fee12 = t278;
    *(uint8_t*)0x7fff001fee11 = t279;
    *(uint64_t*)0x7fff001fee10 = v4086;

    // 0x1408cadac: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4099;

    // 0x1408cadbe: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t280;
    *(uint8_t*)0x7fff001fed46 = t281;
    *(uint8_t*)0x7fff001fed45 = t282;
    *(uint8_t*)0x7fff001fed44 = t283;
    *(uint8_t*)0x7fff001fed43 = t284;
    *(uint8_t*)0x7fff001fed42 = t285;
    *(uint8_t*)0x7fff001fed41 = t286;
    *(uint64_t*)0x7fff001fed40 = v4114;

    // 0x1408cadcc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t287;
    *(uint8_t*)0x7fff001fedf6 = t288;
    *(uint8_t*)0x7fff001fedf5 = t289;
    *(uint8_t*)0x7fff001fedf4 = t290;
    *(uint8_t*)0x7fff001fedf3 = t291;
    *(uint8_t*)0x7fff001fedf2 = t292;
    *(uint8_t*)0x7fff001fedf1 = t293;
    *(uint64_t*)0x7fff001fedf0 = v4127;

    // 0x1408cadd7: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t294;
    *(uint8_t*)0x7fff001fed56 = t295;
    *(uint8_t*)0x7fff001fed55 = t296;
    *(uint8_t*)0x7fff001fed54 = t297;
    *(uint8_t*)0x7fff001fed53 = t298;
    *(uint8_t*)0x7fff001fed52 = t299;
    *(uint8_t*)0x7fff001fed51 = t300;
    *(uint64_t*)0x7fff001fed50 = v4140;

    // 0x1408cade5: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t301;
    *(uint8_t*)0x7fff001fed36 = t302;
    *(uint8_t*)0x7fff001fed35 = t303;
    *(uint8_t*)0x7fff001fed34 = t304;
    *(uint8_t*)0x7fff001fed33 = t305;
    *(uint8_t*)0x7fff001fed32 = t306;
    *(uint8_t*)0x7fff001fed31 = t307;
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
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v4334;

    // 0x1408caee3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4461;

    // 0x1408cafd5: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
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

    // 0x1408cb463: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t308;
    *(uint8_t*)0x7fff001fedfe = t309;
    *(uint8_t*)0x7fff001fedfd = t310;
    *(uint8_t*)0x7fff001fedfc = t311;
    *(uint8_t*)0x7fff001fedfb = t312;
    *(uint8_t*)0x7fff001fedfa = t313;
    *(uint8_t*)0x7fff001fedf9 = t314;
    *(uint64_t*)0x7fff001fedf8 = v6107;

    // 0x1408cb4a1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xf5;
    *(uint8_t*)0x7fff001fed86 = 0x40;
    *(uint8_t*)0x7fff001fed85 = 0xf5;
    *(uint8_t*)0x7fff001fed84 = 0x23;
    *(uint8_t*)0x7fff001fed83 = 0xca;
    *(uint8_t*)0x7fff001fed82 = 0x30;
    *(uint8_t*)0x7fff001fed81 = 0x93;
    *(uint64_t*)0x7fff001fed80 = v6199;

    // 0x1408cb4cc: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6248;

    // 0x1408cb4d6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t315;
    *(uint8_t*)0x7fff001fee16 = t316;
    *(uint8_t*)0x7fff001fee15 = t317;
    *(uint8_t*)0x7fff001fee14 = t318;
    *(uint8_t*)0x7fff001fee13 = t319;
    *(uint8_t*)0x7fff001fee12 = t320;
    *(uint8_t*)0x7fff001fee11 = t321;
    *(uint64_t*)0x7fff001fee10 = v6274;

    // 0x1408cb4ec: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6307;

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
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6049;

    // 0x1408cb580: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v6545;

    // 0x1408cb599: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t322;
    *(uint8_t*)0x7fff001fedde = t323;
    *(uint8_t*)0x7fff001feddd = t324;
    *(uint8_t*)0x7fff001feddc = t325;
    *(uint8_t*)0x7fff001feddb = t326;
    *(uint8_t*)0x7fff001fedda = t327;
    *(uint8_t*)0x7fff001fedd9 = t328;
    *(uint64_t*)0x7fff001fedd8 = v6580;

    // 0x1408cb5a7: or eax, r14d
    *(bytes<0>*)<sym> = t329;

    // 0x1408cb5aa: lea esi, [r12 + r14]
    *(bytes<0>*)<sym> = t329;

    // 0x1408cb5bc: and ebx, edx
    *(bytes<0>*)<sym> = t330;

    // 0x1408cb5d2: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t331;

    // 0x1408cb5d6: or ecx, edx
    *(bytes<0>*)<sym> = t331;

    // 0x1408cb5db: cmp eax, ebx
    *(bytes<0>*)<sym> = t332;

    // 0x1408cb5e3: cmp esi, ebx
    *(bytes<0>*)<sym> = t332;

    // 0x1408cb5e8: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t333;

    // 0x1408cb5eb: add r10d, r9d
    *(bytes<0>*)<sym> = t334;

    // 0x1408cb5ee: mov r13d, r9d
    *(bytes<0>*)<sym> = t335;

    // 0x1408cb5f4: sub r10d, ecx
    *(bytes<0>*)<sym> = t336;

    // 0x1408cb5f7: sub r10d, eax
    *(bytes<0>*)<sym> = t337;

    // 0x1408cb609: and ebx, eax
    *(bytes<0>*)<sym> = t338;

    // 0x1408cb60b: and r9d, eax
    *(bytes<0>*)<sym> = t339;

    // 0x1408cb61b: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1408cb626: lea eax, [r10 + r15]
    *(bytes<0>*)<sym> = t340;

    // 0x1408cb62a: or r10d, r15d
    *(bytes<0>*)<sym> = t340;

    // 0x1408cb630: cmp edi, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x1408cb636: mov dword ptr [rbp - 0x40], r13d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = v6738;

    // 0x1408cb63a: add edx, r13d
    *(bytes<0>*)<sym> = t342;

    // 0x1408cb63f: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t343;

    // 0x1408cb649: mov edx, edi
    *(bytes<0>*)<sym> = t344;

    // 0x1408cb64b: and edx, r13d
    *(bytes<0>*)<sym> = t345;

    // 0x1408cb64e: or edx, r11d
    *(bytes<0>*)<sym> = t346;

    // 0x1408cb654: cmp r9d, ebx
    *(bytes<0>*)<sym> = t347;

    // 0x1408cb66d: mov qword ptr [r12 + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6927;

    // 0x1408cb671: mov r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t333;

    // 0x1408cb675: add ecx, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x1408cb678: neg ecx
    *(bytes<0>*)<sym> = t349;

    // 0x1408cb67c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t350;

    // 0x1408cb692: mov ecx, ebx
    *(bytes<0>*)<sym> = t351;

    // 0x1408cb694: and ecx, r9d
    *(bytes<0>*)<sym> = t352;

    // 0x1408cb697: or ecx, r13d
    *(bytes<0>*)<sym> = t353;

    // 0x1408cb69a: add eax, edx
    *(bytes<0>*)<sym> = t354;

    // 0x1408cb6a5: and r9d, r12d
    *(bytes<0>*)<sym> = t355;

    // 0x1408cb6a8: sub eax, r10d
    *(bytes<0>*)<sym> = t356;

    // 0x1408cb6ab: sub eax, ecx
    *(bytes<0>*)<sym> = t357;

    // 0x1408cb6ad: and r12d, eax
    *(bytes<0>*)<sym> = t358;

    // 0x1408cb6b0: mov dword ptr [rbp - 0x60], r12d
    *(uint8_t*)0x7fff001fedd3 = t359;
    *(uint8_t*)0x7fff001fedd2 = t360;
    *(uint8_t*)0x7fff001fedd1 = t361;
    *(uint32_t*)0x7fff001fedd0 = v7046;

    // 0x1408cb6c7: mov eax, r14d
    *(bytes<0>*)<sym> = t362;

    // 0x1408cb6d3: cmp dword ptr [rbp - 0x48], r9d
    *(bytes<0>*)<sym> = t363;

    // 0x1408cb6e2: add edx, r15d
    *(bytes<0>*)<sym> = t364;

    // 0x1408cb6e5: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t365;

    // 0x1408cb6f7: cmp dword ptr [rbp - 0x60], r9d
    *(bytes<0>*)<sym> = t366;

    // 0x1408cb709: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xf5;
    *(uint8_t*)0x7fff001fee46 = 0x40;
    *(uint8_t*)0x7fff001fee45 = 0xf5;
    *(uint8_t*)0x7fff001fee44 = 0x23;
    *(uint8_t*)0x7fff001fee43 = 0xca;
    *(uint8_t*)0x7fff001fee42 = 0x30;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v7188;

    // 0x1408cb70d: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
    *(uint64_t*)0x7fff001fee48 = v6514;

    // 0x1408cb716: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
    *(uint64_t*)0x7fff001fee70 = v7212;

    // 0x1408cb71f: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7225;

    // 0x1408cb728: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t381;
    *(uint8_t*)0x7fff001fee96 = t382;
    *(uint8_t*)0x7fff001fee95 = t383;
    *(uint8_t*)0x7fff001fee94 = t384;
    *(uint8_t*)0x7fff001fee93 = t385;
    *(uint8_t*)0x7fff001fee92 = t386;
    *(uint8_t*)0x7fff001fee91 = t387;
    *(uint64_t*)0x7fff001fee90 = v7238;

    // 0x1408cb736: add ecx, r10d
    *(bytes<0>*)<sym> = t388;

    // 0x1408cb739: neg ecx
    *(bytes<0>*)<sym> = t389;

    // 0x1408cb73b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t390;

    // 0x1408cb74b: movzx eax, cl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x1408cb76f: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t393;
    *(uint8_t*)0x7fff001fef2e = t394;
    *(uint8_t*)0x7fff001fef2d = t395;
    *(uint8_t*)0x7fff001fef2c = t396;
    *(uint8_t*)0x7fff001fef2b = t397;
    *(uint8_t*)0x7fff001fef2a = t398;
    *(uint8_t*)0x7fff001fef29 = t399;
    *(uint64_t*)0x7fff001fef28 = v7350;

    // 0x1408cb81a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7500;

    // 0x1408cb86d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
    *(uint64_t*)0x7fff001fefb0 = v7620;

    // 0x1408cb8b9: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x41;
    *(uint8_t*)0x7fff001fefde = 0x41;
    *(uint8_t*)0x7fff001fefdd = 0x62;
    *(uint8_t*)0x7fff001fefdc = 0x89;
    *(uint8_t*)0x7fff001fefdb = 0x8;
    *(uint8_t*)0x7fff001fefda = 0x99;
    *(uint8_t*)0x7fff001fefd9 = 0x21;
    *(uint64_t*)0x7fff001fefd8 = v7695;

    // 0x14049997d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x140499982;

    // 0x14049998a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x99;
    *(uint64_t*)0x7fff001feff8 = 0x14049998e;

    // 0x16ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

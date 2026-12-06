# Devirtualized pseudocode — chain driver_14049998e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049998e` |
| seed | `0xf540f523ca309371` |
| insns_emulated | `1216` |
| expected_insns | `1004` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1091 |
| raw mem_writes | 1293 |
| stmts after lifting | 2384 |
| constant-only writes before fold | 1383 |
| constant-only writes after fold  | 1383 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 832 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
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
   t68 = (v6058 ^ v6056)
   t69 = (v6060 * v6056)
   t70 = (v6071 >> 0x3c)
   t71 = (v6080 >> 0x20)
   t72 = (v6082 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
   t73 = (v6089 ^ v6067)
   t74 = (v6096 * v6056)
   t75 = (v6103 ^ v5836)
   t76 = (v6125 - v5336)
   t77 = (v6127 - v5599)
   t78 = (v6151 + v6185)
   t79 = (v6218 - v6220)
   t80 = (v6257 + v6220)
   t81 = (v6293 - v6295)
   t82 = (v6295 + v6325)
   t83 = (v6333 - v6340)
   t84 = (v6356 + v6348)
   t85 = (v6325 + v6366)
   t86 = -(v6340)
   t87 = (v6406 - v6366)
   t88 = (v6366 + v6340)
   t89 = -(v6370)
   t90 = zext<?>(v6603)
   t91 = zext<?>(v6611)
   t92 = zext<?>(v6635)
   t93 = (v6668 >> 0x15)
   t94 = zext<?>(v6677)
   t95 = zext<?>(v6680)
   t96 = concat(0x0, (((~(v6697) & ~(v6701)) == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v6729)
   t99 = zext<?>(v6738)
  t100 = zext<?>(v6743)
  t101 = zext<?>(v6752)
  t102 = (v6753 << 0x15)
  t103 = zext<?>(v6779)
  t104 = zext<?>(v6787)
  t105 = (v6820 >> 0x2a)
  t106 = zext<?>(v6829)
  t107 = zext<?>(v6832)
  t108 = concat(0x0, (((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v6864)
  t110 = concat(0x0, ((v6885 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v6889)
  t112 = zext<?>(v6892)
  t113 = zext<?>(v6900)
  t114 = concat(0x0, (((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6942)
  t116 = zext<?>(v6945)
  t117 = zext<?>(v6954)
  t118 = concat(0x0, ((v6975 == 1) ? 0x1 : 0x0))
  t119 = (v6770 & v6979)
  t120 = zext<?>(v6988)
  t121 = zext<?>(v6991)
  t122 = zext<?>(v6999)
  t123 = zext<?>(v7007)
  t124 = zext<?>(v7020)
  t125 = zext<?>(v7028)
  t126 = zext<?>(v7037)
  t127 = zext<?>(v7046)
  t128 = (v7038 << 0x2a)
  t129 = (v6981 | v7061)
  t130 = (v6601 >> 0x3f)
  t131 = zext<?>(v7091)
  t132 = concat(extract<63:8>(v7092), extract<7:0>(v7084))
  t133 = concat(extract<63:8>(v7101), (extract<7:0>(v7101) ^ extract<7:0>(v7084)))
  t134 = concat(0x0, (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((v6885 == 1) ? 0x1 : 0x0) & v6861))
  t136 = concat(0x0, ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861)))
  t137 = zext<?>(v7139)
  t138 = concat(extract<63:8>(v7092), ((v7153 == 1) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v7092), (((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))))
  t140 = concat(extract<63:8>(v7092), ((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v7092), (((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7101) ^ extract<7:0>(v7084))))
  t142 = concat(extract<63:8>(v7238), (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((v6975 == 1) ? 0x1 : 0x0) & v6726))
  t144 = concat(0x0, ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726)))
  t145 = zext<?>(v7267)
  t146 = zext<?>(v7276)
  t147 = concat(extract<63:8>(v7277), ((v7290 == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v7277), (((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))))
  t149 = concat(extract<63:8>(v7277), ((((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)))
  t150 = concat(extract<63:8>(v7277), (((((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) ^ (((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7101) ^ extract<7:0>(v7084)))))
  t151 = zext<?>(v7316)
  t152 = (v7317 << 0x3f)
  t153 = ((extract<0:0>((v7068 >> 0x3f)) == 0) ? v7068 : (v7068 & (v7068 - 0x8000000000000000)))
  t154 = (v7327 | v7319)
  t155 = (v7336 - v7329)
  t156 = (v7346 + v7329)
  t157 = (v7530 - v7528)
  t158 = -(v7528)
  t159 = (v7655 + v7663)
  t160 = (v8042 * v8040)
  t161 = (v8048 >> 0x20)
  t162 = (v8057 >> 0x3c)
  t163 = (v8050 >> (zext<64>(extract<7:0>(v8059)) & 0x3f))
  t164 = (v8066 ^ v8044)
  t165 = (v8073 * v8040)
  t166 = (v8080 ^ v8038)
  t167 = concat(extract<63:8>(v7978), 0x0)
  t168 = (v8095 * v8084)
  t169 = (v8101 ^ v8038)
  t170 = (v8103 ^ v8097)
  t171 = (v8117 * v8084)
  t172 = (v8123 - v8119)
  t173 = (v8253 * v8251)
  t174 = (v8259 >> 0x20)
  t175 = (v8268 >> 0x3c)
  t176 = (v8261 >> (zext<64>(extract<7:0>(v8270)) & 0x3f))
  t177 = (v8277 ^ v8255)
  t178 = (v8286 * v8251)
  t179 = (v8293 ^ v8249)
  t180 = (v8284 * v8297)
  t181 = -(v8304)
  t182 = zext<?>(v8320)
  t183 = zext<?>(v8327)
  t184 = (v8344 * v8297)
  t185 = -(v8346)
  t186 = (v8362 * v8297)
  t187 = -(v8364)
  t188 = (v8380 * v8297)
  t189 = (v8386 ^ v8249)
  t190 = (v8388 ^ v8382)
  t191 = (v8418 * v8297)
  t192 = (v8424 - v8420)
  t193 = (v8508 * v8506)
  t194 = (v8514 >> 0x20)
  t195 = (v8523 >> 0x3c)
  t196 = (v8516 >> (zext<64>(extract<7:0>(v8525)) & 0x3f))
  t197 = (v8532 ^ v8510)
  t198 = (v8541 * v8506)
  t199 = (v8548 ^ v8502)
  t200 = (v8573 * v8552)
  t201 = -(v8575)
  t202 = (v8591 * v8552)
  t203 = (v8597 ^ v8502)
  t204 = (v8599 ^ v8593)
  t205 = (v8613 * v8552)
  t206 = (v8619 - v8615)
  t207 = (v8685 * v8683)
  t208 = (v8691 >> 0x20)
  t209 = (v8700 >> 0x3c)
  t210 = (v8693 >> (zext<64>(extract<7:0>(v8702)) & 0x3f))
  t211 = (v8709 ^ v8687)
  t212 = (v8716 * v8683)
  t213 = (v8723 ^ v8681)
  t214 = (v8734 * v8727)
  t215 = (v8740 ^ v8736)
  t216 = (v8749 * v8727)
  t217 = (v8755 ^ v8751)
  t218 = (v8764 * v8727)
  t219 = (v8770 ^ v8766)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2054)
  t235 = extract<55:48>(v2054)
  t236 = extract<47:40>(v2054)
  t237 = extract<39:32>(v2054)
  t238 = extract<31:24>(v2054)
  t239 = extract<23:16>(v2054)
  t240 = extract<15:8>(v2054)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2053)
  t263 = extract<55:48>(v2053)
  t264 = extract<47:40>(v2053)
  t265 = extract<39:32>(v2053)
  t266 = extract<31:24>(v2053)
  t267 = extract<23:16>(v2053)
  t268 = extract<15:8>(v2053)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2403)
  t284 = extract<55:48>(v2403)
  t285 = extract<47:40>(v2403)
  t286 = extract<39:32>(v2403)
  t287 = extract<31:24>(v2403)
  t288 = extract<23:16>(v2403)
  t289 = extract<15:8>(v2403)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<31:0>((v3530 + v3615))
  t305 = (v3617 & 0x1fffff)
  t306 = (v3622 - 0x598)
  t307 = (extract<31:0>(v3632) + extract<31:0>(v3654))
  t308 = extract<63:56>(v3530)
  t309 = extract<55:48>(v3530)
  t310 = extract<47:40>(v3530)
  t311 = extract<39:32>(v3530)
  t312 = extract<31:24>(v3530)
  t313 = extract<23:16>(v3530)
  t314 = extract<15:8>(v3530)
  t315 = (v3656 & 0x1fffff)
  t316 = (extract<31:0>(v3715) & extract<31:0>(v3654))
  t317 = (v3717 + extract<31:0>(v3694))
  t318 = (v3656 | v3725)
  t319 = (v3734 & 0x1fffff)
  t320 = ((((v3648 == 1) ? 0x1 : 0x0) & ((v3777 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3765))
  t321 = zext<?>(v3795)
  t322 = extract<63:56>(v3880)
  t323 = extract<55:48>(v3880)
  t324 = extract<47:40>(v3880)
  t325 = extract<39:32>(v3880)
  t326 = extract<31:24>(v3880)
  t327 = extract<23:16>(v3880)
  t328 = extract<15:8>(v3880)
  t329 = extract<63:56>(v4073)
  t330 = extract<55:48>(v4073)
  t331 = extract<47:40>(v4073)
  t332 = extract<39:32>(v4073)
  t333 = extract<31:24>(v4073)
  t334 = extract<23:16>(v4073)
  t335 = extract<15:8>(v4073)
  t336 = extract<63:56>(v4086)
  t337 = extract<55:48>(v4086)
  t338 = extract<47:40>(v4086)
  t339 = extract<39:32>(v4086)
  t340 = extract<31:24>(v4086)
  t341 = extract<23:16>(v4086)
  t342 = extract<15:8>(v4086)
  t343 = extract<63:56>(v4114)
  t344 = extract<55:48>(v4114)
  t345 = extract<47:40>(v4114)
  t346 = extract<39:32>(v4114)
  t347 = extract<31:24>(v4114)
  t348 = extract<23:16>(v4114)
  t349 = extract<15:8>(v4114)
  t350 = extract<63:56>(v4127)
  t351 = extract<55:48>(v4127)
  t352 = extract<47:40>(v4127)
  t353 = extract<39:32>(v4127)
  t354 = extract<31:24>(v4127)
  t355 = extract<23:16>(v4127)
  t356 = extract<15:8>(v4127)
  t357 = extract<63:56>(v4140)
  t358 = extract<55:48>(v4140)
  t359 = extract<47:40>(v4140)
  t360 = extract<39:32>(v4140)
  t361 = extract<31:24>(v4140)
  t362 = extract<23:16>(v4140)
  t363 = extract<15:8>(v4140)
  t364 = extract<63:56>(v4153)
  t365 = extract<55:48>(v4153)
  t366 = extract<47:40>(v4153)
  t367 = extract<39:32>(v4153)
  t368 = extract<31:24>(v4153)
  t369 = extract<23:16>(v4153)
  t370 = extract<15:8>(v4153)
  t371 = extract<63:56>(v6107)
  t372 = extract<55:48>(v6107)
  t373 = extract<47:40>(v6107)
  t374 = extract<39:32>(v6107)
  t375 = extract<31:24>(v6107)
  t376 = extract<23:16>(v6107)
  t377 = extract<15:8>(v6107)
  t378 = extract<63:56>(v6274)
  t379 = extract<55:48>(v6274)
  t380 = extract<47:40>(v6274)
  t381 = extract<39:32>(v6274)
  t382 = extract<31:24>(v6274)
  t383 = extract<23:16>(v6274)
  t384 = extract<15:8>(v6274)
  t385 = extract<63:56>(v6580)
  t386 = extract<55:48>(v6580)
  t387 = extract<47:40>(v6580)
  t388 = extract<39:32>(v6580)
  t389 = extract<31:24>(v6580)
  t390 = extract<23:16>(v6580)
  t391 = extract<15:8>(v6580)
  t392 = extract<31:0>(v6601)
  t393 = (v6611 & 0x1fffff)
  t394 = extract<31:0>(v6670)
  t395 = -(v6635)
  t396 = extract<31:0>(v6720)
  t397 = (v6677 + extract<31:0>(v6703))
  t398 = extract<31:0>(v6703)
  t399 = (v6729 - v6680)
  t400 = (v6743 - extract<31:0>(v6720))
  t401 = (v6729 & 0x1fffff)
  t402 = (v6752 & 0x1fffff)
  t403 = extract<31:0>(v6822)
  t404 = -(v6779)
  t405 = (extract<31:0>(v6670) + v6738)
  t406 = (v6864 & 0x1fffff)
  t407 = extract<31:0>(v6887)
  t408 = (v6889 & v6738)
  t409 = (v6892 | extract<31:0>(v6855))
  t410 = (v6787 - v6779)
  t411 = (v6680 + v6942)
  t412 = -(v6945)
  t413 = (v6954 & 0x1fffff)
  t414 = extract<31:0>(v6977)
  t415 = (v6988 & v6942)
  t416 = (v6991 | extract<31:0>(v6923))
  t417 = (v6829 + v6900)
  t418 = (v7007 & 0x1fffff)
  t419 = (v7007 - v6832)
  t420 = (v7028 - v6999)
  t421 = (0x1fffff & v7037)
  t422 = extract<31:24>(v7046)
  t423 = extract<23:16>(v7046)
  t424 = extract<15:8>(v7046)
  t425 = extract<31:0>(v7084)
  t426 = -(v7020)
  t427 = (v6900 + extract<31:0>(v6822))
  t428 = (v7139 & 0x1fffff)
  t429 = (v7046 - v7020)
  t430 = extract<63:56>(v6514)
  t431 = extract<55:48>(v6514)
  t432 = extract<47:40>(v6514)
  t433 = extract<39:32>(v6514)
  t434 = extract<31:24>(v6514)
  t435 = extract<23:16>(v6514)
  t436 = extract<15:8>(v6514)
  t437 = extract<63:56>(v7212)
  t438 = extract<55:48>(v7212)
  t439 = extract<47:40>(v7212)
  t440 = extract<39:32>(v7212)
  t441 = extract<31:24>(v7212)
  t442 = extract<23:16>(v7212)
  t443 = extract<15:8>(v7212)
  t444 = extract<63:56>(v7238)
  t445 = extract<55:48>(v7238)
  t446 = extract<47:40>(v7238)
  t447 = extract<39:32>(v7238)
  t448 = extract<31:24>(v7238)
  t449 = extract<23:16>(v7238)
  t450 = extract<15:8>(v7238)
  t451 = (v6999 + v6832)
  t452 = -(v7267)
  t453 = (v7276 & 0x1fffff)
  t454 = (((((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) ^ (((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7101) ^ extract<7:0>(v7084))))
  t455 = zext<?>(v7315)
  t456 = extract<63:56>(v7350)
  t457 = extract<55:48>(v7350)
  t458 = extract<47:40>(v7350)
  t459 = extract<39:32>(v7350)
  t460 = extract<31:24>(v7350)
  t461 = extract<23:16>(v7350)
  t462 = extract<15:8>(v7350)
  t463 = extract<63:56>(v7620)
  t464 = extract<55:48>(v7620)
  t465 = extract<47:40>(v7620)
  t466 = extract<39:32>(v7620)
  t467 = extract<31:24>(v7620)
  t468 = extract<23:16>(v7620)
  t469 = extract<15:8>(v7620)
  t470 = extract<63:56>(v7948)
  t471 = extract<55:48>(v7948)
  t472 = extract<47:40>(v7948)
  t473 = extract<39:32>(v7948)
  t474 = extract<31:24>(v7948)
  t475 = extract<23:16>(v7948)
  t476 = extract<15:8>(v7948)
  t477 = extract<63:56>(v7978)
  t478 = extract<55:48>(v7978)
  t479 = extract<47:40>(v7978)
  t480 = extract<39:32>(v7978)
  t481 = extract<31:24>(v7978)
  t482 = extract<23:16>(v7978)
  t483 = extract<15:8>(v7978)
  t484 = extract<63:56>(v7964)
  t485 = extract<55:48>(v7964)
  t486 = extract<47:40>(v7964)
  t487 = extract<39:32>(v7964)
  t488 = extract<31:24>(v7964)
  t489 = extract<23:16>(v7964)
  t490 = extract<15:8>(v7964)
  t491 = extract<63:56>(v7940)
  t492 = extract<55:48>(v7940)
  t493 = extract<47:40>(v7940)
  t494 = extract<39:32>(v7940)
  t495 = extract<31:24>(v7940)
  t496 = extract<23:16>(v7940)
  t497 = extract<15:8>(v7940)
  t498 = extract<63:56>(v7962)
  t499 = extract<55:48>(v7962)
  t500 = extract<47:40>(v7962)
  t501 = extract<39:32>(v7962)
  t502 = extract<31:24>(v7962)
  t503 = extract<23:16>(v7962)
  t504 = extract<15:8>(v7962)
  t505 = extract<63:56>(v7980)
  t506 = extract<55:48>(v7980)
  t507 = extract<47:40>(v7980)
  t508 = extract<39:32>(v7980)
  t509 = extract<31:24>(v7980)
  t510 = extract<23:16>(v7980)
  t511 = extract<15:8>(v7980)
  t512 = extract<63:56>(v7970)
  t513 = extract<55:48>(v7970)
  t514 = extract<47:40>(v7970)
  t515 = extract<39:32>(v7970)
  t516 = extract<31:24>(v7970)
  t517 = extract<23:16>(v7970)
  t518 = extract<15:8>(v7970)
  t519 = (extract<31:0>(v8297) * 0xcdddc476)
  t520 = (v8320 ^ 0xffffffff)
  t521 = (v8327 - 0xe2eaae55)
  t522 = extract<63:56>(v8310)
  t523 = extract<55:48>(v8310)
  t524 = extract<47:40>(v8310)
  t525 = extract<39:32>(v8310)
  t526 = extract<31:24>(v8310)
  t527 = extract<23:16>(v8310)
  t528 = extract<15:8>(v8310)
  t529 = extract<63:56>(v8249)
  t530 = extract<55:48>(v8249)
  t531 = extract<47:40>(v8249)
  t532 = extract<39:32>(v8249)
  t533 = extract<31:24>(v8249)
  t534 = extract<23:16>(v8249)
  t535 = extract<15:8>(v8249)
  t536 = extract<63:56>(v8321)
  t537 = extract<55:48>(v8321)
  t538 = extract<47:40>(v8321)
  t539 = extract<39:32>(v8321)
  t540 = extract<31:24>(v8320)
  t541 = extract<23:16>(v8320)
  t542 = extract<15:8>(v8320)
  t543 = extract<63:56>(v8502)
  t544 = extract<55:48>(v8502)
  t545 = extract<47:40>(v8502)
  t546 = extract<39:32>(v8502)
  t547 = extract<31:24>(v8502)
  t548 = extract<23:16>(v8502)
  t549 = extract<15:8>(v8502)
  t550 = extract<63:56>(v8552)
  t551 = extract<55:48>(v8552)
  t552 = extract<47:40>(v8552)
  t553 = extract<39:32>(v8552)
  t554 = extract<31:24>(v8552)
  t555 = extract<23:16>(v8552)
  t556 = extract<15:8>(v8552)
  t557 = (v8757 & v8742)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fe4ce3: mov rax, qword ptr [r12]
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

    // 0x1408cb424: or rcx, r11
    rcx = t66;

    // 0x1408cb42d: sete r13b
    r13 = t67;

    // 0x1408cb43e: mov rbx, r15
    rbx = v5728;

    // 0x1408cb441: xor rbx, r11
    rbx = t68;

    // 0x1408cb444: imul rbx, r11
    rbx = t69;

    // 0x1408cb448: mov rcx, rbx
    rcx = v6067;

    // 0x1408cb44b: shr rcx, 0x3c
    rcx = t70;

    // 0x1408cb44f: mov r15, rbx
    r15 = v6067;

    // 0x1408cb452: shr r15, 0x20
    r15 = t71;

    // 0x1408cb456: shr r15, cl
    r15 = t72;

    // 0x1408cb459: xor r15, rbx
    r15 = t73;

    // 0x1408cb45c: imul r15, r11
    r15 = t74;

    // 0x1408cb460: xor r15, r9
    r15 = t75;

    // 0x1408cb467: mov rcx, r15
    rcx = v6107;

    // 0x1408cb46a: sub rcx, rdx
    rcx = t76;

    // 0x1408cb46d: sub rcx, rax
    rcx = t77;

    // 0x1408cb470: sub rcx, rsi
    rcx = v6135;

    // 0x1408cb473: sub rcx, r10
    rcx = v6143;

    // 0x1408cb47d: add rdi, r10
    rdi = v6159;

    // 0x1408cb497: add rcx, rdx
    rcx = t78;

    // 0x1408cb49e: add rax, rcx
    rax = v6177;

    // 0x1408cb4a8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4086;

    // 0x1408cb4ac: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4127;

    // 0x1408cb4b0: sub rcx, rdx
    rcx = t79;

    // 0x1408cb4bf: or rsi, r13
    rsi = v6241;

    // 0x1408cb4c2: mov rax, rcx
    rax = v6222;

    // 0x1408cb4c5: imul rax, rsi
    rax = v6255;

    // 0x1408cb4c9: mov rdi, rsi
    rdi = v6248;

    // 0x1408cb4d3: add rax, rdx
    rax = t80;

    // 0x1408cb4da: mov rax, rdx
    rax = v6220;

    // 0x1408cb4dd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4073;

    // 0x1408cb4e1: sub rax, rsi
    rax = t81;

    // 0x1408cb4e4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5188;

    // 0x1408cb4e8: or rcx, qword ptr [rbp - 0x80]
    rcx = v5053;

    // 0x1408cb4f0: imul rax, rcx
    rax = v6297;

    // 0x1408cb4fe: mov rdx, r8
    rdx = v5565;

    // 0x1408cb504: add rsi, rax
    rsi = t82;

    // 0x1408cb507: sub rcx, rsi
    rcx = t83;

    // 0x1408cb514: add r8, rcx
    r8 = t84;

    // 0x1408cb517: imul r8, qword ptr [rbp - 0x28]
    r8 = v6358;

    // 0x1408cb51c: add rax, r8
    rax = t85;

    // 0x1408cb525: mov rcx, rdx
    rcx = v6385;

    // 0x1408cb528: mov r12, qword ptr [rbp - 0x78]
    r12 = v4194;

    // 0x1408cb52c: mov rdx, r12
    rdx = v6395;

    // 0x1408cb532: sub rdx, rsi
    rdx = t86;

    // 0x1408cb535: sub rdx, r8
    rdx = t87;

    // 0x1408cb538: add r8, rsi
    r8 = t88;

    // 0x1408cb53b: neg rax
    rax = t89;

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
    rax = t90;

    // 0x1408cb5aa: lea esi, [r12 + r14]
    rsi = t91;

    // 0x1408cb5ae: mov ebx, esi
    rbx = t91;

    // 0x1408cb5bc: and ebx, edx
    rbx = t92;

    // 0x1408cb5c0: mov rcx, r12
    rcx = v6395;

    // 0x1408cb5cb: mov rdx, r14
    rdx = v6601;

    // 0x1408cb5ce: shr rdx, 0x15
    rdx = t93;

    // 0x1408cb5d2: lea r10d, [rcx + rdx]
    r10 = t94;

    // 0x1408cb5d6: or ecx, edx
    rcx = t95;

    // 0x1408cb5dd: seta r9b
    r9 = t96;

    // 0x1408cb5e5: seta al
    rax = t97;

    // 0x1408cb5eb: add r10d, r9d
    r10 = t98;

    // 0x1408cb5ee: mov r13d, r9d
    r13 = t99;

    // 0x1408cb5f1: mov ebx, r10d
    rbx = t98;

    // 0x1408cb5f4: sub r10d, ecx
    r10 = t100;

    // 0x1408cb5f7: sub r10d, eax
    r10 = t101;

    // 0x1408cb5fa: mov r9d, r10d
    r9 = t101;

    // 0x1408cb5fd: shl r10, 0x15
    r10 = t102;

    // 0x1408cb601: or rsi, r10
    rsi = v6763;

    // 0x1408cb609: and ebx, eax
    rbx = t103;

    // 0x1408cb60b: and r9d, eax
    r9 = t104;

    // 0x1408cb60e: mov r10, r12
    r10 = v6395;

    // 0x1408cb61f: mov r15, r14
    r15 = v6601;

    // 0x1408cb622: shr r15, 0x2a
    r15 = t105;

    // 0x1408cb626: lea eax, [r10 + r15]
    rax = t106;

    // 0x1408cb62a: or r10d, r15d
    r10 = t107;

    // 0x1408cb632: seta r11b
    r11 = t108;

    // 0x1408cb63a: add edx, r13d
    rdx = t109;

    // 0x1408cb645: sete dil
    rdi = t110;

    // 0x1408cb649: mov edx, edi
    rdx = t111;

    // 0x1408cb64b: and edx, r13d
    rdx = t112;

    // 0x1408cb64e: or edx, r11d
    rdx = t113;

    // 0x1408cb657: seta r13b
    r13 = t114;

    // 0x1408cb65b: mov r9, qword ptr [rbp - 0x60]
    r9 = v4334;

    // 0x1408cb65f: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4461;

    // 0x1408cb666: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4735;

    // 0x1408cb671: mov r9d, dword ptr [rbp - 0x10]
    r9 = t115;

    // 0x1408cb675: add ecx, r9d
    rcx = t116;

    // 0x1408cb678: neg ecx
    rcx = t117;

    // 0x1408cb682: sete bl
    rbx = t118;

    // 0x1408cb68f: and rsi, rcx
    rsi = t119;

    // 0x1408cb692: mov ecx, ebx
    rcx = t120;

    // 0x1408cb694: and ecx, r9d
    rcx = t121;

    // 0x1408cb697: or ecx, r13d
    rcx = t122;

    // 0x1408cb69a: add eax, edx
    rax = t123;

    // 0x1408cb69c: mov r9d, eax
    r9 = t123;

    // 0x1408cb6a5: and r9d, r12d
    r9 = t124;

    // 0x1408cb6a8: sub eax, r10d
    rax = t125;

    // 0x1408cb6ab: sub eax, ecx
    rax = t126;

    // 0x1408cb6ad: and r12d, eax
    r12 = t127;

    // 0x1408cb6b4: shl rax, 0x2a
    rax = t128;

    // 0x1408cb6b8: or rsi, rax
    rsi = t129;

    // 0x1408cb6bb: mov r12, qword ptr [rbp - 0x78]
    r12 = v4194;

    // 0x1408cb6c3: shr r14, 0x3f
    r14 = t130;

    // 0x1408cb6c7: mov eax, r14d
    rax = t131;

    // 0x1408cb6ca: xor al, r12b
    rax = t132;

    // 0x1408cb6cd: or r14b, r12b
    r14 = v7084;

    // 0x1408cb6d0: xor r14b, al
    r14 = t133;

    // 0x1408cb6d7: seta r12b
    r12 = t134;

    // 0x1408cb6db: and dil, byte ptr [rbp - 0x40]
    rdi = t135;

    // 0x1408cb6df: or r11b, dil
    r11 = t136;

    // 0x1408cb6e2: add edx, r15d
    rdx = t137;

    // 0x1408cb6eb: sete al
    rax = t138;

    // 0x1408cb6ee: and al, r11b
    rax = t139;

    // 0x1408cb6f1: or al, r12b
    rax = t140;

    // 0x1408cb6f4: xor al, r14b
    rax = t141;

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
    rdx = t142;

    // 0x1408cb730: and bl, byte ptr [rbp - 0x10]
    rbx = t143;

    // 0x1408cb733: or r13b, bl
    r13 = t144;

    // 0x1408cb736: add ecx, r10d
    rcx = t145;

    // 0x1408cb739: neg ecx
    rcx = t146;

    // 0x1408cb741: sete cl
    rcx = t147;

    // 0x1408cb744: and cl, r13b
    rcx = t148;

    // 0x1408cb747: or cl, dl
    rcx = t149;

    // 0x1408cb749: xor cl, al
    rcx = t150;

    // 0x1408cb74b: movzx eax, cl
    rax = t151;

    // 0x1408cb74e: shl rax, 0x3f
    rax = t152;

    // 0x1408cb752: btr rsi, 0x3f
    rsi = t153;

    // 0x1408cb757: or rsi, rax
    rsi = t154;

    // 0x1408cb75a: mov rax, qword ptr [rbp - 0xf0]
    rax = v4114;

    // 0x1408cb761: sub rax, rsi
    rax = t155;

    // 0x1408cb764: imul rax, qword ptr [rbp - 0xa8]
    rax = v7338;

    // 0x1408cb76c: add rax, rsi
    rax = t156;

    // 0x1408cb781: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4840;

    // 0x1408cb79a: mov r11, qword ptr [rbp - 0x28]
    r11 = v5586;

    // 0x1408cb79e: or rdx, r11
    rdx = v7383;

    // 0x1408cb7a1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5659;

    // 0x1408cb7a5: or rdx, rbx
    rdx = v7385;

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
    rdi = t157;

    // 0x1408cb83f: mov r9, rbx
    r9 = v7392;

    // 0x1408cb842: or rdx, rbx
    rdx = v7392;

    // 0x1408cb849: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4455;

    // 0x1408cb850: sub r8, rsi
    r8 = t158;

    // 0x1408cb853: add rsi, rdx
    rsi = v7528;

    // 0x1408cb856: sub r8, rdx
    r8 = v7564;

    // 0x1408cb859: sub rdi, rdx
    rdi = v7532;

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
    rdi = t159;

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

    // 0x1408cb8f8: imul rdi, r11
    rdi = v7760;

    // 0x1408cb910: sub rcx, r8
    rcx = v7772;

    // 0x1408cb924: sub rcx, r9
    rcx = v7794;

    // 0x1408cb92b: add rax, qword ptr [rbp - 0xf8]
    rax = v3838;

    // 0x1408cb935: add rax, rsi
    rax = v7836;

    // 0x1408cb93b: add rax, r8
    rax = v7852;

    // 0x1408cb93e: add rax, r9
    rax = v7860;

    // 0x1408cb941: add rax, rcx
    rax = v7868;

    // 0x1408cb95b: pop rbp
    rbp = v2057;

    // 0x1404927ef: mov rsp, r12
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
    rdx = v7620;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7928;

    // 0x14001610f: mov r9, rcx
    r9 = v7928;

    // 0x140016112: imul r9, r8
    r9 = t160;

    // 0x140016116: mov r10, r9
    r10 = v8044;

    // 0x140016119: shr r10, 0x20
    r10 = t161;

    // 0x14001611d: mov rcx, r9
    rcx = v8044;

    // 0x140016120: shr rcx, 0x3c
    rcx = t162;

    // 0x140016124: shr r10, cl
    r10 = t163;

    // 0x140016127: xor r10, r9
    r10 = t164;

    // 0x14001612a: imul r10, r8
    r10 = t165;

    // 0x14001612e: xor r10, rax
    r10 = t166;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t167;

    // 0x140016147: imul rdx, r10
    rdx = t168;

    // 0x140016155: xor rcx, rax
    rcx = t169;

    // 0x140016158: xor rcx, rdx
    rcx = t170;

    // 0x140016165: imul rax, r10
    rax = t171;

    // 0x140016170: sub rdx, rax
    rdx = t172;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8110;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8110;

    // 0x1400bd978: imul rdx, rax
    rdx = t173;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8255;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t174;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8255;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t175;

    // 0x1400bd98a: shr r15, cl
    r15 = t176;

    // 0x1400bd997: xor r15, rdx
    r15 = t177;

    // 0x1400bd99a: imul r15, rax
    r15 = t178;

    // 0x1400bd99e: xor r15, rsi
    r15 = t179;

    // 0x1400bd9a1: imul r14, r15
    r14 = t180;

    // 0x1400bd9ac: neg r14
    r14 = t181;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t182;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t182;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t183;

    // 0x1400bd9d4: imul rax, r15
    rax = t184;

    // 0x1400bd9df: neg rax
    rax = t185;

    // 0x1400bd9f0: imul rax, r15
    rax = t186;

    // 0x1400bd9fb: neg rax
    rax = t187;

    // 0x1400bda0c: imul rax, r15
    rax = t188;

    // 0x1400bda1a: xor r8, rsi
    r8 = t189;

    // 0x1400bda1d: xor r8, rax
    r8 = t190;

    // 0x1400bda3b: imul rax, r15
    rax = t191;

    // 0x1400bda46: sub r10, rax
    r10 = t192;

    // 0x14014ff78: mov rsi, r8
    rsi = v8395;

    // 0x14014ff7b: mov rax, rcx
    rax = v8411;

    // 0x14014ff88: mov r10, rsi
    r10 = v8502;

    // 0x14014ff8b: imul r10, r8
    r10 = t193;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8510;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t194;

    // 0x14014ff96: mov rcx, r10
    rcx = v8510;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t195;

    // 0x14014ff9d: shr rbx, cl
    rbx = t196;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8378;

    // 0x14014ffa3: xor rbx, r10
    rbx = t197;

    // 0x14014ffa6: imul rbx, r8
    rbx = t198;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t199;

    // 0x14014ffb1: or rax, r9
    rax = v8404;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t200;

    // 0x14014ffc9: neg rcx
    rcx = t201;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t202;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t203;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t204;

    // 0x14014fff8: imul rdx, rbx
    rdx = t205;

    // 0x140150003: sub r9, rdx
    r9 = t206;

    // 0x140150006: mov rdx, rax
    rdx = v8566;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v8629;

    // 0x140097d94: mov rax, rcx
    rax = v8606;

    // 0x140097da1: mov r10, rcx
    r10 = v8606;

    // 0x140097da4: imul r10, rdx
    r10 = t207;

    // 0x140097da8: mov rsi, r10
    rsi = v8687;

    // 0x140097dab: shr rsi, 0x20
    rsi = t208;

    // 0x140097daf: mov rcx, r10
    rcx = v8687;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t209;

    // 0x140097db6: shr rsi, cl
    rsi = t210;

    // 0x140097db9: xor rsi, r10
    rsi = t211;

    // 0x140097dbc: imul rsi, rdx
    rsi = t212;

    // 0x140097dc0: xor rsi, rax
    rsi = t213;

    // 0x140097dcd: imul rax, rsi
    rax = t214;

    // 0x140097ddb: xor rcx, rax
    rcx = t215;

    // 0x140097de8: imul rax, rsi
    rax = t216;

    // 0x140097df6: xor r11, rax
    r11 = t217;

    // 0x140097e03: imul rax, rsi
    rax = t218;

    // 0x140097e11: xor rsi, rax
    rsi = t219;

    // 0x140097e14: mov r10, rcx
    r10 = v8742;

    // 0x140097e1c: mov rax, r10
    rax = v8779;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee77 = t227;
    *(uint8_t*)0x7fff001fee76 = t228;
    *(uint8_t*)0x7fff001fee75 = t229;
    *(uint8_t*)0x7fff001fee74 = t230;
    *(uint8_t*)0x7fff001fee73 = t231;
    *(uint8_t*)0x7fff001fee72 = t232;
    *(uint8_t*)0x7fff001fee71 = t233;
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
    *(uint8_t*)0x7fff001fee97 = t234;
    *(uint8_t*)0x7fff001fee96 = t235;
    *(uint8_t*)0x7fff001fee95 = t236;
    *(uint8_t*)0x7fff001fee94 = t237;
    *(uint8_t*)0x7fff001fee93 = t238;
    *(uint8_t*)0x7fff001fee92 = t239;
    *(uint8_t*)0x7fff001fee91 = t240;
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
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t241;
    *(uint8_t*)0x7fff001feece = t242;
    *(uint8_t*)0x7fff001feecd = t243;
    *(uint8_t*)0x7fff001feecc = t244;
    *(uint8_t*)0x7fff001feecb = t245;
    *(uint8_t*)0x7fff001feeca = t246;
    *(uint8_t*)0x7fff001feec9 = t247;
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
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t283;
    *(uint8_t*)0x7fff001fef96 = t284;
    *(uint8_t*)0x7fff001fef95 = t285;
    *(uint8_t*)0x7fff001fef94 = t286;
    *(uint8_t*)0x7fff001fef93 = t287;
    *(uint8_t*)0x7fff001fef92 = t288;
    *(uint8_t*)0x7fff001fef91 = t289;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t290;
    *(uint8_t*)0x7fff001fef9e = t291;
    *(uint8_t*)0x7fff001fef9d = t292;
    *(uint8_t*)0x7fff001fef9c = t293;
    *(uint8_t*)0x7fff001fef9b = t294;
    *(uint8_t*)0x7fff001fef9a = t295;
    *(uint8_t*)0x7fff001fef99 = t296;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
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

    // 0x1404999a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fe4cf4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fe4d05: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408ca9db: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408ca9f6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xe8;
    *(uint8_t*)0x7fff001fed96 = 0x55;
    *(uint8_t*)0x7fff001fed95 = 0x71;
    *(uint8_t*)0x7fff001fed94 = 0x68;
    *(uint8_t*)0x7fff001fed93 = 0xea;
    *(uint8_t*)0x7fff001fed92 = 0x2;
    *(uint8_t*)0x7fff001fed91 = 0xd6;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1408caa07: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf2d07d07cd9968d9;

    // 0x1408caa1a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf2d07d07cd9968da;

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
    *(uint8_t*)0x7fff001fee2f = 0xf6;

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
    *(bytes<0>*)<sym> = t304;

    // 0x1408cac44: and ecx, esi
    *(bytes<0>*)<sym> = t305;

    // 0x1408cac4f: cmp ecx, edi
    *(bytes<0>*)<sym> = t306;

    // 0x1408cac54: add esi, edx
    *(bytes<0>*)<sym> = t307;

    // 0x1408cac63: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t308;
    *(uint8_t*)0x7fff001fedfe = t309;
    *(uint8_t*)0x7fff001fedfd = t310;
    *(uint8_t*)0x7fff001fedfc = t311;
    *(uint8_t*)0x7fff001fedfb = t312;
    *(uint8_t*)0x7fff001fedfa = t313;
    *(uint8_t*)0x7fff001fedf9 = t314;
    *(uint64_t*)0x7fff001fedf8 = v3530;

    // 0x1408cac6e: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t315;

    // 0x1408cac78: and r9d, edx
    *(bytes<0>*)<sym> = t316;

    // 0x1408cac7b: add r9d, edi
    *(bytes<0>*)<sym> = t317;

    // 0x1408cac7e: or esi, r9d
    *(bytes<0>*)<sym> = t318;

    // 0x1408cac92: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t319;

    // 0x1408caca0: movzx edx, dl
    *(bytes<0>*)<sym> = t320;
    *(bytes<0>*)<sym> = t321;

    // 0x1408cad01: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xf920b316159301;

    // 0x1408cad04: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1408cad15: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xf920b316159302;

    // 0x1408cad1f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3921;

    // 0x1408cad30: cmp r11, r10
    *(bytes<0>*)<sym> = 0x56d640fb70a1ea60;

    // 0x1408cad37: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3953;

    // 0x1408cad45: cmp r11, r10
    *(bytes<0>*)<sym> = 0x56d640fb70a1ea5f;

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
    *(uint8_t*)0x7fff001fedaf = t322;
    *(uint8_t*)0x7fff001fedae = t323;
    *(uint8_t*)0x7fff001fedad = t324;
    *(uint8_t*)0x7fff001fedac = t325;
    *(uint8_t*)0x7fff001fedab = t326;
    *(uint8_t*)0x7fff001fedaa = t327;
    *(uint8_t*)0x7fff001feda9 = t328;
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
    *(uint8_t*)0x7fff001fedef = t329;
    *(uint8_t*)0x7fff001fedee = t330;
    *(uint8_t*)0x7fff001feded = t331;
    *(uint8_t*)0x7fff001fedec = t332;
    *(uint8_t*)0x7fff001fedeb = t333;
    *(uint8_t*)0x7fff001fedea = t334;
    *(uint8_t*)0x7fff001fede9 = t335;
    *(uint64_t*)0x7fff001fede8 = v4073;

    // 0x1408cada4: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t336;
    *(uint8_t*)0x7fff001fee16 = t337;
    *(uint8_t*)0x7fff001fee15 = t338;
    *(uint8_t*)0x7fff001fee14 = t339;
    *(uint8_t*)0x7fff001fee13 = t340;
    *(uint8_t*)0x7fff001fee12 = t341;
    *(uint8_t*)0x7fff001fee11 = t342;
    *(uint64_t*)0x7fff001fee10 = v4086;

    // 0x1408cadac: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4099;

    // 0x1408cadbe: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t343;
    *(uint8_t*)0x7fff001fed46 = t344;
    *(uint8_t*)0x7fff001fed45 = t345;
    *(uint8_t*)0x7fff001fed44 = t346;
    *(uint8_t*)0x7fff001fed43 = t347;
    *(uint8_t*)0x7fff001fed42 = t348;
    *(uint8_t*)0x7fff001fed41 = t349;
    *(uint64_t*)0x7fff001fed40 = v4114;

    // 0x1408cadcc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t350;
    *(uint8_t*)0x7fff001fedf6 = t351;
    *(uint8_t*)0x7fff001fedf5 = t352;
    *(uint8_t*)0x7fff001fedf4 = t353;
    *(uint8_t*)0x7fff001fedf3 = t354;
    *(uint8_t*)0x7fff001fedf2 = t355;
    *(uint8_t*)0x7fff001fedf1 = t356;
    *(uint64_t*)0x7fff001fedf0 = v4127;

    // 0x1408cadd7: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t357;
    *(uint8_t*)0x7fff001fed56 = t358;
    *(uint8_t*)0x7fff001fed55 = t359;
    *(uint8_t*)0x7fff001fed54 = t360;
    *(uint8_t*)0x7fff001fed53 = t361;
    *(uint8_t*)0x7fff001fed52 = t362;
    *(uint8_t*)0x7fff001fed51 = t363;
    *(uint64_t*)0x7fff001fed50 = v4140;

    // 0x1408cade5: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t364;
    *(uint8_t*)0x7fff001fed36 = t365;
    *(uint8_t*)0x7fff001fed35 = t366;
    *(uint8_t*)0x7fff001fed34 = t367;
    *(uint8_t*)0x7fff001fed33 = t368;
    *(uint8_t*)0x7fff001fed32 = t369;
    *(uint8_t*)0x7fff001fed31 = t370;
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
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x1;
    *(uint8_t*)0x7fff001fed61 = 0x60;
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
    *(uint8_t*)0x7fff001fedff = t371;
    *(uint8_t*)0x7fff001fedfe = t372;
    *(uint8_t*)0x7fff001fedfd = t373;
    *(uint8_t*)0x7fff001fedfc = t374;
    *(uint8_t*)0x7fff001fedfb = t375;
    *(uint8_t*)0x7fff001fedfa = t376;
    *(uint8_t*)0x7fff001fedf9 = t377;
    *(uint64_t*)0x7fff001fedf8 = v6107;

    // 0x1408cb4a1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x71;
    *(uint8_t*)0x7fff001fed86 = 0x10;
    *(uint8_t*)0x7fff001fed85 = 0x5c;
    *(uint8_t*)0x7fff001fed84 = 0x7;
    *(uint8_t*)0x7fff001fed83 = 0x8d;
    *(uint8_t*)0x7fff001fed82 = 0xae;
    *(uint8_t*)0x7fff001fed81 = 0xe9;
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
    *(uint8_t*)0x7fff001fee17 = t378;
    *(uint8_t*)0x7fff001fee16 = t379;
    *(uint8_t*)0x7fff001fee15 = t380;
    *(uint8_t*)0x7fff001fee14 = t381;
    *(uint8_t*)0x7fff001fee13 = t382;
    *(uint8_t*)0x7fff001fee12 = t383;
    *(uint8_t*)0x7fff001fee11 = t384;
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
    *(uint8_t*)0x7fff001feddf = t385;
    *(uint8_t*)0x7fff001fedde = t386;
    *(uint8_t*)0x7fff001feddd = t387;
    *(uint8_t*)0x7fff001feddc = t388;
    *(uint8_t*)0x7fff001feddb = t389;
    *(uint8_t*)0x7fff001fedda = t390;
    *(uint8_t*)0x7fff001fedd9 = t391;
    *(uint64_t*)0x7fff001fedd8 = v6580;

    // 0x1408cb5a7: or eax, r14d
    *(bytes<0>*)<sym> = t392;

    // 0x1408cb5aa: lea esi, [r12 + r14]
    *(bytes<0>*)<sym> = t392;

    // 0x1408cb5bc: and ebx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x1408cb5d2: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t394;

    // 0x1408cb5d6: or ecx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x1408cb5db: cmp eax, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x1408cb5e3: cmp esi, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x1408cb5e8: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t396;

    // 0x1408cb5eb: add r10d, r9d
    *(bytes<0>*)<sym> = t397;

    // 0x1408cb5ee: mov r13d, r9d
    *(bytes<0>*)<sym> = t398;

    // 0x1408cb5f4: sub r10d, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x1408cb5f7: sub r10d, eax
    *(bytes<0>*)<sym> = t400;

    // 0x1408cb609: and ebx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x1408cb60b: and r9d, eax
    *(bytes<0>*)<sym> = t402;

    // 0x1408cb61b: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1408cb626: lea eax, [r10 + r15]
    *(bytes<0>*)<sym> = t403;

    // 0x1408cb62a: or r10d, r15d
    *(bytes<0>*)<sym> = t403;

    // 0x1408cb630: cmp edi, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x1408cb636: mov dword ptr [rbp - 0x40], r13d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = v6738;

    // 0x1408cb63a: add edx, r13d
    *(bytes<0>*)<sym> = t405;

    // 0x1408cb63f: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t406;

    // 0x1408cb649: mov edx, edi
    *(bytes<0>*)<sym> = t407;

    // 0x1408cb64b: and edx, r13d
    *(bytes<0>*)<sym> = t408;

    // 0x1408cb64e: or edx, r11d
    *(bytes<0>*)<sym> = t409;

    // 0x1408cb654: cmp r9d, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1408cb66d: mov qword ptr [r12 + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6927;

    // 0x1408cb671: mov r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t396;

    // 0x1408cb675: add ecx, r9d
    *(bytes<0>*)<sym> = t411;

    // 0x1408cb678: neg ecx
    *(bytes<0>*)<sym> = t412;

    // 0x1408cb67c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t413;

    // 0x1408cb692: mov ecx, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x1408cb694: and ecx, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x1408cb697: or ecx, r13d
    *(bytes<0>*)<sym> = t416;

    // 0x1408cb69a: add eax, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1408cb6a5: and r9d, r12d
    *(bytes<0>*)<sym> = t418;

    // 0x1408cb6a8: sub eax, r10d
    *(bytes<0>*)<sym> = t419;

    // 0x1408cb6ab: sub eax, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x1408cb6ad: and r12d, eax
    *(bytes<0>*)<sym> = t421;

    // 0x1408cb6b0: mov dword ptr [rbp - 0x60], r12d
    *(uint8_t*)0x7fff001fedd3 = t422;
    *(uint8_t*)0x7fff001fedd2 = t423;
    *(uint8_t*)0x7fff001fedd1 = t424;
    *(uint32_t*)0x7fff001fedd0 = v7046;

    // 0x1408cb6c7: mov eax, r14d
    *(bytes<0>*)<sym> = t425;

    // 0x1408cb6d3: cmp dword ptr [rbp - 0x48], r9d
    *(bytes<0>*)<sym> = t426;

    // 0x1408cb6e2: add edx, r15d
    *(bytes<0>*)<sym> = t427;

    // 0x1408cb6e5: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t428;

    // 0x1408cb6f7: cmp dword ptr [rbp - 0x60], r9d
    *(bytes<0>*)<sym> = t429;

    // 0x1408cb709: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x71;
    *(uint8_t*)0x7fff001fee46 = 0x10;
    *(uint8_t*)0x7fff001fee45 = 0x5c;
    *(uint8_t*)0x7fff001fee44 = 0x7;
    *(uint8_t*)0x7fff001fee43 = 0x8d;
    *(uint8_t*)0x7fff001fee42 = 0xae;
    *(uint8_t*)0x7fff001fee41 = 0xe9;
    *(uint64_t*)0x7fff001fee40 = v7188;

    // 0x1408cb70d: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
    *(uint64_t*)0x7fff001fee48 = v6514;

    // 0x1408cb716: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t437;
    *(uint8_t*)0x7fff001fee76 = t438;
    *(uint8_t*)0x7fff001fee75 = t439;
    *(uint8_t*)0x7fff001fee74 = t440;
    *(uint8_t*)0x7fff001fee73 = t441;
    *(uint8_t*)0x7fff001fee72 = t442;
    *(uint8_t*)0x7fff001fee71 = t443;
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
    *(uint8_t*)0x7fff001fee97 = t444;
    *(uint8_t*)0x7fff001fee96 = t445;
    *(uint8_t*)0x7fff001fee95 = t446;
    *(uint8_t*)0x7fff001fee94 = t447;
    *(uint8_t*)0x7fff001fee93 = t448;
    *(uint8_t*)0x7fff001fee92 = t449;
    *(uint8_t*)0x7fff001fee91 = t450;
    *(uint64_t*)0x7fff001fee90 = v7238;

    // 0x1408cb736: add ecx, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x1408cb739: neg ecx
    *(bytes<0>*)<sym> = t452;

    // 0x1408cb73b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t453;

    // 0x1408cb74b: movzx eax, cl
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x1408cb76f: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t456;
    *(uint8_t*)0x7fff001fef2e = t457;
    *(uint8_t*)0x7fff001fef2d = t458;
    *(uint8_t*)0x7fff001fef2c = t459;
    *(uint8_t*)0x7fff001fef2b = t460;
    *(uint8_t*)0x7fff001fef2a = t461;
    *(uint8_t*)0x7fff001fef29 = t462;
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
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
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

    // 0x1404927f2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x1404927f7;

    // 0x1404927ff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x140492803;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t470;
    *(uint8_t*)0x7fff001feff6 = t471;
    *(uint8_t*)0x7fff001feff5 = t472;
    *(uint8_t*)0x7fff001feff4 = t473;
    *(uint8_t*)0x7fff001feff3 = t474;
    *(uint8_t*)0x7fff001feff2 = t475;
    *(uint8_t*)0x7fff001feff1 = t476;
    *(uint64_t*)0x7fff001feff0 = v7948;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t477;
    *(uint8_t*)0x7fff001fefee = t478;
    *(uint8_t*)0x7fff001fefed = t479;
    *(uint8_t*)0x7fff001fefec = t480;
    *(uint8_t*)0x7fff001fefeb = t481;
    *(uint8_t*)0x7fff001fefea = t482;
    *(uint8_t*)0x7fff001fefe9 = t483;
    *(uint64_t*)0x7fff001fefe8 = v7978;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
    *(uint64_t*)0x7fff001fefb0 = v7964;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fefaf = t491;
    *(uint8_t*)0x7fff001fefae = t492;
    *(uint8_t*)0x7fff001fefad = t493;
    *(uint8_t*)0x7fff001fefac = t494;
    *(uint8_t*)0x7fff001fefab = t495;
    *(uint8_t*)0x7fff001fefaa = t496;
    *(uint8_t*)0x7fff001fefa9 = t497;
    *(uint64_t*)0x7fff001fefa8 = v7940;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fefa7 = t498;
    *(uint8_t*)0x7fff001fefa6 = t499;
    *(uint8_t*)0x7fff001fefa5 = t500;
    *(uint8_t*)0x7fff001fefa4 = t501;
    *(uint8_t*)0x7fff001fefa3 = t502;
    *(uint8_t*)0x7fff001fefa2 = t503;
    *(uint8_t*)0x7fff001fefa1 = t504;
    *(uint64_t*)0x7fff001fefa0 = v7962;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v7938;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8093;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef8f = t505;
    *(uint8_t*)0x7fff001fef8e = t506;
    *(uint8_t*)0x7fff001fef8d = t507;
    *(uint8_t*)0x7fff001fef8c = t508;
    *(uint8_t*)0x7fff001fef8b = t509;
    *(uint8_t*)0x7fff001fef8a = t510;
    *(uint8_t*)0x7fff001fef89 = t511;
    *(uint64_t*)0x7fff001fef88 = v7980;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef87 = t512;
    *(uint8_t*)0x7fff001fef86 = t513;
    *(uint8_t*)0x7fff001fef85 = t514;
    *(uint8_t*)0x7fff001fef84 = t515;
    *(uint8_t*)0x7fff001fef83 = t516;
    *(uint8_t*)0x7fff001fef82 = t517;
    *(uint8_t*)0x7fff001fef81 = t518;
    *(uint64_t*)0x7fff001fef80 = v7970;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef7f = t477;
    *(uint8_t*)0x7fff001fef7e = t478;
    *(uint8_t*)0x7fff001fef7d = t479;
    *(uint8_t*)0x7fff001fef7c = t480;
    *(uint8_t*)0x7fff001fef7b = t481;
    *(uint8_t*)0x7fff001fef7a = t482;
    *(uint8_t*)0x7fff001fef79 = t483;
    *(uint64_t*)0x7fff001fef78 = v8091;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t519;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t521;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xb;
    *(uint8_t*)0x7fff001fef19 = 0xda;
    *(uint64_t*)0x7fff001fef18 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = t522;
    *(uint8_t*)0x7fff001fef16 = t523;
    *(uint8_t*)0x7fff001fef15 = t524;
    *(uint8_t*)0x7fff001fef14 = t525;
    *(uint8_t*)0x7fff001fef13 = t526;
    *(uint8_t*)0x7fff001fef12 = t527;
    *(uint8_t*)0x7fff001fef11 = t528;
    *(uint64_t*)0x7fff001fef10 = v8310;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = t529;
    *(uint8_t*)0x7fff001fef0e = t530;
    *(uint8_t*)0x7fff001fef0d = t531;
    *(uint8_t*)0x7fff001fef0c = t532;
    *(uint8_t*)0x7fff001fef0b = t533;
    *(uint8_t*)0x7fff001fef0a = t534;
    *(uint8_t*)0x7fff001fef09 = t535;
    *(uint64_t*)0x7fff001fef08 = v8249;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = t505;
    *(uint8_t*)0x7fff001fef06 = t506;
    *(uint8_t*)0x7fff001fef05 = t507;
    *(uint8_t*)0x7fff001fef04 = t508;
    *(uint8_t*)0x7fff001fef03 = t509;
    *(uint8_t*)0x7fff001fef02 = t510;
    *(uint8_t*)0x7fff001fef01 = t511;
    *(uint64_t*)0x7fff001fef00 = v7980;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = t536;
    *(uint8_t*)0x7fff001feefe = t537;
    *(uint8_t*)0x7fff001feefd = t538;
    *(uint8_t*)0x7fff001feefc = t539;
    *(uint8_t*)0x7fff001feefb = t540;
    *(uint8_t*)0x7fff001feefa = t541;
    *(uint8_t*)0x7fff001feef9 = t542;
    *(uint64_t*)0x7fff001feef8 = v8321;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = t543;
    *(uint8_t*)0x7fff001feec6 = t544;
    *(uint8_t*)0x7fff001feec5 = t545;
    *(uint8_t*)0x7fff001feec4 = t546;
    *(uint8_t*)0x7fff001feec3 = t547;
    *(uint8_t*)0x7fff001feec2 = t548;
    *(uint8_t*)0x7fff001feec1 = t549;
    *(uint64_t*)0x7fff001feec0 = v8502;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8539;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = t550;
    *(uint8_t*)0x7fff001feeb6 = t551;
    *(uint8_t*)0x7fff001feeb5 = t552;
    *(uint8_t*)0x7fff001feeb4 = t553;
    *(uint8_t*)0x7fff001feeb3 = t554;
    *(uint8_t*)0x7fff001feeb2 = t555;
    *(uint8_t*)0x7fff001feeb1 = t556;
    *(uint64_t*)0x7fff001feeb0 = v8552;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t557;
```

# Devirtualized pseudocode — chain driver_1403bf3c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bf3c1` |
| seed | `0xe4b04e8670d2941` |
| insns_emulated | `3273` |
| expected_insns | `789` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 782 |
| raw mem_writes | 5871 |
| stmts after lifting | 1967 |
| constant-only writes before fold | 1199 |
| constant-only writes after fold  | 1199 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 563 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258b6
```

## CSE common sub-expressions

```
    t1 = (v5229 * v5231)
    t2 = (v5463 - v5465)
    t3 = zext<?>(v5504)
    t4 = zext<?>(v5512)
    t5 = zext<?>(v5536)
    t6 = (v5553 >> 0x15)
    t7 = zext<?>(v5582)
    t8 = zext<?>(v5585)
    t9 = concat(0x0, (((~(v5602) & ~(v5606)) == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((~(v5619) & ~(v5623)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v5634)
   t12 = zext<?>(v5645)
   t13 = zext<?>(v5654)
   t14 = (v5655 << 0x15)
   t15 = zext<?>(v5679)
   t16 = zext<?>(v5687)
   t17 = (v5555 >> 0x2a)
   t18 = zext<?>(v5736)
   t19 = zext<?>(v5739)
   t20 = concat(0x0, (((~(v5756) & ~(v5760)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v5781)
   t22 = zext<?>(v5791)
   t23 = concat(0x0, ((v5812 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v5816)
   t25 = zext<?>(v5819)
   t26 = zext<?>(v5827)
   t27 = concat(0x0, (((~(v5844) & ~(v5848)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5852)
   t29 = zext<?>(v5855)
   t30 = zext<?>(v5864)
   t31 = concat(0x0, ((v5885 == 1) ? 0x1 : 0x0))
   t32 = (v5889 & v5672)
   t33 = zext<?>(v5898)
   t34 = zext<?>(v5901)
   t35 = zext<?>(v5909)
   t36 = zext<?>(v5917)
   t37 = zext<?>(v5928)
   t38 = zext<?>(v5936)
   t39 = zext<?>(v5945)
   t40 = zext<?>(v5954)
   t41 = (v5946 << 0x2a)
   t42 = (v5891 | v5962)
   t43 = (v5985 >> 0x3f)
   t44 = zext<?>(v5994)
   t45 = concat(extract<63:8>(v5995), extract<7:0>(v5987))
   t46 = concat(extract<63:8>(v6004), (extract<7:0>(v6004) ^ extract<7:0>(v5987)))
   t47 = concat(0x0, (((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, (((v5812 == 1) ? 0x1 : 0x0) & v5788))
   t49 = concat(0x0, ((((~(v5756) & ~(v5760)) == 1) ? 0x1 : 0x0) | (((v5812 == 1) ? 0x1 : 0x0) & v5788)))
   t50 = zext<?>(v6042)
   t51 = concat(extract<63:8>(v6043), ((v6056 == 1) ? 0x1 : 0x0))
   t52 = concat(extract<63:8>(v6043), (((v6056 == 1) ? 0x1 : 0x0) & ((((~(v5756) & ~(v5760)) == 1) ? 0x1 : 0x0) | (((v5812 == 1) ? 0x1 : 0x0) & v5788))))
   t53 = concat(extract<63:8>(v6043), ((((v6056 == 1) ? 0x1 : 0x0) & ((((~(v5756) & ~(v5760)) == 1) ? 0x1 : 0x0) | (((v5812 == 1) ? 0x1 : 0x0) & v5788))) | (((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0)))
   t54 = concat(extract<63:8>(v6043), (((((v6056 == 1) ? 0x1 : 0x0) & ((((~(v5756) & ~(v5760)) == 1) ? 0x1 : 0x0) | (((v5812 == 1) ? 0x1 : 0x0) & v5788))) | (((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6004) ^ extract<7:0>(v5987))))
   t55 = concat(extract<63:8>(v6004), (((~(v6083) & ~(v6087)) == 1) ? 0x1 : 0x0))
   t56 = concat(0x0, (((v5885 == 1) ? 0x1 : 0x0) & (((~(v5619) & ~(v5623)) == 1) ? 0x1 : 0x0)))
   t57 = concat(0x0, ((((~(v5844) & ~(v5848)) == 1) ? 0x1 : 0x0) | (((v5885 == 1) ? 0x1 : 0x0) & (((~(v5619) & ~(v5623)) == 1) ? 0x1 : 0x0))))
   t58 = zext<?>(v6105)
   t59 = zext<?>(v6114)
   t60 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, (((v6128 == 1) ? 0x1 : 0x0) & ((((~(v5844) & ~(v5848)) == 1) ? 0x1 : 0x0) | (((v5885 == 1) ? 0x1 : 0x0) & (((~(v5619) & ~(v5623)) == 1) ? 0x1 : 0x0)))))
   t62 = concat(0x0, ((((v6128 == 1) ? 0x1 : 0x0) & ((((~(v5844) & ~(v5848)) == 1) ? 0x1 : 0x0) | (((v5885 == 1) ? 0x1 : 0x0) & (((~(v5619) & ~(v5623)) == 1) ? 0x1 : 0x0)))) | (((~(v6083) & ~(v6087)) == 1) ? 0x1 : 0x0)))
   t63 = concat(0x0, (((((v6128 == 1) ? 0x1 : 0x0) & ((((~(v5844) & ~(v5848)) == 1) ? 0x1 : 0x0) | (((v5885 == 1) ? 0x1 : 0x0) & (((~(v5619) & ~(v5623)) == 1) ? 0x1 : 0x0)))) | (((~(v6083) & ~(v6087)) == 1) ? 0x1 : 0x0)) ^ (((((v6056 == 1) ? 0x1 : 0x0) & ((((~(v5756) & ~(v5760)) == 1) ? 0x1 : 0x0) | (((v5812 == 1) ? 0x1 : 0x0) & v5788))) | (((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6004) ^ extract<7:0>(v5987)))))
   t64 = zext<?>(v6154)
   t65 = (v6155 << 0x3f)
   t66 = ((extract<0:0>((v5969 >> 0x3f)) == 0) ? v5969 : (v5969 & (v5969 - 0x8000000000000000)))
   t67 = (v6165 | v6157)
   t68 = (v6174 - v6167)
   t69 = (v6200 - v6167)
   t70 = concat(extract<63:8>(v5995), 0x1)
   t71 = concat(extract<63:8>(v6283), 0x1)
   t72 = (v6926 * v6924)
   t73 = (v6932 >> 0x20)
   t74 = (v6941 >> 0x3c)
   t75 = (v6934 >> (zext<64>(extract<7:0>(v6943)) & 0x3f))
   t76 = (v6950 ^ v6928)
   t77 = (v6959 * v6924)
   t78 = (v6966 ^ v6920)
   t79 = (v6991 * v6970)
   t80 = -(v6993)
   t81 = (v7009 * v6970)
   t82 = (v7015 ^ v6920)
   t83 = (v7017 ^ v7011)
   t84 = (v7031 * v6970)
   t85 = (v7037 - v7033)
   t86 = extract<63:56>(v2048)
   t87 = extract<55:48>(v2048)
   t88 = extract<47:40>(v2048)
   t89 = extract<39:32>(v2048)
   t90 = extract<31:24>(v2048)
   t91 = extract<23:16>(v2048)
   t92 = extract<15:8>(v2048)
   t93 = extract<63:56>(v2050)
   t94 = extract<55:48>(v2050)
   t95 = extract<47:40>(v2050)
   t96 = extract<39:32>(v2050)
   t97 = extract<31:24>(v2050)
   t98 = extract<23:16>(v2050)
   t99 = extract<15:8>(v2050)
  t100 = extract<63:56>(v2054)
  t101 = extract<55:48>(v2054)
  t102 = extract<47:40>(v2054)
  t103 = extract<39:32>(v2054)
  t104 = extract<31:24>(v2054)
  t105 = extract<23:16>(v2054)
  t106 = extract<15:8>(v2054)
  t107 = extract<63:56>(v2058)
  t108 = extract<55:48>(v2058)
  t109 = extract<47:40>(v2058)
  t110 = extract<39:32>(v2058)
  t111 = extract<31:24>(v2058)
  t112 = extract<23:16>(v2058)
  t113 = extract<15:8>(v2058)
  t114 = extract<63:56>(v2056)
  t115 = extract<55:48>(v2056)
  t116 = extract<47:40>(v2056)
  t117 = extract<39:32>(v2056)
  t118 = extract<31:24>(v2056)
  t119 = extract<23:16>(v2056)
  t120 = extract<15:8>(v2056)
  t121 = extract<63:56>(v2051)
  t122 = extract<55:48>(v2051)
  t123 = extract<47:40>(v2051)
  t124 = extract<39:32>(v2051)
  t125 = extract<31:24>(v2051)
  t126 = extract<23:16>(v2051)
  t127 = extract<15:8>(v2051)
  t128 = extract<63:56>(v2053)
  t129 = extract<55:48>(v2053)
  t130 = extract<47:40>(v2053)
  t131 = extract<39:32>(v2053)
  t132 = extract<31:24>(v2053)
  t133 = extract<23:16>(v2053)
  t134 = extract<15:8>(v2053)
  t135 = extract<63:56>(v2055)
  t136 = extract<55:48>(v2055)
  t137 = extract<47:40>(v2055)
  t138 = extract<39:32>(v2055)
  t139 = extract<31:24>(v2055)
  t140 = extract<23:16>(v2055)
  t141 = extract<15:8>(v2055)
  t142 = extract<63:56>(v2057)
  t143 = extract<55:48>(v2057)
  t144 = extract<47:40>(v2057)
  t145 = extract<39:32>(v2057)
  t146 = extract<31:24>(v2057)
  t147 = extract<23:16>(v2057)
  t148 = extract<15:8>(v2057)
  t149 = extract<63:56>(v2403)
  t150 = extract<55:48>(v2403)
  t151 = extract<47:40>(v2403)
  t152 = extract<39:32>(v2403)
  t153 = extract<31:24>(v2403)
  t154 = extract<23:16>(v2403)
  t155 = extract<15:8>(v2403)
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v4297)
  t171 = extract<55:48>(v4297)
  t172 = extract<47:40>(v4297)
  t173 = extract<39:32>(v4297)
  t174 = extract<31:24>(v4297)
  t175 = extract<23:16>(v4297)
  t176 = extract<15:8>(v4297)
  t177 = extract<63:56>(v4310)
  t178 = extract<55:48>(v4310)
  t179 = extract<47:40>(v4310)
  t180 = extract<39:32>(v4310)
  t181 = extract<31:24>(v4310)
  t182 = extract<23:16>(v4310)
  t183 = extract<15:8>(v4310)
  t184 = extract<63:56>(v4323)
  t185 = extract<55:48>(v4323)
  t186 = extract<47:40>(v4323)
  t187 = extract<39:32>(v4323)
  t188 = extract<31:24>(v4323)
  t189 = extract<23:16>(v4323)
  t190 = extract<15:8>(v4323)
  t191 = extract<63:56>(v4336)
  t192 = extract<55:48>(v4336)
  t193 = extract<47:40>(v4336)
  t194 = extract<39:32>(v4336)
  t195 = extract<31:24>(v4336)
  t196 = extract<23:16>(v4336)
  t197 = extract<15:8>(v4336)
  t198 = extract<63:56>(v4349)
  t199 = extract<55:48>(v4349)
  t200 = extract<47:40>(v4349)
  t201 = extract<39:32>(v4349)
  t202 = extract<31:24>(v4349)
  t203 = extract<23:16>(v4349)
  t204 = extract<15:8>(v4349)
  t205 = extract<63:56>(v4362)
  t206 = extract<55:48>(v4362)
  t207 = extract<47:40>(v4362)
  t208 = extract<39:32>(v4362)
  t209 = extract<31:24>(v4362)
  t210 = extract<23:16>(v4362)
  t211 = extract<15:8>(v4362)
  t212 = extract<63:56>(v4375)
  t213 = extract<55:48>(v4375)
  t214 = extract<47:40>(v4375)
  t215 = extract<39:32>(v4375)
  t216 = extract<31:24>(v4375)
  t217 = extract<23:16>(v4375)
  t218 = extract<15:8>(v4375)
  t219 = extract<63:56>(v5479)
  t220 = extract<55:48>(v5479)
  t221 = extract<47:40>(v5479)
  t222 = extract<39:32>(v5479)
  t223 = extract<31:24>(v5479)
  t224 = extract<23:16>(v5479)
  t225 = extract<15:8>(v5479)
  t226 = extract<31:0>(v5502)
  t227 = (v5512 & 0x1fffff)
  t228 = extract<31:0>(v5557)
  t229 = -(v5536)
  t230 = (((~(v5619) & ~(v5623)) == 1) ? 0x1 : 0x0)
  t231 = extract<31:0>(v5625)
  t232 = (v5582 + extract<31:0>(v5608))
  t233 = (v5634 - v5585)
  t234 = (v5645 - extract<31:0>(v5625))
  t235 = (v5634 & 0x1fffff)
  t236 = (v5654 & 0x1fffff)
  t237 = extract<63:56>(v5718)
  t238 = extract<55:48>(v5718)
  t239 = extract<47:40>(v5718)
  t240 = extract<39:32>(v5718)
  t241 = extract<31:24>(v5718)
  t242 = extract<23:16>(v5718)
  t243 = extract<15:8>(v5718)
  t244 = extract<31:0>(v5718)
  t245 = -(v5679)
  t246 = extract<31:0>(v5608)
  t247 = (((~(v5602) & ~(v5606)) == 1) ? 0x1 : 0x0)
  t248 = (extract<31:0>(v5557) + extract<31:0>(v5608))
  t249 = (v5791 & 0x1fffff)
  t250 = extract<31:0>(v5814)
  t251 = (v5816 & v5781)
  t252 = (v5819 | extract<31:0>(v5762))
  t253 = (v5687 - v5679)
  t254 = (v5585 + v5852)
  t255 = -(v5855)
  t256 = (v5864 & 0x1fffff)
  t257 = extract<31:0>(v5887)
  t258 = (v5898 & v5852)
  t259 = (v5901 | extract<31:0>(v5850))
  t260 = (v5736 + v5827)
  t261 = (v5917 & 0x1fffff)
  t262 = (v5917 - v5739)
  t263 = (v5936 - v5909)
  t264 = (0x1fffff & v5945)
  t265 = extract<31:0>(v5987)
  t266 = -(v5928)
  t267 = (v5827 + extract<31:0>(v5718))
  t268 = (v6042 & 0x1fffff)
  t269 = (v5954 - v5928)
  t270 = (v5909 + v5739)
  t271 = -(v6105)
  t272 = (v6114 & 0x1fffff)
  t273 = (((((v6128 == 1) ? 0x1 : 0x0) & ((((~(v5844) & ~(v5848)) == 1) ? 0x1 : 0x0) | (((v5885 == 1) ? 0x1 : 0x0) & (((~(v5619) & ~(v5623)) == 1) ? 0x1 : 0x0)))) | (((~(v6083) & ~(v6087)) == 1) ? 0x1 : 0x0)) ^ (((((v6056 == 1) ? 0x1 : 0x0) & ((((~(v5756) & ~(v5760)) == 1) ? 0x1 : 0x0) | (((v5812 == 1) ? 0x1 : 0x0) & v5788))) | (((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6004) ^ extract<7:0>(v5987))))
  t274 = zext<?>(v6153)
  t275 = extract<63:56>(v6283)
  t276 = extract<55:48>(v6283)
  t277 = extract<47:40>(v6283)
  t278 = extract<39:32>(v6283)
  t279 = extract<31:24>(v6283)
  t280 = extract<23:16>(v6283)
  t281 = extract<15:8>(v6283)
  t282 = extract<63:56>(v6198)
  t283 = extract<55:48>(v6198)
  t284 = extract<47:40>(v6198)
  t285 = extract<39:32>(v6198)
  t286 = extract<31:24>(v6198)
  t287 = extract<23:16>(v6198)
  t288 = extract<15:8>(v6198)
  t289 = extract<63:56>(v6222)
  t290 = extract<55:48>(v6222)
  t291 = extract<47:40>(v6222)
  t292 = extract<39:32>(v6222)
  t293 = extract<31:24>(v6222)
  t294 = extract<23:16>(v6222)
  t295 = extract<15:8>(v6222)
  t296 = extract<63:56>(v6798)
  t297 = extract<55:48>(v6798)
  t298 = extract<47:40>(v6798)
  t299 = extract<39:32>(v6798)
  t300 = extract<31:24>(v6798)
  t301 = extract<23:16>(v6798)
  t302 = extract<15:8>(v6798)
  t303 = extract<63:56>(v6806)
  t304 = extract<55:48>(v6806)
  t305 = extract<47:40>(v6806)
  t306 = extract<39:32>(v6806)
  t307 = extract<31:24>(v6806)
  t308 = extract<23:16>(v6806)
  t309 = extract<15:8>(v6806)
  t310 = extract<63:56>(v6838)
  t311 = extract<55:48>(v6838)
  t312 = extract<47:40>(v6838)
  t313 = extract<39:32>(v6838)
  t314 = extract<31:24>(v6838)
  t315 = extract<23:16>(v6838)
  t316 = extract<15:8>(v6838)
  t317 = extract<7:0>(v6984)
  t318 = (0x2 * extract<7:0>(v6984))
  t319 = (0x3 * extract<7:0>(v6984))
  t320 = (0x4 * extract<7:0>(v6984))
  t321 = (0x5 * extract<7:0>(v6984))
  t322 = (0x6 * extract<7:0>(v6984))
  t323 = (0x7 * extract<7:0>(v6984))
  t324 = (0x8 * extract<7:0>(v6984))
  t325 = (0x9 * extract<7:0>(v6984))
  t326 = (0xa * extract<7:0>(v6984))
  t327 = (0xb * extract<7:0>(v6984))
  t328 = (0xc * extract<7:0>(v6984))
  t329 = (0xd * extract<7:0>(v6984))
  t330 = (0xe * extract<7:0>(v6984))
  t331 = (0xf * extract<7:0>(v6984))
  t332 = (0x10 * extract<7:0>(v6984))
  t333 = (0x11 * extract<7:0>(v6984))
  t334 = (0x12 * extract<7:0>(v6984))
  t335 = (0x13 * extract<7:0>(v6984))
  t336 = (0x14 * extract<7:0>(v6984))
  t337 = (0x15 * extract<7:0>(v6984))
  t338 = (0x16 * extract<7:0>(v6984))
  t339 = (0x17 * extract<7:0>(v6984))
  t340 = (0x18 * extract<7:0>(v6984))
  t341 = (0x19 * extract<7:0>(v6984))
  t342 = (0x1a * extract<7:0>(v6984))
  t343 = (0x1b * extract<7:0>(v6984))
  t344 = (0x1c * extract<7:0>(v6984))
  t345 = (0x1d * extract<7:0>(v6984))
  t346 = (0x1e * extract<7:0>(v6984))
  t347 = (0x1f * extract<7:0>(v6984))
  t348 = (0x20 * extract<7:0>(v6984))
  t349 = (0x21 * extract<7:0>(v6984))
  t350 = (0x22 * extract<7:0>(v6984))
  t351 = (0x23 * extract<7:0>(v6984))
  t352 = (0x24 * extract<7:0>(v6984))
  t353 = (0x25 * extract<7:0>(v6984))
  t354 = (0x26 * extract<7:0>(v6984))
  t355 = (0x27 * extract<7:0>(v6984))
  t356 = (0x28 * extract<7:0>(v6984))
  t357 = (0x29 * extract<7:0>(v6984))
  t358 = (0x2a * extract<7:0>(v6984))
  t359 = (0x2b * extract<7:0>(v6984))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b062af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d7225e: mov rbp, rsp
    rbp = v2770;

    // 0x140d72268: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140d72270: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140d722aa: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140d722b9: mov rcx, rax
    rcx = v2842;

    // 0x140d722d7: add r10, rdx
    r10 = v2874;

    // 0x140d72302: add rbx, rcx
    rbx = v2943;

    // 0x140d72328: mov rdx, r9
    rdx = v2838;

    // 0x140d72339: mov rax, rdx
    rax = v3015;

    // 0x140d72340: or rcx, rax
    rcx = v2982;

    // 0x140d72343: mov rax, r9
    rax = v2838;

    // 0x140d7236e: or rax, r8
    rax = v3088;

    // 0x140d7237b: mov r8, r9
    r8 = v2838;

    // 0x140d7237e: xor r8, rsi
    r8 = v3102;

    // 0x140d72385: mov rcx, r8
    rcx = v3113;

    // 0x140d7238c: mov rdx, r8
    rdx = v3113;

    // 0x140d72393: shr rdx, cl
    rdx = v3128;

    // 0x140d723a3: mov r11, r9
    r11 = v2838;

    // 0x140d723a6: xor r11, r8
    r11 = v3149;

    // 0x140d723ad: mov rcx, r11
    rcx = v3160;

    // 0x140d723b4: mov r14, r11
    r14 = v3160;

    // 0x140d723d6: mov r8, r9
    r8 = v2838;

    // 0x140d723d9: xor r8, rsi
    r8 = v3211;

    // 0x140d723e0: mov rcx, r8
    rcx = v3222;

    // 0x140d723e7: mov r11, r8
    r11 = v3222;

    // 0x140d72408: mov r13, r14
    r13 = v3200;

    // 0x140d7241c: mov rdx, rax
    rdx = v3095;

    // 0x140d72428: or r8, rcx
    r8 = v3253;

    // 0x140d72439: mov r11, r9
    r11 = v2838;

    // 0x140d7243c: xor r11, r8
    r11 = v3328;

    // 0x140d72443: mov rcx, r11
    rcx = v3339;

    // 0x140d7244a: mov r14, r11
    r14 = v3339;

    // 0x140d7247f: imul r13, rcx
    r13 = v3409;

    // 0x140d72483: mov r14, rcx
    r14 = v3400;

    // 0x140d724c4: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140d724f1: sub rcx, rax
    rcx = v3529;

    // 0x140d72501: imul r8, r14
    r8 = v3517;

    // 0x140d7250b: add r11, rax
    r11 = v3567;

    // 0x140d72512: add r11, rsi
    r11 = v3575;

    // 0x140d7251c: mov rcx, r9
    rcx = v2838;

    // 0x140d7252d: mov rax, rcx
    rax = v3608;

    // 0x140d72533: mov rsi, rax
    rsi = v3619;

    // 0x140d72548: mov r8, rdi
    r8 = v2794;

    // 0x140d72586: add rax, rsi
    rax = v3624;

    // 0x140d72596: mov r14, rax
    r14 = v3715;

    // 0x140d7259c: add r14, r14
    r14 = v3735;

    // 0x140d7259f: lea rdi, [rax + rsi]
    rdi = v3731;

    // 0x140d725a3: mov r11, rdi
    r11 = v3750;

    // 0x140d725a6: sub rdi, r14
    rdi = v3750;

    // 0x140d725a9: mov r14, rax
    r14 = v3715;

    // 0x140d725f9: mov rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x140d72624: sub rdx, rsi
    rdx = v3933;

    // 0x140d72634: add rsi, rax
    rsi = v3898;

    // 0x140d72648: add rax, rcx
    rax = v3973;

    // 0x140d7265c: mov rsi, r9
    rsi = v2838;

    // 0x140d7265f: xor rsi, rax
    rsi = v4004;

    // 0x140d72666: mov rcx, rsi
    rcx = v4015;

    // 0x140d7266d: mov rdx, rsi
    rdx = v4015;

    // 0x140d72681: mov r14, r9
    r14 = v2838;

    // 0x140d72684: xor r14, r11
    r14 = v4044;

    // 0x140d7268b: mov rcx, r14
    rcx = v4055;

    // 0x140d72692: mov rdi, r12
    rdi = v2673;

    // 0x140d72695: mov r12, r14
    r12 = v4055;

    // 0x140d726c7: mov r11, r9
    r11 = v2838;

    // 0x140d726ca: xor r11, rsi
    r11 = v4125;

    // 0x140d726d1: mov rcx, r11
    rcx = v4136;

    // 0x140d726d8: mov r14, r11
    r14 = v4136;

    // 0x140d72703: mov r14, r9
    r14 = v2838;

    // 0x140d72706: xor r14, rsi
    r14 = v4192;

    // 0x140d7270d: mov rcx, r14
    rcx = v4203;

    // 0x140d72714: mov r12, r14
    r12 = v4203;

    // 0x140d72741: mov r14, qword ptr [rdi]
    r14 = v2710;

    // 0x140d7274b: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x140d72753: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x140d7275b: mov rcx, qword ptr [rdi + 0x88]
    rcx = v2058;

    // 0x140d72766: mov rcx, qword ptr [rdi + 0xe8]
    rcx = v2051;

    // 0x140d72774: mov rcx, qword ptr [rdi + 0x150]
    rcx = v2403;

    // 0x140d7277f: mov rcx, qword ptr [rdi + 0x158]
    rcx = v2059;

    // 0x140d7278a: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x140d727a2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2893;

    // 0x140d727d1: mov r11, r9
    r11 = v2838;

    // 0x140d727d4: xor r11, r10
    r11 = v4422;

    // 0x140d727db: mov rcx, r11
    rcx = v4433;

    // 0x140d727e2: mov rbx, r11
    rbx = v4433;

    // 0x140d72820: mov r10, r9
    r10 = v2838;

    // 0x140d72823: xor r10, rdx
    r10 = v4510;

    // 0x140d7282a: mov rcx, r10
    rcx = v4521;

    // 0x140d72831: mov r8, r10
    r8 = v4521;

    // 0x140d7284f: mov r10, r9
    r10 = v2838;

    // 0x140d72852: xor r10, rsi
    r10 = v4568;

    // 0x140d72859: mov rcx, r10
    rcx = v4579;

    // 0x140d72860: mov rdx, r10
    rdx = v4579;

    // 0x140d72881: mov r11, rcx
    r11 = v4628;

    // 0x140d72895: mov r8, r9
    r8 = v2838;

    // 0x140d72898: xor r8, rsi
    r8 = v4648;

    // 0x140d7289f: mov rcx, r8
    rcx = v4659;

    // 0x140d728a6: mov r10, r8
    r10 = v4659;

    // 0x140d728d2: mov r13, qword ptr [rbp - 0x70]
    r13 = v2794;

    // 0x140d728d9: mov rdi, r15
    rdi = v2836;

    // 0x140d728e8: sub r15, rax
    r15 = v4743;

    // 0x140d728ef: mov rcx, r11
    rcx = v4635;

    // 0x140d72903: mov r10, r9
    r10 = v2838;

    // 0x140d72906: xor r10, r8
    r10 = v4768;

    // 0x140d7290d: mov rcx, r10
    rcx = v4779;

    // 0x140d72914: mov r11, r10
    r11 = v4779;

    // 0x140d72925: mov rcx, rdi
    rcx = v4734;

    // 0x140d72948: mov r10, rsi
    r10 = v4862;

    // 0x140d72958: mov r11, r9
    r11 = v2838;

    // 0x140d72962: mov r8, r9
    r8 = v2838;

    // 0x140d72965: xor r8, rdi
    r8 = v4868;

    // 0x140d7296c: mov rcx, r8
    rcx = v4892;

    // 0x140d72973: mov r9, r8
    r9 = v4892;

    // 0x140d7298e: add r15, rax
    r15 = v4726;

    // 0x140d72991: mov rax, r9
    rax = v4939;

    // 0x140d72994: sub rax, r15
    rax = v4965;

    // 0x140d729a1: mov rsi, r11
    rsi = v4870;

    // 0x140d729a4: xor rsi, rdx
    rsi = v4975;

    // 0x140d729ab: mov rcx, rsi
    rcx = v4986;

    // 0x140d729b2: mov r9, rsi
    r9 = v4986;

    // 0x140d729d7: sub rax, r15
    rax = v5029;

    // 0x140d729da: sub rax, rcx
    rax = v5031;

    // 0x140d729ef: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2976;

    // 0x140d729f3: mov r8, qword ptr [rbp - 0x58]
    r8 = v3400;

    // 0x140d729fa: mov rdi, r13
    rdi = v4730;

    // 0x140d72a07: mov r11, rdx
    r11 = v5096;

    // 0x140d72a0a: mov rdx, r9
    rdx = v5058;

    // 0x140d72a0d: sub rdx, r15
    rdx = v5104;

    // 0x140d72a10: sub rdx, rcx
    rdx = v5106;

    // 0x140d72a13: sub rdx, rax
    rdx = v5114;

    // 0x140d72a23: add r15, r14
    r15 = v4284;

    // 0x140d72a26: add r15, rcx
    r15 = v5140;

    // 0x140d72a29: add r15, rax
    r15 = v5148;

    // 0x140d72a39: mov rdx, rax
    rdx = v5166;

    // 0x140d72a44: mov r9, qword ptr [rbp - 0x10]
    r9 = v4392;

    // 0x140d72a48: mov rax, r9
    rax = v5193;

    // 0x140d72a52: mov rdi, r8
    rdi = v5080;

    // 0x140d72a55: add rdx, rsi
    rdx = v5174;

    // 0x140d72a66: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4297;

    // 0x140d72a6a: imul r8, rcx
    r8 = t1;

    // 0x140d72a6e: sub rcx, rax
    rcx = v5231;

    // 0x140d72a75: add rcx, rax
    rcx = v5197;

    // 0x140d72a7f: mov rax, r10
    rax = v4921;

    // 0x140d72a82: or rax, rbx
    rax = v4736;

    // 0x140d72a85: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4349;

    // 0x140d72a89: sub rdx, rcx
    rdx = v5277;

    // 0x140d72a9d: sub rax, rcx
    rax = v5293;

    // 0x140d72aa0: sub rax, rdx
    rax = v5300;

    // 0x140d72ab0: sub r8, rcx
    r8 = v5233;

    // 0x140d72ab7: sub r8, rdx
    r8 = v5326;

    // 0x140d72ac2: add rax, rsi
    rax = v5355;

    // 0x140d72ac5: sub r8, rsi
    r8 = v5336;

    // 0x140d72ad0: add r8, rax
    r8 = v5359;

    // 0x140d72ada: mov rax, r12
    rax = v4550;

    // 0x140d72add: or rax, rbx
    rax = v4736;

    // 0x140d72ae4: or rax, r11
    rax = v5102;

    // 0x140d72ae7: mov rdx, rdi
    rdx = v5208;

    // 0x140d72aea: or rdx, r10
    rdx = v4921;

    // 0x140d72aed: or rdx, rax
    rdx = v5429;

    // 0x140d72af7: mov rax, qword ptr [rbp - 0x48]
    rax = v4310;

    // 0x140d72afb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4362;

    // 0x140d72aff: sub rax, rcx
    rax = t2;

    // 0x140d72b06: add rax, rcx
    rax = v5465;

    // 0x140d72b0d: mov r14, r9
    r14 = v5193;

    // 0x140d72b13: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4323;

    // 0x140d72b17: or eax, ecx
    rax = t3;

    // 0x140d72b19: lea esi, [r9 + rcx]
    rsi = t4;

    // 0x140d72b1d: mov ebx, esi
    rbx = t4;

    // 0x140d72b2b: and ebx, edx
    rbx = t5;

    // 0x140d72b35: mov rdx, rcx
    rdx = v5502;

    // 0x140d72b38: mov r12, rcx
    r12 = v5502;

    // 0x140d72b3b: shr rdx, 0x15
    rdx = t6;

    // 0x140d72b3f: mov rcx, r9
    rcx = v5193;

    // 0x140d72b4b: lea r9d, [rcx + rdx]
    r9 = t7;

    // 0x140d72b4f: or ecx, edx
    rcx = t8;

    // 0x140d72b56: seta r8b
    r8 = t9;

    // 0x140d72b5e: seta al
    rax = t10;

    // 0x140d72b64: add r9d, r8d
    r9 = t11;

    // 0x140d72b67: mov r10d, r9d
    r10 = t11;

    // 0x140d72b6a: sub r9d, ecx
    r9 = t12;

    // 0x140d72b6d: sub r9d, eax
    r9 = t13;

    // 0x140d72b70: mov r11d, r9d
    r11 = t13;

    // 0x140d72b73: shl r9, 0x15
    r9 = t14;

    // 0x140d72b77: or rsi, r9
    rsi = v5665;

    // 0x140d72b7a: and r10d, r13d
    r10 = t15;

    // 0x140d72b7d: and r11d, r13d
    r11 = t16;

    // 0x140d72b8d: shr r12, 0x2a
    r12 = t17;

    // 0x140d72b95: lea eax, [r14 + r12]
    rax = t18;

    // 0x140d72b99: or r14d, r12d
    r14 = t19;

    // 0x140d72ba2: seta r12b
    r12 = t20;

    // 0x140d72bb0: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3587;

    // 0x140d72bb7: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3985;

    // 0x140d72bc2: mov edi, r8d
    rdi = t21;

    // 0x140d72bc9: add edx, r8d
    rdx = t22;

    // 0x140d72bd5: sete r8b
    r8 = t23;

    // 0x140d72bd9: mov ebx, r8d
    rbx = t24;

    // 0x140d72bdc: and ebx, edi
    rbx = t25;

    // 0x140d72bde: or ebx, r12d
    rbx = t26;

    // 0x140d72be7: seta r15b
    r15 = t27;

    // 0x140d72beb: mov r10d, dword ptr [rbp - 0x5c]
    r10 = t28;

    // 0x140d72bef: add ecx, r10d
    rcx = t29;

    // 0x140d72bf2: neg ecx
    rcx = t30;

    // 0x140d72bfd: sete r9b
    r9 = t31;

    // 0x140d72c0b: and rdi, rsi
    rdi = t32;

    // 0x140d72c0e: mov esi, r9d
    rsi = t33;

    // 0x140d72c11: and esi, r10d
    rsi = t34;

    // 0x140d72c14: or esi, r15d
    rsi = t35;

    // 0x140d72c17: add eax, ebx
    rax = t36;

    // 0x140d72c19: mov r11d, eax
    r11 = t36;

    // 0x140d72c1c: and r11d, r13d
    r11 = t37;

    // 0x140d72c1f: sub eax, r14d
    rax = t38;

    // 0x140d72c22: sub eax, esi
    rax = t39;

    // 0x140d72c24: and r13d, eax
    r13 = t40;

    // 0x140d72c27: shl rax, 0x2a
    rax = t41;

    // 0x140d72c2b: or rdi, rax
    rdi = t42;

    // 0x140d72c2e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4392;

    // 0x140d72c36: mov rax, qword ptr [rbp - 0x50]
    rax = v4323;

    // 0x140d72c3a: shr rax, 0x3f
    rax = t43;

    // 0x140d72c3e: mov edx, eax
    rdx = t44;

    // 0x140d72c40: xor dl, cl
    rdx = t45;

    // 0x140d72c42: or al, cl
    rax = v5987;

    // 0x140d72c44: xor al, dl
    rax = t46;

    // 0x140d72c4a: seta cl
    rcx = t47;

    // 0x140d72c4d: and r8b, byte ptr [rbp - 0x60]
    r8 = t48;

    // 0x140d72c51: or r12b, r8b
    r12 = t49;

    // 0x140d72c54: add ebx, dword ptr [rbp - 0x30]
    rbx = t50;

    // 0x140d72c5d: sete bl
    rbx = t51;

    // 0x140d72c60: and bl, r12b
    rbx = t52;

    // 0x140d72c63: or bl, cl
    rbx = t53;

    // 0x140d72c65: xor bl, al
    rbx = t54;

    // 0x140d72c6a: seta al
    rax = t55;

    // 0x140d72c6d: and r9b, r10b
    r9 = t56;

    // 0x140d72c70: or r15b, r9b
    r15 = t57;

    // 0x140d72c73: add esi, r14d
    rsi = t58;

    // 0x140d72c76: neg esi
    rsi = t59;

    // 0x140d72c7e: sete cl
    rcx = t60;

    // 0x140d72c81: and cl, r15b
    rcx = t61;

    // 0x140d72c84: or cl, al
    rcx = t62;

    // 0x140d72c86: xor cl, bl
    rcx = t63;

    // 0x140d72c88: movzx eax, cl
    rax = t64;

    // 0x140d72c8b: shl rax, 0x3f
    rax = t65;

    // 0x140d72c8f: btr rdi, 0x3f
    rdi = t66;

    // 0x140d72c94: or rdi, rax
    rdi = t67;

    // 0x140d72c97: mov rax, qword ptr [rbp - 0x50]
    rax = v4323;

    // 0x140d72c9b: sub rax, rdi
    rax = t68;

    // 0x140d72c9e: mov r10, qword ptr [rbp - 0x88]
    r10 = v5445;

    // 0x140d72ca9: add rax, rdi
    rax = v6167;

    // 0x140d72cac: mov rsi, rax
    rsi = v6190;

    // 0x140d72caf: mov rax, qword ptr [rbp - 0xd8]
    rax = v4336;

    // 0x140d72cb6: sub rax, rdi
    rax = t69;

    // 0x140d72cbd: add rax, rdi
    rax = v6167;

    // 0x140d72cc0: mov rdi, rax
    rdi = v6214;

    // 0x140d72cc3: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4844;

    // 0x140d72cd1: mov rax, qword ptr [rbp - 0x70]
    rax = v2794;

    // 0x140d72cd7: mov dl, byte ptr [rbp - 1]
    rdx = t70;

    // 0x140d72cdc: mov rcx, rax
    rcx = v6239;

    // 0x140d72ce6: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4068;

    // 0x140d72ced: mov rax, qword ptr [rbp - 0x18]
    rax = v5210;

    // 0x140d72cf5: mov rax, qword ptr [rbp - 0x90]
    rax = v5390;

    // 0x140d72d01: mov rax, qword ptr [rbp - 0x48]
    rax = v5479;

    // 0x140d72d1a: setne al
    rax = t71;

    // 0x140d72d1d: or al, dl
    rax = t71;

    // 0x140d72d1f: and al, cl
    rax = t71;

    // 0x140d72d21: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2838;

    // 0x140d72d28: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4349;

    // 0x140d72d2c: sub rdx, r9
    rdx = v6336;

    // 0x140d72d41: add rdx, r9
    rdx = v6334;

    // 0x140d72d48: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4375;

    // 0x140d72d4f: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4407;

    // 0x140d72d56: sub r14, r15
    r14 = v6375;

    // 0x140d72d6a: mov r11, qword ptr [rbp - 0x28]
    r11 = v5411;

    // 0x140d72d7c: add rdx, r13
    rdx = v6403;

    // 0x140d72d7f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4921;

    // 0x140d72d8a: or rdi, r11
    rdi = v6397;

    // 0x140d72d91: mov r8, r9
    r8 = v6334;

    // 0x140d72d94: sub r9, r15
    r9 = v6334;

    // 0x140d72d97: sub r9, rdi
    r9 = v6432;

    // 0x140d72d9a: mov r10, qword ptr [rbp - 0x38]
    r10 = v5102;

    // 0x140d72da2: sub r13, rdx
    r13 = v6399;

    // 0x140d72daf: add rsi, r13
    rsi = v6462;

    // 0x140d72dbb: mov r10, qword ptr [rbp - 0x100]
    r10 = v3878;

    // 0x140d72dc8: imul r8, rax
    r8 = v6487;

    // 0x140d72dd6: mov r8, qword ptr [rbp - 0x58]
    r8 = v5208;

    // 0x140d72dde: add rcx, rax
    rcx = v6509;

    // 0x140d72de9: mov rax, qword ptr [rbp - 0x20]
    rax = v6356;

    // 0x140d72df9: mov rcx, r14
    rcx = v6379;

    // 0x140d72dfc: sub rcx, rdi
    rcx = v6559;

    // 0x140d72dff: add rax, r9
    rax = v6450;

    // 0x140d72e02: sub rcx, r9
    rcx = v6561;

    // 0x140d72e09: add rcx, rax
    rcx = v6569;

    // 0x140d72e1e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4284;

    // 0x140d72e3d: add rcx, rax
    rcx = v6632;

    // 0x140d72e6f: sub r13, rsi
    r13 = v6454;

    // 0x140d72e7c: add rcx, r13
    rcx = v6696;

    // 0x140d72e83: add rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x140d72e87: add rax, rdx
    rax = v6710;

    // 0x140d72e8a: add rax, rsi
    rax = v6718;

    // 0x140d72e8d: add rax, rcx
    rax = v6726;

    // 0x140d72ea8: pop rbp
    rbp = v2057;

    // 0x140441ed9: mov rsp, r12
    rsp = v6255;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6270;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6283;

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
    rsi = v6198;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6222;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6525;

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
    rbx = v6544;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6589;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6792;

    // 0x14014ff7b: mov rax, rcx
    rax = v6786;

    // 0x14014ff88: mov r10, rsi
    r10 = v6920;

    // 0x14014ff8b: imul r10, r8
    r10 = t72;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6928;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t73;

    // 0x14014ff96: mov rcx, r10
    rcx = v6928;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t74;

    // 0x14014ff9d: shr rbx, cl
    rbx = t75;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6842;

    // 0x14014ffa3: xor rbx, r10
    rbx = t76;

    // 0x14014ffa6: imul rbx, r8
    rbx = t77;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t78;

    // 0x14014ffb1: or rax, r9
    rax = v6816;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t79;

    // 0x14014ffc9: neg rcx
    rcx = t80;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t81;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t82;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t83;

    // 0x14014fff8: imul rdx, rbx
    rdx = t84;

    // 0x140150003: sub r9, rdx
    r9 = t85;

    // 0x140150006: mov rdx, rax
    rdx = v6984;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t86;
    *(uint8_t*)0x7fff001fee4e = t87;
    *(uint8_t*)0x7fff001fee4d = t88;
    *(uint8_t*)0x7fff001fee4c = t89;
    *(uint8_t*)0x7fff001fee4b = t90;
    *(uint8_t*)0x7fff001fee4a = t91;
    *(uint8_t*)0x7fff001fee49 = t92;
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
    *(uint8_t*)0x7fff001fee77 = t93;
    *(uint8_t*)0x7fff001fee76 = t94;
    *(uint8_t*)0x7fff001fee75 = t95;
    *(uint8_t*)0x7fff001fee74 = t96;
    *(uint8_t*)0x7fff001fee73 = t97;
    *(uint8_t*)0x7fff001fee72 = t98;
    *(uint8_t*)0x7fff001fee71 = t99;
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
    *(uint8_t*)0x7fff001fee97 = t100;
    *(uint8_t*)0x7fff001fee96 = t101;
    *(uint8_t*)0x7fff001fee95 = t102;
    *(uint8_t*)0x7fff001fee94 = t103;
    *(uint8_t*)0x7fff001fee93 = t104;
    *(uint8_t*)0x7fff001fee92 = t105;
    *(uint8_t*)0x7fff001fee91 = t106;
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
    *(uint8_t*)0x7fff001feecf = t107;
    *(uint8_t*)0x7fff001feece = t108;
    *(uint8_t*)0x7fff001feecd = t109;
    *(uint8_t*)0x7fff001feecc = t110;
    *(uint8_t*)0x7fff001feecb = t111;
    *(uint8_t*)0x7fff001feeca = t112;
    *(uint8_t*)0x7fff001feec9 = t113;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t114;
    *(uint8_t*)0x7fff001fee26 = t115;
    *(uint8_t*)0x7fff001fee25 = t116;
    *(uint8_t*)0x7fff001fee24 = t117;
    *(uint8_t*)0x7fff001fee23 = t118;
    *(uint8_t*)0x7fff001fee22 = t119;
    *(uint8_t*)0x7fff001fee21 = t120;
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
    *(uint8_t*)0x7fff001fef2f = t121;
    *(uint8_t*)0x7fff001fef2e = t122;
    *(uint8_t*)0x7fff001fef2d = t123;
    *(uint8_t*)0x7fff001fef2c = t124;
    *(uint8_t*)0x7fff001fef2b = t125;
    *(uint8_t*)0x7fff001fef2a = t126;
    *(uint8_t*)0x7fff001fef29 = t127;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t128;
    *(uint8_t*)0x7fff001fef3e = t129;
    *(uint8_t*)0x7fff001fef3d = t130;
    *(uint8_t*)0x7fff001fef3c = t131;
    *(uint8_t*)0x7fff001fef3b = t132;
    *(uint8_t*)0x7fff001fef3a = t133;
    *(uint8_t*)0x7fff001fef39 = t134;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t135;
    *(uint8_t*)0x7fff001fef46 = t136;
    *(uint8_t*)0x7fff001fef45 = t137;
    *(uint8_t*)0x7fff001fef44 = t138;
    *(uint8_t*)0x7fff001fef43 = t139;
    *(uint8_t*)0x7fff001fef42 = t140;
    *(uint8_t*)0x7fff001fef41 = t141;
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
    *(uint8_t*)0x7fff001fef67 = t142;
    *(uint8_t*)0x7fff001fef66 = t143;
    *(uint8_t*)0x7fff001fef65 = t144;
    *(uint8_t*)0x7fff001fef64 = t145;
    *(uint8_t*)0x7fff001fef63 = t146;
    *(uint8_t*)0x7fff001fef62 = t147;
    *(uint8_t*)0x7fff001fef61 = t148;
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
    *(uint8_t*)0x7fff001fef97 = t149;
    *(uint8_t*)0x7fff001fef96 = t150;
    *(uint8_t*)0x7fff001fef95 = t151;
    *(uint8_t*)0x7fff001fef94 = t152;
    *(uint8_t*)0x7fff001fef93 = t153;
    *(uint8_t*)0x7fff001fef92 = t154;
    *(uint8_t*)0x7fff001fef91 = t155;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t156;
    *(uint8_t*)0x7fff001fef9e = t157;
    *(uint8_t*)0x7fff001fef9d = t158;
    *(uint8_t*)0x7fff001fef9c = t159;
    *(uint8_t*)0x7fff001fef9b = t160;
    *(uint8_t*)0x7fff001fef9a = t161;
    *(uint8_t*)0x7fff001fef99 = t162;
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
    *(uint8_t*)0x7fff001fefb7 = t163;
    *(uint8_t*)0x7fff001fefb6 = t164;
    *(uint8_t*)0x7fff001fefb5 = t165;
    *(uint8_t*)0x7fff001fefb4 = t166;
    *(uint8_t*)0x7fff001fefb3 = t167;
    *(uint8_t*)0x7fff001fefb2 = t168;
    *(uint8_t*)0x7fff001fefb1 = t169;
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

    // 0x1403bf3d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b062c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b062d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d7225d: push rbp
    *(uint8_t*)0x7fff001fee37 = t142;
    *(uint8_t*)0x7fff001fee36 = t143;
    *(uint8_t*)0x7fff001fee35 = t144;
    *(uint8_t*)0x7fff001fee34 = t145;
    *(uint8_t*)0x7fff001fee33 = t146;
    *(uint8_t*)0x7fff001fee32 = t147;
    *(uint8_t*)0x7fff001fee31 = t148;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d7228f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe545c64db7d3c2bd;

    // 0x140d72292: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140d722a3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe545c64db7d3c2be;

    // 0x140d722d3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x140d722da: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2893;

    // 0x140d72312: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb3c1381a991d8d36;

    // 0x140d72331: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d7234d: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d7240b: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3200;

    // 0x140d72468: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d72486: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3400;

    // 0x140d72515: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x21;
    *(uint8_t*)0x7fff001fed3e = 0xa4;
    *(uint8_t*)0x7fff001fed3d = 0x15;
    *(uint8_t*)0x7fff001fed3c = 0xf6;
    *(uint8_t*)0x7fff001fed3b = 0x38;
    *(uint8_t*)0x7fff001fed3a = 0x9f;
    *(uint8_t*)0x7fff001fed39 = 0x25;
    *(uint64_t*)0x7fff001fed38 = v3587;

    // 0x140d72544: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2976;

    // 0x140d72558: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x7e889141;

    // 0x140d72568: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x90;
    *(uint8_t*)0x7fff001fedc6 = 0x22;
    *(uint8_t*)0x7fff001fedc5 = 0xa3;
    *(uint8_t*)0x7fff001fedc4 = 0x21;
    *(uint8_t*)0x7fff001fedc3 = 0x59;
    *(uint8_t*)0x7fff001fedc2 = 0xf8;
    *(uint8_t*)0x7fff001fedc1 = 0x1b;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x140d725d2: cmp rdi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d725dc: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d725f2: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xe1;
    *(uint8_t*)0x7fff001fed36 = 0x9d;
    *(uint8_t*)0x7fff001fed35 = 0x4d;
    *(uint8_t*)0x7fff001fed34 = 0x24;
    *(uint8_t*)0x7fff001fed33 = 0x66;
    *(uint8_t*)0x7fff001fed32 = 0x3f;
    *(uint8_t*)0x7fff001fed31 = 0xcc;
    *(uint64_t*)0x7fff001fed30 = v3878;

    // 0x140d7264b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v3985;

    // 0x140d7273a: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v4068;

    // 0x140d72744: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0xf1;
    *(uint8_t*)0x7fff001fed76 = 0x9d;
    *(uint8_t*)0x7fff001fed75 = 0x48;
    *(uint8_t*)0x7fff001fed74 = 0xf;
    *(uint8_t*)0x7fff001fed73 = 0xa0;
    *(uint8_t*)0x7fff001fed72 = 0x1;
    *(uint8_t*)0x7fff001fed71 = 0x28;
    *(uint64_t*)0x7fff001fed70 = v4284;

    // 0x140d7274f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t170;
    *(uint8_t*)0x7fff001fee0e = t171;
    *(uint8_t*)0x7fff001fee0d = t172;
    *(uint8_t*)0x7fff001fee0c = t173;
    *(uint8_t*)0x7fff001fee0b = t174;
    *(uint8_t*)0x7fff001fee0a = t175;
    *(uint8_t*)0x7fff001fee09 = t176;
    *(uint64_t*)0x7fff001fee08 = v4297;

    // 0x140d72757: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t177;
    *(uint8_t*)0x7fff001fedee = t178;
    *(uint8_t*)0x7fff001feded = t179;
    *(uint8_t*)0x7fff001fedec = t180;
    *(uint8_t*)0x7fff001fedeb = t181;
    *(uint8_t*)0x7fff001fedea = t182;
    *(uint8_t*)0x7fff001fede9 = t183;
    *(uint64_t*)0x7fff001fede8 = v4310;

    // 0x140d72762: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t184;
    *(uint8_t*)0x7fff001fede6 = t185;
    *(uint8_t*)0x7fff001fede5 = t186;
    *(uint8_t*)0x7fff001fede4 = t187;
    *(uint8_t*)0x7fff001fede3 = t188;
    *(uint8_t*)0x7fff001fede2 = t189;
    *(uint8_t*)0x7fff001fede1 = t190;
    *(uint64_t*)0x7fff001fede0 = v4323;

    // 0x140d7276d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t191;
    *(uint8_t*)0x7fff001fed5e = t192;
    *(uint8_t*)0x7fff001fed5d = t193;
    *(uint8_t*)0x7fff001fed5c = t194;
    *(uint8_t*)0x7fff001fed5b = t195;
    *(uint8_t*)0x7fff001fed5a = t196;
    *(uint8_t*)0x7fff001fed59 = t197;
    *(uint64_t*)0x7fff001fed58 = v4336;

    // 0x140d7277b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t198;
    *(uint8_t*)0x7fff001fee16 = t199;
    *(uint8_t*)0x7fff001fee15 = t200;
    *(uint8_t*)0x7fff001fee14 = t201;
    *(uint8_t*)0x7fff001fee13 = t202;
    *(uint8_t*)0x7fff001fee12 = t203;
    *(uint8_t*)0x7fff001fee11 = t204;
    *(uint64_t*)0x7fff001fee10 = v4349;

    // 0x140d72786: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t205;
    *(uint8_t*)0x7fff001fee06 = t206;
    *(uint8_t*)0x7fff001fee05 = t207;
    *(uint8_t*)0x7fff001fee04 = t208;
    *(uint8_t*)0x7fff001fee03 = t209;
    *(uint8_t*)0x7fff001fee02 = t210;
    *(uint8_t*)0x7fff001fee01 = t211;
    *(uint64_t*)0x7fff001fee00 = v4362;

    // 0x140d72791: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t212;
    *(uint8_t*)0x7fff001fed46 = t213;
    *(uint8_t*)0x7fff001fed45 = t214;
    *(uint8_t*)0x7fff001fed44 = t215;
    *(uint8_t*)0x7fff001fed43 = t216;
    *(uint8_t*)0x7fff001fed42 = t217;
    *(uint8_t*)0x7fff001fed41 = t218;
    *(uint64_t*)0x7fff001fed40 = v4375;

    // 0x140d727aa: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4392;

    // 0x140d727bc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4407;

    // 0x140d727f3: mov dword ptr [r13 + rcx], edi
    *(uint8_t*)0x7fff001fedb3 = 0x7e;
    *(uint8_t*)0x7fff001fedb2 = 0x88;
    *(uint8_t*)0x7fff001fedb1 = 0x91;
    *(uint8_t*)0x7fff001fedb0 = 0x41;
    *(uint32_t*)0x7fff001fedb0 = 0x7e889141;

    // 0x140d7280f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1a7fba7f545c5587;

    // 0x140d72884: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xb7;
    *(uint8_t*)0x7fff001fed86 = 0x87;
    *(uint8_t*)0x7fff001fed85 = 0xfa;
    *(uint8_t*)0x7fff001fed84 = 0x3c;
    *(uint8_t*)0x7fff001fed83 = 0xad;
    *(uint8_t*)0x7fff001fed82 = 0x51;
    *(uint8_t*)0x7fff001fed81 = 0x33;
    *(uint64_t*)0x7fff001fed80 = v4628;

    // 0x140d728c7: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x93;
    *(uint8_t*)0x7fff001fed7e = 0x96;
    *(uint8_t*)0x7fff001fed7d = 0x77;
    *(uint8_t*)0x7fff001fed7c = 0x11;
    *(uint8_t*)0x7fff001fed7b = 0x34;
    *(uint8_t*)0x7fff001fed7a = 0x57;
    *(uint8_t*)0x7fff001fed79 = 0x3b;
    *(uint64_t*)0x7fff001fed78 = v4708;

    // 0x140d7293d: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x46;
    *(uint8_t*)0x7fff001fed8e = 0x7e;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0x5b;
    *(uint8_t*)0x7fff001fed8b = 0x8a;
    *(uint8_t*)0x7fff001fed8a = 0x4d;
    *(uint8_t*)0x7fff001fed89 = 0xd3;
    *(uint64_t*)0x7fff001fed88 = v4844;

    // 0x140d7295b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2838;

    // 0x140d7298a: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xb0;
    *(uint8_t*)0x7fff001fedf6 = 0x57;
    *(uint8_t*)0x7fff001fedf5 = 0x18;
    *(uint8_t*)0x7fff001fedf4 = 0xba;
    *(uint8_t*)0x7fff001fedf3 = 0x7d;
    *(uint8_t*)0x7fff001fedf2 = 0xfd;
    *(uint8_t*)0x7fff001fedf1 = 0x38;
    *(uint64_t*)0x7fff001fedf0 = v4939;

    // 0x140d729e8: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x5;
    *(uint8_t*)0x7fff001fed6e = 0x49;
    *(uint8_t*)0x7fff001fed6d = 0x8b;
    *(uint8_t*)0x7fff001fed6c = 0xed;
    *(uint8_t*)0x7fff001fed6b = 0x24;
    *(uint8_t*)0x7fff001fed6a = 0x53;
    *(uint8_t*)0x7fff001fed69 = 0x5e;
    *(uint64_t*)0x7fff001fed68 = v5058;

    // 0x140d72a58: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xa4;
    *(uint8_t*)0x7fff001fee1e = 0x22;
    *(uint8_t*)0x7fff001fee1d = 0xc;
    *(uint8_t*)0x7fff001fee1c = 0xf0;
    *(uint8_t*)0x7fff001fee1b = 0xa8;
    *(uint8_t*)0x7fff001fee1a = 0x8d;
    *(uint8_t*)0x7fff001fee19 = 0xbb;
    *(uint64_t*)0x7fff001fee18 = v5210;

    // 0x140d72a78: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4921;

    // 0x140d72aba: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5102;

    // 0x140d72ac8: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5208;

    // 0x140d72ad3: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5390;

    // 0x140d72ae0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5411;

    // 0x140d72af0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5445;

    // 0x140d72b09: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t219;
    *(uint8_t*)0x7fff001fedee = t220;
    *(uint8_t*)0x7fff001feded = t221;
    *(uint8_t*)0x7fff001fedec = t222;
    *(uint8_t*)0x7fff001fedeb = t223;
    *(uint8_t*)0x7fff001fedea = t224;
    *(uint8_t*)0x7fff001fede9 = t225;
    *(uint64_t*)0x7fff001fede8 = v5479;

    // 0x140d72b17: or eax, ecx
    *(bytes<0>*)<sym> = t226;

    // 0x140d72b19: lea esi, [r9 + rcx]
    *(bytes<0>*)<sym> = t226;

    // 0x140d72b2b: and ebx, edx
    *(bytes<0>*)<sym> = t227;

    // 0x140d72b4b: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t228;

    // 0x140d72b4f: or ecx, edx
    *(bytes<0>*)<sym> = t228;

    // 0x140d72b54: cmp eax, ebx
    *(bytes<0>*)<sym> = t229;

    // 0x140d72b5c: cmp esi, ebx
    *(bytes<0>*)<sym> = t229;

    // 0x140d72b61: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t230;
    *(uint32_t*)0x7fff001fedd4 = t231;

    // 0x140d72b64: add r9d, r8d
    *(bytes<0>*)<sym> = t232;

    // 0x140d72b6a: sub r9d, ecx
    *(bytes<0>*)<sym> = t233;

    // 0x140d72b6d: sub r9d, eax
    *(bytes<0>*)<sym> = t234;

    // 0x140d72b7a: and r10d, r13d
    *(bytes<0>*)<sym> = t235;

    // 0x140d72b7d: and r11d, r13d
    *(bytes<0>*)<sym> = t236;

    // 0x140d72b8a: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140d72b91: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t237;
    *(uint8_t*)0x7fff001fee06 = t238;
    *(uint8_t*)0x7fff001fee05 = t239;
    *(uint8_t*)0x7fff001fee04 = t240;
    *(uint8_t*)0x7fff001fee03 = t241;
    *(uint8_t*)0x7fff001fee02 = t242;
    *(uint8_t*)0x7fff001fee01 = t243;
    *(uint64_t*)0x7fff001fee00 = v5718;

    // 0x140d72b95: lea eax, [r14 + r12]
    *(bytes<0>*)<sym> = t244;

    // 0x140d72b99: or r14d, r12d
    *(bytes<0>*)<sym> = t244;

    // 0x140d72b9f: cmp edi, r10d
    *(bytes<0>*)<sym> = t245;

    // 0x140d72bbe: mov qword ptr [rdi + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5768;

    // 0x140d72bc2: mov edi, r8d
    *(bytes<0>*)<sym> = t246;

    // 0x140d72bc5: mov dword ptr [rbp - 0x60], r8d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = t247;
    *(uint32_t*)0x7fff001fedd0 = t246;

    // 0x140d72bc9: add edx, r8d
    *(bytes<0>*)<sym> = t248;

    // 0x140d72bcf: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t249;

    // 0x140d72bd9: mov ebx, r8d
    *(bytes<0>*)<sym> = t250;

    // 0x140d72bdc: and ebx, edi
    *(bytes<0>*)<sym> = t251;

    // 0x140d72bde: or ebx, r12d
    *(bytes<0>*)<sym> = t252;

    // 0x140d72be4: cmp r11d, r10d
    *(bytes<0>*)<sym> = t253;

    // 0x140d72beb: mov r10d, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t231;

    // 0x140d72bef: add ecx, r10d
    *(bytes<0>*)<sym> = t254;

    // 0x140d72bf2: neg ecx
    *(bytes<0>*)<sym> = t255;

    // 0x140d72bf7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t256;

    // 0x140d72c0e: mov esi, r9d
    *(bytes<0>*)<sym> = t257;

    // 0x140d72c11: and esi, r10d
    *(bytes<0>*)<sym> = t258;

    // 0x140d72c14: or esi, r15d
    *(bytes<0>*)<sym> = t259;

    // 0x140d72c17: add eax, ebx
    *(bytes<0>*)<sym> = t260;

    // 0x140d72c1c: and r11d, r13d
    *(bytes<0>*)<sym> = t261;

    // 0x140d72c1f: sub eax, r14d
    *(bytes<0>*)<sym> = t262;

    // 0x140d72c22: sub eax, esi
    *(bytes<0>*)<sym> = t263;

    // 0x140d72c24: and r13d, eax
    *(bytes<0>*)<sym> = t264;

    // 0x140d72c3e: mov edx, eax
    *(bytes<0>*)<sym> = t265;

    // 0x140d72c46: cmp dword ptr [rbp - 0x64], r11d
    *(bytes<0>*)<sym> = t266;

    // 0x140d72c54: add ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t267;

    // 0x140d72c57: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t268;

    // 0x140d72c67: cmp r13d, r11d
    *(bytes<0>*)<sym> = t269;

    // 0x140d72c73: add esi, r14d
    *(bytes<0>*)<sym> = t270;

    // 0x140d72c76: neg esi
    *(bytes<0>*)<sym> = t271;

    // 0x140d72c78: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t272;

    // 0x140d72c88: movzx eax, cl
    *(bytes<0>*)<sym> = t273;
    *(bytes<0>*)<sym> = t274;

    // 0x140d72cf1: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0x22;
    *(uint8_t*)0x7fff001fee45 = 0xc;
    *(uint8_t*)0x7fff001fee44 = 0xf0;
    *(uint8_t*)0x7fff001fee43 = 0xa8;
    *(uint8_t*)0x7fff001fee42 = 0x8d;
    *(uint8_t*)0x7fff001fee41 = 0xbb;
    *(uint64_t*)0x7fff001fee40 = v6257;

    // 0x140d72cfc: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6270;

    // 0x140d72d05: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t275;
    *(uint8_t*)0x7fff001fee76 = t276;
    *(uint8_t*)0x7fff001fee75 = t277;
    *(uint8_t*)0x7fff001fee74 = t278;
    *(uint8_t*)0x7fff001fee73 = t279;
    *(uint8_t*)0x7fff001fee72 = t280;
    *(uint8_t*)0x7fff001fee71 = t281;
    *(uint64_t*)0x7fff001fee70 = v6283;

    // 0x140d72d0a: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
    *(uint64_t*)0x7fff001feec8 = v6198;

    // 0x140d72d12: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v6222;

    // 0x140d72d44: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6356;

    // 0x140d72de1: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6525;

    // 0x140d72ded: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v6544;

    // 0x140d72e0c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6589;

    // 0x140d72e40: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6634;

    // 0x140d72e59: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6663;

    // 0x140441edc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x140441ee1;

    // 0x140441ee9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x140441eed;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t296;
    *(uint8_t*)0x7fff001feff6 = t297;
    *(uint8_t*)0x7fff001feff5 = t298;
    *(uint8_t*)0x7fff001feff4 = t299;
    *(uint8_t*)0x7fff001feff3 = t300;
    *(uint8_t*)0x7fff001feff2 = t301;
    *(uint8_t*)0x7fff001feff1 = t302;
    *(uint64_t*)0x7fff001feff0 = v6798;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t303;
    *(uint8_t*)0x7fff001fefee = t304;
    *(uint8_t*)0x7fff001fefed = t305;
    *(uint8_t*)0x7fff001fefec = t306;
    *(uint8_t*)0x7fff001fefeb = t307;
    *(uint8_t*)0x7fff001fefea = t308;
    *(uint8_t*)0x7fff001fefe9 = t309;
    *(uint64_t*)0x7fff001fefe8 = v6806;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t310;
    *(uint8_t*)0x7fff001fefe6 = t311;
    *(uint8_t*)0x7fff001fefe5 = t312;
    *(uint8_t*)0x7fff001fefe4 = t313;
    *(uint8_t*)0x7fff001fefe3 = t314;
    *(uint8_t*)0x7fff001fefe2 = t315;
    *(uint8_t*)0x7fff001fefe1 = t316;
    *(uint64_t*)0x7fff001fefe0 = v6838;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6836;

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
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;
```

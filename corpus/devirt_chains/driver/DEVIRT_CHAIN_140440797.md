# Devirtualized pseudocode — chain driver_140440797

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140440797` |
| seed | `0xc19ba3a5a7f90d09` |
| insns_emulated | `1222` |
| expected_insns | `1058` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1080 |
| raw mem_writes | 1358 |
| stmts after lifting | 2438 |
| constant-only writes before fold | 1328 |
| constant-only writes after fold  | 1328 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3239 * v3111)
    t2 = zext<?>(v3275)
    t3 = zext<?>(v3278)
    t4 = zext<?>(v3286)
    t5 = zext<?>(v3289)
    t6 = (v3346 >> 0x1f)
    t7 = zext<?>(v3355)
    t8 = zext<?>(v3358)
    t9 = concat(0x0, (((~(v3375) & ~(v3379)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3383)
   t11 = zext<?>(v3386)
   t12 = (v3387 << 0x1f)
   t13 = (v3290 | v3397)
   t14 = zext<?>(v3411)
   t15 = (v3271 >> 0x3e)
   t16 = concat(extract<63:8>(v3437), (extract<7:0>(v3437) + 0x2))
   t17 = concat(extract<63:8>(v3359), (((~(v3454) & ~(v3458)) == 1) ? 0x1 : 0x0))
   t18 = concat(extract<63:8>(v3384), ((v3467 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((((~(v3375) & ~(v3379)) == 1) ? 0x1 : 0x0) & ((v3467 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((~(v3375) & ~(v3379)) == 1) ? 0x1 : 0x0) & ((v3467 == 1) ? 0x1 : 0x0)) | (((~(v3454) & ~(v3458)) == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((((~(v3375) & ~(v3379)) == 1) ? 0x1 : 0x0) & ((v3467 == 1) ? 0x1 : 0x0)) | (((~(v3454) & ~(v3458)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3437) + 0x2)))
   t22 = zext<?>(v3494)
   t23 = (v3495 << 0x3e)
   t24 = (v3404 & v3504)
   t25 = (v3506 | v3497)
   t26 = (v3522 ^ v3520)
   t27 = (v3524 * v3520)
   t28 = (v3535 >> 0x3c)
   t29 = (v3544 >> 0x20)
   t30 = (v3546 >> (zext<64>(extract<7:0>(v3537)) & 0x3f))
   t31 = (v3553 ^ v3531)
   t32 = (v3560 * v3520)
   t33 = (v3573 ^ v3571)
   t34 = (v3575 * v3571)
   t35 = (v3586 >> 0x3c)
   t36 = (v3595 >> 0x20)
   t37 = (v3597 >> (zext<64>(extract<7:0>(v3588)) & 0x3f))
   t38 = (v3604 ^ v3582)
   t39 = (v3611 * v3571)
   t40 = (v3618 ^ v3567)
   t41 = (v3629 ^ v3622)
   t42 = (v3640 ^ v3638)
   t43 = (v3653 * v3638)
   t44 = (v3664 >> 0x3c)
   t45 = (v3673 >> 0x20)
   t46 = (v3675 >> (zext<64>(extract<7:0>(v3666)) & 0x3f))
   t47 = (v3682 ^ v3660)
   t48 = (v3689 * v3638)
   t49 = (v3696 ^ v3567)
   t50 = (v3707 ^ v3700)
   t51 = (v3709 | v3631)
   t52 = concat(0x0, ((v3728 == 1) ? 0x1 : 0x0))
   t53 = (v3513 ^ v3732)
   t54 = (v3734 * v3732)
   t55 = (v3745 >> 0x3c)
   t56 = (v3754 >> 0x20)
   t57 = (v3756 >> (zext<64>(extract<7:0>(v3747)) & 0x3f))
   t58 = (v3763 ^ v3741)
   t59 = (v3770 * v3732)
   t60 = (v3777 ^ v3567)
   t61 = concat(0x0, ((v3796 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v3802)
   t63 = (v3220 * v3803)
   t64 = (v3857 + v3865)
   t65 = (v3894 - v3879)
   t66 = (v3910 + v3902)
   t67 = (v3920 + v3879)
   t68 = (v5253 ^ v5251)
   t69 = (v5255 * v5251)
   t70 = (v5266 >> 0x3c)
   t71 = (v5275 >> 0x20)
   t72 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
   t73 = (v5284 ^ v5262)
   t74 = (v5291 * v5251)
   t75 = (v5298 ^ v3567)
   t76 = zext<?>(v5344)
   t77 = (v5309 - v5377)
   t78 = (v5379 + v5395)
   t79 = (v5397 * v5345)
   t80 = (v5387 - v5405)
   t81 = (v5457 + v5409)
   t82 = (v5838 - v5405)
   t83 = (v5862 + v5854)
   t84 = (v5880 + v5405)
   t85 = (v5904 + v5896)
   t86 = zext<?>(v5939)
   t87 = zext<?>(v5944)
   t88 = zext<?>(v5952)
   t89 = zext<?>(v5961)
   t90 = zext<?>(v5966)
   t91 = (v5975 >> 0x1e)
   t92 = (v5984 >> 0x1e)
   t93 = zext<?>(v5993)
   t94 = zext<?>(v6001)
   t95 = zext<?>(v6006)
   t96 = zext<?>(v6014)
   t97 = zext<?>(v6022)
   t98 = (v6030 >> 0x1f)
   t99 = zext<?>(v6039)
  t100 = zext<?>(v6042)
  t101 = (v6052 >> 0x1f)
  t102 = zext<?>(v6061)
  t103 = concat(0x0, (((~(v6079) & ~(v6083)) == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, (((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6104)
  t106 = zext<?>(v6115)
  t107 = zext<?>(v6124)
  t108 = (v6125 << 0x1f)
  t109 = (v6023 | v6135)
  t110 = (v6149 >> 0x3d)
  t111 = (v5937 >> 0x3d)
  t112 = zext<?>(v6167)
  t113 = zext<?>(v6175)
  t114 = zext<?>(v6183)
  t115 = (v6191 >> 0x3e)
  t116 = (v6158 >> 0x3e)
  t117 = concat(extract<63:8>(v6043), (((~(v6209) & ~(v6213)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6217)
  t119 = concat(extract<63:8>(v6218), ((v6231 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, ((((~(v6079) & ~(v6083)) == 1) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, (((((~(v6079) & ~(v6083)) == 1) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | (((~(v6209) & ~(v6213)) == 1) ? 0x1 : 0x0)))
  t122 = concat(extract<63:8>(v6043), (((~(v6251) & ~(v6255)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6259)
  t124 = zext<?>(v6268)
  t125 = concat(extract<63:8>(v6269), ((v6282 == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, ((((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0) & ((v6282 == 1) ? 0x1 : 0x0)))
  t127 = concat(0x0, (((((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0) & ((v6282 == 1) ? 0x1 : 0x0)) | (((~(v6251) & ~(v6255)) == 1) ? 0x1 : 0x0)))
  t128 = concat(0x0, ((((((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0) & ((v6282 == 1) ? 0x1 : 0x0)) | (((~(v6251) & ~(v6255)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6167)))
  t129 = concat(extract<63:8>(v6200), (extract<7:0>(v6200) + extract<7:0>(v6193)))
  t130 = concat(extract<63:8>(v6200), ((extract<7:0>(v6200) + extract<7:0>(v6193)) + (((((~(v6079) & ~(v6083)) == 1) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | (((~(v6209) & ~(v6213)) == 1) ? 0x1 : 0x0))))
  t131 = concat(extract<63:8>(v6200), (((extract<7:0>(v6200) + extract<7:0>(v6193)) + (((((~(v6079) & ~(v6083)) == 1) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | (((~(v6209) & ~(v6213)) == 1) ? 0x1 : 0x0))) - ((((((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0) & ((v6282 == 1) ? 0x1 : 0x0)) | (((~(v6251) & ~(v6255)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6167))))
  t132 = zext<?>(v6333)
  t133 = (v6334 << 0x3e)
  t134 = (v6142 & v6343)
  t135 = (v6345 | v6336)
  t136 = (v6359 - v6352)
  t137 = (v6451 * v6433)
  t138 = (v6453 + v6352)
  t139 = concat(extract<63:8>(v6433), 0x95)
  t140 = concat(extract<63:8>(v6433), 0x6a)
  t141 = (v5942 - v6489)
  t142 = concat(extract<63:8>(v6043), 0x0)
  t143 = (v6542 | v6431)
  t144 = (v6549 * v6491)
  t145 = (v6556 + v6489)
  t146 = zext<?>(v6606)
  t147 = zext<?>(v6614)
  t148 = zext<?>(v6623)
  t149 = zext<?>(v6626)
  t150 = zext<?>(v6637)
  t151 = zext<?>(v6714)
  t152 = zext<?>(v6722)
  t153 = (v6732 >> 0x1f)
  t154 = concat(0x0, (((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0))
  t155 = (v6776 >> 0x1e)
  t156 = zext<?>(v6802)
  t157 = zext<?>(v6810)
  t158 = zext<?>(v6813)
  t159 = concat(0x0, (((~(v6848) & ~(v6852)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6856)
  t161 = zext<?>(v6867)
  t162 = zext<?>(v6876)
  t163 = (v6877 << 0x1f)
  t164 = (v6723 | v6887)
  t165 = zext<?>(v6901)
  t166 = zext<?>(v6909)
  t167 = (v6924 >> 0x3e)
  t168 = concat(0x104080, (((~(v6935) & ~(v6939)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v6943)
  t170 = concat(extract<63:8>(v6944), ((v6957 == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, ((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6957 == 1) ? 0x1 : 0x0)))
  t172 = concat(0x0, (((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6957 == 1) ? 0x1 : 0x0)) | (((~(v6935) & ~(v6939)) == 1) ? 0x1 : 0x0)))
  t173 = (v6604 >> 0x3d)
  t174 = concat(0x0, (0x8 & extract<7:0>(v6975)))
  t175 = zext<?>(v7025)
  t176 = zext<?>(v7034)
  t177 = concat(extract<63:8>(v7035), ((v7048 == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, ((((~(v6848) & ~(v6852)) == 1) ? 0x1 : 0x0) & ((v7048 == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v7035), (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v7035), ((((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0) | ((((~(v6848) & ~(v6852)) == 1) ? 0x1 : 0x0) & ((v7048 == 1) ? 0x1 : 0x0))))
  t181 = concat(extract<63:8>(v7035), (((((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0) | ((((~(v6848) & ~(v6852)) == 1) ? 0x1 : 0x0) & ((v7048 == 1) ? 0x1 : 0x0))) + (0x8 & extract<7:0>(v6975))))
  t182 = concat(0x0, (0x4 + extract<7:0>(v6926)))
  t183 = concat(0x0, ((0x4 + extract<7:0>(v6926)) + (((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6957 == 1) ? 0x1 : 0x0)) | (((~(v6935) & ~(v6939)) == 1) ? 0x1 : 0x0))))
  t184 = concat(0x0, (((0x4 + extract<7:0>(v6926)) + (((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6957 == 1) ? 0x1 : 0x0)) | (((~(v6935) & ~(v6939)) == 1) ? 0x1 : 0x0))) - (((((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0) | ((((~(v6848) & ~(v6852)) == 1) ? 0x1 : 0x0) & ((v7048 == 1) ? 0x1 : 0x0))) + (0x8 & extract<7:0>(v6975)))))
  t185 = zext<?>(v7126)
  t186 = (v7129 << 0x3e)
  t187 = (v7138 & v7140)
  t188 = (v7167 + v7131)
  t189 = (v7187 ^ v7183)
  t190 = (v7189 * v7183)
  t191 = (v7200 >> 0x3c)
  t192 = (v7209 >> 0x20)
  t193 = (v7211 >> (zext<64>(extract<7:0>(v7202)) & 0x3f))
  t194 = (v7218 ^ v7196)
  t195 = (v7225 * v7183)
  t196 = (v7238 ^ v7236)
  t197 = (v7240 * v7236)
  t198 = (v7251 >> 0x3c)
  t199 = (v7247 >> 0x20)
  t200 = (v7262 >> (zext<64>(extract<7:0>(v7255)) & 0x3f))
  t201 = (v7269 ^ v7253)
  t202 = (v7276 * v7236)
  t203 = (v7283 ^ v7232)
  t204 = (v7294 ^ v7287)
  t205 = (v7303 + v7296)
  t206 = zext<?>(v7319)
  t207 = zext<?>(v7328)
  t208 = (v7336 >> 0x1f)
  t209 = concat(0x0, (((~(v7354) & ~(v7358)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7362)
  t211 = zext<?>(v7373)
  t212 = zext<?>(v7382)
  t213 = (v7374 << 0x1f)
  t214 = (v7329 | v7390)
  t215 = (v7305 >> 0x3e)
  t216 = concat(extract<63:8>(v7404), (extract<7:0>(v7404) + v3434))
  t217 = concat(0x1401b0d, (((~(v7421) & ~(v7425)) == 1) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v7363), ((v7475 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, ((((~(v7354) & ~(v7358)) == 1) ? 0x1 : 0x0) & ((v7475 == 1) ? 0x1 : 0x0)))
  t220 = concat(0x0, (((((~(v7354) & ~(v7358)) == 1) ? 0x1 : 0x0) & ((v7475 == 1) ? 0x1 : 0x0)) | (((~(v7421) & ~(v7425)) == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, ((((((~(v7354) & ~(v7358)) == 1) ? 0x1 : 0x0) & ((v7475 == 1) ? 0x1 : 0x0)) | (((~(v7421) & ~(v7425)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7404) + v3434)))
  t222 = (v7397 & v7501)
  t223 = zext<?>(v7511)
  t224 = (v7512 << 0x3e)
  t225 = (v7503 | v7514)
  t226 = (v7528 * v7521)
  t227 = -(v7313)
  t228 = (v7534 + v7530)
  t229 = (v7542 * v7560)
  t230 = (v7566 - v7562)
  t231 = (v7313 + v7151)
  t232 = (v7588 + v7562)
  t233 = (v7604 + v7596)
  t234 = (v7635 & v7633)
  t235 = (v6894 >> 0x1d)
  t236 = (v7644 & v7633)
  t237 = (v7651 * 0x44b5fad)
  t238 = (v7662 << 0x1d)
  t239 = (v7637 * 0x9110877)
  t240 = (v7675 << 0x1d)
  t241 = (v7637 * 0x44b5fad)
  t242 = (v7677 + v7684)
  t243 = (v7688 + v7664)
  t244 = (v7696 & v7706)
  t245 = (v7698 & v7706)
  t246 = zext<?>(v7722)
  t247 = zext<?>(v7727)
  t248 = zext<?>(v7732)
  t249 = (v7658 >> 0x1d)
  t250 = zext<?>(v7748)
  t251 = (v7671 >> 0x1d)
  t252 = zext<?>(v7764)
  t253 = concat(0x0, (((~(v7782) & ~(v7786)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v7790)
  t255 = concat(0x0, (((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v7816)
  t257 = zext<?>(v7827)
  t258 = concat(extract<63:8>(v7127), (v7125 << 0x4))
  t259 = concat(extract<63:8>(v7828), (extract<7:0>(v7827) | (v7125 << 0x4)))
  t260 = zext<?>(v7850)
  t261 = zext<?>(v7853)
  t262 = zext<?>(v7858)
  t263 = (v7859 << 0x3a)
  t264 = (v7867 | v7715)
  t265 = (v7881 - v7874)
  t266 = (v7883 * v6433)
  t267 = (v7891 + v7874)
  t268 = (v7932 + v7940)
  t269 = (v7942 * v7560)
  t270 = (v7964 - v7956)
  t271 = (v7980 - v7956)
  t272 = (v8000 + v7998)
  t273 = (v7956 + v2805)
  t274 = (v8026 + v8018)
  t275 = (v7950 * v8111)
  t276 = (v8111 - v8119)
  t277 = (v8133 + v8123)
  t278 = (v8155 + v8147)
  t279 = (v8185 + v8131)
  t280 = (v8209 + v5918)
  t281 = (v8225 + v8217)
  t282 = (v8411 * v8409)
  t283 = (v8417 >> 0x20)
  t284 = (v8426 >> 0x3c)
  t285 = (v8435 >> (zext<64>(extract<7:0>(v8428)) & 0x3f))
  t286 = (v8437 ^ v8413)
  t287 = (v8452 * v8409)
  t288 = (v8459 ^ v8407)
  t289 = (v8419 >> (zext<64>(extract<7:0>(v8428)) & 0x3f))
  t290 = (v8470 ^ v8413)
  t291 = (v8477 * v8409)
  t292 = (v8484 ^ v8407)
  t293 = (v8495 * v8488)
  t294 = (v8501 ^ v8497)
  t295 = (v8527 * v8463)
  t296 = -(v8529)
  t297 = (v8560 * v8488)
  t298 = (v8566 ^ v8562)
  t299 = (v8575 * v8463)
  t300 = -(v8577)
  t301 = (v8503 + v8317)
  t302 = (v8612 * v8488)
  t303 = (v8618 ^ v8614)
  t304 = concat(extract<63:8>(v8627), 0x0)
  t305 = concat(extract<63:8>(v8627), 0x8)
  t306 = extract<63:56>(v2048)
  t307 = extract<55:48>(v2048)
  t308 = extract<47:40>(v2048)
  t309 = extract<39:32>(v2048)
  t310 = extract<31:24>(v2048)
  t311 = extract<23:16>(v2048)
  t312 = extract<15:8>(v2048)
  t313 = extract<63:56>(v2050)
  t314 = extract<55:48>(v2050)
  t315 = extract<47:40>(v2050)
  t316 = extract<39:32>(v2050)
  t317 = extract<31:24>(v2050)
  t318 = extract<23:16>(v2050)
  t319 = extract<15:8>(v2050)
  t320 = extract<63:56>(v2054)
  t321 = extract<55:48>(v2054)
  t322 = extract<47:40>(v2054)
  t323 = extract<39:32>(v2054)
  t324 = extract<31:24>(v2054)
  t325 = extract<23:16>(v2054)
  t326 = extract<15:8>(v2054)
  t327 = extract<63:56>(v2058)
  t328 = extract<55:48>(v2058)
  t329 = extract<47:40>(v2058)
  t330 = extract<39:32>(v2058)
  t331 = extract<31:24>(v2058)
  t332 = extract<23:16>(v2058)
  t333 = extract<15:8>(v2058)
  t334 = extract<63:56>(v2056)
  t335 = extract<55:48>(v2056)
  t336 = extract<47:40>(v2056)
  t337 = extract<39:32>(v2056)
  t338 = extract<31:24>(v2056)
  t339 = extract<23:16>(v2056)
  t340 = extract<15:8>(v2056)
  t341 = extract<63:56>(v2051)
  t342 = extract<55:48>(v2051)
  t343 = extract<47:40>(v2051)
  t344 = extract<39:32>(v2051)
  t345 = extract<31:24>(v2051)
  t346 = extract<23:16>(v2051)
  t347 = extract<15:8>(v2051)
  t348 = extract<63:56>(v2053)
  t349 = extract<55:48>(v2053)
  t350 = extract<47:40>(v2053)
  t351 = extract<39:32>(v2053)
  t352 = extract<31:24>(v2053)
  t353 = extract<23:16>(v2053)
  t354 = extract<15:8>(v2053)
  t355 = extract<63:56>(v2055)
  t356 = extract<55:48>(v2055)
  t357 = extract<47:40>(v2055)
  t358 = extract<39:32>(v2055)
  t359 = extract<31:24>(v2055)
  t360 = extract<23:16>(v2055)
  t361 = extract<15:8>(v2055)
  t362 = extract<63:56>(v2057)
  t363 = extract<55:48>(v2057)
  t364 = extract<47:40>(v2057)
  t365 = extract<39:32>(v2057)
  t366 = extract<31:24>(v2057)
  t367 = extract<23:16>(v2057)
  t368 = extract<15:8>(v2057)
  t369 = extract<63:56>(v2403)
  t370 = extract<55:48>(v2403)
  t371 = extract<47:40>(v2403)
  t372 = extract<39:32>(v2403)
  t373 = extract<31:24>(v2403)
  t374 = extract<23:16>(v2403)
  t375 = extract<15:8>(v2403)
  t376 = extract<63:56>(v2059)
  t377 = extract<55:48>(v2059)
  t378 = extract<47:40>(v2059)
  t379 = extract<39:32>(v2059)
  t380 = extract<31:24>(v2059)
  t381 = extract<23:16>(v2059)
  t382 = extract<15:8>(v2059)
  t383 = extract<63:56>(v2049)
  t384 = extract<55:48>(v2049)
  t385 = extract<47:40>(v2049)
  t386 = extract<39:32>(v2049)
  t387 = extract<31:24>(v2049)
  t388 = extract<23:16>(v2049)
  t389 = extract<15:8>(v2049)
  t390 = extract<63:56>(v3042)
  t391 = extract<55:48>(v3042)
  t392 = extract<47:40>(v3042)
  t393 = extract<39:32>(v3042)
  t394 = extract<31:24>(v3042)
  t395 = extract<23:16>(v3042)
  t396 = extract<15:8>(v3042)
  t397 = extract<63:56>(v3070)
  t398 = extract<55:48>(v3070)
  t399 = extract<47:40>(v3070)
  t400 = extract<39:32>(v3070)
  t401 = extract<31:24>(v3070)
  t402 = extract<23:16>(v3070)
  t403 = extract<15:8>(v3070)
  t404 = extract<63:56>(v3083)
  t405 = extract<55:48>(v3083)
  t406 = extract<47:40>(v3083)
  t407 = extract<39:32>(v3083)
  t408 = extract<31:24>(v3083)
  t409 = extract<23:16>(v3083)
  t410 = extract<15:8>(v3083)
  t411 = extract<63:56>(v3111)
  t412 = extract<55:48>(v3111)
  t413 = extract<47:40>(v3111)
  t414 = extract<39:32>(v3111)
  t415 = extract<31:24>(v3111)
  t416 = extract<23:16>(v3111)
  t417 = extract<15:8>(v3111)
  t418 = extract<63:56>(v3124)
  t419 = extract<55:48>(v3124)
  t420 = extract<47:40>(v3124)
  t421 = extract<39:32>(v3124)
  t422 = extract<31:24>(v3124)
  t423 = extract<23:16>(v3124)
  t424 = extract<15:8>(v3124)
  t425 = extract<31:0>(v3271)
  t426 = (v3275 & 0x7fffffff)
  t427 = extract<31:0>((v3271 + v3152))
  t428 = (v3286 & 0x7fffffff)
  t429 = extract<31:0>(v3348)
  t430 = (v3355 & 0x7fffffff)
  t431 = (v3278 - v3289)
  t432 = extract<31:0>((v3381 + v3319))
  t433 = (extract<31:0>(v3348) + v3383)
  t434 = (v3386 & 0x7fffffff)
  t435 = (v3358 - v3411)
  t436 = (v3383 & 0x7fffffff)
  t437 = ((((((~(v3375) & ~(v3379)) == 1) ? 0x1 : 0x0) & ((v3467 == 1) ? 0x1 : 0x0)) | (((~(v3454) & ~(v3458)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3437) + 0x2))
  t438 = zext<?>(v3493)
  t439 = extract<63:56>(v3513)
  t440 = extract<55:48>(v3513)
  t441 = extract<47:40>(v3513)
  t442 = extract<39:32>(v3513)
  t443 = extract<31:24>(v3513)
  t444 = extract<23:16>(v3513)
  t445 = extract<15:8>(v3513)
  t446 = (v3781 - v3788)
  t447 = (extract<31:0>(v3800) & extract<31:0>(v3730))
  t448 = extract<63:56>(v3803)
  t449 = extract<55:48>(v3803)
  t450 = extract<47:40>(v3803)
  t451 = extract<39:32>(v3803)
  t452 = extract<31:24>(v3802)
  t453 = extract<23:16>(v3802)
  t454 = extract<15:8>(v3802)
  t455 = extract<63:56>(v3942)
  t456 = extract<55:48>(v3942)
  t457 = extract<47:40>(v3942)
  t458 = extract<39:32>(v3942)
  t459 = extract<31:24>(v3942)
  t460 = extract<23:16>(v3942)
  t461 = extract<15:8>(v3942)
  t462 = extract<63:56>(v5302)
  t463 = extract<55:48>(v5302)
  t464 = extract<47:40>(v5302)
  t465 = extract<39:32>(v5302)
  t466 = extract<31:24>(v5302)
  t467 = extract<23:16>(v5302)
  t468 = extract<15:8>(v5302)
  t469 = (v3802 & 0x1)
  t470 = extract<63:56>(v5345)
  t471 = extract<55:48>(v5345)
  t472 = extract<47:40>(v5345)
  t473 = extract<39:32>(v5345)
  t474 = extract<31:24>(v5344)
  t475 = extract<23:16>(v5344)
  t476 = extract<15:8>(v5344)
  t477 = extract<63:56>(v5918)
  t478 = extract<55:48>(v5918)
  t479 = extract<47:40>(v5918)
  t480 = extract<39:32>(v5918)
  t481 = extract<31:24>(v5918)
  t482 = extract<23:16>(v5918)
  t483 = extract<15:8>(v5918)
  t484 = extract<31:0>(v5937)
  t485 = (v5939 & extract<31:0>(v5942))
  t486 = (v5944 + v5944)
  t487 = extract<31:0>((v5937 + v5942))
  t488 = (v5961 - v5952)
  t489 = (extract<31:0>(v5986) & extract<31:0>(v5977))
  t490 = (v6001 & 0x7fffffff)
  t491 = (v5961 & 0x7fffffff)
  t492 = (v5966 & 0x7fffffff)
  t493 = extract<31:0>(v6032)
  t494 = (v6039 & 0x7fffffff)
  t495 = (extract<31:0>(v6032) + extract<31:0>(v6054))
  t496 = (v6006 - v6014)
  t497 = (v6022 - v6014)
  t498 = (v6061 + extract<31:0>(v6085))
  t499 = (v6104 - v5993)
  t500 = (v6115 - extract<31:0>(v6102))
  t501 = (extract<31:0>(v6160) & extract<31:0>(v6151))
  t502 = (v6104 & 0x7fffffff)
  t503 = (v6124 & 0x7fffffff)
  t504 = (v6042 - v6175)
  t505 = (extract<31:0>(v6054) + extract<31:0>(v6085))
  t506 = (v6217 & 0x7fffffff)
  t507 = (v6183 - v6175)
  t508 = (v5993 + extract<31:0>(v6102))
  t509 = -(v6259)
  t510 = (v6268 & 0x7fffffff)
  t511 = (((extract<7:0>(v6200) + extract<7:0>(v6193)) + (((((~(v6079) & ~(v6083)) == 1) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | (((~(v6209) & ~(v6213)) == 1) ? 0x1 : 0x0))) - ((((((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0) & ((v6282 == 1) ? 0x1 : 0x0)) | (((~(v6251) & ~(v6255)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6167)))
  t512 = zext<?>(v6332)
  t513 = extract<63:56>(v6433)
  t514 = extract<55:48>(v6433)
  t515 = extract<47:40>(v6433)
  t516 = extract<39:32>(v6433)
  t517 = extract<63:56>(v6457)
  t518 = extract<55:48>(v6457)
  t519 = extract<47:40>(v6457)
  t520 = extract<39:32>(v6457)
  t521 = extract<31:24>(v6457)
  t522 = extract<23:16>(v6457)
  t523 = extract<15:8>(v6457)
  t524 = (0x6401c72b & extract<31:0>(v6604))
  t525 = (v6606 + v6606)
  t526 = extract<31:0>((v6598 + v6604))
  t527 = (v6623 + 0x3861499b)
  t528 = (v6626 - v6614)
  t529 = (v6626 & 0x7fffffff)
  t530 = (v6637 & 0x7fffffff)
  t531 = (0x6401c72b - v6714)
  t532 = (0xc81afdd & extract<31:0>(v6778))
  t533 = extract<31:0>((v6768 + v6734))
  t534 = (v6810 + extract<31:0>(v6756))
  t535 = (v6722 - v6714)
  t536 = (v6813 + 0x104080d6)
  t537 = (v6856 - extract<31:0>(v6854))
  t538 = (v6867 - v6802)
  t539 = (v6856 & 0x7fffffff)
  t540 = (v6876 & 0x7fffffff)
  t541 = extract<31:24>(v6909)
  t542 = extract<23:16>(v6909)
  t543 = extract<15:8>(v6909)
  t544 = (0x640d7ee - v6901)
  t545 = (extract<31:0>(v6734) + extract<31:0>(v6756))
  t546 = (v6943 & 0x7fffffff)
  t547 = (v6802 + extract<31:0>(v6854))
  t548 = -(v7025)
  t549 = (v7034 & 0x7fffffff)
  t550 = (v6909 - v6901)
  t551 = (((0x4 + extract<7:0>(v6926)) + (((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6957 == 1) ? 0x1 : 0x0)) | (((~(v6935) & ~(v6939)) == 1) ? 0x1 : 0x0))) - (((((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0) | ((((~(v6848) & ~(v6852)) == 1) ? 0x1 : 0x0) & ((v7048 == 1) ? 0x1 : 0x0))) + (0x8 & extract<7:0>(v6975))))
  t552 = zext<?>(v7125)
  t553 = (0x2ba07d90 + extract<31:0>(v7305))
  t554 = (v7319 & 0x7fffffff)
  t555 = (0x2ba07d90 - v7328)
  t556 = (extract<31:0>(v7338) + extract<31:0>(v7360))
  t557 = (0x76005718 + v7362)
  t558 = (0x7fffffff & v7373)
  t559 = (0x76005718 - v7382)
  t560 = extract<63:56>(v7429)
  t561 = extract<55:48>(v7429)
  t562 = extract<47:40>(v7429)
  t563 = extract<39:32>(v7429)
  t564 = extract<31:24>(v7429)
  t565 = extract<23:16>(v7429)
  t566 = extract<15:8>(v7429)
  t567 = extract<63:56>(v7442)
  t568 = extract<55:48>(v7442)
  t569 = extract<47:40>(v7442)
  t570 = extract<39:32>(v7442)
  t571 = extract<31:24>(v7442)
  t572 = extract<23:16>(v7442)
  t573 = extract<15:8>(v7442)
  t574 = extract<63:56>(v6560)
  t575 = extract<55:48>(v6560)
  t576 = extract<47:40>(v6560)
  t577 = extract<39:32>(v6560)
  t578 = extract<31:24>(v6560)
  t579 = extract<23:16>(v6560)
  t580 = extract<15:8>(v6560)
  t581 = (v7362 & 0x7fffffff)
  t582 = ((((((~(v7354) & ~(v7358)) == 1) ? 0x1 : 0x0) & ((v7475 == 1) ? 0x1 : 0x0)) | (((~(v7421) & ~(v7425)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7404) + v3434))
  t583 = zext<?>(v7510)
  t584 = extract<63:56>(v7614)
  t585 = extract<55:48>(v7614)
  t586 = extract<47:40>(v7614)
  t587 = extract<39:32>(v7614)
  t588 = extract<31:24>(v7614)
  t589 = extract<23:16>(v7614)
  t590 = extract<15:8>(v7614)
  t591 = (extract<31:0>(v7637) * 0x1ffffffc)
  t592 = (extract<31:0>(v7651) * 0x9110877)
  t593 = (v7727 + v7722)
  t594 = (extract<31:0>(v7741) + v7732)
  t595 = (extract<31:0>(v7757) + v7748)
  t596 = (v7684 - v7708)
  t597 = (extract<31:0>(v7788) + v7764)
  t598 = (v7708 - v7715)
  t599 = (extract<31:0>(v7814) + v7790)
  t600 = (v6909 >> 0x1b)
  t601 = (extract<7:0>(v7827) | (v7125 << 0x4))
  t602 = zext<?>(v7849)
  t603 = (v7850 * 0x44b5fad)
  t604 = (v7853 + v7816)
  t605 = extract<63:56>(v7895)
  t606 = extract<55:48>(v7895)
  t607 = extract<47:40>(v7895)
  t608 = extract<39:32>(v7895)
  t609 = extract<31:24>(v7895)
  t610 = extract<23:16>(v7895)
  t611 = extract<15:8>(v7895)
  t612 = extract<63:56>(v8042)
  t613 = extract<55:48>(v8042)
  t614 = extract<47:40>(v8042)
  t615 = extract<39:32>(v8042)
  t616 = extract<31:24>(v8042)
  t617 = extract<23:16>(v8042)
  t618 = extract<15:8>(v8042)
  t619 = extract<63:56>(v8297)
  t620 = extract<55:48>(v8297)
  t621 = extract<47:40>(v8297)
  t622 = extract<39:32>(v8297)
  t623 = extract<31:24>(v8297)
  t624 = extract<23:16>(v8297)
  t625 = extract<15:8>(v8297)
  t626 = extract<63:56>(v8273)
  t627 = extract<55:48>(v8273)
  t628 = extract<47:40>(v8273)
  t629 = extract<39:32>(v8273)
  t630 = extract<31:24>(v8273)
  t631 = extract<23:16>(v8273)
  t632 = extract<15:8>(v8273)
  t633 = extract<63:56>(v8281)
  t634 = extract<55:48>(v8281)
  t635 = extract<47:40>(v8281)
  t636 = extract<39:32>(v8281)
  t637 = extract<31:24>(v8281)
  t638 = extract<23:16>(v8281)
  t639 = extract<15:8>(v8281)
  t640 = extract<63:56>(v8313)
  t641 = extract<55:48>(v8313)
  t642 = extract<47:40>(v8313)
  t643 = extract<39:32>(v8313)
  t644 = extract<31:24>(v8313)
  t645 = extract<23:16>(v8313)
  t646 = extract<15:8>(v8313)
  t647 = extract<63:56>(v8311)
  t648 = extract<55:48>(v8311)
  t649 = extract<47:40>(v8311)
  t650 = extract<39:32>(v8311)
  t651 = extract<31:24>(v8311)
  t652 = extract<23:16>(v8311)
  t653 = extract<15:8>(v8311)
  t654 = extract<63:56>(-(v8568))
  t655 = extract<55:48>(-(v8568))
  t656 = extract<47:40>(-(v8568))
  t657 = extract<39:32>(-(v8568))
  t658 = extract<31:24>(-(v8568))
  t659 = extract<23:16>(-(v8568))
  t660 = extract<15:8>(-(v8568))
  t661 = -(v8568)
  t662 = (v8627 - 0x40)
  t663 = (v8627 - 0x320)
  t664 = extract<63:56>(v8608)
  t665 = extract<55:48>(v8608)
  t666 = extract<47:40>(v8608)
  t667 = extract<39:32>(v8608)
  t668 = extract<31:24>(v8608)
  t669 = extract<23:16>(v8608)
  t670 = extract<15:8>(v8608)
  t671 = extract<63:56>(v8627)
  t672 = extract<55:48>(v8627)
  t673 = extract<47:40>(v8627)
  t674 = extract<39:32>(v8627)
  t675 = extract<31:24>(v8627)
  t676 = extract<23:16>(v8627)
  t677 = extract<15:8>(v8627)
  t678 = extract<63:56>(v8635)
  t679 = extract<55:48>(v8635)
  t680 = extract<47:40>(v8635)
  t681 = extract<39:32>(v8635)
  t682 = extract<31:24>(v8635)
  t683 = extract<23:16>(v8635)
  t684 = extract<15:8>(v8635)
  t685 = extract<63:56>(v8656)
  t686 = extract<55:48>(v8656)
  t687 = extract<47:40>(v8656)
  t688 = extract<39:32>(v8656)
  t689 = extract<31:24>(v8656)
  t690 = extract<23:16>(v8656)
  t691 = extract<15:8>(v8656)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d03464: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b03323: mov rbp, rsp
    rbp = v2783;

    // 0x140b0332d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b03338: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x140b0335f: mov rsi, rdx
    rsi = v2846;

    // 0x140b03366: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140b033a1: or rdx, rsi
    rdx = v2848;

    // 0x140b033ae: mov rsi, rcx
    rsi = v2943;

    // 0x140b033c8: add rax, rdi
    rax = v2975;

    // 0x140b033ff: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140b0340c: mov r8, rsi
    r8 = v3055;

    // 0x140b03413: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140b0341c: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140b0342b: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140b03433: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140b0343f: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140b0344e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140b0345d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x140b034cf: imul r9, r8
    r9 = v3164;

    // 0x140b034d8: mov r8, rdi
    r8 = v3152;

    // 0x140b034e3: imul rax, rsi
    rax = t1;

    // 0x140b034e7: mov r10d, eax
    r10 = t2;

    // 0x140b034ea: and r10d, edx
    r10 = t3;

    // 0x140b034ed: lea esi, [rax + rdi]
    rsi = t4;

    // 0x140b034f0: and esi, edx
    rsi = t5;

    // 0x140b034f2: mov r11, rdi
    r11 = v3152;

    // 0x140b03503: mov r15, r11
    r15 = v3310;

    // 0x140b03512: mov r11, rax
    r11 = v3271;

    // 0x140b03515: shr r11, 0x1f
    r11 = t6;

    // 0x140b03519: mov edi, r11d
    rdi = t7;

    // 0x140b0351c: and edi, edx
    rdi = t8;

    // 0x140b03523: seta cl
    rcx = t9;

    // 0x140b03526: lea r10d, [rcx + r15]
    r10 = t10;

    // 0x140b0352a: add r11d, r10d
    r11 = t11;

    // 0x140b0352d: mov r15d, r11d
    r15 = t11;

    // 0x140b03530: shl r11, 0x1f
    r11 = t12;

    // 0x140b03534: or rsi, r11
    rsi = t13;

    // 0x140b03537: and r15d, edx
    r15 = t14;

    // 0x140b03545: shr rax, 0x3e
    rax = t15;

    // 0x140b03549: add al, r8b
    rax = t16;

    // 0x140b0354f: seta dil
    rdi = t17;

    // 0x140b0355a: sete r10b
    r10 = t18;

    // 0x140b0355e: and cl, r10b
    rcx = t19;

    // 0x140b03561: or cl, dil
    rcx = t20;

    // 0x140b03564: add cl, al
    rcx = t21;

    // 0x140b03566: movzx eax, cl
    rax = t22;

    // 0x140b03569: shl rax, 0x3e
    rax = t23;

    // 0x140b03577: and rsi, rcx
    rsi = t24;

    // 0x140b0357a: or rsi, rax
    rsi = t25;

    // 0x140b03587: mov rdi, rsi
    rdi = v3513;

    // 0x140b0358a: xor rdi, rax
    rdi = t26;

    // 0x140b0358d: imul rdi, rax
    rdi = t27;

    // 0x140b03591: mov rcx, rdi
    rcx = v3531;

    // 0x140b03594: shr rcx, 0x3c
    rcx = t28;

    // 0x140b03598: mov r11, rdi
    r11 = v3531;

    // 0x140b0359b: shr r11, 0x20
    r11 = t29;

    // 0x140b0359f: shr r11, cl
    r11 = t30;

    // 0x140b035a2: xor r11, rdi
    r11 = t31;

    // 0x140b035a5: imul r11, rax
    r11 = t32;

    // 0x140b035b3: mov rdi, rsi
    rdi = v3513;

    // 0x140b035b6: xor rdi, rax
    rdi = t33;

    // 0x140b035b9: imul rdi, rax
    rdi = t34;

    // 0x140b035bd: mov rcx, rdi
    rcx = v3582;

    // 0x140b035c0: shr rcx, 0x3c
    rcx = t35;

    // 0x140b035c4: mov r10, rdi
    r10 = v3582;

    // 0x140b035c7: shr r10, 0x20
    r10 = t36;

    // 0x140b035cb: shr r10, cl
    r10 = t37;

    // 0x140b035ce: xor r10, rdi
    r10 = t38;

    // 0x140b035d1: imul r10, rax
    r10 = t39;

    // 0x140b035d5: xor r10, r11
    r10 = t40;

    // 0x140b035e2: xor rdi, r10
    rdi = t41;

    // 0x140b035ef: mov r10, rsi
    r10 = v3513;

    // 0x140b035f9: xor r10, rax
    r10 = t42;

    // 0x140b035fc: imul r10, rax
    r10 = t43;

    // 0x140b03600: mov rcx, r10
    rcx = v3660;

    // 0x140b03603: shr rcx, 0x3c
    rcx = t44;

    // 0x140b03607: mov r15, r10
    r15 = v3660;

    // 0x140b0360a: shr r15, 0x20
    r15 = t45;

    // 0x140b0360e: shr r15, cl
    r15 = t46;

    // 0x140b03611: xor r15, r10
    r15 = t47;

    // 0x140b03614: imul r15, rax
    r15 = t48;

    // 0x140b03618: xor r15, r11
    r15 = t49;

    // 0x140b03625: xor rcx, r15
    rcx = t50;

    // 0x140b0362a: or rcx, rdi
    rcx = t51;

    // 0x140b0362d: sete al
    rax = t52;

    // 0x140b0363a: xor rsi, rdi
    rsi = t53;

    // 0x140b0363d: imul rsi, rdi
    rsi = t54;

    // 0x140b03641: mov rcx, rsi
    rcx = v3741;

    // 0x140b03644: shr rcx, 0x3c
    rcx = t55;

    // 0x140b03648: mov r15, rsi
    r15 = v3741;

    // 0x140b0364b: shr r15, 0x20
    r15 = t56;

    // 0x140b0364f: shr r15, cl
    r15 = t57;

    // 0x140b03652: xor r15, rsi
    r15 = t58;

    // 0x140b03655: imul r15, rdi
    r15 = t59;

    // 0x140b03659: xor r15, r11
    r15 = t60;

    // 0x140b0366e: sete cl
    rcx = t61;

    // 0x140b03671: and ecx, eax
    rcx = t62;

    // 0x140b0367d: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2861;

    // 0x140b03697: imul r14, rcx
    r14 = t63;

    // 0x140b0369b: add rax, r14
    rax = t64;

    // 0x140b0369e: mov r8, qword ptr [rbp - 0x18]
    r8 = v2891;

    // 0x140b036a2: imul rax, r8
    rax = v3869;

    // 0x140b036b0: mov r14, qword ptr [rbp - 0x38]
    r14 = v2818;

    // 0x140b036ba: sub rcx, rax
    rcx = t65;

    // 0x140b036c7: add rsi, rcx
    rsi = t66;

    // 0x140b036cd: add r9, rax
    r9 = t67;

    // 0x140b036d0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2846;

    // 0x140b036d8: add r9, rsi
    r9 = v3928;

    // 0x140b03702: mov rdi, rcx
    rdi = v3963;

    // 0x140b03719: imul rcx, r8
    rcx = v4010;

    // 0x140b03751: add rax, rsi
    rax = v4067;

    // 0x140b03765: mov r15, qword ptr [rbp - 0x60]
    r15 = v3098;

    // 0x140b03769: mov rdi, r15
    rdi = v4100;

    // 0x140b0376c: xor rdi, rsi
    rdi = v4098;

    // 0x140b03773: mov rcx, rdi
    rcx = v4111;

    // 0x140b0377a: mov rax, rdi
    rax = v4111;

    // 0x140b03791: mov r8, r15
    r8 = v4100;

    // 0x140b03794: xor r8, rdi
    r8 = v4147;

    // 0x140b0379b: mov rcx, r8
    rcx = v4158;

    // 0x140b037a2: mov rdx, r8
    rdx = v4158;

    // 0x140b037c1: mov rdi, r15
    rdi = v4100;

    // 0x140b037c4: xor rdi, rsi
    rdi = v4202;

    // 0x140b037cb: mov rcx, rdi
    rcx = v4213;

    // 0x140b037d2: mov r9, rdi
    r9 = v4213;

    // 0x140b037fd: mov rdi, r15
    rdi = v4100;

    // 0x140b03800: xor rdi, rsi
    rdi = v4269;

    // 0x140b03807: mov rcx, rdi
    rcx = v4280;

    // 0x140b0380e: mov r9, rdi
    r9 = v4280;

    // 0x140b03859: mov r9, r15
    r9 = v4100;

    // 0x140b0385c: xor r9, r8
    r9 = v4380;

    // 0x140b03863: mov rcx, r9
    rcx = v4391;

    // 0x140b0386a: mov r10, r9
    r10 = v4391;

    // 0x140b03895: mov rdx, rax
    rdx = v4452;

    // 0x140b038a6: mov rax, r15
    rax = v4100;

    // 0x140b038a9: xor rax, r8
    rax = v4472;

    // 0x140b038b0: mov rcx, rax
    rcx = v4483;

    // 0x140b038b7: mov rdi, rax
    rdi = v4483;

    // 0x140b038ce: mov r10, r15
    r10 = v4100;

    // 0x140b038d1: xor r10, r9
    r10 = v4519;

    // 0x140b038d8: mov rcx, r10
    rcx = v4530;

    // 0x140b038df: mov rax, r10
    rax = v4530;

    // 0x140b03901: mov r9, r15
    r9 = v4100;

    // 0x140b03904: xor r9, r8
    r9 = v4581;

    // 0x140b0390b: mov rcx, r9
    rcx = v4592;

    // 0x140b03912: mov r10, r9
    r10 = v4592;

    // 0x140b03919: shr r10, cl
    r10 = v4607;

    // 0x140b03929: mov rdi, rcx
    rdi = v4623;

    // 0x140b03958: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3055;

    // 0x140b0396f: sub r8, rsi
    r8 = v4707;

    // 0x140b03972: imul r8, rcx
    r8 = v4709;

    // 0x140b03976: mov rcx, rdi
    rcx = v4630;

    // 0x140b03989: mov r9, r15
    r9 = v4100;

    // 0x140b0398c: xor r9, rdi
    r9 = v4732;

    // 0x140b03993: mov rcx, r9
    rcx = v4743;

    // 0x140b0399a: mov r10, r9
    r10 = v4743;

    // 0x140b039ab: mov rdi, rdx
    rdi = v4687;

    // 0x140b039d6: mov rbx, rdx
    rbx = v4825;

    // 0x140b039e7: mov rdi, r15
    rdi = v4100;

    // 0x140b039ea: xor rdi, rdx
    rdi = v4845;

    // 0x140b039f1: mov rcx, rdi
    rcx = v4856;

    // 0x140b039f8: mov r9, rdi
    r9 = v4856;

    // 0x140b03a0c: add r8, rsi
    r8 = v4717;

    // 0x140b03a29: mov rax, r15
    rax = v4100;

    // 0x140b03a2c: xor rax, rsi
    rax = v4929;

    // 0x140b03a33: mov rcx, rax
    rcx = v4940;

    // 0x140b03a3a: mov rdx, rax
    rdx = v4940;

    // 0x140b03a41: shr rdx, cl
    rdx = v4955;

    // 0x140b03a51: mov r9, r15
    r9 = v4100;

    // 0x140b03a54: xor r9, rdi
    r9 = v4976;

    // 0x140b03a5b: mov rcx, r9
    rcx = v4987;

    // 0x140b03a62: mov rax, r9
    rax = v4987;

    // 0x140b03a84: mov rdi, r15
    rdi = v4100;

    // 0x140b03a87: xor rdi, rsi
    rdi = v5038;

    // 0x140b03a8e: mov rcx, rdi
    rcx = v5049;

    // 0x140b03a95: mov r10, rdi
    r10 = v5049;

    // 0x140b03ac6: mov r9, rdx
    r9 = v5114;

    // 0x140b03ada: mov rsi, r15
    rsi = v4100;

    // 0x140b03add: xor rsi, rdx
    rsi = v5134;

    // 0x140b03ae4: mov rcx, rsi
    rcx = v5145;

    // 0x140b03aeb: mov rdi, rsi
    rdi = v5145;

    // 0x140b03b21: mov rsi, rcx
    rsi = v5239;

    // 0x140b03b24: add r13, r8
    r13 = v4903;

    // 0x140b03b31: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3513;

    // 0x140b03b38: xor rdx, rax
    rdx = t68;

    // 0x140b03b3b: imul rdx, rax
    rdx = t69;

    // 0x140b03b3f: mov rcx, rdx
    rcx = v5262;

    // 0x140b03b42: shr rcx, 0x3c
    rcx = t70;

    // 0x140b03b46: mov rdi, rdx
    rdi = v5262;

    // 0x140b03b49: shr rdi, 0x20
    rdi = t71;

    // 0x140b03b4d: shr rdi, cl
    rdi = t72;

    // 0x140b03b50: xor rdi, rdx
    rdi = t73;

    // 0x140b03b53: imul rdi, rax
    rdi = t74;

    // 0x140b03b57: xor rdi, r11
    rdi = t75;

    // 0x140b03b5a: mov r11, rdi
    r11 = v5302;

    // 0x140b03b64: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2891;

    // 0x140b03b6e: mov rax, qword ptr [rbp - 0x40]
    rax = v3803;

    // 0x140b03b72: and eax, ecx
    rax = t76;

    // 0x140b03b85: imul r8, rsi
    r8 = v5365;

    // 0x140b03b8d: sub r11, rsi
    r11 = t77;

    // 0x140b03b9d: add r11, rcx
    r11 = t78;

    // 0x140b03ba0: imul r11, rax
    r11 = t79;

    // 0x140b03ba4: sub rsi, r11
    rsi = t80;

    // 0x140b03bb1: mov r10, r15
    r10 = v4100;

    // 0x140b03bb4: xor r10, rdi
    r10 = v5417;

    // 0x140b03bbb: mov rcx, r10
    rcx = v5428;

    // 0x140b03bc2: mov rax, r10
    rax = v5428;

    // 0x140b03bc9: shr rax, cl
    rax = v5443;

    // 0x140b03bd6: add rdx, rsi
    rdx = t81;

    // 0x140b03bea: mov r10, r15
    r10 = v4100;

    // 0x140b03bed: xor r10, rdi
    r10 = v5478;

    // 0x140b03bf4: mov rcx, r10
    rcx = v5489;

    // 0x140b03bfb: mov rsi, r10
    rsi = v5489;

    // 0x140b03c19: mov r10, r15
    r10 = v4100;

    // 0x140b03c1c: xor r10, rdi
    r10 = v5536;

    // 0x140b03c23: mov rcx, r10
    rcx = v5547;

    // 0x140b03c2a: mov rbx, r10
    rbx = v5547;

    // 0x140b03c58: mov rdi, r14
    rdi = v3885;

    // 0x140b03c5f: mov r9, qword ptr [rbp - 0x10]
    r9 = v2846;

    // 0x140b03c83: mov rbx, r15
    rbx = v4100;

    // 0x140b03c86: xor rbx, rdi
    rbx = v5653;

    // 0x140b03c8d: mov rcx, rbx
    rcx = v5664;

    // 0x140b03c94: mov r14, rbx
    r14 = v5664;

    // 0x140b03cbe: mov r9, rdi
    r9 = v5735;

    // 0x140b03ccb: mov rbx, r15
    rbx = v4100;

    // 0x140b03cce: xor rbx, rdi
    rbx = v5739;

    // 0x140b03cd5: mov rcx, rbx
    rcx = v5750;

    // 0x140b03cdc: mov r10, rbx
    r10 = v5750;

    // 0x140b03d02: mov rax, r10
    rax = v5810;

    // 0x140b03d0b: sub rax, r11
    rax = t82;

    // 0x140b03d0e: sub rax, rdx
    rax = v5846;

    // 0x140b03d1b: add rcx, rax
    rcx = t83;

    // 0x140b03d28: add r13, r11
    r13 = t84;

    // 0x140b03d2b: add r13, rdx
    r13 = v5888;

    // 0x140b03d38: add rax, r13
    rax = t85;

    // 0x140b03d3f: add rax, rcx
    rax = v5906;

    // 0x140b03d46: mov r10, qword ptr [rbp - 0x100]
    r10 = v3083;

    // 0x140b03d4d: mov ecx, r10d
    rcx = t86;

    // 0x140b03d50: mov r9, qword ptr [rbp - 0x48]
    r9 = v3070;

    // 0x140b03d54: and ecx, r9d
    rcx = t87;

    // 0x140b03d57: add ecx, ecx
    rcx = t88;

    // 0x140b03d59: lea eax, [r10 + r9]
    rax = t89;

    // 0x140b03d5d: mov r11d, eax
    r11 = t89;

    // 0x140b03d60: sub eax, ecx
    rax = t90;

    // 0x140b03d62: mov rdx, r9
    rdx = v5942;

    // 0x140b03d65: shr rdx, 0x1e
    rdx = t91;

    // 0x140b03d69: mov rcx, r10
    rcx = v5937;

    // 0x140b03d6c: shr rcx, 0x1e
    rcx = t92;

    // 0x140b03d70: and ecx, edx
    rcx = t93;

    // 0x140b03d72: mov edi, r10d
    rdi = t94;

    // 0x140b03d7a: and edi, edx
    rdi = t95;

    // 0x140b03d7c: and r11d, edx
    r11 = t96;

    // 0x140b03d7f: and eax, edx
    rax = t97;

    // 0x140b03d81: mov r13, r10
    r13 = v5937;

    // 0x140b03d84: shr r13, 0x1f
    r13 = t98;

    // 0x140b03d88: mov ebx, r13d
    rbx = t99;

    // 0x140b03d8b: and ebx, edx
    rbx = t100;

    // 0x140b03d93: mov rsi, r9
    rsi = v5942;

    // 0x140b03d96: shr rsi, 0x1f
    rsi = t101;

    // 0x140b03d9a: add r13d, esi
    r13 = t102;

    // 0x140b03da2: seta dl
    rdx = t103;

    // 0x140b03dab: seta r8b
    r8 = t104;

    // 0x140b03daf: add r13d, edx
    r13 = t105;

    // 0x140b03db2: mov r11d, r13d
    r11 = t105;

    // 0x140b03db5: sub r13d, ecx
    r13 = t106;

    // 0x140b03db8: sub r13d, r8d
    r13 = t107;

    // 0x140b03dbb: mov r14d, r13d
    r14 = t107;

    // 0x140b03dbe: shl r13, 0x1f
    r13 = t108;

    // 0x140b03dc2: or rax, r13
    rax = t109;

    // 0x140b03dc5: mov rdi, r9
    rdi = v5942;

    // 0x140b03dc8: shr rdi, 0x3d
    rdi = t110;

    // 0x140b03dcc: mov r13, r10
    r13 = v5937;

    // 0x140b03dcf: shr r10, 0x3d
    r10 = t111;

    // 0x140b03dd3: and r10d, edi
    r10 = t112;

    // 0x140b03dd6: and r11d, r12d
    r11 = t113;

    // 0x140b03dd9: and r14d, r12d
    r14 = t114;

    // 0x140b03ddc: mov rdi, r9
    rdi = v5942;

    // 0x140b03ddf: shr rdi, 0x3e
    rdi = t115;

    // 0x140b03de3: shr r13, 0x3e
    r13 = t116;

    // 0x140b03dea: seta bl
    rbx = t117;

    // 0x140b03ded: add esi, edx
    rsi = t118;

    // 0x140b03df5: sete sil
    rsi = t119;

    // 0x140b03df9: and dl, sil
    rdx = t120;

    // 0x140b03dfc: or dl, bl
    rdx = t121;

    // 0x140b03e01: seta bl
    rbx = t122;

    // 0x140b03e04: add ecx, r8d
    rcx = t123;

    // 0x140b03e07: neg ecx
    rcx = t124;

    // 0x140b03e0f: sete cl
    rcx = t125;

    // 0x140b03e12: and r8b, cl
    r8 = t126;

    // 0x140b03e15: or r8b, bl
    r8 = t127;

    // 0x140b03e18: add r8b, r10b
    r8 = t128;

    // 0x140b03e1b: add r13b, dil
    r13 = t129;

    // 0x140b03e1e: add r13b, dl
    r13 = t130;

    // 0x140b03e21: sub r13b, r8b
    r13 = t131;

    // 0x140b03e24: movzx ecx, r13b
    rcx = t132;

    // 0x140b03e28: shl rcx, 0x3e
    rcx = t133;

    // 0x140b03e36: and rax, rdx
    rax = t134;

    // 0x140b03e39: or rax, rcx
    rax = t135;

    // 0x140b03e3c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3042;

    // 0x140b03e40: sub rdx, rax
    rdx = t136;

    // 0x140b03e50: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5212;

    // 0x140b03e56: or rdi, qword ptr [rbp - 0x58]
    rdi = v2921;

    // 0x140b03e5a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5781;

    // 0x140b03e5e: or rcx, qword ptr [rbp - 0x18]
    rcx = v5627;

    // 0x140b03e62: or rdi, rcx
    rdi = v6404;

    // 0x140b03e65: mov r8, rcx
    r8 = v6404;

    // 0x140b03e6c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5345;

    // 0x140b03e70: or rdi, rsi
    rdi = v6431;

    // 0x140b03e77: mov rcx, rdx
    rcx = v6361;

    // 0x140b03e7a: imul rcx, rdi
    rcx = t137;

    // 0x140b03e7e: add rcx, rax
    rcx = t138;

    // 0x140b03e85: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4801;

    // 0x140b03e93: mov dil, byte ptr [rbp - 1]
    rdi = t139;

    // 0x140b03e97: not dil
    rdi = t140;

    // 0x140b03e9a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3137;

    // 0x140b03e9e: sub r9, rdx
    r9 = t141;

    // 0x140b03ea1: mov rax, r8
    rax = v6418;

    // 0x140b03ea4: or rax, qword ptr [rbp - 0x20]
    rax = v5324;

    // 0x140b03ea8: mov bl, byte ptr [rbp - 0x30]
    rbx = t142;

    // 0x140b03eab: or dil, bl
    rdi = t140;

    // 0x140b03ec1: or r12, rax
    r12 = v6501;

    // 0x140b03ec4: or r12, rsi
    r12 = t143;

    // 0x140b03ec7: imul r12, r9
    r12 = t144;

    // 0x140b03ecb: add r12, rdx
    r12 = t145;

    // 0x140b03edf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4825;

    // 0x140b03ee3: or rdi, qword ptr [rbp - 0xe0]
    rdi = v4689;

    // 0x140b03eee: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3152;

    // 0x140b03efd: mov r9, qword ptr [rbp - 0x118]
    r9 = v3111;

    // 0x140b03f04: and ecx, r9d
    rcx = t146;

    // 0x140b03f07: add ecx, ecx
    rcx = t147;

    // 0x140b03f09: lea r14d, [rdx + r9]
    r14 = t148;

    // 0x140b03f0d: add r14d, 0x3861499b
    r14 = t149;

    // 0x140b03f14: mov esi, r14d
    rsi = t149;

    // 0x140b03f17: sub r14d, ecx
    r14 = t150;

    // 0x140b03f23: sub r15, r8
    r15 = v4100;

    // 0x140b03f30: add r15, r10
    r15 = v6669;

    // 0x140b03f37: imul r15, rdi
    r15 = v6671;

    // 0x140b03f46: and esi, ecx
    rsi = t151;

    // 0x140b03f48: and r14d, ecx
    r14 = t152;

    // 0x140b03f51: mov r15, r9
    r15 = v6604;

    // 0x140b03f54: shr r15, 0x1f
    r15 = t153;

    // 0x140b03f5c: seta dl
    rdx = t154;

    // 0x140b03f62: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3310;

    // 0x140b03f6c: mov rdi, r9
    rdi = v6604;

    // 0x140b03f6f: shr rdi, 0x1e
    rdi = t155;

    // 0x140b03f7e: and eax, edi
    rax = t156;

    // 0x140b03f80: lea edi, [rcx + r15]
    rdi = t157;

    // 0x140b03f84: add edi, edx
    rdi = t158;

    // 0x140b03f96: seta r8b
    r8 = t159;

    // 0x140b03f9a: add edi, ebx
    rdi = t160;

    // 0x140b03f9c: mov esi, edi
    rsi = t160;

    // 0x140b03f9e: sub edi, r8d
    rdi = t161;

    // 0x140b03fa1: sub edi, eax
    rdi = t162;

    // 0x140b03fa3: mov r11d, edi
    r11 = t162;

    // 0x140b03fa6: shl rdi, 0x1f
    rdi = t163;

    // 0x140b03faa: or r14, rdi
    r14 = t164;

    // 0x140b03fad: and esi, r13d
    rsi = t165;

    // 0x140b03fb0: and r11d, r13d
    r11 = t166;

    // 0x140b03fb7: mov rdi, r9
    rdi = v6604;

    // 0x140b03fba: shr rdi, 0x3e
    rdi = t167;

    // 0x140b03fc0: seta bl
    rbx = t168;

    // 0x140b03fc3: add r15d, edx
    r15 = t169;

    // 0x140b03fcd: sete r15b
    r15 = t170;

    // 0x140b03fd1: and dl, r15b
    rdx = t171;

    // 0x140b03fd4: or dl, bl
    rdx = t172;

    // 0x140b03fd6: shr r9, 0x3d
    r9 = t173;

    // 0x140b03fe4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3419;

    // 0x140b03ff4: and r15b, r9b
    r15 = t174;

    // 0x140b03ff7: add eax, r8d
    rax = t175;

    // 0x140b03ffa: neg eax
    rax = t176;

    // 0x140b04001: sete al
    rax = t177;

    // 0x140b04004: and r8b, al
    r8 = t178;

    // 0x140b0400a: seta al
    rax = t179;

    // 0x140b04017: mov r9, qword ptr [rbp - 0x110]
    r9 = v3942;

    // 0x140b0401e: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4079;

    // 0x140b04029: or al, r8b
    rax = t180;

    // 0x140b0402c: add al, r15b
    rax = t181;

    // 0x140b0402f: add cl, dil
    rcx = t182;

    // 0x140b04032: add cl, dl
    rcx = t183;

    // 0x140b04034: sub cl, al
    rcx = t184;

    // 0x140b04036: movzx r8d, cl
    r8 = t185;

    // 0x140b0403a: mov rax, r8
    rax = v7127;

    // 0x140b0403d: shl rax, 0x3e
    rax = t186;

    // 0x140b04041: mov r15, r14
    r15 = v6894;

    // 0x140b0404e: and r15, rcx
    r15 = t187;

    // 0x140b04051: mov r11, qword ptr [rbp - 0x48]
    r11 = v6646;

    // 0x140b04055: add r11, qword ptr [rbp - 0x30]
    r11 = v6690;

    // 0x140b0405c: add r15, r10
    r15 = v7142;

    // 0x140b0405f: add r15, rax
    r15 = t188;

    // 0x140b0406c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3513;

    // 0x140b04073: mov rdx, rdi
    rdx = v7185;

    // 0x140b04076: xor rdx, rax
    rdx = t189;

    // 0x140b04079: imul rdx, rax
    rdx = t190;

    // 0x140b0407d: mov rcx, rdx
    rcx = v7196;

    // 0x140b04080: shr rcx, 0x3c
    rcx = t191;

    // 0x140b04084: mov rsi, rdx
    rsi = v7196;

    // 0x140b04087: shr rsi, 0x20
    rsi = t192;

    // 0x140b0408b: shr rsi, cl
    rsi = t193;

    // 0x140b0408e: xor rsi, rdx
    rsi = t194;

    // 0x140b04091: imul rsi, rax
    rsi = t195;

    // 0x140b0409f: mov rdx, rdi
    rdx = v7185;

    // 0x140b040a2: xor rdx, rax
    rdx = t196;

    // 0x140b040a5: imul rdx, rax
    rdx = t197;

    // 0x140b040a9: mov rcx, rdx
    rcx = v7247;

    // 0x140b040ac: mov rdi, rdx
    rdi = v7247;

    // 0x140b040af: shr rcx, 0x3c
    rcx = t198;

    // 0x140b040b3: shr rdx, 0x20
    rdx = t199;

    // 0x140b040b7: shr rdx, cl
    rdx = t200;

    // 0x140b040ba: xor rdx, rdi
    rdx = t201;

    // 0x140b040bd: imul rdx, rax
    rdx = t202;

    // 0x140b040c1: xor rdx, rsi
    rdx = t203;

    // 0x140b040ce: xor rax, rdx
    rax = t204;

    // 0x140b040db: add rcx, rax
    rcx = t205;

    // 0x140b040de: imul r15, qword ptr [rbp - 0x20]
    r15 = v7175;

    // 0x140b040e3: mov rax, qword ptr [rbp - 0x88]
    rax = v3152;

    // 0x140b040ea: add eax, ecx
    rax = t206;

    // 0x140b040ec: and eax, r13d
    rax = t207;

    // 0x140b040ef: mov rsi, rcx
    rsi = v7305;

    // 0x140b040f2: shr rsi, 0x1f
    rsi = t208;

    // 0x140b040fb: seta dl
    rdx = t209;

    // 0x140b040fe: add esi, edx
    rsi = t210;

    // 0x140b04100: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3310;

    // 0x140b04107: add edi, esi
    rdi = t211;

    // 0x140b04109: and r13d, edi
    r13 = t212;

    // 0x140b0410c: shl rdi, 0x1f
    rdi = t213;

    // 0x140b04110: or rax, rdi
    rax = t214;

    // 0x140b04113: shr rcx, 0x3e
    rcx = t215;

    // 0x140b04117: add cl, byte ptr [rbp - 0x98]
    rcx = t216;

    // 0x140b04121: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2673;

    // 0x140b04128: mov r9, qword ptr [rbp - 0x10]
    r9 = v5918;

    // 0x140b0412f: mov r9, qword ptr [rbp - 0x78]
    r9 = v6457;

    // 0x140b04137: seta bl
    rbx = t217;

    // 0x140b0413e: mov r12, rdi
    r12 = v7427;

    // 0x140b04147: sete sil
    rsi = t218;

    // 0x140b0414b: and dl, sil
    rdx = t219;

    // 0x140b0414e: or dl, bl
    rdx = t220;

    // 0x140b04150: add dl, cl
    rdx = t221;

    // 0x140b0415c: and rax, rcx
    rax = t222;

    // 0x140b0415f: movzx ecx, dl
    rcx = t223;

    // 0x140b04162: shl rcx, 0x3e
    rcx = t224;

    // 0x140b04166: or rax, rcx
    rax = t225;

    // 0x140b04173: imul rcx, rax
    rcx = t226;

    // 0x140b04177: sub r10, r15
    r10 = t227;

    // 0x140b0417a: add r10, rcx
    r10 = t228;

    // 0x140b0417d: mov rax, qword ptr [rbp - 0x60]
    rax = v6671;

    // 0x140b04185: mov r13, qword ptr [rbp - 0x40]
    r13 = v5345;

    // 0x140b04189: imul r10, r13
    r10 = t229;

    // 0x140b0418d: sub rax, r15
    rax = t227;

    // 0x140b04190: sub rax, r10
    rax = t230;

    // 0x140b04198: mov rcx, rax
    rcx = v7582;

    // 0x140b0419b: add r15, r11
    r15 = t231;

    // 0x140b0419e: add r15, r10
    r15 = t232;

    // 0x140b041ab: add rax, r15
    rax = t233;

    // 0x140b041ae: add rax, rcx
    rax = v7606;

    // 0x140b041bd: mov r10, r14
    r10 = v6894;

    // 0x140b041c0: and r10, rax
    r10 = t234;

    // 0x140b041c3: shr r14, 0x1d
    r14 = t235;

    // 0x140b041c7: and r14, rax
    r14 = t236;

    // 0x140b041ca: imul rdx, r14, 0x44b5fad
    rdx = t237;

    // 0x140b041d1: mov r11, rdx
    r11 = v7658;

    // 0x140b041d4: shl r11, 0x1d
    r11 = t238;

    // 0x140b041d8: imul rcx, r10, 0x9110877
    rcx = t239;

    // 0x140b041df: mov rax, rcx
    rax = v7671;

    // 0x140b041e2: shl rax, 0x1d
    rax = t240;

    // 0x140b041e6: imul rdi, r10, 0x44b5fad
    rdi = t241;

    // 0x140b041ed: add rax, rdi
    rax = t242;

    // 0x140b041f0: mov rsi, rax
    rsi = v7688;

    // 0x140b041f3: add rax, r11
    rax = t243;

    // 0x140b04200: and rsi, r11
    rsi = t244;

    // 0x140b04203: and rax, r11
    rax = t245;

    // 0x140b04206: imul ebx, r10d, 0x1ffffffc
    rbx = t246;

    // 0x140b0420d: imul r9d, r14d, 0x9110877
    r9 = t247;

    // 0x140b04214: add r9d, ebx
    r9 = t248;

    // 0x140b04217: shr rdx, 0x1d
    rdx = t249;

    // 0x140b0421b: add edx, r9d
    rdx = t250;

    // 0x140b0421e: shr rcx, 0x1d
    rcx = t251;

    // 0x140b04222: add ecx, edx
    rcx = t252;

    // 0x140b04229: seta dl
    rdx = t253;

    // 0x140b0422c: add edx, ecx
    rdx = t254;

    // 0x140b04233: seta cl
    rcx = t255;

    // 0x140b04236: add ecx, edx
    rcx = t256;

    // 0x140b04238: mov edx, dword ptr [rbp - 0x50]
    rdx = t166;

    // 0x140b0423b: shr edx, 0x1b
    rdx = t257;

    // 0x140b0423e: shl r8b, 4
    r8 = t258;

    // 0x140b04242: or dl, r8b
    rdx = t259;

    // 0x140b04245: movzx edx, dl
    rdx = t260;

    // 0x140b04248: imul edx, edx, 0x44b5fad
    rdx = t261;

    // 0x140b0424e: add edx, ecx
    rdx = t262;

    // 0x140b04250: shl rdx, 0x3a
    rdx = t263;

    // 0x140b04254: or rdx, rax
    rdx = t264;

    // 0x140b04257: mov rax, qword ptr [rbp - 0x128]
    rax = v3124;

    // 0x140b0425e: sub rax, rdx
    rax = t265;

    // 0x140b04261: imul rax, qword ptr [rbp - 0x68]
    rax = t266;

    // 0x140b04266: add rax, rdx
    rax = t267;

    // 0x140b04282: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4452;

    // 0x140b0428a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5302;

    // 0x140b04291: sub r9, rax
    r9 = v7930;

    // 0x140b0429e: add r9, rcx
    r9 = t268;

    // 0x140b042a1: mov rdi, r13
    rdi = v7560;

    // 0x140b042a4: imul r9, r13
    r9 = t269;

    // 0x140b042a8: add r9, rax
    r9 = v7952;

    // 0x140b042b5: sub rax, r9
    rax = t270;

    // 0x140b042b8: mov r8, qword ptr [rbp - 0x18]
    r8 = v5627;

    // 0x140b042c0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5810;

    // 0x140b042c7: sub rcx, r9
    rcx = t271;

    // 0x140b042ca: sub rcx, rax
    rcx = v7982;

    // 0x140b042cd: mov rsi, rcx
    rsi = v7990;

    // 0x140b042da: add rcx, rsi
    rcx = t272;

    // 0x140b042dd: add r9, qword ptr [rbp - 0xb0]
    r9 = t273;

    // 0x140b042e4: add r9, rax
    r9 = v8010;

    // 0x140b042f1: add rax, r9
    rax = t274;

    // 0x140b042f4: mov r9, qword ptr [rbp - 0x38]
    r9 = v5781;

    // 0x140b042fc: add rax, rcx
    rax = v8028;

    // 0x140b04311: mov rcx, rdx
    rcx = v7924;

    // 0x140b04330: add rcx, rdx
    rcx = v8075;

    // 0x140b04333: imul rcx, qword ptr [rbp - 0x70]
    rcx = v8077;

    // 0x140b04348: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8099;

    // 0x140b04350: imul rdi, rdx
    rdi = t275;

    // 0x140b04354: sub rdx, rdi
    rdx = t276;

    // 0x140b04357: mov r10, rdi
    r10 = v8119;

    // 0x140b04364: add rdi, rdx
    rdi = t277;

    // 0x140b0436b: sub rdx, rdi
    rdx = v8123;

    // 0x140b04378: add r8, rdx
    r8 = t278;

    // 0x140b0437f: add rax, qword ptr [rbp - 0xa8]
    rax = v2861;

    // 0x140b0438c: add rax, r10
    rax = t279;

    // 0x140b0438f: add rax, rdi
    rax = v8193;

    // 0x140b04392: add rax, r8
    rax = v8201;

    // 0x140b04395: add rax, qword ptr [rbp - 0x10]
    rax = t280;

    // 0x140b043a3: add rcx, rax
    rcx = t281;

    // 0x140b043ad: pop rbp
    rbp = v2057;

    // 0x1403f05a8: mov rsp, r12
    rsp = v7468;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7442;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6560;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7614;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7895;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v8261;

    // 0x1401b0df3: mov r8, rcx
    r8 = v8261;

    // 0x1401b0df6: imul r8, rax
    r8 = t282;

    // 0x1401b0dfa: mov r14, r8
    r14 = v8413;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t283;

    // 0x1401b0e01: mov rcx, r8
    rcx = v8413;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t284;

    // 0x1401b0e08: mov r15, r14
    r15 = v8419;

    // 0x1401b0e0b: shr r15, cl
    r15 = t285;

    // 0x1401b0e17: xor r15, r8
    r15 = t286;

    // 0x1401b0e1a: imul r15, rax
    r15 = t287;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t288;

    // 0x1401b0e21: shr r14, cl
    r14 = t289;

    // 0x1401b0e24: xor r14, r8
    r14 = t290;

    // 0x1401b0e27: imul r14, rax
    r14 = t291;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t292;

    // 0x1401b0e38: imul rcx, r14
    rcx = t293;

    // 0x1401b0e46: xor rax, rcx
    rax = t294;

    // 0x1401b0e51: sub r8, rcx
    r8 = v8512;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t295;

    // 0x1401b0e69: neg rcx
    rcx = t296;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t297;

    // 0x1401b0e89: xor r8, rcx
    r8 = t298;

    // 0x1401b0e96: imul rcx, r15
    rcx = t299;

    // 0x1401b0ea1: neg rcx
    rcx = t300;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t301;

    // 0x1401b0eba: imul rcx, r14
    rcx = t302;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t303;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v8620;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v8608;

    // 0x14027c200: mov rax, rcx
    rax = v8635;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t304;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t305;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t306;
    *(uint8_t*)0x7fff001fee4e = t307;
    *(uint8_t*)0x7fff001fee4d = t308;
    *(uint8_t*)0x7fff001fee4c = t309;
    *(uint8_t*)0x7fff001fee4b = t310;
    *(uint8_t*)0x7fff001fee4a = t311;
    *(uint8_t*)0x7fff001fee49 = t312;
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
    *(uint8_t*)0x7fff001fee77 = t313;
    *(uint8_t*)0x7fff001fee76 = t314;
    *(uint8_t*)0x7fff001fee75 = t315;
    *(uint8_t*)0x7fff001fee74 = t316;
    *(uint8_t*)0x7fff001fee73 = t317;
    *(uint8_t*)0x7fff001fee72 = t318;
    *(uint8_t*)0x7fff001fee71 = t319;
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
    *(uint8_t*)0x7fff001fee97 = t320;
    *(uint8_t*)0x7fff001fee96 = t321;
    *(uint8_t*)0x7fff001fee95 = t322;
    *(uint8_t*)0x7fff001fee94 = t323;
    *(uint8_t*)0x7fff001fee93 = t324;
    *(uint8_t*)0x7fff001fee92 = t325;
    *(uint8_t*)0x7fff001fee91 = t326;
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
    *(uint8_t*)0x7fff001feecf = t327;
    *(uint8_t*)0x7fff001feece = t328;
    *(uint8_t*)0x7fff001feecd = t329;
    *(uint8_t*)0x7fff001feecc = t330;
    *(uint8_t*)0x7fff001feecb = t331;
    *(uint8_t*)0x7fff001feeca = t332;
    *(uint8_t*)0x7fff001feec9 = t333;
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
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t341;
    *(uint8_t*)0x7fff001fef2e = t342;
    *(uint8_t*)0x7fff001fef2d = t343;
    *(uint8_t*)0x7fff001fef2c = t344;
    *(uint8_t*)0x7fff001fef2b = t345;
    *(uint8_t*)0x7fff001fef2a = t346;
    *(uint8_t*)0x7fff001fef29 = t347;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t348;
    *(uint8_t*)0x7fff001fef3e = t349;
    *(uint8_t*)0x7fff001fef3d = t350;
    *(uint8_t*)0x7fff001fef3c = t351;
    *(uint8_t*)0x7fff001fef3b = t352;
    *(uint8_t*)0x7fff001fef3a = t353;
    *(uint8_t*)0x7fff001fef39 = t354;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t355;
    *(uint8_t*)0x7fff001fef46 = t356;
    *(uint8_t*)0x7fff001fef45 = t357;
    *(uint8_t*)0x7fff001fef44 = t358;
    *(uint8_t*)0x7fff001fef43 = t359;
    *(uint8_t*)0x7fff001fef42 = t360;
    *(uint8_t*)0x7fff001fef41 = t361;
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
    *(uint8_t*)0x7fff001fef67 = t362;
    *(uint8_t*)0x7fff001fef66 = t363;
    *(uint8_t*)0x7fff001fef65 = t364;
    *(uint8_t*)0x7fff001fef64 = t365;
    *(uint8_t*)0x7fff001fef63 = t366;
    *(uint8_t*)0x7fff001fef62 = t367;
    *(uint8_t*)0x7fff001fef61 = t368;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t369;
    *(uint8_t*)0x7fff001fef96 = t370;
    *(uint8_t*)0x7fff001fef95 = t371;
    *(uint8_t*)0x7fff001fef94 = t372;
    *(uint8_t*)0x7fff001fef93 = t373;
    *(uint8_t*)0x7fff001fef92 = t374;
    *(uint8_t*)0x7fff001fef91 = t375;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t376;
    *(uint8_t*)0x7fff001fef9e = t377;
    *(uint8_t*)0x7fff001fef9d = t378;
    *(uint8_t*)0x7fff001fef9c = t379;
    *(uint8_t*)0x7fff001fef9b = t380;
    *(uint8_t*)0x7fff001fef9a = t381;
    *(uint8_t*)0x7fff001fef99 = t382;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t383;
    *(uint8_t*)0x7fff001fefb6 = t384;
    *(uint8_t*)0x7fff001fefb5 = t385;
    *(uint8_t*)0x7fff001fefb4 = t386;
    *(uint8_t*)0x7fff001fefb3 = t387;
    *(uint8_t*)0x7fff001fefb2 = t388;
    *(uint8_t*)0x7fff001fefb1 = t389;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404407ae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d03475: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d03483: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141d03498: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140b03322: push rbp
    *(uint8_t*)0x7fff001fee37 = t362;
    *(uint8_t*)0x7fff001fee36 = t363;
    *(uint8_t*)0x7fff001fee35 = t364;
    *(uint8_t*)0x7fff001fee34 = t365;
    *(uint8_t*)0x7fff001fee33 = t366;
    *(uint8_t*)0x7fff001fee32 = t367;
    *(uint8_t*)0x7fff001fee31 = t368;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b03331: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x56;
    *(uint8_t*)0x7fff001fed86 = 0xf1;
    *(uint8_t*)0x7fff001fed85 = 0x69;
    *(uint8_t*)0x7fff001fed84 = 0xcb;
    *(uint8_t*)0x7fff001fed83 = 0xef;
    *(uint8_t*)0x7fff001fed82 = 0x40;
    *(uint8_t*)0x7fff001fed81 = 0xab;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x140b03359: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc2d9a73e94eee320;

    // 0x140b03362: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x140b0336e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2861;

    // 0x140b03381: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x31b0e35ddc268120;

    // 0x140b03387: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x140b03397: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x31b0e35ddc26811f;

    // 0x140b0339d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2921;

    // 0x140b033e2: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x61751dcc798197cd;

    // 0x140b033f5: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x61751dcc798197ce;

    // 0x140b033f8: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140b03404: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t390;
    *(uint8_t*)0x7fff001fedbe = t391;
    *(uint8_t*)0x7fff001fedbd = t392;
    *(uint8_t*)0x7fff001fedbc = t393;
    *(uint8_t*)0x7fff001fedbb = t394;
    *(uint8_t*)0x7fff001fedba = t395;
    *(uint8_t*)0x7fff001fedb9 = t396;
    *(uint64_t*)0x7fff001fedb8 = v3042;

    // 0x140b0340f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3055;

    // 0x140b03418: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t397;
    *(uint8_t*)0x7fff001fedee = t398;
    *(uint8_t*)0x7fff001feded = t399;
    *(uint8_t*)0x7fff001fedec = t400;
    *(uint8_t*)0x7fff001fedeb = t401;
    *(uint8_t*)0x7fff001fedea = t402;
    *(uint8_t*)0x7fff001fede9 = t403;
    *(uint64_t*)0x7fff001fede8 = v3070;

    // 0x140b03424: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t404;
    *(uint8_t*)0x7fff001fed36 = t405;
    *(uint8_t*)0x7fff001fed35 = t406;
    *(uint8_t*)0x7fff001fed34 = t407;
    *(uint8_t*)0x7fff001fed33 = t408;
    *(uint8_t*)0x7fff001fed32 = t409;
    *(uint8_t*)0x7fff001fed31 = t410;
    *(uint64_t*)0x7fff001fed30 = v3083;

    // 0x140b0343b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3098;

    // 0x140b03447: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t411;
    *(uint8_t*)0x7fff001fed1e = t412;
    *(uint8_t*)0x7fff001fed1d = t413;
    *(uint8_t*)0x7fff001fed1c = t414;
    *(uint8_t*)0x7fff001fed1b = t415;
    *(uint8_t*)0x7fff001fed1a = t416;
    *(uint8_t*)0x7fff001fed19 = t417;
    *(uint64_t*)0x7fff001fed18 = v3111;

    // 0x140b03456: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t418;
    *(uint8_t*)0x7fff001fed0e = t419;
    *(uint8_t*)0x7fff001fed0d = t420;
    *(uint8_t*)0x7fff001fed0c = t421;
    *(uint8_t*)0x7fff001fed0b = t422;
    *(uint8_t*)0x7fff001fed0a = t423;
    *(uint8_t*)0x7fff001fed09 = t424;
    *(uint64_t*)0x7fff001fed08 = v3124;

    // 0x140b03465: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xf7;
    *(uint8_t*)0x7fff001fede6 = 0x94;
    *(uint8_t*)0x7fff001fede5 = 0x3;
    *(uint8_t*)0x7fff001fede4 = 0x7a;
    *(uint64_t*)0x7fff001fede0 = v3137;

    // 0x140b03491: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x140b034e0: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x2b;
    *(uint8_t*)0x7fff001fee0e = 0xa0;
    *(uint8_t*)0x7fff001fee0d = 0x7d;
    *(uint8_t*)0x7fff001fee0c = 0x90;
    *(uint32_t*)0x7fff001fee0c = 0x2ba07d90;

    // 0x140b034e7: mov r10d, eax
    *(bytes<0>*)<sym> = t425;

    // 0x140b034ea: and r10d, edx
    *(bytes<0>*)<sym> = t426;

    // 0x140b034ed: lea esi, [rax + rdi]
    *(bytes<0>*)<sym> = t427;

    // 0x140b034f0: and esi, edx
    *(bytes<0>*)<sym> = t428;

    // 0x140b034f5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xbb;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x2b;
    *(uint8_t*)0x7fff001fedac = 0x8c;
    *(uint8_t*)0x7fff001fedab = 0x2b;
    *(uint8_t*)0x7fff001fedaa = 0xa0;
    *(uint8_t*)0x7fff001feda9 = 0x7d;
    *(uint64_t*)0x7fff001feda8 = v3152;

    // 0x140b03506: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x76;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x57;
    *(uint64_t*)0x7fff001fed90 = v3310;

    // 0x140b0350f: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x76;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x57;
    *(uint8_t*)0x7fff001fee08 = 0x18;
    *(uint32_t*)0x7fff001fee08 = 0x76005718;

    // 0x140b03519: mov edi, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x140b0351c: and edi, edx
    *(bytes<0>*)<sym> = t430;

    // 0x140b03520: cmp r10d, esi
    *(bytes<0>*)<sym> = t431;

    // 0x140b03526: lea r10d, [rcx + r15]
    *(bytes<0>*)<sym> = t432;

    // 0x140b0352a: add r11d, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x140b03537: and r15d, edx
    *(bytes<0>*)<sym> = t434;

    // 0x140b0353e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3419;

    // 0x140b0354c: cmp edi, r15d
    *(bytes<0>*)<sym> = t435;

    // 0x140b03553: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t436;

    // 0x140b03566: movzx eax, cl
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x140b035f2: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t439;
    *(uint8_t*)0x7fff001feda6 = t440;
    *(uint8_t*)0x7fff001feda5 = t441;
    *(uint8_t*)0x7fff001feda4 = t442;
    *(uint8_t*)0x7fff001feda3 = t443;
    *(uint8_t*)0x7fff001feda2 = t444;
    *(uint8_t*)0x7fff001feda1 = t445;
    *(uint64_t*)0x7fff001feda0 = v3513;

    // 0x140b03666: cmp r15, rcx
    *(bytes<0>*)<sym> = t446;

    // 0x140b03671: and ecx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x140b03673: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t448;
    *(uint8_t*)0x7fff001fedf6 = t449;
    *(uint8_t*)0x7fff001fedf5 = t450;
    *(uint8_t*)0x7fff001fedf4 = t451;
    *(uint8_t*)0x7fff001fedf3 = t452;
    *(uint8_t*)0x7fff001fedf2 = t453;
    *(uint8_t*)0x7fff001fedf1 = t454;
    *(uint64_t*)0x7fff001fedf0 = v3803;

    // 0x140b036db: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t455;
    *(uint8_t*)0x7fff001fed26 = t456;
    *(uint8_t*)0x7fff001fed25 = t457;
    *(uint8_t*)0x7fff001fed24 = t458;
    *(uint8_t*)0x7fff001fed23 = t459;
    *(uint8_t*)0x7fff001fed22 = t460;
    *(uint8_t*)0x7fff001fed21 = t461;
    *(uint64_t*)0x7fff001fed20 = v3942;

    // 0x140b03705: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x6e;
    *(uint8_t*)0x7fff001fed3e = 0x28;
    *(uint8_t*)0x7fff001fed3d = 0xe2;
    *(uint8_t*)0x7fff001fed3c = 0xb6;
    *(uint8_t*)0x7fff001fed3b = 0x9d;
    *(uint8_t*)0x7fff001fed3a = 0x5;
    *(uint8_t*)0x7fff001fed39 = 0x89;
    *(uint64_t*)0x7fff001fed38 = v3963;

    // 0x140b03754: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x1b;
    *(uint8_t*)0x7fff001fed29 = 0xd;
    *(uint64_t*)0x7fff001fed28 = v4079;

    // 0x140b03832: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x97;
    *(uint8_t*)0x7fff001fed16 = 0x3e;
    *(uint8_t*)0x7fff001fed15 = 0x94;
    *(uint8_t*)0x7fff001fed14 = 0xc7;
    *(uint8_t*)0x7fff001fed13 = 0x19;
    *(uint8_t*)0x7fff001fed12 = 0xea;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v4336;

    // 0x140b03888: cmp r10, rax
    *(bytes<0>*)<sym> = 0x331e436cbe04ff6b;

    // 0x140b03898: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4452;

    // 0x140b0392c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xe;
    *(uint8_t*)0x7fff001fed5e = 0xb4;
    *(uint8_t*)0x7fff001fed5d = 0x78;
    *(uint8_t*)0x7fff001fed5c = 0x2e;
    *(uint8_t*)0x7fff001fed5b = 0x94;
    *(uint8_t*)0x7fff001fed5a = 0xe5;
    *(uint8_t*)0x7fff001fed59 = 0x1b;
    *(uint64_t*)0x7fff001fed58 = v4623;

    // 0x140b0394a: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x43;
    *(uint8_t*)0x7fff001fed66 = 0xca;
    *(uint8_t*)0x7fff001fed65 = 0xe4;
    *(uint8_t*)0x7fff001fed64 = 0x71;
    *(uint8_t*)0x7fff001fed63 = 0xdc;
    *(uint8_t*)0x7fff001fed62 = 0x48;
    *(uint8_t*)0x7fff001fed61 = 0x11;
    *(uint64_t*)0x7fff001fed60 = v4663;

    // 0x140b0395e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4689;

    // 0x140b039c1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x31;
    *(uint8_t*)0x7fff001fed6e = 0xe1;
    *(uint8_t*)0x7fff001fed6d = 0x6f;
    *(uint8_t*)0x7fff001fed6c = 0x8b;
    *(uint8_t*)0x7fff001fed6b = 0x2b;
    *(uint8_t*)0x7fff001fed6a = 0xed;
    *(uint8_t*)0x7fff001fed69 = 0x5f;
    *(uint64_t*)0x7fff001fed68 = v4801;

    // 0x140b039d9: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4825;

    // 0x140b03ac9: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x95;
    *(uint8_t*)0x7fff001fed7e = 0xdf;
    *(uint8_t*)0x7fff001fed7d = 0xf7;
    *(uint8_t*)0x7fff001fed7c = 0x76;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xc7;
    *(uint64_t*)0x7fff001fed78 = v5114;

    // 0x140b03b15: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5212;

    // 0x140b03b5d: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t462;
    *(uint8_t*)0x7fff001fed76 = t463;
    *(uint8_t*)0x7fff001fed75 = t464;
    *(uint8_t*)0x7fff001fed74 = t465;
    *(uint8_t*)0x7fff001fed73 = t466;
    *(uint8_t*)0x7fff001fed72 = t467;
    *(uint8_t*)0x7fff001fed71 = t468;
    *(uint64_t*)0x7fff001fed70 = v5302;

    // 0x140b03b6a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5324;

    // 0x140b03b72: and eax, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x140b03b74: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t470;
    *(uint8_t*)0x7fff001fedf6 = t471;
    *(uint8_t*)0x7fff001fedf5 = t472;
    *(uint8_t*)0x7fff001fedf4 = t473;
    *(uint8_t*)0x7fff001fedf3 = t474;
    *(uint8_t*)0x7fff001fedf2 = t475;
    *(uint8_t*)0x7fff001fedf1 = t476;
    *(uint64_t*)0x7fff001fedf0 = v5345;

    // 0x140b03c5b: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x95;

    // 0x140b03c6a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5627;

    // 0x140b03cb7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfac1033e5f71f75;

    // 0x140b03ced: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5781;

    // 0x140b03cfb: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x6a;
    *(uint8_t*)0x7fff001fed4e = 0xfd;
    *(uint8_t*)0x7fff001fed4d = 0xb3;
    *(uint8_t*)0x7fff001fed4c = 0x29;
    *(uint8_t*)0x7fff001fed4b = 0x88;
    *(uint8_t*)0x7fff001fed4a = 0x9;
    *(uint8_t*)0x7fff001fed49 = 0x34;
    *(uint64_t*)0x7fff001fed48 = v5810;

    // 0x140b03d42: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t477;
    *(uint8_t*)0x7fff001fee26 = t478;
    *(uint8_t*)0x7fff001fee25 = t479;
    *(uint8_t*)0x7fff001fee24 = t480;
    *(uint8_t*)0x7fff001fee23 = t481;
    *(uint8_t*)0x7fff001fee22 = t482;
    *(uint8_t*)0x7fff001fee21 = t483;
    *(uint64_t*)0x7fff001fee20 = v5918;

    // 0x140b03d4d: mov ecx, r10d
    *(bytes<0>*)<sym> = t484;

    // 0x140b03d54: and ecx, r9d
    *(bytes<0>*)<sym> = t485;

    // 0x140b03d57: add ecx, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x140b03d59: lea eax, [r10 + r9]
    *(bytes<0>*)<sym> = t487;

    // 0x140b03d60: sub eax, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x140b03d70: and ecx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x140b03d72: mov edi, r10d
    *(bytes<0>*)<sym> = t484;

    // 0x140b03d7a: and edi, edx
    *(bytes<0>*)<sym> = t490;

    // 0x140b03d7c: and r11d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x140b03d7f: and eax, edx
    *(bytes<0>*)<sym> = t492;

    // 0x140b03d88: mov ebx, r13d
    *(bytes<0>*)<sym> = t493;

    // 0x140b03d8b: and ebx, edx
    *(bytes<0>*)<sym> = t494;

    // 0x140b03d9a: add r13d, esi
    *(bytes<0>*)<sym> = t495;

    // 0x140b03d9f: cmp edi, r11d
    *(bytes<0>*)<sym> = t496;

    // 0x140b03da8: cmp eax, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x140b03daf: add r13d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x140b03db5: sub r13d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x140b03db8: sub r13d, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x140b03dd3: and r10d, edi
    *(bytes<0>*)<sym> = t501;

    // 0x140b03dd6: and r11d, r12d
    *(bytes<0>*)<sym> = t502;

    // 0x140b03dd9: and r14d, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x140b03de7: cmp ebx, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x140b03ded: add esi, edx
    *(bytes<0>*)<sym> = t505;

    // 0x140b03def: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t506;

    // 0x140b03dfe: cmp r14d, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x140b03e04: add ecx, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x140b03e07: neg ecx
    *(bytes<0>*)<sym> = t509;

    // 0x140b03e09: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t510;

    // 0x140b03e24: movzx ecx, r13b
    *(bytes<0>*)<sym> = t511;
    *(bytes<0>*)<sym> = t512;

    // 0x140b03e45: cmp qword ptr [rbp - 0xb8], 0
    *(bytes<0>*)<sym> = v5114;

    // 0x140b03e68: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6404;

    // 0x140b03e73: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t513;
    *(uint8_t*)0x7fff001fedce = t514;
    *(uint8_t*)0x7fff001fedcd = t515;
    *(uint8_t*)0x7fff001fedcc = t516;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v6433;

    // 0x140b03e81: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t517;
    *(uint8_t*)0x7fff001fedbe = t518;
    *(uint8_t*)0x7fff001fedbd = t519;
    *(uint8_t*)0x7fff001fedbc = t520;
    *(uint8_t*)0x7fff001fedbb = t521;
    *(uint8_t*)0x7fff001fedba = t522;
    *(uint8_t*)0x7fff001fedb9 = t523;
    *(uint64_t*)0x7fff001fedb8 = v6457;

    // 0x140b03eea: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6580;

    // 0x140b03f04: and ecx, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x140b03f07: add ecx, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x140b03f09: lea r14d, [rdx + r9]
    *(bytes<0>*)<sym> = t526;

    // 0x140b03f0d: add r14d, 0x3861499b
    *(bytes<0>*)<sym> = t527;

    // 0x140b03f17: sub r14d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x140b03f1f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6646;

    // 0x140b03f33: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x2a;
    *(uint8_t*)0x7fff001fedd6 = 0x5f;
    *(uint8_t*)0x7fff001fedd5 = 0x2f;
    *(uint8_t*)0x7fff001fedd4 = 0x94;
    *(uint8_t*)0x7fff001fedd3 = 0xfe;
    *(uint8_t*)0x7fff001fedd2 = 0xd7;
    *(uint8_t*)0x7fff001fedd1 = 0xad;
    *(uint64_t*)0x7fff001fedd0 = v6671;

    // 0x140b03f3b: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x2a;
    *(uint8_t*)0x7fff001fee06 = 0x5f;
    *(uint8_t*)0x7fff001fee05 = 0x2f;
    *(uint8_t*)0x7fff001fee04 = 0x94;
    *(uint8_t*)0x7fff001fee03 = 0xfe;
    *(uint8_t*)0x7fff001fee02 = 0xd7;
    *(uint8_t*)0x7fff001fee01 = 0xad;
    *(uint64_t*)0x7fff001fee00 = v6690;

    // 0x140b03f46: and esi, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x140b03f48: and r14d, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x140b03f5a: cmp eax, esi
    *(bytes<0>*)<sym> = t531;

    // 0x140b03f5f: cmp eax, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = 0x3861499b;

    // 0x140b03f7e: and eax, edi
    *(bytes<0>*)<sym> = t532;

    // 0x140b03f80: lea edi, [rcx + r15]
    *(bytes<0>*)<sym> = t533;

    // 0x140b03f84: add edi, edx
    *(bytes<0>*)<sym> = t534;

    // 0x140b03f93: cmp r14d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x140b03f9a: add edi, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x140b03f9e: sub edi, r8d
    *(bytes<0>*)<sym> = t537;

    // 0x140b03fa1: sub edi, eax
    *(bytes<0>*)<sym> = t538;

    // 0x140b03fad: and esi, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x140b03fb0: and r11d, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x140b03fb3: mov dword ptr [rbp - 0x50], r11d
    *(uint8_t*)0x7fff001fede3 = t541;
    *(uint8_t*)0x7fff001fede2 = t542;
    *(uint8_t*)0x7fff001fede1 = t543;
    *(uint32_t*)0x7fff001fede0 = v6909;

    // 0x140b03fbe: cmp ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x140b03fc3: add r15d, edx
    *(bytes<0>*)<sym> = t545;

    // 0x140b03fc6: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = t546;

    // 0x140b03fe1: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x904080d6;

    // 0x140b03ff7: add eax, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x140b03ffa: neg eax
    *(bytes<0>*)<sym> = t548;

    // 0x140b03ffc: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t549;

    // 0x140b04007: cmp r11d, esi
    *(bytes<0>*)<sym> = t550;

    // 0x140b04025: mov qword ptr [rsi + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v7073;

    // 0x140b04036: movzx r8d, cl
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x140b040ea: add eax, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x140b040ec: and eax, r13d
    *(bytes<0>*)<sym> = t554;

    // 0x140b040f8: cmp dword ptr [rbp - 0x24], eax
    *(bytes<0>*)<sym> = t555;

    // 0x140b040fe: add esi, edx
    *(bytes<0>*)<sym> = t556;

    // 0x140b04107: add edi, esi
    *(bytes<0>*)<sym> = t557;

    // 0x140b04109: and r13d, edi
    *(bytes<0>*)<sym> = t558;

    // 0x140b0411d: cmp dword ptr [rbp - 0x28], r13d
    *(bytes<0>*)<sym> = t559;

    // 0x140b0412c: mov qword ptr [rdi], r9
    *(uint8_t*)0x7fff001fee47 = t560;
    *(uint8_t*)0x7fff001fee46 = t561;
    *(uint8_t*)0x7fff001fee45 = t562;
    *(uint8_t*)0x7fff001fee44 = t563;
    *(uint8_t*)0x7fff001fee43 = t564;
    *(uint8_t*)0x7fff001fee42 = t565;
    *(uint8_t*)0x7fff001fee41 = t566;
    *(uint64_t*)0x7fff001fee40 = v7429;

    // 0x140b04133: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t567;
    *(uint8_t*)0x7fff001fee4e = t568;
    *(uint8_t*)0x7fff001fee4d = t569;
    *(uint8_t*)0x7fff001fee4c = t570;
    *(uint8_t*)0x7fff001fee4b = t571;
    *(uint8_t*)0x7fff001fee4a = t572;
    *(uint8_t*)0x7fff001fee49 = t573;
    *(uint64_t*)0x7fff001fee48 = v7442;

    // 0x140b0413a: mov qword ptr [rdi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t574;
    *(uint8_t*)0x7fff001fee96 = t575;
    *(uint8_t*)0x7fff001fee95 = t576;
    *(uint8_t*)0x7fff001fee94 = t577;
    *(uint8_t*)0x7fff001fee93 = t578;
    *(uint8_t*)0x7fff001fee92 = t579;
    *(uint8_t*)0x7fff001fee91 = t580;
    *(uint64_t*)0x7fff001fee90 = v6560;

    // 0x140b04141: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t581;

    // 0x140b0415f: movzx ecx, dl
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x140b041b1: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t584;
    *(uint8_t*)0x7fff001fef36 = t585;
    *(uint8_t*)0x7fff001fef35 = t586;
    *(uint8_t*)0x7fff001fef34 = t587;
    *(uint8_t*)0x7fff001fef33 = t588;
    *(uint8_t*)0x7fff001fef32 = t589;
    *(uint8_t*)0x7fff001fef31 = t590;
    *(uint64_t*)0x7fff001fef30 = v7614;

    // 0x140b04206: imul ebx, r10d, 0x1ffffffc
    *(bytes<0>*)<sym> = t591;

    // 0x140b0420d: imul r9d, r14d, 0x9110877
    *(bytes<0>*)<sym> = t592;

    // 0x140b04214: add r9d, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x140b0421b: add edx, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x140b04222: add ecx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x140b04226: cmp rdi, rsi
    *(bytes<0>*)<sym> = t596;

    // 0x140b0422c: add edx, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x140b04230: cmp rsi, rax
    *(bytes<0>*)<sym> = t598;

    // 0x140b04236: add ecx, edx
    *(bytes<0>*)<sym> = t599;

    // 0x140b0423b: shr edx, 0x1b
    *(bytes<0>*)<sym> = t600;

    // 0x140b04245: movzx edx, dl
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x140b04248: imul edx, edx, 0x44b5fad
    *(bytes<0>*)<sym> = t603;

    // 0x140b0424e: add edx, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x140b04269: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
    *(uint64_t*)0x7fff001fefb0 = v7895;

    // 0x140b042ff: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t612;
    *(uint8_t*)0x7fff001fefde = t613;
    *(uint8_t*)0x7fff001fefdd = t614;
    *(uint8_t*)0x7fff001fefdc = t615;
    *(uint8_t*)0x7fff001fefdb = t616;
    *(uint8_t*)0x7fff001fefda = t617;
    *(uint8_t*)0x7fff001fefd9 = t618;
    *(uint64_t*)0x7fff001fefd8 = v8042;

    // 0x1403f05ab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1403f05b0;

    // 0x1403f05b8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1403f05bc;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t619;
    *(uint8_t*)0x7fff001feff6 = t620;
    *(uint8_t*)0x7fff001feff5 = t621;
    *(uint8_t*)0x7fff001feff4 = t622;
    *(uint8_t*)0x7fff001feff3 = t623;
    *(uint8_t*)0x7fff001feff2 = t624;
    *(uint8_t*)0x7fff001feff1 = t625;
    *(uint64_t*)0x7fff001feff0 = v8297;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t626;
    *(uint8_t*)0x7fff001fefee = t627;
    *(uint8_t*)0x7fff001fefed = t628;
    *(uint8_t*)0x7fff001fefec = t629;
    *(uint8_t*)0x7fff001fefeb = t630;
    *(uint8_t*)0x7fff001fefea = t631;
    *(uint8_t*)0x7fff001fefe9 = t632;
    *(uint64_t*)0x7fff001fefe8 = v8273;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t633;
    *(uint8_t*)0x7fff001fefe6 = t634;
    *(uint8_t*)0x7fff001fefe5 = t635;
    *(uint8_t*)0x7fff001fefe4 = t636;
    *(uint8_t*)0x7fff001fefe3 = t637;
    *(uint8_t*)0x7fff001fefe2 = t638;
    *(uint8_t*)0x7fff001fefe1 = t639;
    *(uint64_t*)0x7fff001fefe0 = v8281;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v8313;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t647;
    *(uint8_t*)0x7fff001fefd6 = t648;
    *(uint8_t*)0x7fff001fefd5 = t649;
    *(uint8_t*)0x7fff001fefd4 = t650;
    *(uint8_t*)0x7fff001fefd3 = t651;
    *(uint8_t*)0x7fff001fefd2 = t652;
    *(uint8_t*)0x7fff001fefd1 = t653;
    *(uint64_t*)0x7fff001fefd0 = v8311;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v8317;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v8519;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t654;
    *(uint8_t*)0xbd3692db420d234d = t655;
    *(uint8_t*)0xbd3692db420d234c = t656;
    *(uint8_t*)0xbd3692db420d234b = t657;
    *(uint8_t*)0xbd3692db420d234a = t658;
    *(uint8_t*)0xbd3692db420d2349 = t659;
    *(uint8_t*)0xbd3692db420d2348 = t660;
    *(uint64_t*)0xbd3692db420d2347 = t661;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t662;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t663;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t664;
    *(uint8_t*)0x7fff001fefa6 = t665;
    *(uint8_t*)0x7fff001fefa5 = t666;
    *(uint8_t*)0x7fff001fefa4 = t667;
    *(uint8_t*)0x7fff001fefa3 = t668;
    *(uint8_t*)0x7fff001fefa2 = t669;
    *(uint8_t*)0x7fff001fefa1 = t670;
    *(uint64_t*)0x7fff001fefa0 = v8608;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v8660;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t671;
    *(uint8_t*)0x7fff001fef8e = t672;
    *(uint8_t*)0x7fff001fef8d = t673;
    *(uint8_t*)0x7fff001fef8c = t674;
    *(uint8_t*)0x7fff001fef8b = t675;
    *(uint8_t*)0x7fff001fef8a = t676;
    *(uint8_t*)0x7fff001fef89 = t677;
    *(uint64_t*)0x7fff001fef88 = v8627;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8662;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t678;
    *(uint8_t*)0x7fff001fef7e = t679;
    *(uint8_t*)0x7fff001fef7d = t680;
    *(uint8_t*)0x7fff001fef7c = t681;
    *(uint8_t*)0x7fff001fef7b = t682;
    *(uint8_t*)0x7fff001fef7a = t683;
    *(uint8_t*)0x7fff001fef79 = t684;
    *(uint64_t*)0x7fff001fef78 = v8635;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t685;
    *(uint8_t*)0x7fff001fef76 = t686;
    *(uint8_t*)0x7fff001fef75 = t687;
    *(uint8_t*)0x7fff001fef74 = t688;
    *(uint8_t*)0x7fff001fef73 = t689;
    *(uint8_t*)0x7fff001fef72 = t690;
    *(uint8_t*)0x7fff001fef71 = t691;
    *(uint64_t*)0x7fff001fef70 = v8656;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8610;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```

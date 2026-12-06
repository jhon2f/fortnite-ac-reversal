# Devirtualized pseudocode — chain driver_14042c0ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042c0ef` |
| seed | `0xfc0a809b1a0ad389` |
| insns_emulated | `3853` |
| expected_insns | `1148` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1121 |
| raw mem_writes | 6443 |
| stmts after lifting | 2436 |
| constant-only writes before fold | 1446 |
| constant-only writes after fold  | 1446 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 811 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a70
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3223)
    t2 = zext<?>(v3226)
    t3 = zext<?>(v3236)
    t4 = zext<?>(v3475)
    t5 = zext<?>(v3478)
    t6 = zext<?>(v3486)
    t7 = zext<?>(v3507)
    t8 = (v3515 >> 0x1f)
    t9 = zext<?>(v3535)
   t10 = zext<?>(v3538)
   t11 = zext<?>(v3617)
   t12 = (v3618 << 0x1f)
   t13 = (v3508 | v3639)
   t14 = zext<?>(v3661)
   t15 = (v3473 >> 0x3e)
   t16 = concat(extract<63:8>(v3539), 0x0)
   t17 = concat(extract<63:8>(v3539), 0x1)
   t18 = concat(0x0, extract<7:0>(v3669))
   t19 = zext<?>(v3766)
   t20 = (v3767 << 0x3e)
   t21 = (v3646 & v3776)
   t22 = (v3778 | v3769)
   t23 = (v3794 ^ v3792)
   t24 = (v3796 * v3792)
   t25 = (v3807 >> 0x3c)
   t26 = (v3816 >> 0x20)
   t27 = (v3818 >> (zext<64>(extract<7:0>(v3809)) & 0x3f))
   t28 = (v3825 ^ v3803)
   t29 = (v3841 ^ v3839)
   t30 = (v3843 * v3839)
   t31 = (v3854 >> 0x3c)
   t32 = (v3863 >> 0x20)
   t33 = (v3865 >> (zext<64>(extract<7:0>(v3856)) & 0x3f))
   t34 = (v3832 * v3792)
   t35 = (v3872 ^ v3850)
   t36 = (v3883 * v3839)
   t37 = (v3879 ^ v3890)
   t38 = (v3903 ^ v3901)
   t39 = (v3905 * v3901)
   t40 = (v3916 >> 0x3c)
   t41 = (v3925 >> 0x20)
   t42 = (v3927 >> (zext<64>(extract<7:0>(v3918)) & 0x3f))
   t43 = (v3941 ^ v3894)
   t44 = (v3934 ^ v3912)
   t45 = (v3950 * v3901)
   t46 = (v3957 ^ v3890)
   t47 = (v3968 ^ v3961)
   t48 = (v3970 | v3943)
   t49 = (v3785 ^ v3984)
   t50 = (v3986 * v3984)
   t51 = (v3997 >> 0x3c)
   t52 = (v4006 >> 0x20)
   t53 = (v4008 >> (zext<64>(extract<7:0>(v3999)) & 0x3f))
   t54 = (v4015 ^ v3993)
   t55 = (v4022 * v3984)
   t56 = (v4029 ^ v3890)
   t57 = (v4040 ^ v4033)
   t58 = (v4042 | v3977)
   t59 = (v6442 - v6444)
   t60 = -(v6474)
   t61 = (v6446 - v6488)
   t62 = (v6474 + v6484)
   t63 = (v6530 - v6484)
   t64 = (v6556 + v6580)
   t65 = (v6572 - v6580)
   t66 = (v6625 >> 0x1e)
   t67 = zext<?>(v6636)
   t68 = zext<?>(v6639)
   t69 = zext<?>(v6647)
   t70 = zext<?>(v6656)
   t71 = (v6657 << 0x1e)
   t72 = zext<?>(v6674)
   t73 = zext<?>(v6679)
   t74 = (v6680 | v6667)
   t75 = zext<?>(v6703)
   t76 = zext<?>(v6711)
   t77 = zext<?>(v6714)
   t78 = zext<?>(v6722)
   t79 = zext<?>(v6730)
   t80 = zext<?>(v6733)
   t81 = concat(0x0, (((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v6758)
   t83 = zext<?>(v6767)
   t84 = zext<?>(v6776)
   t85 = concat(0x3fffff, (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v6794)
   t87 = concat(extract<63:8>(v6795), ((v6808 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, ((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6808 == 1) ? 0x1 : 0x0)))
   t89 = concat(0x0, (((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6808 == 1) ? 0x1 : 0x0)) | (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0)))
   t90 = concat(0x0, ((((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6808 == 1) ? 0x1 : 0x0)) | (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0)) - zext<?>(v6828)))
   t91 = (v6842 & v6687)
   t92 = concat(0x0, -(((((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6808 == 1) ? 0x1 : 0x0)) | (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0)) - zext<?>(v6828))))
   t93 = zext<?>(v6860)
   t94 = (v6861 << 0x3c)
   t95 = (v6844 | v6863)
   t96 = (v6904 - v6870)
   t97 = (v6920 - v6870)
   t98 = (v6930 + v6954)
   t99 = (v6946 - v6954)
  t100 = (v7105 >> 0x1)
  t101 = (v7103 - v7107)
  t102 = zext<?>(v7178)
  t103 = zext<?>(v7186)
  t104 = (v7168 + v7107)
  t105 = (v7207 - v7107)
  t106 = zext<?>(v7243)
  t107 = (v7260 >> 0x1f)
  t108 = zext<?>(v7287)
  t109 = zext<?>(v7290)
  t110 = concat(0x0, (((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, (((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v7332)
  t113 = zext<?>(v7343)
  t114 = zext<?>(v7351)
  t115 = zext<?>(v7360)
  t116 = zext<?>(v7369)
  t117 = (v7361 << 0x1f)
  t118 = (v7176 >> 0x3e)
  t119 = concat(0x0, extract<7:0>(v7391))
  t120 = concat(0x0, (((~(v7416) & ~(v7420)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v7424)
  t122 = concat(extract<63:8>(v7425), ((v7438 == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, ((((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0) & ((v7438 == 1) ? 0x1 : 0x0)))
  t124 = concat(0x0, (((((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0) & ((v7438 == 1) ? 0x1 : 0x0)) | (((~(v7416) & ~(v7420)) == 1) ? 0x1 : 0x0)))
  t125 = concat(0x7fff001fee, (((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v7533)
  t127 = zext<?>(v7542)
  t128 = concat(0x0, ((v7556 == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, (extract<7:0>(v7391) + (((((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0) & ((v7438 == 1) ? 0x1 : 0x0)) | (((~(v7416) & ~(v7420)) == 1) ? 0x1 : 0x0))))
  t130 = concat(0x0, ((((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0) & ((v7556 == 1) ? 0x1 : 0x0)))
  t131 = concat(0x0, (((((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0) & ((v7556 == 1) ? 0x1 : 0x0)) | (((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0)))
  t132 = concat(0x0, ((((((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0) & ((v7556 == 1) ? 0x1 : 0x0)) | (((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7391)))
  t133 = concat(0x0, ((extract<7:0>(v7391) + (((((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0) & ((v7438 == 1) ? 0x1 : 0x0)) | (((~(v7416) & ~(v7420)) == 1) ? 0x1 : 0x0))) - ((((((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0) & ((v7556 == 1) ? 0x1 : 0x0)) | (((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7391))))
  t134 = (v7384 & v7606)
  t135 = zext<?>(v7616)
  t136 = (v7617 << 0x3e)
  t137 = (v7608 - v7107)
  t138 = (v7634 + v7619)
  t139 = (v7650 + v7662)
  t140 = (v7654 - v7662)
  t141 = (v8099 - v8101)
  t142 = (v8097 + v8129)
  t143 = (v8175 - v8171)
  t144 = (v8191 + v8183)
  t145 = (v8201 - v8171)
  t146 = (v8171 + v8209)
  t147 = (v8213 - v8209)
  t148 = (v8154 - v8221)
  t149 = (v8241 + v8221)
  t150 = (v8419 - v8415)
  t151 = (v8405 + v8415)
  t152 = (v8877 * v8875)
  t153 = (v8883 >> 0x20)
  t154 = (v8892 >> 0x3c)
  t155 = (v8885 >> (zext<64>(extract<7:0>(v8894)) & 0x3f))
  t156 = (v8901 ^ v8879)
  t157 = (v8910 * v8875)
  t158 = (v8917 ^ v8871)
  t159 = (v8873 << 0x30)
  t160 = (v8928 | v8767)
  t161 = (v8942 * v8921)
  t162 = -(v8944)
  t163 = (v8960 * v8921)
  t164 = (v8966 ^ v8871)
  t165 = (v8968 ^ v8962)
  t166 = (v8982 * v8921)
  t167 = (v8988 - v8984)
  t168 = extract<63:56>(v2048)
  t169 = extract<55:48>(v2048)
  t170 = extract<47:40>(v2048)
  t171 = extract<39:32>(v2048)
  t172 = extract<31:24>(v2048)
  t173 = extract<23:16>(v2048)
  t174 = extract<15:8>(v2048)
  t175 = extract<63:56>(v2050)
  t176 = extract<55:48>(v2050)
  t177 = extract<47:40>(v2050)
  t178 = extract<39:32>(v2050)
  t179 = extract<31:24>(v2050)
  t180 = extract<23:16>(v2050)
  t181 = extract<15:8>(v2050)
  t182 = extract<63:56>(v2054)
  t183 = extract<55:48>(v2054)
  t184 = extract<47:40>(v2054)
  t185 = extract<39:32>(v2054)
  t186 = extract<31:24>(v2054)
  t187 = extract<23:16>(v2054)
  t188 = extract<15:8>(v2054)
  t189 = extract<63:56>(v2058)
  t190 = extract<55:48>(v2058)
  t191 = extract<47:40>(v2058)
  t192 = extract<39:32>(v2058)
  t193 = extract<31:24>(v2058)
  t194 = extract<23:16>(v2058)
  t195 = extract<15:8>(v2058)
  t196 = extract<63:56>(v2056)
  t197 = extract<55:48>(v2056)
  t198 = extract<47:40>(v2056)
  t199 = extract<39:32>(v2056)
  t200 = extract<31:24>(v2056)
  t201 = extract<23:16>(v2056)
  t202 = extract<15:8>(v2056)
  t203 = extract<63:56>(v2051)
  t204 = extract<55:48>(v2051)
  t205 = extract<47:40>(v2051)
  t206 = extract<39:32>(v2051)
  t207 = extract<31:24>(v2051)
  t208 = extract<23:16>(v2051)
  t209 = extract<15:8>(v2051)
  t210 = extract<63:56>(v2053)
  t211 = extract<55:48>(v2053)
  t212 = extract<47:40>(v2053)
  t213 = extract<39:32>(v2053)
  t214 = extract<31:24>(v2053)
  t215 = extract<23:16>(v2053)
  t216 = extract<15:8>(v2053)
  t217 = extract<63:56>(v2055)
  t218 = extract<55:48>(v2055)
  t219 = extract<47:40>(v2055)
  t220 = extract<39:32>(v2055)
  t221 = extract<31:24>(v2055)
  t222 = extract<23:16>(v2055)
  t223 = extract<15:8>(v2055)
  t224 = extract<63:56>(v2057)
  t225 = extract<55:48>(v2057)
  t226 = extract<47:40>(v2057)
  t227 = extract<39:32>(v2057)
  t228 = extract<31:24>(v2057)
  t229 = extract<23:16>(v2057)
  t230 = extract<15:8>(v2057)
  t231 = extract<63:56>(v2403)
  t232 = extract<55:48>(v2403)
  t233 = extract<47:40>(v2403)
  t234 = extract<39:32>(v2403)
  t235 = extract<31:24>(v2403)
  t236 = extract<23:16>(v2403)
  t237 = extract<15:8>(v2403)
  t238 = extract<63:56>(v2059)
  t239 = extract<55:48>(v2059)
  t240 = extract<47:40>(v2059)
  t241 = extract<39:32>(v2059)
  t242 = extract<31:24>(v2059)
  t243 = extract<23:16>(v2059)
  t244 = extract<15:8>(v2059)
  t245 = extract<63:56>(v2049)
  t246 = extract<55:48>(v2049)
  t247 = extract<47:40>(v2049)
  t248 = extract<39:32>(v2049)
  t249 = extract<31:24>(v2049)
  t250 = extract<23:16>(v2049)
  t251 = extract<15:8>(v2049)
  t252 = extract<63:56>(v2844)
  t253 = extract<55:48>(v2844)
  t254 = extract<47:40>(v2844)
  t255 = extract<39:32>(v2844)
  t256 = extract<31:24>(v2844)
  t257 = extract<23:16>(v2844)
  t258 = extract<15:8>(v2844)
  t259 = extract<63:56>(v2857)
  t260 = extract<55:48>(v2857)
  t261 = extract<47:40>(v2857)
  t262 = extract<39:32>(v2857)
  t263 = extract<31:24>(v2857)
  t264 = extract<23:16>(v2857)
  t265 = extract<15:8>(v2857)
  t266 = extract<63:56>(v3018)
  t267 = extract<55:48>(v3018)
  t268 = extract<47:40>(v3018)
  t269 = extract<39:32>(v3018)
  t270 = extract<31:24>(v3018)
  t271 = extract<23:16>(v3018)
  t272 = extract<15:8>(v3018)
  t273 = extract<63:56>(v3046)
  t274 = extract<55:48>(v3046)
  t275 = extract<47:40>(v3046)
  t276 = extract<39:32>(v3046)
  t277 = extract<31:24>(v3046)
  t278 = extract<23:16>(v3046)
  t279 = extract<15:8>(v3046)
  t280 = extract<63:56>(v3072)
  t281 = extract<55:48>(v3072)
  t282 = extract<47:40>(v3072)
  t283 = extract<39:32>(v3072)
  t284 = extract<31:24>(v3072)
  t285 = extract<23:16>(v3072)
  t286 = extract<15:8>(v3072)
  t287 = extract<63:56>(v3085)
  t288 = extract<55:48>(v3085)
  t289 = extract<47:40>(v3085)
  t290 = extract<39:32>(v3085)
  t291 = extract<31:24>(v3085)
  t292 = extract<23:16>(v3085)
  t293 = extract<15:8>(v3085)
  t294 = extract<31:0>(v2844)
  t295 = (v3223 & 0xffffff00)
  t296 = (v3226 | 0x1)
  t297 = extract<31:24>(v3236)
  t298 = extract<23:16>(v3236)
  t299 = extract<15:8>(v3236)
  t300 = extract<7:0>(v3236)
  t301 = extract<31:0>(v3473)
  t302 = (v3475 & 0x7fffffff)
  t303 = (v3486 & 0x7fffffff)
  t304 = extract<63:56>(v3008)
  t305 = extract<55:48>(v3008)
  t306 = extract<47:40>(v3008)
  t307 = extract<39:32>(v3008)
  t308 = extract<31:24>(v3008)
  t309 = extract<23:16>(v3008)
  t310 = extract<15:8>(v3008)
  t311 = extract<31:0>(v3528)
  t312 = (v3535 & 0x7fffffff)
  t313 = (v3617 & 0x7fffffff)
  t314 = extract<7:0>(v3669)
  t315 = zext<?>(v3765)
  t316 = ((v4054 == 0) ? 0x1 : 0x0)
  t317 = extract<63:56>(v6604)
  t318 = extract<55:48>(v6604)
  t319 = extract<47:40>(v6604)
  t320 = extract<39:32>(v6604)
  t321 = extract<31:24>(v6604)
  t322 = extract<23:16>(v6604)
  t323 = extract<15:8>(v6604)
  t324 = extract<31:0>(v6627)
  t325 = (v6636 | 0x1fffffff)
  t326 = (0x1fffffff + extract<31:0>(v6627))
  t327 = (v6647 - v6639)
  t328 = extract<31:0>(v6623)
  t329 = (v6674 & 0x3fffffff)
  t330 = (extract<31:0>(v6623) & 0x3fffffff)
  t331 = (v6711 & 0x3fffffff)
  t332 = (v6656 & 0x3fffffff)
  t333 = extract<31:0>((0xffffffffffffffff + v6677))
  t334 = (v6730 & 0x3fffffff)
  t335 = (v6703 - v6733)
  t336 = (extract<31:0>(v6627) + extract<31:0>(v6756))
  t337 = (v6758 + 0x1fffffff)
  t338 = (v6767 & 0x3fffffff)
  t339 = (v6722 - v6776)
  t340 = (v6639 + extract<31:0>(v6756))
  t341 = (v6794 & 0x3fffffff)
  t342 = (v6776 - v6714)
  t343 = -(((((((~(v6750) & ~(v6754)) == 1) ? 0x1 : 0x0) & ((v6808 == 1) ? 0x1 : 0x0)) | (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0)) - zext<?>(v6828)))
  t344 = zext<?>(v6859)
  t345 = extract<63:56>(v6980)
  t346 = extract<55:48>(v6980)
  t347 = extract<47:40>(v6980)
  t348 = extract<39:32>(v6980)
  t349 = extract<31:24>(v6980)
  t350 = extract<23:16>(v6980)
  t351 = extract<15:8>(v6980)
  t352 = extract<31:0>(v7176)
  t353 = extract<63:56>(v7209)
  t354 = extract<55:48>(v7209)
  t355 = extract<47:40>(v7209)
  t356 = extract<39:32>(v7209)
  t357 = extract<31:24>(v7209)
  t358 = extract<23:16>(v7209)
  t359 = extract<15:8>(v7209)
  t360 = (v7186 & 0x7fffffff)
  t361 = extract<31:0>(v7262)
  t362 = -(v7243)
  t363 = (v7287 + extract<31:0>(v7313))
  t364 = (v7332 & 0x7fffffff)
  t365 = (v7332 - v7290)
  t366 = (v7351 - extract<31:0>(v7330))
  t367 = (0x7fffffff & v7360)
  t368 = -(v7343)
  t369 = (extract<31:0>(v7262) + extract<31:0>(v7313))
  t370 = (v7424 & 0x7fffffff)
  t371 = (v7369 - v7343)
  t372 = extract<63:56>(v7479)
  t373 = extract<55:48>(v7479)
  t374 = extract<47:40>(v7479)
  t375 = extract<39:32>(v7479)
  t376 = extract<31:24>(v7479)
  t377 = extract<23:16>(v7479)
  t378 = extract<15:8>(v7479)
  t379 = extract<63:56>(v7492)
  t380 = extract<55:48>(v7492)
  t381 = extract<47:40>(v7492)
  t382 = extract<39:32>(v7492)
  t383 = extract<31:24>(v7492)
  t384 = extract<23:16>(v7492)
  t385 = extract<15:8>(v7492)
  t386 = extract<63:56>(v7199)
  t387 = extract<55:48>(v7199)
  t388 = extract<47:40>(v7199)
  t389 = extract<39:32>(v7199)
  t390 = extract<31:24>(v7199)
  t391 = extract<23:16>(v7199)
  t392 = extract<15:8>(v7199)
  t393 = (v7290 + extract<31:0>(v7330))
  t394 = -(v7533)
  t395 = (v7542 & 0x7fffffff)
  t396 = ((extract<7:0>(v7391) + (((((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0) & ((v7438 == 1) ? 0x1 : 0x0)) | (((~(v7416) & ~(v7420)) == 1) ? 0x1 : 0x0))) - ((((((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0) & ((v7556 == 1) ? 0x1 : 0x0)) | (((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7391)))
  t397 = zext<?>(v7615)
  t398 = extract<63:56>(v7686)
  t399 = extract<55:48>(v7686)
  t400 = extract<47:40>(v7686)
  t401 = extract<39:32>(v7686)
  t402 = extract<31:24>(v7686)
  t403 = extract<23:16>(v7686)
  t404 = extract<15:8>(v7686)
  t405 = extract<63:56>(v8443)
  t406 = extract<55:48>(v8443)
  t407 = extract<47:40>(v8443)
  t408 = extract<39:32>(v8443)
  t409 = extract<31:24>(v8443)
  t410 = extract<23:16>(v8443)
  t411 = extract<15:8>(v8443)
  t412 = extract<63:56>(v8757)
  t413 = extract<55:48>(v8757)
  t414 = extract<47:40>(v8757)
  t415 = extract<39:32>(v8757)
  t416 = extract<31:24>(v8757)
  t417 = extract<23:16>(v8757)
  t418 = extract<15:8>(v8757)
  t419 = extract<63:56>(v8789)
  t420 = extract<55:48>(v8789)
  t421 = extract<47:40>(v8789)
  t422 = extract<39:32>(v8789)
  t423 = extract<31:24>(v8789)
  t424 = extract<23:16>(v8789)
  t425 = extract<15:8>(v8789)
  t426 = extract<63:56>(v8787)
  t427 = extract<55:48>(v8787)
  t428 = extract<47:40>(v8787)
  t429 = extract<39:32>(v8787)
  t430 = extract<31:24>(v8787)
  t431 = extract<23:16>(v8787)
  t432 = extract<15:8>(v8787)
  t433 = extract<7:0>(v8935)
  t434 = (0x2 * extract<7:0>(v8935))
  t435 = (0x3 * extract<7:0>(v8935))
  t436 = (0x4 * extract<7:0>(v8935))
  t437 = (0x5 * extract<7:0>(v8935))
  t438 = (0x6 * extract<7:0>(v8935))
  t439 = (0x7 * extract<7:0>(v8935))
  t440 = (0x8 * extract<7:0>(v8935))
  t441 = (0x9 * extract<7:0>(v8935))
  t442 = (0xa * extract<7:0>(v8935))
  t443 = (0xb * extract<7:0>(v8935))
  t444 = (0xc * extract<7:0>(v8935))
  t445 = (0xd * extract<7:0>(v8935))
  t446 = (0xe * extract<7:0>(v8935))
  t447 = (0xf * extract<7:0>(v8935))
  t448 = (0x10 * extract<7:0>(v8935))
  t449 = (0x11 * extract<7:0>(v8935))
  t450 = (0x12 * extract<7:0>(v8935))
  t451 = (0x13 * extract<7:0>(v8935))
  t452 = (0x14 * extract<7:0>(v8935))
  t453 = (0x15 * extract<7:0>(v8935))
  t454 = (0x16 * extract<7:0>(v8935))
  t455 = (0x17 * extract<7:0>(v8935))
  t456 = (0x18 * extract<7:0>(v8935))
  t457 = (0x19 * extract<7:0>(v8935))
  t458 = (0x1a * extract<7:0>(v8935))
  t459 = (0x1b * extract<7:0>(v8935))
  t460 = (0x1c * extract<7:0>(v8935))
  t461 = (0x1d * extract<7:0>(v8935))
  t462 = (0x1e * extract<7:0>(v8935))
  t463 = (0x1f * extract<7:0>(v8935))
  t464 = (0x20 * extract<7:0>(v8935))
  t465 = (0x21 * extract<7:0>(v8935))
  t466 = (0x22 * extract<7:0>(v8935))
  t467 = (0x23 * extract<7:0>(v8935))
  t468 = (0x24 * extract<7:0>(v8935))
  t469 = (0x25 * extract<7:0>(v8935))
  t470 = (0x26 * extract<7:0>(v8935))
  t471 = (0x27 * extract<7:0>(v8935))
  t472 = (0x28 * extract<7:0>(v8935))
  t473 = (0x29 * extract<7:0>(v8935))
  t474 = (0x2a * extract<7:0>(v8935))
  t475 = (0x2b * extract<7:0>(v8935))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14291da20: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412dcb73: mov rbp, rsp
    rbp = v2809;

    // 0x1412dcb7d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412dcb88: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1412dcb91: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412dcb9a: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x1412dcc04: mov rcx, r15
    rcx = v2973;

    // 0x1412dcc17: mov rcx, rsi
    rcx = v2960;

    // 0x1412dcc1a: or rcx, r11
    rcx = v2898;

    // 0x1412dcc1d: imul rdx, rcx
    rdx = v2987;

    // 0x1412dcc21: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1412dcc29: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1412dcc38: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1412dcc40: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1412dcc4c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1412dcc58: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1412dcc67: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1412dcc76: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1412dcc85: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1412dcc94: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x1412dcca3: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x1412dccd0: mov rax, rsi
    rax = v3031;

    // 0x1412dccd3: mov r8, rsi
    r8 = v3031;

    // 0x1412dccf0: imul rdx, r11
    rdx = v3194;

    // 0x1412dccfd: mov esi, edi
    rsi = t1;

    // 0x1412dccff: and esi, 0xffffff00
    rsi = t2;

    // 0x1412dcd08: or esi, ebx
    rsi = t3;

    // 0x1412dcd1b: mov r13, r14
    r13 = v2870;

    // 0x1412dcd22: mov r14, rax
    r14 = v3176;

    // 0x1412dcd39: mov rdx, rcx
    rdx = v3296;

    // 0x1412dcd3c: imul rdx, r11
    rdx = v3304;

    // 0x1412dcd4b: mov rax, rsi
    rax = v3314;

    // 0x1412dcd51: mov rdx, rax
    rdx = v3318;

    // 0x1412dcd58: mov r8, rax
    r8 = v3318;

    // 0x1412dcd79: add rdi, rcx
    rdi = v3296;

    // 0x1412dcd89: mov r8, rdx
    r8 = v3326;

    // 0x1412dcdb0: add r8, r9
    r8 = v3430;

    // 0x1412dcdb7: imul r8, r11
    r8 = v3442;

    // 0x1412dcdbf: imul rdi, r11
    rdi = v3383;

    // 0x1412dcdc8: mov rax, r10
    rax = v3008;

    // 0x1412dcdcb: mov ebx, eax
    rbx = t4;

    // 0x1412dcdcd: and ebx, edx
    rbx = t5;

    // 0x1412dcdcf: mov r8d, eax
    r8 = t6;

    // 0x1412dcdd2: sub r8d, r13d
    r8 = t6;

    // 0x1412dcddb: and r8d, edx
    r8 = t7;

    // 0x1412dcdde: mov r11, r10
    r11 = v3008;

    // 0x1412dcde5: shr r11, 0x1f
    r11 = t8;

    // 0x1412dcde9: mov r10d, r11d
    r10 = t9;

    // 0x1412dcdec: and r10d, edx
    r10 = t10;

    // 0x1412dcdef: mov r9, r13
    r9 = v3465;

    // 0x1412dce1a: add r11d, r14d
    r11 = t11;

    // 0x1412dce21: mov r12d, r11d
    r12 = t11;

    // 0x1412dce24: shl r11, 0x1f
    r11 = t12;

    // 0x1412dce28: or r8, r11
    r8 = t13;

    // 0x1412dce2e: and r12d, edx
    r12 = t14;

    // 0x1412dce31: shr rax, 0x3e
    rax = t15;

    // 0x1412dce3c: seta r10b
    r10 = t16;

    // 0x1412dce5c: sete r10b
    r10 = t17;

    // 0x1412dce69: add cl, al
    rcx = t18;

    // 0x1412dce6b: sub cl, bl
    rcx = t18;

    // 0x1412dce6d: movzx ecx, cl
    rcx = t19;

    // 0x1412dce70: shl rcx, 0x3e
    rcx = t20;

    // 0x1412dce7e: and r8, rax
    r8 = t21;

    // 0x1412dce81: or r8, rcx
    r8 = t22;

    // 0x1412dce8e: mov r9, r8
    r9 = v3785;

    // 0x1412dce91: xor r9, r11
    r9 = t23;

    // 0x1412dce94: imul r9, r11
    r9 = t24;

    // 0x1412dce98: mov rcx, r9
    rcx = v3803;

    // 0x1412dce9b: shr rcx, 0x3c
    rcx = t25;

    // 0x1412dce9f: mov r10, r9
    r10 = v3803;

    // 0x1412dcea2: shr r10, 0x20
    r10 = t26;

    // 0x1412dcea6: shr r10, cl
    r10 = t27;

    // 0x1412dcea9: xor r10, r9
    r10 = t28;

    // 0x1412dceb6: mov r14, r8
    r14 = v3785;

    // 0x1412dceb9: xor r14, rbx
    r14 = t29;

    // 0x1412dcebc: imul r14, rbx
    r14 = t30;

    // 0x1412dcec0: mov rcx, r14
    rcx = v3850;

    // 0x1412dcec3: shr rcx, 0x3c
    rcx = t31;

    // 0x1412dcec7: mov r9, r14
    r9 = v3850;

    // 0x1412dceca: shr r9, 0x20
    r9 = t32;

    // 0x1412dcece: shr r9, cl
    r9 = t33;

    // 0x1412dced1: imul r10, r11
    r10 = t34;

    // 0x1412dced5: xor r9, r14
    r9 = t35;

    // 0x1412dced8: imul r9, rbx
    r9 = t36;

    // 0x1412dcedc: xor r10, r9
    r10 = t37;

    // 0x1412dcee9: mov rbx, r8
    rbx = v3785;

    // 0x1412dceec: xor rbx, r11
    rbx = t38;

    // 0x1412dceef: imul rbx, r11
    rbx = t39;

    // 0x1412dcef3: mov rcx, rbx
    rcx = v3912;

    // 0x1412dcef6: shr rcx, 0x3c
    rcx = t40;

    // 0x1412dcefa: mov r14, rbx
    r14 = v3912;

    // 0x1412dcefd: shr r14, 0x20
    r14 = t41;

    // 0x1412dcf01: shr r14, cl
    r14 = t42;

    // 0x1412dcf0e: xor rcx, r10
    rcx = t43;

    // 0x1412dcf11: xor r14, rbx
    r14 = t44;

    // 0x1412dcf14: imul r14, r11
    r14 = t45;

    // 0x1412dcf18: xor r14, r9
    r14 = t46;

    // 0x1412dcf25: xor r10, r14
    r10 = t47;

    // 0x1412dcf28: or r10, rcx
    r10 = t48;

    // 0x1412dcf35: xor r8, r11
    r8 = t49;

    // 0x1412dcf38: imul r8, r11
    r8 = t50;

    // 0x1412dcf3c: mov rcx, r8
    rcx = v3993;

    // 0x1412dcf3f: shr rcx, 0x3c
    rcx = t51;

    // 0x1412dcf43: mov rbx, r8
    rbx = v3993;

    // 0x1412dcf46: shr rbx, 0x20
    rbx = t52;

    // 0x1412dcf4a: shr rbx, cl
    rbx = t53;

    // 0x1412dcf4d: xor rbx, r8
    rbx = t54;

    // 0x1412dcf50: imul rbx, r11
    rbx = t55;

    // 0x1412dcf54: xor rbx, r9
    rbx = t56;

    // 0x1412dcf61: xor rcx, rbx
    rcx = t57;

    // 0x1412dcf64: or rcx, r10
    rcx = t58;

    // 0x1412dcf76: mov r12, qword ptr [rbp - 0x38]
    r12 = v2870;

    // 0x1412dcf7d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3033;

    // 0x1412dcf84: mov rcx, rsi
    rcx = v4073;

    // 0x1412dcf9a: mov r14, r15
    r14 = v2973;

    // 0x1412dcfad: mov r15, qword ptr [rbp - 0x10]
    r15 = v3361;

    // 0x1412dcfb5: add rcx, r9
    rcx = v4121;

    // 0x1412dcfc5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3176;

    // 0x1412dcffd: add r8, r10
    r8 = v4199;

    // 0x1412dd000: mov r9, qword ptr [rbp - 0x60]
    r9 = v2930;

    // 0x1412dd004: imul r11, r9
    r11 = v4164;

    // 0x1412dd018: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2898;

    // 0x1412dd01c: imul rcx, rbx
    rcx = v4135;

    // 0x1412dd023: imul r13, rbx
    r13 = v4235;

    // 0x1412dd06b: imul rsi, rax
    rsi = v4324;

    // 0x1412dd09c: mov r12, qword ptr [rbp - 0x18]
    r12 = v3318;

    // 0x1412dd0b7: add r8, r10
    r8 = v4400;

    // 0x1412dd0ba: mov rdx, r14
    rdx = v4109;

    // 0x1412dd0ce: imul rdi, r9
    rdi = v4363;

    // 0x1412dd0d2: mov r15, r9
    r15 = v4219;

    // 0x1412dd0ec: imul r14, rbx
    r14 = v4486;

    // 0x1412dd0f0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3059;

    // 0x1412dd0f7: mov rax, rsi
    rax = v4498;

    // 0x1412dd10b: mov rcx, rax
    rcx = v4511;

    // 0x1412dd10e: mov r10, rdx
    r10 = v4512;

    // 0x1412dd12b: mov rsi, rax
    rsi = v4531;

    // 0x1412dd12e: add rsi, rcx
    rsi = v4516;

    // 0x1412dd165: mov rcx, rsi
    rcx = v4538;

    // 0x1412dd172: mov rax, rsi
    rax = v4538;

    // 0x1412dd19f: mov rdi, rsi
    rdi = v4538;

    // 0x1412dd1ff: mov rdx, rax
    rdx = v4896;

    // 0x1412dd20c: mov r13, qword ptr [rbp - 0x38]
    r13 = v2870;

    // 0x1412dd220: mov rax, qword ptr [rbp - 0x58]
    rax = v3033;

    // 0x1412dd227: mov rsi, rdx
    rsi = v4903;

    // 0x1412dd244: imul rcx, r15
    rcx = v4949;

    // 0x1412dd25b: mov r12, qword ptr [rbp - 0x20]
    r12 = v2898;

    // 0x1412dd25f: imul rax, r12
    rax = v4988;

    // 0x1412dd266: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4457;

    // 0x1412dd278: mov r8, qword ptr [rbp - 0x50]
    r8 = v3124;

    // 0x1412dd27c: mov rdx, r8
    rdx = v5033;

    // 0x1412dd286: mov rcx, rdx
    rcx = v5044;

    // 0x1412dd28d: mov rsi, rdx
    rsi = v5044;

    // 0x1412dd29a: mov r9, rsi
    r9 = v5073;

    // 0x1412dd2a7: mov rdi, r8
    rdi = v5033;

    // 0x1412dd2b1: mov rcx, rdi
    rcx = v5093;

    // 0x1412dd2b8: mov rdx, rdi
    rdx = v5093;

    // 0x1412dd2d7: mov rsi, r8
    rsi = v5033;

    // 0x1412dd2da: mov r11, r8
    r11 = v5033;

    // 0x1412dd2e4: mov rcx, rsi
    rcx = v5150;

    // 0x1412dd2eb: mov r8, rsi
    r8 = v5150;

    // 0x1412dd316: mov rsi, r11
    rsi = v5141;

    // 0x1412dd320: mov rcx, rsi
    rcx = v5217;

    // 0x1412dd327: mov r8, rsi
    r8 = v5217;

    // 0x1412dd372: mov r8, r11
    r8 = v5141;

    // 0x1412dd37c: mov rcx, r8
    rcx = v5328;

    // 0x1412dd383: mov r9, r8
    r9 = v5328;

    // 0x1412dd3ae: mov rbx, rcx
    rbx = v5389;

    // 0x1412dd3c2: mov r11, qword ptr [rbp - 0x30]
    r11 = v2900;

    // 0x1412dd3c6: mov rdi, r11
    rdi = v5411;

    // 0x1412dd3d0: mov rcx, rdi
    rcx = v5422;

    // 0x1412dd3d7: mov rdx, rdi
    rdx = v5422;

    // 0x1412dd3ee: mov r9, r11
    r9 = v5411;

    // 0x1412dd3f8: mov rcx, r9
    rcx = v5469;

    // 0x1412dd3ff: mov rdi, r9
    rdi = v5469;

    // 0x1412dd421: mov r8, r11
    r8 = v5411;

    // 0x1412dd42b: mov rcx, r8
    rcx = v5531;

    // 0x1412dd432: mov r9, r8
    r9 = v5531;

    // 0x1412dd46d: mov r8, r11
    r8 = v5411;

    // 0x1412dd477: mov rcx, r8
    rcx = v5614;

    // 0x1412dd47e: mov r9, r8
    r9 = v5614;

    // 0x1412dd4a3: mov r9, qword ptr [rbp - 0x48]
    r9 = v4292;

    // 0x1412dd4b7: sub rsi, rax
    rsi = v5685;

    // 0x1412dd4c2: imul rsi, r8
    rsi = v5687;

    // 0x1412dd4d4: mov rbx, rcx
    rbx = v5723;

    // 0x1412dd4e5: mov r9, r11
    r9 = v5411;

    // 0x1412dd4ef: mov rcx, r9
    rcx = v5754;

    // 0x1412dd4f6: mov r8, r9
    r8 = v5754;

    // 0x1412dd50a: add rsi, rax
    rsi = v5708;

    // 0x1412dd521: add rdi, rsi
    rdi = v5801;

    // 0x1412dd52e: mov rbx, r10
    rbx = v4854;

    // 0x1412dd531: mov rdx, r10
    rdx = v4854;

    // 0x1412dd534: xor rdx, rax
    rdx = v5839;

    // 0x1412dd53b: mov rcx, rdx
    rcx = v5852;

    // 0x1412dd542: mov r8, rdx
    r8 = v5852;

    // 0x1412dd556: mov r9, r10
    r9 = v4854;

    // 0x1412dd559: xor r9, rsi
    r9 = v5881;

    // 0x1412dd560: mov rcx, r9
    rcx = v5892;

    // 0x1412dd567: mov r10, r9
    r10 = v5892;

    // 0x1412dd599: mov rsi, rbx
    rsi = v5841;

    // 0x1412dd59c: xor rsi, rdx
    rsi = v5959;

    // 0x1412dd5a3: mov rcx, rsi
    rcx = v5970;

    // 0x1412dd5aa: mov r9, rsi
    r9 = v5970;

    // 0x1412dd5cb: mov r11, r15
    r11 = v4455;

    // 0x1412dd5e5: imul r9, r14
    r9 = v6039;

    // 0x1412dd600: mov rsi, rbx
    rsi = v5841;

    // 0x1412dd603: xor rsi, rdx
    rsi = v6073;

    // 0x1412dd60a: mov rcx, rsi
    rcx = v6084;

    // 0x1412dd611: mov r10, rsi
    r10 = v6084;

    // 0x1412dd646: mov rsi, rbx
    rsi = v5841;

    // 0x1412dd650: xor rsi, rdx
    rsi = v6157;

    // 0x1412dd657: mov rcx, rsi
    rcx = v6179;

    // 0x1412dd65e: mov r11, rsi
    r11 = v6179;

    // 0x1412dd67c: mov rcx, r11
    rcx = v6228;

    // 0x1412dd695: mov rdx, r12
    rdx = v5004;

    // 0x1412dd69a: mov r8, qword ptr [rbp - 0x10]
    r8 = v3361;

    // 0x1412dd6a9: add rdx, rax
    rdx = v6298;

    // 0x1412dd6bd: imul rsi, r12
    rsi = v6310;

    // 0x1412dd6db: add rdi, rax
    rdi = v6350;

    // 0x1412dd6f6: mov r8, rdx
    r8 = v6384;

    // 0x1412dd6fd: add rax, rcx
    rax = v6376;

    // 0x1412dd712: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2844;

    // 0x1412dd716: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3008;

    // 0x1412dd71a: sub rdi, rcx
    rdi = t59;

    // 0x1412dd723: or rax, qword ptr [rbp - 0x18]
    rax = v5723;

    // 0x1412dd72b: lea rdx, [rax + rcx]
    rdx = v6444;

    // 0x1412dd72f: sub rbx, rdx
    rbx = t60;

    // 0x1412dd732: imul rbx, r14
    rbx = v6476;

    // 0x1412dd736: add rax, rbx
    rax = v6484;

    // 0x1412dd739: sub rdi, rax
    rdi = t61;

    // 0x1412dd745: mov rax, qword ptr [rbp - 0x90]
    rax = v4422;

    // 0x1412dd74f: sub rax, rdx
    rax = t60;

    // 0x1412dd752: lea rcx, [rdx + rbx]
    rcx = t62;

    // 0x1412dd756: sub rax, rbx
    rax = t63;

    // 0x1412dd759: mov rdx, r15
    rdx = v6210;

    // 0x1412dd75c: mov rsi, rdi
    rsi = v6496;

    // 0x1412dd763: add rcx, rdx
    rcx = v6538;

    // 0x1412dd766: sub rax, rdx
    rax = v6540;

    // 0x1412dd769: sub rsi, rdx
    rsi = v6550;

    // 0x1412dd76c: imul rax, r12
    rax = v6564;

    // 0x1412dd770: add rcx, rax
    rcx = t64;

    // 0x1412dd773: sub rsi, rax
    rsi = t65;

    // 0x1412dd77a: add rsi, rcx
    rsi = v6584;

    // 0x1412dd781: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3018;

    // 0x1412dd788: mov rdx, r8
    rdx = v6623;

    // 0x1412dd78b: shr rdx, 0x1e
    rdx = t66;

    // 0x1412dd794: mov ecx, edx
    rcx = t67;

    // 0x1412dd796: or ecx, esi
    rcx = t68;

    // 0x1412dd798: add esi, edx
    rsi = t69;

    // 0x1412dd79a: sub esi, ecx
    rsi = t70;

    // 0x1412dd79c: mov edi, esi
    rdi = t70;

    // 0x1412dd79e: shl rsi, 0x1e
    rsi = t71;

    // 0x1412dd7a2: mov eax, r8d
    rax = t72;

    // 0x1412dd7a5: mov r14, r8
    r14 = v6623;

    // 0x1412dd7a8: and eax, 0x3fffffff
    rax = t73;

    // 0x1412dd7ad: or rax, rsi
    rax = t74;

    // 0x1412dd7b9: and r8d, ebx
    r8 = t75;

    // 0x1412dd7bc: mov r9d, edx
    r9 = t76;

    // 0x1412dd7bf: and r9d, ebx
    r9 = t77;

    // 0x1412dd7c2: and edi, ebx
    rdi = t78;

    // 0x1412dd7c4: lea r10d, [r14 - 1]
    r10 = t79;

    // 0x1412dd7c8: and r10d, ebx
    r10 = t80;

    // 0x1412dd7d0: seta sil
    rsi = t81;

    // 0x1412dd7d4: add edx, esi
    rdx = t82;

    // 0x1412dd7d6: add edx, 0x1fffffff
    rdx = t83;

    // 0x1412dd7dc: and edx, ebx
    rdx = t84;

    // 0x1412dd7e0: seta bl
    rbx = t85;

    // 0x1412dd7e3: add ecx, esi
    rcx = t86;

    // 0x1412dd7eb: sete cl
    rcx = t87;

    // 0x1412dd7ee: and sil, cl
    rsi = t88;

    // 0x1412dd7f1: or sil, bl
    rsi = t89;

    // 0x1412dd7f7: sbb sil, 0
    rsi = t90;

    // 0x1412dd805: and rcx, rax
    rcx = t91;

    // 0x1412dd808: neg sil
    rsi = t92;

    // 0x1412dd80b: movzx eax, sil
    rax = t93;

    // 0x1412dd80f: shl rax, 0x3c
    rax = t94;

    // 0x1412dd813: or rcx, rax
    rcx = t95;

    // 0x1412dd816: or r11, qword ptr [rbp - 0xe8]
    r11 = v2960;

    // 0x1412dd81d: mov r13, r11
    r13 = v6877;

    // 0x1412dd824: or r13, r15
    r13 = v6210;

    // 0x1412dd827: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2857;

    // 0x1412dd82b: sub rsi, rcx
    rsi = t96;

    // 0x1412dd82e: mov rax, r13
    rax = v6897;

    // 0x1412dd835: mov rdx, r14
    rdx = v6677;

    // 0x1412dd838: sub rdx, rcx
    rdx = t97;

    // 0x1412dd83b: add rcx, rax
    rcx = v6870;

    // 0x1412dd83e: sub rdx, rax
    rdx = v6922;

    // 0x1412dd841: sub rsi, rax
    rsi = v6906;

    // 0x1412dd844: imul rdx, r12
    rdx = v6938;

    // 0x1412dd848: add rcx, rdx
    rcx = t98;

    // 0x1412dd84b: sub rsi, rdx
    rsi = t99;

    // 0x1412dd84e: mov r10, qword ptr [rbp - 0x10]
    r10 = v6384;

    // 0x1412dd856: add rsi, rcx
    rsi = v6958;

    // 0x1412dd85d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3008;

    // 0x1412dd861: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3139;

    // 0x1412dd868: sub rdi, rdx
    rdi = v6999;

    // 0x1412dd86b: mov rax, r13
    rax = v6897;

    // 0x1412dd872: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3465;

    // 0x1412dd879: sub rcx, rdx
    rcx = v7017;

    // 0x1412dd87c: add rdx, rax
    rdx = v7013;

    // 0x1412dd87f: sub rcx, rax
    rcx = v7019;

    // 0x1412dd882: sub rdi, rax
    rdi = v7003;

    // 0x1412dd889: mov r9, r12
    r9 = v6318;

    // 0x1412dd890: add rdx, rcx
    rdx = v7051;

    // 0x1412dd893: sub rdi, rcx
    rdi = v7043;

    // 0x1412dd896: mov rax, qword ptr [rbp - 0x38]
    rax = v2870;

    // 0x1412dd8a2: mov rsi, r14
    rsi = v6677;

    // 0x1412dd8a5: mov r12, r14
    r12 = v6677;

    // 0x1412dd8a8: shr r12, cl
    r12 = t100;

    // 0x1412dd8ab: mov rax, rdi
    rax = v7076;

    // 0x1412dd8b2: add rax, rdx
    rax = v7068;

    // 0x1412dd8b9: sub rsi, r12
    rsi = t101;

    // 0x1412dd8bc: or r11, r9
    r11 = v7055;

    // 0x1412dd8bf: or r11, r10
    r11 = v7147;

    // 0x1412dd8c2: or r11, r15
    r11 = v7154;

    // 0x1412dd8c5: imul r11, rsi
    r11 = v7139;

    // 0x1412dd8c9: mov r14, qword ptr [rbp - 0x90]
    r14 = v4422;

    // 0x1412dd8d3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3072;

    // 0x1412dd8da: or eax, r9d
    rax = t102;

    // 0x1412dd8dd: lea ecx, [r14 + r9]
    rcx = t103;

    // 0x1412dd8e1: mov edi, ecx
    rdi = t103;

    // 0x1412dd8e5: add r11, r12
    r11 = t104;

    // 0x1412dd8e8: mov rax, qword ptr [rbp - 0x80]
    rax = v3046;

    // 0x1412dd8ec: sub rax, r12
    rax = t105;

    // 0x1412dd901: and edi, edx
    rdi = t106;

    // 0x1412dd90b: mov rsi, r9
    rsi = v7176;

    // 0x1412dd90e: shr rsi, 0x1f
    rsi = t107;

    // 0x1412dd912: mov r10, r14
    r10 = v7172;

    // 0x1412dd91f: lea ebx, [r10 + rsi]
    rbx = t108;

    // 0x1412dd923: or r10d, esi
    r10 = t109;

    // 0x1412dd92a: seta dl
    rdx = t110;

    // 0x1412dd931: seta al
    rax = t111;

    // 0x1412dd934: add ebx, edx
    rbx = t112;

    // 0x1412dd936: mov edi, ebx
    rdi = t112;

    // 0x1412dd938: and edi, r8d
    rdi = t113;

    // 0x1412dd93b: sub ebx, r10d
    rbx = t114;

    // 0x1412dd93e: sub ebx, eax
    rbx = t115;

    // 0x1412dd940: and r8d, ebx
    r8 = t116;

    // 0x1412dd943: shl rbx, 0x1f
    rbx = t117;

    // 0x1412dd947: or rcx, rbx
    rcx = v7377;

    // 0x1412dd94a: shr r9, 0x3e
    r9 = t118;

    // 0x1412dd955: or bl, r9b
    rbx = t119;

    // 0x1412dd95b: seta r15b
    r15 = t120;

    // 0x1412dd95f: add esi, edx
    rsi = t121;

    // 0x1412dd967: sete sil
    rsi = t122;

    // 0x1412dd96b: and dl, sil
    rdx = t123;

    // 0x1412dd96e: or dl, r15b
    rdx = t124;

    // 0x1412dd974: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2673;

    // 0x1412dd978: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6403;

    // 0x1412dd97f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6604;

    // 0x1412dd987: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6980;

    // 0x1412dd98f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7120;

    // 0x1412dd99e: mov r11, rsi
    r11 = v7464;

    // 0x1412dd9a1: seta sil
    rsi = t125;

    // 0x1412dd9a5: add r10d, eax
    r10 = t126;

    // 0x1412dd9a8: neg r10d
    r10 = t127;

    // 0x1412dd9b2: sete dil
    rdi = t128;

    // 0x1412dd9b6: add r14b, r9b
    r14 = t119;

    // 0x1412dd9b9: add r14b, dl
    r14 = t129;

    // 0x1412dd9bc: and al, dil
    rax = t130;

    // 0x1412dd9bf: or al, sil
    rax = t131;

    // 0x1412dd9c2: add al, bl
    rax = t132;

    // 0x1412dd9c4: sub r14b, al
    r14 = t133;

    // 0x1412dd9d1: and rcx, rax
    rcx = t134;

    // 0x1412dd9d4: movzx eax, r14b
    rax = t135;

    // 0x1412dd9d8: shl rax, 0x3e
    rax = t136;

    // 0x1412dd9dc: sub rcx, r12
    rcx = t137;

    // 0x1412dd9df: sub rcx, r13
    rcx = v7626;

    // 0x1412dd9e2: add rcx, rax
    rcx = t138;

    // 0x1412dd9e5: lea rax, [r12 + r13]
    rax = v7107;

    // 0x1412dd9e9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7209;

    // 0x1412dd9ed: sub rdx, r13
    rdx = v7652;

    // 0x1412dd9f0: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7642;

    // 0x1412dd9f5: add rax, rcx
    rax = t139;

    // 0x1412dd9f8: sub rdx, rcx
    rdx = t140;

    // 0x1412dda00: add rdx, rax
    rdx = v7666;

    // 0x1412dda0a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3124;

    // 0x1412dda18: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3059;

    // 0x1412dda1f: mov rdx, rsi
    rdx = v7732;

    // 0x1412dda22: mov rax, qword ptr [rbp - 0x88]
    rax = v3098;

    // 0x1412dda46: add rdi, rax
    rdi = v7763;

    // 0x1412dda49: add rsi, rdi
    rsi = v7771;

    // 0x1412dda4c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5695;

    // 0x1412dda50: mov r11, rdx
    r11 = v7787;

    // 0x1412dda53: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5389;

    // 0x1412dda5a: or r11, rcx
    r11 = v7789;

    // 0x1412dda5d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6210;

    // 0x1412dda61: or rbx, rcx
    rbx = v7791;

    // 0x1412dda84: sub rdi, rcx
    rdi = v7771;

    // 0x1412dda87: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4903;

    // 0x1412dda91: imul r8, rdx
    r8 = v7835;

    // 0x1412dda95: mov r12, r8
    r12 = v7843;

    // 0x1412dda98: sub rsi, rcx
    rsi = v7779;

    // 0x1412dda9e: mov rdx, rsi
    rdx = v7857;

    // 0x1412ddaa1: mov r14, rsi
    r14 = v7857;

    // 0x1412ddaa4: mov r13, qword ptr [rbp - 0x18]
    r13 = v5723;

    // 0x1412ddabd: sub rsi, rdx
    rsi = v7884;

    // 0x1412ddad0: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6047;

    // 0x1412ddad7: imul r8, r10
    r8 = v7910;

    // 0x1412ddadb: sub r14, rdx
    r14 = v7867;

    // 0x1412ddae1: add rdi, qword ptr [rbp - 0xa0]
    rdi = v7825;

    // 0x1412ddae8: mov rax, qword ptr [rbp - 0x28]
    rax = v7746;

    // 0x1412ddaec: add rax, qword ptr [rbp - 0x88]
    rax = v3098;

    // 0x1412ddb01: add rsi, rcx
    rsi = v7960;

    // 0x1412ddb04: sub rdi, rdx
    rdi = v7940;

    // 0x1412ddb0d: add rsi, rdx
    rsi = v7988;

    // 0x1412ddb10: mov rax, qword ptr [rbp - 0x30]
    rax = v6210;

    // 0x1412ddb14: mov rdx, r14
    rdx = v7932;

    // 0x1412ddb1b: sub rdi, rax
    rdi = v7980;

    // 0x1412ddb24: sub rdx, rax
    rdx = v8006;

    // 0x1412ddb27: add rsi, rax
    rsi = v8028;

    // 0x1412ddb2a: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8020;

    // 0x1412ddb3a: add rsi, rdx
    rsi = v8072;

    // 0x1412ddb3d: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x1412ddb48: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3085;

    // 0x1412ddb4f: mov rax, rdi
    rax = v8097;

    // 0x1412ddb52: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3111;

    // 0x1412ddb59: sub rax, rsi
    rax = t141;

    // 0x1412ddb6b: mov rcx, rsi
    rcx = v8101;

    // 0x1412ddb6e: mov r12, rsi
    r12 = v8101;

    // 0x1412ddb79: add rdx, rcx
    rdx = v8121;

    // 0x1412ddb91: add rdi, rdx
    rdi = t142;

    // 0x1412ddb94: or r11, r13
    r11 = v7793;

    // 0x1412ddb97: mov r14, r13
    r14 = v7869;

    // 0x1412ddb9a: imul r11, rdi
    r11 = v8154;

    // 0x1412ddba1: sub rcx, r11
    rcx = t143;

    // 0x1412ddbae: add rsi, rcx
    rsi = t144;

    // 0x1412ddbb1: add rdx, qword ptr [rbp - 0xc0]
    rdx = v8129;

    // 0x1412ddbb8: imul rsi, r10
    rsi = v8193;

    // 0x1412ddbbc: sub rdx, r11
    rdx = t145;

    // 0x1412ddbbf: lea rcx, [r11 + rsi]
    rcx = t146;

    // 0x1412ddbc3: sub rdx, rsi
    rdx = t147;

    // 0x1412ddbc6: add rax, r12
    rax = v8119;

    // 0x1412ddbd7: sub rdi, rcx
    rdi = t148;

    // 0x1412ddbda: add rsi, rcx
    rsi = t149;

    // 0x1412ddbdd: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2831;

    // 0x1412ddbe4: mov rax, qword ptr [rbp - 0x58]
    rax = v3033;

    // 0x1412ddc09: add rcx, r15
    rcx = v8299;

    // 0x1412ddc0c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8301;

    // 0x1412ddc25: sub r15, rax
    r15 = v8313;

    // 0x1412ddc35: imul r12, r10
    r12 = v8345;

    // 0x1412ddc39: mov r14, qword ptr [rbp - 0x30]
    r14 = v6210;

    // 0x1412ddc59: sub rdx, r14
    rdx = v8223;

    // 0x1412ddc5c: sub rdi, r14
    rdi = v8245;

    // 0x1412ddc5f: add rsi, r14
    rsi = v8253;

    // 0x1412ddc62: mov r11, qword ptr [rbp - 0x20]
    r11 = v6318;

    // 0x1412ddc66: imul rdx, r11
    rdx = v8389;

    // 0x1412ddc6a: mov r14, rdi
    r14 = v8397;

    // 0x1412ddc6d: sub r14, rdx
    r14 = t150;

    // 0x1412ddc70: add rsi, rdx
    rsi = t151;

    // 0x1412ddc73: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6384;

    // 0x1412ddc7b: add rsi, r14
    rsi = v8429;

    // 0x1412ddc7e: mov r14, qword ptr [rbp - 0x70]
    r14 = v2673;

    // 0x1412ddc89: mov rsi, r8
    rsi = v8261;

    // 0x1412ddc8c: mov r8, qword ptr [rbp - 0x88]
    r8 = v3098;

    // 0x1412ddcb1: sub rdx, rbx
    rdx = v8490;

    // 0x1412ddcb4: add rbx, rsi
    rbx = v8464;

    // 0x1412ddcb7: mov r8, rsi
    r8 = v8464;

    // 0x1412ddccb: add rsi, rdx
    rsi = v8512;

    // 0x1412ddcd5: add r13, qword ptr [rbp - 0xa8]
    r13 = v3111;

    // 0x1412ddcfe: sub r15, r10
    r15 = v8363;

    // 0x1412ddd0e: imul rdx, r11
    rdx = v8601;

    // 0x1412ddd26: add r9, qword ptr [rbp - 0x58]
    r9 = v3033;

    // 0x1412ddd2d: add r9, rax
    r9 = v8643;

    // 0x1412ddd33: add r9, r10
    r9 = v8659;

    // 0x1412ddd39: add r9, rsi
    r9 = v8675;

    // 0x1412ddd4d: mov r12, r14
    r12 = v8451;

    // 0x1412ddd57: pop rbp
    rbp = v2057;

    // 0x1403ef7a7: mov rsp, r12
    rsp = v8709;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7479;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7492;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7505;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7199;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7686;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8076;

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
    rdx = v8443;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8743;

    // 0x14014ff7b: mov rax, rcx
    rax = v8737;

    // 0x14014ff88: mov r10, rsi
    r10 = v8871;

    // 0x14014ff8b: imul r10, r8
    r10 = t152;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8879;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t153;

    // 0x14014ff96: mov rcx, r10
    rcx = v8879;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t154;

    // 0x14014ff9d: shr rbx, cl
    rbx = t155;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8793;

    // 0x14014ffa3: xor rbx, r10
    rbx = t156;

    // 0x14014ffa6: imul rbx, r8
    rbx = t157;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t158;

    // 0x14014ffad: shl rax, 0x30
    rax = t159;

    // 0x14014ffb1: or rax, r9
    rax = t160;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t161;

    // 0x14014ffc9: neg rcx
    rcx = t162;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t163;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t164;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t165;

    // 0x14014fff8: imul rdx, rbx
    rdx = t166;

    // 0x140150003: sub r9, rdx
    r9 = t167;

    // 0x140150006: mov rdx, rax
    rdx = v8935;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t168;
    *(uint8_t*)0x7fff001fee4e = t169;
    *(uint8_t*)0x7fff001fee4d = t170;
    *(uint8_t*)0x7fff001fee4c = t171;
    *(uint8_t*)0x7fff001fee4b = t172;
    *(uint8_t*)0x7fff001fee4a = t173;
    *(uint8_t*)0x7fff001fee49 = t174;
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
    *(uint8_t*)0x7fff001fee77 = t175;
    *(uint8_t*)0x7fff001fee76 = t176;
    *(uint8_t*)0x7fff001fee75 = t177;
    *(uint8_t*)0x7fff001fee74 = t178;
    *(uint8_t*)0x7fff001fee73 = t179;
    *(uint8_t*)0x7fff001fee72 = t180;
    *(uint8_t*)0x7fff001fee71 = t181;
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
    *(uint8_t*)0x7fff001fee97 = t182;
    *(uint8_t*)0x7fff001fee96 = t183;
    *(uint8_t*)0x7fff001fee95 = t184;
    *(uint8_t*)0x7fff001fee94 = t185;
    *(uint8_t*)0x7fff001fee93 = t186;
    *(uint8_t*)0x7fff001fee92 = t187;
    *(uint8_t*)0x7fff001fee91 = t188;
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
    *(uint8_t*)0x7fff001feecf = t189;
    *(uint8_t*)0x7fff001feece = t190;
    *(uint8_t*)0x7fff001feecd = t191;
    *(uint8_t*)0x7fff001feecc = t192;
    *(uint8_t*)0x7fff001feecb = t193;
    *(uint8_t*)0x7fff001feeca = t194;
    *(uint8_t*)0x7fff001feec9 = t195;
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
    *(uint8_t*)0x7fff001fee27 = t196;
    *(uint8_t*)0x7fff001fee26 = t197;
    *(uint8_t*)0x7fff001fee25 = t198;
    *(uint8_t*)0x7fff001fee24 = t199;
    *(uint8_t*)0x7fff001fee23 = t200;
    *(uint8_t*)0x7fff001fee22 = t201;
    *(uint8_t*)0x7fff001fee21 = t202;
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
    *(uint8_t*)0x7fff001fef2f = t203;
    *(uint8_t*)0x7fff001fef2e = t204;
    *(uint8_t*)0x7fff001fef2d = t205;
    *(uint8_t*)0x7fff001fef2c = t206;
    *(uint8_t*)0x7fff001fef2b = t207;
    *(uint8_t*)0x7fff001fef2a = t208;
    *(uint8_t*)0x7fff001fef29 = t209;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t210;
    *(uint8_t*)0x7fff001fef3e = t211;
    *(uint8_t*)0x7fff001fef3d = t212;
    *(uint8_t*)0x7fff001fef3c = t213;
    *(uint8_t*)0x7fff001fef3b = t214;
    *(uint8_t*)0x7fff001fef3a = t215;
    *(uint8_t*)0x7fff001fef39 = t216;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t217;
    *(uint8_t*)0x7fff001fef46 = t218;
    *(uint8_t*)0x7fff001fef45 = t219;
    *(uint8_t*)0x7fff001fef44 = t220;
    *(uint8_t*)0x7fff001fef43 = t221;
    *(uint8_t*)0x7fff001fef42 = t222;
    *(uint8_t*)0x7fff001fef41 = t223;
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
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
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
    *(uint8_t*)0x7fff001fef97 = t231;
    *(uint8_t*)0x7fff001fef96 = t232;
    *(uint8_t*)0x7fff001fef95 = t233;
    *(uint8_t*)0x7fff001fef94 = t234;
    *(uint8_t*)0x7fff001fef93 = t235;
    *(uint8_t*)0x7fff001fef92 = t236;
    *(uint8_t*)0x7fff001fef91 = t237;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t238;
    *(uint8_t*)0x7fff001fef9e = t239;
    *(uint8_t*)0x7fff001fef9d = t240;
    *(uint8_t*)0x7fff001fef9c = t241;
    *(uint8_t*)0x7fff001fef9b = t242;
    *(uint8_t*)0x7fff001fef9a = t243;
    *(uint8_t*)0x7fff001fef99 = t244;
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
    *(uint8_t*)0x7fff001fefb7 = t245;
    *(uint8_t*)0x7fff001fefb6 = t246;
    *(uint8_t*)0x7fff001fefb5 = t247;
    *(uint8_t*)0x7fff001fefb4 = t248;
    *(uint8_t*)0x7fff001fefb3 = t249;
    *(uint8_t*)0x7fff001fefb2 = t250;
    *(uint8_t*)0x7fff001fefb1 = t251;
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

    // 0x14042c106: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14291da31: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14291da3f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14291da51: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14291da63: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14291da78: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1412dcb72: push rbp
    *(uint8_t*)0x7fff001fee37 = t224;
    *(uint8_t*)0x7fff001fee36 = t225;
    *(uint8_t*)0x7fff001fee35 = t226;
    *(uint8_t*)0x7fff001fee34 = t227;
    *(uint8_t*)0x7fff001fee33 = t228;
    *(uint8_t*)0x7fff001fee32 = t229;
    *(uint8_t*)0x7fff001fee31 = t230;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412dcb81: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x3d;
    *(uint8_t*)0x7fff001fed86 = 0xc3;
    *(uint8_t*)0x7fff001fed85 = 0xa0;
    *(uint8_t*)0x7fff001fed84 = 0x64;
    *(uint8_t*)0x7fff001fed83 = 0xdd;
    *(uint8_t*)0x7fff001fed82 = 0x25;
    *(uint8_t*)0x7fff001fed81 = 0x5a;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x1412dcb8d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t252;
    *(uint8_t*)0x7fff001fedce = t253;
    *(uint8_t*)0x7fff001fedcd = t254;
    *(uint8_t*)0x7fff001fedcc = t255;
    *(uint8_t*)0x7fff001fedcb = t256;
    *(uint8_t*)0x7fff001fedca = t257;
    *(uint8_t*)0x7fff001fedc9 = t258;
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x1412dcb96: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t259;
    *(uint8_t*)0x7fff001fedbe = t260;
    *(uint8_t*)0x7fff001fedbd = t261;
    *(uint8_t*)0x7fff001fedbc = t262;
    *(uint8_t*)0x7fff001fedbb = t263;
    *(uint8_t*)0x7fff001fedba = t264;
    *(uint8_t*)0x7fff001fedb9 = t265;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x1412dcbbc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x40e16ee91c06ae8;

    // 0x1412dcbc8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2900;

    // 0x1412dcbd8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x17e612542ed3d160;

    // 0x1412dcbdf: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2930;

    // 0x1412dcbef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x17e612542ed3d15f;

    // 0x1412dcbf6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2960;

    // 0x1412dcc31: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t266;
    *(uint8_t*)0x7fff001fed56 = t267;
    *(uint8_t*)0x7fff001fed55 = t268;
    *(uint8_t*)0x7fff001fed54 = t269;
    *(uint8_t*)0x7fff001fed53 = t270;
    *(uint8_t*)0x7fff001fed52 = t271;
    *(uint8_t*)0x7fff001fed51 = t272;
    *(uint64_t*)0x7fff001fed50 = v3018;

    // 0x1412dcc48: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3033;

    // 0x1412dcc54: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t273;
    *(uint8_t*)0x7fff001fedb6 = t274;
    *(uint8_t*)0x7fff001fedb5 = t275;
    *(uint8_t*)0x7fff001fedb4 = t276;
    *(uint8_t*)0x7fff001fedb3 = t277;
    *(uint8_t*)0x7fff001fedb2 = t278;
    *(uint8_t*)0x7fff001fedb1 = t279;
    *(uint64_t*)0x7fff001fedb0 = v3046;

    // 0x1412dcc60: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x1412dcc6f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t280;
    *(uint8_t*)0x7fff001fed3e = t281;
    *(uint8_t*)0x7fff001fed3d = t282;
    *(uint8_t*)0x7fff001fed3c = t283;
    *(uint8_t*)0x7fff001fed3b = t284;
    *(uint8_t*)0x7fff001fed3a = t285;
    *(uint8_t*)0x7fff001fed39 = t286;
    *(uint64_t*)0x7fff001fed38 = v3072;

    // 0x1412dcc7e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t287;
    *(uint8_t*)0x7fff001fed2e = t288;
    *(uint8_t*)0x7fff001fed2d = t289;
    *(uint8_t*)0x7fff001fed2c = t290;
    *(uint8_t*)0x7fff001fed2b = t291;
    *(uint8_t*)0x7fff001fed2a = t292;
    *(uint8_t*)0x7fff001fed29 = t293;
    *(uint64_t*)0x7fff001fed28 = v3085;

    // 0x1412dcc8d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x4e;
    *(uint8_t*)0x7fff001fedae = 0x99;
    *(uint8_t*)0x7fff001fedad = 0xb9;
    *(uint8_t*)0x7fff001fedac = 0x68;
    *(uint8_t*)0x7fff001fedab = 0xf9;
    *(uint8_t*)0x7fff001fedaa = 0x1;
    *(uint8_t*)0x7fff001feda9 = 0x14;
    *(uint64_t*)0x7fff001feda8 = v3098;

    // 0x1412dcc9c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x2a;
    *(uint8_t*)0x7fff001fed8e = 0x6f;
    *(uint8_t*)0x7fff001fed8d = 0xb5;
    *(uint8_t*)0x7fff001fed8c = 0x8e;
    *(uint8_t*)0x7fff001fed8b = 0xf7;
    *(uint8_t*)0x7fff001fed8a = 0x1b;
    *(uint8_t*)0x7fff001fed89 = 0xd7;
    *(uint64_t*)0x7fff001fed88 = v3111;

    // 0x1412dccab: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3124;

    // 0x1412dccbc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3139;

    // 0x1412dccd6: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3031;

    // 0x1412dccfd: mov esi, edi
    *(bytes<0>*)<sym> = t294;

    // 0x1412dccff: and esi, 0xffffff00
    *(bytes<0>*)<sym> = t295;

    // 0x1412dcd08: or esi, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x1412dcd0a: mov dword ptr [rdx + r15], esi
    *(uint8_t*)0x7fff001ff047 = t297;
    *(uint8_t*)0x7fff001ff046 = t298;
    *(uint8_t*)0x7fff001ff045 = t299;
    *(uint8_t*)0x7fff001ff044 = t300;
    *(uint32_t*)0x7fff001ff044 = v3236;

    // 0x1412dcd1e: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0xf7;
    *(uint8_t*)0x7fff001fedfe = 0x41;
    *(uint8_t*)0x7fff001fedfd = 0x72;
    *(uint8_t*)0x7fff001fedfc = 0x11;
    *(uint8_t*)0x7fff001fedfb = 0xd3;
    *(uint8_t*)0x7fff001fedfa = 0x45;
    *(uint8_t*)0x7fff001fedf9 = 0x84;
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x1412dcd25: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3176;

    // 0x1412dcd54: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3318;

    // 0x1412dcd75: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3361;

    // 0x1412dcdb3: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2898;

    // 0x1412dcdcb: mov ebx, eax
    *(bytes<0>*)<sym> = t301;

    // 0x1412dcdcd: and ebx, edx
    *(bytes<0>*)<sym> = t302;

    // 0x1412dcdcf: mov r8d, eax
    *(bytes<0>*)<sym> = t301;

    // 0x1412dcddb: and r8d, edx
    *(bytes<0>*)<sym> = t303;

    // 0x1412dcde1: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t304;
    *(uint8_t*)0x7fff001fee0e = t305;
    *(uint8_t*)0x7fff001fee0d = t306;
    *(uint8_t*)0x7fff001fee0c = t307;
    *(uint8_t*)0x7fff001fee0b = t308;
    *(uint8_t*)0x7fff001fee0a = t309;
    *(uint8_t*)0x7fff001fee09 = t310;
    *(uint64_t*)0x7fff001fee08 = v3008;

    // 0x1412dcde9: mov r10d, r11d
    *(bytes<0>*)<sym> = t311;

    // 0x1412dcdec: and r10d, edx
    *(bytes<0>*)<sym> = t312;

    // 0x1412dcdf2: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3465;

    // 0x1412dcdff: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dce07: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dce1a: add r11d, r14d
    *(bytes<0>*)<sym> = t311;

    // 0x1412dce1d: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1412dce2e: and r12d, edx
    *(bytes<0>*)<sym> = t313;

    // 0x1412dce39: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dce40: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dce51: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dce6d: movzx ecx, cl
    *(bytes<0>*)<sym> = t314;
    *(bytes<0>*)<sym> = t315;

    // 0x1412dcf67: setne byte ptr [rdi + r15]
    *(uint8_t*)0x7fff001ff043 = t316;
    *(uint8_t*)0x7fff001ff043 = t316;

    // 0x1412dd031: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x789547bbd7ea33ef;

    // 0x1412dd034: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412dd044: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x789547bbd7ea33f0;

    // 0x1412dd04a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4292;

    // 0x1412dd0c1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4422;

    // 0x1412dd0d8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4457;

    // 0x1412dd180: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dd186: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x48ba93;

    // 0x1412dd1c1: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dd1ce: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dd1d8: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x5cf58f;

    // 0x1412dd22a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xb4;
    *(uint8_t*)0x7fff001fed66 = 0x73;
    *(uint8_t*)0x7fff001fed65 = 0xee;
    *(uint8_t*)0x7fff001fed64 = 0x7a;
    *(uint8_t*)0x7fff001fed63 = 0xc7;
    *(uint8_t*)0x7fff001fed62 = 0xc8;
    *(uint8_t*)0x7fff001fed61 = 0xba;
    *(uint64_t*)0x7fff001fed60 = v4903;

    // 0x1412dd26a: mov qword ptr [r14 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5010;

    // 0x1412dd34b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x1;
    *(uint8_t*)0x7fff001fed5e = 0x1e;
    *(uint8_t*)0x7fff001fed5d = 0x31;
    *(uint8_t*)0x7fff001fed5c = 0xac;
    *(uint8_t*)0x7fff001fed5b = 0x42;
    *(uint8_t*)0x7fff001fed5a = 0x2;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v5273;

    // 0x1412dd3a1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x26c03850e5fd5dbf;

    // 0x1412dd3b1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5389;

    // 0x1412dd4be: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5695;

    // 0x1412dd4d7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5723;

    // 0x1412dd5e9: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6047;

    // 0x1412dd635: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x621bf1e9b0a343a;

    // 0x1412dd649: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5841;

    // 0x1412dd678: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xbf;
    *(uint8_t*)0x7fff001fedd6 = 0x21;
    *(uint8_t*)0x7fff001fedd5 = 0xba;
    *(uint8_t*)0x7fff001fedd4 = 0x48;
    *(uint8_t*)0x7fff001fedd3 = 0x57;
    *(uint8_t*)0x7fff001fedd2 = 0x27;
    *(uint8_t*)0x7fff001fedd1 = 0xac;
    *(uint64_t*)0x7fff001fedd0 = v6228;

    // 0x1412dd6f9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6384;

    // 0x1412dd700: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xae;
    *(uint8_t*)0x7fff001fedee = 0xa4;
    *(uint8_t*)0x7fff001feded = 0x9b;
    *(uint8_t*)0x7fff001fedec = 0x88;
    *(uint8_t*)0x7fff001fedeb = 0xd7;
    *(uint8_t*)0x7fff001fedea = 0x76;
    *(uint8_t*)0x7fff001fede9 = 0xd3;
    *(uint64_t*)0x7fff001fede8 = v6403;

    // 0x1412dd77d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t317;
    *(uint8_t*)0x7fff001fedce = t318;
    *(uint8_t*)0x7fff001fedcd = t319;
    *(uint8_t*)0x7fff001fedcc = t320;
    *(uint8_t*)0x7fff001fedcb = t321;
    *(uint8_t*)0x7fff001fedca = t322;
    *(uint8_t*)0x7fff001fedc9 = t323;
    *(uint64_t*)0x7fff001fedc8 = v6604;

    // 0x1412dd794: mov ecx, edx
    *(bytes<0>*)<sym> = t324;

    // 0x1412dd796: or ecx, esi
    *(bytes<0>*)<sym> = t325;

    // 0x1412dd798: add esi, edx
    *(bytes<0>*)<sym> = t326;

    // 0x1412dd79a: sub esi, ecx
    *(bytes<0>*)<sym> = t327;

    // 0x1412dd7a2: mov eax, r8d
    *(bytes<0>*)<sym> = t328;

    // 0x1412dd7a8: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t329;

    // 0x1412dd7b9: and r8d, ebx
    *(bytes<0>*)<sym> = t330;

    // 0x1412dd7bc: mov r9d, edx
    *(bytes<0>*)<sym> = t324;

    // 0x1412dd7bf: and r9d, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x1412dd7c2: and edi, ebx
    *(bytes<0>*)<sym> = t332;

    // 0x1412dd7c4: lea r10d, [r14 - 1]
    *(bytes<0>*)<sym> = t333;

    // 0x1412dd7c8: and r10d, ebx
    *(bytes<0>*)<sym> = t334;

    // 0x1412dd7cd: cmp r8d, r10d
    *(bytes<0>*)<sym> = t335;

    // 0x1412dd7d4: add edx, esi
    *(bytes<0>*)<sym> = t336;

    // 0x1412dd7d6: add edx, 0x1fffffff
    *(bytes<0>*)<sym> = t337;

    // 0x1412dd7dc: and edx, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x1412dd7de: cmp edi, edx
    *(bytes<0>*)<sym> = t339;

    // 0x1412dd7e3: add ecx, esi
    *(bytes<0>*)<sym> = t340;

    // 0x1412dd7e5: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t341;

    // 0x1412dd7f4: cmp edx, r9d
    *(bytes<0>*)<sym> = t342;

    // 0x1412dd80b: movzx eax, sil
    *(bytes<0>*)<sym> = t343;
    *(bytes<0>*)<sym> = t344;

    // 0x1412dd820: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6210;

    // 0x1412dd859: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t345;
    *(uint8_t*)0x7fff001fedbe = t346;
    *(uint8_t*)0x7fff001fedbd = t347;
    *(uint8_t*)0x7fff001fedbc = t348;
    *(uint8_t*)0x7fff001fedbb = t349;
    *(uint8_t*)0x7fff001fedba = t350;
    *(uint8_t*)0x7fff001fedb9 = t351;
    *(uint64_t*)0x7fff001fedb8 = v6980;

    // 0x1412dd88c: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6318;

    // 0x1412dd8b5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7120;

    // 0x1412dd8da: or eax, r9d
    *(bytes<0>*)<sym> = t352;

    // 0x1412dd8dd: lea ecx, [r14 + r9]
    *(bytes<0>*)<sym> = t352;

    // 0x1412dd8ef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t353;
    *(uint8_t*)0x7fff001fedb6 = t354;
    *(uint8_t*)0x7fff001fedb5 = t355;
    *(uint8_t*)0x7fff001fedb4 = t356;
    *(uint8_t*)0x7fff001fedb3 = t357;
    *(uint8_t*)0x7fff001fedb2 = t358;
    *(uint8_t*)0x7fff001fedb1 = t359;
    *(uint64_t*)0x7fff001fedb0 = v7209;

    // 0x1412dd901: and edi, edx
    *(bytes<0>*)<sym> = t360;

    // 0x1412dd91f: lea ebx, [r10 + rsi]
    *(bytes<0>*)<sym> = t361;

    // 0x1412dd923: or r10d, esi
    *(bytes<0>*)<sym> = t361;

    // 0x1412dd928: cmp eax, edi
    *(bytes<0>*)<sym> = t362;

    // 0x1412dd92f: cmp ecx, edi
    *(bytes<0>*)<sym> = t362;

    // 0x1412dd934: add ebx, edx
    *(bytes<0>*)<sym> = t363;

    // 0x1412dd938: and edi, r8d
    *(bytes<0>*)<sym> = t364;

    // 0x1412dd93b: sub ebx, r10d
    *(bytes<0>*)<sym> = t365;

    // 0x1412dd93e: sub ebx, eax
    *(bytes<0>*)<sym> = t366;

    // 0x1412dd940: and r8d, ebx
    *(bytes<0>*)<sym> = t367;

    // 0x1412dd958: cmp r15d, edi
    *(bytes<0>*)<sym> = t368;

    // 0x1412dd95f: add esi, edx
    *(bytes<0>*)<sym> = t369;

    // 0x1412dd961: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t370;

    // 0x1412dd971: cmp r8d, edi
    *(bytes<0>*)<sym> = t371;

    // 0x1412dd97c: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0xae;
    *(uint8_t*)0x7fff001fee46 = 0xa4;
    *(uint8_t*)0x7fff001fee45 = 0x9b;
    *(uint8_t*)0x7fff001fee44 = 0x88;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0x76;
    *(uint8_t*)0x7fff001fee41 = 0xd3;
    *(uint64_t*)0x7fff001fee40 = v7466;

    // 0x1412dd983: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
    *(uint64_t*)0x7fff001fee48 = v7479;

    // 0x1412dd98b: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
    *(uint64_t*)0x7fff001fee70 = v7492;

    // 0x1412dd993: mov qword ptr [rsi + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7505;

    // 0x1412dd997: mov qword ptr [rsi + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
    *(uint64_t*)0x7fff001feec8 = v7199;

    // 0x1412dd9a5: add r10d, eax
    *(bytes<0>*)<sym> = t393;

    // 0x1412dd9a8: neg r10d
    *(bytes<0>*)<sym> = t394;

    // 0x1412dd9ab: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t395;

    // 0x1412dd9d4: movzx eax, r14b
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x1412dda03: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t398;
    *(uint8_t*)0x7fff001fef2e = t399;
    *(uint8_t*)0x7fff001fef2d = t400;
    *(uint8_t*)0x7fff001fef2c = t401;
    *(uint8_t*)0x7fff001fef2b = t402;
    *(uint8_t*)0x7fff001fef2a = t403;
    *(uint8_t*)0x7fff001fef29 = t404;
    *(uint64_t*)0x7fff001fef28 = v7686;

    // 0x1412dda14: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7714;

    // 0x1412dda30: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7746;

    // 0x1412ddb41: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8076;

    // 0x1412ddc82: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
    *(uint64_t*)0x7fff001fefb0 = v8443;

    // 0x1412ddcce: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8524;

    // 0x1412ddcdc: mov qword ptr [r14 + 0x1a0], r13
    *(uint64_t*)0x7fff001fefe0 = v8543;

    // 0x1412ddcf7: mov qword ptr [r14 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8572;

    // 0x1403ef7aa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ef7af;

    // 0x1403ef7b7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ef7bb;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8749;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t412;
    *(uint8_t*)0x7fff001fefee = t413;
    *(uint8_t*)0x7fff001fefed = t414;
    *(uint8_t*)0x7fff001fefec = t415;
    *(uint8_t*)0x7fff001fefeb = t416;
    *(uint8_t*)0x7fff001fefea = t417;
    *(uint8_t*)0x7fff001fefe9 = t418;
    *(uint64_t*)0x7fff001fefe8 = v8757;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t419;
    *(uint8_t*)0x7fff001fefe6 = t420;
    *(uint8_t*)0x7fff001fefe5 = t421;
    *(uint8_t*)0x7fff001fefe4 = t422;
    *(uint8_t*)0x7fff001fefe3 = t423;
    *(uint8_t*)0x7fff001fefe2 = t424;
    *(uint8_t*)0x7fff001fefe1 = t425;
    *(uint64_t*)0x7fff001fefe0 = v8789;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t426;
    *(uint8_t*)0x7fff001fefde = t427;
    *(uint8_t*)0x7fff001fefdd = t428;
    *(uint8_t*)0x7fff001fefdc = t429;
    *(uint8_t*)0x7fff001fefdb = t430;
    *(uint8_t*)0x7fff001fefda = t431;
    *(uint8_t*)0x7fff001fefd9 = t432;
    *(uint64_t*)0x7fff001fefd8 = v8787;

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
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;
```

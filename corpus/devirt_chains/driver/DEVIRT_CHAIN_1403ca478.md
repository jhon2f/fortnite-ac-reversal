# Devirtualized pseudocode — chain driver_1403ca478

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ca478` |
| seed | `0x218b04cd60e89dd1` |
| insns_emulated | `3722` |
| expected_insns | `1186` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2591c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1148 |
| raw mem_writes | 6263 |
| stmts after lifting | 2621 |
| constant-only writes before fold | 1226 |
| constant-only writes after fold  | 1226 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2591e
```

## CSE common sub-expressions

```
    t1 = (v3357 ^ v3355)
    t2 = (v3359 * v3355)
    t3 = (v3370 >> 0x3c)
    t4 = (v3379 >> 0x20)
    t5 = (v3381 >> (zext<64>(extract<7:0>(v3372)) & 0x3f))
    t6 = (v3388 ^ v3366)
    t7 = (v3395 * v3355)
    t8 = (v3408 ^ v3406)
    t9 = (v3410 * v3406)
   t10 = (v3421 >> 0x3c)
   t11 = (v3430 >> 0x20)
   t12 = (v3432 >> (zext<64>(extract<7:0>(v3423)) & 0x3f))
   t13 = (v3439 ^ v3417)
   t14 = (v3446 * v3406)
   t15 = zext<?>(v3457)
   t16 = zext<?>(v3460)
   t17 = (v3402 ^ v3453)
   t18 = (v3486 ^ v3479)
   t19 = concat(0x0, ((v3500 == 0) ? 0x1 : 0x0))
   t20 = (v3528 ^ v3526)
   t21 = (v3541 * v3526)
   t22 = (v3552 >> 0x3c)
   t23 = (v3561 >> 0x20)
   t24 = (v3563 >> (zext<64>(extract<7:0>(v3554)) & 0x3f))
   t25 = (v3570 ^ v3548)
   t26 = (v3577 * v3526)
   t27 = (v3584 ^ v3453)
   t28 = (v3606 ^ v3588)
   t29 = concat(0x0, ((v3620 == 0) ? 0x1 : 0x0))
   t30 = (v3648 ^ v3646)
   t31 = (v3650 * v3646)
   t32 = (v3661 >> 0x3c)
   t33 = (v3670 >> 0x20)
   t34 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t35 = (v3679 ^ v3657)
   t36 = (v3686 * v3646)
   t37 = (v3693 ^ v3453)
   t38 = concat(0x0, ((v3726 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3726 == 0) ? 0x1 : 0x0))
   t40 = (v4119 * v4282)
   t41 = (v4234 * v4282)
   t42 = (v4274 * v4282)
   t43 = concat(extract<63:8>(v4282), (extract<7:0>(v3460) & 0x1))
   t44 = zext<?>(v4330)
   t45 = (v4331 | v4316)
   t46 = (v4362 | v3741)
   t47 = (v4369 | v3513)
   t48 = (v4376 | v3633)
   t49 = (v4397 * v4390)
   t50 = (v4403 + v4399)
   t51 = (v4413 * v4390)
   t52 = (v4405 * v2055)
   t53 = (v4436 + v4415)
   t54 = (v4438 * v2403)
   t55 = (v4719 + v4284)
   t56 = (v4727 - v4735)
   t57 = (v4747 + v4739)
   t58 = (v4767 + v4777)
   t59 = (v4853 + v4299)
   t60 = (v4861 - v4869)
   t61 = (v4881 + v4873)
   t62 = (v4899 + v4907)
   t63 = (v4983 + v4303)
   t64 = (v4991 - v4999)
   t65 = (v5011 + v5003)
   t66 = (v5037 + v5045)
   t67 = (v5718 | v3495)
   t68 = concat(0x0, ((v5725 == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, (0x1 & ((v5725 == 1) ? 0x1 : 0x0)))
   t70 = (v5772 ^ v5770)
   t71 = (v5774 * v5770)
   t72 = (v5785 >> 0x3c)
   t73 = (v5794 >> 0x20)
   t74 = (v5796 >> (zext<64>(extract<7:0>(v5787)) & 0x3f))
   t75 = zext<?>(v5811)
   t76 = zext<?>(v5816)
   t77 = (v5803 ^ v5781)
   t78 = (v5835 * v5770)
   t79 = (v5842 ^ v3453)
   t80 = (v5864 - v5676)
   t81 = (v5866 - v5714)
   t82 = (v5922 + v5874)
   t83 = (v5924 * v5817)
   t84 = (v5714 + v5950)
   t85 = (v5962 - v5950)
   t86 = (v5970 + v5676)
   t87 = (v5982 - v5980)
   t88 = (v5972 - v5994)
   t89 = (v6006 + v5998)
   t90 = (v5980 + v5994)
   t91 = (v6038 - v6030)
   t92 = (v6048 + v5970)
   t93 = (v6056 + v5994)
   t94 = (v6080 + v6072)
   t95 = (v6040 * v6118)
   t96 = (v6090 + v6120)
   t97 = (v6143 * v6145)
   t98 = (v6196 - v6167)
   t99 = (v6198 + v6206)
  t100 = (v6222 - v6167)
  t101 = (v6226 - v6216)
  t102 = (v6242 + v6234)
  t103 = (v6163 + v6216)
  t104 = (v6151 - v6278)
  t105 = -(v6167)
  t106 = (v6147 - v6167)
  t107 = (v6167 + v6216)
  t108 = (v6294 - v6216)
  t109 = (v6302 - v6216)
  t110 = (v6244 * v5817)
  t111 = (v6310 + v6334)
  t112 = (v6318 - v6334)
  t113 = (v6286 - v6334)
  t114 = (v6326 - v6334)
  t115 = (v6338 + v6370)
  t116 = (v6354 - v6370)
  t117 = (v6362 - v6370)
  t118 = (v6414 * v6118)
  t119 = (v6422 + v6406)
  t120 = (v6718 - v6731)
  t121 = (v6727 - v6731)
  t122 = (v6755 - v6731)
  t123 = (v6731 + v6743)
  t124 = (v6747 - v6743)
  t125 = (v6757 - v6743)
  t126 = (v6743 + v6534)
  t127 = (v6797 - v6789)
  t128 = (v6773 * v6807)
  t129 = (v6765 + v6809)
  t130 = (v6781 - v6809)
  t131 = (v6799 - v6809)
  t132 = (v6813 + v6837)
  t133 = (v6829 - v6837)
  t134 = (v6849 * v6861)
  t135 = (v6879 + v6841)
  t136 = (v6188 - v6902)
  t137 = (v6904 + v6912)
  t138 = (v6924 - v6902)
  t139 = (v6932 - v6928)
  t140 = (v6948 + v6940)
  t141 = (v6950 * v6807)
  t142 = (v6958 + v6928)
  t143 = (v6970 | v6741)
  t144 = (v6979 | v6981)
  t145 = (v6902 + v6962)
  t146 = -(v6962)
  t147 = (v7029 * v7011)
  t148 = (v7037 + v7003)
  t149 = zext<?>(v7066)
  t150 = zext<?>(v7074)
  t151 = (v7089 * v7099)
  t152 = zext<?>(v7151)
  t153 = (v7166 >> 0x1c)
  t154 = zext<?>(v7193)
  t155 = zext<?>(v7196)
  t156 = concat(0x0, (((~(v7213) & ~(v7217)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v7238)
  t159 = zext<?>(v7249)
  t160 = zext<?>(v7257)
  t161 = zext<?>(v7266)
  t162 = zext<?>(v7275)
  t163 = (v7267 << 0x1c)
  t164 = (v7297 >> 0x38)
  t165 = concat(0x0, extract<7:0>(v7299))
  t166 = concat(0x0, (((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7332)
  t168 = concat(extract<63:8>(v7333), ((v7346 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, ((((~(v7213) & ~(v7217)) == 1) ? 0x1 : 0x0) & ((v7346 == 1) ? 0x1 : 0x0)))
  t170 = concat(0x0, (((((~(v7213) & ~(v7217)) == 1) ? 0x1 : 0x0) & ((v7346 == 1) ? 0x1 : 0x0)) | (((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v7333), (((~(v7366) & ~(v7370)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v7391)
  t173 = zext<?>(v7400)
  t174 = concat(0x24ecec22787276, ((v7414 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, (extract<7:0>(v7299) + (((((~(v7213) & ~(v7217)) == 1) ? 0x1 : 0x0) & ((v7346 == 1) ? 0x1 : 0x0)) | (((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0))))
  t176 = concat(0x0, ((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7414 == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7414 == 1) ? 0x1 : 0x0)) | (((~(v7366) & ~(v7370)) == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, ((((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7414 == 1) ? 0x1 : 0x0)) | (((~(v7366) & ~(v7370)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7299)))
  t179 = concat(0x0, ((extract<7:0>(v7299) + (((((~(v7213) & ~(v7217)) == 1) ? 0x1 : 0x0) & ((v7346 == 1) ? 0x1 : 0x0)) | (((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0))) - ((((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7414 == 1) ? 0x1 : 0x0)) | (((~(v7366) & ~(v7370)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7299))))
  t180 = (v7466 & v7290)
  t181 = zext<?>(v7476)
  t182 = (v7477 << 0x38)
  t183 = (v7468 | v7479)
  t184 = zext<?>(v7499)
  t185 = zext<?>(v7507)
  t186 = zext<?>(v7512)
  t187 = (v6972 | v3168)
  t188 = (v7528 - v7486)
  t189 = (v7521 * v7530)
  t190 = (v7486 + v7538)
  t191 = zext<?>(v7563)
  t192 = zext<?>(v7566)
  t193 = zext<?>(v7574)
  t194 = zext<?>(v7582)
  t195 = (v7599 >> 0x1d)
  t196 = zext<?>(v7608)
  t197 = zext<?>(v7611)
  t198 = zext<?>(v7619)
  t199 = zext<?>(v7622)
  t200 = concat(0x0, (((~(v7656) & ~(v7660)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v7674)
  t202 = zext<?>(v7690)
  t203 = zext<?>(v7699)
  t204 = (v7691 << 0x1d)
  t205 = (v7583 | v7707)
  t206 = (v7728 >> 0x3a)
  t207 = concat(0x0, extract<7:0>(v7730))
  t208 = concat(extract<63:8>(v7612), 0x0)
  t209 = concat(0x0, (((~(v7789) & ~(v7793)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7797)
  t211 = zext<?>(v7806)
  t212 = concat(extract<63:8>(v7807), ((v7820 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, ((((~(v7656) & ~(v7660)) == 1) ? 0x1 : 0x0) & ((v7820 == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, (((((~(v7656) & ~(v7660)) == 1) ? 0x1 : 0x0) & ((v7820 == 1) ? 0x1 : 0x0)) | (((~(v7789) & ~(v7793)) == 1) ? 0x1 : 0x0)))
  t215 = concat(0x0, ((((((~(v7656) & ~(v7660)) == 1) ? 0x1 : 0x0) & ((v7820 == 1) ? 0x1 : 0x0)) | (((~(v7789) & ~(v7793)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7730)))
  t216 = concat(0x0, (extract<7:0>(v7730) - ((((((~(v7656) & ~(v7660)) == 1) ? 0x1 : 0x0) & ((v7820 == 1) ? 0x1 : 0x0)) | (((~(v7789) & ~(v7793)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7730))))
  t217 = (v7870 & v7714)
  t218 = zext<?>(v7880)
  t219 = (v7881 << 0x3a)
  t220 = (v7872 - v7553)
  t221 = (v7890 + v7883)
  t222 = (v7912 + v7908)
  t223 = (v7530 - v7914)
  t224 = (v7930 * v4539)
  t225 = (v7932 - v7553)
  t226 = (v7553 + v7908)
  t227 = (v7936 - v7908)
  t228 = (v7968 * v4331)
  t229 = (v7976 + v7960)
  t230 = (v7999 + v8114)
  t231 = (v8122 * v8114)
  t232 = (v8124 + v7999)
  t233 = (v8128 - v8118)
  t234 = (v8136 * v8144)
  t235 = (v8116 - v8118)
  t236 = (v8150 - v8146)
  t237 = (v8158 * v7011)
  t238 = (v8118 + v8172)
  t239 = (v8180 + v8146)
  t240 = (v8188 + v8166)
  t241 = (v7999 + v4565)
  t242 = (v8243 * v8228)
  t243 = (v8250 + v8172)
  t244 = (v8306 - v8300)
  t245 = (v8322 * v7099)
  t246 = (v8330 + v8314)
  t247 = zext<?>(v8355)
  t248 = zext<?>(v8358)
  t249 = zext<?>(v8366)
  t250 = (v8353 + v8375)
  t251 = (v8377 - v8367)
  t252 = (v8379 & v8415)
  t253 = (v8424 >> 0x22)
  t254 = (v8353 >> 0x21)
  t255 = zext<?>(v8440)
  t256 = zext<?>(v8456)
  t257 = (v8381 & v8415)
  t258 = zext<?>(v8480)
  t259 = zext<?>(v8489)
  t260 = (v8490 << 0x22)
  t261 = (v8498 | v8465)
  t262 = (v8512 * v8505)
  t263 = (v8505 - v8407)
  t264 = (v8514 - v8407)
  t265 = -(v8407)
  t266 = (v8407 + v8526)
  t267 = (v8530 - v8526)
  t268 = (v8540 - v8526)
  t269 = (v8526 + v8403)
  t270 = (v8580 - v8572)
  t271 = (v8556 * v8144)
  t272 = (v8548 + v8590)
  t273 = (v8602 - v8590)
  t274 = (v8582 - v8590)
  t275 = (v8594 + v8620)
  t276 = (v8612 - v8620)
  t277 = (v8632 * v6861)
  t278 = (v8640 + v8624)
  t279 = (v8697 - v8689)
  t280 = (v8707 + v8699)
  t281 = (v8709 * v8144)
  t282 = (v8717 + v8689)
  t283 = (v8731 - v8723)
  t284 = (v8723 + v4461)
  t285 = (v8749 + v8741)
  t286 = (v8733 * v8759)
  t287 = (v8751 + v8761)
  t288 = (v8844 * v8721)
  t289 = (v8834 - v8852)
  t290 = (v8864 + v8856)
  t291 = (v8856 - v8874)
  t292 = (v8886 + v8878)
  t293 = (v8908 + v8900)
  t294 = (v8910 * v8759)
  t295 = (v8938 + v8852)
  t296 = (v8946 + v8874)
  t297 = (v8962 + v8918)
  t298 = (v8978 + v8970)
  t299 = (v8980 + v6124)
  t300 = (v9162 * v9160)
  t301 = (v9168 >> 0x20)
  t302 = (v9177 >> 0x3c)
  t303 = (v9170 >> (zext<64>(extract<7:0>(v9179)) & 0x3f))
  t304 = (v9186 ^ v9164)
  t305 = (v9195 * v9160)
  t306 = (v9202 ^ v9156)
  t307 = (v9158 << 0x30)
  t308 = (v9213 | v9052)
  t309 = (v9227 * v9206)
  t310 = -(v9229)
  t311 = (v9245 * v9206)
  t312 = (v9251 ^ v9156)
  t313 = (v9253 ^ v9247)
  t314 = (v9267 * v9206)
  t315 = (v9273 - v9269)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2403)
  t380 = extract<55:48>(v2403)
  t381 = extract<47:40>(v2403)
  t382 = extract<39:32>(v2403)
  t383 = extract<31:24>(v2403)
  t384 = extract<23:16>(v2403)
  t385 = extract<15:8>(v2403)
  t386 = extract<63:56>(v2059)
  t387 = extract<55:48>(v2059)
  t388 = extract<47:40>(v2059)
  t389 = extract<39:32>(v2059)
  t390 = extract<31:24>(v2059)
  t391 = extract<23:16>(v2059)
  t392 = extract<15:8>(v2059)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<31:0>(v3353)
  t401 = (v3457 >> 0x1f)
  t402 = extract<63:56>(v3461)
  t403 = extract<55:48>(v3461)
  t404 = extract<47:40>(v3461)
  t405 = extract<39:32>(v3461)
  t406 = extract<31:24>(v3460)
  t407 = extract<23:16>(v3460)
  t408 = extract<15:8>(v3460)
  t409 = extract<63:56>(v3495)
  t410 = extract<55:48>(v3495)
  t411 = extract<47:40>(v3495)
  t412 = extract<39:32>(v3495)
  t413 = extract<31:24>(v3495)
  t414 = extract<23:16>(v3495)
  t415 = extract<15:8>(v3495)
  t416 = extract<63:56>(v3353)
  t417 = extract<55:48>(v3353)
  t418 = extract<47:40>(v3353)
  t419 = extract<39:32>(v3353)
  t420 = extract<31:24>(v3353)
  t421 = extract<23:16>(v3353)
  t422 = extract<15:8>(v3353)
  t423 = extract<63:56>(v3453)
  t424 = extract<55:48>(v3453)
  t425 = extract<47:40>(v3453)
  t426 = extract<39:32>(v3453)
  t427 = extract<31:24>(v3453)
  t428 = extract<23:16>(v3453)
  t429 = extract<15:8>(v3453)
  t430 = extract<63:56>(v3615)
  t431 = extract<55:48>(v3615)
  t432 = extract<47:40>(v3615)
  t433 = extract<39:32>(v3615)
  t434 = extract<31:24>(v3615)
  t435 = extract<23:16>(v3615)
  t436 = extract<15:8>(v3615)
  t437 = (v3697 - v3704)
  t438 = extract<63:56>(v4284)
  t439 = extract<55:48>(v4284)
  t440 = extract<47:40>(v4284)
  t441 = extract<39:32>(v4284)
  t442 = extract<31:24>(v4284)
  t443 = extract<23:16>(v4284)
  t444 = extract<15:8>(v4284)
  t445 = (extract<7:0>(v3460) & 0x1)
  t446 = zext<?>(v4329)
  t447 = extract<63:56>(v4331)
  t448 = extract<55:48>(v4331)
  t449 = extract<47:40>(v4331)
  t450 = extract<39:32>(v4331)
  t451 = extract<31:24>(v4330)
  t452 = extract<23:16>(v4330)
  t453 = extract<15:8>(v4330)
  t454 = extract<63:56>(v4344)
  t455 = extract<55:48>(v4344)
  t456 = extract<47:40>(v4344)
  t457 = extract<39:32>(v4344)
  t458 = extract<31:24>(v4344)
  t459 = extract<23:16>(v4344)
  t460 = extract<15:8>(v4344)
  t461 = extract<63:56>(v4421)
  t462 = extract<55:48>(v4421)
  t463 = extract<47:40>(v4421)
  t464 = extract<39:32>(v4421)
  t465 = extract<31:24>(v4421)
  t466 = extract<23:16>(v4421)
  t467 = extract<15:8>(v4421)
  t468 = extract<63:56>(v4446)
  t469 = extract<55:48>(v4446)
  t470 = extract<47:40>(v4446)
  t471 = extract<39:32>(v4446)
  t472 = extract<31:24>(v4446)
  t473 = extract<23:16>(v4446)
  t474 = extract<15:8>(v4446)
  t475 = extract<63:56>(v4474)
  t476 = extract<55:48>(v4474)
  t477 = extract<47:40>(v4474)
  t478 = extract<39:32>(v4474)
  t479 = extract<31:24>(v4474)
  t480 = extract<23:16>(v4474)
  t481 = extract<15:8>(v4474)
  t482 = extract<63:56>(v4487)
  t483 = extract<55:48>(v4487)
  t484 = extract<47:40>(v4487)
  t485 = extract<39:32>(v4487)
  t486 = extract<31:24>(v4487)
  t487 = extract<23:16>(v4487)
  t488 = extract<15:8>(v4487)
  t489 = extract<63:56>(v4513)
  t490 = extract<55:48>(v4513)
  t491 = extract<47:40>(v4513)
  t492 = extract<39:32>(v4513)
  t493 = extract<31:24>(v4513)
  t494 = extract<23:16>(v4513)
  t495 = extract<15:8>(v4513)
  t496 = extract<63:56>(v4526)
  t497 = extract<55:48>(v4526)
  t498 = extract<47:40>(v4526)
  t499 = extract<39:32>(v4526)
  t500 = extract<31:24>(v4526)
  t501 = extract<23:16>(v4526)
  t502 = extract<15:8>(v4526)
  t503 = extract<63:56>(v4539)
  t504 = extract<55:48>(v4539)
  t505 = extract<47:40>(v4539)
  t506 = extract<39:32>(v4539)
  t507 = extract<31:24>(v4539)
  t508 = extract<23:16>(v4539)
  t509 = extract<15:8>(v4539)
  t510 = extract<63:56>(v4552)
  t511 = extract<55:48>(v4552)
  t512 = extract<47:40>(v4552)
  t513 = extract<39:32>(v4552)
  t514 = extract<31:24>(v4552)
  t515 = extract<23:16>(v4552)
  t516 = extract<15:8>(v4552)
  t517 = extract<63:56>(v4565)
  t518 = extract<55:48>(v4565)
  t519 = extract<47:40>(v4565)
  t520 = extract<39:32>(v4565)
  t521 = extract<31:24>(v4565)
  t522 = extract<23:16>(v4565)
  t523 = extract<15:8>(v4565)
  t524 = extract<63:56>(v4578)
  t525 = extract<55:48>(v4578)
  t526 = extract<47:40>(v4578)
  t527 = extract<39:32>(v4578)
  t528 = extract<31:24>(v4578)
  t529 = extract<23:16>(v4578)
  t530 = extract<15:8>(v4578)
  t531 = extract<63:56>(v4781)
  t532 = extract<55:48>(v4781)
  t533 = extract<47:40>(v4781)
  t534 = extract<39:32>(v4781)
  t535 = extract<31:24>(v4781)
  t536 = extract<23:16>(v4781)
  t537 = extract<15:8>(v4781)
  t538 = extract<63:56>(v5049)
  t539 = extract<55:48>(v5049)
  t540 = extract<47:40>(v5049)
  t541 = extract<39:32>(v5049)
  t542 = extract<31:24>(v5049)
  t543 = extract<23:16>(v5049)
  t544 = extract<15:8>(v5049)
  t545 = (0x1 & ((v5725 == 1) ? 0x1 : 0x0))
  t546 = zext<?>(v5810)
  t547 = (extract<31:0>(v5814) & v5811)
  t548 = extract<63:56>(v5817)
  t549 = extract<55:48>(v5817)
  t550 = extract<47:40>(v5817)
  t551 = extract<39:32>(v5817)
  t552 = extract<31:24>(v5816)
  t553 = extract<23:16>(v5816)
  t554 = extract<15:8>(v5816)
  t555 = extract<63:56>(v5846)
  t556 = extract<55:48>(v5846)
  t557 = extract<47:40>(v5846)
  t558 = extract<39:32>(v5846)
  t559 = extract<31:24>(v5846)
  t560 = extract<23:16>(v5846)
  t561 = extract<15:8>(v5846)
  t562 = extract<63:56>(v6124)
  t563 = extract<55:48>(v6124)
  t564 = extract<47:40>(v6124)
  t565 = extract<39:32>(v6124)
  t566 = extract<31:24>(v6124)
  t567 = extract<23:16>(v6124)
  t568 = extract<15:8>(v6124)
  t569 = extract<63:56>(v6428)
  t570 = extract<55:48>(v6428)
  t571 = extract<47:40>(v6428)
  t572 = extract<39:32>(v6428)
  t573 = extract<31:24>(v6428)
  t574 = extract<23:16>(v6428)
  t575 = extract<15:8>(v6428)
  t576 = extract<63:56>(v6861)
  t577 = extract<55:48>(v6861)
  t578 = extract<47:40>(v6861)
  t579 = extract<39:32>(v6861)
  t580 = extract<63:56>(v6883)
  t581 = extract<55:48>(v6883)
  t582 = extract<47:40>(v6883)
  t583 = extract<39:32>(v6883)
  t584 = extract<31:24>(v6883)
  t585 = extract<23:16>(v6883)
  t586 = extract<15:8>(v6883)
  t587 = extract<63:56>(v6983)
  t588 = extract<55:48>(v6983)
  t589 = extract<47:40>(v6983)
  t590 = extract<39:32>(v6983)
  t591 = extract<31:24>(v6983)
  t592 = extract<23:16>(v6983)
  t593 = extract<15:8>(v6983)
  t594 = extract<63:56>(v7011)
  t595 = extract<55:48>(v7011)
  t596 = extract<47:40>(v7011)
  t597 = extract<39:32>(v7011)
  t598 = extract<31:24>(v7011)
  t599 = extract<23:16>(v7011)
  t600 = extract<15:8>(v7011)
  t601 = extract<63:56>(v7041)
  t602 = extract<55:48>(v7041)
  t603 = extract<47:40>(v7041)
  t604 = extract<39:32>(v7041)
  t605 = extract<31:24>(v7041)
  t606 = extract<23:16>(v7041)
  t607 = extract<15:8>(v7041)
  t608 = extract<31:0>(v7064)
  t609 = extract<63:56>(v7099)
  t610 = extract<55:48>(v7099)
  t611 = extract<47:40>(v7099)
  t612 = extract<39:32>(v7099)
  t613 = extract<31:24>(v7099)
  t614 = extract<23:16>(v7099)
  t615 = extract<15:8>(v7099)
  t616 = extract<63:56>(v7121)
  t617 = extract<55:48>(v7121)
  t618 = extract<47:40>(v7121)
  t619 = extract<39:32>(v7121)
  t620 = extract<31:24>(v7121)
  t621 = extract<23:16>(v7121)
  t622 = extract<15:8>(v7121)
  t623 = (v7074 & 0xfffffff)
  t624 = extract<31:0>(v7168)
  t625 = -(v7151)
  t626 = (v7193 + extract<31:0>(v7219))
  t627 = (v7238 & 0xfffffff)
  t628 = (v7238 - v7196)
  t629 = (v7257 - extract<31:0>(v7236))
  t630 = (0xfffffff & v7266)
  t631 = -(v7249)
  t632 = (extract<31:0>(v7168) + extract<31:0>(v7219))
  t633 = (v7332 & 0xfffffff)
  t634 = (v7275 - v7249)
  t635 = (v7196 + extract<31:0>(v7236))
  t636 = -(v7391)
  t637 = (v7400 & 0xfffffff)
  t638 = ((extract<7:0>(v7299) + (((((~(v7213) & ~(v7217)) == 1) ? 0x1 : 0x0) & ((v7346 == 1) ? 0x1 : 0x0)) | (((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0))) - ((((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7414 == 1) ? 0x1 : 0x0)) | (((~(v7366) & ~(v7370)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7299)))
  t639 = zext<?>(v7475)
  t640 = extract<31:0>(v7497)
  t641 = (v7507 - v7499)
  t642 = extract<63:56>(v7538)
  t643 = extract<55:48>(v7538)
  t644 = extract<47:40>(v7538)
  t645 = extract<39:32>(v7538)
  t646 = extract<31:24>(v7538)
  t647 = extract<23:16>(v7538)
  t648 = extract<15:8>(v7538)
  t649 = (v7563 & 0x1fffffff)
  t650 = (v7507 & 0x1fffffff)
  t651 = (v7512 & 0x1fffffff)
  t652 = extract<31:0>(v7601)
  t653 = (v7608 & 0x1fffffff)
  t654 = (v7582 - v7574)
  t655 = (v7619 & 0x1fffffff)
  t656 = -(extract<31:0>(v7662))
  t657 = (0x1fffffff & v7690)
  t658 = (v7699 - v7674)
  t659 = (v7622 + extract<31:0>(v7662))
  t660 = -(v7797)
  t661 = (v7806 & 0x1fffffff)
  t662 = (extract<7:0>(v7730) - ((((((~(v7656) & ~(v7660)) == 1) ? 0x1 : 0x0) & ((v7820 == 1) ? 0x1 : 0x0)) | (((~(v7789) & ~(v7793)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7730)))
  t663 = zext<?>(v7879)
  t664 = extract<63:56>(v8025)
  t665 = extract<55:48>(v8025)
  t666 = extract<47:40>(v8025)
  t667 = extract<39:32>(v8025)
  t668 = extract<31:24>(v8025)
  t669 = extract<23:16>(v8025)
  t670 = extract<15:8>(v8025)
  t671 = extract<63:56>(v8038)
  t672 = extract<55:48>(v8038)
  t673 = extract<47:40>(v8038)
  t674 = extract<39:32>(v8038)
  t675 = extract<31:24>(v8038)
  t676 = extract<23:16>(v8038)
  t677 = extract<15:8>(v8038)
  t678 = extract<63:56>(v8051)
  t679 = extract<55:48>(v8051)
  t680 = extract<47:40>(v8051)
  t681 = extract<39:32>(v8051)
  t682 = extract<31:24>(v8051)
  t683 = extract<23:16>(v8051)
  t684 = extract<15:8>(v8051)
  t685 = extract<63:56>(v8064)
  t686 = extract<55:48>(v8064)
  t687 = extract<47:40>(v8064)
  t688 = extract<39:32>(v8064)
  t689 = extract<31:24>(v8064)
  t690 = extract<23:16>(v8064)
  t691 = extract<15:8>(v8064)
  t692 = extract<63:56>(v8077)
  t693 = extract<55:48>(v8077)
  t694 = extract<47:40>(v8077)
  t695 = extract<39:32>(v8077)
  t696 = extract<31:24>(v8077)
  t697 = extract<23:16>(v8077)
  t698 = extract<15:8>(v8077)
  t699 = extract<63:56>(v7980)
  t700 = extract<55:48>(v7980)
  t701 = extract<47:40>(v7980)
  t702 = extract<39:32>(v7980)
  t703 = extract<31:24>(v7980)
  t704 = extract<23:16>(v7980)
  t705 = extract<15:8>(v7980)
  t706 = extract<63:56>(v8196)
  t707 = extract<55:48>(v8196)
  t708 = extract<47:40>(v8196)
  t709 = extract<39:32>(v8196)
  t710 = extract<31:24>(v8196)
  t711 = extract<23:16>(v8196)
  t712 = extract<15:8>(v8196)
  t713 = extract<63:56>(v8215)
  t714 = extract<55:48>(v8215)
  t715 = extract<47:40>(v8215)
  t716 = extract<39:32>(v8215)
  t717 = extract<31:24>(v8215)
  t718 = extract<23:16>(v8215)
  t719 = extract<15:8>(v8215)
  t720 = extract<63:56>(v8254)
  t721 = extract<55:48>(v8254)
  t722 = extract<47:40>(v8254)
  t723 = extract<39:32>(v8254)
  t724 = extract<31:24>(v8254)
  t725 = extract<23:16>(v8254)
  t726 = extract<15:8>(v8254)
  t727 = extract<63:56>(v8273)
  t728 = extract<55:48>(v8273)
  t729 = extract<47:40>(v8273)
  t730 = extract<39:32>(v8273)
  t731 = extract<31:24>(v8273)
  t732 = extract<23:16>(v8273)
  t733 = extract<15:8>(v8273)
  t734 = extract<63:56>(v8334)
  t735 = extract<55:48>(v8334)
  t736 = extract<47:40>(v8334)
  t737 = extract<39:32>(v8334)
  t738 = extract<31:24>(v8334)
  t739 = extract<23:16>(v8334)
  t740 = extract<15:8>(v8334)
  t741 = extract<31:0>(v8353)
  t742 = (v8355 & 0x350c1014)
  t743 = (v8358 + v8358)
  t744 = (extract<31:0>(v8433) & 0x29228b63)
  t745 = (v8417 - v8375)
  t746 = (extract<31:0>(v8426) + zext<?>(v8450))
  t747 = (v8417 - v8465)
  t748 = (v8456 - (v8440 + zext<?>(v8474)))
  t749 = (v8480 + 0x149145b1)
  t750 = extract<63:56>(v8644)
  t751 = extract<55:48>(v8644)
  t752 = extract<47:40>(v8644)
  t753 = extract<39:32>(v8644)
  t754 = extract<31:24>(v8644)
  t755 = extract<23:16>(v8644)
  t756 = extract<15:8>(v8644)
  t757 = extract<63:56>(v8765)
  t758 = extract<55:48>(v8765)
  t759 = extract<47:40>(v8765)
  t760 = extract<39:32>(v8765)
  t761 = extract<31:24>(v8765)
  t762 = extract<23:16>(v8765)
  t763 = extract<15:8>(v8765)
  t764 = extract<63:56>(v9034)
  t765 = extract<55:48>(v9034)
  t766 = extract<47:40>(v9034)
  t767 = extract<39:32>(v9034)
  t768 = extract<31:24>(v9034)
  t769 = extract<23:16>(v9034)
  t770 = extract<15:8>(v9034)
  t771 = extract<63:56>(v9042)
  t772 = extract<55:48>(v9042)
  t773 = extract<47:40>(v9042)
  t774 = extract<39:32>(v9042)
  t775 = extract<31:24>(v9042)
  t776 = extract<23:16>(v9042)
  t777 = extract<15:8>(v9042)
  t778 = extract<63:56>(v9074)
  t779 = extract<55:48>(v9074)
  t780 = extract<47:40>(v9074)
  t781 = extract<39:32>(v9074)
  t782 = extract<31:24>(v9074)
  t783 = extract<23:16>(v9074)
  t784 = extract<15:8>(v9074)
  t785 = extract<63:56>(v9072)
  t786 = extract<55:48>(v9072)
  t787 = extract<47:40>(v9072)
  t788 = extract<39:32>(v9072)
  t789 = extract<31:24>(v9072)
  t790 = extract<23:16>(v9072)
  t791 = extract<15:8>(v9072)
  t792 = extract<7:0>(v9220)
  t793 = (0x2 * extract<7:0>(v9220))
  t794 = (0x3 * extract<7:0>(v9220))
  t795 = (0x4 * extract<7:0>(v9220))
  t796 = (0x5 * extract<7:0>(v9220))
  t797 = (0x6 * extract<7:0>(v9220))
  t798 = (0x7 * extract<7:0>(v9220))
  t799 = (0x8 * extract<7:0>(v9220))
  t800 = (0x9 * extract<7:0>(v9220))
  t801 = (0xa * extract<7:0>(v9220))
  t802 = (0xb * extract<7:0>(v9220))
  t803 = (0xc * extract<7:0>(v9220))
  t804 = (0xd * extract<7:0>(v9220))
  t805 = (0xe * extract<7:0>(v9220))
  t806 = (0xf * extract<7:0>(v9220))
  t807 = (0x10 * extract<7:0>(v9220))
  t808 = (0x11 * extract<7:0>(v9220))
  t809 = (0x12 * extract<7:0>(v9220))
  t810 = (0x13 * extract<7:0>(v9220))
  t811 = (0x14 * extract<7:0>(v9220))
  t812 = (0x15 * extract<7:0>(v9220))
  t813 = (0x16 * extract<7:0>(v9220))
  t814 = (0x17 * extract<7:0>(v9220))
  t815 = (0x18 * extract<7:0>(v9220))
  t816 = (0x19 * extract<7:0>(v9220))
  t817 = (0x1a * extract<7:0>(v9220))
  t818 = (0x1b * extract<7:0>(v9220))
  t819 = (0x1c * extract<7:0>(v9220))
  t820 = (0x1d * extract<7:0>(v9220))
  t821 = (0x1e * extract<7:0>(v9220))
  t822 = (0x1f * extract<7:0>(v9220))
  t823 = (0x20 * extract<7:0>(v9220))
  t824 = (0x21 * extract<7:0>(v9220))
  t825 = (0x22 * extract<7:0>(v9220))
  t826 = (0x23 * extract<7:0>(v9220))
  t827 = (0x24 * extract<7:0>(v9220))
  t828 = (0x25 * extract<7:0>(v9220))
  t829 = (0x26 * extract<7:0>(v9220))
  t830 = (0x27 * extract<7:0>(v9220))
  t831 = (0x28 * extract<7:0>(v9220))
  t832 = (0x29 * extract<7:0>(v9220))
  t833 = (0x2a * extract<7:0>(v9220))
  t834 = (0x2b * extract<7:0>(v9220))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142625f35: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416d93a4: mov rbp, rsp
    rbp = v2770;

    // 0x1416d93ae: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1416d93b6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1416d93c2: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1416d93e4: mov rsi, rax
    rsi = v2818;

    // 0x1416d93e7: mov rdi, rax
    rdi = v2818;

    // 0x1416d93ea: xor rsi, rdx
    rsi = v2820;

    // 0x1416d93f1: mov rcx, rsi
    rcx = v2833;

    // 0x1416d93f8: mov rax, rsi
    rax = v2833;

    // 0x1416d941a: mov rsi, rdi
    rsi = v2824;

    // 0x1416d941d: mov r11, rdi
    r11 = v2824;

    // 0x1416d9420: xor rsi, rdx
    rsi = v2875;

    // 0x1416d9427: mov rcx, rsi
    rcx = v2888;

    // 0x1416d942e: mov rdi, rsi
    rdi = v2888;

    // 0x1416d9442: mov r8, rdi
    r8 = v2924;

    // 0x1416d945c: mov rax, r11
    rax = v2879;

    // 0x1416d9463: xor rax, rdx
    rax = v2946;

    // 0x1416d946a: mov rcx, rax
    rcx = v2968;

    // 0x1416d9471: mov rdi, rax
    rdi = v2968;

    // 0x1416d947b: mov rcx, r14
    rcx = v2862;

    // 0x1416d9481: mov r13, rcx
    r13 = v2999;

    // 0x1416d949b: mov rbx, r8
    rbx = v2935;

    // 0x1416d94b1: or rcx, rsi
    rcx = v2939;

    // 0x1416d94c8: mov rdi, r11
    rdi = v2879;

    // 0x1416d94cb: xor rdi, rsi
    rdi = v3086;

    // 0x1416d94d2: mov rcx, rdi
    rcx = v3097;

    // 0x1416d94d9: mov r8, rdi
    r8 = v3097;

    // 0x1416d9514: mov rbx, r13
    rbx = v3007;

    // 0x1416d9517: imul rcx, rsi
    rcx = v3186;

    // 0x1416d953e: mov r11, r9
    r11 = v2807;

    // 0x1416d956d: imul rax, rsi
    rax = v3285;

    // 0x1416d958a: mov r15, rcx
    r15 = v3349;

    // 0x1416d958d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1416d959f: mov rsi, rdi
    rsi = v3353;

    // 0x1416d95a2: xor rsi, rdx
    rsi = t1;

    // 0x1416d95a5: imul rsi, rdx
    rsi = t2;

    // 0x1416d95a9: mov rcx, rsi
    rcx = v3366;

    // 0x1416d95ac: shr rcx, 0x3c
    rcx = t3;

    // 0x1416d95b0: mov rax, rsi
    rax = v3366;

    // 0x1416d95b3: shr rax, 0x20
    rax = t4;

    // 0x1416d95b7: shr rax, cl
    rax = t5;

    // 0x1416d95ba: xor rax, rsi
    rax = t6;

    // 0x1416d95bd: imul rax, rdx
    rax = t7;

    // 0x1416d95cb: mov rsi, rdi
    rsi = v3353;

    // 0x1416d95ce: xor rsi, rdx
    rsi = t8;

    // 0x1416d95d1: imul rsi, rdx
    rsi = t9;

    // 0x1416d95d5: mov rcx, rsi
    rcx = v3417;

    // 0x1416d95d8: shr rcx, 0x3c
    rcx = t10;

    // 0x1416d95dc: mov r8, rsi
    r8 = v3417;

    // 0x1416d95df: shr r8, 0x20
    r8 = t11;

    // 0x1416d95e3: shr r8, cl
    r8 = t12;

    // 0x1416d95e6: xor r8, rsi
    r8 = t13;

    // 0x1416d95e9: imul r8, rdx
    r8 = t14;

    // 0x1416d95ed: mov ecx, edi
    rcx = t15;

    // 0x1416d95ef: shr ecx, 0x1f
    rcx = t16;

    // 0x1416d95f6: xor rax, r8
    rax = t17;

    // 0x1416d9605: xor rcx, rax
    rcx = t18;

    // 0x1416d960c: setne dl
    rdx = t19;

    // 0x1416d961d: mov rdx, rdi
    rdx = v3353;

    // 0x1416d9627: xor rdx, rax
    rdx = t20;

    // 0x1416d962a: imul rdx, rax
    rdx = t21;

    // 0x1416d962e: mov rcx, rdx
    rcx = v3548;

    // 0x1416d9631: shr rcx, 0x3c
    rcx = t22;

    // 0x1416d9635: mov rsi, rdx
    rsi = v3548;

    // 0x1416d9638: shr rsi, 0x20
    rsi = t23;

    // 0x1416d963c: shr rsi, cl
    rsi = t24;

    // 0x1416d963f: xor rsi, rdx
    rsi = t25;

    // 0x1416d9642: imul rsi, rax
    rsi = t26;

    // 0x1416d9646: xor rsi, r8
    rsi = t27;

    // 0x1416d965c: xor rax, rsi
    rax = t28;

    // 0x1416d9663: setne cl
    rcx = t29;

    // 0x1416d9674: mov rdx, rdi
    rdx = v3353;

    // 0x1416d9677: xor rdx, rax
    rdx = t30;

    // 0x1416d967a: imul rdx, rax
    rdx = t31;

    // 0x1416d967e: mov rcx, rdx
    rcx = v3657;

    // 0x1416d9681: shr rcx, 0x3c
    rcx = t32;

    // 0x1416d9685: mov rsi, rdx
    rsi = v3657;

    // 0x1416d9688: shr rsi, 0x20
    rsi = t33;

    // 0x1416d968c: shr rsi, cl
    rsi = t34;

    // 0x1416d968f: xor rsi, rdx
    rsi = t35;

    // 0x1416d9692: imul rsi, rax
    rsi = t36;

    // 0x1416d9696: xor rsi, r8
    rsi = t37;

    // 0x1416d96aa: sete cl
    rcx = t38;

    // 0x1416d96b1: setne dl
    rdx = t39;

    // 0x1416d96c2: mov r8, qword ptr [rbp - 0x48]
    r8 = v2794;

    // 0x1416d96c6: mov rdx, r8
    rdx = v3756;

    // 0x1416d96c9: xor rdx, rax
    rdx = v3754;

    // 0x1416d96d0: mov rcx, rdx
    rcx = v3767;

    // 0x1416d96d7: mov r9, rdx
    r9 = v3767;

    // 0x1416d96eb: mov rdi, r8
    rdi = v3756;

    // 0x1416d96ee: mov r10, r8
    r10 = v3756;

    // 0x1416d96f1: xor rdi, rsi
    rdi = v3796;

    // 0x1416d96f8: mov rcx, rdi
    rcx = v3809;

    // 0x1416d96ff: mov r8, rdi
    r8 = v3809;

    // 0x1416d9731: mov rsi, r10
    rsi = v3800;

    // 0x1416d9734: xor rsi, rdx
    rsi = v3876;

    // 0x1416d973b: mov rcx, rsi
    rcx = v3887;

    // 0x1416d9742: mov rdi, rsi
    rdi = v3887;

    // 0x1416d9783: mov rsi, r10
    rsi = v3800;

    // 0x1416d9786: xor rsi, rdx
    rsi = v3976;

    // 0x1416d978d: mov rcx, rsi
    rcx = v3987;

    // 0x1416d9794: mov rdi, rsi
    rdi = v3987;

    // 0x1416d97a8: mov rdx, r15
    rdx = v3351;

    // 0x1416d97cc: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1416d97eb: mov rax, r14
    rax = v4090;

    // 0x1416d9854: mov r15, r11
    r15 = v3230;

    // 0x1416d9883: mov rax, rbx
    rax = v3188;

    // 0x1416d989d: mov rax, qword ptr [rbp - 0x38]
    rax = v3461;

    // 0x1416d98a1: imul rcx, rax
    rcx = t40;

    // 0x1416d98ac: imul r10, rax
    r10 = t41;

    // 0x1416d98b0: imul rbx, rax
    rbx = t42;

    // 0x1416d98b4: and al, dl
    rax = t43;

    // 0x1416d98b6: mov r15, rdx
    r15 = v4034;

    // 0x1416d98c4: movzx edx, al
    rdx = t44;

    // 0x1416d98ce: or rdx, rcx
    rdx = t45;

    // 0x1416d98d5: or r13, rdx
    r13 = v4344;

    // 0x1416d98d8: or r13, qword ptr [rbp - 0x68]
    r13 = t46;

    // 0x1416d98dc: or r13, qword ptr [rbp - 0x40]
    r13 = t47;

    // 0x1416d98e0: or r13, qword ptr [rbp - 0x20]
    r13 = t48;

    // 0x1416d98e4: or r13, qword ptr [rbp - 0x78]
    r13 = v4383;

    // 0x1416d98f2: imul rax, r13
    rax = t49;

    // 0x1416d9900: add rcx, rax
    rcx = t50;

    // 0x1416d990d: imul rax, r13
    rax = t51;

    // 0x1416d9911: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2673;

    // 0x1416d9918: imul rcx, qword ptr [r13 + 0x100]
    rcx = t52;

    // 0x1416d9931: add rcx, rax
    rcx = t53;

    // 0x1416d9934: imul rcx, qword ptr [r13 + 0x150]
    rcx = t54;

    // 0x1416d9943: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1416d994b: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x1416d9953: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x1416d9963: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x1416d996e: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1416d997c: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1416d998a: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x1416d9995: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x1416d99a3: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x1416d99bb: mov rcx, qword ptr [rbp - 8]
    rcx = v3313;

    // 0x1416d99ca: mov r13, qword ptr [rbp - 0x70]
    r13 = v3168;

    // 0x1416d99ce: imul r11, r13
    r11 = v4220;

    // 0x1416d99d2: mov rax, qword ptr [rbp - 0xf8]
    rax = v4077;

    // 0x1416d99e6: mov rdx, rcx
    rdx = v4618;

    // 0x1416d99ef: mov rcx, rax
    rcx = v4614;

    // 0x1416d99f5: mov r11, qword ptr [rbp - 0x110]
    r11 = v3232;

    // 0x1416d99fc: imul rsi, r11
    rsi = v4636;

    // 0x1416d9a18: imul r12, r13
    r12 = v4222;

    // 0x1416d9a29: add r9, qword ptr [rbp - 0x98]
    r9 = t55;

    // 0x1416d9a30: imul rdi, r11
    rdi = v4703;

    // 0x1416d9a34: sub r9, rdi
    r9 = t56;

    // 0x1416d9a41: add rax, r9
    rax = t57;

    // 0x1416d9a44: mov rsi, rcx
    rsi = v4652;

    // 0x1416d9a4d: mov rdi, r15
    rdi = v4314;

    // 0x1416d9a50: imul rax, r15
    rax = v4749;

    // 0x1416d9a54: add r12, rax
    r12 = t58;

    // 0x1416d9a68: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3230;

    // 0x1416d9a72: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3258;

    // 0x1416d9a89: mov rcx, rsi
    rcx = v4757;

    // 0x1416d9a8c: mov r8, rsi
    r8 = v4757;

    // 0x1416d9a8f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2792;

    // 0x1416d9aa0: add rcx, r10
    rcx = t59;

    // 0x1416d9aa3: imul rax, r11
    rax = v4823;

    // 0x1416d9aa7: sub rcx, rax
    rcx = t60;

    // 0x1416d9ab4: add rsi, rcx
    rsi = t61;

    // 0x1416d9abd: imul rsi, rdi
    rsi = v4883;

    // 0x1416d9ac1: mov r10, rdi
    r10 = v4775;

    // 0x1416d9ac4: add r15, rsi
    r15 = t62;

    // 0x1416d9ad4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3188;

    // 0x1416d9aeb: imul rax, r13
    rax = v4942;

    // 0x1416d9b13: add r14, rbx
    r14 = t63;

    // 0x1416d9b16: imul rdi, r11
    rdi = v4975;

    // 0x1416d9b1a: sub r14, rdi
    r14 = t64;

    // 0x1416d9b27: add rcx, r14
    rcx = t65;

    // 0x1416d9b33: imul rcx, r10
    rcx = v5013;

    // 0x1416d9b37: add r9, rcx
    r9 = t66;

    // 0x1416d9b5b: mov rdi, rdx
    rdi = v4802;

    // 0x1416d9b6e: imul rsi, r11
    rsi = v5098;

    // 0x1416d9b72: mov rdx, r11
    rdx = v4662;

    // 0x1416d9b82: mov r14, rdi
    r14 = v5086;

    // 0x1416d9b98: imul rdi, r10
    rdi = v5141;

    // 0x1416d9bc3: mov r10, qword ptr [rbp - 8]
    r10 = v4678;

    // 0x1416d9bc7: mov rdi, r10
    rdi = v5200;

    // 0x1416d9bca: xor rdi, rsi
    rdi = v5198;

    // 0x1416d9bd1: mov rcx, rdi
    rcx = v5211;

    // 0x1416d9bd8: mov rax, rdi
    rax = v5211;

    // 0x1416d9bec: mov r9, r10
    r9 = v5200;

    // 0x1416d9bef: mov rbx, r10
    rbx = v5200;

    // 0x1416d9bf2: xor r9, r8
    r9 = v5240;

    // 0x1416d9bf9: mov rcx, r9
    rcx = v5253;

    // 0x1416d9c00: mov r10, r9
    r10 = v5253;

    // 0x1416d9c22: mov rdi, rbx
    rdi = v5244;

    // 0x1416d9c25: xor rdi, rsi
    rdi = v5304;

    // 0x1416d9c2c: mov rcx, rdi
    rcx = v5315;

    // 0x1416d9c33: mov r8, rdi
    r8 = v5315;

    // 0x1416d9c51: mov rdi, rbx
    rdi = v5244;

    // 0x1416d9c54: xor rdi, rsi
    rdi = v5362;

    // 0x1416d9c5b: mov rcx, rdi
    rcx = v5373;

    // 0x1416d9c62: mov r9, rdi
    r9 = v5373;

    // 0x1416d9cba: mov r9, rbx
    r9 = v5244;

    // 0x1416d9cbd: xor r9, r8
    r9 = v5482;

    // 0x1416d9cc4: mov rcx, r9
    rcx = v5493;

    // 0x1416d9ccb: mov r10, r9
    r10 = v5493;

    // 0x1416d9cfd: mov r10, qword ptr [rbp - 0x10]
    r10 = v2879;

    // 0x1416d9d01: xor r10, rax
    r10 = v5559;

    // 0x1416d9d08: mov rcx, r10
    rcx = v5570;

    // 0x1416d9d0f: mov r9, r10
    r9 = v5570;

    // 0x1416d9d39: mov rcx, r9
    rcx = v5628;

    // 0x1416d9d3c: sub rcx, rsi
    rcx = v5650;

    // 0x1416d9d4c: mov r11, qword ptr [rbp - 0x70]
    r11 = v3168;

    // 0x1416d9d50: imul rax, r11
    rax = v5662;

    // 0x1416d9d54: add rax, rsi
    rax = v5672;

    // 0x1416d9d6d: imul rsi, rcx
    rsi = v5706;

    // 0x1416d9d71: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3615;

    // 0x1416d9d75: or rcx, qword ptr [rbp - 0x60]
    rcx = t67;

    // 0x1416d9d83: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4781;

    // 0x1416d9da4: sete cl
    rcx = t68;

    // 0x1416d9da7: and dl, cl
    rdx = t69;

    // 0x1416d9da9: mov r9, rdx
    r9 = v5761;

    // 0x1416d9db6: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3353;

    // 0x1416d9dbd: xor rdi, rdx
    rdi = t70;

    // 0x1416d9dc0: imul rdi, rdx
    rdi = t71;

    // 0x1416d9dc4: mov rcx, rdi
    rcx = v5781;

    // 0x1416d9dc7: shr rcx, 0x3c
    rcx = t72;

    // 0x1416d9dcb: mov r8, rdi
    r8 = v5781;

    // 0x1416d9dce: shr r8, 0x20
    r8 = t73;

    // 0x1416d9dd2: shr r8, cl
    r8 = t74;

    // 0x1416d9dd5: movzx ecx, r9b
    rcx = t75;

    // 0x1416d9dd9: mov r10, qword ptr [rbp - 0x50]
    r10 = v3728;

    // 0x1416d9ddd: and r10d, ecx
    r10 = t76;

    // 0x1416d9de4: xor r8, rdi
    r8 = t77;

    // 0x1416d9de7: imul r8, rdx
    r8 = t78;

    // 0x1416d9deb: xor r8, qword ptr [rbp - 0xa8]
    r8 = t79;

    // 0x1416d9df9: mov rdx, r8
    rdx = v5846;

    // 0x1416d9dfc: sub rdx, rax
    rdx = t80;

    // 0x1416d9dff: sub rdx, rsi
    rdx = t81;

    // 0x1416d9e0c: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x1416d9e10: xor r9, r8
    r9 = v5882;

    // 0x1416d9e17: mov rcx, r9
    rcx = v5893;

    // 0x1416d9e1e: mov rdi, r9
    rdi = v5893;

    // 0x1416d9e32: add rcx, rdx
    rcx = t82;

    // 0x1416d9e43: imul rcx, r10
    rcx = t83;

    // 0x1416d9e4d: lea rdx, [rsi + rcx]
    rdx = t84;

    // 0x1416d9e51: sub rdi, rcx
    rdi = t85;

    // 0x1416d9e54: lea rcx, [rdx + rax]
    rcx = t86;

    // 0x1416d9e62: sub rsi, rcx
    rsi = t87;

    // 0x1416d9e65: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4316;

    // 0x1416d9e6c: imul rsi, r12
    rsi = v5984;

    // 0x1416d9e70: sub rdi, rsi
    rdi = t88;

    // 0x1416d9e7d: add r8, rdi
    r8 = t89;

    // 0x1416d9e80: mov r13, qword ptr [rbp - 0x78]
    r13 = v4059;

    // 0x1416d9e88: add rcx, rsi
    rcx = t90;

    // 0x1416d9e8b: add rcx, r8
    rcx = v6022;

    // 0x1416d9e98: sub rdi, rcx
    rdi = t91;

    // 0x1416d9e9f: add rax, rdx
    rax = t92;

    // 0x1416d9ea2: add rax, rsi
    rax = t93;

    // 0x1416d9ea5: add rax, r8
    rax = v6064;

    // 0x1416d9eb2: add rcx, rax
    rcx = t94;

    // 0x1416d9eb5: mov rdx, rcx
    rdx = v6082;

    // 0x1416d9ec1: mov rax, rbx
    rax = v5244;

    // 0x1416d9ec7: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4331;

    // 0x1416d9ece: imul rdi, rbx
    rdi = t95;

    // 0x1416d9ed2: add rdx, rdi
    rdx = t96;

    // 0x1416d9ee3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4474;

    // 0x1416d9ee7: imul r10, rdx
    r10 = t97;

    // 0x1416d9eeb: sub rdx, rax
    rdx = v6145;

    // 0x1416d9eee: mov rsi, rdx
    rsi = v6151;

    // 0x1416d9ef1: mov r15, r11
    r15 = v5670;

    // 0x1416d9ef4: imul rsi, r11
    rsi = v6159;

    // 0x1416d9ef8: add rax, rsi
    rax = v6163;

    // 0x1416d9f05: mov r9, r14
    r9 = v5121;

    // 0x1416d9f0b: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x1416d9f12: mov rdi, r11
    rdi = v6188;

    // 0x1416d9f15: sub rdi, rax
    rdi = t98;

    // 0x1416d9f22: add rdi, rcx
    rdi = t99;

    // 0x1416d9f25: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6208;

    // 0x1416d9f38: sub rcx, rax
    rcx = t100;

    // 0x1416d9f3b: sub rcx, rdi
    rcx = t101;

    // 0x1416d9f48: add r8, rcx
    r8 = t102;

    // 0x1416d9f54: mov r9, qword ptr [rbp - 0x28]
    r9 = v5731;

    // 0x1416d9f5b: add rsi, rdi
    rsi = t103;

    // 0x1416d9f5e: sub rdx, rsi
    rdx = t104;

    // 0x1416d9f61: sub r9, rax
    r9 = t105;

    // 0x1416d9f64: sub r10, rax
    r10 = t106;

    // 0x1416d9f67: add rax, rdi
    rax = t107;

    // 0x1416d9f6a: sub r9, rdi
    r9 = t108;

    // 0x1416d9f6d: sub r10, rdi
    r10 = t109;

    // 0x1416d9f70: imul r8, qword ptr [rbp - 0x50]
    r8 = t110;

    // 0x1416d9f75: add rax, r8
    rax = t111;

    // 0x1416d9f78: sub r9, r8
    r9 = t112;

    // 0x1416d9f7b: sub rdx, r8
    rdx = t113;

    // 0x1416d9f7e: sub r10, r8
    r10 = t114;

    // 0x1416d9f81: imul r9, r12
    r9 = v6346;

    // 0x1416d9f85: mov r14, r12
    r14 = v5992;

    // 0x1416d9f88: add rax, r9
    rax = t115;

    // 0x1416d9f8b: sub rdx, r9
    rdx = t116;

    // 0x1416d9f8e: sub r10, r9
    r10 = t117;

    // 0x1416d9f91: mov r9, r13
    r9 = v6016;

    // 0x1416d9f98: add rax, rdx
    rax = v6376;

    // 0x1416d9f9b: sub r10, rdx
    r10 = v6392;

    // 0x1416d9f9e: imul r10, rbx
    r10 = t118;

    // 0x1416d9fa2: mov r12, rbx
    r12 = v6118;

    // 0x1416d9fa5: add r10, rax
    r10 = t119;

    // 0x1416d9fb9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x1416d9fd5: mov rax, rsi
    rax = v6475;

    // 0x1416d9fdb: mov rdi, rax
    rdi = v6486;

    // 0x1416d9ff2: mov rax, rcx
    rax = v6451;

    // 0x1416d9ffa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4487;

    // 0x1416d9ffe: mov r13, qword ptr [rbp - 0x58]
    r13 = v5746;

    // 0x1416da002: sub rcx, r13
    rcx = v6522;

    // 0x1416da005: imul r15, rcx
    r15 = v6526;

    // 0x1416da009: mov r10, rcx
    r10 = v6526;

    // 0x1416da00c: add rax, rdi
    rax = v6491;

    // 0x1416da01f: add rcx, rax
    rcx = v6565;

    // 0x1416da022: add rdi, rdi
    rdi = v6558;

    // 0x1416da025: mov r8, rcx
    r8 = v6567;

    // 0x1416da028: sub rcx, rdi
    rcx = v6567;

    // 0x1416da02e: mov rdi, rax
    rdi = v6540;

    // 0x1416da041: mov rdx, rax
    rdx = v6540;

    // 0x1416da083: lea rcx, [r15 + r13]
    rcx = v6534;

    // 0x1416da087: sub rdi, rcx
    rdi = t120;

    // 0x1416da08a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5686;

    // 0x1416da08e: imul rdi, rbx
    rdi = v6733;

    // 0x1416da092: sub rax, rcx
    rax = t121;

    // 0x1416da095: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4565;

    // 0x1416da09c: sub rdx, rcx
    rdx = t122;

    // 0x1416da09f: add rcx, rdi
    rcx = t123;

    // 0x1416da0a2: sub rax, rdi
    rax = t124;

    // 0x1416da0a5: sub rdx, rdi
    rdx = t125;

    // 0x1416da0a8: add rdi, r15
    rdi = t126;

    // 0x1416da0ab: mov rsi, r10
    rsi = v6538;

    // 0x1416da0ae: sub rsi, rdi
    rsi = t127;

    // 0x1416da0b1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5817;

    // 0x1416da0b5: imul rax, rdi
    rax = t128;

    // 0x1416da0b9: add rcx, rax
    rcx = t129;

    // 0x1416da0bc: sub rdx, rax
    rdx = t130;

    // 0x1416da0bf: sub rsi, rax
    rsi = t131;

    // 0x1416da0c2: imul rdx, r14
    rdx = v6821;

    // 0x1416da0c6: add rcx, rdx
    rcx = t132;

    // 0x1416da0c9: sub rsi, rdx
    rsi = t133;

    // 0x1416da0cc: mov rdx, r9
    rdx = v6400;

    // 0x1416da0cf: mov rax, r9
    rax = v6400;

    // 0x1416da0d2: or rax, r12
    rax = v6426;

    // 0x1416da0d9: imul rsi, rax
    rsi = t134;

    // 0x1416da0dd: add rsi, rcx
    rsi = t135;

    // 0x1416da0e4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4513;

    // 0x1416da0eb: sub r11, rsi
    r11 = t136;

    // 0x1416da0f8: add r11, rax
    r11 = t137;

    // 0x1416da10a: imul r11, rbx
    r11 = v6914;

    // 0x1416da10e: sub rax, rsi
    rax = t138;

    // 0x1416da111: sub rax, r11
    rax = t139;

    // 0x1416da11e: add r10, rax
    r10 = t140;

    // 0x1416da121: imul r10, rdi
    r10 = t141;

    // 0x1416da125: add r10, r11
    r10 = t142;

    // 0x1416da128: mov r15, rdi
    r15 = v6807;

    // 0x1416da12b: or r15, rbx
    r15 = t143;

    // 0x1416da12e: mov rcx, r15
    rcx = v6972;

    // 0x1416da131: mov rax, qword ptr [rbp - 0x30]
    rax = v4344;

    // 0x1416da135: or rcx, rax
    rcx = t144;

    // 0x1416da138: mov rdi, rcx
    rdi = v6983;

    // 0x1416da13f: add rsi, r10
    rsi = t145;

    // 0x1416da142: or rax, rdx
    rax = v6981;

    // 0x1416da149: neg r10
    r10 = t146;

    // 0x1416da14c: imul r10, rax
    r10 = t147;

    // 0x1416da150: add r10, rsi
    r10 = t148;

    // 0x1416da15a: mov rbx, qword ptr [rbp - 8]
    rbx = v4678;

    // 0x1416da160: mov r11, qword ptr [rbp - 0x38]
    r11 = v4552;

    // 0x1416da164: or eax, r11d
    rax = t149;

    // 0x1416da167: lea r14d, [rbx + r11]
    r14 = t150;

    // 0x1416da16b: mov edx, r14d
    rdx = t150;

    // 0x1416da171: mov rax, qword ptr [rbp - 0x40]
    rax = v4500;

    // 0x1416da175: sub rax, r13
    rax = v7087;

    // 0x1416da178: mov r8, rdi
    r8 = v6990;

    // 0x1416da17b: or r8, r9
    r8 = v7097;

    // 0x1416da182: imul rax, r8
    rax = t151;

    // 0x1416da186: add rax, r13
    rax = v7117;

    // 0x1416da198: and edx, r13d
    rdx = t152;

    // 0x1416da19e: mov rax, r11
    rax = v7064;

    // 0x1416da1a1: shr rax, 0x1c
    rax = t153;

    // 0x1416da1a5: mov r9, rbx
    r9 = v7060;

    // 0x1416da1b2: lea r8d, [r9 + rax]
    r8 = t154;

    // 0x1416da1b6: or r9d, eax
    r9 = t155;

    // 0x1416da1be: seta r10b
    r10 = t156;

    // 0x1416da1c8: seta r12b
    r12 = t157;

    // 0x1416da1cc: add r8d, r10d
    r8 = t158;

    // 0x1416da1cf: mov edi, r8d
    rdi = t158;

    // 0x1416da1d2: and edi, r13d
    rdi = t159;

    // 0x1416da1d5: sub r8d, r9d
    r8 = t160;

    // 0x1416da1d8: sub r8d, r12d
    r8 = t161;

    // 0x1416da1db: and r13d, r8d
    r13 = t162;

    // 0x1416da1de: shl r8, 0x1c
    r8 = t163;

    // 0x1416da1e2: or r14, r8
    r14 = v7283;

    // 0x1416da1e5: mov rdx, r11
    rdx = v7064;

    // 0x1416da1e8: shr rdx, 0x38
    rdx = t164;

    // 0x1416da1f2: or sil, dl
    rsi = t165;

    // 0x1416da1f7: seta cl
    rcx = t166;

    // 0x1416da1fa: add eax, r10d
    rax = t167;

    // 0x1416da202: sete al
    rax = t168;

    // 0x1416da205: and r10b, al
    r10 = t169;

    // 0x1416da208: or r10b, cl
    r10 = t170;

    // 0x1416da20e: seta al
    rax = t171;

    // 0x1416da21b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5049;

    // 0x1416da222: mov r8, qword ptr [rbp - 0x98]
    r8 = v5179;

    // 0x1416da22d: add r9d, r12d
    r9 = t172;

    // 0x1416da230: neg r9d
    r9 = t173;

    // 0x1416da23a: sete cl
    rcx = t174;

    // 0x1416da23d: mov rdi, rbx
    rdi = v7306;

    // 0x1416da240: add dil, dl
    rdi = t165;

    // 0x1416da243: add dil, r10b
    rdi = t175;

    // 0x1416da246: and r12b, cl
    r12 = t176;

    // 0x1416da249: or r12b, al
    r12 = t177;

    // 0x1416da24c: add r12b, sil
    r12 = t178;

    // 0x1416da24f: sub dil, r12b
    rdi = t179;

    // 0x1416da25c: and r10, r14
    r10 = t180;

    // 0x1416da25f: movzx eax, dil
    rax = t181;

    // 0x1416da263: shl rax, 0x38
    rax = t182;

    // 0x1416da267: or r10, rax
    r10 = t183;

    // 0x1416da26a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5731;

    // 0x1416da270: mov rcx, r11
    rcx = v7064;

    // 0x1416da273: or eax, ecx
    rax = t184;

    // 0x1416da275: lea r14d, [rdx + r11]
    r14 = t185;

    // 0x1416da279: mov ecx, r14d
    rcx = t185;

    // 0x1416da27c: sub r14d, eax
    r14 = t186;

    // 0x1416da27f: or r15, qword ptr [rbp - 0x70]
    r15 = t187;

    // 0x1416da283: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4539;

    // 0x1416da28a: sub r8, r10
    r8 = t188;

    // 0x1416da28d: imul r15, r8
    r15 = t189;

    // 0x1416da295: add r10, r15
    r10 = t190;

    // 0x1416da29e: mov esi, r11d
    rsi = t191;

    // 0x1416da2a1: and esi, r9d
    rsi = t192;

    // 0x1416da2a4: and ecx, r9d
    rcx = t193;

    // 0x1416da2a7: and r14d, r9d
    r14 = t194;

    // 0x1416da2aa: mov r15, rdx
    r15 = v7493;

    // 0x1416da2b1: mov rax, r11
    rax = v7064;

    // 0x1416da2b4: shr rax, 0x1d
    rax = t195;

    // 0x1416da2b8: mov r11d, eax
    r11 = t196;

    // 0x1416da2bb: and r11d, r9d
    r11 = t197;

    // 0x1416da2be: lea ebx, [rdx + rax]
    rbx = t198;

    // 0x1416da2c1: or eax, edx
    rax = t199;

    // 0x1416da2d2: seta r13b
    r13 = t200;

    // 0x1416da2d6: add ebx, r12d
    rbx = t198;

    // 0x1416da2d9: mov edi, ebx
    rdi = t198;

    // 0x1416da2db: and edi, r9d
    rdi = t201;

    // 0x1416da2e0: sub ebx, r13d
    rbx = t202;

    // 0x1416da2e3: and r9d, ebx
    r9 = t203;

    // 0x1416da2e6: shl rbx, 0x1d
    rbx = t204;

    // 0x1416da2ea: or r14, rbx
    r14 = t205;

    // 0x1416da2f1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4552;

    // 0x1416da2f5: shr rsi, 0x3a
    rsi = t206;

    // 0x1416da2fc: or bl, sil
    rbx = t207;

    // 0x1416da302: seta r11b
    r11 = t208;

    // 0x1416da31b: seta dl
    rdx = t209;

    // 0x1416da31e: add eax, r13d
    rax = t210;

    // 0x1416da321: neg eax
    rax = t211;

    // 0x1416da328: sete al
    rax = t212;

    // 0x1416da32b: add r15b, sil
    r15 = t207;

    // 0x1416da32e: add r15b, r12b
    r15 = t207;

    // 0x1416da331: and r13b, al
    r13 = t213;

    // 0x1416da334: or r13b, dl
    r13 = t214;

    // 0x1416da337: add r13b, bl
    r13 = t215;

    // 0x1416da33a: sub r15b, r13b
    r15 = t216;

    // 0x1416da347: and rax, r14
    rax = t217;

    // 0x1416da34a: movzx ecx, r15b
    rcx = t218;

    // 0x1416da34e: shl rcx, 0x3a
    rcx = t219;

    // 0x1416da352: sub rax, r10
    rax = t220;

    // 0x1416da355: add rax, rcx
    rax = t221;

    // 0x1416da358: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4316;

    // 0x1416da35f: imul rax, r14
    rax = v7898;

    // 0x1416da363: mov rcx, qword ptr [rbp - 8]
    rcx = v7538;

    // 0x1416da367: add rcx, rax
    rcx = t222;

    // 0x1416da36a: sub r8, rcx
    r8 = t223;

    // 0x1416da377: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t224;

    // 0x1416da37f: sub rdx, r10
    rdx = t225;

    // 0x1416da382: lea rcx, [r10 + rax]
    rcx = t226;

    // 0x1416da386: sub rdx, rax
    rdx = t227;

    // 0x1416da389: mov r10, qword ptr [rbp - 0x78]
    r10 = v4059;

    // 0x1416da391: add rcx, r8
    rcx = v7944;

    // 0x1416da394: sub rdx, r8
    rdx = v7946;

    // 0x1416da397: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t228;

    // 0x1416da39f: add rdx, rcx
    rdx = t229;

    // 0x1416da3c3: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3146;

    // 0x1416da3ca: or rsi, qword ptr [rbp - 0x148]
    rsi = v3066;

    // 0x1416da3d1: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1416da3d8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6124;

    // 0x1416da3e0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6428;

    // 0x1416da3ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6883;

    // 0x1416da3f5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7121;

    // 0x1416da3fe: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7041;

    // 0x1416da416: mov rdx, r9
    rdx = v8101;

    // 0x1416da419: mov r15, qword ptr [rbp - 0x10]
    r15 = v5686;

    // 0x1416da41d: or rdx, r15
    rdx = v8105;

    // 0x1416da420: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4552;

    // 0x1416da424: lea rsi, [rax + rbx]
    rsi = t230;

    // 0x1416da428: imul rdx, rsi
    rdx = v8116;

    // 0x1416da436: imul rdi, rbx
    rdi = t231;

    // 0x1416da43a: add rdi, rax
    rdi = t232;

    // 0x1416da43d: sub rdi, rdx
    rdi = t233;

    // 0x1416da440: mov r11, qword ptr [rbp - 0x50]
    r11 = v5817;

    // 0x1416da444: imul rdi, r11
    rdi = t234;

    // 0x1416da448: sub rsi, rdx
    rsi = t235;

    // 0x1416da44b: sub rsi, rdi
    rsi = t236;

    // 0x1416da44e: imul rsi, qword ptr [rbp - 0x30]
    rsi = t237;

    // 0x1416da460: add rdx, r8
    rdx = t238;

    // 0x1416da463: add rdx, rdi
    rdx = t239;

    // 0x1416da466: add rdx, rsi
    rdx = t240;

    // 0x1416da471: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4421;

    // 0x1416da480: add rax, qword ptr [rbp - 0xf0]
    rax = t241;

    // 0x1416da487: or r9, r10
    r9 = v7954;

    // 0x1416da48a: or r9, qword ptr [rbp - 0x80]
    r9 = v6983;

    // 0x1416da48e: imul r9, rax
    r9 = t242;

    // 0x1416da492: add r9, r8
    r9 = t243;

    // 0x1416da49d: mov rax, qword ptr [rbp - 0x128]
    rax = v4446;

    // 0x1416da4ac: mov rsi, rbx
    rsi = v8114;

    // 0x1416da4af: mov rax, qword ptr [rbp - 0x118]
    rax = v4595;

    // 0x1416da4b6: sub rsi, rax
    rsi = v8286;

    // 0x1416da4b9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3168;

    // 0x1416da4bd: imul rsi, rbx
    rsi = v8290;

    // 0x1416da4c1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3353;

    // 0x1416da4c8: sub rcx, rax
    rcx = v8304;

    // 0x1416da4cb: add rax, rsi
    rax = v8300;

    // 0x1416da4ce: sub rcx, rsi
    rcx = t244;

    // 0x1416da4d1: imul rcx, qword ptr [rbp - 0x18]
    rcx = t245;

    // 0x1416da4d6: add rcx, rax
    rcx = t246;

    // 0x1416da4e1: mov r10, qword ptr [rbp - 0x130]
    r10 = v4526;

    // 0x1416da4e8: mov eax, r10d
    rax = t247;

    // 0x1416da4eb: and eax, 0x350c1014
    rax = t248;

    // 0x1416da4f0: add eax, eax
    rax = t249;

    // 0x1416da4fc: lea rcx, [r10 + r8]
    rcx = t250;

    // 0x1416da500: mov rdi, rcx
    rdi = v8377;

    // 0x1416da503: sub rcx, rax
    rcx = t251;

    // 0x1416da506: mov r9, qword ptr [rbp - 0x138]
    r9 = v4578;

    // 0x1416da50d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5731;

    // 0x1416da511: sub r9, rsi
    r9 = v8389;

    // 0x1416da514: mov rax, rbx
    rax = v8298;

    // 0x1416da517: imul rax, r9
    rax = v8393;

    // 0x1416da51b: add rsi, rax
    rsi = v8403;

    // 0x1416da528: and rdi, r13
    rdi = t252;

    // 0x1416da52b: mov rdx, r10
    rdx = v8353;

    // 0x1416da52e: shr rdx, 0x22
    rdx = t253;

    // 0x1416da532: shr r10, 0x21
    r10 = t254;

    // 0x1416da536: and r10d, 0x29228b63
    r10 = t255;

    // 0x1416da540: adc edx, 0
    rdx = t256;

    // 0x1416da543: and rcx, r13
    rcx = t257;

    // 0x1416da549: sbb edx, r10d
    rdx = t258;

    // 0x1416da54c: add edx, 0x149145b1
    rdx = t259;

    // 0x1416da552: shl rdx, 0x22
    rdx = t260;

    // 0x1416da556: or rdx, rcx
    rdx = t261;

    // 0x1416da563: imul rcx, rdx
    rcx = t262;

    // 0x1416da567: sub rdx, rsi
    rdx = t263;

    // 0x1416da56a: imul rdx, r15
    rdx = v8518;

    // 0x1416da56e: sub rcx, rsi
    rcx = t264;

    // 0x1416da571: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5746;

    // 0x1416da575: sub rdi, rsi
    rdi = t265;

    // 0x1416da578: add rsi, rdx
    rsi = t266;

    // 0x1416da57b: sub rcx, rdx
    rcx = t267;

    // 0x1416da57e: sub rdi, rdx
    rdi = t268;

    // 0x1416da581: add rdx, rax
    rdx = t269;

    // 0x1416da584: mov rax, r9
    rax = v8393;

    // 0x1416da587: sub rax, rdx
    rax = t270;

    // 0x1416da58a: imul rcx, r11
    rcx = t271;

    // 0x1416da58e: add rsi, rcx
    rsi = t272;

    // 0x1416da591: mov rdx, rdi
    rdx = v8564;

    // 0x1416da594: sub rdx, rcx
    rdx = t273;

    // 0x1416da597: sub rax, rcx
    rax = t274;

    // 0x1416da59a: imul rdx, r14
    rdx = v8604;

    // 0x1416da59e: add rsi, rdx
    rsi = t275;

    // 0x1416da5a1: sub rax, rdx
    rax = t276;

    // 0x1416da5a4: imul rax, qword ptr [rbp - 0x48]
    rax = t277;

    // 0x1416da5a9: add rax, rsi
    rax = t278;

    // 0x1416da5b4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5438;

    // 0x1416da5bb: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5628;

    // 0x1416da5d2: imul rax, rbx
    rax = v8677;

    // 0x1416da5d9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5846;

    // 0x1416da5e0: sub rdx, rax
    rdx = t279;

    // 0x1416da5ed: add rcx, rdx
    rcx = t280;

    // 0x1416da5f0: imul rcx, r11
    rcx = t281;

    // 0x1416da5f4: mov r10, r11
    r10 = v8144;

    // 0x1416da5f7: add rcx, rax
    rcx = t282;

    // 0x1416da604: sub rax, rcx
    rax = t283;

    // 0x1416da607: add rcx, qword ptr [rbp - 0x68]
    rcx = t284;

    // 0x1416da615: add rdx, rcx
    rdx = t285;

    // 0x1416da618: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4331;

    // 0x1416da61f: imul rax, r11
    rax = t286;

    // 0x1416da623: add rdx, rax
    rdx = t287;

    // 0x1416da638: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5599;

    // 0x1416da65b: add rcx, rdx
    rcx = v8798;

    // 0x1416da65e: imul rcx, rbx
    rcx = v8800;

    // 0x1416da672: imul rsi, r15
    rsi = v8822;

    // 0x1416da686: imul rdi, r10
    rdi = t288;

    // 0x1416da68a: sub rdx, rdi
    rdx = t289;

    // 0x1416da697: add r8, rdx
    r8 = t290;

    // 0x1416da69a: imul r8, r14
    r8 = v8866;

    // 0x1416da69e: sub rdx, r8
    rdx = t291;

    // 0x1416da6ab: add r9, rdx
    r9 = t292;

    // 0x1416da6b3: sub rdx, r9
    rdx = v8878;

    // 0x1416da6c0: add r10, rdx
    r10 = t293;

    // 0x1416da6c3: imul r10, r11
    r10 = t294;

    // 0x1416da6c7: add rax, qword ptr [rbp - 0xf8]
    rax = v4077;

    // 0x1416da6d4: add rax, rdi
    rax = t295;

    // 0x1416da6d7: add rax, r8
    rax = t296;

    // 0x1416da6da: add rax, r9
    rax = v8954;

    // 0x1416da6dd: add rax, r10
    rax = t297;

    // 0x1416da6ea: add rcx, rax
    rcx = t298;

    // 0x1416da6ed: add rcx, qword ptr [rbp - 0x60]
    rcx = t299;

    // 0x1416da6f8: pop rbp
    rbp = v2057;

    // 0x1403d4078: mov rsp, r12
    rsp = v8023;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8038;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8051;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8064;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8077;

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
    r9 = v7980;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8196;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8215;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8254;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8273;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8334;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8644;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9028;

    // 0x14014ff7b: mov rax, rcx
    rax = v9022;

    // 0x14014ff88: mov r10, rsi
    r10 = v9156;

    // 0x14014ff8b: imul r10, r8
    r10 = t300;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9164;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t301;

    // 0x14014ff96: mov rcx, r10
    rcx = v9164;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t302;

    // 0x14014ff9d: shr rbx, cl
    rbx = t303;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9078;

    // 0x14014ffa3: xor rbx, r10
    rbx = t304;

    // 0x14014ffa6: imul rbx, r8
    rbx = t305;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t306;

    // 0x14014ffad: shl rax, 0x30
    rax = t307;

    // 0x14014ffb1: or rax, r9
    rax = t308;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t309;

    // 0x14014ffc9: neg rcx
    rcx = t310;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t311;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t312;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t313;

    // 0x14014fff8: imul rdx, rbx
    rdx = t314;

    // 0x140150003: sub r9, rdx
    r9 = t315;

    // 0x140150006: mov rdx, rax
    rdx = v9220;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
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
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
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
    *(uint8_t*)0x7fff001fee97 = t330;
    *(uint8_t*)0x7fff001fee96 = t331;
    *(uint8_t*)0x7fff001fee95 = t332;
    *(uint8_t*)0x7fff001fee94 = t333;
    *(uint8_t*)0x7fff001fee93 = t334;
    *(uint8_t*)0x7fff001fee92 = t335;
    *(uint8_t*)0x7fff001fee91 = t336;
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
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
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
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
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
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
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
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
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
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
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

    // 0x1403ca48f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142625f46: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142625f57: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416d93a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416d93be: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x1416d945f: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x1416d949e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2935;

    // 0x1416d94b4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3066;

    // 0x1416d94fa: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3146;

    // 0x1416d950c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3168;

    // 0x1416d9528: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x57819e0d276ae045;

    // 0x1416d953b: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x57819e0d276ae046;

    // 0x1416d9545: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3232;

    // 0x1416d9553: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1416d955a: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3258;

    // 0x1416d9574: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3313;

    // 0x1416d9584: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2b4c38c5c6933dde;

    // 0x1416d95ed: mov ecx, edi
    *(bytes<0>*)<sym> = t400;

    // 0x1416d95ef: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t401;

    // 0x1416d95f2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t402;
    *(uint8_t*)0x7fff001fedfe = t403;
    *(uint8_t*)0x7fff001fedfd = t404;
    *(uint8_t*)0x7fff001fedfc = t405;
    *(uint8_t*)0x7fff001fedfb = t406;
    *(uint8_t*)0x7fff001fedfa = t407;
    *(uint8_t*)0x7fff001fedf9 = t408;
    *(uint64_t*)0x7fff001fedf8 = v3461;

    // 0x1416d9608: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t409;
    *(uint8_t*)0x7fff001fedd6 = t410;
    *(uint8_t*)0x7fff001fedd5 = t411;
    *(uint8_t*)0x7fff001fedd4 = t412;
    *(uint8_t*)0x7fff001fedd3 = t413;
    *(uint8_t*)0x7fff001fedd2 = t414;
    *(uint8_t*)0x7fff001fedd1 = t415;
    *(uint64_t*)0x7fff001fedd0 = v3495;

    // 0x1416d960f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3513;

    // 0x1416d9620: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t416;
    *(uint8_t*)0x7fff001fed36 = t417;
    *(uint8_t*)0x7fff001fed35 = t418;
    *(uint8_t*)0x7fff001fed34 = t419;
    *(uint8_t*)0x7fff001fed33 = t420;
    *(uint8_t*)0x7fff001fed32 = t421;
    *(uint8_t*)0x7fff001fed31 = t422;
    *(uint64_t*)0x7fff001fed30 = v3353;

    // 0x1416d9649: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t423;
    *(uint8_t*)0x7fff001fed8e = t424;
    *(uint8_t*)0x7fff001fed8d = t425;
    *(uint8_t*)0x7fff001fed8c = t426;
    *(uint8_t*)0x7fff001fed8b = t427;
    *(uint8_t*)0x7fff001fed8a = t428;
    *(uint8_t*)0x7fff001fed89 = t429;
    *(uint64_t*)0x7fff001fed88 = v3453;

    // 0x1416d965f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t430;
    *(uint8_t*)0x7fff001fedde = t431;
    *(uint8_t*)0x7fff001feddd = t432;
    *(uint8_t*)0x7fff001feddc = t433;
    *(uint8_t*)0x7fff001feddb = t434;
    *(uint8_t*)0x7fff001fedda = t435;
    *(uint8_t*)0x7fff001fedd9 = t436;
    *(uint64_t*)0x7fff001fedd8 = v3615;

    // 0x1416d9666: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3633;

    // 0x1416d96a7: cmp rsi, rax
    *(bytes<0>*)<sym> = t437;

    // 0x1416d96ad: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3728;

    // 0x1416d96b4: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3741;

    // 0x1416d9753: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3845;

    // 0x1416d97b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x92220820735fb117;

    // 0x1416d97c8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4059;

    // 0x1416d97d4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v4077;

    // 0x1416d9825: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4148;

    // 0x1416d9839: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1416d984d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4189;

    // 0x1416d9857: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xd7;
    *(uint8_t*)0x7fff001fed5e = 0xa3;
    *(uint8_t*)0x7fff001fed5d = 0x39;
    *(uint8_t*)0x7fff001fed5c = 0x98;
    *(uint8_t*)0x7fff001fed5b = 0xe0;
    *(uint8_t*)0x7fff001fed5a = 0x46;
    *(uint8_t*)0x7fff001fed59 = 0xc9;
    *(uint64_t*)0x7fff001fed58 = v3230;

    // 0x1416d9886: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3188;

    // 0x1416d98a5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t438;
    *(uint8_t*)0x7fff001fed9e = t439;
    *(uint8_t*)0x7fff001fed9d = t440;
    *(uint8_t*)0x7fff001fed9c = t441;
    *(uint8_t*)0x7fff001fed9b = t442;
    *(uint8_t*)0x7fff001fed9a = t443;
    *(uint8_t*)0x7fff001fed99 = t444;
    *(uint64_t*)0x7fff001fed98 = v4284;

    // 0x1416d98bd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4316;

    // 0x1416d98c4: movzx edx, al
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x1416d98c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t447;
    *(uint8_t*)0x7fff001fed6e = t448;
    *(uint8_t*)0x7fff001fed6d = t449;
    *(uint8_t*)0x7fff001fed6c = t450;
    *(uint8_t*)0x7fff001fed6b = t451;
    *(uint8_t*)0x7fff001fed6a = t452;
    *(uint8_t*)0x7fff001fed69 = t453;
    *(uint64_t*)0x7fff001fed68 = v4331;

    // 0x1416d98d1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t454;
    *(uint8_t*)0x7fff001fee06 = t455;
    *(uint8_t*)0x7fff001fee05 = t456;
    *(uint8_t*)0x7fff001fee04 = t457;
    *(uint8_t*)0x7fff001fee03 = t458;
    *(uint8_t*)0x7fff001fee02 = t459;
    *(uint8_t*)0x7fff001fee01 = t460;
    *(uint64_t*)0x7fff001fee00 = v4344;

    // 0x1416d9920: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t461;
    *(uint8_t*)0x7fff001fed16 = t462;
    *(uint8_t*)0x7fff001fed15 = t463;
    *(uint8_t*)0x7fff001fed14 = t464;
    *(uint8_t*)0x7fff001fed13 = t465;
    *(uint8_t*)0x7fff001fed12 = t466;
    *(uint8_t*)0x7fff001fed11 = t467;
    *(uint64_t*)0x7fff001fed10 = v4421;

    // 0x1416d993c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t468;
    *(uint8_t*)0x7fff001fed0e = t469;
    *(uint8_t*)0x7fff001fed0d = t470;
    *(uint8_t*)0x7fff001fed0c = t471;
    *(uint8_t*)0x7fff001fed0b = t472;
    *(uint8_t*)0x7fff001fed0a = t473;
    *(uint8_t*)0x7fff001fed09 = t474;
    *(uint64_t*)0x7fff001fed08 = v4446;

    // 0x1416d9947: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xed;
    *(uint8_t*)0x7fff001fedce = 0xf8;
    *(uint8_t*)0x7fff001fedcd = 0xa4;
    *(uint8_t*)0x7fff001fedcc = 0x20;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xc4;
    *(uint8_t*)0x7fff001fedc9 = 0xad;
    *(uint64_t*)0x7fff001fedc8 = v4461;

    // 0x1416d994f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t475;
    *(uint8_t*)0x7fff001fedb6 = t476;
    *(uint8_t*)0x7fff001fedb5 = t477;
    *(uint8_t*)0x7fff001fedb4 = t478;
    *(uint8_t*)0x7fff001fedb3 = t479;
    *(uint8_t*)0x7fff001fedb2 = t480;
    *(uint8_t*)0x7fff001fedb1 = t481;
    *(uint64_t*)0x7fff001fedb0 = v4474;

    // 0x1416d9957: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t482;
    *(uint8_t*)0x7fff001fee16 = t483;
    *(uint8_t*)0x7fff001fee15 = t484;
    *(uint8_t*)0x7fff001fee14 = t485;
    *(uint8_t*)0x7fff001fee13 = t486;
    *(uint8_t*)0x7fff001fee12 = t487;
    *(uint8_t*)0x7fff001fee11 = t488;
    *(uint64_t*)0x7fff001fee10 = v4487;

    // 0x1416d995f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4500;

    // 0x1416d9967: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t489;
    *(uint8_t*)0x7fff001feda6 = t490;
    *(uint8_t*)0x7fff001feda5 = t491;
    *(uint8_t*)0x7fff001feda4 = t492;
    *(uint8_t*)0x7fff001feda3 = t493;
    *(uint8_t*)0x7fff001feda2 = t494;
    *(uint8_t*)0x7fff001feda1 = t495;
    *(uint64_t*)0x7fff001feda0 = v4513;

    // 0x1416d9975: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t496;
    *(uint8_t*)0x7fff001fed06 = t497;
    *(uint8_t*)0x7fff001fed05 = t498;
    *(uint8_t*)0x7fff001fed04 = t499;
    *(uint8_t*)0x7fff001fed03 = t500;
    *(uint8_t*)0x7fff001fed02 = t501;
    *(uint8_t*)0x7fff001fed01 = t502;
    *(uint64_t*)0x7fff001fed00 = v4526;

    // 0x1416d9983: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t503;
    *(uint8_t*)0x7fff001fed56 = t504;
    *(uint8_t*)0x7fff001fed55 = t505;
    *(uint8_t*)0x7fff001fed54 = t506;
    *(uint8_t*)0x7fff001fed53 = t507;
    *(uint8_t*)0x7fff001fed52 = t508;
    *(uint8_t*)0x7fff001fed51 = t509;
    *(uint64_t*)0x7fff001fed50 = v4539;

    // 0x1416d9991: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t510;
    *(uint8_t*)0x7fff001fedfe = t511;
    *(uint8_t*)0x7fff001fedfd = t512;
    *(uint8_t*)0x7fff001fedfc = t513;
    *(uint8_t*)0x7fff001fedfb = t514;
    *(uint8_t*)0x7fff001fedfa = t515;
    *(uint8_t*)0x7fff001fedf9 = t516;
    *(uint64_t*)0x7fff001fedf8 = v4552;

    // 0x1416d999c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t517;
    *(uint8_t*)0x7fff001fed46 = t518;
    *(uint8_t*)0x7fff001fed45 = t519;
    *(uint8_t*)0x7fff001fed44 = t520;
    *(uint8_t*)0x7fff001fed43 = t521;
    *(uint8_t*)0x7fff001fed42 = t522;
    *(uint8_t*)0x7fff001fed41 = t523;
    *(uint64_t*)0x7fff001fed40 = v4565;

    // 0x1416d99aa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t524;
    *(uint8_t*)0x7fff001fecfe = t525;
    *(uint8_t*)0x7fff001fecfd = t526;
    *(uint8_t*)0x7fff001fecfc = t527;
    *(uint8_t*)0x7fff001fecfb = t528;
    *(uint8_t*)0x7fff001fecfa = t529;
    *(uint8_t*)0x7fff001fecf9 = t530;
    *(uint64_t*)0x7fff001fecf8 = v4578;

    // 0x1416d99c3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4595;

    // 0x1416d9a11: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4678;

    // 0x1416d9a57: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t531;
    *(uint8_t*)0x7fff001fed2e = t532;
    *(uint8_t*)0x7fff001fed2d = t533;
    *(uint8_t*)0x7fff001fed2c = t534;
    *(uint8_t*)0x7fff001fed2b = t535;
    *(uint8_t*)0x7fff001fed2a = t536;
    *(uint8_t*)0x7fff001fed29 = t537;
    *(uint64_t*)0x7fff001fed28 = v4781;

    // 0x1416d9b3a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t538;
    *(uint8_t*)0x7fff001fed96 = t539;
    *(uint8_t*)0x7fff001fed95 = t540;
    *(uint8_t*)0x7fff001fed94 = t541;
    *(uint8_t*)0x7fff001fed93 = t542;
    *(uint8_t*)0x7fff001fed92 = t543;
    *(uint8_t*)0x7fff001fed91 = t544;
    *(uint64_t*)0x7fff001fed90 = v5049;

    // 0x1416d9bb2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x14;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint64_t*)0x7fff001fed98 = v5179;

    // 0x1416d9c93: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x8b;
    *(uint8_t*)0x7fff001fed76 = 0x46;
    *(uint8_t*)0x7fff001fed75 = 0x23;
    *(uint8_t*)0x7fff001fed74 = 0x49;
    *(uint8_t*)0x7fff001fed73 = 0x1d;
    *(uint8_t*)0x7fff001fed72 = 0x52;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v5438;

    // 0x1416d9cec: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb565b2eac9bd5501;

    // 0x1416d9d1c: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5599;

    // 0x1416d9d2e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xda;
    *(uint8_t*)0x7fff001fed86 = 0xd0;
    *(uint8_t*)0x7fff001fed85 = 0x15;
    *(uint8_t*)0x7fff001fed84 = 0x93;
    *(uint8_t*)0x7fff001fed83 = 0x15;
    *(uint8_t*)0x7fff001fed82 = 0xb5;
    *(uint8_t*)0x7fff001fed81 = 0xd7;
    *(uint64_t*)0x7fff001fed80 = v5628;

    // 0x1416d9d5c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5686;

    // 0x1416d9d8e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5731;

    // 0x1416d9da0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5746;

    // 0x1416d9dd5: movzx ecx, r9b
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x1416d9ddd: and r10d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x1416d9de0: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t548;
    *(uint8_t*)0x7fff001fede6 = t549;
    *(uint8_t*)0x7fff001fede5 = t550;
    *(uint8_t*)0x7fff001fede4 = t551;
    *(uint8_t*)0x7fff001fede3 = t552;
    *(uint8_t*)0x7fff001fede2 = t553;
    *(uint8_t*)0x7fff001fede1 = t554;
    *(uint64_t*)0x7fff001fede0 = v5817;

    // 0x1416d9df2: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t555;
    *(uint8_t*)0x7fff001fed8e = t556;
    *(uint8_t*)0x7fff001fed8d = t557;
    *(uint8_t*)0x7fff001fed8c = t558;
    *(uint8_t*)0x7fff001fed8b = t559;
    *(uint8_t*)0x7fff001fed8a = t560;
    *(uint8_t*)0x7fff001fed89 = t561;
    *(uint64_t*)0x7fff001fed88 = v5846;

    // 0x1416d9ed5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t562;
    *(uint8_t*)0x7fff001fedd6 = t563;
    *(uint8_t*)0x7fff001fedd5 = t564;
    *(uint8_t*)0x7fff001fedd4 = t565;
    *(uint8_t*)0x7fff001fedd3 = t566;
    *(uint8_t*)0x7fff001fedd2 = t567;
    *(uint8_t*)0x7fff001fedd1 = t568;
    *(uint64_t*)0x7fff001fedd0 = v6124;

    // 0x1416d9fa8: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t569;
    *(uint8_t*)0x7fff001fedae = t570;
    *(uint8_t*)0x7fff001fedad = t571;
    *(uint8_t*)0x7fff001fedac = t572;
    *(uint8_t*)0x7fff001fedab = t573;
    *(uint8_t*)0x7fff001fedaa = t574;
    *(uint8_t*)0x7fff001feda9 = t575;
    *(uint64_t*)0x7fff001feda8 = v6428;

    // 0x1416da058: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da060: cmp r8, rdx
    *(bytes<0>*)<sym> = v6627;

    // 0x1416da0d5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t576;
    *(uint8_t*)0x7fff001fedee = t577;
    *(uint8_t*)0x7fff001feded = t578;
    *(uint8_t*)0x7fff001fedec = t579;
    *(uint8_t*)0x7fff001fedeb = t451;
    *(uint8_t*)0x7fff001fedea = t452;
    *(uint8_t*)0x7fff001fede9 = t453;
    *(uint64_t*)0x7fff001fede8 = v6861;

    // 0x1416da0e0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t580;
    *(uint8_t*)0x7fff001fee16 = t581;
    *(uint8_t*)0x7fff001fee15 = t582;
    *(uint8_t*)0x7fff001fee14 = t583;
    *(uint8_t*)0x7fff001fee13 = t584;
    *(uint8_t*)0x7fff001fee12 = t585;
    *(uint8_t*)0x7fff001fee11 = t586;
    *(uint64_t*)0x7fff001fee10 = v6883;

    // 0x1416da13b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t587;
    *(uint8_t*)0x7fff001fedb6 = t588;
    *(uint8_t*)0x7fff001fedb5 = t589;
    *(uint8_t*)0x7fff001fedb4 = t590;
    *(uint8_t*)0x7fff001fedb3 = t591;
    *(uint8_t*)0x7fff001fedb2 = t592;
    *(uint8_t*)0x7fff001fedb1 = t593;
    *(uint64_t*)0x7fff001fedb0 = v6983;

    // 0x1416da145: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t594;
    *(uint8_t*)0x7fff001fee06 = t595;
    *(uint8_t*)0x7fff001fee05 = t596;
    *(uint8_t*)0x7fff001fee04 = t597;
    *(uint8_t*)0x7fff001fee03 = t598;
    *(uint8_t*)0x7fff001fee02 = t599;
    *(uint8_t*)0x7fff001fee01 = t600;
    *(uint64_t*)0x7fff001fee00 = v7011;

    // 0x1416da153: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t601;
    *(uint8_t*)0x7fff001feda6 = t602;
    *(uint8_t*)0x7fff001feda5 = t603;
    *(uint8_t*)0x7fff001feda4 = t604;
    *(uint8_t*)0x7fff001feda3 = t605;
    *(uint8_t*)0x7fff001feda2 = t606;
    *(uint8_t*)0x7fff001feda1 = t607;
    *(uint64_t*)0x7fff001feda0 = v7041;

    // 0x1416da164: or eax, r11d
    *(bytes<0>*)<sym> = t608;

    // 0x1416da167: lea r14d, [rbx + r11]
    *(bytes<0>*)<sym> = t608;

    // 0x1416da17e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t609;
    *(uint8_t*)0x7fff001fee1e = t610;
    *(uint8_t*)0x7fff001fee1d = t611;
    *(uint8_t*)0x7fff001fee1c = t612;
    *(uint8_t*)0x7fff001fee1b = t613;
    *(uint8_t*)0x7fff001fee1a = t614;
    *(uint8_t*)0x7fff001fee19 = t615;
    *(uint64_t*)0x7fff001fee18 = v7099;

    // 0x1416da189: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t616;
    *(uint8_t*)0x7fff001fedf6 = t617;
    *(uint8_t*)0x7fff001fedf5 = t618;
    *(uint8_t*)0x7fff001fedf4 = t619;
    *(uint8_t*)0x7fff001fedf3 = t620;
    *(uint8_t*)0x7fff001fedf2 = t621;
    *(uint8_t*)0x7fff001fedf1 = t622;
    *(uint64_t*)0x7fff001fedf0 = v7121;

    // 0x1416da198: and edx, r13d
    *(bytes<0>*)<sym> = t623;

    // 0x1416da1b2: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t624;

    // 0x1416da1b6: or r9d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x1416da1bc: cmp esi, edx
    *(bytes<0>*)<sym> = t625;

    // 0x1416da1c5: cmp r14d, edx
    *(bytes<0>*)<sym> = t625;

    // 0x1416da1cc: add r8d, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x1416da1d2: and edi, r13d
    *(bytes<0>*)<sym> = t627;

    // 0x1416da1d5: sub r8d, r9d
    *(bytes<0>*)<sym> = t628;

    // 0x1416da1d8: sub r8d, r12d
    *(bytes<0>*)<sym> = t629;

    // 0x1416da1db: and r13d, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x1416da1f5: cmp ecx, edi
    *(bytes<0>*)<sym> = t631;

    // 0x1416da1fa: add eax, r10d
    *(bytes<0>*)<sym> = t632;

    // 0x1416da1fd: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t633;

    // 0x1416da20b: cmp r13d, edi
    *(bytes<0>*)<sym> = t634;

    // 0x1416da229: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7378;

    // 0x1416da22d: add r9d, r12d
    *(bytes<0>*)<sym> = t635;

    // 0x1416da230: neg r9d
    *(bytes<0>*)<sym> = t636;

    // 0x1416da233: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t637;

    // 0x1416da25f: movzx eax, dil
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x1416da273: or eax, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x1416da275: lea r14d, [rdx + r11]
    *(bytes<0>*)<sym> = t608;

    // 0x1416da27c: sub r14d, eax
    *(bytes<0>*)<sym> = t641;

    // 0x1416da291: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t642;
    *(uint8_t*)0x7fff001fee2e = t643;
    *(uint8_t*)0x7fff001fee2d = t644;
    *(uint8_t*)0x7fff001fee2c = t645;
    *(uint8_t*)0x7fff001fee2b = t646;
    *(uint8_t*)0x7fff001fee2a = t647;
    *(uint8_t*)0x7fff001fee29 = t648;
    *(uint64_t*)0x7fff001fee28 = v7538;

    // 0x1416da29e: mov esi, r11d
    *(bytes<0>*)<sym> = t608;

    // 0x1416da2a1: and esi, r9d
    *(bytes<0>*)<sym> = t649;

    // 0x1416da2a4: and ecx, r9d
    *(bytes<0>*)<sym> = t650;

    // 0x1416da2a7: and r14d, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x1416da2b8: mov r11d, eax
    *(bytes<0>*)<sym> = t652;

    // 0x1416da2bb: and r11d, r9d
    *(bytes<0>*)<sym> = t653;

    // 0x1416da2be: lea ebx, [rdx + rax]
    *(bytes<0>*)<sym> = t652;

    // 0x1416da2c1: or eax, edx
    *(bytes<0>*)<sym> = t652;

    // 0x1416da2c6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da2cf: cmp r14d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1416da2db: and edi, r9d
    *(bytes<0>*)<sym> = t655;

    // 0x1416da2e0: sub ebx, r13d
    *(bytes<0>*)<sym> = t656;

    // 0x1416da2e3: and r9d, ebx
    *(bytes<0>*)<sym> = t657;

    // 0x1416da2ff: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da309: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da318: cmp r9d, edi
    *(bytes<0>*)<sym> = t658;

    // 0x1416da31e: add eax, r13d
    *(bytes<0>*)<sym> = t659;

    // 0x1416da321: neg eax
    *(bytes<0>*)<sym> = t660;

    // 0x1416da323: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t661;

    // 0x1416da34a: movzx ecx, r15b
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x1416da3dc: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t664;
    *(uint8_t*)0x7fff001fee46 = t665;
    *(uint8_t*)0x7fff001fee45 = t666;
    *(uint8_t*)0x7fff001fee44 = t667;
    *(uint8_t*)0x7fff001fee43 = t668;
    *(uint8_t*)0x7fff001fee42 = t669;
    *(uint8_t*)0x7fff001fee41 = t670;
    *(uint64_t*)0x7fff001fee40 = v8025;

    // 0x1416da3e7: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t671;
    *(uint8_t*)0x7fff001fee4e = t672;
    *(uint8_t*)0x7fff001fee4d = t673;
    *(uint8_t*)0x7fff001fee4c = t674;
    *(uint8_t*)0x7fff001fee4b = t675;
    *(uint8_t*)0x7fff001fee4a = t676;
    *(uint8_t*)0x7fff001fee49 = t677;
    *(uint64_t*)0x7fff001fee48 = v8038;

    // 0x1416da3f0: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t678;
    *(uint8_t*)0x7fff001fee76 = t679;
    *(uint8_t*)0x7fff001fee75 = t680;
    *(uint8_t*)0x7fff001fee74 = t681;
    *(uint8_t*)0x7fff001fee73 = t682;
    *(uint8_t*)0x7fff001fee72 = t683;
    *(uint8_t*)0x7fff001fee71 = t684;
    *(uint64_t*)0x7fff001fee70 = v8051;

    // 0x1416da3f9: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t685;
    *(uint8_t*)0x7fff001fee8e = t686;
    *(uint8_t*)0x7fff001fee8d = t687;
    *(uint8_t*)0x7fff001fee8c = t688;
    *(uint8_t*)0x7fff001fee8b = t689;
    *(uint8_t*)0x7fff001fee8a = t690;
    *(uint8_t*)0x7fff001fee89 = t691;
    *(uint64_t*)0x7fff001fee88 = v8064;

    // 0x1416da405: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t692;
    *(uint8_t*)0x7fff001fee96 = t693;
    *(uint8_t*)0x7fff001fee95 = t694;
    *(uint8_t*)0x7fff001fee94 = t695;
    *(uint8_t*)0x7fff001fee93 = t696;
    *(uint8_t*)0x7fff001fee92 = t697;
    *(uint8_t*)0x7fff001fee91 = t698;
    *(uint64_t*)0x7fff001fee90 = v8077;

    // 0x1416da40a: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t699;
    *(uint8_t*)0x7fff001fef2e = t700;
    *(uint8_t*)0x7fff001fef2d = t701;
    *(uint8_t*)0x7fff001fef2c = t702;
    *(uint8_t*)0x7fff001fef2b = t703;
    *(uint8_t*)0x7fff001fef2a = t704;
    *(uint8_t*)0x7fff001fef29 = t705;
    *(uint64_t*)0x7fff001fef28 = v7980;

    // 0x1416da469: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t706;
    *(uint8_t*)0x7fff001fef3e = t707;
    *(uint8_t*)0x7fff001fef3d = t708;
    *(uint8_t*)0x7fff001fef3c = t709;
    *(uint8_t*)0x7fff001fef3b = t710;
    *(uint8_t*)0x7fff001fef3a = t711;
    *(uint8_t*)0x7fff001fef39 = t712;
    *(uint64_t*)0x7fff001fef38 = v8196;

    // 0x1416da478: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t713;
    *(uint8_t*)0x7fff001fef46 = t714;
    *(uint8_t*)0x7fff001fef45 = t715;
    *(uint8_t*)0x7fff001fef44 = t716;
    *(uint8_t*)0x7fff001fef43 = t717;
    *(uint8_t*)0x7fff001fef42 = t718;
    *(uint8_t*)0x7fff001fef41 = t719;
    *(uint64_t*)0x7fff001fef40 = v8215;

    // 0x1416da495: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t720;
    *(uint8_t*)0x7fff001fef66 = t721;
    *(uint8_t*)0x7fff001fef65 = t722;
    *(uint8_t*)0x7fff001fef64 = t723;
    *(uint8_t*)0x7fff001fef63 = t724;
    *(uint8_t*)0x7fff001fef62 = t725;
    *(uint8_t*)0x7fff001fef61 = t726;
    *(uint64_t*)0x7fff001fef60 = v8254;

    // 0x1416da4a4: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t727;
    *(uint8_t*)0x7fff001fef96 = t728;
    *(uint8_t*)0x7fff001fef95 = t729;
    *(uint8_t*)0x7fff001fef94 = t730;
    *(uint8_t*)0x7fff001fef93 = t731;
    *(uint8_t*)0x7fff001fef92 = t732;
    *(uint8_t*)0x7fff001fef91 = t733;
    *(uint64_t*)0x7fff001fef90 = v8273;

    // 0x1416da4d9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t734;
    *(uint8_t*)0x7fff001fef9e = t735;
    *(uint8_t*)0x7fff001fef9d = t736;
    *(uint8_t*)0x7fff001fef9c = t737;
    *(uint8_t*)0x7fff001fef9b = t738;
    *(uint8_t*)0x7fff001fef9a = t739;
    *(uint8_t*)0x7fff001fef99 = t740;
    *(uint64_t*)0x7fff001fef98 = v8334;

    // 0x1416da4e8: mov eax, r10d
    *(bytes<0>*)<sym> = t741;

    // 0x1416da4eb: and eax, 0x350c1014
    *(bytes<0>*)<sym> = t742;

    // 0x1416da4f0: add eax, eax
    *(bytes<0>*)<sym> = t743;

    // 0x1416da536: and r10d, 0x29228b63
    *(bytes<0>*)<sym> = t744;

    // 0x1416da53d: cmp rdi, r8
    *(bytes<0>*)<sym> = t745;

    // 0x1416da540: adc edx, 0
    *(bytes<0>*)<sym> = t746;

    // 0x1416da546: cmp rdi, rcx
    *(bytes<0>*)<sym> = t747;

    // 0x1416da549: sbb edx, r10d
    *(bytes<0>*)<sym> = t748;

    // 0x1416da54c: add edx, 0x149145b1
    *(bytes<0>*)<sym> = t749;

    // 0x1416da5ac: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t750;
    *(uint8_t*)0x7fff001fefb6 = t751;
    *(uint8_t*)0x7fff001fefb5 = t752;
    *(uint8_t*)0x7fff001fefb4 = t753;
    *(uint8_t*)0x7fff001fefb3 = t754;
    *(uint8_t*)0x7fff001fefb2 = t755;
    *(uint8_t*)0x7fff001fefb1 = t756;
    *(uint64_t*)0x7fff001fefb0 = v8644;

    // 0x1416da626: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t757;
    *(uint8_t*)0x7fff001fefde = t758;
    *(uint8_t*)0x7fff001fefdd = t759;
    *(uint8_t*)0x7fff001fefdc = t760;
    *(uint8_t*)0x7fff001fefdb = t761;
    *(uint8_t*)0x7fff001fefda = t762;
    *(uint8_t*)0x7fff001fefd9 = t763;
    *(uint64_t*)0x7fff001fefd8 = v8765;

    // 0x1403d407b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1403d4080;

    // 0x1403d4088: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1403d408c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t764;
    *(uint8_t*)0x7fff001feff6 = t765;
    *(uint8_t*)0x7fff001feff5 = t766;
    *(uint8_t*)0x7fff001feff4 = t767;
    *(uint8_t*)0x7fff001feff3 = t768;
    *(uint8_t*)0x7fff001feff2 = t769;
    *(uint8_t*)0x7fff001feff1 = t770;
    *(uint64_t*)0x7fff001feff0 = v9034;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t771;
    *(uint8_t*)0x7fff001fefee = t772;
    *(uint8_t*)0x7fff001fefed = t773;
    *(uint8_t*)0x7fff001fefec = t774;
    *(uint8_t*)0x7fff001fefeb = t775;
    *(uint8_t*)0x7fff001fefea = t776;
    *(uint8_t*)0x7fff001fefe9 = t777;
    *(uint64_t*)0x7fff001fefe8 = v9042;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t778;
    *(uint8_t*)0x7fff001fefe6 = t779;
    *(uint8_t*)0x7fff001fefe5 = t780;
    *(uint8_t*)0x7fff001fefe4 = t781;
    *(uint8_t*)0x7fff001fefe3 = t782;
    *(uint8_t*)0x7fff001fefe2 = t783;
    *(uint8_t*)0x7fff001fefe1 = t784;
    *(uint64_t*)0x7fff001fefe0 = v9074;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t785;
    *(uint8_t*)0x7fff001fefde = t786;
    *(uint8_t*)0x7fff001fefdd = t787;
    *(uint8_t*)0x7fff001fefdc = t788;
    *(uint8_t*)0x7fff001fefdb = t789;
    *(uint8_t*)0x7fff001fefda = t790;
    *(uint8_t*)0x7fff001fefd9 = t791;
    *(uint64_t*)0x7fff001fefd8 = v9072;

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
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;
```

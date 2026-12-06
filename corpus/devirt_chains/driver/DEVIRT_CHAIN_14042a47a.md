# Devirtualized pseudocode — chain driver_14042a47a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042a47a` |
| seed | `0x7b824b45cfbc91cb` |
| insns_emulated | `4000` |
| expected_insns | `1583` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001666` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1468 |
| raw mem_writes | 6237 |
| stmts after lifting | 3075 |
| constant-only writes before fold | 1630 |
| constant-only writes after fold  | 1630 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 942 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001668
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2812)
    t3 = zext<?>(v2820)
    t4 = zext<?>(v2823)
    t5 = (v2831 >> 0x18)
    t6 = zext<?>(v2840)
    t7 = zext<?>(v2843)
    t8 = concat(0x0, ((v2862 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2870)
   t10 = (v2873 << 0x18)
   t11 = (v2824 | v2875)
   t12 = (v2889 >> 0x30)
   t13 = concat(0x0, ((v2910 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v2914)
   t15 = zext<?>(v2922)
   t16 = (v2923 << 0x30)
   t17 = (v2882 & v2938)
   t18 = (v2940 | v2931)
   t19 = concat(extract<63:8>(v2051), 0x1)
   t20 = zext<?>(v3067)
   t21 = concat(extract<63:8>(v3068), 0x1)
   t22 = (v3077 - v2947)
   t23 = zext<?>(v3288)
   t24 = zext<?>(v3293)
   t25 = zext<?>(v3309)
   t26 = zext<?>(v3312)
   t27 = (v3313 << 0x18)
   t28 = (v3294 | v3323)
   t29 = zext<?>(v3337)
   t30 = zext<?>(v3355)
   t31 = concat(extract<63:16>(v3356), (extract<15:0>(v2891) + zext<?>(v3349)))
   t32 = zext<?>(v3367)
   t33 = (v3368 << 0x30)
   t34 = (v3330 & v3377)
   t35 = (v3379 | v3370)
   t36 = (v3414 - v3386)
   t37 = zext<?>(v3439)
   t38 = zext<?>(v3442)
   t39 = zext<?>(v3465)
   t40 = zext<?>(v3468)
   t41 = (v3469 << 0x18)
   t42 = (v3443 | v3479)
   t43 = zext<?>(v3493)
   t44 = zext<?>(v3516)
   t45 = concat(extract<63:16>(v3517), (extract<15:0>(v2891) + zext<?>(v3503)))
   t46 = zext<?>(v3528)
   t47 = (v3529 << 0x30)
   t48 = (v3486 & v3377)
   t49 = (v3538 | v3531)
   t50 = (v3552 - v3545)
   t51 = zext<?>(v3653)
   t52 = zext<?>(v3658)
   t53 = zext<?>(v3674)
   t54 = zext<?>(v3677)
   t55 = (v3678 << 0x18)
   t56 = (v3659 | v3688)
   t57 = zext<?>(v3702)
   t58 = zext<?>(v3718)
   t59 = concat(extract<63:16>(v3719), (extract<15:0>(v2891) + zext<?>(v3712)))
   t60 = zext<?>(v3730)
   t61 = (v3731 << 0x30)
   t62 = (v3695 & v3740)
   t63 = (v3742 | v3733)
   t64 = (v3758 - v3749)
   t65 = zext<?>(v3851)
   t66 = zext<?>(v3856)
   t67 = concat(0x0, ((v3873 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v3881)
   t69 = (v3884 << 0x18)
   t70 = (v3857 | v3886)
   t71 = concat(0x0, ((v3912 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v3916)
   t73 = zext<?>(v3924)
   t74 = (v3925 << 0x30)
   t75 = (v3893 & v3740)
   t76 = (v3940 | v3933)
   t77 = (v3756 - v3947)
   t78 = zext<?>(v4044)
   t79 = zext<?>(v4049)
   t80 = zext<?>(v4065)
   t81 = zext<?>(v4068)
   t82 = (v4069 << 0x18)
   t83 = (v4050 | v4079)
   t84 = zext<?>(v4093)
   t85 = zext<?>(v4111)
   t86 = concat(extract<63:16>(v4112), (extract<15:0>(v2891) + zext<?>(v4105)))
   t87 = zext<?>(v4127)
   t88 = (v4128 << 0x30)
   t89 = (v4086 & v4137)
   t90 = (v4139 | v4130)
   t91 = (v4155 - v4146)
   t92 = zext<?>(v4188)
   t93 = zext<?>(v4191)
   t94 = concat(0x0, ((v4208 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4216)
   t96 = (v4225 << 0x18)
   t97 = (v4192 | v4227)
   t98 = concat(0x0, ((v4253 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4257)
  t100 = zext<?>(v4265)
  t101 = (v4266 << 0x30)
  t102 = (v4234 & v4137)
  t103 = (v4281 | v4274)
  t104 = (v4297 - v4288)
  t105 = (v6053 & v6049)
  t106 = (v6073 >> 0x1d)
  t107 = (v6075 & v6049)
  t108 = (v6051 >> 0x3a)
  t109 = (v7074 ^ v7070)
  t110 = (v7076 * v7070)
  t111 = (v7087 >> 0x3c)
  t112 = (v7096 >> 0x20)
  t113 = (v7098 >> (zext<64>(extract<7:0>(v7089)) & 0x3f))
  t114 = (v7114 ^ v7112)
  t115 = (v7118 * v7112)
  t116 = (v7129 >> 0x3c)
  t117 = (v7138 >> 0x20)
  t118 = (v7140 >> (zext<64>(extract<7:0>(v7131)) & 0x3f))
  t119 = (v7105 ^ v7083)
  t120 = (v7154 * v7070)
  t121 = (v7147 ^ v7125)
  t122 = (v7165 * v7112)
  t123 = (v7178 ^ v7176)
  t124 = (v7180 * v7176)
  t125 = (v7191 >> 0x3c)
  t126 = (v7200 >> 0x20)
  t127 = (v7202 >> (zext<64>(extract<7:0>(v7193)) & 0x3f))
  t128 = (v7209 ^ v7187)
  t129 = (v7216 * v7176)
  t130 = (v7223 ^ v7161)
  t131 = (v7236 ^ v7234)
  t132 = (v7238 * v7234)
  t133 = (v7249 >> 0x3c)
  t134 = (v7258 >> 0x20)
  t135 = (v7260 >> (zext<64>(extract<7:0>(v7251)) & 0x3f))
  t136 = (v7274 ^ v7227)
  t137 = (v7267 ^ v7245)
  t138 = (v7283 * v7234)
  t139 = (v7290 ^ v7161)
  t140 = (v7301 ^ v7294)
  t141 = (v7172 ^ v7161)
  t142 = (v7328 + v7310)
  t143 = (v7303 | v7276)
  t144 = concat(0x0, ((v7350 == 1) ? 0x1 : 0x0))
  t145 = (v7356 ^ v7354)
  t146 = (v7358 * v7354)
  t147 = (v7369 >> 0x3c)
  t148 = (v7378 >> 0x20)
  t149 = (v7380 >> (zext<64>(extract<7:0>(v7371)) & 0x3f))
  t150 = (v7387 ^ v7365)
  t151 = (v7394 * v7354)
  t152 = (v7401 ^ v7161)
  t153 = concat(0x0, ((v7427 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v7513)
  t155 = (v7330 * v7521)
  t156 = (v7705 - v7679)
  t157 = (v7915 - v7907)
  t158 = (v7925 + v7917)
  t159 = (v8036 - v7979)
  t160 = (v8005 - v7979)
  t161 = (v8119 + v8071)
  t162 = (v8174 - v7979)
  t163 = (v8213 - v8166)
  t164 = (v8248 + v8240)
  t165 = (v8166 + v3093)
  t166 = (v8274 + v8266)
  t167 = (v8329 - v8327)
  t168 = (v8341 * v8331)
  t169 = (v8343 + v8327)
  t170 = -(v8349)
  t171 = (v8331 - v8376)
  t172 = (v8413 - v8349)
  t173 = (v8461 - v8349)
  t174 = (v8655 * v8617)
  t175 = (v8627 - v8662)
  t176 = (v8689 - v8662)
  t177 = concat(extract<63:8>(v8701), 0x1)
  t178 = concat(extract<63:8>(v8745), 0x88)
  t179 = concat(extract<63:8>(v8701), 0x89)
  t180 = zext<?>(v8775)
  t181 = concat(extract<63:8>(v8745), 0x89)
  t182 = zext<?>(v8785)
  t183 = concat(extract<63:8>(v8776), 0x89)
  t184 = (v8936 - v8960)
  t185 = (v8926 - v8960)
  t186 = zext<?>(v9093)
  t187 = zext<?>(v9101)
  t188 = zext<?>(v9108)
  t189 = zext<?>(v9117)
  t190 = zext<?>(v9124)
  t191 = zext<?>(v9132)
  t192 = zext<?>(v9140)
  t193 = (v9161 >> 0x18)
  t194 = zext<?>(v9170)
  t195 = zext<?>(v9173)
  t196 = zext<?>(v9181)
  t197 = zext<?>(v9184)
  t198 = concat(0x0, (((~(v9201) & ~(v9205)) == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, (((~(v9218) & ~(v9222)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v9226)
  t201 = zext<?>(v9237)
  t202 = zext<?>(v9245)
  t203 = zext<?>(v9254)
  t204 = zext<?>(v9263)
  t205 = (v9255 << 0x18)
  t206 = (v9141 | v9271)
  t207 = (v9285 >> 0x30)
  t208 = zext<?>(v9305)
  t209 = concat(0x0, (((~(v9348) & ~(v9352)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v9373)
  t211 = concat(0x0, ((v9394 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v9398)
  t213 = zext<?>(v9406)
  t214 = concat(0x0, (((~(v9423) & ~(v9427)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v9431)
  t216 = zext<?>(v9440)
  t217 = concat(0x0, ((v9461 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v9465)
  t219 = zext<?>(v9473)
  t220 = zext<?>(v9481)
  t221 = zext<?>(v9490)
  t222 = zext<?>(v9495)
  t223 = zext<?>(v9504)
  t224 = zext<?>(v9513)
  t225 = (v9278 & v9522)
  t226 = (v9514 << 0x30)
  t227 = (v9524 | v9531)
  t228 = zext<?>(v9547)
  t229 = zext<?>(v9552)
  t230 = zext<?>(v9560)
  t231 = zext<?>(v9565)
  t232 = (v9574 - v9538)
  t233 = zext<?>(v9614)
  t234 = zext<?>(v9617)
  t235 = zext<?>(v9625)
  t236 = zext<?>(v9633)
  t237 = (v9641 >> 0x1c)
  t238 = zext<?>(v9650)
  t239 = zext<?>(v9653)
  t240 = zext<?>(v9670)
  t241 = zext<?>(v9673)
  t242 = concat(0x0, (((~(v9690) & ~(v9694)) == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, (((~(v9707) & ~(v9711)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v9715)
  t245 = zext<?>(v9726)
  t246 = zext<?>(v9734)
  t247 = zext<?>(v9743)
  t248 = zext<?>(v9752)
  t249 = (v9744 << 0x1c)
  t250 = (v9634 | v9760)
  t251 = (v9545 >> 0x38)
  t252 = concat(0x0, (0x9d | extract<7:0>(v9781)))
  t253 = concat(extract<63:8>(v9654), (((~(v9818) & ~(v9822)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v9826)
  t255 = concat(extract<63:8>(v9827), ((v9840 == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, ((((~(v9690) & ~(v9694)) == 1) ? 0x1 : 0x0) & ((v9840 == 1) ? 0x1 : 0x0)))
  t257 = concat(0x0, (((((~(v9690) & ~(v9694)) == 1) ? 0x1 : 0x0) & ((v9840 == 1) ? 0x1 : 0x0)) | (((~(v9818) & ~(v9822)) == 1) ? 0x1 : 0x0)))
  t258 = concat(extract<63:8>(v9654), (((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v9868)
  t260 = zext<?>(v9877)
  t261 = concat(extract<63:8>(v9878), ((v9891 == 1) ? 0x1 : 0x0))
  t262 = concat(0x0, ((((~(v9707) & ~(v9711)) == 1) ? 0x1 : 0x0) & ((v9891 == 1) ? 0x1 : 0x0)))
  t263 = concat(0x0, (((((~(v9707) & ~(v9711)) == 1) ? 0x1 : 0x0) & ((v9891 == 1) ? 0x1 : 0x0)) | (((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0)))
  t264 = concat(0x0, ((((((~(v9707) & ~(v9711)) == 1) ? 0x1 : 0x0) & ((v9891 == 1) ? 0x1 : 0x0)) | (((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0)) + (0x9d | extract<7:0>(v9781))))
  t265 = concat(0x0, (zext<16>(((((((~(v9707) & ~(v9711)) == 1) ? 0x1 : 0x0) & ((v9891 == 1) ? 0x1 : 0x0)) | (((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0)) + (0x9d | extract<7:0>(v9781)))) * 0xfb))
  t266 = concat(0x0, (0x9d + extract<7:0>(v9781)))
  t267 = concat(0x0, ((0x9d + extract<7:0>(v9781)) + (((((~(v9690) & ~(v9694)) == 1) ? 0x1 : 0x0) & ((v9840 == 1) ? 0x1 : 0x0)) | (((~(v9818) & ~(v9822)) == 1) ? 0x1 : 0x0))))
  t268 = (v9937 & v9767)
  t269 = concat(0x0, (((0x9d + extract<7:0>(v9781)) + (((((~(v9690) & ~(v9694)) == 1) ? 0x1 : 0x0) & ((v9840 == 1) ? 0x1 : 0x0)) | (((~(v9818) & ~(v9822)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v9707) & ~(v9711)) == 1) ? 0x1 : 0x0) & ((v9891 == 1) ? 0x1 : 0x0)) | (((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0)) + (0x9d | extract<7:0>(v9781)))) * 0xfb))))
  t270 = zext<?>(v9955)
  t271 = (v9956 << 0x38)
  t272 = (v9939 | v9958)
  t273 = (v9965 - v9538)
  t274 = (v9980 + v9538)
  t275 = (v9972 - v9980)
  t276 = (v9992 - v9980)
  t277 = (v10050 * v7514)
  t278 = (v10056 - v10052)
  t279 = (v10042 - v10072)
  t280 = (v10090 - v10072)
  t281 = (v10092 - v10072)
  t282 = (v10112 - v10072)
  t283 = (v10072 + v10040)
  t284 = (v10096 - v10040)
  t285 = (v10104 - v10040)
  t286 = (v10114 - v10040)
  t287 = (v10314 - v10312)
  t288 = (v10340 * v10316)
  t289 = (v10349 + v10312)
  t290 = (v10370 - v10312)
  t291 = concat(extract<63:8>(v10362), 0x1)
  t292 = (v10516 + v10312)
  t293 = (v10684 - v10686)
  t294 = (v10696 + v10686)
  t295 = (v10721 - v10719)
  t296 = (v10731 + v10723)
  t297 = (v10747 - v10745)
  t298 = (v10757 + v10749)
  t299 = (v10767 - v10745)
  t300 = (v10789 + v10781)
  t301 = (v10719 + v3093)
  t302 = (v10823 + v10815)
  t303 = (v10856 * v10858)
  t304 = (v10864 * v10858)
  t305 = (v10870 + v10866)
  t306 = (v10892 + v10884)
  t307 = (v10914 + v10906)
  t308 = (v10936 + v10928)
  t309 = (v10958 + v10950)
  t310 = (v10980 + v10972)
  t311 = (v10860 + v3160)
  t312 = (v11050 + v11042)
  t313 = (v11052 + v10389)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2403)
  t378 = extract<55:48>(v2403)
  t379 = extract<47:40>(v2403)
  t380 = extract<39:32>(v2403)
  t381 = extract<31:24>(v2403)
  t382 = extract<23:16>(v2403)
  t383 = extract<15:8>(v2403)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<31:0>(v2805)
  t399 = (v2809 & 0xffffff)
  t400 = extract<31:0>((0x70 + v2805))
  t401 = (v2820 & 0xffffff)
  t402 = extract<31:0>(v2833)
  t403 = (v2840 & 0xffffff)
  t404 = (v2823 - 0x70)
  t405 = extract<31:0>((v2868 + v2833))
  t406 = (v2870 & 0xffffff)
  t407 = (extract<31:0>(v2912) & extract<31:0>(v2868))
  t408 = (v2914 + extract<31:0>(v2891))
  t409 = extract<31:0>(v3042)
  t410 = extract<63:56>(v3106)
  t411 = extract<55:48>(v3106)
  t412 = extract<47:40>(v3106)
  t413 = extract<39:32>(v3106)
  t414 = extract<31:24>(v3106)
  t415 = extract<23:16>(v3106)
  t416 = extract<15:8>(v3106)
  t417 = extract<63:56>(v3119)
  t418 = extract<55:48>(v3119)
  t419 = extract<47:40>(v3119)
  t420 = extract<39:32>(v3119)
  t421 = extract<31:24>(v3119)
  t422 = extract<23:16>(v3119)
  t423 = extract<15:8>(v3119)
  t424 = extract<63:56>(v3145)
  t425 = extract<55:48>(v3145)
  t426 = extract<47:40>(v3145)
  t427 = extract<39:32>(v3145)
  t428 = extract<31:24>(v3145)
  t429 = extract<23:16>(v3145)
  t430 = extract<15:8>(v3145)
  t431 = extract<63:56>(v3173)
  t432 = extract<55:48>(v3173)
  t433 = extract<47:40>(v3173)
  t434 = extract<39:32>(v3173)
  t435 = extract<31:24>(v3173)
  t436 = extract<23:16>(v3173)
  t437 = extract<15:8>(v3173)
  t438 = extract<63:56>(v3199)
  t439 = extract<55:48>(v3199)
  t440 = extract<47:40>(v3199)
  t441 = extract<39:32>(v3199)
  t442 = extract<31:24>(v3199)
  t443 = extract<23:16>(v3199)
  t444 = extract<15:8>(v3199)
  t445 = extract<63:56>(v3212)
  t446 = extract<55:48>(v3212)
  t447 = extract<47:40>(v3212)
  t448 = extract<39:32>(v3212)
  t449 = extract<31:24>(v3212)
  t450 = extract<23:16>(v3212)
  t451 = extract<15:8>(v3212)
  t452 = extract<63:56>(v3225)
  t453 = extract<55:48>(v3225)
  t454 = extract<47:40>(v3225)
  t455 = extract<39:32>(v3225)
  t456 = extract<31:24>(v3225)
  t457 = extract<23:16>(v3225)
  t458 = extract<15:8>(v3225)
  t459 = extract<63:56>(v3264)
  t460 = extract<55:48>(v3264)
  t461 = extract<47:40>(v3264)
  t462 = extract<39:32>(v3264)
  t463 = extract<31:24>(v3264)
  t464 = extract<23:16>(v3264)
  t465 = extract<15:8>(v3264)
  t466 = extract<31:0>((0x88 + v2805))
  t467 = (v3288 & 0xffffff)
  t468 = (v3293 - v2812)
  t469 = (v3309 + zext<?>(v3303))
  t470 = (v3312 & 0xffffff)
  t471 = (v3337 - v2843)
  t472 = extract<31:0>(v2891)
  t473 = (extract<15:0>(v2891) + zext<?>(v3349))
  t474 = zext<?>(v3366)
  t475 = extract<31:0>((0x90 + v2805))
  t476 = (v3439 & 0xffffff)
  t477 = (v3442 - v2812)
  t478 = extract<31:24>(v2812)
  t479 = extract<23:16>(v2812)
  t480 = extract<15:8>(v2812)
  t481 = (v3465 + zext<?>(v3452))
  t482 = (v3468 & 0xffffff)
  t483 = (v3493 - v2843)
  t484 = extract<31:24>(v2843)
  t485 = extract<23:16>(v2843)
  t486 = extract<15:8>(v2843)
  t487 = (extract<15:0>(v2891) + zext<?>(v3503))
  t488 = zext<?>(v3527)
  t489 = extract<31:0>((0x94 + v2805))
  t490 = (v3653 & 0xffffff)
  t491 = (v3658 - v2812)
  t492 = (v3674 + zext<?>(v3668))
  t493 = (v3677 & 0xffffff)
  t494 = (v3702 - v2843)
  t495 = (extract<15:0>(v2891) + zext<?>(v3712))
  t496 = zext<?>(v3729)
  t497 = extract<31:0>((v2805 + v3849))
  t498 = (v3851 & 0xffffff)
  t499 = (v3856 - 0x9c)
  t500 = extract<31:0>((v3879 + v2833))
  t501 = (v3881 & 0xffffff)
  t502 = (extract<31:0>(v3914) & extract<31:0>(v3879))
  t503 = (v3916 + extract<31:0>(v2891))
  t504 = extract<63:56>(v2805)
  t505 = extract<55:48>(v2805)
  t506 = extract<47:40>(v2805)
  t507 = extract<39:32>(v2805)
  t508 = extract<31:24>(v2805)
  t509 = extract<23:16>(v2805)
  t510 = extract<15:8>(v2805)
  t511 = extract<31:0>((0xa0 + v2805))
  t512 = (v4044 & 0xffffff)
  t513 = (v4049 - v2812)
  t514 = (v4065 + zext<?>(v4059))
  t515 = (v4068 & 0xffffff)
  t516 = (v4093 - v2843)
  t517 = (extract<15:0>(v2891) + zext<?>(v4105))
  t518 = zext<?>(v4126)
  t519 = extract<31:0>((0x31 + v2805))
  t520 = (v4188 & 0xffffff)
  t521 = (v4191 - 0x31)
  t522 = (extract<31:0>(v2833) + extract<31:0>(v4214))
  t523 = (v4216 & 0xffffff)
  t524 = (extract<31:0>(v4255) & extract<31:0>(v4214))
  t525 = (v4257 + extract<31:0>(v2891))
  t526 = extract<63:56>(v7310)
  t527 = extract<55:48>(v7310)
  t528 = extract<47:40>(v7310)
  t529 = extract<39:32>(v7310)
  t530 = extract<31:24>(v7310)
  t531 = extract<23:16>(v7310)
  t532 = extract<15:8>(v7310)
  t533 = (v7405 - v7412)
  t534 = (extract<31:0>(v7471) & extract<31:0>(v7352))
  t535 = extract<63:56>(v7514)
  t536 = extract<55:48>(v7514)
  t537 = extract<47:40>(v7514)
  t538 = extract<39:32>(v7514)
  t539 = extract<31:24>(v7513)
  t540 = extract<23:16>(v7513)
  t541 = extract<15:8>(v7513)
  t542 = extract<63:56>(v8308)
  t543 = extract<55:48>(v8308)
  t544 = extract<47:40>(v8308)
  t545 = extract<39:32>(v8308)
  t546 = extract<31:24>(v8308)
  t547 = extract<23:16>(v8308)
  t548 = extract<15:8>(v8308)
  t549 = extract<63:56>(v8596)
  t550 = extract<55:48>(v8596)
  t551 = extract<47:40>(v8596)
  t552 = extract<39:32>(v8596)
  t553 = extract<31:24>(v8596)
  t554 = extract<23:16>(v8596)
  t555 = extract<15:8>(v8596)
  t556 = extract<63:56>(v8635)
  t557 = extract<55:48>(v8635)
  t558 = extract<47:40>(v8635)
  t559 = extract<39:32>(v8635)
  t560 = extract<63:56>(v8745)
  t561 = extract<55:48>(v8745)
  t562 = extract<47:40>(v8745)
  t563 = extract<39:32>(v8745)
  t564 = extract<31:24>(v8745)
  t565 = extract<23:16>(v8745)
  t566 = extract<15:8>(v8745)
  t567 = extract<31:0>(v8766)
  t568 = extract<31:0>(v8778)
  t569 = extract<63:56>(v8907)
  t570 = extract<55:48>(v8907)
  t571 = extract<47:40>(v8907)
  t572 = extract<39:32>(v8907)
  t573 = extract<31:24>(v8907)
  t574 = extract<23:16>(v8907)
  t575 = extract<15:8>(v8907)
  t576 = extract<63:56>(v9068)
  t577 = extract<55:48>(v9068)
  t578 = extract<47:40>(v9068)
  t579 = extract<39:32>(v9068)
  t580 = extract<31:24>(v9068)
  t581 = extract<23:16>(v9068)
  t582 = extract<15:8>(v9068)
  t583 = (0xfc6e916e | extract<31:0>(v9091))
  t584 = extract<31:0>((v9087 + v9091))
  t585 = (v9101 - v9093)
  t586 = extract<31:0>(v9091)
  t587 = (v9117 & 0xffffff)
  t588 = (v9101 & 0xffffff)
  t589 = (v9108 & 0xffffff)
  t590 = extract<31:0>(v9163)
  t591 = (v9170 & 0xffffff)
  t592 = extract<31:0>((v9154 + v9163))
  t593 = (extract<31:0>(v9163) | 0x4468ccfc)
  t594 = (v9124 - v9132)
  t595 = (v9140 - v9132)
  t596 = (v9181 + extract<31:0>(v9207))
  t597 = (v9226 & 0xffffff)
  t598 = (v9226 - v9184)
  t599 = (v9245 - extract<31:0>(v9224))
  t600 = (0xffffff & v9254)
  t601 = (0x9d44 | extract<31:0>(v9287))
  t602 = extract<31:24>(v9305)
  t603 = extract<23:16>(v9305)
  t604 = extract<15:8>(v9305)
  t605 = (v9173 - v9237)
  t606 = (0x4468ccfc + extract<31:0>(v9207))
  t607 = (v9373 & 0xffffff)
  t608 = (extract<31:0>(v9396) & extract<31:0>(v9207))
  t609 = (v9398 | extract<31:0>(v9354))
  t610 = (v9263 - v9237)
  t611 = (v9184 + extract<31:0>(v9224))
  t612 = -(v9431)
  t613 = (v9440 & 0xffffff)
  t614 = (extract<31:0>(v9463) & extract<31:0>(v9224))
  t615 = (v9465 | extract<31:0>(v9429))
  t616 = (v9473 + v9305)
  t617 = (v9481 * 0xc5b6ee4b)
  t618 = (0x9d44 + extract<31:0>(v9287))
  t619 = (v9495 + v9406)
  t620 = (v9504 + v9490)
  t621 = extract<31:0>(v9545)
  t622 = (v9547 | 0xfc6e916e)
  t623 = extract<31:0>((v9545 + v9550))
  t624 = (v9560 - v9552)
  t625 = extract<63:56>(v9576)
  t626 = extract<55:48>(v9576)
  t627 = extract<47:40>(v9576)
  t628 = extract<39:32>(v9576)
  t629 = extract<31:24>(v9576)
  t630 = extract<23:16>(v9576)
  t631 = extract<15:8>(v9576)
  t632 = extract<63:56>(v9597)
  t633 = extract<55:48>(v9597)
  t634 = extract<47:40>(v9597)
  t635 = extract<39:32>(v9597)
  t636 = extract<31:24>(v9597)
  t637 = extract<23:16>(v9597)
  t638 = extract<15:8>(v9597)
  t639 = (v9614 & 0xfffffff)
  t640 = (v9560 & 0xfffffff)
  t641 = (v9565 & 0xfffffff)
  t642 = extract<31:0>(v9643)
  t643 = (v9650 & 0xfffffff)
  t644 = extract<31:0>((v9663 + v9643))
  t645 = (extract<31:0>(v9643) | 0xd4468ccf)
  t646 = (v9617 - v9625)
  t647 = (v9633 - v9625)
  t648 = (v9670 + extract<31:0>(v9696))
  t649 = (v9715 & 0xfffffff)
  t650 = (v9715 - v9673)
  t651 = (v9734 - extract<31:0>(v9713))
  t652 = (0xfffffff & v9743)
  t653 = (v9653 - v9726)
  t654 = (0xd4468ccf + extract<31:0>(v9696))
  t655 = (v9826 & 0xfffffff)
  t656 = (v9752 - v9726)
  t657 = (v9673 + extract<31:0>(v9713))
  t658 = -(v9868)
  t659 = (v9877 & 0xfffffff)
  t660 = (((0x9d + extract<7:0>(v9781)) + (((((~(v9690) & ~(v9694)) == 1) ? 0x1 : 0x0) & ((v9840 == 1) ? 0x1 : 0x0)) | (((~(v9818) & ~(v9822)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v9707) & ~(v9711)) == 1) ? 0x1 : 0x0) & ((v9891 == 1) ? 0x1 : 0x0)) | (((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0)) + (0x9d | extract<7:0>(v9781)))) * 0xfb)))
  t661 = zext<?>(v9954)
  t662 = extract<63:56>(v10389)
  t663 = extract<55:48>(v10389)
  t664 = extract<47:40>(v10389)
  t665 = extract<39:32>(v10389)
  t666 = extract<31:24>(v10389)
  t667 = extract<23:16>(v10389)
  t668 = extract<15:8>(v10389)
  t669 = extract<63:56>(v10402)
  t670 = extract<55:48>(v10402)
  t671 = extract<47:40>(v10402)
  t672 = extract<39:32>(v10402)
  t673 = extract<31:24>(v10402)
  t674 = extract<23:16>(v10402)
  t675 = extract<15:8>(v10402)
  t676 = extract<63:56>(v10415)
  t677 = extract<55:48>(v10415)
  t678 = extract<47:40>(v10415)
  t679 = extract<39:32>(v10415)
  t680 = extract<31:24>(v10415)
  t681 = extract<23:16>(v10415)
  t682 = extract<15:8>(v10415)
  t683 = extract<63:56>(v10428)
  t684 = extract<55:48>(v10428)
  t685 = extract<47:40>(v10428)
  t686 = extract<39:32>(v10428)
  t687 = extract<31:24>(v10428)
  t688 = extract<23:16>(v10428)
  t689 = extract<15:8>(v10428)
  t690 = extract<63:56>(v10441)
  t691 = extract<55:48>(v10441)
  t692 = extract<47:40>(v10441)
  t693 = extract<39:32>(v10441)
  t694 = extract<31:24>(v10441)
  t695 = extract<23:16>(v10441)
  t696 = extract<15:8>(v10441)
  t697 = extract<63:56>(v10030)
  t698 = extract<55:48>(v10030)
  t699 = extract<47:40>(v10030)
  t700 = extract<39:32>(v10030)
  t701 = extract<31:24>(v10030)
  t702 = extract<23:16>(v10030)
  t703 = extract<15:8>(v10030)
  t704 = extract<63:56>(v10290)
  t705 = extract<55:48>(v10290)
  t706 = extract<47:40>(v10290)
  t707 = extract<39:32>(v10290)
  t708 = extract<31:24>(v10290)
  t709 = extract<23:16>(v10290)
  t710 = extract<15:8>(v10290)
  t711 = extract<63:56>(v10362)
  t712 = extract<55:48>(v10362)
  t713 = extract<47:40>(v10362)
  t714 = extract<39:32>(v10362)
  t715 = extract<31:24>(v10362)
  t716 = extract<23:16>(v10362)
  t717 = extract<15:8>(v10362)
  t718 = extract<63:56>(v10520)
  t719 = extract<55:48>(v10520)
  t720 = extract<47:40>(v10520)
  t721 = extract<39:32>(v10520)
  t722 = extract<31:24>(v10520)
  t723 = extract<23:16>(v10520)
  t724 = extract<15:8>(v10520)
  t725 = extract<63:56>(v10700)
  t726 = extract<55:48>(v10700)
  t727 = extract<47:40>(v10700)
  t728 = extract<39:32>(v10700)
  t729 = extract<31:24>(v10700)
  t730 = extract<23:16>(v10700)
  t731 = extract<15:8>(v10700)
  t732 = extract<63:56>(v10837)
  t733 = extract<55:48>(v10837)
  t734 = extract<47:40>(v10837)
  t735 = extract<39:32>(v10837)
  t736 = extract<31:24>(v10837)
  t737 = extract<23:16>(v10837)
  t738 = extract<15:8>(v10837)
  t739 = (vip_ctx_200 + extract<7:0>(v11126))
  t740 = ((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t741 = (((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t742 = ((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t743 = (((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t744 = ((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t745 = (((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t746 = ((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t747 = (((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t748 = ((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t749 = (((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t750 = ((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t751 = (((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t752 = ((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t753 = (((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t754 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t755 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t756 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t757 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t758 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t759 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t760 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t761 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t762 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t763 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t764 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t765 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t766 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t767 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t768 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t769 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t770 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t771 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t772 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t773 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t774 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t775 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t776 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t777 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t778 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
  t779 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126)) + extract<7:0>(v11126))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a0af84: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142adc786: mov rbp, rsp
    rbp = v2770;

    // 0x142adc790: mov r14, r12
    r14 = v2673;

    // 0x142adc79a: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x142adc7a4: mov ebx, r15d
    rbx = t1;

    // 0x142adc7a7: and ebx, ecx
    rbx = t2;

    // 0x142adc7a9: lea r10d, [r15 + 0x70]
    r10 = t3;

    // 0x142adc7ad: and r10d, ecx
    r10 = t4;

    // 0x142adc7b0: mov r12, r15
    r12 = v2805;

    // 0x142adc7b3: shr r12, 0x18
    r12 = t5;

    // 0x142adc7b7: mov eax, r12d
    rax = t6;

    // 0x142adc7ba: and eax, ecx
    rax = t7;

    // 0x142adc7bc: mov edi, eax
    rdi = t7;

    // 0x142adc7c4: setb al
    rax = t8;

    // 0x142adc7c7: lea edx, [rax + r12]
    rdx = t9;

    // 0x142adc7cb: mov rsi, rdx
    rsi = v2871;

    // 0x142adc7ce: shl rsi, 0x18
    rsi = t10;

    // 0x142adc7d2: or r10, rsi
    r10 = t11;

    // 0x142adc7d5: mov rsi, r15
    rsi = v2805;

    // 0x142adc7d8: shr rsi, 0x30
    rsi = t12;

    // 0x142adc7e5: sete r8b
    r8 = t13;

    // 0x142adc7e9: and r8d, eax
    r8 = t14;

    // 0x142adc7ec: add r8d, esi
    r8 = t15;

    // 0x142adc7ef: shl r8, 0x30
    r8 = t16;

    // 0x142adc7fd: and r10, rax
    r10 = t17;

    // 0x142adc800: or r10, r8
    r10 = t18;

    // 0x142adc803: mov r13, qword ptr [r14 + 0x198]
    r13 = v2731;

    // 0x142adc82d: mov r11, rcx
    r11 = v2987;

    // 0x142adc857: setb r9b
    r9 = t19;

    // 0x142adc879: mov eax, r9d
    rax = t20;

    // 0x142adc87c: or al, r11b
    rax = t21;

    // 0x142adc886: sub r11, r10
    r11 = t22;

    // 0x142adc88d: imul r11, r9
    r11 = v3079;

    // 0x142adc891: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x142adc89b: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x142adc8a6: mov rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x142adc8b9: mov rax, qword ptr [r14 + 0x88]
    rax = v2058;

    // 0x142adc8c7: mov rcx, qword ptr [r14 + 0xa8]
    rcx = v2315;

    // 0x142adc8ce: mov rax, qword ptr [r14 + 0xc0]
    rax = v2390;

    // 0x142adc8dc: mov rax, qword ptr [r14 + 0xe8]
    rax = v2051;

    // 0x142adc8ea: mov rax, qword ptr [r14 + 0xf0]
    rax = v2406;

    // 0x142adc8f8: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x142adc906: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x142adc914: mov rax, qword ptr [r14 + 0x158]
    rax = v2059;

    // 0x142adc93e: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x142adc950: lea r10d, [r15 + 0x88]
    r10 = t23;

    // 0x142adc95c: and r10d, edx
    r10 = t24;

    // 0x142adc962: mov eax, r12d
    rax = t25;

    // 0x142adc965: adc eax, 0
    rax = t26;

    // 0x142adc968: mov r8d, eax
    r8 = t26;

    // 0x142adc96b: shl rax, 0x18
    rax = t27;

    // 0x142adc96f: or r10, rax
    r10 = t28;

    // 0x142adc972: and r8d, edx
    r8 = t29;

    // 0x142adc97e: mov eax, esi
    rax = t30;

    // 0x142adc980: adc ax, 0
    rax = t31;

    // 0x142adc984: movzx eax, ax
    rax = t32;

    // 0x142adc987: shl rax, 0x30
    rax = t33;

    // 0x142adc995: and r10, r11
    r10 = t34;

    // 0x142adc998: or r10, rax
    r10 = t35;

    // 0x142adc9bc: mov rax, rdx
    rax = v3412;

    // 0x142adc9bf: sub rax, r10
    rax = t36;

    // 0x142adc9c2: imul rax, r9
    rax = v3416;

    // 0x142adc9ca: lea eax, [r15 + 0x90]
    rax = t37;

    // 0x142adc9d1: and eax, r14d
    rax = t38;

    // 0x142adc9d9: mov r8d, r12d
    r8 = t39;

    // 0x142adc9dc: adc r8d, 0
    r8 = t40;

    // 0x142adc9e0: mov r10d, r8d
    r10 = t40;

    // 0x142adc9e3: shl r8, 0x18
    r8 = t41;

    // 0x142adc9e7: or rax, r8
    rax = t42;

    // 0x142adc9ea: and r10d, r14d
    r10 = t43;

    // 0x142adc9f3: mov r8d, esi
    r8 = t44;

    // 0x142adc9f6: adc r8w, 0
    r8 = t45;

    // 0x142adc9fb: movzx r8d, r8w
    r8 = t46;

    // 0x142adc9ff: shl r8, 0x30
    r8 = t47;

    // 0x142adca03: and rax, r11
    rax = t48;

    // 0x142adca06: or rax, r8
    rax = t49;

    // 0x142adca09: mov r8, rdx
    r8 = v3412;

    // 0x142adca0c: sub r8, rax
    r8 = t50;

    // 0x142adca0f: imul r8, r9
    r8 = v3554;

    // 0x142adca35: mov r10, rdx
    r10 = v3412;

    // 0x142adca3b: mov r8, r10
    r8 = v3601;

    // 0x142adca4e: imul r11, r9
    r11 = v3621;

    // 0x142adca66: lea r8d, [r15 + 0x94]
    r8 = t51;

    // 0x142adca72: and r8d, eax
    r8 = t52;

    // 0x142adca78: mov r11d, r12d
    r11 = t53;

    // 0x142adca7b: adc r11d, 0
    r11 = t54;

    // 0x142adca7f: mov r14d, r11d
    r14 = t54;

    // 0x142adca82: shl r11, 0x18
    r11 = t55;

    // 0x142adca86: or r8, r11
    r8 = t56;

    // 0x142adca89: and r14d, eax
    r14 = t57;

    // 0x142adca8f: mov r11d, esi
    r11 = t58;

    // 0x142adca92: adc r11w, 0
    r11 = t59;

    // 0x142adca97: movzx r11d, r11w
    r11 = t60;

    // 0x142adca9b: shl r11, 0x30
    r11 = t61;

    // 0x142adcaa9: and r8, rdi
    r8 = t62;

    // 0x142adcaac: or r8, r11
    r8 = t63;

    // 0x142adcab6: mov r11, rbx
    r11 = v3756;

    // 0x142adcab9: sub r11, r8
    r11 = t64;

    // 0x142adcabc: imul r11, r9
    r11 = v3760;

    // 0x142adcad1: mov r8, r10
    r8 = v3601;

    // 0x142adcae4: imul r11, r9
    r11 = v3804;

    // 0x142adcaeb: mov rdx, rcx
    rdx = v3158;

    // 0x142adcb0c: lea eax, [r15 + r8]
    rax = t65;

    // 0x142adcb16: and eax, r11d
    rax = t66;

    // 0x142adcb1f: setb r11b
    r11 = t67;

    // 0x142adcb23: lea r8d, [r11 + r12]
    r8 = t68;

    // 0x142adcb27: mov r14, r8
    r14 = v3882;

    // 0x142adcb2a: shl r14, 0x18
    r14 = t69;

    // 0x142adcb2e: or rax, r14
    rax = t70;

    // 0x142adcb3b: sete r14b
    r14 = t71;

    // 0x142adcb3f: and r14d, r11d
    r14 = t72;

    // 0x142adcb42: add r14d, esi
    r14 = t73;

    // 0x142adcb45: shl r14, 0x30
    r14 = t74;

    // 0x142adcb49: and rax, rdi
    rax = t75;

    // 0x142adcb4c: or rax, r14
    rax = t76;

    // 0x142adcb4f: sub rbx, rax
    rbx = t77;

    // 0x142adcb52: imul rbx, r9
    rbx = v3954;

    // 0x142adcb76: imul rax, r9
    rax = v3992;

    // 0x142adcb7a: mov r14, rdx
    r14 = v3824;

    // 0x142adcb91: lea eax, [r15 + 0xa0]
    rax = t78;

    // 0x142adcb9d: and eax, ecx
    rax = t79;

    // 0x142adcba2: mov r8d, r12d
    r8 = t80;

    // 0x142adcba5: adc r8d, 0
    r8 = t81;

    // 0x142adcba9: mov ebx, r8d
    rbx = t81;

    // 0x142adcbac: shl r8, 0x18
    r8 = t82;

    // 0x142adcbb0: or rax, r8
    rax = t83;

    // 0x142adcbb3: and ebx, ecx
    rbx = t84;

    // 0x142adcbbd: mov edi, esi
    rdi = t85;

    // 0x142adcbbf: adc di, 0
    rdi = t86;

    // 0x142adcbd3: movzx edi, di
    rdi = t87;

    // 0x142adcbd6: shl rdi, 0x30
    rdi = t88;

    // 0x142adcbe4: and rax, rcx
    rax = t89;

    // 0x142adcbe7: or rax, rdi
    rax = t90;

    // 0x142adcbf1: mov rdi, r10
    rdi = v4153;

    // 0x142adcbf4: sub rdi, rax
    rdi = t91;

    // 0x142adcbf7: imul rdi, r9
    rdi = v4157;

    // 0x142adcc00: lea eax, [r15 + 0x31]
    rax = t92;

    // 0x142adcc04: and eax, edx
    rax = t93;

    // 0x142adcc0b: setb dil
    rdi = t94;

    // 0x142adcc0f: add r12d, edi
    r12 = t95;

    // 0x142adcc12: mov r8, r12
    r8 = v4217;

    // 0x142adcc15: shl r8, 0x18
    r8 = t96;

    // 0x142adcc19: or rax, r8
    rax = t97;

    // 0x142adcc26: sete r8b
    r8 = t98;

    // 0x142adcc2a: and r8d, edi
    r8 = t99;

    // 0x142adcc2d: add r8d, esi
    r8 = t100;

    // 0x142adcc30: shl r8, 0x30
    r8 = t101;

    // 0x142adcc34: and rax, rcx
    rax = t102;

    // 0x142adcc37: or rax, r8
    rax = t103;

    // 0x142adcc3a: mov rsi, r10
    rsi = v4153;

    // 0x142adcc3d: mov rcx, r10
    rcx = v4153;

    // 0x142adcc40: sub rcx, rax
    rcx = t104;

    // 0x142adcc43: imul rcx, r9
    rcx = v4299;

    // 0x142adcc59: mov rcx, r14
    rcx = v4004;

    // 0x142adcc5f: mov r12, rsi
    r12 = v4295;

    // 0x142adcc82: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3019;

    // 0x142adcc8a: sub rax, rsi
    rax = v4361;

    // 0x142adcc9a: add rsi, r12
    rsi = v4332;

    // 0x142adcc9d: mov r15, qword ptr [rbp - 0x58]
    r15 = v2987;

    // 0x142adccb3: mov rdi, r10
    rdi = v4311;

    // 0x142adccbd: mov rcx, rdi
    rcx = v4420;

    // 0x142adccc4: mov rsi, rdi
    rsi = v4420;

    // 0x142adccdb: mov r8, r10
    r8 = v4311;

    // 0x142adccde: mov rbx, r10
    rbx = v4311;

    // 0x142adcce8: mov rcx, r8
    rcx = v4469;

    // 0x142adccef: mov r10, r8
    r10 = v4469;

    // 0x142adcd07: mov r11, r10
    r11 = v4509;

    // 0x142adcd14: mov rdi, rbx
    rdi = v4460;

    // 0x142adcd25: mov rcx, rdi
    rcx = v4544;

    // 0x142adcd2c: mov r8, rdi
    r8 = v4544;

    // 0x142adcd33: shr r8, cl
    r8 = v4559;

    // 0x142adcd43: mov r10, rcx
    r10 = v4575;

    // 0x142adcd57: mov r14, r11
    r14 = v4520;

    // 0x142adcd72: mov rax, r9
    rax = v4407;

    // 0x142adcd7c: mov rdi, r9
    rdi = v4407;

    // 0x142adcd9e: mov r10, rbx
    r10 = v4460;

    // 0x142adcda8: mov rcx, r10
    rcx = v4706;

    // 0x142adcdaf: mov r11, r10
    r11 = v4706;

    // 0x142adcde5: mov rsi, rcx
    rsi = v4777;

    // 0x142adcdec: add r9, rdi
    r9 = v4661;

    // 0x142adcdf3: sub rdi, r9
    rdi = v4661;

    // 0x142adcdf6: add r9, r12
    r9 = v4332;

    // 0x142adce19: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3160;

    // 0x142adce23: mov rcx, rdi
    rcx = v4859;

    // 0x142adce4d: add r10, r8
    r10 = v4905;

    // 0x142adce5d: mov rax, rdi
    rax = v4859;

    // 0x142adce6d: mov r14, r15
    r14 = v4833;

    // 0x142adce77: mov rcx, r14
    rcx = v4955;

    // 0x142adce7e: mov r12, r14
    r12 = v4955;

    // 0x142adcea6: mov r8, r15
    r8 = v4833;

    // 0x142adceb0: mov rcx, r8
    rcx = v5016;

    // 0x142adceb7: mov r14, r8
    r14 = v5016;

    // 0x142adcecc: mov rsi, rdx
    rsi = v4369;

    // 0x142adcef4: mov r8, r15
    r8 = v4833;

    // 0x142adcef7: mov r13, r15
    r13 = v4833;

    // 0x142adcf05: mov rcx, r8
    rcx = v5119;

    // 0x142adcf0c: mov r14, r8
    r14 = v5119;

    // 0x142adcf4c: mov r8, r13
    r8 = v5099;

    // 0x142adcf56: mov rcx, r8
    rcx = v5216;

    // 0x142adcf5d: mov r14, r8
    r14 = v5216;

    // 0x142adcf64: shr r14, cl
    r14 = v5231;

    // 0x142adcf97: mov rdx, rcx
    rdx = v5293;

    // 0x142adcf9d: add r11, rbx
    r11 = v5306;

    // 0x142adcfa0: sub r11, r10
    r11 = v5314;

    // 0x142adcfb0: mov r11, rax
    r11 = v5332;

    // 0x142adcfbd: mov r14, qword ptr [rbp - 0x50]
    r14 = v2954;

    // 0x142adcfc4: mov rax, rdi
    rax = v4859;

    // 0x142adcfec: add rax, r8
    rax = v5383;

    // 0x142add013: mov r9, rdx
    r9 = v5304;

    // 0x142add016: add rcx, r8
    rcx = v5430;

    // 0x142add020: lea rdx, [r10 + rdi]
    rdx = v5452;

    // 0x142add028: mov rbx, rsi
    rbx = v5060;

    // 0x142add02f: add rdi, rax
    rdi = v5452;

    // 0x142add039: sub rcx, rax
    rcx = v5444;

    // 0x142add049: mov r13, qword ptr [rbp - 0x58]
    r13 = v2987;

    // 0x142add091: mov r10, rdi
    r10 = v5582;

    // 0x142add0be: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3824;

    // 0x142add0cf: mov rdi, rsi
    rdi = v5626;

    // 0x142add0e6: mov r12, r10
    r12 = v5584;

    // 0x142add0ed: add rdx, rax
    rdx = v5544;

    // 0x142add100: mov r10, qword ptr [rbp - 0x10]
    r10 = v4777;

    // 0x142add108: add rax, r8
    rax = v5689;

    // 0x142add118: mov rdi, rsi
    rdi = v5626;

    // 0x142add12b: mov r11, r9
    r11 = v5442;

    // 0x142add139: add rcx, r8
    rcx = v5757;

    // 0x142add140: sub rcx, rax
    rcx = v5765;

    // 0x142add153: add rdx, rax
    rdx = v5795;

    // 0x142add15a: add rdx, rdi
    rdx = v5803;

    // 0x142add198: mov rdi, rsi
    rdi = v5626;

    // 0x142add1af: add r9, rax
    r9 = v5836;

    // 0x142add1c6: add rax, r8
    rax = v5921;

    // 0x142add1ed: add rcx, rdi
    rcx = v5972;

    // 0x142add1f4: sub rcx, rax
    rcx = v5980;

    // 0x142add207: add r9, rax
    r9 = v6010;

    // 0x142add20e: add r9, rsi
    r9 = v6018;

    // 0x142add21d: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3199;

    // 0x142add224: mov rsi, r13
    rsi = v6051;

    // 0x142add227: and rsi, rax
    rsi = t105;

    // 0x142add22a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3186;

    // 0x142add231: mov r8, rdi
    r8 = v6062;

    // 0x142add237: mov rcx, r13
    rcx = v6051;

    // 0x142add23a: shr rcx, 0x1d
    rcx = t106;

    // 0x142add23e: and rcx, rax
    rcx = t107;

    // 0x142add241: mov r11, rdi
    r11 = v6062;

    // 0x142add24b: mov rax, rdi
    rax = v6062;

    // 0x142add255: mov r12, rsi
    r12 = v6055;

    // 0x142add258: mov r10, rsi
    r10 = v6055;

    // 0x142add25f: mov rdx, rcx
    rdx = v6082;

    // 0x142add266: mov r14, rdx
    r14 = v6128;

    // 0x142add26d: add r14, r10
    r14 = v6122;

    // 0x142add274: mov rbx, r12
    rbx = v6149;

    // 0x142add27b: add rbx, r14
    rbx = v6141;

    // 0x142add28e: mov r9, qword ptr [rbp - 0x48]
    r9 = v3132;

    // 0x142add292: lea rsi, [rbx + r9]
    rsi = v6186;

    // 0x142add299: add rbx, rbx
    rbx = v6190;

    // 0x142add29c: mov r15, rsi
    r15 = v6188;

    // 0x142add29f: sub rsi, rbx
    rsi = v6188;

    // 0x142add2ae: shr r13, 0x3a
    r13 = t108;

    // 0x142add2ca: mov rax, r9
    rax = v6186;

    // 0x142add2d3: mov rdx, r9
    rdx = v6186;

    // 0x142add2da: mov r12, rdi
    r12 = v6179;

    // 0x142add31f: mov r15, r12
    r15 = v6443;

    // 0x142add322: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3186;

    // 0x142add329: mov rcx, r8
    rcx = v6452;

    // 0x142add33a: mov rax, rcx
    rax = v6456;

    // 0x142add340: mov rsi, rax
    rsi = v6467;

    // 0x142add343: mov rdi, rdx
    rdi = v6468;

    // 0x142add368: add rax, rsi
    rax = v6472;

    // 0x142add394: mov r9, rax
    r9 = v6504;

    // 0x142add39b: mov rsi, rax
    rsi = v6504;

    // 0x142add3dd: mov r10, rax
    r10 = v6504;

    // 0x142add454: mov rsi, r15
    rsi = v6450;

    // 0x142add461: mov r14, qword ptr [rbp - 0x70]
    r14 = v5584;

    // 0x142add473: mov r15, qword ptr [rbp - 0x50]
    r15 = v2954;

    // 0x142add47a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3160;

    // 0x142add484: mov rdi, rsi
    rdi = v6895;

    // 0x142add491: sub rcx, rax
    rcx = v6956;

    // 0x142add4b1: sub rcx, rax
    rcx = v6991;

    // 0x142add4b4: add rax, rdi
    rax = v6943;

    // 0x142add4b7: mov r12, qword ptr [rbp - 0x18]
    r12 = v3019;

    // 0x142add4bf: add rax, rsi
    rax = v7007;

    // 0x142add4c2: sub rcx, rsi
    rcx = v6999;

    // 0x142add4d7: add rdx, rax
    rdx = v7021;

    // 0x142add4eb: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3225;

    // 0x142add4f2: mov rsi, r9
    rsi = v7072;

    // 0x142add4f5: xor rsi, rdx
    rsi = t109;

    // 0x142add4f8: imul rsi, rdx
    rsi = t110;

    // 0x142add4fc: mov rcx, rsi
    rcx = v7083;

    // 0x142add4ff: shr rcx, 0x3c
    rcx = t111;

    // 0x142add503: mov rax, rsi
    rax = v7083;

    // 0x142add506: shr rax, 0x20
    rax = t112;

    // 0x142add50a: shr rax, cl
    rax = t113;

    // 0x142add517: mov r8, r9
    r8 = v7072;

    // 0x142add51a: mov r10, r9
    r10 = v7072;

    // 0x142add51d: xor r8, rdi
    r8 = t114;

    // 0x142add520: imul r8, rdi
    r8 = t115;

    // 0x142add524: mov rcx, r8
    rcx = v7125;

    // 0x142add527: shr rcx, 0x3c
    rcx = t116;

    // 0x142add52b: mov r9, r8
    r9 = v7125;

    // 0x142add52e: shr r9, 0x20
    r9 = t117;

    // 0x142add532: shr r9, cl
    r9 = t118;

    // 0x142add535: xor rax, rsi
    rax = t119;

    // 0x142add538: imul rax, rdx
    rax = t120;

    // 0x142add53c: xor r9, r8
    r9 = t121;

    // 0x142add53f: imul r9, rdi
    r9 = t122;

    // 0x142add54d: mov rdi, r10
    rdi = v7116;

    // 0x142add550: xor rdi, rsi
    rdi = t123;

    // 0x142add553: imul rdi, rsi
    rdi = t124;

    // 0x142add557: mov rcx, rdi
    rcx = v7187;

    // 0x142add55a: shr rcx, 0x3c
    rcx = t125;

    // 0x142add55e: mov rdx, rdi
    rdx = v7187;

    // 0x142add561: shr rdx, 0x20
    rdx = t126;

    // 0x142add565: shr rdx, cl
    rdx = t127;

    // 0x142add568: xor rdx, rdi
    rdx = t128;

    // 0x142add56b: imul rdx, rsi
    rdx = t129;

    // 0x142add56f: xor rdx, rax
    rdx = t130;

    // 0x142add57c: mov rdi, r10
    rdi = v7116;

    // 0x142add57f: xor rdi, rsi
    rdi = t131;

    // 0x142add582: imul rdi, rsi
    rdi = t132;

    // 0x142add586: mov rcx, rdi
    rcx = v7245;

    // 0x142add589: shr rcx, 0x3c
    rcx = t133;

    // 0x142add58d: mov r8, rdi
    r8 = v7245;

    // 0x142add590: shr r8, 0x20
    r8 = t134;

    // 0x142add594: shr r8, cl
    r8 = t135;

    // 0x142add5a1: xor rcx, rdx
    rcx = t136;

    // 0x142add5a4: xor r8, rdi
    r8 = t137;

    // 0x142add5a7: imul r8, rsi
    r8 = t138;

    // 0x142add5ab: xor r8, rax
    r8 = t139;

    // 0x142add5b8: xor rdi, r8
    rdi = t140;

    // 0x142add5bb: xor r9, rax
    r9 = t141;

    // 0x142add5cf: add rsi, r9
    rsi = t142;

    // 0x142add5d4: or rdi, rcx
    rdi = t143;

    // 0x142add5d7: sete dl
    rdx = t144;

    // 0x142add5e4: mov r8, r10
    r8 = v7116;

    // 0x142add5e7: xor r8, rdi
    r8 = t145;

    // 0x142add5ea: imul r8, rdi
    r8 = t146;

    // 0x142add5ee: mov rcx, r8
    rcx = v7365;

    // 0x142add5f1: shr rcx, 0x3c
    rcx = t147;

    // 0x142add5f5: mov r9, r8
    r9 = v7365;

    // 0x142add5f8: shr r9, 0x20
    r9 = t148;

    // 0x142add5fc: shr r9, cl
    r9 = t149;

    // 0x142add5ff: xor r9, r8
    r9 = t150;

    // 0x142add602: imul r9, rdi
    r9 = t151;

    // 0x142add606: xor r9, rax
    r9 = t152;

    // 0x142add618: mov rax, qword ptr [rbp - 0x40]
    rax = v5454;

    // 0x142add61c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5512;

    // 0x142add628: mov rax, qword ptr [rbp - 0x90]
    rax = v5473;

    // 0x142add62f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5527;

    // 0x142add648: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5815;

    // 0x142add650: sete cl
    rcx = t153;

    // 0x142add653: mov r10, rcx
    r10 = v7469;

    // 0x142add660: mov r9, r13
    r9 = v7467;

    // 0x142add663: xor r9, rdi
    r9 = v7473;

    // 0x142add66a: mov rcx, r9
    rcx = v7484;

    // 0x142add671: mov r8, r9
    r8 = v7484;

    // 0x142add67b: and r10d, edx
    r10 = t154;

    // 0x142add67e: mov r11, r10
    r11 = v7514;

    // 0x142add696: mov r9, r13
    r9 = v7467;

    // 0x142add699: xor r9, rdi
    r9 = v7545;

    // 0x142add6a0: mov rcx, r9
    rcx = v7556;

    // 0x142add6a7: mov rdx, r9
    rdx = v7556;

    // 0x142add6d2: mov r9, r13
    r9 = v7467;

    // 0x142add6d5: xor r9, r8
    r9 = v7612;

    // 0x142add6dc: mov rcx, r9
    rcx = v7623;

    // 0x142add6e3: mov r10, r9
    r10 = v7623;

    // 0x142add704: imul rsi, r11
    rsi = t155;

    // 0x142add721: sub r8, rsi
    r8 = t156;

    // 0x142add728: mov rbx, r9
    rbx = v7698;

    // 0x142add73c: mov r10, r13
    r10 = v7467;

    // 0x142add73f: xor r10, r9
    r10 = v7730;

    // 0x142add746: mov rcx, r10
    rcx = v7741;

    // 0x142add74d: mov r11, r10
    r11 = v7741;

    // 0x142add75e: mov r9, r14
    r9 = v6916;

    // 0x142add77a: mov r11, rdi
    r11 = v7814;

    // 0x142add78b: mov r10, r13
    r10 = v7467;

    // 0x142add78e: xor r10, r9
    r10 = v7820;

    // 0x142add795: mov rcx, r10
    rcx = v7831;

    // 0x142add79c: mov r14, r10
    r14 = v7831;

    // 0x142add7bb: add r8, rsi
    r8 = v7679;

    // 0x142add7be: mov rcx, r14
    rcx = v7889;

    // 0x142add7c1: sub rcx, r8
    rcx = t157;

    // 0x142add7ce: add rdx, rcx
    rdx = t158;

    // 0x142add7db: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4460;

    // 0x142add7e9: mov rcx, rdi
    rcx = v7946;

    // 0x142add7f0: mov r9, rdi
    r9 = v7946;

    // 0x142add7fe: add rdx, r8
    rdx = v7907;

    // 0x142add80c: mov rdi, r9
    rdi = v7998;

    // 0x142add816: mov rcx, r12
    rcx = v7015;

    // 0x142add819: mov r12, qword ptr [rbp - 0x10]
    r12 = v4777;

    // 0x142add82d: sub rsi, rdx
    rsi = t159;

    // 0x142add83b: sub rdi, rdx
    rdi = t160;

    // 0x142add83e: sub rdi, rsi
    rdi = v8063;

    // 0x142add84b: mov r9, qword ptr [rbp - 0x60]
    r9 = v4833;

    // 0x142add856: mov rcx, r9
    rcx = v8090;

    // 0x142add85d: mov r10, r9
    r10 = v8090;

    // 0x142add871: add rcx, rdi
    rcx = t161;

    // 0x142add88d: mov rax, r12
    rax = v8022;

    // 0x142add894: add rdi, rdx
    rdi = v7979;

    // 0x142add897: mov r8, r10
    r8 = v8140;

    // 0x142add89a: sub r8, rdx
    r8 = t162;

    // 0x142add89d: sub r8, rsi
    r8 = v8176;

    // 0x142add8a0: sub r8, rcx
    r8 = v8184;

    // 0x142add8a3: mov r9, r15
    r9 = v6924;

    // 0x142add8a9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2987;

    // 0x142add8ba: sub rdx, rdi
    rdx = t163;

    // 0x142add8c8: sub r8, rdx
    r8 = v8192;

    // 0x142add8d5: add rcx, r8
    rcx = t164;

    // 0x142add8d8: add rdi, qword ptr [rbp - 0x110]
    rdi = t165;

    // 0x142add8df: add rdi, rdx
    rdi = v8258;

    // 0x142add8ec: add rdx, rdi
    rdx = t166;

    // 0x142add8ef: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5442;

    // 0x142add8fd: add rdx, rcx
    rdx = v8276;

    // 0x142add904: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3145;

    // 0x142add90b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3106;

    // 0x142add912: sub r14, r11
    r14 = t167;

    // 0x142add915: mov r12, qword ptr [rbp - 0x48]
    r12 = v7514;

    // 0x142add919: mov rcx, r12
    rcx = v8339;

    // 0x142add91c: imul rcx, r14
    rcx = t168;

    // 0x142add920: mov rdx, r13
    rdx = v7467;

    // 0x142add923: lea rsi, [rcx + r11]
    rsi = t169;

    // 0x142add927: sub rdx, rsi
    rdx = t170;

    // 0x142add92a: mov r15, rbx
    r15 = v7719;

    // 0x142add938: add rcx, rdx
    rcx = v8343;

    // 0x142add93b: sub r14, rcx
    r14 = t171;

    // 0x142add947: mov r10, qword ptr [rbp - 0x30]
    r10 = v7433;

    // 0x142add94b: mov rdi, r10
    rdi = v8409;

    // 0x142add951: mov r8, qword ptr [rbp - 0x40]
    r8 = v7860;

    // 0x142add959: sub rdi, rsi
    rdi = t172;

    // 0x142add95c: sub rdi, rdx
    rdi = v8426;

    // 0x142add968: mov r9, r10
    r9 = v8409;

    // 0x142add96e: sub rdi, r8
    rdi = v8434;

    // 0x142add971: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8046;

    // 0x142add979: lea rcx, [rsi + rdx]
    rcx = v8349;

    // 0x142add981: add rcx, r10
    rcx = v8482;

    // 0x142add984: sub r14, r10
    r14 = v8384;

    // 0x142add987: sub r9, rsi
    r9 = t173;

    // 0x142add98a: sub r9, rdx
    r9 = v8502;

    // 0x142add98d: sub r9, r8
    r9 = v8510;

    // 0x142add990: sub r9, rdi
    r9 = v8518;

    // 0x142add993: mov rdx, r14
    rdx = v8494;

    // 0x142add996: mov rdi, rax
    rdi = v8162;

    // 0x142add99d: add rcx, rdx
    rcx = v8486;

    // 0x142add9a0: sub r9, rdx
    r9 = v8526;

    // 0x142add9a3: sub r14, rdx
    r14 = v8494;

    // 0x142add9a6: mov rax, qword ptr [rbp - 0x28]
    rax = v8223;

    // 0x142add9ae: add rcx, r9
    rcx = v8542;

    // 0x142add9b1: mov rdx, r14
    rdx = v8558;

    // 0x142add9b4: sub rdx, r9
    rdx = v8580;

    // 0x142add9b7: mov r14, qword ptr [rbp - 0x20]
    r14 = v8286;

    // 0x142add9bf: add rdx, rcx
    rdx = v8572;

    // 0x142add9c9: mov r10, qword ptr [rbp - 0x108]
    r10 = v2805;

    // 0x142add9d0: sub r10, r13
    r10 = v8615;

    // 0x142add9d3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4407;

    // 0x142add9da: sub rcx, r13
    rcx = v8625;

    // 0x142add9dd: or r12, r15
    r12 = v8339;

    // 0x142add9e7: mov r8, qword ptr [rbp - 0x40]
    r8 = v7860;

    // 0x142add9eb: or r12, r8
    r12 = v8635;

    // 0x142add9ee: imul r12, r10
    r12 = t174;

    // 0x142add9f2: mov rsi, rdi
    rsi = v8536;

    // 0x142add9f5: mov r9, rbx
    r9 = v8476;

    // 0x142add9f8: or rsi, rbx
    rsi = v8476;

    // 0x142add9fb: sub rcx, r12
    rcx = t175;

    // 0x142adda02: mov rsi, r10
    rsi = v8617;

    // 0x142adda05: sub rsi, r12
    rsi = t176;

    // 0x142adda08: lea rdx, [r12 + r13]
    rdx = v8662;

    // 0x142adda0c: add rdx, rcx
    rdx = v8699;

    // 0x142adda0f: sub rsi, rcx
    rsi = v8691;

    // 0x142adda12: mov rcx, r14
    rcx = v8590;

    // 0x142adda15: mov rbx, r14
    rbx = v8590;

    // 0x142adda18: mov r10, rax
    r10 = v8566;

    // 0x142adda1b: or rcx, rax
    rcx = v8566;

    // 0x142adda29: add rsi, rdx
    rsi = v8701;

    // 0x142adda33: mov dl, byte ptr [rbp - 0x38]
    rdx = t177;

    // 0x142adda36: mov sil, byte ptr [rbp - 0x68]
    rsi = t178;

    // 0x142adda3a: or dl, sil
    rdx = t179;

    // 0x142adda3d: mov ecx, esi
    rcx = t180;

    // 0x142adda3f: or sil, byte ptr [rbp - 0xa0]
    rsi = t181;

    // 0x142adda46: mov r14d, esi
    r14 = t182;

    // 0x142adda49: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3119;

    // 0x142adda50: sub rsi, r13
    rsi = v8788;

    // 0x142adda53: or cl, byte ptr [rbp - 1]
    rcx = t183;

    // 0x142adda64: mov r15, rdi
    r15 = v8536;

    // 0x142adda6b: or r15, rcx
    r15 = v8818;

    // 0x142adda84: mov rcx, rsi
    rcx = v8790;

    // 0x142adda87: imul rcx, rdx
    rcx = v8901;

    // 0x142adda8b: add rcx, r13
    rcx = v8903;

    // 0x142adda95: sub r11, r13
    r11 = v8327;

    // 0x142adda98: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4833;

    // 0x142adda9c: sub rdx, r13
    rdx = v8934;

    // 0x142addaa6: or rcx, r8
    rcx = v8946;

    // 0x142addaa9: imul rcx, r11
    rcx = v8926;

    // 0x142addaad: lea rax, [rcx + r13]
    rax = v8960;

    // 0x142addab1: sub rdx, rcx
    rdx = t184;

    // 0x142addab4: sub r11, rcx
    r11 = t185;

    // 0x142addab7: mov rcx, rdx
    rcx = v8966;

    // 0x142addabe: add rax, rcx
    rax = v8964;

    // 0x142addac1: sub r11, rcx
    r11 = v8974;

    // 0x142addac4: sub rdx, rcx
    rdx = v8966;

    // 0x142addac7: mov rcx, r11
    rcx = v8996;

    // 0x142addace: add rax, rcx
    rax = v8988;

    // 0x142addad1: sub rdx, rcx
    rdx = v9004;

    // 0x142addad4: sub r11, rcx
    r11 = v8996;

    // 0x142addadb: add rax, rdx
    rax = v9018;

    // 0x142addade: mov rcx, r11
    rcx = v9034;

    // 0x142addae1: sub rcx, rdx
    rcx = v9054;

    // 0x142addae8: add rcx, rax
    rcx = v9046;

    // 0x142addaf2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7433;

    // 0x142addaf8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3199;

    // 0x142addaff: or eax, esi
    rax = t186;

    // 0x142addb01: lea r15d, [rcx + rsi]
    r15 = t187;

    // 0x142addb05: mov r8, rcx
    r8 = v9087;

    // 0x142addb08: mov ecx, r15d
    rcx = t187;

    // 0x142addb0b: sub r15d, eax
    r15 = t188;

    // 0x142addb0e: mov edx, esi
    rdx = t189;

    // 0x142addb10: mov rdi, rsi
    rdi = v9091;

    // 0x142addb18: and edx, eax
    rdx = t190;

    // 0x142addb1a: and ecx, eax
    rcx = t191;

    // 0x142addb1c: and r15d, eax
    r15 = t192;

    // 0x142addb25: mov rsi, r8
    rsi = v9104;

    // 0x142addb28: mov r11, r8
    r11 = v9104;

    // 0x142addb2f: mov rax, rdi
    rax = v9120;

    // 0x142addb32: shr rax, 0x18
    rax = t193;

    // 0x142addb36: mov r14d, eax
    r14 = t194;

    // 0x142addb39: and r14d, r12d
    r14 = t195;

    // 0x142addb3c: lea r9d, [rsi + rax]
    r9 = t196;

    // 0x142addb40: or eax, esi
    rax = t197;

    // 0x142addb46: seta bl
    rbx = t198;

    // 0x142addb4f: seta r10b
    r10 = t199;

    // 0x142addb53: add r9d, ebx
    r9 = t200;

    // 0x142addb56: mov r8d, r9d
    r8 = t200;

    // 0x142addb59: and r8d, r12d
    r8 = t201;

    // 0x142addb5c: sub r9d, eax
    r9 = t202;

    // 0x142addb5f: sub r9d, r10d
    r9 = t203;

    // 0x142addb62: and r12d, r9d
    r12 = t204;

    // 0x142addb65: shl r9, 0x18
    r9 = t205;

    // 0x142addb69: or r15, r9
    r15 = t206;

    // 0x142addb6c: mov r9, rdi
    r9 = v9120;

    // 0x142addb6f: shr r9, 0x30
    r9 = t207;

    // 0x142addb73: mov rdx, r11
    rdx = v9152;

    // 0x142addb7c: or ecx, r9d
    rcx = t208;

    // 0x142addb82: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2954;

    // 0x142addb99: seta cl
    rcx = t209;

    // 0x142addba6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v6030;

    // 0x142addbad: mov r11, qword ptr [rbp - 0x158]
    r11 = v7051;

    // 0x142addbb8: add esi, ebx
    rsi = t210;

    // 0x142addbc3: sete r14b
    r14 = t211;

    // 0x142addbc7: and r14d, ebx
    r14 = t212;

    // 0x142addbca: or r14d, ecx
    r14 = t213;

    // 0x142addbd2: seta cl
    rcx = t214;

    // 0x142addbd5: add eax, r10d
    rax = t215;

    // 0x142addbd8: neg eax
    rax = t216;

    // 0x142addbe1: sete sil
    rsi = t217;

    // 0x142addbe5: and esi, r10d
    rsi = t218;

    // 0x142addbe8: or esi, ecx
    rsi = t219;

    // 0x142addbea: add esi, dword ptr [rbp - 0x60]
    rsi = t220;

    // 0x142addbed: imul esi, edi
    rsi = t221;

    // 0x142addbf0: add edx, r9d
    rdx = t222;

    // 0x142addbf3: add edx, r14d
    rdx = t223;

    // 0x142addbf6: add edx, esi
    rdx = t224;

    // 0x142addc02: and r15, rax
    r15 = t225;

    // 0x142addc05: shl rdx, 0x30
    rdx = t226;

    // 0x142addc09: or r15, rdx
    r15 = t227;

    // 0x142addc0c: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3225;

    // 0x142addc13: mov eax, r12d
    rax = t228;

    // 0x142addc16: mov r13, qword ptr [rbp - 0x30]
    r13 = v7433;

    // 0x142addc1a: or eax, r13d
    rax = t229;

    // 0x142addc1d: lea edi, [r12 + r13]
    rdi = t230;

    // 0x142addc21: mov r9d, edi
    r9 = t230;

    // 0x142addc24: sub edi, eax
    rdi = t231;

    // 0x142addc26: mov rax, qword ptr [rbp - 0xe0]
    rax = v3173;

    // 0x142addc2d: sub rax, r15
    rax = t232;

    // 0x142addc37: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8849;

    // 0x142addc3b: imul rcx, rax
    rcx = v9576;

    // 0x142addc48: mov eax, r12d
    rax = t233;

    // 0x142addc4b: and eax, esi
    rax = t234;

    // 0x142addc4d: and r9d, esi
    r9 = t235;

    // 0x142addc50: and edi, esi
    rdi = t236;

    // 0x142addc52: mov rcx, r12
    rcx = v9545;

    // 0x142addc55: shr rcx, 0x1c
    rcx = t237;

    // 0x142addc59: mov ebx, ecx
    rbx = t238;

    // 0x142addc5b: and ebx, esi
    rbx = t239;

    // 0x142addc5d: mov r8, r13
    r8 = v9550;

    // 0x142addc64: lea r10d, [r8 + rcx]
    r10 = t240;

    // 0x142addc68: or ecx, r8d
    rcx = t241;

    // 0x142addc70: seta dl
    rdx = t242;

    // 0x142addc78: seta al
    rax = t243;

    // 0x142addc7b: add r10d, edx
    r10 = t244;

    // 0x142addc7e: mov r9d, r10d
    r9 = t244;

    // 0x142addc81: and r9d, esi
    r9 = t245;

    // 0x142addc84: sub r10d, ecx
    r10 = t246;

    // 0x142addc87: sub r10d, eax
    r10 = t247;

    // 0x142addc8a: and esi, r10d
    rsi = t248;

    // 0x142addc8d: shl r10, 0x1c
    r10 = t249;

    // 0x142addc91: or rdi, r10
    rdi = t250;

    // 0x142addc98: shr r12, 0x38
    r12 = t251;

    // 0x142addc9f: or r11b, r12b
    r11 = t252;

    // 0x142addca2: mov r10, qword ptr [rbp - 0x50]
    r10 = v2954;

    // 0x142addcb4: seta bl
    rbx = t253;

    // 0x142addcb7: add r8d, edx
    r8 = t254;

    // 0x142addcc1: sete r8b
    r8 = t255;

    // 0x142addcc5: and dl, r8b
    rdx = t256;

    // 0x142addcc8: or dl, bl
    rdx = t257;

    // 0x142addccd: seta bl
    rbx = t258;

    // 0x142addcd0: add ecx, eax
    rcx = t259;

    // 0x142addcd2: neg ecx
    rcx = t260;

    // 0x142addcda: sete cl
    rcx = t261;

    // 0x142addcdd: and al, cl
    rax = t262;

    // 0x142addcdf: or al, bl
    rax = t263;

    // 0x142addce1: add al, r11b
    rax = t264;

    // 0x142addce4: mul r14b
    rax = t265;

    // 0x142addce7: add r13b, r12b
    r13 = t266;

    // 0x142addcea: add r13b, dl
    r13 = t267;

    // 0x142addcf7: and rcx, rdi
    rcx = t268;

    // 0x142addcfa: add r13b, al
    r13 = t269;

    // 0x142addcfd: movzx eax, r13b
    rax = t270;

    // 0x142addd01: shl rax, 0x38
    rax = t271;

    // 0x142addd05: or rcx, rax
    rcx = t272;

    // 0x142addd08: sub rcx, r15
    rcx = t273;

    // 0x142addd0b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9597;

    // 0x142addd0f: lea rax, [rdx + r15]
    rax = t274;

    // 0x142addd13: sub rcx, rdx
    rcx = t275;

    // 0x142addd16: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v9576;

    // 0x142addd1d: sub rdi, rdx
    rdi = t276;

    // 0x142addd20: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8223;

    // 0x142addd28: add rax, rcx
    rax = v9982;

    // 0x142addd2b: sub rdi, rcx
    rdi = v9994;

    // 0x142addd2e: mov r15, qword ptr [rbp - 0x20]
    r15 = v8286;

    // 0x142addd36: add rdi, rax
    rdi = v10008;

    // 0x142addd39: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3186;

    // 0x142addd40: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6895;

    // 0x142addd4a: mov rax, r8
    rax = v10042;

    // 0x142addd4d: imul rax, qword ptr [rbp - 0x48]
    rax = t277;

    // 0x142addd52: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6897;

    // 0x142addd59: sub rcx, rax
    rcx = t278;

    // 0x142addd5c: mov r13, qword ptr [rbp - 0x138]
    r13 = v7719;

    // 0x142addd67: add rcx, rax
    rcx = v10052;

    // 0x142addd6a: sub r8, rcx
    r8 = t279;

    // 0x142addd77: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3836;

    // 0x142addd82: sub rdx, rcx
    rdx = t280;

    // 0x142addd85: sub rax, rcx
    rax = t281;

    // 0x142addd88: mov r9, qword ptr [rbp - 0x100]
    r9 = v4407;

    // 0x142addd8f: sub r9, rcx
    r9 = t282;

    // 0x142addd92: add rcx, rsi
    rcx = t283;

    // 0x142addd95: sub rdx, rsi
    rdx = t284;

    // 0x142addd98: sub rax, rsi
    rax = t285;

    // 0x142addd9b: sub r9, rsi
    r9 = t286;

    // 0x142addd9e: mov r11, qword ptr [rbp - 0x40]
    r11 = v7860;

    // 0x142addda2: mov rsi, r11
    rsi = v10154;

    // 0x142addda9: sub rdx, rsi
    rdx = v10130;

    // 0x142adddac: mov r14, qword ptr [rbp - 0x18]
    r14 = v8046;

    // 0x142adddb4: sub rax, rsi
    rax = v10138;

    // 0x142adddb7: sub r9, rsi
    r9 = v10146;

    // 0x142adddba: add rsi, rdx
    rsi = v10172;

    // 0x142adddbd: sub rax, rdx
    rax = v10176;

    // 0x142adddc0: sub r9, rdx
    r9 = v10184;

    // 0x142adddc3: mov rdx, r9
    rdx = v10208;

    // 0x142adddc6: add rcx, rsi
    rcx = v10122;

    // 0x142adddc9: sub r8, rsi
    r8 = v10080;

    // 0x142adddcc: mov r10, qword ptr [rbp - 0x10]
    r10 = v8536;

    // 0x142adddd4: add rcx, rax
    rcx = v10218;

    // 0x142adddd7: sub rdx, rax
    rdx = v10216;

    // 0x142adddda: sub r8, rax
    r8 = v10226;

    // 0x142addddd: mov rax, rbx
    rax = v10002;

    // 0x142addde4: add rcx, rdx
    rcx = v10240;

    // 0x142addde7: sub r8, rdx
    r8 = v10256;

    // 0x142adddee: add r8, rcx
    r8 = v10270;

    // 0x142adddf1: or rax, r14
    rax = v10170;

    // 0x142adddf4: or rax, qword ptr [rbp - 0x140]
    rax = v8635;

    // 0x142adddfb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2805;

    // 0x142adde02: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3199;

    // 0x142adde09: sub rsi, rdx
    rsi = t287;

    // 0x142adde0c: or rax, r10
    rax = v10305;

    // 0x142adde0f: or rax, r15
    rax = v10324;

    // 0x142adde12: mov r14, r15
    r14 = v10024;

    // 0x142adde15: or rax, r11
    rax = v10331;

    // 0x142adde18: mov rbx, r11
    rbx = v10154;

    // 0x142adde1b: imul rax, rsi
    rax = t288;

    // 0x142adde1f: mov r9, qword ptr [rbp - 0x180]
    r9 = v4755;

    // 0x142adde2d: add rax, rdx
    rax = t289;

    // 0x142adde30: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3212;

    // 0x142adde37: sub rsi, rdx
    rsi = t290;

    // 0x142adde41: mov r12, qword ptr [rbp - 0x178]
    r12 = v2673;

    // 0x142adde48: mov r15, qword ptr [rbp - 0x78]
    r15 = v8308;

    // 0x142adde50: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8596;

    // 0x142adde5c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8907;

    // 0x142adde68: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8745;

    // 0x142adde74: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9068;

    // 0x142adde9b: setne al
    rax = t291;

    // 0x142adde9e: or al, byte ptr [rbp - 1]
    rax = t291;

    // 0x142addeac: or rcx, qword ptr [rbp - 0x150]
    rcx = v10507;

    // 0x142addeb3: imul rcx, rsi
    rcx = v10372;

    // 0x142addeb7: add rcx, rdx
    rcx = t292;

    // 0x142addecc: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3251;

    // 0x142addedb: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3238;

    // 0x142addef1: mov r11, qword ptr [rbp - 0x58]
    r11 = v2987;

    // 0x142addf0a: mov r11, qword ptr [rbp - 0x70]
    r11 = v8818;

    // 0x142addf17: mov rax, r11
    rax = v10619;

    // 0x142addf1a: mul r9
    rax = v10545;

    // 0x142addf1d: mov rdi, r8
    rdi = v10557;

    // 0x142addf20: imul rdi, r11
    rdi = v10633;

    // 0x142addf24: or rdx, rdi
    rdx = v10635;

    // 0x142addf3d: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3264;

    // 0x142addf44: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7450;

    // 0x142addf4b: sub rax, rcx
    rax = t293;

    // 0x142addf4e: imul rax, qword ptr [rbp - 0xa0]
    rax = v10688;

    // 0x142addf56: add rax, rcx
    rax = t294;

    // 0x142addf61: mov rsi, qword ptr [rbp - 0x170]
    rsi = v7310;

    // 0x142addf68: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7889;

    // 0x142addf6c: sub rcx, rsi
    rcx = t295;

    // 0x142addf79: add rax, rcx
    rax = t296;

    // 0x142addf80: lea rcx, [rsi + rax]
    rcx = v10719;

    // 0x142addf84: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7998;

    // 0x142addf8b: sub rdi, rcx
    rdi = t297;

    // 0x142addf98: add rdx, rdi
    rdx = t298;

    // 0x142addf9b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8140;

    // 0x142addfa2: sub rdi, rcx
    rdi = t299;

    // 0x142addfa9: sub rdi, rdx
    rdi = v10769;

    // 0x142addfb6: add rcx, rdi
    rcx = t300;

    // 0x142addfb9: add rsi, qword ptr [rbp - 0x110]
    rsi = t301;

    // 0x142addfc0: add rsi, rax
    rsi = v10799;

    // 0x142addfc3: add rsi, rdx
    rsi = v10807;

    // 0x142addfd0: add rax, rsi
    rax = t302;

    // 0x142addfd7: add rax, rcx
    rax = v10825;

    // 0x142addfec: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7514;

    // 0x142addff0: imul rax, rcx
    rax = t303;

    // 0x142addffe: imul rdx, rcx
    rdx = t304;

    // 0x142ade00c: add rcx, rdx
    rcx = t305;

    // 0x142ade013: sub rdx, rcx
    rdx = v10866;

    // 0x142ade020: add rsi, rdx
    rsi = t306;

    // 0x142ade027: sub rdx, rsi
    rdx = v10884;

    // 0x142ade034: add rdi, rdx
    rdi = t307;

    // 0x142ade03c: sub rdx, rdi
    rdx = v10906;

    // 0x142ade049: add r8, rdx
    r8 = t308;

    // 0x142ade050: sub rdx, r8
    rdx = v10928;

    // 0x142ade05d: add r9, rdx
    r9 = t309;

    // 0x142ade065: sub rdx, r9
    rdx = v10950;

    // 0x142ade072: add r10, rdx
    r10 = t310;

    // 0x142ade079: add rax, qword ptr [rbp - 0xd8]
    rax = t311;

    // 0x142ade080: add rax, rcx
    rax = v10994;

    // 0x142ade083: add rax, rsi
    rax = v11002;

    // 0x142ade086: add rax, rdi
    rax = v11010;

    // 0x142ade089: add rax, r8
    rax = v11018;

    // 0x142ade08c: add rax, r9
    rax = v11026;

    // 0x142ade08f: add rax, r10
    rax = v11034;

    // 0x142ade09c: add rcx, rax
    rcx = t312;

    // 0x142ade09f: add rcx, r15
    rcx = t313;

    // 0x142ade0a9: pop rbp
    rbp = v2057;

    // 0x1403fe912: mov rsp, r12
    rsp = v10387;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10402;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10415;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10428;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10441;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10030;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10290;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10362;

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
    rbx = v10520;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10700;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fe922: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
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
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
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
    *(uint8_t*)0x7fff001fee97 = t328;
    *(uint8_t*)0x7fff001fee96 = t329;
    *(uint8_t*)0x7fff001fee95 = t330;
    *(uint8_t*)0x7fff001fee94 = t331;
    *(uint8_t*)0x7fff001fee93 = t332;
    *(uint8_t*)0x7fff001fee92 = t333;
    *(uint8_t*)0x7fff001fee91 = t334;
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
    *(uint8_t*)0x7fff001feecf = t335;
    *(uint8_t*)0x7fff001feece = t336;
    *(uint8_t*)0x7fff001feecd = t337;
    *(uint8_t*)0x7fff001feecc = t338;
    *(uint8_t*)0x7fff001feecb = t339;
    *(uint8_t*)0x7fff001feeca = t340;
    *(uint8_t*)0x7fff001feec9 = t341;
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
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t363;
    *(uint8_t*)0x7fff001fef46 = t364;
    *(uint8_t*)0x7fff001fef45 = t365;
    *(uint8_t*)0x7fff001fef44 = t366;
    *(uint8_t*)0x7fff001fef43 = t367;
    *(uint8_t*)0x7fff001fef42 = t368;
    *(uint8_t*)0x7fff001fef41 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef97 = t377;
    *(uint8_t*)0x7fff001fef96 = t378;
    *(uint8_t*)0x7fff001fef95 = t379;
    *(uint8_t*)0x7fff001fef94 = t380;
    *(uint8_t*)0x7fff001fef93 = t381;
    *(uint8_t*)0x7fff001fef92 = t382;
    *(uint8_t*)0x7fff001fef91 = t383;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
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

    // 0x14042a491: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a0af95: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a0afa6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142adc785: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142adc793: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x142adc7a4: mov ebx, r15d
    *(bytes<0>*)<sym> = t398;

    // 0x142adc7a7: and ebx, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x142adc7a9: lea r10d, [r15 + 0x70]
    *(bytes<0>*)<sym> = t400;

    // 0x142adc7ad: and r10d, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x142adc7b7: mov eax, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x142adc7ba: and eax, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x142adc7c0: cmp r10d, 0x70
    *(bytes<0>*)<sym> = t404;

    // 0x142adc7c7: lea edx, [rax + r12]
    *(bytes<0>*)<sym> = t405;

    // 0x142adc7df: test edx, 0xffffff
    *(bytes<0>*)<sym> = t406;

    // 0x142adc7e9: and r8d, eax
    *(bytes<0>*)<sym> = t407;

    // 0x142adc7ec: add r8d, esi
    *(bytes<0>*)<sym> = t408;

    // 0x142adc814: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6401bf2c2446926d;

    // 0x142adc827: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6401bf2c2446926e;

    // 0x142adc830: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2987;

    // 0x142adc840: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6a2275ab9452e0d2;

    // 0x142adc846: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3019;

    // 0x142adc854: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6a2275ab9452e0d1;

    // 0x142adc85b: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142adc879: mov eax, r9d
    *(bytes<0>*)<sym> = t409;

    // 0x142adc894: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x7a;
    *(uint8_t*)0x7fff001fed26 = 0xde;
    *(uint8_t*)0x7fff001fed25 = 0xd4;
    *(uint8_t*)0x7fff001fed24 = 0x92;
    *(uint8_t*)0x7fff001fed23 = 0x4d;
    *(uint8_t*)0x7fff001fed22 = 0xa8;
    *(uint8_t*)0x7fff001fed21 = 0x18;
    *(uint64_t*)0x7fff001fed20 = v3093;

    // 0x142adc89f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t410;
    *(uint8_t*)0x7fff001fed6e = t411;
    *(uint8_t*)0x7fff001fed6d = t412;
    *(uint8_t*)0x7fff001fed6c = t413;
    *(uint8_t*)0x7fff001fed6b = t414;
    *(uint8_t*)0x7fff001fed6a = t415;
    *(uint8_t*)0x7fff001fed69 = t416;
    *(uint64_t*)0x7fff001fed68 = v3106;

    // 0x142adc8aa: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t417;
    *(uint8_t*)0x7fff001fed66 = t418;
    *(uint8_t*)0x7fff001fed65 = t419;
    *(uint8_t*)0x7fff001fed64 = t420;
    *(uint8_t*)0x7fff001fed63 = t421;
    *(uint8_t*)0x7fff001fed62 = t422;
    *(uint8_t*)0x7fff001fed61 = t423;
    *(uint64_t*)0x7fff001fed60 = v3119;

    // 0x142adc8b5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3132;

    // 0x142adc8c0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t424;
    *(uint8_t*)0x7fff001fed76 = t425;
    *(uint8_t*)0x7fff001fed75 = t426;
    *(uint8_t*)0x7fff001fed74 = t427;
    *(uint8_t*)0x7fff001fed73 = t428;
    *(uint8_t*)0x7fff001fed72 = t429;
    *(uint8_t*)0x7fff001fed71 = t430;
    *(uint64_t*)0x7fff001fed70 = v3145;

    // 0x142adc8d5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3160;

    // 0x142adc8e3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t431;
    *(uint8_t*)0x7fff001fed56 = t432;
    *(uint8_t*)0x7fff001fed55 = t433;
    *(uint8_t*)0x7fff001fed54 = t434;
    *(uint8_t*)0x7fff001fed53 = t435;
    *(uint8_t*)0x7fff001fed52 = t436;
    *(uint8_t*)0x7fff001fed51 = t437;
    *(uint64_t*)0x7fff001fed50 = v3173;

    // 0x142adc8f1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3186;

    // 0x142adc8ff: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t438;
    *(uint8_t*)0x7fff001fed86 = t439;
    *(uint8_t*)0x7fff001fed85 = t440;
    *(uint8_t*)0x7fff001fed84 = t441;
    *(uint8_t*)0x7fff001fed83 = t442;
    *(uint8_t*)0x7fff001fed82 = t443;
    *(uint8_t*)0x7fff001fed81 = t444;
    *(uint64_t*)0x7fff001fed80 = v3199;

    // 0x142adc90d: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t445;
    *(uint8_t*)0x7fff001fec96 = t446;
    *(uint8_t*)0x7fff001fec95 = t447;
    *(uint8_t*)0x7fff001fec94 = t448;
    *(uint8_t*)0x7fff001fec93 = t449;
    *(uint8_t*)0x7fff001fec92 = t450;
    *(uint8_t*)0x7fff001fec91 = t451;
    *(uint64_t*)0x7fff001fec90 = v3212;

    // 0x142adc91b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t452;
    *(uint8_t*)0x7fff001fed3e = t453;
    *(uint8_t*)0x7fff001fed3d = t454;
    *(uint8_t*)0x7fff001fed3c = t455;
    *(uint8_t*)0x7fff001fed3b = t456;
    *(uint8_t*)0x7fff001fed3a = t457;
    *(uint8_t*)0x7fff001fed39 = t458;
    *(uint64_t*)0x7fff001fed38 = v3225;

    // 0x142adc929: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3238;

    // 0x142adc937: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3251;

    // 0x142adc945: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t459;
    *(uint8_t*)0x7fff001fec7e = t460;
    *(uint8_t*)0x7fff001fec7d = t461;
    *(uint8_t*)0x7fff001fec7c = t462;
    *(uint8_t*)0x7fff001fec7b = t463;
    *(uint8_t*)0x7fff001fec7a = t464;
    *(uint8_t*)0x7fff001fec79 = t465;
    *(uint64_t*)0x7fff001fec78 = v3264;

    // 0x142adc94c: mov qword ptr [r11 + r10], r8
    *(uint64_t*)0x7fff001fed00 = v3059;

    // 0x142adc950: lea r10d, [r15 + 0x88]
    *(bytes<0>*)<sym> = t466;

    // 0x142adc95c: and r10d, edx
    *(bytes<0>*)<sym> = t467;

    // 0x142adc95f: cmp r10d, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x142adc962: mov eax, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x142adc965: adc eax, 0
    *(bytes<0>*)<sym> = t469;

    // 0x142adc972: and r8d, edx
    *(bytes<0>*)<sym> = t470;

    // 0x142adc97b: cmp r8d, edi
    *(bytes<0>*)<sym> = t471;

    // 0x142adc97e: mov eax, esi
    *(bytes<0>*)<sym> = t472;

    // 0x142adc984: movzx eax, ax
    *(bytes<0>*)<sym> = t473;
    *(bytes<0>*)<sym> = t474;

    // 0x142adc9c6: mov qword ptr [rax + r10], r8
    *(uint64_t*)0x7fff001fed00 = v3404;

    // 0x142adc9ca: lea eax, [r15 + 0x90]
    *(bytes<0>*)<sym> = t475;

    // 0x142adc9d1: and eax, r14d
    *(bytes<0>*)<sym> = t476;

    // 0x142adc9d4: cmp eax, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x142adc9d6: mov dword ptr [rbp - 0x20], ebx
    *(uint8_t*)0x7fff001fee13 = t478;
    *(uint8_t*)0x7fff001fee12 = t479;
    *(uint8_t*)0x7fff001fee11 = t480;
    *(uint32_t*)0x7fff001fee10 = v2812;

    // 0x142adc9d9: mov r8d, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x142adc9dc: adc r8d, 0
    *(bytes<0>*)<sym> = t481;

    // 0x142adc9ea: and r10d, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x142adc9ed: cmp r10d, edi
    *(bytes<0>*)<sym> = t483;

    // 0x142adc9f0: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint32_t*)0x7fff001fee20 = v2843;

    // 0x142adc9f3: mov r8d, esi
    *(bytes<0>*)<sym> = t472;

    // 0x142adc9fb: movzx r8d, r8w
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x142adca66: lea r8d, [r15 + 0x94]
    *(bytes<0>*)<sym> = t489;

    // 0x142adca72: and r8d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x142adca75: cmp r8d, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x142adca78: mov r11d, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x142adca7b: adc r11d, 0
    *(bytes<0>*)<sym> = t492;

    // 0x142adca89: and r14d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x142adca8c: cmp r14d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x142adca8f: mov r11d, esi
    *(bytes<0>*)<sym> = t472;

    // 0x142adca97: movzx r11d, r11w
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x142adcac0: mov qword ptr [r11 + r8], rdx
    *(uint64_t*)0x7fff001fed00 = v3651;

    // 0x142adcaff: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0xfc;
    *(uint8_t*)0x7fff001fec9a = 0x6e;
    *(uint8_t*)0x7fff001fec99 = 0x91;
    *(uint64_t*)0x7fff001fec98 = v3836;

    // 0x142adcb0c: lea eax, [r15 + r8]
    *(bytes<0>*)<sym> = t497;

    // 0x142adcb16: and eax, r11d
    *(bytes<0>*)<sym> = t498;

    // 0x142adcb1c: cmp eax, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x142adcb23: lea r8d, [r11 + r12]
    *(bytes<0>*)<sym> = t500;

    // 0x142adcb34: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t501;

    // 0x142adcb3f: and r14d, r11d
    *(bytes<0>*)<sym> = t502;

    // 0x142adcb42: add r14d, esi
    *(bytes<0>*)<sym> = t503;

    // 0x142adcb56: mov dword ptr [rbx + rax], ecx
    *(uint32_t*)0x7fff001fed00 = 0xfc6e916e;

    // 0x142adcb7d: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3824;

    // 0x142adcb8a: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t504;
    *(uint8_t*)0x7fff001fed2e = t505;
    *(uint8_t*)0x7fff001fed2d = t506;
    *(uint8_t*)0x7fff001fed2c = t507;
    *(uint8_t*)0x7fff001fed2b = t508;
    *(uint8_t*)0x7fff001fed2a = t509;
    *(uint8_t*)0x7fff001fed29 = t510;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x142adcb91: lea eax, [r15 + 0xa0]
    *(bytes<0>*)<sym> = t511;

    // 0x142adcb9d: and eax, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x142adcb9f: cmp eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t513;

    // 0x142adcba2: mov r8d, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x142adcba5: adc r8d, 0
    *(bytes<0>*)<sym> = t514;

    // 0x142adcbb3: and ebx, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x142adcbba: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t516;

    // 0x142adcbbd: mov edi, esi
    *(bytes<0>*)<sym> = t472;

    // 0x142adcbd3: movzx edi, di
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x142adcbfb: movdqu xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x9d;
    *(uint8_t*)0x7fff001fed06 = 0x44;
    *(uint8_t*)0x7fff001fed05 = 0x68;
    *(uint8_t*)0x7fff001fed04 = 0xcc;
    *(uint8_t*)0x7fff001fed03 = 0xfc;
    *(uint8_t*)0x7fff001fed02 = 0x6e;
    *(uint8_t*)0x7fff001fed01 = 0x91;
    *(uint128_t*)0x7fff001fed00 = 0x9d4468ccfc6e916e;

    // 0x142adcc00: lea eax, [r15 + 0x31]
    *(bytes<0>*)<sym> = t519;

    // 0x142adcc04: and eax, edx
    *(bytes<0>*)<sym> = t520;

    // 0x142adcc08: cmp eax, 0x31
    *(bytes<0>*)<sym> = t521;

    // 0x142adcc0f: add r12d, edi
    *(bytes<0>*)<sym> = t522;

    // 0x142adcc1f: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t523;

    // 0x142adcc2a: and r8d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x142adcc2d: add r8d, esi
    *(bytes<0>*)<sym> = t525;

    // 0x142adcd17: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4460;

    // 0x142adcd46: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x4;
    *(uint8_t*)0x7fff001fecae = 0x4b;
    *(uint8_t*)0x7fff001fecad = 0xa3;
    *(uint8_t*)0x7fff001fecac = 0x8e;
    *(uint8_t*)0x7fff001fecab = 0xd6;
    *(uint8_t*)0x7fff001fecaa = 0x50;
    *(uint8_t*)0x7fff001feca9 = 0xb1;
    *(uint64_t*)0x7fff001feca8 = v4575;

    // 0x142adcd5a: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4520;

    // 0x142adcd6b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x8;
    *(uint8_t*)0x7fff001feca6 = 0x3b;
    *(uint8_t*)0x7fff001feca5 = 0xd3;
    *(uint8_t*)0x7fff001feca4 = 0xaa;
    *(uint8_t*)0x7fff001feca3 = 0x47;
    *(uint8_t*)0x7fff001feca2 = 0x7e;
    *(uint8_t*)0x7fff001feca1 = 0x57;
    *(uint64_t*)0x7fff001feca0 = v4628;

    // 0x142adcd75: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x9d;
    *(uint8_t*)0x7fff001fed36 = 0x44;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0xcc;
    *(uint8_t*)0x7fff001fed33 = 0xfc;
    *(uint8_t*)0x7fff001fed32 = 0x6e;
    *(uint8_t*)0x7fff001fed31 = 0x91;
    *(uint64_t*)0x7fff001fed30 = v4407;

    // 0x142adcdd0: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x11;
    *(uint8_t*)0x7fff001fecb6 = 0x7a;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xbf;
    *(uint8_t*)0x7fff001fecb2 = 0xb8;
    *(uint8_t*)0x7fff001fecb1 = 0x70;
    *(uint64_t*)0x7fff001fecb0 = v4755;

    // 0x142adcde8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4777;

    // 0x142adce0b: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x1b;
    *(uint8_t*)0x7fff001fede6 = 0x3a;
    *(uint8_t*)0x7fff001fede5 = 0xc8;
    *(uint8_t*)0x7fff001fede4 = 0xa8;
    *(uint8_t*)0x7fff001fede3 = 0xc5;
    *(uint8_t*)0x7fff001fede2 = 0xb6;
    *(uint8_t*)0x7fff001fede1 = 0x94;
    *(uint64_t*)0x7fff001fede0 = v2954;

    // 0x142adcede: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4020db9fdfbf0329;

    // 0x142adcee4: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x142adcefa: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x9d;
    *(uint8_t*)0x7fff001fedd6 = 0x44;
    *(uint8_t*)0x7fff001fedd5 = 0x68;
    *(uint8_t*)0x7fff001fedd4 = 0xcc;
    *(uint64_t*)0x7fff001fedd0 = v4833;

    // 0x142adcf20: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v5001;

    // 0x142adcf33: cmp r14, rax
    *(bytes<0>*)<sym> = 0x486e90cc2eef5bcc;

    // 0x142adcf3c: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142adcf80: cmp r14, rax
    *(bytes<0>*)<sym> = 0x199fc5696e48ee6e;

    // 0x142adcf8b: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x142add024: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5454;

    // 0x142add032: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5473;

    // 0x142add051: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5512;

    // 0x142add059: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5527;

    // 0x142add074: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe1bc0ada7563b293;

    // 0x142add08a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe1bc0ada7563b294;

    // 0x142add0e9: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5584;

    // 0x142add12e: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5442;

    // 0x142add15d: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5815;

    // 0x142add211: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xad;
    *(uint8_t*)0x7fff001fed8e = 0xe5;
    *(uint8_t*)0x7fff001fed8d = 0x51;
    *(uint8_t*)0x7fff001fed8c = 0x26;
    *(uint8_t*)0x7fff001fed8b = 0xb;
    *(uint8_t*)0x7fff001fed8a = 0xec;
    *(uint8_t*)0x7fff001fed89 = 0xbe;
    *(uint64_t*)0x7fff001fed88 = v6030;

    // 0x142add2e3: cmp r10, r14
    *(bytes<0>*)<sym> = v6122;

    // 0x142add2e9: cmp rdi, r14
    *(bytes<0>*)<sym> = v6179;

    // 0x142add306: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142add312: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142add3ab: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142add3b3: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142add3f6: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142add400: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142add413: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142add420: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142add45a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xbb;
    *(uint8_t*)0x7fff001fecce = 0x7b;
    *(uint8_t*)0x7fff001feccd = 0x40;
    *(uint8_t*)0x7fff001feccc = 0xad;
    *(uint8_t*)0x7fff001feccb = 0xc3;
    *(uint8_t*)0x7fff001fecca = 0x7b;
    *(uint8_t*)0x7fff001fecc9 = 0xa6;
    *(uint64_t*)0x7fff001fecc8 = v6897;

    // 0x142add487: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v6895;

    // 0x142add4da: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v7051;

    // 0x142add5be: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t526;
    *(uint8_t*)0x7fff001fecc6 = t527;
    *(uint8_t*)0x7fff001fecc5 = t528;
    *(uint8_t*)0x7fff001fecc4 = t529;
    *(uint8_t*)0x7fff001fecc3 = t530;
    *(uint8_t*)0x7fff001fecc2 = t531;
    *(uint8_t*)0x7fff001fecc1 = t532;
    *(uint64_t*)0x7fff001fecc0 = v7310;

    // 0x142add615: cmp r9, rax
    *(bytes<0>*)<sym> = t533;

    // 0x142add624: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x9d;
    *(uint8_t*)0x7fff001fee06 = 0x44;
    *(uint8_t*)0x7fff001fee05 = 0x68;
    *(uint8_t*)0x7fff001fee04 = 0xcc;
    *(uint8_t*)0x7fff001fee03 = 0xfc;
    *(uint8_t*)0x7fff001fee02 = 0x6e;
    *(uint8_t*)0x7fff001fee01 = 0x91;
    *(uint64_t*)0x7fff001fee00 = v7433;

    // 0x142add637: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x9d;
    *(uint8_t*)0x7fff001feda6 = 0x44;
    *(uint8_t*)0x7fff001feda5 = 0x68;
    *(uint8_t*)0x7fff001feda4 = 0xcc;
    *(uint8_t*)0x7fff001feda3 = 0xfc;
    *(uint8_t*)0x7fff001feda2 = 0x6e;
    *(uint8_t*)0x7fff001feda1 = 0x91;
    *(uint64_t*)0x7fff001feda0 = v7450;

    // 0x142add67b: and r10d, edx
    *(bytes<0>*)<sym> = t534;

    // 0x142add681: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t535;
    *(uint8_t*)0x7fff001fedee = t536;
    *(uint8_t*)0x7fff001feded = t537;
    *(uint8_t*)0x7fff001fedec = t538;
    *(uint8_t*)0x7fff001fedeb = t539;
    *(uint8_t*)0x7fff001fedea = t540;
    *(uint8_t*)0x7fff001fede9 = t541;
    *(uint64_t*)0x7fff001fede8 = v7514;

    // 0x142add773: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x21e1abfe31c8aa5c;

    // 0x142add7a9: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7860;

    // 0x142add7b7: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x26;
    *(uint8_t*)0x7fff001fedb6 = 0xf8;
    *(uint8_t*)0x7fff001fedb5 = 0x47;
    *(uint8_t*)0x7fff001fedb4 = 0x6b;
    *(uint8_t*)0x7fff001fedb3 = 0xad;
    *(uint8_t*)0x7fff001fedb2 = 0x46;
    *(uint8_t*)0x7fff001fedb1 = 0x69;
    *(uint64_t*)0x7fff001fedb0 = v7889;

    // 0x142add80f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x78;
    *(uint8_t*)0x7fff001fed9e = 0x24;
    *(uint8_t*)0x7fff001fed9d = 0x3c;
    *(uint8_t*)0x7fff001fed9c = 0xd9;
    *(uint8_t*)0x7fff001fed9b = 0xbd;
    *(uint8_t*)0x7fff001fed9a = 0x15;
    *(uint8_t*)0x7fff001fed99 = 0x29;
    *(uint64_t*)0x7fff001fed98 = v7998;

    // 0x142add833: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8046;

    // 0x142add882: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xb8;
    *(uint8_t*)0x7fff001fedae = 0xa5;
    *(uint8_t*)0x7fff001fedad = 0xe7;
    *(uint8_t*)0x7fff001fedac = 0xf0;
    *(uint8_t*)0x7fff001fedab = 0x67;
    *(uint8_t*)0x7fff001fedaa = 0x6a;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v8140;

    // 0x142add8c0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8223;

    // 0x142add8f5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8286;

    // 0x142add900: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t542;
    *(uint8_t*)0x7fff001fedbe = t543;
    *(uint8_t*)0x7fff001fedbd = t544;
    *(uint8_t*)0x7fff001fedbc = t545;
    *(uint8_t*)0x7fff001fedbb = t546;
    *(uint8_t*)0x7fff001fedba = t547;
    *(uint8_t*)0x7fff001fedb9 = t548;
    *(uint64_t*)0x7fff001fedb8 = v8308;

    // 0x142add92d: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7719;

    // 0x142add9c2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t549;
    *(uint8_t*)0x7fff001fed6e = t550;
    *(uint8_t*)0x7fff001fed6d = t551;
    *(uint8_t*)0x7fff001fed6c = t552;
    *(uint8_t*)0x7fff001fed6b = t553;
    *(uint8_t*)0x7fff001fed6a = t554;
    *(uint8_t*)0x7fff001fed69 = t555;
    *(uint64_t*)0x7fff001fed68 = v8596;

    // 0x142add9e0: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = t556;
    *(uint8_t*)0x7fff001fecf6 = t557;
    *(uint8_t*)0x7fff001fecf5 = t558;
    *(uint8_t*)0x7fff001fecf4 = t559;
    *(uint8_t*)0x7fff001fecf3 = t539;
    *(uint8_t*)0x7fff001fecf2 = t540;
    *(uint8_t*)0x7fff001fecf1 = t541;
    *(uint64_t*)0x7fff001fecf0 = v8635;

    // 0x142adda1e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8723;

    // 0x142adda2c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t560;
    *(uint8_t*)0x7fff001fecee = t561;
    *(uint8_t*)0x7fff001feced = t562;
    *(uint8_t*)0x7fff001fecec = t563;
    *(uint8_t*)0x7fff001feceb = t564;
    *(uint8_t*)0x7fff001fecea = t565;
    *(uint8_t*)0x7fff001fece9 = t566;
    *(uint64_t*)0x7fff001fece8 = v8745;

    // 0x142adda3d: mov ecx, esi
    *(bytes<0>*)<sym> = t567;

    // 0x142adda46: mov r14d, esi
    *(bytes<0>*)<sym> = t568;

    // 0x142adda59: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8805;

    // 0x142adda60: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8818;

    // 0x142adda67: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8536;

    // 0x142adda6e: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v8849;

    // 0x142adda7d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8883;

    // 0x142adda8e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t569;
    *(uint8_t*)0x7fff001fed66 = t570;
    *(uint8_t*)0x7fff001fed65 = t571;
    *(uint8_t*)0x7fff001fed64 = t572;
    *(uint8_t*)0x7fff001fed63 = t573;
    *(uint8_t*)0x7fff001fed62 = t574;
    *(uint8_t*)0x7fff001fed61 = t575;
    *(uint64_t*)0x7fff001fed60 = v8907;

    // 0x142addaeb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t576;
    *(uint8_t*)0x7fff001fed76 = t577;
    *(uint8_t*)0x7fff001fed75 = t578;
    *(uint8_t*)0x7fff001fed74 = t579;
    *(uint8_t*)0x7fff001fed73 = t580;
    *(uint8_t*)0x7fff001fed72 = t581;
    *(uint8_t*)0x7fff001fed71 = t582;
    *(uint64_t*)0x7fff001fed70 = v9068;

    // 0x142addaff: or eax, esi
    *(bytes<0>*)<sym> = t583;

    // 0x142addb01: lea r15d, [rcx + rsi]
    *(bytes<0>*)<sym> = t584;

    // 0x142addb0b: sub r15d, eax
    *(bytes<0>*)<sym> = t585;

    // 0x142addb0e: mov edx, esi
    *(bytes<0>*)<sym> = t586;

    // 0x142addb18: and edx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x142addb1a: and ecx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x142addb1c: and r15d, eax
    *(bytes<0>*)<sym> = t589;

    // 0x142addb36: mov r14d, eax
    *(bytes<0>*)<sym> = t590;

    // 0x142addb39: and r14d, r12d
    *(bytes<0>*)<sym> = t591;

    // 0x142addb3c: lea r9d, [rsi + rax]
    *(bytes<0>*)<sym> = t592;

    // 0x142addb40: or eax, esi
    *(bytes<0>*)<sym> = t593;

    // 0x142addb44: cmp edx, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x142addb4c: cmp r15d, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x142addb53: add r9d, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x142addb59: and r8d, r12d
    *(bytes<0>*)<sym> = t597;

    // 0x142addb5c: sub r9d, eax
    *(bytes<0>*)<sym> = t598;

    // 0x142addb5f: sub r9d, r10d
    *(bytes<0>*)<sym> = t599;

    // 0x142addb62: and r12d, r9d
    *(bytes<0>*)<sym> = t600;

    // 0x142addb7c: or ecx, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x142addb7f: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = t602;
    *(uint8_t*)0x7fff001fedd2 = t603;
    *(uint8_t*)0x7fff001fedd1 = t604;
    *(uint32_t*)0x7fff001fedd0 = v9305;

    // 0x142addb96: cmp r14d, r8d
    *(bytes<0>*)<sym> = t605;

    // 0x142addbb4: mov qword ptr [r14 + r13], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v9360;

    // 0x142addbb8: add esi, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x142addbbd: test esi, 0xffffff
    *(bytes<0>*)<sym> = t607;

    // 0x142addbc7: and r14d, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x142addbca: or r14d, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x142addbcf: cmp r12d, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x142addbd5: add eax, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x142addbd8: neg eax
    *(bytes<0>*)<sym> = t612;

    // 0x142addbdc: test eax, 0xffffff
    *(bytes<0>*)<sym> = t613;

    // 0x142addbe5: and esi, r10d
    *(bytes<0>*)<sym> = t614;

    // 0x142addbe8: or esi, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x142addbea: add esi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t616;

    // 0x142addbed: imul esi, edi
    *(bytes<0>*)<sym> = t617;

    // 0x142addbf0: add edx, r9d
    *(bytes<0>*)<sym> = t618;

    // 0x142addbf3: add edx, r14d
    *(bytes<0>*)<sym> = t619;

    // 0x142addbf6: add edx, esi
    *(bytes<0>*)<sym> = t620;

    // 0x142addc13: mov eax, r12d
    *(bytes<0>*)<sym> = t621;

    // 0x142addc1a: or eax, r13d
    *(bytes<0>*)<sym> = t622;

    // 0x142addc1d: lea edi, [r12 + r13]
    *(bytes<0>*)<sym> = t623;

    // 0x142addc24: sub edi, eax
    *(bytes<0>*)<sym> = t624;

    // 0x142addc30: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t625;
    *(uint8_t*)0x7fff001fed56 = t626;
    *(uint8_t*)0x7fff001fed55 = t627;
    *(uint8_t*)0x7fff001fed54 = t628;
    *(uint8_t*)0x7fff001fed53 = t629;
    *(uint8_t*)0x7fff001fed52 = t630;
    *(uint8_t*)0x7fff001fed51 = t631;
    *(uint64_t*)0x7fff001fed50 = v9576;

    // 0x142addc3f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t632;
    *(uint8_t*)0x7fff001fedfe = t633;
    *(uint8_t*)0x7fff001fedfd = t634;
    *(uint8_t*)0x7fff001fedfc = t635;
    *(uint8_t*)0x7fff001fedfb = t636;
    *(uint8_t*)0x7fff001fedfa = t637;
    *(uint8_t*)0x7fff001fedf9 = t638;
    *(uint64_t*)0x7fff001fedf8 = v9597;

    // 0x142addc48: mov eax, r12d
    *(bytes<0>*)<sym> = t621;

    // 0x142addc4b: and eax, esi
    *(bytes<0>*)<sym> = t639;

    // 0x142addc4d: and r9d, esi
    *(bytes<0>*)<sym> = t640;

    // 0x142addc50: and edi, esi
    *(bytes<0>*)<sym> = t641;

    // 0x142addc59: mov ebx, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x142addc5b: and ebx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x142addc64: lea r10d, [r8 + rcx]
    *(bytes<0>*)<sym> = t644;

    // 0x142addc68: or ecx, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x142addc6d: cmp eax, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x142addc75: cmp edi, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x142addc7b: add r10d, edx
    *(bytes<0>*)<sym> = t648;

    // 0x142addc81: and r9d, esi
    *(bytes<0>*)<sym> = t649;

    // 0x142addc84: sub r10d, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x142addc87: sub r10d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x142addc8a: and esi, r10d
    *(bytes<0>*)<sym> = t652;

    // 0x142addcb1: cmp ebx, r9d
    *(bytes<0>*)<sym> = t653;

    // 0x142addcb7: add r8d, edx
    *(bytes<0>*)<sym> = t654;

    // 0x142addcba: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t655;

    // 0x142addcca: cmp esi, r9d
    *(bytes<0>*)<sym> = t656;

    // 0x142addcd0: add ecx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x142addcd2: neg ecx
    *(bytes<0>*)<sym> = t658;

    // 0x142addcd4: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t659;

    // 0x142addcfd: movzx eax, r13b
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x142adde4c: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t662;
    *(uint8_t*)0x7fff001fee46 = t663;
    *(uint8_t*)0x7fff001fee45 = t664;
    *(uint8_t*)0x7fff001fee44 = t665;
    *(uint8_t*)0x7fff001fee43 = t666;
    *(uint8_t*)0x7fff001fee42 = t667;
    *(uint8_t*)0x7fff001fee41 = t668;
    *(uint64_t*)0x7fff001fee40 = v10389;

    // 0x142adde57: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t669;
    *(uint8_t*)0x7fff001fee4e = t670;
    *(uint8_t*)0x7fff001fee4d = t671;
    *(uint8_t*)0x7fff001fee4c = t672;
    *(uint8_t*)0x7fff001fee4b = t673;
    *(uint8_t*)0x7fff001fee4a = t674;
    *(uint8_t*)0x7fff001fee49 = t675;
    *(uint64_t*)0x7fff001fee48 = v10402;

    // 0x142adde63: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t676;
    *(uint8_t*)0x7fff001fee76 = t677;
    *(uint8_t*)0x7fff001fee75 = t678;
    *(uint8_t*)0x7fff001fee74 = t679;
    *(uint8_t*)0x7fff001fee73 = t680;
    *(uint8_t*)0x7fff001fee72 = t681;
    *(uint8_t*)0x7fff001fee71 = t682;
    *(uint64_t*)0x7fff001fee70 = v10415;

    // 0x142adde6f: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t683;
    *(uint8_t*)0x7fff001fee96 = t684;
    *(uint8_t*)0x7fff001fee95 = t685;
    *(uint8_t*)0x7fff001fee94 = t686;
    *(uint8_t*)0x7fff001fee93 = t687;
    *(uint8_t*)0x7fff001fee92 = t688;
    *(uint8_t*)0x7fff001fee91 = t689;
    *(uint64_t*)0x7fff001fee90 = v10428;

    // 0x142adde7b: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t690;
    *(uint8_t*)0x7fff001feece = t691;
    *(uint8_t*)0x7fff001feecd = t692;
    *(uint8_t*)0x7fff001feecc = t693;
    *(uint8_t*)0x7fff001feecb = t694;
    *(uint8_t*)0x7fff001feeca = t695;
    *(uint8_t*)0x7fff001feec9 = t696;
    *(uint64_t*)0x7fff001feec8 = v10441;

    // 0x142adde83: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t697;
    *(uint8_t*)0x7fff001fef2e = t698;
    *(uint8_t*)0x7fff001fef2d = t699;
    *(uint8_t*)0x7fff001fef2c = t700;
    *(uint8_t*)0x7fff001fef2b = t701;
    *(uint8_t*)0x7fff001fef2a = t702;
    *(uint8_t*)0x7fff001fef29 = t703;
    *(uint64_t*)0x7fff001fef28 = v10030;

    // 0x142adde8b: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t704;
    *(uint8_t*)0x7fff001fef36 = t705;
    *(uint8_t*)0x7fff001fef35 = t706;
    *(uint8_t*)0x7fff001fef34 = t707;
    *(uint8_t*)0x7fff001fef33 = t708;
    *(uint8_t*)0x7fff001fef32 = t709;
    *(uint8_t*)0x7fff001fef31 = t710;
    *(uint64_t*)0x7fff001fef30 = v10290;

    // 0x142adde93: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t711;
    *(uint8_t*)0x7fff001fef46 = t712;
    *(uint8_t*)0x7fff001fef45 = t713;
    *(uint8_t*)0x7fff001fef44 = t714;
    *(uint8_t*)0x7fff001fef43 = t715;
    *(uint8_t*)0x7fff001fef42 = t716;
    *(uint8_t*)0x7fff001fef41 = t717;
    *(uint64_t*)0x7fff001fef40 = v10362;

    // 0x142addeba: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t718;
    *(uint8_t*)0x7fff001fef96 = t719;
    *(uint8_t*)0x7fff001fef95 = t720;
    *(uint8_t*)0x7fff001fef94 = t721;
    *(uint8_t*)0x7fff001fef93 = t722;
    *(uint8_t*)0x7fff001fef92 = t723;
    *(uint8_t*)0x7fff001fef91 = t724;
    *(uint64_t*)0x7fff001fef90 = v10520;

    // 0x142addf2d: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10654;

    // 0x142addf35: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10646;

    // 0x142addf59: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t725;
    *(uint8_t*)0x7fff001fefb6 = t726;
    *(uint8_t*)0x7fff001fefb5 = t727;
    *(uint8_t*)0x7fff001fefb4 = t728;
    *(uint8_t*)0x7fff001fefb3 = t729;
    *(uint8_t*)0x7fff001fefb2 = t730;
    *(uint8_t*)0x7fff001fefb1 = t731;
    *(uint64_t*)0x7fff001fefb0 = v10700;

    // 0x142addfda: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t732;
    *(uint8_t*)0x7fff001fefde = t733;
    *(uint8_t*)0x7fff001fefdd = t734;
    *(uint8_t*)0x7fff001fefdc = t735;
    *(uint8_t*)0x7fff001fefdb = t736;
    *(uint8_t*)0x7fff001fefda = t737;
    *(uint8_t*)0x7fff001fefd9 = t738;
    *(uint64_t*)0x7fff001fefd8 = v10837;

    // 0x1403fe915: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1403fe91a;

    // 0x1403fe922: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1403fe926;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t739;
    *(uint8_t*)0x600000000400 = t739;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t740;
    *(uint8_t*)0x600000000400 = t740;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t741;
    *(uint8_t*)0x600000000400 = t741;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t742;
    *(uint8_t*)0x600000000400 = t742;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t743;
    *(uint8_t*)0x600000000400 = t743;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t744;
    *(uint8_t*)0x600000000400 = t744;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t745;
    *(uint8_t*)0x600000000400 = t745;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t746;
    *(uint8_t*)0x600000000400 = t746;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t747;
    *(uint8_t*)0x600000000400 = t747;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t748;
    *(uint8_t*)0x600000000400 = t748;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t749;
    *(uint8_t*)0x600000000400 = t749;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t750;
    *(uint8_t*)0x600000000400 = t750;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t751;
    *(uint8_t*)0x600000000400 = t751;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t752;
    *(uint8_t*)0x600000000400 = t752;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t753;
    *(uint8_t*)0x600000000400 = t753;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t754;
    *(uint8_t*)0x600000000400 = t754;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t755;
    *(uint8_t*)0x600000000400 = t755;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t756;
    *(uint8_t*)0x600000000400 = t756;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t757;
    *(uint8_t*)0x600000000400 = t757;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t758;
    *(uint8_t*)0x600000000400 = t758;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t759;
    *(uint8_t*)0x600000000400 = t759;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t760;
    *(uint8_t*)0x600000000400 = t760;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t761;
    *(uint8_t*)0x600000000400 = t761;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t762;
    *(uint8_t*)0x600000000400 = t762;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t763;
    *(uint8_t*)0x600000000400 = t763;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t764;
    *(uint8_t*)0x600000000400 = t764;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t765;
    *(uint8_t*)0x600000000400 = t765;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t766;
    *(uint8_t*)0x600000000400 = t766;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t767;
    *(uint8_t*)0x600000000400 = t767;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t768;
    *(uint8_t*)0x600000000400 = t768;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t769;
    *(uint8_t*)0x600000000400 = t769;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t770;
    *(uint8_t*)0x600000000400 = t770;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t771;
    *(uint8_t*)0x600000000400 = t771;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t772;
    *(uint8_t*)0x600000000400 = t772;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t773;
    *(uint8_t*)0x600000000400 = t773;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t774;
    *(uint8_t*)0x600000000400 = t774;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t775;
    *(uint8_t*)0x600000000400 = t775;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t776;
    *(uint8_t*)0x600000000400 = t776;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t777;
    *(uint8_t*)0x600000000400 = t777;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t778;
    *(uint8_t*)0x600000000400 = t778;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t779;
    *(uint8_t*)0x600000000400 = t779;
```

# Devirtualized pseudocode — chain driver_1403be0ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403be0ca` |
| seed | `0xfbb284d9feab9522` |
| insns_emulated | `4000` |
| expected_insns | `2319` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2526e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2180 |
| raw mem_writes | 5298 |
| stmts after lifting | 4394 |
| constant-only writes before fold | 2549 |
| constant-only writes after fold  | 2549 |
| byte-stores coalesced | 218 |
| stmts killed by DCE | 1709 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25270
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
   t43 = concat(extract<63:8>(v4282), 0x0)
   t44 = (v4360 | v3741)
   t45 = (v4367 | v3513)
   t46 = (v4374 | v3633)
   t47 = (v4395 * v4388)
   t48 = (v4401 + v4397)
   t49 = (v4411 * v4388)
   t50 = (v4403 * v2055)
   t51 = (v4434 + v4413)
   t52 = (v4436 * v2403)
   t53 = (v4717 + v4284)
   t54 = (v4745 + v4737)
   t55 = (v4851 + v4299)
   t56 = (v4879 + v4871)
   t57 = (v4981 + v4303)
   t58 = (v5009 + v5001)
   t59 = (v5716 | v3495)
   t60 = concat(0x0, ((v5723 == 1) ? 0x1 : 0x0))
   t61 = (v5770 ^ v5768)
   t62 = (v5772 * v5768)
   t63 = (v5783 >> 0x3c)
   t64 = (v5792 >> 0x20)
   t65 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
   t66 = (v5801 ^ v5779)
   t67 = (v5830 * v5768)
   t68 = (v5837 ^ v3453)
   t69 = (v5859 - v5674)
   t70 = (v5917 + v5869)
   t71 = (v6138 * v6140)
   t72 = (v6191 - v6162)
   t73 = (v6193 + v6201)
   t74 = (v6217 - v6162)
   t75 = (v6237 + v6229)
   t76 = (v6146 - v6273)
   t77 = -(v6162)
   t78 = (v6142 - v6162)
   t79 = (v6713 - v6726)
   t80 = (v6722 - v6726)
   t81 = (v6750 - v6726)
   t82 = (v6183 - v6897)
   t83 = (v6899 + v6907)
   t84 = (v6919 - v6897)
   t85 = (v6943 + v6935)
   t86 = zext<?>(v7061)
   t87 = zext<?>(v7069)
   t88 = zext<?>(v7146)
   t89 = (v7161 >> 0x1c)
   t90 = zext<?>(v7188)
   t91 = zext<?>(v7191)
   t92 = concat(0x0, (((~(v7208) & ~(v7212)) == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, (((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v7233)
   t95 = zext<?>(v7244)
   t96 = zext<?>(v7252)
   t97 = zext<?>(v7261)
   t98 = zext<?>(v7270)
   t99 = (v7262 << 0x1c)
  t100 = (v7292 >> 0x38)
  t101 = concat(0x0, extract<7:0>(v7294))
  t102 = concat(0x0, (((~(v7319) & ~(v7323)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v7327)
  t104 = concat(extract<63:8>(v7328), ((v7341 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, ((((~(v7208) & ~(v7212)) == 1) ? 0x1 : 0x0) & ((v7341 == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, (((((~(v7208) & ~(v7212)) == 1) ? 0x1 : 0x0) & ((v7341 == 1) ? 0x1 : 0x0)) | (((~(v7319) & ~(v7323)) == 1) ? 0x1 : 0x0)))
  t107 = concat(extract<63:8>(v7328), (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v7386)
  t109 = zext<?>(v7395)
  t110 = concat(0x24ecec22787276, ((v7409 == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, (extract<7:0>(v7294) + (((((~(v7208) & ~(v7212)) == 1) ? 0x1 : 0x0) & ((v7341 == 1) ? 0x1 : 0x0)) | (((~(v7319) & ~(v7323)) == 1) ? 0x1 : 0x0))))
  t112 = concat(0x0, ((((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, (((((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, ((((((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7294)))
  t115 = concat(0x0, ((extract<7:0>(v7294) + (((((~(v7208) & ~(v7212)) == 1) ? 0x1 : 0x0) & ((v7341 == 1) ? 0x1 : 0x0)) | (((~(v7319) & ~(v7323)) == 1) ? 0x1 : 0x0))) - ((((((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7294))))
  t116 = (v7461 & v7285)
  t117 = zext<?>(v7471)
  t118 = (v7472 << 0x38)
  t119 = (v7463 | v7474)
  t120 = zext<?>(v7494)
  t121 = zext<?>(v7502)
  t122 = zext<?>(v7507)
  t123 = (v7523 - v7481)
  t124 = (v7481 + v7533)
  t125 = zext<?>(v7558)
  t126 = zext<?>(v7561)
  t127 = zext<?>(v7569)
  t128 = zext<?>(v7577)
  t129 = (v7594 >> 0x1d)
  t130 = zext<?>(v7603)
  t131 = zext<?>(v7606)
  t132 = zext<?>(v7614)
  t133 = zext<?>(v7617)
  t134 = concat(0x0, (((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7669)
  t136 = zext<?>(v7685)
  t137 = zext<?>(v7694)
  t138 = (v7686 << 0x1d)
  t139 = (v7578 | v7702)
  t140 = (v7723 >> 0x3a)
  t141 = concat(0x0, extract<7:0>(v7725))
  t142 = concat(extract<63:8>(v7607), 0x0)
  t143 = concat(0x0, (((~(v7784) & ~(v7788)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v7792)
  t145 = zext<?>(v7801)
  t146 = concat(extract<63:8>(v7802), ((v7815 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0) & ((v7815 == 1) ? 0x1 : 0x0)))
  t148 = concat(0x0, (((((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0) & ((v7815 == 1) ? 0x1 : 0x0)) | (((~(v7784) & ~(v7788)) == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((((((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0) & ((v7815 == 1) ? 0x1 : 0x0)) | (((~(v7784) & ~(v7788)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7725)))
  t150 = concat(0x0, (extract<7:0>(v7725) - ((((((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0) & ((v7815 == 1) ? 0x1 : 0x0)) | (((~(v7784) & ~(v7788)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7725))))
  t151 = (v7865 & v7709)
  t152 = zext<?>(v7875)
  t153 = (v7876 << 0x3a)
  t154 = (v7867 - v7548)
  t155 = (v7885 + v7878)
  t156 = (v7525 - v7909)
  t157 = (v7925 * v4537)
  t158 = (v7927 - v7548)
  t159 = (v8117 * v8109)
  t160 = (v8301 - v8295)
  t161 = zext<?>(v8350)
  t162 = zext<?>(v8353)
  t163 = zext<?>(v8361)
  t164 = (v8348 + v8370)
  t165 = (v8372 - v8362)
  t166 = (v8374 & v8410)
  t167 = (v8419 >> 0x22)
  t168 = (v8348 >> 0x21)
  t169 = zext<?>(v8435)
  t170 = zext<?>(v8451)
  t171 = (v8376 & v8410)
  t172 = zext<?>(v8475)
  t173 = zext<?>(v8484)
  t174 = (v8485 << 0x22)
  t175 = (v8493 | v8460)
  t176 = (v8507 * v8500)
  t177 = (v8500 - v8402)
  t178 = (v8509 - v8402)
  t179 = -(v8402)
  t180 = (v8575 - v8567)
  t181 = (v8692 - v8684)
  t182 = (v8702 + v8694)
  t183 = (v9334 + v9422)
  t184 = (v9336 + v9482)
  t185 = (v10081 - v9256)
  t186 = (v10083 + v10063)
  t187 = (v10099 + v10091)
  t188 = (v10135 - v9256)
  t189 = (v10115 + v10137)
  t190 = (v10145 - v10109)
  t191 = (v10161 + v10153)
  t192 = (v10173 + v10137)
  t193 = (v9256 + v10109)
  t194 = (v10180 - v10109)
  t195 = (v10224 + v10216)
  t196 = (v12481 - v12483)
  t197 = -(v12497)
  t198 = (v12600 + v12497)
  t199 = -(v12604)
  t200 = (v12717 - v12497)
  t201 = (v12719 + v12729)
  t202 = (v12747 - v12600)
  t203 = (v12708 - v12604)
  t204 = (v12765 - v12604)
  t205 = (v12837 + v12845)
  t206 = (v12863 - v12604)
  t207 = (v12907 + v12899)
  t208 = (v12978 - v12976)
  t209 = -(v13012)
  t210 = (v12980 - v13030)
  t211 = (v13012 + v13026)
  t212 = (v13048 - v13026)
  t213 = (v13062 - v13026)
  t214 = (v13340 - v13320)
  t215 = (v13346 + v12729)
  t216 = (v13354 + v13362)
  t217 = -(v13320)
  t218 = (v13388 + v13342)
  t219 = (v13424 + v13416)
  t220 = zext<?>(v13452)
  t221 = zext<?>(v13460)
  t222 = zext<?>(v13475)
  t223 = zext<?>(v13478)
  t224 = zext<?>(v13486)
  t225 = (v13501 >> 0x1e)
  t226 = zext<?>(v13512)
  t227 = zext<?>(v13515)
  t228 = zext<?>(v13534)
  t229 = zext<?>(v13537)
  t230 = concat(0x0, (((~(v13571) & ~(v13575)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v13589)
  t232 = zext<?>(v13605)
  t233 = zext<?>(v13614)
  t234 = (v13606 << 0x1e)
  t235 = (v13503 >> 0x3c)
  t236 = concat(0x0, extract<7:0>(v13636))
  t237 = concat(0x0, (((~(v13734) & ~(v13738)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v13805)
  t239 = zext<?>(v13814)
  t240 = concat(extract<63:8>(v13590), ((v13828 == 1) ? 0x1 : 0x0))
  t241 = concat(0x0, v13651)
  t242 = concat(0x0, ((((~(v13571) & ~(v13575)) == 1) ? 0x1 : 0x0) & ((v13828 == 1) ? 0x1 : 0x0)))
  t243 = concat(0x0, (((((~(v13571) & ~(v13575)) == 1) ? 0x1 : 0x0) & ((v13828 == 1) ? 0x1 : 0x0)) | (((~(v13734) & ~(v13738)) == 1) ? 0x1 : 0x0)))
  t244 = concat(0x0, ((((((~(v13571) & ~(v13575)) == 1) ? 0x1 : 0x0) & ((v13828 == 1) ? 0x1 : 0x0)) | (((~(v13734) & ~(v13738)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13636)))
  t245 = concat(0x0, (v13651 - ((((((~(v13571) & ~(v13575)) == 1) ? 0x1 : 0x0) & ((v13828 == 1) ? 0x1 : 0x0)) | (((~(v13734) & ~(v13738)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13636))))
  t246 = (v13878 & v13629)
  t247 = zext<?>(v13888)
  t248 = (v13889 << 0x3c)
  t249 = (v13880 | v13891)
  t250 = (v13905 * v13898)
  t251 = (v13898 + v13911)
  t252 = (v13907 + v13911)
  t253 = (v13921 - v13998)
  t254 = (v14058 - v13998)
  t255 = (v13998 + v9402)
  t256 = (v14096 + v14088)
  t257 = (v14285 * v14287)
  t258 = (v15307 * v15305)
  t259 = (v15313 >> 0x20)
  t260 = (v15322 >> 0x3c)
  t261 = (v15315 >> (zext<64>(extract<7:0>(v15324)) & 0x3f))
  t262 = (v15331 ^ v15309)
  t263 = (v15340 * v15305)
  t264 = (v15347 ^ v15301)
  t265 = (v15303 << 0x30)
  t266 = (v15358 | v15197)
  t267 = (v15372 * v15351)
  t268 = -(v15374)
  t269 = (v15390 * v15351)
  t270 = (v15396 ^ v15301)
  t271 = (v15398 ^ v15392)
  t272 = (v15412 * v15351)
  t273 = (v15418 - v15414)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v2403)
  t338 = extract<55:48>(v2403)
  t339 = extract<47:40>(v2403)
  t340 = extract<39:32>(v2403)
  t341 = extract<31:24>(v2403)
  t342 = extract<23:16>(v2403)
  t343 = extract<15:8>(v2403)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<31:0>(v3353)
  t359 = (v3457 >> 0x1f)
  t360 = extract<63:56>(v3461)
  t361 = extract<55:48>(v3461)
  t362 = extract<47:40>(v3461)
  t363 = extract<39:32>(v3461)
  t364 = extract<31:24>(v3460)
  t365 = extract<23:16>(v3460)
  t366 = extract<15:8>(v3460)
  t367 = extract<63:56>(v3495)
  t368 = extract<55:48>(v3495)
  t369 = extract<47:40>(v3495)
  t370 = extract<39:32>(v3495)
  t371 = extract<31:24>(v3495)
  t372 = extract<23:16>(v3495)
  t373 = extract<15:8>(v3495)
  t374 = extract<63:56>(v3353)
  t375 = extract<55:48>(v3353)
  t376 = extract<47:40>(v3353)
  t377 = extract<39:32>(v3353)
  t378 = extract<31:24>(v3353)
  t379 = extract<23:16>(v3353)
  t380 = extract<15:8>(v3353)
  t381 = extract<63:56>(v3453)
  t382 = extract<55:48>(v3453)
  t383 = extract<47:40>(v3453)
  t384 = extract<39:32>(v3453)
  t385 = extract<31:24>(v3453)
  t386 = extract<23:16>(v3453)
  t387 = extract<15:8>(v3453)
  t388 = extract<63:56>(v3615)
  t389 = extract<55:48>(v3615)
  t390 = extract<47:40>(v3615)
  t391 = extract<39:32>(v3615)
  t392 = extract<31:24>(v3615)
  t393 = extract<23:16>(v3615)
  t394 = extract<15:8>(v3615)
  t395 = (v3697 - v3704)
  t396 = extract<63:56>(v4284)
  t397 = extract<55:48>(v4284)
  t398 = extract<47:40>(v4284)
  t399 = extract<39:32>(v4284)
  t400 = extract<31:24>(v4284)
  t401 = extract<23:16>(v4284)
  t402 = extract<15:8>(v4284)
  t403 = extract<63:56>(v4419)
  t404 = extract<55:48>(v4419)
  t405 = extract<47:40>(v4419)
  t406 = extract<39:32>(v4419)
  t407 = extract<31:24>(v4419)
  t408 = extract<23:16>(v4419)
  t409 = extract<15:8>(v4419)
  t410 = extract<63:56>(v4444)
  t411 = extract<55:48>(v4444)
  t412 = extract<47:40>(v4444)
  t413 = extract<39:32>(v4444)
  t414 = extract<31:24>(v4444)
  t415 = extract<23:16>(v4444)
  t416 = extract<15:8>(v4444)
  t417 = extract<63:56>(v4472)
  t418 = extract<55:48>(v4472)
  t419 = extract<47:40>(v4472)
  t420 = extract<39:32>(v4472)
  t421 = extract<31:24>(v4472)
  t422 = extract<23:16>(v4472)
  t423 = extract<15:8>(v4472)
  t424 = extract<63:56>(v4485)
  t425 = extract<55:48>(v4485)
  t426 = extract<47:40>(v4485)
  t427 = extract<39:32>(v4485)
  t428 = extract<31:24>(v4485)
  t429 = extract<23:16>(v4485)
  t430 = extract<15:8>(v4485)
  t431 = extract<63:56>(v4511)
  t432 = extract<55:48>(v4511)
  t433 = extract<47:40>(v4511)
  t434 = extract<39:32>(v4511)
  t435 = extract<31:24>(v4511)
  t436 = extract<23:16>(v4511)
  t437 = extract<15:8>(v4511)
  t438 = extract<63:56>(v4524)
  t439 = extract<55:48>(v4524)
  t440 = extract<47:40>(v4524)
  t441 = extract<39:32>(v4524)
  t442 = extract<31:24>(v4524)
  t443 = extract<23:16>(v4524)
  t444 = extract<15:8>(v4524)
  t445 = extract<63:56>(v4537)
  t446 = extract<55:48>(v4537)
  t447 = extract<47:40>(v4537)
  t448 = extract<39:32>(v4537)
  t449 = extract<31:24>(v4537)
  t450 = extract<23:16>(v4537)
  t451 = extract<15:8>(v4537)
  t452 = extract<63:56>(v4550)
  t453 = extract<55:48>(v4550)
  t454 = extract<47:40>(v4550)
  t455 = extract<39:32>(v4550)
  t456 = extract<31:24>(v4550)
  t457 = extract<23:16>(v4550)
  t458 = extract<15:8>(v4550)
  t459 = extract<63:56>(v4563)
  t460 = extract<55:48>(v4563)
  t461 = extract<47:40>(v4563)
  t462 = extract<39:32>(v4563)
  t463 = extract<31:24>(v4563)
  t464 = extract<23:16>(v4563)
  t465 = extract<15:8>(v4563)
  t466 = extract<63:56>(v4576)
  t467 = extract<55:48>(v4576)
  t468 = extract<47:40>(v4576)
  t469 = extract<39:32>(v4576)
  t470 = extract<31:24>(v4576)
  t471 = extract<23:16>(v4576)
  t472 = extract<15:8>(v4576)
  t473 = extract<63:56>(v5841)
  t474 = extract<55:48>(v5841)
  t475 = extract<47:40>(v5841)
  t476 = extract<39:32>(v5841)
  t477 = extract<31:24>(v5841)
  t478 = extract<23:16>(v5841)
  t479 = extract<15:8>(v5841)
  t480 = extract<63:56>(v6423)
  t481 = extract<55:48>(v6423)
  t482 = extract<47:40>(v6423)
  t483 = extract<39:32>(v6423)
  t484 = extract<31:24>(v6423)
  t485 = extract<23:16>(v6423)
  t486 = extract<15:8>(v6423)
  t487 = extract<63:56>(v6878)
  t488 = extract<55:48>(v6878)
  t489 = extract<47:40>(v6878)
  t490 = extract<39:32>(v6878)
  t491 = extract<31:24>(v6878)
  t492 = extract<23:16>(v6878)
  t493 = extract<15:8>(v6878)
  t494 = extract<63:56>(v7036)
  t495 = extract<55:48>(v7036)
  t496 = extract<47:40>(v7036)
  t497 = extract<39:32>(v7036)
  t498 = extract<31:24>(v7036)
  t499 = extract<23:16>(v7036)
  t500 = extract<15:8>(v7036)
  t501 = extract<31:0>(v7059)
  t502 = (v7069 & 0xfffffff)
  t503 = extract<31:0>(v7163)
  t504 = -(v7146)
  t505 = (v7188 + extract<31:0>(v7214))
  t506 = (v7233 & 0xfffffff)
  t507 = (v7233 - v7191)
  t508 = (v7252 - extract<31:0>(v7231))
  t509 = (0xfffffff & v7261)
  t510 = -(v7244)
  t511 = (extract<31:0>(v7163) + extract<31:0>(v7214))
  t512 = (v7327 & 0xfffffff)
  t513 = (v7270 - v7244)
  t514 = (v7191 + extract<31:0>(v7231))
  t515 = -(v7386)
  t516 = (v7395 & 0xfffffff)
  t517 = ((extract<7:0>(v7294) + (((((~(v7208) & ~(v7212)) == 1) ? 0x1 : 0x0) & ((v7341 == 1) ? 0x1 : 0x0)) | (((~(v7319) & ~(v7323)) == 1) ? 0x1 : 0x0))) - ((((((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7294)))
  t518 = zext<?>(v7470)
  t519 = extract<31:0>(v7492)
  t520 = (v7502 - v7494)
  t521 = extract<63:56>(v7533)
  t522 = extract<55:48>(v7533)
  t523 = extract<47:40>(v7533)
  t524 = extract<39:32>(v7533)
  t525 = extract<31:24>(v7533)
  t526 = extract<23:16>(v7533)
  t527 = extract<15:8>(v7533)
  t528 = (v7558 & 0x1fffffff)
  t529 = (v7502 & 0x1fffffff)
  t530 = (v7507 & 0x1fffffff)
  t531 = extract<31:0>(v7596)
  t532 = (v7603 & 0x1fffffff)
  t533 = (v7577 - v7569)
  t534 = (v7614 & 0x1fffffff)
  t535 = -(extract<31:0>(v7657))
  t536 = (0x1fffffff & v7685)
  t537 = (v7694 - v7669)
  t538 = (v7617 + extract<31:0>(v7657))
  t539 = -(v7792)
  t540 = (v7801 & 0x1fffffff)
  t541 = (extract<7:0>(v7725) - ((((((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0) & ((v7815 == 1) ? 0x1 : 0x0)) | (((~(v7784) & ~(v7788)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7725)))
  t542 = zext<?>(v7874)
  t543 = extract<63:56>(v8033)
  t544 = extract<55:48>(v8033)
  t545 = extract<47:40>(v8033)
  t546 = extract<39:32>(v8033)
  t547 = extract<31:24>(v8033)
  t548 = extract<23:16>(v8033)
  t549 = extract<15:8>(v8033)
  t550 = extract<63:56>(v8046)
  t551 = extract<55:48>(v8046)
  t552 = extract<47:40>(v8046)
  t553 = extract<39:32>(v8046)
  t554 = extract<31:24>(v8046)
  t555 = extract<23:16>(v8046)
  t556 = extract<15:8>(v8046)
  t557 = extract<63:56>(v8072)
  t558 = extract<55:48>(v8072)
  t559 = extract<47:40>(v8072)
  t560 = extract<39:32>(v8072)
  t561 = extract<31:24>(v8072)
  t562 = extract<23:16>(v8072)
  t563 = extract<15:8>(v8072)
  t564 = extract<63:56>(v7975)
  t565 = extract<55:48>(v7975)
  t566 = extract<47:40>(v7975)
  t567 = extract<39:32>(v7975)
  t568 = extract<31:24>(v7975)
  t569 = extract<23:16>(v7975)
  t570 = extract<15:8>(v7975)
  t571 = extract<63:56>(v8210)
  t572 = extract<55:48>(v8210)
  t573 = extract<47:40>(v8210)
  t574 = extract<39:32>(v8210)
  t575 = extract<31:24>(v8210)
  t576 = extract<23:16>(v8210)
  t577 = extract<15:8>(v8210)
  t578 = extract<63:56>(v8268)
  t579 = extract<55:48>(v8268)
  t580 = extract<47:40>(v8268)
  t581 = extract<39:32>(v8268)
  t582 = extract<31:24>(v8268)
  t583 = extract<23:16>(v8268)
  t584 = extract<15:8>(v8268)
  t585 = extract<63:56>(v8329)
  t586 = extract<55:48>(v8329)
  t587 = extract<47:40>(v8329)
  t588 = extract<39:32>(v8329)
  t589 = extract<31:24>(v8329)
  t590 = extract<23:16>(v8329)
  t591 = extract<15:8>(v8329)
  t592 = extract<31:0>(v8348)
  t593 = (v8350 & 0x350c1014)
  t594 = (v8353 + v8353)
  t595 = (extract<31:0>(v8428) & 0x29228b63)
  t596 = (v8412 - v8370)
  t597 = (extract<31:0>(v8421) + zext<?>(v8445))
  t598 = (v8412 - v8460)
  t599 = (v8451 - (v8435 + zext<?>(v8469)))
  t600 = (v8475 + 0x149145b1)
  t601 = extract<63:56>(v8639)
  t602 = extract<55:48>(v8639)
  t603 = extract<47:40>(v8639)
  t604 = extract<39:32>(v8639)
  t605 = extract<31:24>(v8639)
  t606 = extract<23:16>(v8639)
  t607 = extract<15:8>(v8639)
  t608 = extract<63:56>(v8999)
  t609 = extract<55:48>(v8999)
  t610 = extract<47:40>(v8999)
  t611 = extract<39:32>(v8999)
  t612 = extract<31:24>(v8999)
  t613 = extract<23:16>(v8999)
  t614 = extract<15:8>(v8999)
  t615 = extract<63:56>(v9039)
  t616 = extract<55:48>(v9039)
  t617 = extract<47:40>(v9039)
  t618 = extract<39:32>(v9039)
  t619 = extract<31:24>(v9039)
  t620 = extract<23:16>(v9039)
  t621 = extract<15:8>(v9039)
  t622 = extract<63:56>(v9052)
  t623 = extract<55:48>(v9052)
  t624 = extract<47:40>(v9052)
  t625 = extract<39:32>(v9052)
  t626 = extract<31:24>(v9052)
  t627 = extract<23:16>(v9052)
  t628 = extract<15:8>(v9052)
  t629 = extract<63:56>(v9215)
  t630 = extract<55:48>(v9215)
  t631 = extract<47:40>(v9215)
  t632 = extract<39:32>(v9215)
  t633 = extract<31:24>(v9215)
  t634 = extract<23:16>(v9215)
  t635 = extract<15:8>(v9215)
  t636 = extract<63:56>(v9228)
  t637 = extract<55:48>(v9228)
  t638 = extract<47:40>(v9228)
  t639 = extract<39:32>(v9228)
  t640 = extract<31:24>(v9228)
  t641 = extract<23:16>(v9228)
  t642 = extract<15:8>(v9228)
  t643 = extract<63:56>(v9271)
  t644 = extract<55:48>(v9271)
  t645 = extract<47:40>(v9271)
  t646 = extract<39:32>(v9271)
  t647 = extract<31:24>(v9271)
  t648 = extract<23:16>(v9271)
  t649 = extract<15:8>(v9271)
  t650 = extract<63:56>(v9284)
  t651 = extract<55:48>(v9284)
  t652 = extract<47:40>(v9284)
  t653 = extract<39:32>(v9284)
  t654 = extract<31:24>(v9284)
  t655 = extract<23:16>(v9284)
  t656 = extract<15:8>(v9284)
  t657 = extract<63:56>(v9441)
  t658 = extract<55:48>(v9441)
  t659 = extract<47:40>(v9441)
  t660 = extract<39:32>(v9441)
  t661 = extract<31:24>(v9441)
  t662 = extract<23:16>(v9441)
  t663 = extract<15:8>(v9441)
  t664 = extract<63:56>(v9501)
  t665 = extract<55:48>(v9501)
  t666 = extract<47:40>(v9501)
  t667 = extract<39:32>(v9501)
  t668 = extract<31:24>(v9501)
  t669 = extract<23:16>(v9501)
  t670 = extract<15:8>(v9501)
  t671 = extract<63:56>(v12957)
  t672 = extract<55:48>(v12957)
  t673 = extract<47:40>(v12957)
  t674 = extract<39:32>(v12957)
  t675 = extract<31:24>(v12957)
  t676 = extract<23:16>(v12957)
  t677 = extract<15:8>(v12957)
  t678 = extract<31:0>(v13450)
  t679 = (v13475 & 0x3fffffff)
  t680 = (v13460 & 0x3fffffff)
  t681 = extract<31:0>(v13505)
  t682 = (v13512 & 0x3fffffff)
  t683 = -(v13486)
  t684 = (v13534 & 0x3fffffff)
  t685 = -(extract<31:0>(v13577))
  t686 = (0x3fffffff & v13605)
  t687 = extract<63:56>(v13636)
  t688 = extract<55:48>(v13636)
  t689 = extract<47:40>(v13636)
  t690 = extract<39:32>(v13636)
  t691 = extract<31:24>(v13636)
  t692 = extract<23:16>(v13636)
  t693 = extract<15:8>(v13636)
  t694 = (v13614 - v13589)
  t695 = extract<63:56>(v13755)
  t696 = extract<55:48>(v13755)
  t697 = extract<47:40>(v13755)
  t698 = extract<39:32>(v13755)
  t699 = extract<31:24>(v13755)
  t700 = extract<23:16>(v13755)
  t701 = extract<15:8>(v13755)
  t702 = extract<63:56>(v13168)
  t703 = extract<55:48>(v13168)
  t704 = extract<47:40>(v13168)
  t705 = extract<39:32>(v13168)
  t706 = extract<31:24>(v13168)
  t707 = extract<23:16>(v13168)
  t708 = extract<15:8>(v13168)
  t709 = extract<63:56>(v13438)
  t710 = extract<55:48>(v13438)
  t711 = extract<47:40>(v13438)
  t712 = extract<39:32>(v13438)
  t713 = extract<31:24>(v13438)
  t714 = extract<23:16>(v13438)
  t715 = extract<15:8>(v13438)
  t716 = (v13537 + extract<31:0>(v13577))
  t717 = -(v13805)
  t718 = (v13814 & 0x3fffffff)
  t719 = (v13651 - ((((((~(v13571) & ~(v13575)) == 1) ? 0x1 : 0x0) & ((v13828 == 1) ? 0x1 : 0x0)) | (((~(v13734) & ~(v13738)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13636)))
  t720 = zext<?>(v13887)
  t721 = extract<63:56>(v14106)
  t722 = extract<55:48>(v14106)
  t723 = extract<47:40>(v14106)
  t724 = extract<39:32>(v14106)
  t725 = extract<31:24>(v14106)
  t726 = extract<23:16>(v14106)
  t727 = extract<15:8>(v14106)
  t728 = extract<63:56>(v14297)
  t729 = extract<55:48>(v14297)
  t730 = extract<47:40>(v14297)
  t731 = extract<39:32>(v14297)
  t732 = extract<31:24>(v14297)
  t733 = extract<23:16>(v14297)
  t734 = extract<15:8>(v14297)
  t735 = extract<63:56>(v15179)
  t736 = extract<55:48>(v15179)
  t737 = extract<47:40>(v15179)
  t738 = extract<39:32>(v15179)
  t739 = extract<31:24>(v15179)
  t740 = extract<23:16>(v15179)
  t741 = extract<15:8>(v15179)
  t742 = extract<63:56>(v15187)
  t743 = extract<55:48>(v15187)
  t744 = extract<47:40>(v15187)
  t745 = extract<39:32>(v15187)
  t746 = extract<31:24>(v15187)
  t747 = extract<23:16>(v15187)
  t748 = extract<15:8>(v15187)
  t749 = extract<63:56>(v15219)
  t750 = extract<55:48>(v15219)
  t751 = extract<47:40>(v15219)
  t752 = extract<39:32>(v15219)
  t753 = extract<31:24>(v15219)
  t754 = extract<23:16>(v15219)
  t755 = extract<15:8>(v15219)
  t756 = extract<63:56>(v15217)
  t757 = extract<55:48>(v15217)
  t758 = extract<47:40>(v15217)
  t759 = extract<39:32>(v15217)
  t760 = extract<31:24>(v15217)
  t761 = extract<23:16>(v15217)
  t762 = extract<15:8>(v15217)
  t763 = extract<7:0>(v15365)
  t764 = (0x2 * extract<7:0>(v15365))
  t765 = (0x3 * extract<7:0>(v15365))
  t766 = (0x4 * extract<7:0>(v15365))
  t767 = (0x5 * extract<7:0>(v15365))
  t768 = (0x6 * extract<7:0>(v15365))
  t769 = (0x7 * extract<7:0>(v15365))
  t770 = (0x8 * extract<7:0>(v15365))
  t771 = (0x9 * extract<7:0>(v15365))
  t772 = (0xa * extract<7:0>(v15365))
  t773 = (0xb * extract<7:0>(v15365))
  t774 = (0xc * extract<7:0>(v15365))
  t775 = (0xd * extract<7:0>(v15365))
  t776 = (0xe * extract<7:0>(v15365))
  t777 = (0xf * extract<7:0>(v15365))
  t778 = (0x10 * extract<7:0>(v15365))
  t779 = (0x11 * extract<7:0>(v15365))
  t780 = (0x12 * extract<7:0>(v15365))
  t781 = (0x13 * extract<7:0>(v15365))
  t782 = (0x14 * extract<7:0>(v15365))
  t783 = (0x15 * extract<7:0>(v15365))
  t784 = (0x16 * extract<7:0>(v15365))
  t785 = (0x17 * extract<7:0>(v15365))
  t786 = (0x18 * extract<7:0>(v15365))
  t787 = (0x19 * extract<7:0>(v15365))
  t788 = (0x1a * extract<7:0>(v15365))
  t789 = (0x1b * extract<7:0>(v15365))
  t790 = (0x1c * extract<7:0>(v15365))
  t791 = (0x1d * extract<7:0>(v15365))
  t792 = (0x1e * extract<7:0>(v15365))
  t793 = (0x1f * extract<7:0>(v15365))
  t794 = (0x20 * extract<7:0>(v15365))
  t795 = (0x21 * extract<7:0>(v15365))
  t796 = (0x22 * extract<7:0>(v15365))
  t797 = (0x23 * extract<7:0>(v15365))
  t798 = (0x24 * extract<7:0>(v15365))
  t799 = (0x25 * extract<7:0>(v15365))
  t800 = (0x26 * extract<7:0>(v15365))
  t801 = (0x27 * extract<7:0>(v15365))
  t802 = (0x28 * extract<7:0>(v15365))
  t803 = (0x29 * extract<7:0>(v15365))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14106ec70: mov rax, qword ptr [r12]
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

    // 0x1416d9571: add r10, rax
    r10 = v3301;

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

    // 0x1416d98ce: or rdx, rcx
    rdx = v4316;

    // 0x1416d98d5: or r13, rdx
    r13 = v3211;

    // 0x1416d98d8: or r13, qword ptr [rbp - 0x68]
    r13 = t44;

    // 0x1416d98dc: or r13, qword ptr [rbp - 0x40]
    r13 = t45;

    // 0x1416d98e0: or r13, qword ptr [rbp - 0x20]
    r13 = t46;

    // 0x1416d98e4: or r13, qword ptr [rbp - 0x78]
    r13 = v4381;

    // 0x1416d98f2: imul rax, r13
    rax = t47;

    // 0x1416d9900: add rcx, rax
    rcx = t48;

    // 0x1416d990d: imul rax, r13
    rax = t49;

    // 0x1416d9911: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2673;

    // 0x1416d9918: imul rcx, qword ptr [r13 + 0x100]
    rcx = t50;

    // 0x1416d9931: add rcx, rax
    rcx = t51;

    // 0x1416d9934: imul rcx, qword ptr [r13 + 0x150]
    rcx = t52;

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
    rdx = v4616;

    // 0x1416d99ef: mov rcx, rax
    rcx = v4612;

    // 0x1416d99f5: mov r11, qword ptr [rbp - 0x110]
    r11 = v3232;

    // 0x1416d9a00: add r8, rsi
    r8 = v4652;

    // 0x1416d9a18: imul r12, r13
    r12 = v4222;

    // 0x1416d9a29: add r9, qword ptr [rbp - 0x98]
    r9 = t53;

    // 0x1416d9a34: sub r9, rdi
    r9 = v4725;

    // 0x1416d9a41: add rax, r9
    rax = t54;

    // 0x1416d9a44: mov rsi, rcx
    rsi = v4650;

    // 0x1416d9a4a: add r12, rdi
    r12 = v4757;

    // 0x1416d9a4d: mov rdi, r15
    rdi = v4314;

    // 0x1416d9a54: add r12, rax
    r12 = v4765;

    // 0x1416d9a68: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3230;

    // 0x1416d9a72: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3258;

    // 0x1416d9a89: mov rcx, rsi
    rcx = v4755;

    // 0x1416d9a8c: mov r8, rsi
    r8 = v4755;

    // 0x1416d9a8f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2792;

    // 0x1416d9aa0: add rcx, r10
    rcx = t55;

    // 0x1416d9aa7: sub rcx, rax
    rcx = v4859;

    // 0x1416d9ab4: add rsi, rcx
    rsi = t56;

    // 0x1416d9aba: add r15, rax
    r15 = v4889;

    // 0x1416d9ac1: mov r10, rdi
    r10 = v4773;

    // 0x1416d9ac4: add r15, rsi
    r15 = v4897;

    // 0x1416d9ad4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3188;

    // 0x1416d9aeb: imul rax, r13
    rax = v4940;

    // 0x1416d9b13: add r14, rbx
    r14 = t57;

    // 0x1416d9b1a: sub r14, rdi
    r14 = v4989;

    // 0x1416d9b27: add rcx, r14
    rcx = t58;

    // 0x1416d9b30: add r9, rdi
    r9 = v5027;

    // 0x1416d9b37: add r9, rcx
    r9 = v5035;

    // 0x1416d9b5b: mov rdi, rdx
    rdi = v4800;

    // 0x1416d9b72: mov rdx, r11
    rdx = v4660;

    // 0x1416d9b82: mov r14, rdi
    r14 = v5084;

    // 0x1416d9b88: sub rcx, rsi
    rcx = v5121;

    // 0x1416d9b9f: add rax, rsi
    rax = v5151;

    // 0x1416d9baf: add rcx, rdi
    rcx = v5169;

    // 0x1416d9bc3: mov r10, qword ptr [rbp - 8]
    r10 = v4676;

    // 0x1416d9bc7: mov rdi, r10
    rdi = v5198;

    // 0x1416d9bca: xor rdi, rsi
    rdi = v5196;

    // 0x1416d9bd1: mov rcx, rdi
    rcx = v5209;

    // 0x1416d9bd8: mov rax, rdi
    rax = v5209;

    // 0x1416d9bec: mov r9, r10
    r9 = v5198;

    // 0x1416d9bef: mov rbx, r10
    rbx = v5198;

    // 0x1416d9bf2: xor r9, r8
    r9 = v5238;

    // 0x1416d9bf9: mov rcx, r9
    rcx = v5251;

    // 0x1416d9c00: mov r10, r9
    r10 = v5251;

    // 0x1416d9c22: mov rdi, rbx
    rdi = v5242;

    // 0x1416d9c25: xor rdi, rsi
    rdi = v5302;

    // 0x1416d9c2c: mov rcx, rdi
    rcx = v5313;

    // 0x1416d9c33: mov r8, rdi
    r8 = v5313;

    // 0x1416d9c51: mov rdi, rbx
    rdi = v5242;

    // 0x1416d9c54: xor rdi, rsi
    rdi = v5360;

    // 0x1416d9c5b: mov rcx, rdi
    rcx = v5371;

    // 0x1416d9c62: mov r9, rdi
    r9 = v5371;

    // 0x1416d9cba: mov r9, rbx
    r9 = v5242;

    // 0x1416d9cbd: xor r9, r8
    r9 = v5480;

    // 0x1416d9cc4: mov rcx, r9
    rcx = v5491;

    // 0x1416d9ccb: mov r10, r9
    r10 = v5491;

    // 0x1416d9cfd: mov r10, qword ptr [rbp - 0x10]
    r10 = v2879;

    // 0x1416d9d01: xor r10, rax
    r10 = v5557;

    // 0x1416d9d08: mov rcx, r10
    rcx = v5568;

    // 0x1416d9d0f: mov r9, r10
    r9 = v5568;

    // 0x1416d9d39: mov rcx, r9
    rcx = v5626;

    // 0x1416d9d3c: sub rcx, rsi
    rcx = v5648;

    // 0x1416d9d4c: mov r11, qword ptr [rbp - 0x70]
    r11 = v3168;

    // 0x1416d9d50: imul rax, r11
    rax = v5660;

    // 0x1416d9d54: add rax, rsi
    rax = v5670;

    // 0x1416d9d71: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3615;

    // 0x1416d9d75: or rcx, qword ptr [rbp - 0x60]
    rcx = t59;

    // 0x1416d9d83: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4779;

    // 0x1416d9da4: sete cl
    rcx = t60;

    // 0x1416d9da9: mov r9, rdx
    r9 = v5759;

    // 0x1416d9db6: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3353;

    // 0x1416d9dbd: xor rdi, rdx
    rdi = t61;

    // 0x1416d9dc0: imul rdi, rdx
    rdi = t62;

    // 0x1416d9dc4: mov rcx, rdi
    rcx = v5779;

    // 0x1416d9dc7: shr rcx, 0x3c
    rcx = t63;

    // 0x1416d9dcb: mov r8, rdi
    r8 = v5779;

    // 0x1416d9dce: shr r8, 0x20
    r8 = t64;

    // 0x1416d9dd2: shr r8, cl
    r8 = t65;

    // 0x1416d9dd9: mov r10, qword ptr [rbp - 0x50]
    r10 = v3728;

    // 0x1416d9de4: xor r8, rdi
    r8 = t66;

    // 0x1416d9de7: imul r8, rdx
    r8 = t67;

    // 0x1416d9deb: xor r8, qword ptr [rbp - 0xa8]
    r8 = t68;

    // 0x1416d9df9: mov rdx, r8
    rdx = v5841;

    // 0x1416d9dfc: sub rdx, rax
    rdx = t69;

    // 0x1416d9dff: sub rdx, rsi
    rdx = v5861;

    // 0x1416d9e0c: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x1416d9e10: xor r9, r8
    r9 = v5877;

    // 0x1416d9e17: mov rcx, r9
    rcx = v5888;

    // 0x1416d9e1e: mov rdi, r9
    rdi = v5888;

    // 0x1416d9e32: add rcx, rdx
    rcx = t70;

    // 0x1416d9e4a: sub rdi, rsi
    rdi = v5949;

    // 0x1416d9e51: sub rdi, rcx
    rdi = v5957;

    // 0x1416d9e54: lea rcx, [rdx + rax]
    rcx = v5674;

    // 0x1416d9e65: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4316;

    // 0x1416d9e70: sub rdi, rsi
    rdi = v5967;

    // 0x1416d9e80: mov r13, qword ptr [rbp - 0x78]
    r13 = v4059;

    // 0x1416d9e88: add rcx, rsi
    rcx = v5975;

    // 0x1416d9e8b: add rcx, r8
    rcx = v6017;

    // 0x1416d9e9f: add rax, rdx
    rax = v6043;

    // 0x1416d9ea2: add rax, rsi
    rax = v6051;

    // 0x1416d9ea5: add rax, r8
    rax = v6059;

    // 0x1416d9eb5: mov rdx, rcx
    rdx = v6077;

    // 0x1416d9ec1: mov rax, rbx
    rax = v5242;

    // 0x1416d9ec7: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4329;

    // 0x1416d9ed2: add rdx, rdi
    rdx = v6085;

    // 0x1416d9ee3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4472;

    // 0x1416d9ee7: imul r10, rdx
    r10 = t71;

    // 0x1416d9eeb: sub rdx, rax
    rdx = v6140;

    // 0x1416d9eee: mov rsi, rdx
    rsi = v6146;

    // 0x1416d9ef1: mov r15, r11
    r15 = v5668;

    // 0x1416d9ef4: imul rsi, r11
    rsi = v6154;

    // 0x1416d9ef8: add rax, rsi
    rax = v6158;

    // 0x1416d9f05: mov r9, r14
    r9 = v5119;

    // 0x1416d9f0b: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x1416d9f12: mov rdi, r11
    rdi = v6183;

    // 0x1416d9f15: sub rdi, rax
    rdi = t72;

    // 0x1416d9f22: add rdi, rcx
    rdi = t73;

    // 0x1416d9f38: sub rcx, rax
    rcx = t74;

    // 0x1416d9f3b: sub rcx, rdi
    rcx = v6221;

    // 0x1416d9f48: add r8, rcx
    r8 = t75;

    // 0x1416d9f54: mov r9, qword ptr [rbp - 0x28]
    r9 = v5729;

    // 0x1416d9f5b: add rsi, rdi
    rsi = v6158;

    // 0x1416d9f5e: sub rdx, rsi
    rdx = t76;

    // 0x1416d9f61: sub r9, rax
    r9 = t77;

    // 0x1416d9f64: sub r10, rax
    r10 = t78;

    // 0x1416d9f67: add rax, rdi
    rax = v6162;

    // 0x1416d9f6a: sub r9, rdi
    r9 = v6289;

    // 0x1416d9f6d: sub r10, rdi
    r10 = v6297;

    // 0x1416d9f75: add rax, r8
    rax = v6305;

    // 0x1416d9f78: sub r9, r8
    r9 = v6313;

    // 0x1416d9f7b: sub rdx, r8
    rdx = v6281;

    // 0x1416d9f7e: sub r10, r8
    r10 = v6321;

    // 0x1416d9f85: mov r14, r12
    r14 = v5987;

    // 0x1416d9f88: add rax, r9
    rax = v6333;

    // 0x1416d9f8b: sub rdx, r9
    rdx = v6349;

    // 0x1416d9f8e: sub r10, r9
    r10 = v6357;

    // 0x1416d9f91: mov r9, r13
    r9 = v6011;

    // 0x1416d9f98: add rax, rdx
    rax = v6371;

    // 0x1416d9f9b: sub r10, rdx
    r10 = v6387;

    // 0x1416d9fa2: mov r12, rbx
    r12 = v6113;

    // 0x1416d9fa5: add r10, rax
    r10 = v6401;

    // 0x1416d9fb9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x1416d9fd5: mov rax, rsi
    rax = v6470;

    // 0x1416d9fdb: mov rdi, rax
    rdi = v6481;

    // 0x1416d9ff2: mov rax, rcx
    rax = v6446;

    // 0x1416d9ffa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4485;

    // 0x1416d9ffe: mov r13, qword ptr [rbp - 0x58]
    r13 = v5744;

    // 0x1416da002: sub rcx, r13
    rcx = v6517;

    // 0x1416da005: imul r15, rcx
    r15 = v6521;

    // 0x1416da009: mov r10, rcx
    r10 = v6521;

    // 0x1416da00c: add rax, rdi
    rax = v6486;

    // 0x1416da01f: add rcx, rax
    rcx = v6560;

    // 0x1416da022: add rdi, rdi
    rdi = v6553;

    // 0x1416da025: mov r8, rcx
    r8 = v6562;

    // 0x1416da028: sub rcx, rdi
    rcx = v6562;

    // 0x1416da02e: mov rdi, rax
    rdi = v6535;

    // 0x1416da041: mov rdx, rax
    rdx = v6535;

    // 0x1416da083: lea rcx, [r15 + r13]
    rcx = v6529;

    // 0x1416da087: sub rdi, rcx
    rdi = t79;

    // 0x1416da08a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5684;

    // 0x1416da092: sub rax, rcx
    rax = t80;

    // 0x1416da095: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4563;

    // 0x1416da09c: sub rdx, rcx
    rdx = t81;

    // 0x1416da09f: add rcx, rdi
    rcx = v6726;

    // 0x1416da0a2: sub rax, rdi
    rax = v6742;

    // 0x1416da0a5: sub rdx, rdi
    rdx = v6752;

    // 0x1416da0a8: add rdi, r15
    rdi = v6529;

    // 0x1416da0ab: mov rsi, r10
    rsi = v6533;

    // 0x1416da0b1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5812;

    // 0x1416da0b9: add rcx, rax
    rcx = v6760;

    // 0x1416da0bc: sub rdx, rax
    rdx = v6776;

    // 0x1416da0bf: sub rsi, rax
    rsi = v6794;

    // 0x1416da0c6: add rcx, rdx
    rcx = v6808;

    // 0x1416da0c9: sub rsi, rdx
    rsi = v6824;

    // 0x1416da0cc: mov rdx, r9
    rdx = v6395;

    // 0x1416da0cf: mov rax, r9
    rax = v6395;

    // 0x1416da0d2: or rax, r12
    rax = v6421;

    // 0x1416da0dd: add rsi, rcx
    rsi = v6836;

    // 0x1416da0e4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4511;

    // 0x1416da0eb: sub r11, rsi
    r11 = t82;

    // 0x1416da0f8: add r11, rax
    r11 = t83;

    // 0x1416da10e: sub rax, rsi
    rax = t84;

    // 0x1416da111: sub rax, r11
    rax = v6927;

    // 0x1416da11e: add r10, rax
    r10 = t85;

    // 0x1416da125: add r10, r11
    r10 = v6923;

    // 0x1416da128: mov r15, rdi
    r15 = v6802;

    // 0x1416da12b: or r15, rbx
    r15 = v6736;

    // 0x1416da12e: mov rcx, r15
    rcx = v6967;

    // 0x1416da131: mov rax, qword ptr [rbp - 0x30]
    rax = v4342;

    // 0x1416da135: or rcx, rax
    rcx = v6976;

    // 0x1416da138: mov rdi, rcx
    rdi = v6978;

    // 0x1416da13f: add rsi, r10
    rsi = v6897;

    // 0x1416da142: or rax, rdx
    rax = v6852;

    // 0x1416da150: add r10, rsi
    r10 = v6998;

    // 0x1416da15a: mov rbx, qword ptr [rbp - 8]
    rbx = v4676;

    // 0x1416da160: mov r11, qword ptr [rbp - 0x38]
    r11 = v4550;

    // 0x1416da164: or eax, r11d
    rax = t86;

    // 0x1416da167: lea r14d, [rbx + r11]
    r14 = t87;

    // 0x1416da16b: mov edx, r14d
    rdx = t87;

    // 0x1416da171: mov rax, qword ptr [rbp - 0x40]
    rax = v4498;

    // 0x1416da175: sub rax, r13
    rax = v7082;

    // 0x1416da178: mov r8, rdi
    r8 = v6985;

    // 0x1416da17b: or r8, r9
    r8 = v6395;

    // 0x1416da186: add rax, r13
    rax = v6519;

    // 0x1416da198: and edx, r13d
    rdx = t88;

    // 0x1416da19e: mov rax, r11
    rax = v7059;

    // 0x1416da1a1: shr rax, 0x1c
    rax = t89;

    // 0x1416da1a5: mov r9, rbx
    r9 = v7055;

    // 0x1416da1b2: lea r8d, [r9 + rax]
    r8 = t90;

    // 0x1416da1b6: or r9d, eax
    r9 = t91;

    // 0x1416da1be: seta r10b
    r10 = t92;

    // 0x1416da1c8: seta r12b
    r12 = t93;

    // 0x1416da1cc: add r8d, r10d
    r8 = t94;

    // 0x1416da1cf: mov edi, r8d
    rdi = t94;

    // 0x1416da1d2: and edi, r13d
    rdi = t95;

    // 0x1416da1d5: sub r8d, r9d
    r8 = t96;

    // 0x1416da1d8: sub r8d, r12d
    r8 = t97;

    // 0x1416da1db: and r13d, r8d
    r13 = t98;

    // 0x1416da1de: shl r8, 0x1c
    r8 = t99;

    // 0x1416da1e2: or r14, r8
    r14 = v7278;

    // 0x1416da1e5: mov rdx, r11
    rdx = v7059;

    // 0x1416da1e8: shr rdx, 0x38
    rdx = t100;

    // 0x1416da1f2: or sil, dl
    rsi = t101;

    // 0x1416da1f7: seta cl
    rcx = t102;

    // 0x1416da1fa: add eax, r10d
    rax = t103;

    // 0x1416da202: sete al
    rax = t104;

    // 0x1416da205: and r10b, al
    r10 = t105;

    // 0x1416da208: or r10b, cl
    r10 = t106;

    // 0x1416da20e: seta al
    rax = t107;

    // 0x1416da21b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5047;

    // 0x1416da222: mov r8, qword ptr [rbp - 0x98]
    r8 = v5177;

    // 0x1416da22d: add r9d, r12d
    r9 = t108;

    // 0x1416da230: neg r9d
    r9 = t109;

    // 0x1416da23a: sete cl
    rcx = t110;

    // 0x1416da23d: mov rdi, rbx
    rdi = v7301;

    // 0x1416da240: add dil, dl
    rdi = t101;

    // 0x1416da243: add dil, r10b
    rdi = t111;

    // 0x1416da246: and r12b, cl
    r12 = t112;

    // 0x1416da249: or r12b, al
    r12 = t113;

    // 0x1416da24c: add r12b, sil
    r12 = t114;

    // 0x1416da24f: sub dil, r12b
    rdi = t115;

    // 0x1416da25c: and r10, r14
    r10 = t116;

    // 0x1416da25f: movzx eax, dil
    rax = t117;

    // 0x1416da263: shl rax, 0x38
    rax = t118;

    // 0x1416da267: or r10, rax
    r10 = t119;

    // 0x1416da26a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5729;

    // 0x1416da270: mov rcx, r11
    rcx = v7059;

    // 0x1416da273: or eax, ecx
    rax = t120;

    // 0x1416da275: lea r14d, [rdx + r11]
    r14 = t121;

    // 0x1416da279: mov ecx, r14d
    rcx = t121;

    // 0x1416da27c: sub r14d, eax
    r14 = t122;

    // 0x1416da27f: or r15, qword ptr [rbp - 0x70]
    r15 = v3168;

    // 0x1416da283: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4537;

    // 0x1416da28a: sub r8, r10
    r8 = t123;

    // 0x1416da28d: imul r15, r8
    r15 = v7525;

    // 0x1416da295: add r10, r15
    r10 = t124;

    // 0x1416da29e: mov esi, r11d
    rsi = t125;

    // 0x1416da2a1: and esi, r9d
    rsi = t126;

    // 0x1416da2a4: and ecx, r9d
    rcx = t127;

    // 0x1416da2a7: and r14d, r9d
    r14 = t128;

    // 0x1416da2aa: mov r15, rdx
    r15 = v7488;

    // 0x1416da2b1: mov rax, r11
    rax = v7059;

    // 0x1416da2b4: shr rax, 0x1d
    rax = t129;

    // 0x1416da2b8: mov r11d, eax
    r11 = t130;

    // 0x1416da2bb: and r11d, r9d
    r11 = t131;

    // 0x1416da2be: lea ebx, [rdx + rax]
    rbx = t132;

    // 0x1416da2c1: or eax, edx
    rax = t133;

    // 0x1416da2d2: seta r13b
    r13 = t134;

    // 0x1416da2d6: add ebx, r12d
    rbx = t132;

    // 0x1416da2d9: mov edi, ebx
    rdi = t132;

    // 0x1416da2db: and edi, r9d
    rdi = t135;

    // 0x1416da2e0: sub ebx, r13d
    rbx = t136;

    // 0x1416da2e3: and r9d, ebx
    r9 = t137;

    // 0x1416da2e6: shl rbx, 0x1d
    rbx = t138;

    // 0x1416da2ea: or r14, rbx
    r14 = t139;

    // 0x1416da2f1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4550;

    // 0x1416da2f5: shr rsi, 0x3a
    rsi = t140;

    // 0x1416da2fc: or bl, sil
    rbx = t141;

    // 0x1416da302: seta r11b
    r11 = t142;

    // 0x1416da31b: seta dl
    rdx = t143;

    // 0x1416da31e: add eax, r13d
    rax = t144;

    // 0x1416da321: neg eax
    rax = t145;

    // 0x1416da328: sete al
    rax = t146;

    // 0x1416da32b: add r15b, sil
    r15 = t141;

    // 0x1416da32e: add r15b, r12b
    r15 = t141;

    // 0x1416da331: and r13b, al
    r13 = t147;

    // 0x1416da334: or r13b, dl
    r13 = t148;

    // 0x1416da337: add r13b, bl
    r13 = t149;

    // 0x1416da33a: sub r15b, r13b
    r15 = t150;

    // 0x1416da347: and rax, r14
    rax = t151;

    // 0x1416da34a: movzx ecx, r15b
    rcx = t152;

    // 0x1416da34e: shl rcx, 0x3a
    rcx = t153;

    // 0x1416da352: sub rax, r10
    rax = t154;

    // 0x1416da355: add rax, rcx
    rax = t155;

    // 0x1416da358: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4316;

    // 0x1416da363: mov rcx, qword ptr [rbp - 8]
    rcx = v7533;

    // 0x1416da367: add rcx, rax
    rcx = v7907;

    // 0x1416da36a: sub r8, rcx
    r8 = t156;

    // 0x1416da377: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t157;

    // 0x1416da37f: sub rdx, r10
    rdx = t158;

    // 0x1416da382: lea rcx, [r10 + rax]
    rcx = v7548;

    // 0x1416da386: sub rdx, rax
    rdx = v7931;

    // 0x1416da389: mov r10, qword ptr [rbp - 0x78]
    r10 = v4059;

    // 0x1416da391: add rcx, r8
    rcx = v7939;

    // 0x1416da394: sub rdx, r8
    rdx = v7941;

    // 0x1416da39f: add rdx, rcx
    rdx = v7955;

    // 0x1416da3c3: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3146;

    // 0x1416da3ca: or rsi, qword ptr [rbp - 0x148]
    rsi = v3066;

    // 0x1416da3d1: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1416da3d8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6119;

    // 0x1416da3e0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6423;

    // 0x1416da3ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6878;

    // 0x1416da3f5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7116;

    // 0x1416da3fe: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7036;

    // 0x1416da416: mov rdx, r9
    rdx = v8096;

    // 0x1416da419: mov r15, qword ptr [rbp - 0x10]
    r15 = v5684;

    // 0x1416da41d: or rdx, r15
    rdx = v8100;

    // 0x1416da420: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4550;

    // 0x1416da424: lea rsi, [rax + rbx]
    rsi = v8109;

    // 0x1416da436: imul rdi, rbx
    rdi = t159;

    // 0x1416da43a: add rdi, rax
    rdi = v8119;

    // 0x1416da43d: sub rdi, rdx
    rdi = v8123;

    // 0x1416da440: mov r11, qword ptr [rbp - 0x50]
    r11 = v5812;

    // 0x1416da448: sub rsi, rdx
    rsi = v8111;

    // 0x1416da44b: sub rsi, rdi
    rsi = v8145;

    // 0x1416da460: add rdx, r8
    rdx = v8167;

    // 0x1416da463: add rdx, rdi
    rdx = v8141;

    // 0x1416da466: add rdx, rsi
    rdx = v8161;

    // 0x1416da471: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4419;

    // 0x1416da480: add rax, qword ptr [rbp - 0xf0]
    rax = v4563;

    // 0x1416da487: or r9, r10
    r9 = v7949;

    // 0x1416da48a: or r9, qword ptr [rbp - 0x80]
    r9 = v6978;

    // 0x1416da492: add r9, r8
    r9 = v8167;

    // 0x1416da49d: mov rax, qword ptr [rbp - 0x128]
    rax = v4444;

    // 0x1416da4ac: mov rsi, rbx
    rsi = v8109;

    // 0x1416da4af: mov rax, qword ptr [rbp - 0x118]
    rax = v4593;

    // 0x1416da4b6: sub rsi, rax
    rsi = v8281;

    // 0x1416da4b9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3168;

    // 0x1416da4bd: imul rsi, rbx
    rsi = v8285;

    // 0x1416da4c1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3353;

    // 0x1416da4c8: sub rcx, rax
    rcx = v8299;

    // 0x1416da4cb: add rax, rsi
    rax = v8295;

    // 0x1416da4ce: sub rcx, rsi
    rcx = t160;

    // 0x1416da4d6: add rcx, rax
    rcx = v8309;

    // 0x1416da4e1: mov r10, qword ptr [rbp - 0x130]
    r10 = v4524;

    // 0x1416da4e8: mov eax, r10d
    rax = t161;

    // 0x1416da4eb: and eax, 0x350c1014
    rax = t162;

    // 0x1416da4f0: add eax, eax
    rax = t163;

    // 0x1416da4fc: lea rcx, [r10 + r8]
    rcx = t164;

    // 0x1416da500: mov rdi, rcx
    rdi = v8372;

    // 0x1416da503: sub rcx, rax
    rcx = t165;

    // 0x1416da506: mov r9, qword ptr [rbp - 0x138]
    r9 = v4576;

    // 0x1416da50d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5729;

    // 0x1416da511: sub r9, rsi
    r9 = v8384;

    // 0x1416da514: mov rax, rbx
    rax = v8293;

    // 0x1416da517: imul rax, r9
    rax = v8388;

    // 0x1416da51b: add rsi, rax
    rsi = v8398;

    // 0x1416da528: and rdi, r13
    rdi = t166;

    // 0x1416da52b: mov rdx, r10
    rdx = v8348;

    // 0x1416da52e: shr rdx, 0x22
    rdx = t167;

    // 0x1416da532: shr r10, 0x21
    r10 = t168;

    // 0x1416da536: and r10d, 0x29228b63
    r10 = t169;

    // 0x1416da540: adc edx, 0
    rdx = t170;

    // 0x1416da543: and rcx, r13
    rcx = t171;

    // 0x1416da549: sbb edx, r10d
    rdx = t172;

    // 0x1416da54c: add edx, 0x149145b1
    rdx = t173;

    // 0x1416da552: shl rdx, 0x22
    rdx = t174;

    // 0x1416da556: or rdx, rcx
    rdx = t175;

    // 0x1416da563: imul rcx, rdx
    rcx = t176;

    // 0x1416da567: sub rdx, rsi
    rdx = t177;

    // 0x1416da56e: sub rcx, rsi
    rcx = t178;

    // 0x1416da571: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5744;

    // 0x1416da575: sub rdi, rsi
    rdi = t179;

    // 0x1416da578: add rsi, rdx
    rsi = v8402;

    // 0x1416da57b: sub rcx, rdx
    rcx = v8525;

    // 0x1416da57e: sub rdi, rdx
    rdi = v8535;

    // 0x1416da581: add rdx, rax
    rdx = v8398;

    // 0x1416da584: mov rax, r9
    rax = v8388;

    // 0x1416da587: sub rax, rdx
    rax = t180;

    // 0x1416da58e: add rsi, rcx
    rsi = v8543;

    // 0x1416da591: mov rdx, rdi
    rdx = v8559;

    // 0x1416da594: sub rdx, rcx
    rdx = v8597;

    // 0x1416da597: sub rax, rcx
    rax = v8577;

    // 0x1416da59e: add rsi, rdx
    rsi = v8589;

    // 0x1416da5a1: sub rax, rdx
    rax = v8607;

    // 0x1416da5a9: add rax, rsi
    rax = v8619;

    // 0x1416da5b4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5436;

    // 0x1416da5bb: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5626;

    // 0x1416da5d2: imul rax, rbx
    rax = v8672;

    // 0x1416da5d9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5841;

    // 0x1416da5e0: sub rdx, rax
    rdx = t181;

    // 0x1416da5ed: add rcx, rdx
    rcx = t182;

    // 0x1416da5f4: mov r10, r11
    r10 = v8139;

    // 0x1416da5f7: add rcx, rax
    rcx = v8684;

    // 0x1416da618: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4329;

    // 0x1416da623: add rdx, rax
    rdx = v8746;

    // 0x1416da638: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5597;

    // 0x1416da65b: add rcx, rdx
    rcx = v8793;

    // 0x1416da65e: imul rcx, rbx
    rcx = v8795;

    // 0x1416da676: sub rdx, rsi
    rdx = v8807;

    // 0x1416da68a: sub rdx, rdi
    rdx = v8829;

    // 0x1416da69e: sub rdx, r8
    rdx = v8851;

    // 0x1416da6b3: sub rdx, r9
    rdx = v8873;

    // 0x1416da6c7: add rax, qword ptr [rbp - 0xf8]
    rax = v4077;

    // 0x1416da6d1: add rax, rsi
    rax = v8925;

    // 0x1416da6d4: add rax, rdi
    rax = v8933;

    // 0x1416da6d7: add rax, r8
    rax = v8941;

    // 0x1416da6da: add rax, r9
    rax = v8949;

    // 0x1416da6dd: add rax, r10
    rax = v8957;

    // 0x1416da6f8: pop rbp
    rbp = v2057;

    // 0x141b24b4e: mov rbp, rsp
    rbp = v9004;

    // 0x141b24b58: mov rax, qword ptr [r12]
    rax = v8020;

    // 0x141b24b63: mov rax, qword ptr [r12 + 8]
    rax = v8033;

    // 0x141b24b6c: mov rax, qword ptr [r12 + 0x30]
    rax = v8046;

    // 0x141b24b75: mov rax, qword ptr [r12 + 0x48]
    rax = v8059;

    // 0x141b24b7e: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141b24b86: mov r10, qword ptr [r12 + 0x198]
    r10 = v8760;

    // 0x141b24bad: mov r11, rcx
    r11 = v9108;

    // 0x141b24bb7: mov rsi, rcx
    rsi = v9112;

    // 0x141b24bbd: mov rax, rsi
    rax = v9116;

    // 0x141b24bd0: imul rdi, r11
    rdi = v9136;

    // 0x141b24bfe: mov r8, rax
    r8 = v9194;

    // 0x141b24c08: mov rax, qword ptr [r12 + 0x50]
    rax = v8072;

    // 0x141b24c11: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141b24c1d: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141b24c25: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b24c34: mov rax, qword ptr [r12 + 0x100]
    rax = v8210;

    // 0x141b24c3c: mov rdi, qword ptr [r12 + 0x120]
    rdi = v8249;

    // 0x141b24c4b: mov rdi, qword ptr [r12 + 0x150]
    rdi = v8268;

    // 0x141b24c5a: mov rdi, qword ptr [r12 + 0x158]
    rdi = v8329;

    // 0x141b24c8b: mov r14, qword ptr [r12 + 0xe8]
    r14 = v7975;

    // 0x141b24c93: mov rbx, qword ptr [r12 + 0x170]
    rbx = v8639;

    // 0x141b24cb6: mov rdi, rsi
    rdi = v9116;

    // 0x141b24cc9: imul r8, r11
    r8 = v9372;

    // 0x141b24cfb: add r14, r8
    r14 = t183;

    // 0x141b24d2d: add rbx, r8
    rbx = t184;

    // 0x141b24d96: mov rdi, rsi
    rdi = v9116;

    // 0x141b24da9: imul r8, r11
    r8 = v9635;

    // 0x141b24ddd: mov rdi, rsi
    rdi = v9116;

    // 0x141b24df0: imul r8, r11
    r8 = v9710;

    // 0x141b24e34: imul rdi, r11
    rdi = v9783;

    // 0x141b24e67: mov rdi, r9
    rdi = v9241;

    // 0x141b24e7d: imul rsi, r11
    rsi = v9866;

    // 0x141b24e81: mov rbx, r11
    rbx = v9110;

    // 0x141b24ea8: mov r11, rdi
    r11 = v9911;

    // 0x141b24eab: mov rdx, r13
    rdx = v9078;

    // 0x141b24ed5: add r8, rsi
    r8 = v9874;

    // 0x141b24f22: mov r15, rdi
    r15 = v9989;

    // 0x141b24f43: mov rdx, r9
    rdx = v9241;

    // 0x141b24f46: sub rdx, rax
    rdx = t185;

    // 0x141b24f49: add rdx, rcx
    rdx = t186;

    // 0x141b24f56: add rcx, rdx
    rcx = t187;

    // 0x141b24f59: imul rcx, rbx
    rcx = v10101;

    // 0x141b24f6a: mov r8, r13
    r8 = v9078;

    // 0x141b24f74: mov rsi, r13
    rsi = v9078;

    // 0x141b24f77: sub rsi, rax
    rsi = t188;

    // 0x141b24f7a: add rdx, rsi
    rdx = t189;

    // 0x141b24f7d: sub rdx, rcx
    rdx = t190;

    // 0x141b24f8a: add rdi, rdx
    rdi = t191;

    // 0x141b24f9a: add rdx, rsi
    rdx = t192;

    // 0x141b24f9d: add rax, rcx
    rax = t193;

    // 0x141b24fa0: sub rdx, rcx
    rdx = t194;

    // 0x141b24fa7: add rax, rdi
    rax = v10188;

    // 0x141b24faa: sub rdx, rdi
    rdx = v10196;

    // 0x141b24fb7: add rcx, rdx
    rcx = t195;

    // 0x141b24fcc: mov r13, r10
    r13 = v9080;

    // 0x141b24fef: imul rsi, rbx
    rsi = v10270;

    // 0x141b2502e: sub rax, rcx
    rax = v10341;

    // 0x141b25041: add rsi, rcx
    rsi = v10367;

    // 0x141b25044: mov r8, r15
    r8 = v10046;

    // 0x141b25052: add rsi, rdx
    rsi = v10375;

    // 0x141b25090: mov rcx, r9
    rcx = v9241;

    // 0x141b25093: mov r15, rdi
    r15 = v10238;

    // 0x141b25096: sub rcx, rdi
    rcx = v10457;

    // 0x141b2509c: imul rax, rbx
    rax = v10469;

    // 0x141b250b6: add rax, rdi
    rax = v10477;

    // 0x141b250bd: add rax, rdx
    rax = v10514;

    // 0x141b250c0: sub rsi, rdx
    rsi = v10506;

    // 0x141b250d4: add rcx, rax
    rcx = v10526;

    // 0x141b250e8: mov rdx, rdi
    rdx = v10238;

    // 0x141b250eb: xor rdx, rax
    rdx = v10575;

    // 0x141b250f2: mov rcx, rdx
    rcx = v10586;

    // 0x141b250f9: mov rsi, rdx
    rsi = v10586;

    // 0x141b2510d: mov r8, r15
    r8 = v10459;

    // 0x141b25110: xor r8, rdi
    r8 = v10615;

    // 0x141b25117: mov rcx, r8
    rcx = v10626;

    // 0x141b2511e: mov r9, r8
    r9 = v10626;

    // 0x141b25140: mov rdi, r15
    rdi = v10459;

    // 0x141b25143: xor rdi, rdx
    rdi = v10677;

    // 0x141b2514a: mov rcx, rdi
    rcx = v10688;

    // 0x141b25151: mov rax, rdi
    rax = v10688;

    // 0x141b2516f: mov rdi, r15
    rdi = v10459;

    // 0x141b25172: xor rdi, rdx
    rdi = v10735;

    // 0x141b25179: mov rcx, rdi
    rcx = v10746;

    // 0x141b25180: mov r8, rdi
    r8 = v10746;

    // 0x141b251d7: mov r8, r15
    r8 = v10459;

    // 0x141b251da: xor r8, rdi
    r8 = v10855;

    // 0x141b251e1: mov rcx, r8
    rcx = v10866;

    // 0x141b251e8: mov r9, r8
    r9 = v10866;

    // 0x141b251ef: shr r9, cl
    r9 = v10881;

    // 0x141b2520f: mov r9, rsi
    r9 = v10930;

    // 0x141b2521c: mov r8, r14
    r8 = v10013;

    // 0x141b2521f: xor r8, rsi
    r8 = v10934;

    // 0x141b25226: mov rcx, r8
    rcx = v10945;

    // 0x141b2522d: mov rdi, r8
    rdi = v10945;

    // 0x141b2524f: mov rsi, r14
    rsi = v10013;

    // 0x141b25252: xor rsi, rdx
    rsi = v11003;

    // 0x141b25259: mov rcx, rsi
    rcx = v11014;

    // 0x141b25260: mov r8, rsi
    r8 = v11014;

    // 0x141b25293: sub rsi, r11
    rsi = v11100;

    // 0x141b25296: imul rsi, rax
    rsi = v11102;

    // 0x141b252bf: mov rdi, r14
    rdi = v10013;

    // 0x141b252c2: mov rax, r14
    rax = v10013;

    // 0x141b252c5: xor rdi, rdx
    rdi = v11149;

    // 0x141b252cc: mov rcx, rdi
    rcx = v11162;

    // 0x141b252d3: mov r9, rdi
    r9 = v11162;

    // 0x141b25306: mov rdi, rax
    rdi = v11153;

    // 0x141b2530d: xor rdi, rdx
    rdi = v11225;

    // 0x141b25314: mov rcx, rdi
    rcx = v11247;

    // 0x141b2531b: mov r9, rdi
    r9 = v11247;

    // 0x141b25359: xor rax, rdi
    rax = v11338;

    // 0x141b25360: mov rcx, rax
    rcx = v11347;

    // 0x141b25367: mov r10, rax
    r10 = v11347;

    // 0x141b25382: add rsi, r11
    rsi = v11110;

    // 0x141b25385: mov rax, r10
    rax = v11387;

    // 0x141b253b2: mov r8, r15
    r8 = v10459;

    // 0x141b253b5: xor r8, rdx
    r8 = v11457;

    // 0x141b253bc: mov rcx, r8
    rcx = v11468;

    // 0x141b253c3: mov rax, r8
    rax = v11468;

    // 0x141b253cd: add r12, rsi
    r12 = v11405;

    // 0x141b253e1: mov r8, r15
    r8 = v10459;

    // 0x141b253e4: xor r8, rdx
    r8 = v11516;

    // 0x141b253eb: mov rcx, r8
    rcx = v11527;

    // 0x141b253f2: mov rsi, r8
    rsi = v11527;

    // 0x141b25403: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9913;

    // 0x141b25453: mov rdx, r15
    rdx = v10459;

    // 0x141b25456: xor rdx, rax
    rdx = v11650;

    // 0x141b2545d: mov rcx, rdx
    rcx = v11661;

    // 0x141b25464: mov r9, rdx
    r9 = v11661;

    // 0x141b2549e: mov rdx, r15
    rdx = v10459;

    // 0x141b254a8: xor rdx, rax
    rdx = v11734;

    // 0x141b254af: mov rcx, rdx
    rcx = v11756;

    // 0x141b254b6: mov r10, rdx
    r10 = v11756;

    // 0x141b254f9: xor r15, rax
    r15 = v11855;

    // 0x141b25500: mov rcx, r15
    rcx = v11864;

    // 0x141b25507: mov r10, r15
    r10 = v11864;

    // 0x141b25522: mov rax, r10
    rax = v11904;

    // 0x141b25528: sub rax, r8
    rax = v11924;

    // 0x141b25542: mov r14, qword ptr [rbp - 0xb8]
    r14 = v9243;

    // 0x141b25549: mov rdx, r14
    rdx = v11952;

    // 0x141b2554c: xor rdx, rax
    rdx = v11950;

    // 0x141b25553: mov rcx, rdx
    rcx = v11963;

    // 0x141b2555a: mov r15, rdx
    r15 = v11963;

    // 0x141b25561: shr r15, cl
    r15 = v11978;

    // 0x141b25571: mov r11, r14
    r11 = v11952;

    // 0x141b25574: xor r11, r10
    r11 = v11999;

    // 0x141b2557b: mov rcx, r11
    rcx = v12010;

    // 0x141b25582: mov rdx, r11
    rdx = v12010;

    // 0x141b255a4: mov r10, r14
    r10 = v11952;

    // 0x141b255a7: xor r10, rax
    r10 = v12061;

    // 0x141b255ae: mov rcx, r10
    rcx = v12072;

    // 0x141b255b5: mov r11, r10
    r11 = v12072;

    // 0x141b255f4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v10046;

    // 0x141b255fe: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9080;

    // 0x141b25609: add rdx, r12
    rdx = v11497;

    // 0x141b25639: mov r11, r14
    r11 = v11952;

    // 0x141b2563c: mov rsi, r14
    rsi = v11952;

    // 0x141b2563f: xor r11, r10
    r11 = v12220;

    // 0x141b25646: mov rcx, r11
    rcx = v12233;

    // 0x141b2564d: mov r14, r11
    r14 = v12233;

    // 0x141b25690: xor rsi, r9
    rsi = v12321;

    // 0x141b25697: mov rcx, rsi
    rcx = v12330;

    // 0x141b2569e: mov r11, rsi
    r11 = v12330;

    // 0x141b256b9: mov rcx, r11
    rcx = v12370;

    // 0x141b256bf: sub rcx, r8
    rcx = v12390;

    // 0x141b256c2: sub rcx, rdi
    rcx = v12398;

    // 0x141b256c5: sub rcx, rax
    rcx = v12406;

    // 0x141b256dc: add rdx, rax
    rdx = v12432;

    // 0x141b256f0: add rax, rsi
    rax = v12450;

    // 0x141b256fa: mov r13, qword ptr [rbp - 0x18]
    r13 = v9039;

    // 0x141b256fe: mov rax, qword ptr [rbp - 0x10]
    rax = v9215;

    // 0x141b25702: sub r13, rax
    r13 = t196;

    // 0x141b2570a: add r13, rax
    r13 = v12483;

    // 0x141b2570d: mov r11, rbx
    r11 = v12165;

    // 0x141b25719: mov rax, qword ptr [rbp - 0x60]
    rax = v11153;

    // 0x141b2572a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10459;

    // 0x141b25731: mov rcx, r15
    rcx = v12535;

    // 0x141b25737: add rcx, rcx
    rcx = v12539;

    // 0x141b2573a: lea rsi, [r15 + rdi]
    rsi = v12533;

    // 0x141b2573e: mov r8, rsi
    r8 = v12554;

    // 0x141b25741: sub rsi, rcx
    rsi = v12554;

    // 0x141b25762: mov rcx, rax
    rcx = v12526;

    // 0x141b25765: sub rcx, r13
    rcx = t197;

    // 0x141b25768: mov r14, qword ptr [rbp - 0x58]
    r14 = v11082;

    // 0x141b2576c: imul rcx, r14
    rcx = v12590;

    // 0x141b25770: lea rax, [rcx + r13]
    rax = t198;

    // 0x141b25774: sub rbx, rax
    rbx = t199;

    // 0x141b25777: mov r12, qword ptr [rbp - 0x98]
    r12 = v11435;

    // 0x141b25782: mov rdx, r15
    rdx = v12535;

    // 0x141b25789: mov r9, r15
    r9 = v12535;

    // 0x141b257ba: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9078;

    // 0x141b257c1: mov rdi, r10
    rdi = v12715;

    // 0x141b257c4: sub rdi, r13
    rdi = t200;

    // 0x141b257db: add rdi, rsi
    rdi = t201;

    // 0x141b257de: sub rdi, rcx
    rdi = t202;

    // 0x141b257ef: sub rdx, rax
    rdx = t203;

    // 0x141b257f2: sub rdx, rbx
    rdx = v12769;

    // 0x141b257f5: mov r11, qword ptr [rbp - 0x48]
    r11 = v11588;

    // 0x141b257fd: sub rcx, rax
    rcx = t204;

    // 0x141b25800: sub rcx, rbx
    rcx = v12791;

    // 0x141b25803: sub rcx, rdx
    rcx = v12799;

    // 0x141b25806: mov rsi, qword ptr [rbp - 0x90]
    rsi = v12139;

    // 0x141b25811: sub rdi, rbx
    rdi = v12755;

    // 0x141b25814: sub rdi, rdx
    rdi = v12821;

    // 0x141b25817: sub rdi, rcx
    rdi = v12829;

    // 0x141b25824: add rdi, r8
    rdi = t205;

    // 0x141b25827: mov r13, qword ptr [rbp - 0x88]
    r13 = v12194;

    // 0x141b25840: sub r8, rax
    r8 = t206;

    // 0x141b25843: sub r8, rbx
    r8 = v12867;

    // 0x141b25846: sub r8, rdx
    r8 = v12875;

    // 0x141b25849: sub r8, rcx
    r8 = v12883;

    // 0x141b2584c: sub r8, rdi
    r8 = v12891;

    // 0x141b25859: add r9, r8
    r9 = t207;

    // 0x141b2585c: mov r8, rbx
    r8 = v12616;

    // 0x141b2585f: add r8, rax
    r8 = v12604;

    // 0x141b25862: add r8, rdx
    r8 = v12919;

    // 0x141b25865: add r8, rcx
    r8 = v12927;

    // 0x141b25868: add r8, rdi
    r8 = v12935;

    // 0x141b2586b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v12303;

    // 0x141b25873: add r8, r9
    r8 = v12943;

    // 0x141b2587a: mov rax, qword ptr [rbp - 0xc8]
    rax = v9271;

    // 0x141b25881: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9052;

    // 0x141b25885: sub rdi, rax
    rdi = t208;

    // 0x141b25888: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10974;

    // 0x141b25890: or r12, r14
    r12 = v12598;

    // 0x141b25897: lea rcx, [rdx + rax]
    rcx = v12976;

    // 0x141b2589b: mov r8, qword ptr [rbp - 0x30]
    r8 = v9065;

    // 0x141b2589f: mov rax, r8
    rax = v13014;

    // 0x141b258a2: sub rax, rcx
    rax = t209;

    // 0x141b258a5: imul rax, r12
    rax = v13018;

    // 0x141b258a9: add rdx, rax
    rdx = v13026;

    // 0x141b258ac: sub rdi, rdx
    rdi = t210;

    // 0x141b258af: mov rdx, r15
    rdx = v12535;

    // 0x141b258b2: sub rdx, rcx
    rdx = t209;

    // 0x141b258c3: sub r9, rcx
    r9 = t209;

    // 0x141b258c6: add rcx, rax
    rcx = t211;

    // 0x141b258c9: sub rdx, rax
    rdx = t212;

    // 0x141b258cc: sub r9, rax
    r9 = t213;

    // 0x141b258cf: or rsi, r11
    rsi = v12785;

    // 0x141b258d2: mov rax, rdi
    rax = v13038;

    // 0x141b258d9: mov r14, rsi
    r14 = v13094;

    // 0x141b258e0: add rcx, rax
    rcx = v13070;

    // 0x141b258e3: sub rdx, rax
    rdx = v13078;

    // 0x141b258e6: sub r9, rax
    r9 = v13086;

    // 0x141b258ed: add rcx, rdx
    rcx = v13120;

    // 0x141b258f0: sub r9, rdx
    r9 = v13136;

    // 0x141b258f7: add r9, rcx
    r9 = v13148;

    // 0x141b25904: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9080;

    // 0x141b2590b: mov rdx, r8
    rdx = v13014;

    // 0x141b2591e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11828;

    // 0x141b25930: mov rdi, rbx
    rdi = v12951;

    // 0x141b25933: mov r15, rbx
    r15 = v12951;

    // 0x141b25936: or rdi, r13
    rdi = v12855;

    // 0x141b25939: mov r8, rdi
    r8 = v13224;

    // 0x141b25959: or rdx, r8
    rdx = v13276;

    // 0x141b2595c: imul rdx, rcx
    rdx = v13199;

    // 0x141b25974: mov rdx, r14
    rdx = v13107;

    // 0x141b25977: mov r8, qword ptr [rbp - 0x38]
    r8 = v9228;

    // 0x141b259a5: mov rdi, r10
    rdi = v12715;

    // 0x141b259ac: sub rdi, r8
    rdi = t214;

    // 0x141b259af: add rdi, qword ptr [rbp - 0xd8]
    rdi = t215;

    // 0x141b259c0: add rdi, rsi
    rdi = t216;

    // 0x141b259c3: add rax, r8
    rax = v13320;

    // 0x141b259c6: add rdi, rcx
    rdi = v13364;

    // 0x141b259c9: sub rcx, r8
    rcx = t217;

    // 0x141b259cc: add rcx, rdx
    rcx = t218;

    // 0x141b259d3: add rax, rdi
    rax = v13372;

    // 0x141b259d6: sub rcx, rdi
    rcx = v13396;

    // 0x141b259e3: add r10, rcx
    r10 = t219;

    // 0x141b259ea: add r10, rax
    r10 = v13408;

    // 0x141b259ed: mov r13, qword ptr [rbp - 0x60]
    r13 = v11153;

    // 0x141b259f4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9284;

    // 0x141b259f8: or eax, ecx
    rax = t220;

    // 0x141b259fa: lea r8d, [rcx + r13]
    r8 = t221;

    // 0x141b259fe: mov ebx, r8d
    rbx = t221;

    // 0x141b25a09: mov eax, ecx
    rax = t222;

    // 0x141b25a0b: and eax, esi
    rax = t223;

    // 0x141b25a0d: and ebx, esi
    rbx = t224;

    // 0x141b25a12: mov rdi, rcx
    rdi = v13450;

    // 0x141b25a15: mov r12, rcx
    r12 = v13450;

    // 0x141b25a18: shr rdi, 0x1e
    rdi = t225;

    // 0x141b25a1c: mov r15d, edi
    r15 = t226;

    // 0x141b25a1f: and r15d, esi
    r15 = t227;

    // 0x141b25a22: mov rcx, r13
    rcx = v13446;

    // 0x141b25a25: mov r11, r13
    r11 = v13446;

    // 0x141b25a2c: lea r14d, [rcx + rdi]
    r14 = t228;

    // 0x141b25a30: or edi, ecx
    rdi = t229;

    // 0x141b25a3f: seta r13b
    r13 = t230;

    // 0x141b25a43: add r14d, edx
    r14 = t228;

    // 0x141b25a46: mov ebx, r14d
    rbx = t228;

    // 0x141b25a49: and ebx, esi
    rbx = t231;

    // 0x141b25a4e: sub r14d, r13d
    r14 = t232;

    // 0x141b25a51: and esi, r14d
    rsi = t233;

    // 0x141b25a54: shl r14, 0x1e
    r14 = t234;

    // 0x141b25a58: or r8, r14
    r8 = v13622;

    // 0x141b25a5b: shr r12, 0x3c
    r12 = t235;

    // 0x141b25a63: mov rax, r11
    rax = v13525;

    // 0x141b25a6d: or r14b, r12b
    r14 = t236;

    // 0x141b25a81: mov r15, qword ptr [rbp - 0x120]
    r15 = v10400;

    // 0x141b25a88: mov r11, qword ptr [rbp - 0x118]
    r11 = v10556;

    // 0x141b25aa5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12462;

    // 0x141b25aac: mov r12, qword ptr [rbp - 0x138]
    r12 = v8018;

    // 0x141b25ab7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12957;

    // 0x141b25ac5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13299;

    // 0x141b25ad6: seta cl
    rcx = t237;

    // 0x141b25ad9: add edi, r13d
    rdi = t238;

    // 0x141b25adc: neg edi
    rdi = t239;

    // 0x141b25ae4: sete bl
    rbx = t240;

    // 0x141b25ae7: add al, byte ptr [rbp - 0x68]
    rax = t241;

    // 0x141b25aea: add al, dl
    rax = t241;

    // 0x141b25aec: and r13b, bl
    r13 = t242;

    // 0x141b25aef: or r13b, cl
    r13 = t243;

    // 0x141b25af2: add r13b, r14b
    r13 = t244;

    // 0x141b25af5: sub al, r13b
    rax = t245;

    // 0x141b25b02: and rcx, r8
    rcx = t246;

    // 0x141b25b05: movzx eax, al
    rax = t247;

    // 0x141b25b08: shl rax, 0x3c
    rax = t248;

    // 0x141b25b0c: or rcx, rax
    rcx = t249;

    // 0x141b25b19: imul rax, rcx
    rax = t250;

    // 0x141b25b1d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v9422;

    // 0x141b25b24: add rcx, rdx
    rcx = t251;

    // 0x141b25b27: add rax, rdx
    rax = t252;

    // 0x141b25b34: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9243;

    // 0x141b25b3f: mov rdi, qword ptr [rbp - 0x158]
    rdi = v9173;

    // 0x141b25b59: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12994;

    // 0x141b25b5d: mov rdi, rbx
    rdi = v13965;

    // 0x141b25b60: mov r9, qword ptr [rbp - 0x48]
    r9 = v11588;

    // 0x141b25b64: or rdi, r9
    rdi = v13967;

    // 0x141b25b67: imul rdi, rsi
    rdi = v13957;

    // 0x141b25b71: imul rcx, qword ptr [rbp - 0x58]
    rcx = v13913;

    // 0x141b25b76: sub rax, rcx
    rax = t253;

    // 0x141b25b79: mov r13, qword ptr [rbp - 0x98]
    r13 = v11435;

    // 0x141b25b84: mov r15, qword ptr [rbp - 0x90]
    r15 = v12139;

    // 0x141b25b92: sub rsi, rdx
    rsi = v14022;

    // 0x141b25b95: mov r8, qword ptr [rbp - 0x30]
    r8 = v13224;

    // 0x141b25b9d: or r8, r9
    r8 = v13969;

    // 0x141b25ba0: or r8, r15
    r8 = v14016;

    // 0x141b25ba3: mov r9, qword ptr [rbp - 0x148]
    r9 = v9441;

    // 0x141b25baa: sub r9, rcx
    r9 = t254;

    // 0x141b25bad: sub r9, rax
    r9 = v14060;

    // 0x141b25bb4: add rcx, qword ptr [rbp - 0x150]
    rcx = t255;

    // 0x141b25bbb: add rcx, rax
    rcx = v14080;

    // 0x141b25bc8: add rax, rcx
    rax = t256;

    // 0x141b25bcb: add rax, r9
    rax = v14098;

    // 0x141b25bdd: add rdi, rdx
    rdi = v14018;

    // 0x141b25be0: add rdi, rsi
    rdi = v14040;

    // 0x141b25beb: mov rcx, rbx
    rcx = v13965;

    // 0x141b25bee: mov r11, rbx
    r11 = v13965;

    // 0x141b25bf1: mov rsi, qword ptr [rbp - 0x180]
    rsi = v9258;

    // 0x141b25c26: add rcx, rdx
    rcx = v14178;

    // 0x141b25c2e: add rax, rsi
    rax = v14164;

    // 0x141b25c31: add rax, rcx
    rax = v14196;

    // 0x141b25c34: sub rdx, rcx
    rdx = v14178;

    // 0x141b25c45: add rcx, rdx
    rcx = v14216;

    // 0x141b25c48: mov r10, qword ptr [rbp - 0x88]
    r10 = v12194;

    // 0x141b25c53: add rax, rdx
    rax = v14240;

    // 0x141b25c56: sub rcx, rdx
    rcx = v14230;

    // 0x141b25c59: mov r14, qword ptr [rbp - 0x80]
    r14 = v12303;

    // 0x141b25c61: add rcx, rax
    rcx = v14244;

    // 0x141b25c76: mov rax, qword ptr [rbp - 0xc8]
    rax = v9271;

    // 0x141b25c7d: imul rcx, rax
    rcx = t257;

    // 0x141b25c85: add rcx, rax
    rcx = v14287;

    // 0x141b25c88: mov rsi, qword ptr [rbp - 0x188]
    rsi = v9310;

    // 0x141b25ca0: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v9297;

    // 0x141b25cba: mov r8, qword ptr [rbp - 0xc0]
    r8 = v9913;

    // 0x141b25cc1: mov rax, qword ptr [rbp - 0xb0]
    rax = v10046;

    // 0x141b25ccb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v9878;

    // 0x141b25d0d: mul rdx
    rax = v14329;

    // 0x141b25d10: add rdx, rdi
    rdx = v14449;

    // 0x141b25d39: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v9501;

    // 0x141b25d40: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10974;

    // 0x141b25d48: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v9482;

    // 0x141b25d4f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v10459;

    // 0x141b25d56: add r9, r8
    r9 = v14523;

    // 0x141b25d59: sub r9, rdi
    r9 = v14527;

    // 0x141b25d5c: imul r9, r11
    r9 = v14535;

    // 0x141b25d6a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11153;

    // 0x141b25d72: add rcx, r8
    rcx = v14523;

    // 0x141b25d75: add rax, r8
    rax = v14523;

    // 0x141b25d82: mov rsi, qword ptr [rbp - 0x160]
    rsi = v10048;

    // 0x141b25d93: sub rcx, rdi
    rcx = v14555;

    // 0x141b25d96: sub rax, rdi
    rax = v14563;

    // 0x141b25d99: sub rsi, rdi
    rsi = v14579;

    // 0x141b25d9c: sub rdx, rdi
    rdx = v14587;

    // 0x141b25d9f: add rdi, qword ptr [rbp - 0x1b8]
    rdi = v9462;

    // 0x141b25db5: mov r8, qword ptr [rbp - 0x48]
    r8 = v11588;

    // 0x141b25dbd: sub rax, rcx
    rax = v14643;

    // 0x141b25dc0: sub rsi, rcx
    rsi = v14651;

    // 0x141b25dc3: sub rdx, rcx
    rdx = v14659;

    // 0x141b25dc6: add rdi, rcx
    rdi = v14667;

    // 0x141b25dcd: sub rsi, rax
    rsi = v14689;

    // 0x141b25dd0: sub rdx, rax
    rdx = v14697;

    // 0x141b25dd3: add rdi, rax
    rdi = v14705;

    // 0x141b25dda: sub rdx, rsi
    rdx = v14725;

    // 0x141b25ddd: add rdi, rsi
    rdi = v14733;

    // 0x141b25df1: add rax, rdx
    rax = v14771;

    // 0x141b25dfc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10811;

    // 0x141b25e03: mov rdx, qword ptr [rbp - 0x128]
    rdx = v11387;

    // 0x141b25e1e: add rax, rcx
    rax = v14794;

    // 0x141b25e21: mov rdx, qword ptr [rbp - 0x108]
    rdx = v11904;

    // 0x141b25e3c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12370;

    // 0x141b25e46: sub rdx, rcx
    rdx = v14854;

    // 0x141b25e49: mov rsi, rdx
    rsi = v14862;

    // 0x141b25e60: add rax, rcx
    rax = v14882;

    // 0x141b25e74: add rcx, rdx
    rcx = v14900;

    // 0x141b25ea5: add rcx, rdx
    rcx = v14943;

    // 0x141b25ea8: imul rcx, qword ptr [rbp - 0x58]
    rcx = v14945;

    // 0x141b25ec1: sub rdx, rsi
    rdx = v14957;

    // 0x141b25ed5: sub rdx, rdi
    rdx = v14979;

    // 0x141b25ee9: sub rdx, r8
    rdx = v15001;

    // 0x141b25efd: sub rdx, r9
    rdx = v15023;

    // 0x141b25f11: add rax, qword ptr [rbp - 0x170]
    rax = v9241;

    // 0x141b25f1b: add rax, rsi
    rax = v15075;

    // 0x141b25f1e: add rax, rdi
    rax = v15083;

    // 0x141b25f21: add rax, r8
    rax = v15091;

    // 0x141b25f24: add rax, r9
    rax = v15099;

    // 0x141b25f27: add rax, r10
    rax = v15107;

    // 0x141b25f45: pop rbp
    rbp = v8999;

    // 0x140392d5e: mov rsp, r12
    rsp = v13742;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13755;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13168;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13779;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8072;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13438;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14106;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14141;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8191;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8210;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14266;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14297;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8329;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14775;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v15173;

    // 0x14014ff7b: mov rax, rcx
    rax = v15167;

    // 0x14014ff88: mov r10, rsi
    r10 = v15301;

    // 0x14014ff8b: imul r10, r8
    r10 = t258;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15309;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t259;

    // 0x14014ff96: mov rcx, r10
    rcx = v15309;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t260;

    // 0x14014ff9d: shr rbx, cl
    rbx = t261;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15223;

    // 0x14014ffa3: xor rbx, r10
    rbx = t262;

    // 0x14014ffa6: imul rbx, r8
    rbx = t263;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t264;

    // 0x14014ffad: shl rax, 0x30
    rax = t265;

    // 0x14014ffb1: or rax, r9
    rax = t266;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t267;

    // 0x14014ffc9: neg rcx
    rcx = t268;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t269;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t270;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t271;

    // 0x14014fff8: imul rdx, rbx
    rdx = t272;

    // 0x140150003: sub r9, rdx
    r9 = t273;

    // 0x140150006: mov rdx, rax
    rdx = v15365;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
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
    *(uint8_t*)0x7fff001fee97 = t288;
    *(uint8_t*)0x7fff001fee96 = t289;
    *(uint8_t*)0x7fff001fee95 = t290;
    *(uint8_t*)0x7fff001fee94 = t291;
    *(uint8_t*)0x7fff001fee93 = t292;
    *(uint8_t*)0x7fff001fee92 = t293;
    *(uint8_t*)0x7fff001fee91 = t294;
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
    *(uint8_t*)0x7fff001feecf = t295;
    *(uint8_t*)0x7fff001feece = t296;
    *(uint8_t*)0x7fff001feecd = t297;
    *(uint8_t*)0x7fff001feecc = t298;
    *(uint8_t*)0x7fff001feecb = t299;
    *(uint8_t*)0x7fff001feeca = t300;
    *(uint8_t*)0x7fff001feec9 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t351;
    *(uint8_t*)0x7fff001fefb6 = t352;
    *(uint8_t*)0x7fff001fefb5 = t353;
    *(uint8_t*)0x7fff001fefb4 = t354;
    *(uint8_t*)0x7fff001fefb3 = t355;
    *(uint8_t*)0x7fff001fefb2 = t356;
    *(uint8_t*)0x7fff001fefb1 = t357;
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

    // 0x1403be0e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14106ec81: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14106ec92: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416d93a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416d93be: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x1416d945f: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x1416d949e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2935;

    // 0x1416d94b4: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3066;

    // 0x1416d94fa: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3146;

    // 0x1416d950c: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3168;

    // 0x1416d9528: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xd57b2cb5e4570a69;

    // 0x1416d953b: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xd57b2cb5e4570a6a;

    // 0x1416d9545: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3232;

    // 0x1416d9553: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1416d955a: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3258;

    // 0x1416d9574: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3313;

    // 0x1416d9584: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa945c76e837f6802;

    // 0x1416d95ed: mov ecx, edi
    *(bytes<0>*)<sym> = t358;

    // 0x1416d95ef: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t359;

    // 0x1416d95f2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t360;
    *(uint8_t*)0x7fff001fedfe = t361;
    *(uint8_t*)0x7fff001fedfd = t362;
    *(uint8_t*)0x7fff001fedfc = t363;
    *(uint8_t*)0x7fff001fedfb = t364;
    *(uint8_t*)0x7fff001fedfa = t365;
    *(uint8_t*)0x7fff001fedf9 = t366;
    *(uint64_t*)0x7fff001fedf8 = v3461;

    // 0x1416d9608: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t367;
    *(uint8_t*)0x7fff001fedd6 = t368;
    *(uint8_t*)0x7fff001fedd5 = t369;
    *(uint8_t*)0x7fff001fedd4 = t370;
    *(uint8_t*)0x7fff001fedd3 = t371;
    *(uint8_t*)0x7fff001fedd2 = t372;
    *(uint8_t*)0x7fff001fedd1 = t373;
    *(uint64_t*)0x7fff001fedd0 = v3495;

    // 0x1416d960f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3513;

    // 0x1416d9620: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t374;
    *(uint8_t*)0x7fff001fed36 = t375;
    *(uint8_t*)0x7fff001fed35 = t376;
    *(uint8_t*)0x7fff001fed34 = t377;
    *(uint8_t*)0x7fff001fed33 = t378;
    *(uint8_t*)0x7fff001fed32 = t379;
    *(uint8_t*)0x7fff001fed31 = t380;
    *(uint64_t*)0x7fff001fed30 = v3353;

    // 0x1416d9649: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t381;
    *(uint8_t*)0x7fff001fed8e = t382;
    *(uint8_t*)0x7fff001fed8d = t383;
    *(uint8_t*)0x7fff001fed8c = t384;
    *(uint8_t*)0x7fff001fed8b = t385;
    *(uint8_t*)0x7fff001fed8a = t386;
    *(uint8_t*)0x7fff001fed89 = t387;
    *(uint64_t*)0x7fff001fed88 = v3453;

    // 0x1416d965f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t388;
    *(uint8_t*)0x7fff001fedde = t389;
    *(uint8_t*)0x7fff001feddd = t390;
    *(uint8_t*)0x7fff001feddc = t391;
    *(uint8_t*)0x7fff001feddb = t392;
    *(uint8_t*)0x7fff001fedda = t393;
    *(uint8_t*)0x7fff001fedd9 = t394;
    *(uint64_t*)0x7fff001fedd8 = v3615;

    // 0x1416d9666: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3633;

    // 0x1416d96a7: cmp rsi, rax
    *(bytes<0>*)<sym> = t395;

    // 0x1416d96ad: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3728;

    // 0x1416d96b4: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3741;

    // 0x1416d9753: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3845;

    // 0x1416d97b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x92220820735fb117;

    // 0x1416d97c8: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4059;

    // 0x1416d97d4: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4077;

    // 0x1416d9825: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4148;

    // 0x1416d9839: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1416d984d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4189;

    // 0x1416d9857: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v3230;

    // 0x1416d9886: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3188;

    // 0x1416d98a5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t396;
    *(uint8_t*)0x7fff001fed9e = t397;
    *(uint8_t*)0x7fff001fed9d = t398;
    *(uint8_t*)0x7fff001fed9c = t399;
    *(uint8_t*)0x7fff001fed9b = t400;
    *(uint8_t*)0x7fff001fed9a = t401;
    *(uint8_t*)0x7fff001fed99 = t402;
    *(uint64_t*)0x7fff001fed98 = v4284;

    // 0x1416d98bd: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4316;

    // 0x1416d98c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4329;

    // 0x1416d98d1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4342;

    // 0x1416d9920: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t403;
    *(uint8_t*)0x7fff001fed16 = t404;
    *(uint8_t*)0x7fff001fed15 = t405;
    *(uint8_t*)0x7fff001fed14 = t406;
    *(uint8_t*)0x7fff001fed13 = t407;
    *(uint8_t*)0x7fff001fed12 = t408;
    *(uint8_t*)0x7fff001fed11 = t409;
    *(uint64_t*)0x7fff001fed10 = v4419;

    // 0x1416d993c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t410;
    *(uint8_t*)0x7fff001fed0e = t411;
    *(uint8_t*)0x7fff001fed0d = t412;
    *(uint8_t*)0x7fff001fed0c = t413;
    *(uint8_t*)0x7fff001fed0b = t414;
    *(uint8_t*)0x7fff001fed0a = t415;
    *(uint8_t*)0x7fff001fed09 = t416;
    *(uint64_t*)0x7fff001fed08 = v4444;

    // 0x1416d9947: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4459;

    // 0x1416d994f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t417;
    *(uint8_t*)0x7fff001fedb6 = t418;
    *(uint8_t*)0x7fff001fedb5 = t419;
    *(uint8_t*)0x7fff001fedb4 = t420;
    *(uint8_t*)0x7fff001fedb3 = t421;
    *(uint8_t*)0x7fff001fedb2 = t422;
    *(uint8_t*)0x7fff001fedb1 = t423;
    *(uint64_t*)0x7fff001fedb0 = v4472;

    // 0x1416d9957: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t424;
    *(uint8_t*)0x7fff001fee16 = t425;
    *(uint8_t*)0x7fff001fee15 = t426;
    *(uint8_t*)0x7fff001fee14 = t427;
    *(uint8_t*)0x7fff001fee13 = t428;
    *(uint8_t*)0x7fff001fee12 = t429;
    *(uint8_t*)0x7fff001fee11 = t430;
    *(uint64_t*)0x7fff001fee10 = v4485;

    // 0x1416d995f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4498;

    // 0x1416d9967: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t431;
    *(uint8_t*)0x7fff001feda6 = t432;
    *(uint8_t*)0x7fff001feda5 = t433;
    *(uint8_t*)0x7fff001feda4 = t434;
    *(uint8_t*)0x7fff001feda3 = t435;
    *(uint8_t*)0x7fff001feda2 = t436;
    *(uint8_t*)0x7fff001feda1 = t437;
    *(uint64_t*)0x7fff001feda0 = v4511;

    // 0x1416d9975: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t438;
    *(uint8_t*)0x7fff001fed06 = t439;
    *(uint8_t*)0x7fff001fed05 = t440;
    *(uint8_t*)0x7fff001fed04 = t441;
    *(uint8_t*)0x7fff001fed03 = t442;
    *(uint8_t*)0x7fff001fed02 = t443;
    *(uint8_t*)0x7fff001fed01 = t444;
    *(uint64_t*)0x7fff001fed00 = v4524;

    // 0x1416d9983: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t445;
    *(uint8_t*)0x7fff001fed56 = t446;
    *(uint8_t*)0x7fff001fed55 = t447;
    *(uint8_t*)0x7fff001fed54 = t448;
    *(uint8_t*)0x7fff001fed53 = t449;
    *(uint8_t*)0x7fff001fed52 = t450;
    *(uint8_t*)0x7fff001fed51 = t451;
    *(uint64_t*)0x7fff001fed50 = v4537;

    // 0x1416d9991: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t452;
    *(uint8_t*)0x7fff001fedfe = t453;
    *(uint8_t*)0x7fff001fedfd = t454;
    *(uint8_t*)0x7fff001fedfc = t455;
    *(uint8_t*)0x7fff001fedfb = t456;
    *(uint8_t*)0x7fff001fedfa = t457;
    *(uint8_t*)0x7fff001fedf9 = t458;
    *(uint64_t*)0x7fff001fedf8 = v4550;

    // 0x1416d999c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t459;
    *(uint8_t*)0x7fff001fed46 = t460;
    *(uint8_t*)0x7fff001fed45 = t461;
    *(uint8_t*)0x7fff001fed44 = t462;
    *(uint8_t*)0x7fff001fed43 = t463;
    *(uint8_t*)0x7fff001fed42 = t464;
    *(uint8_t*)0x7fff001fed41 = t465;
    *(uint64_t*)0x7fff001fed40 = v4563;

    // 0x1416d99aa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t466;
    *(uint8_t*)0x7fff001fecfe = t467;
    *(uint8_t*)0x7fff001fecfd = t468;
    *(uint8_t*)0x7fff001fecfc = t469;
    *(uint8_t*)0x7fff001fecfb = t470;
    *(uint8_t*)0x7fff001fecfa = t471;
    *(uint8_t*)0x7fff001fecf9 = t472;
    *(uint64_t*)0x7fff001fecf8 = v4576;

    // 0x1416d99c3: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4593;

    // 0x1416d9a11: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4676;

    // 0x1416d9a57: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v4779;

    // 0x1416d9b3a: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v5047;

    // 0x1416d9bb2: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5177;

    // 0x1416d9c93: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v5436;

    // 0x1416d9cec: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb565b2eac9bd5501;

    // 0x1416d9d1c: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v5597;

    // 0x1416d9d2e: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v5626;

    // 0x1416d9d5c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5684;

    // 0x1416d9d8e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5729;

    // 0x1416d9da0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5744;

    // 0x1416d9de0: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5812;

    // 0x1416d9df2: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t473;
    *(uint8_t*)0x7fff001fed8e = t474;
    *(uint8_t*)0x7fff001fed8d = t475;
    *(uint8_t*)0x7fff001fed8c = t476;
    *(uint8_t*)0x7fff001fed8b = t477;
    *(uint8_t*)0x7fff001fed8a = t478;
    *(uint8_t*)0x7fff001fed89 = t479;
    *(uint64_t*)0x7fff001fed88 = v5841;

    // 0x1416d9ed5: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6119;

    // 0x1416d9fa8: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t480;
    *(uint8_t*)0x7fff001fedae = t481;
    *(uint8_t*)0x7fff001fedad = t482;
    *(uint8_t*)0x7fff001fedac = t483;
    *(uint8_t*)0x7fff001fedab = t484;
    *(uint8_t*)0x7fff001fedaa = t485;
    *(uint8_t*)0x7fff001feda9 = t486;
    *(uint64_t*)0x7fff001feda8 = v6423;

    // 0x1416da058: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da060: cmp r8, rdx
    *(bytes<0>*)<sym> = v6622;

    // 0x1416da0d5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6856;

    // 0x1416da0e0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t487;
    *(uint8_t*)0x7fff001fee16 = t488;
    *(uint8_t*)0x7fff001fee15 = t489;
    *(uint8_t*)0x7fff001fee14 = t490;
    *(uint8_t*)0x7fff001fee13 = t491;
    *(uint8_t*)0x7fff001fee12 = t492;
    *(uint8_t*)0x7fff001fee11 = t493;
    *(uint64_t*)0x7fff001fee10 = v6878;

    // 0x1416da13b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6978;

    // 0x1416da145: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7006;

    // 0x1416da153: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t494;
    *(uint8_t*)0x7fff001feda6 = t495;
    *(uint8_t*)0x7fff001feda5 = t496;
    *(uint8_t*)0x7fff001feda4 = t497;
    *(uint8_t*)0x7fff001feda3 = t498;
    *(uint8_t*)0x7fff001feda2 = t499;
    *(uint8_t*)0x7fff001feda1 = t500;
    *(uint64_t*)0x7fff001feda0 = v7036;

    // 0x1416da164: or eax, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x1416da167: lea r14d, [rbx + r11]
    *(bytes<0>*)<sym> = t501;

    // 0x1416da17e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7094;

    // 0x1416da189: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7116;

    // 0x1416da198: and edx, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x1416da1b2: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t503;

    // 0x1416da1b6: or r9d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x1416da1bc: cmp esi, edx
    *(bytes<0>*)<sym> = t504;

    // 0x1416da1c5: cmp r14d, edx
    *(bytes<0>*)<sym> = t504;

    // 0x1416da1cc: add r8d, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x1416da1d2: and edi, r13d
    *(bytes<0>*)<sym> = t506;

    // 0x1416da1d5: sub r8d, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x1416da1d8: sub r8d, r12d
    *(bytes<0>*)<sym> = t508;

    // 0x1416da1db: and r13d, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x1416da1f5: cmp ecx, edi
    *(bytes<0>*)<sym> = t510;

    // 0x1416da1fa: add eax, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x1416da1fd: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t512;

    // 0x1416da20b: cmp r13d, edi
    *(bytes<0>*)<sym> = t513;

    // 0x1416da229: mov qword ptr [rcx + rdi], r8
    *(uint64_t*)0x7fff001fecd8 = v7373;

    // 0x1416da22d: add r9d, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x1416da230: neg r9d
    *(bytes<0>*)<sym> = t515;

    // 0x1416da233: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t516;

    // 0x1416da25f: movzx eax, dil
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x1416da273: or eax, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x1416da275: lea r14d, [rdx + r11]
    *(bytes<0>*)<sym> = t501;

    // 0x1416da27c: sub r14d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1416da291: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t521;
    *(uint8_t*)0x7fff001fee2e = t522;
    *(uint8_t*)0x7fff001fee2d = t523;
    *(uint8_t*)0x7fff001fee2c = t524;
    *(uint8_t*)0x7fff001fee2b = t525;
    *(uint8_t*)0x7fff001fee2a = t526;
    *(uint8_t*)0x7fff001fee29 = t527;
    *(uint64_t*)0x7fff001fee28 = v7533;

    // 0x1416da29e: mov esi, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x1416da2a1: and esi, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x1416da2a4: and ecx, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x1416da2a7: and r14d, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x1416da2b8: mov r11d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x1416da2bb: and r11d, r9d
    *(bytes<0>*)<sym> = t532;

    // 0x1416da2be: lea ebx, [rdx + rax]
    *(bytes<0>*)<sym> = t531;

    // 0x1416da2c1: or eax, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1416da2c6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da2cf: cmp r14d, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x1416da2db: and edi, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x1416da2e0: sub ebx, r13d
    *(bytes<0>*)<sym> = t535;

    // 0x1416da2e3: and r9d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x1416da2ff: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da309: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da318: cmp r9d, edi
    *(bytes<0>*)<sym> = t537;

    // 0x1416da31e: add eax, r13d
    *(bytes<0>*)<sym> = t538;

    // 0x1416da321: neg eax
    *(bytes<0>*)<sym> = t539;

    // 0x1416da323: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t540;

    // 0x1416da34a: movzx ecx, r15b
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x1416da3dc: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v8020;

    // 0x1416da3e7: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t543;
    *(uint8_t*)0x7fff001fee4e = t544;
    *(uint8_t*)0x7fff001fee4d = t545;
    *(uint8_t*)0x7fff001fee4c = t546;
    *(uint8_t*)0x7fff001fee4b = t547;
    *(uint8_t*)0x7fff001fee4a = t548;
    *(uint8_t*)0x7fff001fee49 = t549;
    *(uint64_t*)0x7fff001fee48 = v8033;

    // 0x1416da3f0: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t550;
    *(uint8_t*)0x7fff001fee76 = t551;
    *(uint8_t*)0x7fff001fee75 = t552;
    *(uint8_t*)0x7fff001fee74 = t553;
    *(uint8_t*)0x7fff001fee73 = t554;
    *(uint8_t*)0x7fff001fee72 = t555;
    *(uint8_t*)0x7fff001fee71 = t556;
    *(uint64_t*)0x7fff001fee70 = v8046;

    // 0x1416da3f9: mov qword ptr [r12 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v8059;

    // 0x1416da405: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t557;
    *(uint8_t*)0x7fff001fee96 = t558;
    *(uint8_t*)0x7fff001fee95 = t559;
    *(uint8_t*)0x7fff001fee94 = t560;
    *(uint8_t*)0x7fff001fee93 = t561;
    *(uint8_t*)0x7fff001fee92 = t562;
    *(uint8_t*)0x7fff001fee91 = t563;
    *(uint64_t*)0x7fff001fee90 = v8072;

    // 0x1416da40a: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t564;
    *(uint8_t*)0x7fff001fef2e = t565;
    *(uint8_t*)0x7fff001fef2d = t566;
    *(uint8_t*)0x7fff001fef2c = t567;
    *(uint8_t*)0x7fff001fef2b = t568;
    *(uint8_t*)0x7fff001fef2a = t569;
    *(uint8_t*)0x7fff001fef29 = t570;
    *(uint64_t*)0x7fff001fef28 = v7975;

    // 0x1416da469: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8191;

    // 0x1416da478: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t571;
    *(uint8_t*)0x7fff001fef46 = t572;
    *(uint8_t*)0x7fff001fef45 = t573;
    *(uint8_t*)0x7fff001fef44 = t574;
    *(uint8_t*)0x7fff001fef43 = t575;
    *(uint8_t*)0x7fff001fef42 = t576;
    *(uint8_t*)0x7fff001fef41 = t577;
    *(uint64_t*)0x7fff001fef40 = v8210;

    // 0x1416da495: mov qword ptr [r12 + 0x120], r9
    *(uint64_t*)0x7fff001fef60 = v8249;

    // 0x1416da4a4: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t578;
    *(uint8_t*)0x7fff001fef96 = t579;
    *(uint8_t*)0x7fff001fef95 = t580;
    *(uint8_t*)0x7fff001fef94 = t581;
    *(uint8_t*)0x7fff001fef93 = t582;
    *(uint8_t*)0x7fff001fef92 = t583;
    *(uint8_t*)0x7fff001fef91 = t584;
    *(uint64_t*)0x7fff001fef90 = v8268;

    // 0x1416da4d9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t585;
    *(uint8_t*)0x7fff001fef9e = t586;
    *(uint8_t*)0x7fff001fef9d = t587;
    *(uint8_t*)0x7fff001fef9c = t588;
    *(uint8_t*)0x7fff001fef9b = t589;
    *(uint8_t*)0x7fff001fef9a = t590;
    *(uint8_t*)0x7fff001fef99 = t591;
    *(uint64_t*)0x7fff001fef98 = v8329;

    // 0x1416da4e8: mov eax, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x1416da4eb: and eax, 0x350c1014
    *(bytes<0>*)<sym> = t593;

    // 0x1416da4f0: add eax, eax
    *(bytes<0>*)<sym> = t594;

    // 0x1416da536: and r10d, 0x29228b63
    *(bytes<0>*)<sym> = t595;

    // 0x1416da53d: cmp rdi, r8
    *(bytes<0>*)<sym> = t596;

    // 0x1416da540: adc edx, 0
    *(bytes<0>*)<sym> = t597;

    // 0x1416da546: cmp rdi, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x1416da549: sbb edx, r10d
    *(bytes<0>*)<sym> = t599;

    // 0x1416da54c: add edx, 0x149145b1
    *(bytes<0>*)<sym> = t600;

    // 0x1416da5ac: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v8639;

    // 0x1416da626: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8760;

    // 0x141b24b4d: push rbp
    *(uint8_t*)0x7fff001fee37 = t608;
    *(uint8_t*)0x7fff001fee36 = t609;
    *(uint8_t*)0x7fff001fee35 = t610;
    *(uint8_t*)0x7fff001fee34 = t611;
    *(uint8_t*)0x7fff001fee33 = t612;
    *(uint8_t*)0x7fff001fee32 = t613;
    *(uint8_t*)0x7fff001fee31 = t614;
    *(uint64_t*)0x7fff001fee30 = v8999;

    // 0x141b24b5c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x1e;
    *(uint8_t*)0x7fff001fed66 = 0xd7;
    *(uint8_t*)0x7fff001fed65 = 0x71;
    *(uint8_t*)0x7fff001fed64 = 0x48;
    *(uint8_t*)0x7fff001fed63 = 0xe2;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v9026;

    // 0x141b24b68: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t615;
    *(uint8_t*)0x7fff001fee1e = t616;
    *(uint8_t*)0x7fff001fee1d = t617;
    *(uint8_t*)0x7fff001fee1c = t618;
    *(uint8_t*)0x7fff001fee1b = t619;
    *(uint8_t*)0x7fff001fee1a = t620;
    *(uint8_t*)0x7fff001fee19 = t621;
    *(uint64_t*)0x7fff001fee18 = v9039;

    // 0x141b24b71: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t622;
    *(uint8_t*)0x7fff001fee0e = t623;
    *(uint8_t*)0x7fff001fee0d = t624;
    *(uint8_t*)0x7fff001fee0c = t625;
    *(uint8_t*)0x7fff001fee0b = t626;
    *(uint8_t*)0x7fff001fee0a = t627;
    *(uint8_t*)0x7fff001fee09 = t628;
    *(uint64_t*)0x7fff001fee08 = v9052;

    // 0x141b24b7a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9065;

    // 0x141b24ba7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1a8f5bec38e7578a;

    // 0x141b24bea: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xfe;
    *(uint8_t*)0x7fff001fecde = 0xc6;
    *(uint8_t*)0x7fff001fecdd = 0x34;
    *(uint8_t*)0x7fff001fecdc = 0x98;
    *(uint8_t*)0x7fff001fecdb = 0xc3;
    *(uint8_t*)0x7fff001fecda = 0x4;
    *(uint8_t*)0x7fff001fecd9 = 0x1e;
    *(uint64_t*)0x7fff001fecd8 = v9173;

    // 0x141b24c01: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x66;
    *(uint8_t*)0x7fff001fecce = 0xe0;
    *(uint8_t*)0x7fff001feccd = 0x93;
    *(uint8_t*)0x7fff001feccc = 0x45;
    *(uint8_t*)0x7fff001feccb = 0xf5;
    *(uint8_t*)0x7fff001fecca = 0x6a;
    *(uint8_t*)0x7fff001fecc9 = 0x8f;
    *(uint64_t*)0x7fff001fecc8 = v9194;

    // 0x141b24c0d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t629;
    *(uint8_t*)0x7fff001fee26 = t630;
    *(uint8_t*)0x7fff001fee25 = t631;
    *(uint8_t*)0x7fff001fee24 = t632;
    *(uint8_t*)0x7fff001fee23 = t633;
    *(uint8_t*)0x7fff001fee22 = t634;
    *(uint8_t*)0x7fff001fee21 = t635;
    *(uint64_t*)0x7fff001fee20 = v9215;

    // 0x141b24c19: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t636;
    *(uint8_t*)0x7fff001fedfe = t637;
    *(uint8_t*)0x7fff001fedfd = t638;
    *(uint8_t*)0x7fff001fedfc = t639;
    *(uint8_t*)0x7fff001fedfb = t640;
    *(uint8_t*)0x7fff001fedfa = t641;
    *(uint8_t*)0x7fff001fedf9 = t642;
    *(uint64_t*)0x7fff001fedf8 = v9228;

    // 0x141b24c2d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9243;

    // 0x141b24c44: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9258;

    // 0x141b24c53: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t643;
    *(uint8_t*)0x7fff001fed6e = t644;
    *(uint8_t*)0x7fff001fed6d = t645;
    *(uint8_t*)0x7fff001fed6c = t646;
    *(uint8_t*)0x7fff001fed6b = t647;
    *(uint8_t*)0x7fff001fed6a = t648;
    *(uint8_t*)0x7fff001fed69 = t649;
    *(uint64_t*)0x7fff001fed68 = v9271;

    // 0x141b24c62: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t650;
    *(uint8_t*)0x7fff001fedce = t651;
    *(uint8_t*)0x7fff001fedcd = t652;
    *(uint8_t*)0x7fff001fedcc = t653;
    *(uint8_t*)0x7fff001fedcb = t654;
    *(uint8_t*)0x7fff001fedca = t655;
    *(uint8_t*)0x7fff001fedc9 = t656;
    *(uint64_t*)0x7fff001fedc8 = v9284;

    // 0x141b24c6e: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9297;

    // 0x141b24c7d: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9310;

    // 0x141b24c84: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v8018;

    // 0x141b24ca5: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fec60 = v9202;

    // 0x141b24ce0: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x3c;
    *(uint8_t*)0x7fff001fece6 = 0x6c;
    *(uint8_t*)0x7fff001fece5 = 0x27;
    *(uint8_t*)0x7fff001fece4 = 0x93;
    *(uint8_t*)0x7fff001fece3 = 0x90;
    *(uint8_t*)0x7fff001fece2 = 0xe8;
    *(uint8_t*)0x7fff001fece1 = 0x17;
    *(uint64_t*)0x7fff001fece0 = v9402;

    // 0x141b24cf4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x18;
    *(uint8_t*)0x7fff001fecf6 = 0xe0;
    *(uint8_t*)0x7fff001fecf5 = 0xa;
    *(uint8_t*)0x7fff001fecf4 = 0xc5;
    *(uint8_t*)0x7fff001fecf3 = 0xe;
    *(uint8_t*)0x7fff001fecf2 = 0xad;
    *(uint8_t*)0x7fff001fecf1 = 0x91;
    *(uint64_t*)0x7fff001fecf0 = v9422;

    // 0x141b24cfe: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t657;
    *(uint8_t*)0x7fff001fecee = t658;
    *(uint8_t*)0x7fff001feced = t659;
    *(uint8_t*)0x7fff001fecec = t660;
    *(uint8_t*)0x7fff001feceb = t661;
    *(uint8_t*)0x7fff001fecea = t662;
    *(uint8_t*)0x7fff001fece9 = t663;
    *(uint64_t*)0x7fff001fece8 = v9441;

    // 0x141b24d12: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x3f;
    *(uint8_t*)0x7fff001fec7e = 0x19;
    *(uint8_t*)0x7fff001fec7d = 0xfb;
    *(uint8_t*)0x7fff001fec7c = 0xe6;
    *(uint8_t*)0x7fff001fec7b = 0x8;
    *(uint8_t*)0x7fff001fec7a = 0x41;
    *(uint8_t*)0x7fff001fec79 = 0x4;
    *(uint64_t*)0x7fff001fec78 = v9462;

    // 0x141b24d26: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x17;
    *(uint8_t*)0x7fff001fec86 = 0x1f;
    *(uint8_t*)0x7fff001fec85 = 0xf2;
    *(uint8_t*)0x7fff001fec84 = 0x46;
    *(uint8_t*)0x7fff001fec83 = 0xfe;
    *(uint8_t*)0x7fff001fec82 = 0xfb;
    *(uint8_t*)0x7fff001fec81 = 0xb6;
    *(uint64_t*)0x7fff001fec80 = v9482;

    // 0x141b24d30: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t664;
    *(uint8_t*)0x7fff001fec8e = t665;
    *(uint8_t*)0x7fff001fec8d = t666;
    *(uint8_t*)0x7fff001fec8c = t667;
    *(uint8_t*)0x7fff001fec8b = t668;
    *(uint8_t*)0x7fff001fec8a = t669;
    *(uint8_t*)0x7fff001fec89 = t670;
    *(uint64_t*)0x7fff001fec88 = v9501;

    // 0x141b24d44: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0xb9;
    *(uint8_t*)0x7fff001fecbe = 0xe8;
    *(uint8_t*)0x7fff001fecbd = 0x96;
    *(uint8_t*)0x7fff001fecbc = 0x54;
    *(uint8_t*)0x7fff001fecbb = 0x66;
    *(uint8_t*)0x7fff001fecba = 0x31;
    *(uint8_t*)0x7fff001fecb9 = 0x92;
    *(uint64_t*)0x7fff001fecb8 = v9522;

    // 0x141b24d5a: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0xe9;
    *(uint8_t*)0x7fff001feca6 = 0x20;
    *(uint8_t*)0x7fff001feca5 = 0x12;
    *(uint8_t*)0x7fff001feca4 = 0xb4;
    *(uint8_t*)0x7fff001feca3 = 0xfc;
    *(uint8_t*)0x7fff001feca2 = 0xe5;
    *(uint8_t*)0x7fff001feca1 = 0x64;
    *(uint64_t*)0x7fff001feca0 = v9549;

    // 0x141b24d65: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v9568;

    // 0x141b24d84: movdqu xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0xff;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint8_t*)0x7fff001fec68 = 0xff;
    *(uint8_t*)0x7fff001fec67 = 0xe9;
    *(uint8_t*)0x7fff001fec66 = 0x20;
    *(uint8_t*)0x7fff001fec65 = 0x12;
    *(uint8_t*)0x7fff001fec64 = 0xb4;
    *(uint128_t*)0x7fff001fec60 = 0xffffffffffffffffe92012b4fce564a4;

    // 0x141b24e57: mov dword ptr [rdi + rdx], esi
    *(uint8_t*)0x7fff001fec63 = 0xfc;
    *(uint8_t*)0x7fff001fec62 = 0xfb;
    *(uint8_t*)0x7fff001fec61 = 0x94;
    *(uint32_t*)0x7fff001fec60 = 0xfcfb94dd;

    // 0x141b24e8e: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd9302168ec950729;

    // 0x141b24ea1: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd9302168ec95072a;

    // 0x141b24ee4: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xd076b366db13fd62;

    // 0x141b24f28: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0xfc;
    *(uint8_t*)0x7fff001fecd2 = 0xfb;
    *(uint8_t*)0x7fff001fecd1 = 0x94;
    *(uint64_t*)0x7fff001fecd0 = v10048;

    // 0x141b24f3c: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v9241;

    // 0x141b24f6d: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v9078;

    // 0x141b25017: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9913;

    // 0x141b25047: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10046;

    // 0x141b25055: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x60;
    *(uint8_t*)0x7fff001fed16 = 0x9b;
    *(uint8_t*)0x7fff001fed15 = 0xca;
    *(uint8_t*)0x7fff001fed14 = 0xc9;
    *(uint8_t*)0x7fff001fed13 = 0x6;
    *(uint8_t*)0x7fff001fed12 = 0x2;
    *(uint8_t*)0x7fff001fed11 = 0x1;
    *(uint64_t*)0x7fff001fed10 = v10400;

    // 0x141b250d7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v10556;

    // 0x141b251b1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xb2;
    *(uint8_t*)0x7fff001fed06 = 0x55;
    *(uint8_t*)0x7fff001fed05 = 0xac;
    *(uint8_t*)0x7fff001fed04 = 0x71;
    *(uint8_t*)0x7fff001fed03 = 0xc0;
    *(uint8_t*)0x7fff001fed02 = 0x10;
    *(uint8_t*)0x7fff001fed01 = 0xf3;
    *(uint64_t*)0x7fff001fed00 = v10811;

    // 0x141b25208: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3b00aed63fd0b25d;

    // 0x141b2523a: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10974;

    // 0x141b25278: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x78;
    *(uint8_t*)0x7fff001fedf6 = 0xf8;
    *(uint8_t*)0x7fff001fedf5 = 0x69;
    *(uint8_t*)0x7fff001fedf4 = 0x10;
    *(uint8_t*)0x7fff001fedf3 = 0x96;
    *(uint8_t*)0x7fff001fedf2 = 0x7a;
    *(uint8_t*)0x7fff001fedf1 = 0xf6;
    *(uint64_t*)0x7fff001fedf0 = v9080;

    // 0x141b2527c: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9878;

    // 0x141b25285: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11082;

    // 0x141b252a9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbdd65c28b664f736;

    // 0x141b252b2: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141b252f1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6652cdac7d6b9e7d;

    // 0x141b252f8: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141b25309: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11153;

    // 0x141b25343: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3601779d5b95be7f;

    // 0x141b2534c: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141b2537b: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x3;
    *(uint8_t*)0x7fff001fed0e = 0x14;
    *(uint8_t*)0x7fff001fed0d = 0x54;
    *(uint8_t*)0x7fff001fed0c = 0x69;
    *(uint8_t*)0x7fff001fed0b = 0x42;
    *(uint8_t*)0x7fff001fed0a = 0x8f;
    *(uint8_t*)0x7fff001fed09 = 0x77;
    *(uint64_t*)0x7fff001fed08 = v11387;

    // 0x141b2539d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11435;

    // 0x141b25420: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11588;

    // 0x141b2543a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xe0;
    *(uint8_t*)0x7fff001fed46 = 0xb1;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0xa5;
    *(uint8_t*)0x7fff001fed42 = 0x88;
    *(uint8_t*)0x7fff001fed41 = 0x2d;
    *(uint64_t*)0x7fff001fed40 = v11621;

    // 0x141b25446: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141b25485: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x9d;
    *(uint8_t*)0x7fff001fed4e = 0xfb;
    *(uint8_t*)0x7fff001fed4d = 0xcc;
    *(uint8_t*)0x7fff001fed4c = 0xea;
    *(uint8_t*)0x7fff001fed4b = 0xe0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v11710;

    // 0x141b25490: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141b254a1: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10459;

    // 0x141b254e2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x57;
    *(uint8_t*)0x7fff001fed56 = 0x55;
    *(uint8_t*)0x7fff001fed55 = 0xcd;
    *(uint8_t*)0x7fff001fed54 = 0xfd;
    *(uint8_t*)0x7fff001fed53 = 0xc7;
    *(uint8_t*)0x7fff001fed52 = 0x48;
    *(uint8_t*)0x7fff001fed51 = 0x49;
    *(uint64_t*)0x7fff001fed50 = v11828;

    // 0x141b254ec: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x141b2551b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xbe;
    *(uint8_t*)0x7fff001fed2e = 0xf6;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x5f;
    *(uint8_t*)0x7fff001fed2b = 0x1;
    *(uint8_t*)0x7fff001fed2a = 0xfb;
    *(uint8_t*)0x7fff001fed29 = 0xdf;
    *(uint64_t*)0x7fff001fed28 = v11904;

    // 0x141b255e9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12139;

    // 0x141b2561d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12194;

    // 0x141b2566e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc81432330652914f;

    // 0x141b25682: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12303;

    // 0x141b256b2: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x14;
    *(uint8_t*)0x7fff001fed36 = 0xa5;
    *(uint8_t*)0x7fff001fed35 = 0xcc;
    *(uint8_t*)0x7fff001fed34 = 0xae;
    *(uint8_t*)0x7fff001fed33 = 0xfc;
    *(uint8_t*)0x7fff001fed32 = 0xd4;
    *(uint8_t*)0x7fff001fed31 = 0xdb;
    *(uint64_t*)0x7fff001fed30 = v12370;

    // 0x141b256f3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x43;
    *(uint8_t*)0x7fff001fed8e = 0x85;
    *(uint8_t*)0x7fff001fed8d = 0xfc;
    *(uint8_t*)0x7fff001fed8c = 0xdc;
    *(uint8_t*)0x7fff001fed8b = 0x14;
    *(uint8_t*)0x7fff001fed8a = 0xe6;
    *(uint8_t*)0x7fff001fed89 = 0x6d;
    *(uint64_t*)0x7fff001fed88 = v12462;

    // 0x141b2579a: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b257a4: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b257d4: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xd8;
    *(uint8_t*)0x7fff001fed5e = 0x44;
    *(uint8_t*)0x7fff001fed5d = 0x3c;
    *(uint8_t*)0x7fff001fed5c = 0x45;
    *(uint8_t*)0x7fff001fed5b = 0xfb;
    *(uint8_t*)0x7fff001fed5a = 0x4d;
    *(uint8_t*)0x7fff001fed59 = 0x6b;
    *(uint64_t*)0x7fff001fed58 = v12729;

    // 0x141b25876: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t671;
    *(uint8_t*)0x7fff001fee26 = t672;
    *(uint8_t*)0x7fff001fee25 = t673;
    *(uint8_t*)0x7fff001fee24 = t674;
    *(uint8_t*)0x7fff001fee23 = t675;
    *(uint8_t*)0x7fff001fee22 = t676;
    *(uint8_t*)0x7fff001fee21 = t677;
    *(uint64_t*)0x7fff001fee20 = v12957;

    // 0x141b25893: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12994;

    // 0x141b258dc: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13094;

    // 0x141b2593c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13224;

    // 0x141b25970: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13299;

    // 0x141b259f8: or eax, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x141b259fa: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t678;

    // 0x141b25a09: mov eax, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x141b25a0b: and eax, esi
    *(bytes<0>*)<sym> = t679;

    // 0x141b25a0d: and ebx, esi
    *(bytes<0>*)<sym> = t680;

    // 0x141b25a1c: mov r15d, edi
    *(bytes<0>*)<sym> = t681;

    // 0x141b25a1f: and r15d, esi
    *(bytes<0>*)<sym> = t682;

    // 0x141b25a2c: lea r14d, [rcx + rdi]
    *(bytes<0>*)<sym> = t681;

    // 0x141b25a30: or edi, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x141b25a34: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b25a3c: cmp r8d, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x141b25a49: and ebx, esi
    *(bytes<0>*)<sym> = t684;

    // 0x141b25a4e: sub r14d, r13d
    *(bytes<0>*)<sym> = t685;

    // 0x141b25a51: and esi, r14d
    *(bytes<0>*)<sym> = t686;

    // 0x141b25a5f: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t687;
    *(uint8_t*)0x7fff001fedce = t688;
    *(uint8_t*)0x7fff001fedcd = t689;
    *(uint8_t*)0x7fff001fedcc = t690;
    *(uint8_t*)0x7fff001fedcb = t691;
    *(uint8_t*)0x7fff001fedca = t692;
    *(uint8_t*)0x7fff001fedc9 = t693;
    *(uint64_t*)0x7fff001fedc8 = v13636;

    // 0x141b25a70: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b25a8f: mov qword ptr [r12 + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13688;

    // 0x141b25a95: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b25aa3: cmp esi, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x141b25ab3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x43;
    *(uint8_t*)0x7fff001fee46 = 0x85;
    *(uint8_t*)0x7fff001fee45 = 0xfc;
    *(uint8_t*)0x7fff001fee44 = 0xdc;
    *(uint8_t*)0x7fff001fee43 = 0x14;
    *(uint8_t*)0x7fff001fee42 = 0xe6;
    *(uint8_t*)0x7fff001fee41 = 0x6d;
    *(uint64_t*)0x7fff001fee40 = v13740;

    // 0x141b25abb: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t695;
    *(uint8_t*)0x7fff001fee4e = t696;
    *(uint8_t*)0x7fff001fee4d = t697;
    *(uint8_t*)0x7fff001fee4c = t698;
    *(uint8_t*)0x7fff001fee4b = t699;
    *(uint8_t*)0x7fff001fee4a = t700;
    *(uint8_t*)0x7fff001fee49 = t701;
    *(uint64_t*)0x7fff001fee48 = v13755;

    // 0x141b25ac0: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t702;
    *(uint8_t*)0x7fff001fee76 = t703;
    *(uint8_t*)0x7fff001fee75 = t704;
    *(uint8_t*)0x7fff001fee74 = t705;
    *(uint8_t*)0x7fff001fee73 = t706;
    *(uint8_t*)0x7fff001fee72 = t707;
    *(uint8_t*)0x7fff001fee71 = t708;
    *(uint64_t*)0x7fff001fee70 = v13168;

    // 0x141b25ac9: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v13779;

    // 0x141b25ace: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t709;
    *(uint8_t*)0x7fff001feece = t710;
    *(uint8_t*)0x7fff001feecd = t711;
    *(uint8_t*)0x7fff001feecc = t712;
    *(uint8_t*)0x7fff001feecb = t713;
    *(uint8_t*)0x7fff001feeca = t714;
    *(uint8_t*)0x7fff001feec9 = t715;
    *(uint64_t*)0x7fff001feec8 = v13438;

    // 0x141b25ad9: add edi, r13d
    *(bytes<0>*)<sym> = t716;

    // 0x141b25adc: neg edi
    *(bytes<0>*)<sym> = t717;

    // 0x141b25ade: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t718;

    // 0x141b25b05: movzx eax, al
    *(bytes<0>*)<sym> = t719;
    *(bytes<0>*)<sym> = t720;

    // 0x141b25bce: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t721;
    *(uint8_t*)0x7fff001fef2e = t722;
    *(uint8_t*)0x7fff001fef2d = t723;
    *(uint8_t*)0x7fff001fef2c = t724;
    *(uint8_t*)0x7fff001fef2b = t725;
    *(uint8_t*)0x7fff001fef2a = t726;
    *(uint8_t*)0x7fff001fef29 = t727;
    *(uint64_t*)0x7fff001fef28 = v14106;

    // 0x141b25be3: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14141;

    // 0x141b25c64: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v14266;

    // 0x141b25d21: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t728;
    *(uint8_t*)0x7fff001fef96 = t729;
    *(uint8_t*)0x7fff001fef95 = t730;
    *(uint8_t*)0x7fff001fef94 = t731;
    *(uint8_t*)0x7fff001fef93 = t732;
    *(uint8_t*)0x7fff001fef92 = t733;
    *(uint8_t*)0x7fff001fef91 = t734;
    *(uint64_t*)0x7fff001fef90 = v14297;

    // 0x141b25d29: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v14466;

    // 0x141b25d31: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v14474;

    // 0x141b25df4: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14775;

    // 0x141b25e77: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14912;

    // 0x140392d61: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x140392d66;

    // 0x140392d6e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x140392d72;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t735;
    *(uint8_t*)0x7fff001feff6 = t736;
    *(uint8_t*)0x7fff001feff5 = t737;
    *(uint8_t*)0x7fff001feff4 = t738;
    *(uint8_t*)0x7fff001feff3 = t739;
    *(uint8_t*)0x7fff001feff2 = t740;
    *(uint8_t*)0x7fff001feff1 = t741;
    *(uint64_t*)0x7fff001feff0 = v15179;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t742;
    *(uint8_t*)0x7fff001fefee = t743;
    *(uint8_t*)0x7fff001fefed = t744;
    *(uint8_t*)0x7fff001fefec = t745;
    *(uint8_t*)0x7fff001fefeb = t746;
    *(uint8_t*)0x7fff001fefea = t747;
    *(uint8_t*)0x7fff001fefe9 = t748;
    *(uint64_t*)0x7fff001fefe8 = v15187;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t749;
    *(uint8_t*)0x7fff001fefe6 = t750;
    *(uint8_t*)0x7fff001fefe5 = t751;
    *(uint8_t*)0x7fff001fefe4 = t752;
    *(uint8_t*)0x7fff001fefe3 = t753;
    *(uint8_t*)0x7fff001fefe2 = t754;
    *(uint8_t*)0x7fff001fefe1 = t755;
    *(uint64_t*)0x7fff001fefe0 = v15219;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t756;
    *(uint8_t*)0x7fff001fefde = t757;
    *(uint8_t*)0x7fff001fefdd = t758;
    *(uint8_t*)0x7fff001fefdc = t759;
    *(uint8_t*)0x7fff001fefdb = t760;
    *(uint8_t*)0x7fff001fefda = t761;
    *(uint8_t*)0x7fff001fefd9 = t762;
    *(uint64_t*)0x7fff001fefd8 = v15217;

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
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;
```

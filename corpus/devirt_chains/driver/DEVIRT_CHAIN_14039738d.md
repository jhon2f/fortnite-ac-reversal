# Devirtualized pseudocode — chain driver_14039738d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039738d` |
| seed | `0x847f8c855a3eb39a` |
| insns_emulated | `4043` |
| expected_insns | `1604` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2585a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1546 |
| raw mem_writes | 6021 |
| stmts after lifting | 2967 |
| constant-only writes before fold | 1598 |
| constant-only writes after fold  | 1598 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 1046 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2585c
```

## CSE common sub-expressions

```
    t1 = (v2833 ^ v2831)
    t2 = (v2835 * v2831)
    t3 = (v2846 >> 0x3c)
    t4 = (v2855 >> 0x20)
    t5 = (v2857 >> (zext<64>(extract<7:0>(v2848)) & 0x3f))
    t6 = (v2873 ^ v2871)
    t7 = (v2875 * v2871)
    t8 = (v2886 >> 0x3c)
    t9 = (v2895 >> 0x20)
   t10 = (v2897 >> (zext<64>(extract<7:0>(v2888)) & 0x3f))
   t11 = (v2864 ^ v2842)
   t12 = (v2911 * v2831)
   t13 = (v2904 ^ v2882)
   t14 = (v2922 * v2871)
   t15 = (v2929 ^ v2918)
   t16 = (v2940 + v2933)
   t17 = (v2952 ^ v2950)
   t18 = (v2954 * v2950)
   t19 = (v2965 >> 0x3c)
   t20 = (v2974 >> 0x20)
   t21 = (v2976 >> (zext<64>(extract<7:0>(v2967)) & 0x3f))
   t22 = (v2983 ^ v2961)
   t23 = (v2990 * v2950)
   t24 = (v2997 ^ v2918)
   t25 = (v3008 ^ v3001)
   t26 = (v3019 ^ v3017)
   t27 = (v3021 * v3017)
   t28 = (v3032 >> 0x3c)
   t29 = (v3041 >> 0x20)
   t30 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
   t31 = (v3050 ^ v3028)
   t32 = (v3057 * v3017)
   t33 = (v3064 ^ v2918)
   t34 = (v3075 ^ v3068)
   t35 = (v3077 | v3010)
   t36 = concat(0x0, ((v3096 == 1) ? 0x1 : 0x0))
   t37 = (v3102 ^ v3100)
   t38 = (v3104 * v3100)
   t39 = (v3115 >> 0x3c)
   t40 = (v3124 >> 0x20)
   t41 = (v3126 >> (zext<64>(extract<7:0>(v3117)) & 0x3f))
   t42 = (v3133 ^ v3111)
   t43 = (v3153 * v3100)
   t44 = (v3160 ^ v2918)
   t45 = concat(0x0, ((v3179 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3185)
   t47 = (v2942 * v3186)
   t48 = (v3258 - v3204)
   t49 = (v3270 ^ v3268)
   t50 = (v3272 * v3268)
   t51 = (v3283 >> 0x3c)
   t52 = (v3292 >> 0x20)
   t53 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t54 = (v3301 ^ v3279)
   t55 = (v3312 * v3268)
   t56 = (v3325 ^ v3323)
   t57 = (v3327 * v3323)
   t58 = (v3338 >> 0x3c)
   t59 = (v3347 >> 0x20)
   t60 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t61 = (v3356 ^ v3334)
   t62 = (v3363 * v3323)
   t63 = (v3319 ^ v3370)
   t64 = concat(0x0, ((v3389 == 1) ? 0x1 : 0x0))
   t65 = (v3411 ^ v3409)
   t66 = (v3413 * v3409)
   t67 = (v3424 >> 0x3c)
   t68 = (v3433 >> 0x20)
   t69 = (v3435 >> (zext<64>(extract<7:0>(v3426)) & 0x3f))
   t70 = (v3442 ^ v3420)
   t71 = (v3449 * v3409)
   t72 = (v3456 ^ v3370)
   t73 = concat(0x0, ((v3482 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v3486)
   t75 = (v3498 ^ v3496)
   t76 = (v3500 * v3496)
   t77 = (v3511 >> 0x3c)
   t78 = (v3520 >> 0x20)
   t79 = (v3522 >> (zext<64>(extract<7:0>(v3513)) & 0x3f))
   t80 = (v3529 ^ v3507)
   t81 = (v3536 * v3496)
   t82 = (v3543 ^ v3370)
   t83 = concat(0x0, ((v3562 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v3577)
   t85 = (v3589 ^ v3587)
   t86 = (v3591 * v3587)
   t87 = (v3602 >> 0x3c)
   t88 = (v3611 >> 0x20)
   t89 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t90 = (v3620 ^ v3598)
   t91 = (v3645 * v3587)
   t92 = (v3652 ^ v3370)
   t93 = (v3682 - v3674)
   t94 = (v3692 + v3684)
   t95 = (v3855 - v3769)
   t96 = (v4107 ^ v4105)
   t97 = (v4109 * v4105)
   t98 = (v4120 >> 0x3c)
   t99 = (v4129 >> 0x20)
  t100 = (v4131 >> (zext<64>(extract<7:0>(v4122)) & 0x3f))
  t101 = (v4147 ^ v4145)
  t102 = (v4149 * v4145)
  t103 = (v4160 >> 0x3c)
  t104 = (v4169 >> 0x20)
  t105 = (v4171 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
  t106 = (v4138 ^ v4116)
  t107 = (v4185 * v4105)
  t108 = (v4178 ^ v4156)
  t109 = (v4196 * v4145)
  t110 = (v4192 ^ v4203)
  t111 = (v4214 ^ v4207)
  t112 = (v4225 ^ v4223)
  t113 = (v4227 * v4223)
  t114 = (v4238 >> 0x3c)
  t115 = (v4247 >> 0x20)
  t116 = (v4249 >> (zext<64>(extract<7:0>(v4240)) & 0x3f))
  t117 = (v4256 ^ v4234)
  t118 = (v4263 * v4223)
  t119 = (v4270 ^ v4203)
  t120 = (v4281 ^ v4274)
  t121 = (v4283 | v4216)
  t122 = concat(0x0, ((v4311 == 1) ? 0x1 : 0x0))
  t123 = (v2829 ^ v4315)
  t124 = (v4317 * v4315)
  t125 = (v4328 >> 0x3c)
  t126 = (v4337 >> 0x20)
  t127 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
  t128 = (v4346 ^ v4324)
  t129 = (v4353 * v4315)
  t130 = (v4360 ^ v4203)
  t131 = concat(0x0, ((v4386 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v4390)
  t133 = (v4454 - v3769)
  t134 = (v4474 + v4466)
  t135 = (v4709 - v4701)
  t136 = (v4970 - v3769)
  t137 = (v5029 + v5021)
  t138 = (v4701 + v4977)
  t139 = (v5055 + v5047)
  t140 = concat(extract<63:8>(v5047), 0x1)
  t141 = concat(extract<63:8>(v5047), 0x79)
  t142 = (v5116 - v5118)
  t143 = (v5144 + v5118)
  t144 = zext<?>(v5206)
  t145 = zext<?>(v5216)
  t146 = zext<?>(v5219)
  t147 = (v5756 + v3656)
  t148 = (v5623 + v2057)
  t149 = (v5794 + v5786)
  t150 = (v6077 * v6079)
  t151 = (v6085 * v6079)
  t152 = (v6091 + v6087)
  t153 = (v6113 + v6105)
  t154 = (v6135 + v6127)
  t155 = (v6149 + v6157)
  t156 = (v6173 + v6165)
  t157 = (v6187 + v6157)
  t158 = (v6081 + v5810)
  t159 = (v6263 + v6255)
  t160 = (v6265 + v5082)
  t161 = (v6331 - v6316)
  t162 = (v6341 - v6322)
  t163 = (v6351 + v6343)
  t164 = (v6322 + v6316)
  t165 = (v6333 - v6635)
  t166 = (v6650 + v6642)
  t167 = (v6635 + v6460)
  t168 = (v7430 ^ v7428)
  t169 = (v7432 * v7428)
  t170 = (v7443 >> 0x3c)
  t171 = (v7452 >> 0x20)
  t172 = (v7454 >> (zext<64>(extract<7:0>(v7445)) & 0x3f))
  t173 = (v7461 ^ v7439)
  t174 = (v7478 * v7428)
  t175 = (v7491 ^ v7489)
  t176 = (v7493 * v7489)
  t177 = (v7504 >> 0x3c)
  t178 = (v7513 >> 0x20)
  t179 = (v7515 >> (zext<64>(extract<7:0>(v7506)) & 0x3f))
  t180 = (v7531 ^ v7529)
  t181 = (v7533 * v7529)
  t182 = (v7544 >> 0x3c)
  t183 = (v7553 >> 0x20)
  t184 = (v7555 >> (zext<64>(extract<7:0>(v7546)) & 0x3f))
  t185 = (v7522 ^ v7500)
  t186 = (v7569 * v7489)
  t187 = (v7562 ^ v7540)
  t188 = (v7580 * v7529)
  t189 = (v7587 ^ v7485)
  t190 = (v7598 ^ v7591)
  t191 = (v7609 ^ v7607)
  t192 = (v7611 * v7607)
  t193 = (v7622 >> 0x3c)
  t194 = (v7631 >> 0x20)
  t195 = (v7633 >> (zext<64>(extract<7:0>(v7624)) & 0x3f))
  t196 = (v7640 ^ v7618)
  t197 = (v7647 * v7607)
  t198 = (v7654 ^ v7485)
  t199 = (v7665 ^ v7658)
  t200 = (v7576 ^ v7485)
  t201 = (v7717 + v7699)
  t202 = (v7667 | v7600)
  t203 = concat(0x0, ((v7739 == 1) ? 0x1 : 0x0))
  t204 = (v7745 ^ v7743)
  t205 = (v7747 * v7743)
  t206 = (v7758 >> 0x3c)
  t207 = (v7767 >> 0x20)
  t208 = (v7769 >> (zext<64>(extract<7:0>(v7760)) & 0x3f))
  t209 = (v7776 ^ v7754)
  t210 = (v7783 * v7743)
  t211 = (v7790 ^ v7485)
  t212 = concat(0x0, ((v7816 == 1) ? 0x1 : 0x0))
  t213 = (v7826 ^ v7824)
  t214 = (v7830 * v7824)
  t215 = (v7841 >> 0x3c)
  t216 = (v7850 >> 0x20)
  t217 = (v7852 >> (zext<64>(extract<7:0>(v7843)) & 0x3f))
  t218 = zext<?>(v7866)
  t219 = (v7859 ^ v7837)
  t220 = (v7885 * v7824)
  t221 = (v7898 ^ v7896)
  t222 = (v7900 * v7896)
  t223 = (v7911 >> 0x3c)
  t224 = (v7920 >> 0x20)
  t225 = (v7922 >> (zext<64>(extract<7:0>(v7913)) & 0x3f))
  t226 = (v7929 ^ v7907)
  t227 = (v7936 * v7896)
  t228 = (v7943 ^ v7892)
  t229 = (v7956 ^ v7954)
  t230 = (v7960 * v7954)
  t231 = (v7971 >> 0x3c)
  t232 = (v7980 >> 0x20)
  t233 = (v7982 >> (zext<64>(extract<7:0>(v7973)) & 0x3f))
  t234 = (v7996 ^ v7947)
  t235 = (v7989 ^ v7967)
  t236 = (v8005 * v7954)
  t237 = (v8012 ^ v7892)
  t238 = (v8023 ^ v8016)
  t239 = (v8025 | v7998)
  t240 = (v8041 ^ v8039)
  t241 = (v8056 * v8039)
  t242 = (v8067 >> 0x3c)
  t243 = (v8076 >> 0x20)
  t244 = (v8078 >> (zext<64>(extract<7:0>(v8069)) & 0x3f))
  t245 = (v8085 ^ v8063)
  t246 = (v8092 * v8039)
  t247 = (v8099 ^ v7892)
  t248 = (v8110 ^ v8103)
  t249 = (v7719 * v7867)
  t250 = (v8136 - v8119)
  t251 = (v8112 | v8032)
  t252 = concat(0x0, ((v8168 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v8174)
  t254 = (v8197 ^ v8195)
  t255 = (v8199 * v8195)
  t256 = (v8210 >> 0x3c)
  t257 = (v8219 >> 0x20)
  t258 = (v8221 >> (zext<64>(extract<7:0>(v8212)) & 0x3f))
  t259 = (v8228 ^ v8206)
  t260 = (v8235 * v8195)
  t261 = (v8242 ^ v7892)
  t262 = (v8159 + v8119)
  t263 = (v8246 - v8253)
  t264 = (v8269 + v8261)
  t265 = (v8271 * v8182)
  t266 = (v8283 + v8253)
  t267 = (v8412 - v8329)
  t268 = (v8666 ^ v8664)
  t269 = (v8668 * v8664)
  t270 = (v8679 >> 0x3c)
  t271 = (v8688 >> 0x20)
  t272 = (v8690 >> (zext<64>(extract<7:0>(v8681)) & 0x3f))
  t273 = (v8706 ^ v8704)
  t274 = (v8708 * v8704)
  t275 = (v8719 >> 0x3c)
  t276 = (v8728 >> 0x20)
  t277 = (v8730 >> (zext<64>(extract<7:0>(v8721)) & 0x3f))
  t278 = (v8697 ^ v8675)
  t279 = (v8744 * v8664)
  t280 = (v8737 ^ v8715)
  t281 = (v8755 * v8704)
  t282 = (v8762 ^ v8751)
  t283 = (v8773 ^ v8766)
  t284 = (v8662 ^ v8782)
  t285 = (v8797 * v8782)
  t286 = (v8808 >> 0x3c)
  t287 = (v8817 >> 0x20)
  t288 = (v8819 >> (zext<64>(extract<7:0>(v8810)) & 0x3f))
  t289 = (v8826 ^ v8804)
  t290 = (v8833 * v8782)
  t291 = (v8840 ^ v8751)
  t292 = (v8851 ^ v8844)
  t293 = (v8862 ^ v8860)
  t294 = (v8864 * v8860)
  t295 = (v8875 >> 0x3c)
  t296 = (v8884 >> 0x20)
  t297 = (v8886 >> (zext<64>(extract<7:0>(v8877)) & 0x3f))
  t298 = (v8853 | v8775)
  t299 = (v8893 ^ v8871)
  t300 = (v8907 * v8860)
  t301 = (v8914 ^ v8751)
  t302 = (v8925 ^ v8918)
  t303 = (v8927 | v8900)
  t304 = concat(0x0, ((v8946 == 0) ? 0x1 : 0x0))
  t305 = (v9155 - v8337)
  t306 = (v9175 + v9167)
  t307 = (v9212 ^ v9210)
  t308 = (v9214 * v9210)
  t309 = (v9225 >> 0x3c)
  t310 = (v9234 >> 0x20)
  t311 = (v9236 >> (zext<64>(extract<7:0>(v9227)) & 0x3f))
  t312 = (v9243 ^ v9221)
  t313 = (v9267 * v9210)
  t314 = (v9280 ^ v9278)
  t315 = (v9284 * v9278)
  t316 = (v9295 >> 0x3c)
  t317 = (v9304 >> 0x20)
  t318 = (v9306 >> (zext<64>(extract<7:0>(v9297)) & 0x3f))
  t319 = (v9313 ^ v9291)
  t320 = (v9320 * v9278)
  t321 = (v9327 ^ v9274)
  t322 = (v9338 ^ v9331)
  t323 = (v9349 ^ v9347)
  t324 = (v9351 * v9347)
  t325 = (v9362 >> 0x3c)
  t326 = (v9371 >> 0x20)
  t327 = (v9373 >> (zext<64>(extract<7:0>(v9364)) & 0x3f))
  t328 = (v9380 ^ v9358)
  t329 = (v9387 * v9347)
  t330 = (v9394 ^ v9274)
  t331 = (v9405 ^ v9398)
  t332 = (v9450 - v9442)
  t333 = (v9407 | v9340)
  t334 = concat(extract<63:8>(v9398), ((v9469 == 1) ? 0x1 : 0x0))
  t335 = (v9475 ^ v9473)
  t336 = (v9477 * v9473)
  t337 = (v9488 >> 0x3c)
  t338 = (v9497 >> 0x20)
  t339 = (v9499 >> (zext<64>(extract<7:0>(v9490)) & 0x3f))
  t340 = (v9506 ^ v9484)
  t341 = (v9513 * v9473)
  t342 = (v9520 ^ v9274)
  t343 = concat(0x0, ((v9546 == 1) ? 0x1 : 0x0))
  t344 = (v9282 ^ v9563)
  t345 = (v9565 * v9563)
  t346 = (v9576 >> 0x3c)
  t347 = (v9585 >> 0x20)
  t348 = (v9587 >> (zext<64>(extract<7:0>(v9578)) & 0x3f))
  t349 = (v9594 ^ v9572)
  t350 = (v9601 * v9563)
  t351 = (v9608 ^ v9274)
  t352 = (v9612 - v9440)
  t353 = (v9651 + v9643)
  t354 = (v9442 + v8959)
  t355 = (v9677 + v9669)
  t356 = (v9757 * v8972)
  t357 = (v9723 + v8972)
  t358 = (v9759 + v9723)
  t359 = (v9781 * v9763)
  t360 = (v9765 - v9783)
  t361 = (v9773 - v9783)
  t362 = (v9783 + v9795)
  t363 = (v9799 - v9795)
  t364 = (v9763 - v9807)
  t365 = (v9714 + v9807)
  t366 = (v9852 * v9823)
  t367 = (v9815 - v9859)
  t368 = (v9823 - v9859)
  t369 = (v9831 + v9859)
  t370 = (v9909 + v9901)
  t371 = (v9972 * v10025)
  t372 = (v10059 * v10025)
  t373 = (v10191 * v10193)
  t374 = (v10209 * v10199)
  t375 = (v10220 - v10216)
  t376 = (v10199 - v10216)
  t377 = (v10309 * v10313)
  t378 = (v10330 - v10315)
  t379 = (v10346 + v10338)
  t380 = (v10315 + v10299)
  t381 = (v10365 - v10315)
  t382 = (v10363 + v10377)
  t383 = (v10367 - v10377)
  t384 = (v10389 * v10399)
  t385 = (v10406 + v10381)
  t386 = (v10433 * v10025)
  t387 = (v10464 + v6316)
  t388 = (v10466 + v10476)
  t389 = (v10511 + v10503)
  t390 = (v10513 + v9137)
  t391 = (v10543 + v10535)
  t392 = zext<?>(v10607)
  t393 = (v10635 + v10499)
  t394 = (v10647 + v10499)
  t395 = (v10649 + v10645)
  t396 = zext<?>(v10665)
  t397 = (v10657 >> 0x20)
  t398 = zext<?>(v10694)
  t399 = (v10637 + v7699)
  t400 = (v10750 * v10313)
  t401 = (v10756 * v10313)
  t402 = (v10762 + v10758)
  t403 = (v10758 - v10772)
  t404 = (v10784 + v10776)
  t405 = (v10786 * v8175)
  t406 = (v10776 - v10794)
  t407 = (v10806 + v10798)
  t408 = (v10828 + v10820)
  t409 = (v10850 + v10842)
  t410 = (v10872 + v10864)
  t411 = (v10752 + v10645)
  t412 = (v10886 + v10772)
  t413 = (v10894 + v10794)
  t414 = (v10942 + v10934)
  t415 = (v10944 + v9691)
  t416 = (v11126 * v11124)
  t417 = (v11132 >> 0x20)
  t418 = (v11141 >> 0x3c)
  t419 = (v11134 >> (zext<64>(extract<7:0>(v11143)) & 0x3f))
  t420 = (v11150 ^ v11128)
  t421 = (v11159 * v11124)
  t422 = (v11166 ^ v11120)
  t423 = (v11122 << 0x30)
  t424 = (v11177 | v11016)
  t425 = (v11191 * v11170)
  t426 = -(v11193)
  t427 = (v11209 * v11170)
  t428 = (v11215 ^ v11120)
  t429 = (v11217 ^ v11211)
  t430 = (v11231 * v11170)
  t431 = (v11237 - v11233)
  t432 = extract<63:56>(v2048)
  t433 = extract<55:48>(v2048)
  t434 = extract<47:40>(v2048)
  t435 = extract<39:32>(v2048)
  t436 = extract<31:24>(v2048)
  t437 = extract<23:16>(v2048)
  t438 = extract<15:8>(v2048)
  t439 = extract<63:56>(v2050)
  t440 = extract<55:48>(v2050)
  t441 = extract<47:40>(v2050)
  t442 = extract<39:32>(v2050)
  t443 = extract<31:24>(v2050)
  t444 = extract<23:16>(v2050)
  t445 = extract<15:8>(v2050)
  t446 = extract<63:56>(v2054)
  t447 = extract<55:48>(v2054)
  t448 = extract<47:40>(v2054)
  t449 = extract<39:32>(v2054)
  t450 = extract<31:24>(v2054)
  t451 = extract<23:16>(v2054)
  t452 = extract<15:8>(v2054)
  t453 = extract<63:56>(v2058)
  t454 = extract<55:48>(v2058)
  t455 = extract<47:40>(v2058)
  t456 = extract<39:32>(v2058)
  t457 = extract<31:24>(v2058)
  t458 = extract<23:16>(v2058)
  t459 = extract<15:8>(v2058)
  t460 = extract<63:56>(v2056)
  t461 = extract<55:48>(v2056)
  t462 = extract<47:40>(v2056)
  t463 = extract<39:32>(v2056)
  t464 = extract<31:24>(v2056)
  t465 = extract<23:16>(v2056)
  t466 = extract<15:8>(v2056)
  t467 = extract<63:56>(v2051)
  t468 = extract<55:48>(v2051)
  t469 = extract<47:40>(v2051)
  t470 = extract<39:32>(v2051)
  t471 = extract<31:24>(v2051)
  t472 = extract<23:16>(v2051)
  t473 = extract<15:8>(v2051)
  t474 = extract<63:56>(v2053)
  t475 = extract<55:48>(v2053)
  t476 = extract<47:40>(v2053)
  t477 = extract<39:32>(v2053)
  t478 = extract<31:24>(v2053)
  t479 = extract<23:16>(v2053)
  t480 = extract<15:8>(v2053)
  t481 = extract<63:56>(v2055)
  t482 = extract<55:48>(v2055)
  t483 = extract<47:40>(v2055)
  t484 = extract<39:32>(v2055)
  t485 = extract<31:24>(v2055)
  t486 = extract<23:16>(v2055)
  t487 = extract<15:8>(v2055)
  t488 = extract<63:56>(v2057)
  t489 = extract<55:48>(v2057)
  t490 = extract<47:40>(v2057)
  t491 = extract<39:32>(v2057)
  t492 = extract<31:24>(v2057)
  t493 = extract<23:16>(v2057)
  t494 = extract<15:8>(v2057)
  t495 = extract<63:56>(v2403)
  t496 = extract<55:48>(v2403)
  t497 = extract<47:40>(v2403)
  t498 = extract<39:32>(v2403)
  t499 = extract<31:24>(v2403)
  t500 = extract<23:16>(v2403)
  t501 = extract<15:8>(v2403)
  t502 = extract<63:56>(v2059)
  t503 = extract<55:48>(v2059)
  t504 = extract<47:40>(v2059)
  t505 = extract<39:32>(v2059)
  t506 = extract<31:24>(v2059)
  t507 = extract<23:16>(v2059)
  t508 = extract<15:8>(v2059)
  t509 = extract<63:56>(v2049)
  t510 = extract<55:48>(v2049)
  t511 = extract<47:40>(v2049)
  t512 = extract<39:32>(v2049)
  t513 = extract<31:24>(v2049)
  t514 = extract<23:16>(v2049)
  t515 = extract<15:8>(v2049)
  t516 = (v3164 - v3171)
  t517 = (extract<31:0>(v3183) & extract<31:0>(v3098))
  t518 = extract<63:56>(v3186)
  t519 = extract<55:48>(v3186)
  t520 = extract<47:40>(v3186)
  t521 = extract<39:32>(v3186)
  t522 = extract<31:24>(v3185)
  t523 = extract<23:16>(v3185)
  t524 = extract<15:8>(v3185)
  t525 = (v3374 - v3381)
  t526 = ((v3389 == 1) ? 0x1 : 0x0)
  t527 = extract<31:0>(v3393)
  t528 = (v3460 - v3467)
  t529 = extract<31:0>(v3484)
  t530 = (v3547 - v3554)
  t531 = ((v3562 == 1) ? 0x1 : 0x0)
  t532 = extract<31:0>(v3566)
  t533 = (v3486 & extract<31:0>(v3566))
  t534 = extract<63:56>(v3656)
  t535 = extract<55:48>(v3656)
  t536 = extract<47:40>(v3656)
  t537 = extract<39:32>(v3656)
  t538 = extract<31:24>(v3656)
  t539 = extract<23:16>(v3656)
  t540 = extract<15:8>(v3656)
  t541 = (v4364 - v4371)
  t542 = (extract<31:0>(v4388) & extract<31:0>(v4313))
  t543 = extract<63:56>(v5082)
  t544 = extract<55:48>(v5082)
  t545 = extract<47:40>(v5082)
  t546 = extract<39:32>(v5082)
  t547 = extract<31:24>(v5082)
  t548 = extract<23:16>(v5082)
  t549 = extract<15:8>(v5082)
  t550 = extract<63:56>(v5148)
  t551 = extract<55:48>(v5148)
  t552 = extract<47:40>(v5148)
  t553 = extract<39:32>(v5148)
  t554 = extract<31:24>(v5148)
  t555 = extract<23:16>(v5148)
  t556 = extract<15:8>(v5148)
  t557 = (v5216 & extract<31:0>(v3393))
  t558 = extract<63:56>(v6289)
  t559 = extract<55:48>(v6289)
  t560 = extract<47:40>(v6289)
  t561 = extract<39:32>(v6289)
  t562 = extract<31:24>(v6289)
  t563 = extract<23:16>(v6289)
  t564 = extract<15:8>(v6289)
  t565 = extract<63:56>(v6316)
  t566 = extract<55:48>(v6316)
  t567 = extract<47:40>(v6316)
  t568 = extract<39:32>(v6316)
  t569 = extract<31:24>(v6316)
  t570 = extract<23:16>(v6316)
  t571 = extract<15:8>(v6316)
  t572 = extract<63:56>(v6473)
  t573 = extract<55:48>(v6473)
  t574 = extract<47:40>(v6473)
  t575 = extract<39:32>(v6473)
  t576 = extract<31:24>(v6473)
  t577 = extract<23:16>(v6473)
  t578 = extract<15:8>(v6473)
  t579 = extract<63:56>(v6672)
  t580 = extract<55:48>(v6672)
  t581 = extract<47:40>(v6672)
  t582 = extract<39:32>(v6672)
  t583 = extract<31:24>(v6672)
  t584 = extract<23:16>(v6672)
  t585 = extract<15:8>(v6672)
  t586 = extract<63:56>(v7699)
  t587 = extract<55:48>(v7699)
  t588 = extract<47:40>(v7699)
  t589 = extract<39:32>(v7699)
  t590 = extract<31:24>(v7699)
  t591 = extract<23:16>(v7699)
  t592 = extract<15:8>(v7699)
  t593 = (v7794 - v7801)
  t594 = (extract<31:0>(v7818) & extract<31:0>(v7741))
  t595 = extract<63:56>(v7867)
  t596 = extract<55:48>(v7867)
  t597 = extract<47:40>(v7867)
  t598 = extract<39:32>(v7867)
  t599 = extract<31:24>(v7866)
  t600 = extract<23:16>(v7866)
  t601 = extract<15:8>(v7866)
  t602 = extract<63:56>(v7958)
  t603 = extract<55:48>(v7958)
  t604 = extract<47:40>(v7958)
  t605 = extract<39:32>(v7958)
  t606 = extract<31:24>(v7958)
  t607 = extract<23:16>(v7958)
  t608 = extract<15:8>(v7958)
  t609 = (extract<31:0>(v8172) & 0x1)
  t610 = extract<63:56>(v8175)
  t611 = extract<55:48>(v8175)
  t612 = extract<47:40>(v8175)
  t613 = extract<39:32>(v8175)
  t614 = extract<31:24>(v8174)
  t615 = extract<23:16>(v8174)
  t616 = extract<15:8>(v8174)
  t617 = extract<63:56>(v8329)
  t618 = extract<55:48>(v8329)
  t619 = extract<47:40>(v8329)
  t620 = extract<39:32>(v8329)
  t621 = extract<31:24>(v8329)
  t622 = extract<23:16>(v8329)
  t623 = extract<15:8>(v8329)
  t624 = extract<63:56>(v8662)
  t625 = extract<55:48>(v8662)
  t626 = extract<47:40>(v8662)
  t627 = extract<39:32>(v8662)
  t628 = extract<31:24>(v8662)
  t629 = extract<23:16>(v8662)
  t630 = extract<15:8>(v8662)
  t631 = extract<63:56>(v8959)
  t632 = extract<55:48>(v8959)
  t633 = extract<47:40>(v8959)
  t634 = extract<39:32>(v8959)
  t635 = extract<31:24>(v8959)
  t636 = extract<23:16>(v8959)
  t637 = extract<15:8>(v8959)
  t638 = extract<63:56>(v8974)
  t639 = extract<55:48>(v8974)
  t640 = extract<47:40>(v8974)
  t641 = extract<39:32>(v8974)
  t642 = extract<31:24>(v8974)
  t643 = extract<23:16>(v8974)
  t644 = extract<15:8>(v8974)
  t645 = extract<63:56>(v8987)
  t646 = extract<55:48>(v8987)
  t647 = extract<47:40>(v8987)
  t648 = extract<39:32>(v8987)
  t649 = extract<31:24>(v8987)
  t650 = extract<23:16>(v8987)
  t651 = extract<15:8>(v8987)
  t652 = (v9531 - v9538)
  t653 = extract<63:56>(v9691)
  t654 = extract<55:48>(v9691)
  t655 = extract<47:40>(v9691)
  t656 = extract<39:32>(v9691)
  t657 = extract<31:24>(v9691)
  t658 = extract<23:16>(v9691)
  t659 = extract<15:8>(v9691)
  t660 = extract<63:56>(v9925)
  t661 = extract<55:48>(v9925)
  t662 = extract<47:40>(v9925)
  t663 = extract<39:32>(v9925)
  t664 = extract<31:24>(v9925)
  t665 = extract<23:16>(v9925)
  t666 = extract<15:8>(v9925)
  t667 = extract<63:56>(v10036)
  t668 = extract<55:48>(v10036)
  t669 = extract<47:40>(v10036)
  t670 = extract<39:32>(v10036)
  t671 = extract<31:24>(v10036)
  t672 = extract<23:16>(v10036)
  t673 = extract<15:8>(v10036)
  t674 = extract<63:56>(v10071)
  t675 = extract<55:48>(v10071)
  t676 = extract<47:40>(v10071)
  t677 = extract<39:32>(v10071)
  t678 = extract<31:24>(v10071)
  t679 = extract<23:16>(v10071)
  t680 = extract<15:8>(v10071)
  t681 = extract<63:56>(v10278)
  t682 = extract<55:48>(v10278)
  t683 = extract<47:40>(v10278)
  t684 = extract<39:32>(v10278)
  t685 = extract<31:24>(v10278)
  t686 = extract<23:16>(v10278)
  t687 = extract<15:8>(v10278)
  t688 = extract<63:56>(v10410)
  t689 = extract<55:48>(v10410)
  t690 = extract<47:40>(v10410)
  t691 = extract<39:32>(v10410)
  t692 = extract<31:24>(v10410)
  t693 = extract<23:16>(v10410)
  t694 = extract<15:8>(v10410)
  t695 = extract<63:56>(v10445)
  t696 = extract<55:48>(v10445)
  t697 = extract<47:40>(v10445)
  t698 = extract<39:32>(v10445)
  t699 = extract<31:24>(v10445)
  t700 = extract<23:16>(v10445)
  t701 = extract<15:8>(v10445)
  t702 = (extract<31:0>(v10605) + 0x8d111bf5)
  t703 = extract<31:0>((0xffffffff87dbda77 + v10657))
  t704 = (extract<31:0>(v10687) + 0xb3509b64)
  t705 = extract<63:56>(v10729)
  t706 = extract<55:48>(v10729)
  t707 = extract<47:40>(v10729)
  t708 = extract<39:32>(v10729)
  t709 = extract<31:24>(v10729)
  t710 = extract<23:16>(v10729)
  t711 = extract<15:8>(v10729)
  t712 = extract<63:56>(v10998)
  t713 = extract<55:48>(v10998)
  t714 = extract<47:40>(v10998)
  t715 = extract<39:32>(v10998)
  t716 = extract<31:24>(v10998)
  t717 = extract<23:16>(v10998)
  t718 = extract<15:8>(v10998)
  t719 = extract<63:56>(v11006)
  t720 = extract<55:48>(v11006)
  t721 = extract<47:40>(v11006)
  t722 = extract<39:32>(v11006)
  t723 = extract<31:24>(v11006)
  t724 = extract<23:16>(v11006)
  t725 = extract<15:8>(v11006)
  t726 = extract<63:56>(v11038)
  t727 = extract<55:48>(v11038)
  t728 = extract<47:40>(v11038)
  t729 = extract<39:32>(v11038)
  t730 = extract<31:24>(v11038)
  t731 = extract<23:16>(v11038)
  t732 = extract<15:8>(v11038)
  t733 = extract<63:56>(v11036)
  t734 = extract<55:48>(v11036)
  t735 = extract<47:40>(v11036)
  t736 = extract<39:32>(v11036)
  t737 = extract<31:24>(v11036)
  t738 = extract<23:16>(v11036)
  t739 = extract<15:8>(v11036)
  t740 = extract<7:0>(v11184)
  t741 = (0x2 * extract<7:0>(v11184))
  t742 = (0x3 * extract<7:0>(v11184))
  t743 = (0x4 * extract<7:0>(v11184))
  t744 = (0x5 * extract<7:0>(v11184))
  t745 = (0x6 * extract<7:0>(v11184))
  t746 = (0x7 * extract<7:0>(v11184))
  t747 = (0x8 * extract<7:0>(v11184))
  t748 = (0x9 * extract<7:0>(v11184))
  t749 = (0xa * extract<7:0>(v11184))
  t750 = (0xb * extract<7:0>(v11184))
  t751 = (0xc * extract<7:0>(v11184))
  t752 = (0xd * extract<7:0>(v11184))
  t753 = (0xe * extract<7:0>(v11184))
  t754 = (0xf * extract<7:0>(v11184))
  t755 = (0x10 * extract<7:0>(v11184))
  t756 = (0x11 * extract<7:0>(v11184))
  t757 = (0x12 * extract<7:0>(v11184))
  t758 = (0x13 * extract<7:0>(v11184))
  t759 = (0x14 * extract<7:0>(v11184))
  t760 = (0x15 * extract<7:0>(v11184))
  t761 = (0x16 * extract<7:0>(v11184))
  t762 = (0x17 * extract<7:0>(v11184))
  t763 = (0x18 * extract<7:0>(v11184))
  t764 = (0x19 * extract<7:0>(v11184))
  t765 = (0x1a * extract<7:0>(v11184))
  t766 = (0x1b * extract<7:0>(v11184))
  t767 = (0x1c * extract<7:0>(v11184))
  t768 = (0x1d * extract<7:0>(v11184))
  t769 = (0x1e * extract<7:0>(v11184))
  t770 = (0x1f * extract<7:0>(v11184))
  t771 = (0x20 * extract<7:0>(v11184))
  t772 = (0x21 * extract<7:0>(v11184))
  t773 = (0x22 * extract<7:0>(v11184))
  t774 = (0x23 * extract<7:0>(v11184))
  t775 = (0x24 * extract<7:0>(v11184))
  t776 = (0x25 * extract<7:0>(v11184))
  t777 = (0x26 * extract<7:0>(v11184))
  t778 = (0x27 * extract<7:0>(v11184))
  t779 = (0x28 * extract<7:0>(v11184))
  t780 = (0x29 * extract<7:0>(v11184))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f8b960: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14020ce99: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14020cea8: mov rdi, rdx
    rdi = v2829;

    // 0x14020ceab: xor rdi, rax
    rdi = t1;

    // 0x14020ceae: imul rdi, rax
    rdi = t2;

    // 0x14020ceb2: mov rcx, rdi
    rcx = v2842;

    // 0x14020ceb5: shr rcx, 0x3c
    rcx = t3;

    // 0x14020ceb9: mov rsi, rdi
    rsi = v2842;

    // 0x14020cebc: shr rsi, 0x20
    rsi = t4;

    // 0x14020cec0: shr rsi, cl
    rsi = t5;

    // 0x14020cecd: mov r9, rdx
    r9 = v2829;

    // 0x14020ced0: xor r9, r8
    r9 = t6;

    // 0x14020ced3: imul r9, r8
    r9 = t7;

    // 0x14020ced7: mov rcx, r9
    rcx = v2882;

    // 0x14020ceda: shr rcx, 0x3c
    rcx = t8;

    // 0x14020cede: mov r10, r9
    r10 = v2882;

    // 0x14020cee1: shr r10, 0x20
    r10 = t9;

    // 0x14020cee5: shr r10, cl
    r10 = t10;

    // 0x14020cee8: xor rsi, rdi
    rsi = t11;

    // 0x14020ceeb: imul rsi, rax
    rsi = t12;

    // 0x14020ceef: xor r10, r9
    r10 = t13;

    // 0x14020cef2: imul r10, r8
    r10 = t14;

    // 0x14020cef6: xor r10, rsi
    r10 = t15;

    // 0x14020cf03: add rax, r10
    rax = t16;

    // 0x14020cf10: mov r8, rdx
    r8 = v2829;

    // 0x14020cf13: xor r8, rdi
    r8 = t17;

    // 0x14020cf16: imul r8, rdi
    r8 = t18;

    // 0x14020cf1a: mov rcx, r8
    rcx = v2961;

    // 0x14020cf1d: shr rcx, 0x3c
    rcx = t19;

    // 0x14020cf21: mov r9, r8
    r9 = v2961;

    // 0x14020cf24: shr r9, 0x20
    r9 = t20;

    // 0x14020cf28: shr r9, cl
    r9 = t21;

    // 0x14020cf2b: xor r9, r8
    r9 = t22;

    // 0x14020cf2e: imul r9, rdi
    r9 = t23;

    // 0x14020cf32: xor r9, rsi
    r9 = t24;

    // 0x14020cf3f: xor r8, r9
    r8 = t25;

    // 0x14020cf4c: mov r9, rdx
    r9 = v2829;

    // 0x14020cf4f: xor r9, rdi
    r9 = t26;

    // 0x14020cf52: imul r9, rdi
    r9 = t27;

    // 0x14020cf56: mov rcx, r9
    rcx = v3028;

    // 0x14020cf59: shr rcx, 0x3c
    rcx = t28;

    // 0x14020cf5d: mov r10, r9
    r10 = v3028;

    // 0x14020cf60: shr r10, 0x20
    r10 = t29;

    // 0x14020cf64: shr r10, cl
    r10 = t30;

    // 0x14020cf67: xor r10, r9
    r10 = t31;

    // 0x14020cf6a: imul r10, rdi
    r10 = t32;

    // 0x14020cf6e: xor r10, rsi
    r10 = t33;

    // 0x14020cf7b: xor rcx, r10
    rcx = t34;

    // 0x14020cf80: or rcx, r8
    rcx = t35;

    // 0x14020cf83: sete dil
    rdi = t36;

    // 0x14020cf91: mov r9, rdx
    r9 = v2829;

    // 0x14020cf94: xor r9, r8
    r9 = t37;

    // 0x14020cf97: imul r9, r8
    r9 = t38;

    // 0x14020cf9b: mov rcx, r9
    rcx = v3111;

    // 0x14020cf9e: shr rcx, 0x3c
    rcx = t39;

    // 0x14020cfa2: mov r10, r9
    r10 = v3111;

    // 0x14020cfa5: shr r10, 0x20
    r10 = t40;

    // 0x14020cfa9: shr r10, cl
    r10 = t41;

    // 0x14020cfac: mov rbp, qword ptr [r12 + 0x1b0]
    rbp = v2770;

    // 0x14020cfb9: xor r10, r9
    r10 = t42;

    // 0x14020cfbc: imul r10, r8
    r10 = t43;

    // 0x14020cfc0: xor r10, rsi
    r10 = t44;

    // 0x14020cfd5: sete cl
    rcx = t45;

    // 0x14020cfd8: and ecx, edi
    rcx = t46;

    // 0x14020cfe2: imul rax, rcx
    rax = t47;

    // 0x14020d004: mov r10, rcx
    r10 = v3229;

    // 0x14020d019: sub rdi, rax
    rdi = t48;

    // 0x14020d026: mov r9, rdx
    r9 = v2829;

    // 0x14020d029: xor r9, rsi
    r9 = t49;

    // 0x14020d02c: imul r9, rsi
    r9 = t50;

    // 0x14020d030: mov rcx, r9
    rcx = v3279;

    // 0x14020d033: shr rcx, 0x3c
    rcx = t51;

    // 0x14020d037: mov r8, r9
    r8 = v3279;

    // 0x14020d03a: shr r8, 0x20
    r8 = t52;

    // 0x14020d03e: shr r8, cl
    r8 = t53;

    // 0x14020d045: xor r8, r9
    r8 = t54;

    // 0x14020d048: imul r8, rsi
    r8 = t55;

    // 0x14020d056: mov r10, rdx
    r10 = v2829;

    // 0x14020d059: xor r10, r9
    r10 = t56;

    // 0x14020d05c: imul r10, r9
    r10 = t57;

    // 0x14020d060: mov rcx, r10
    rcx = v3334;

    // 0x14020d063: shr rcx, 0x3c
    rcx = t58;

    // 0x14020d067: mov rsi, r10
    rsi = v3334;

    // 0x14020d06a: shr rsi, 0x20
    rsi = t59;

    // 0x14020d06e: shr rsi, cl
    rsi = t60;

    // 0x14020d071: xor rsi, r10
    rsi = t61;

    // 0x14020d074: imul rsi, r9
    rsi = t62;

    // 0x14020d078: xor r8, rsi
    r8 = t63;

    // 0x14020d08d: sete bl
    rbx = t64;

    // 0x14020d0a1: mov r9, rdx
    r9 = v2829;

    // 0x14020d0a4: xor r9, r8
    r9 = t65;

    // 0x14020d0a7: imul r9, r8
    r9 = t66;

    // 0x14020d0ab: mov rcx, r9
    rcx = v3420;

    // 0x14020d0ae: shr rcx, 0x3c
    rcx = t67;

    // 0x14020d0b2: mov r10, r9
    r10 = v3420;

    // 0x14020d0b5: shr r10, 0x20
    r10 = t68;

    // 0x14020d0b9: shr r10, cl
    r10 = t69;

    // 0x14020d0bc: xor r10, r9
    r10 = t70;

    // 0x14020d0bf: imul r10, r8
    r10 = t71;

    // 0x14020d0c3: xor r10, rsi
    r10 = t72;

    // 0x14020d0d6: sete r8b
    r8 = t73;

    // 0x14020d0da: mov r11d, r8d
    r11 = t74;

    // 0x14020d0ec: mov r9, rdx
    r9 = v2829;

    // 0x14020d0ef: xor r9, r8
    r9 = t75;

    // 0x14020d0f2: imul r9, r8
    r9 = t76;

    // 0x14020d0f6: mov rcx, r9
    rcx = v3507;

    // 0x14020d0f9: shr rcx, 0x3c
    rcx = t77;

    // 0x14020d0fd: mov r10, r9
    r10 = v3507;

    // 0x14020d100: shr r10, 0x20
    r10 = t78;

    // 0x14020d104: shr r10, cl
    r10 = t79;

    // 0x14020d107: xor r10, r9
    r10 = t80;

    // 0x14020d10a: imul r10, r8
    r10 = t81;

    // 0x14020d10e: xor r10, rsi
    r10 = t82;

    // 0x14020d124: sete r8b
    r8 = t83;

    // 0x14020d12d: mov ecx, r11d
    rcx = t74;

    // 0x14020d130: and ecx, r8d
    rcx = t84;

    // 0x14020d133: mov r10, rcx
    r10 = v3578;

    // 0x14020d140: mov r9, rdx
    r9 = v2829;

    // 0x14020d143: xor r9, r8
    r9 = t85;

    // 0x14020d146: imul r9, r8
    r9 = t86;

    // 0x14020d14a: mov rcx, r9
    rcx = v3598;

    // 0x14020d14d: shr rcx, 0x3c
    rcx = t87;

    // 0x14020d151: mov r11, r9
    r11 = v3598;

    // 0x14020d154: shr r11, 0x20
    r11 = t88;

    // 0x14020d158: shr r11, cl
    r11 = t89;

    // 0x14020d163: xor r11, r9
    r11 = t90;

    // 0x14020d166: imul r11, r8
    r11 = t91;

    // 0x14020d16a: xor r11, rsi
    r11 = t92;

    // 0x14020d172: add rdi, rax
    rdi = v3204;

    // 0x14020d175: mov rax, r11
    rax = v3656;

    // 0x14020d178: sub rax, rdi
    rax = t93;

    // 0x14020d185: add r13, rax
    r13 = t94;

    // 0x14020d19b: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x14020d1b3: mov r9, rsi
    r9 = v3723;

    // 0x14020d1bd: mov rcx, r9
    rcx = v3740;

    // 0x14020d1c4: mov rax, r9
    rax = v3740;

    // 0x14020d1ce: add r13, rdi
    r13 = v3674;

    // 0x14020d1e2: mov r8, rsi
    r8 = v3723;

    // 0x14020d1ec: mov rcx, r8
    rcx = v3799;

    // 0x14020d1f3: mov r9, r8
    r9 = v3799;

    // 0x14020d218: sub rdi, r13
    rdi = t95;

    // 0x14020d253: mov r8, rsi
    r8 = v3723;

    // 0x14020d25d: mov rcx, r8
    rcx = v3939;

    // 0x14020d264: mov r9, r8
    r9 = v3939;

    // 0x14020d29b: mov r8, rsi
    r8 = v3723;

    // 0x14020d2a5: mov rcx, r8
    rcx = v4025;

    // 0x14020d2ac: mov r9, r8
    r9 = v4025;

    // 0x14020d2e6: mov r10, rdx
    r10 = v2829;

    // 0x14020d2e9: xor r10, r9
    r10 = t96;

    // 0x14020d2ec: imul r10, r9
    r10 = t97;

    // 0x14020d2f0: mov rcx, r10
    rcx = v4116;

    // 0x14020d2f3: shr rcx, 0x3c
    rcx = t98;

    // 0x14020d2f7: mov r8, r10
    r8 = v4116;

    // 0x14020d2fa: shr r8, 0x20
    r8 = t99;

    // 0x14020d2fe: shr r8, cl
    r8 = t100;

    // 0x14020d30b: mov r15, rdx
    r15 = v2829;

    // 0x14020d30e: xor r15, r11
    r15 = t101;

    // 0x14020d311: imul r15, r11
    r15 = t102;

    // 0x14020d315: mov rcx, r15
    rcx = v4156;

    // 0x14020d318: shr rcx, 0x3c
    rcx = t103;

    // 0x14020d31c: mov rdi, r15
    rdi = v4156;

    // 0x14020d31f: shr rdi, 0x20
    rdi = t104;

    // 0x14020d323: shr rdi, cl
    rdi = t105;

    // 0x14020d326: xor r8, r10
    r8 = t106;

    // 0x14020d329: imul r8, r9
    r8 = t107;

    // 0x14020d32d: xor rdi, r15
    rdi = t108;

    // 0x14020d330: imul rdi, r11
    rdi = t109;

    // 0x14020d334: xor r8, rdi
    r8 = t110;

    // 0x14020d341: xor r9, r8
    r9 = t111;

    // 0x14020d34e: mov r10, rdx
    r10 = v2829;

    // 0x14020d351: xor r10, r8
    r10 = t112;

    // 0x14020d354: imul r10, r8
    r10 = t113;

    // 0x14020d358: mov rcx, r10
    rcx = v4234;

    // 0x14020d35b: shr rcx, 0x3c
    rcx = t114;

    // 0x14020d35f: mov r11, r10
    r11 = v4234;

    // 0x14020d362: shr r11, 0x20
    r11 = t115;

    // 0x14020d366: shr r11, cl
    r11 = t116;

    // 0x14020d369: xor r11, r10
    r11 = t117;

    // 0x14020d36c: imul r11, r8
    r11 = t118;

    // 0x14020d370: xor r11, rdi
    r11 = t119;

    // 0x14020d37d: xor rcx, r11
    rcx = t120;

    // 0x14020d389: or rcx, r9
    rcx = t121;

    // 0x14020d38c: sete bl
    rbx = t122;

    // 0x14020d399: xor rdx, r8
    rdx = t123;

    // 0x14020d39c: imul rdx, r8
    rdx = t124;

    // 0x14020d3a0: mov rcx, rdx
    rcx = v4324;

    // 0x14020d3a3: shr rcx, 0x3c
    rcx = t125;

    // 0x14020d3a7: mov r9, rdx
    r9 = v4324;

    // 0x14020d3aa: shr r9, 0x20
    r9 = t126;

    // 0x14020d3ae: shr r9, cl
    r9 = t127;

    // 0x14020d3b1: xor r9, rdx
    r9 = t128;

    // 0x14020d3b4: imul r9, r8
    r9 = t129;

    // 0x14020d3b8: xor r9, rdi
    r9 = t130;

    // 0x14020d3cb: sete r15b
    r15 = t131;

    // 0x14020d3cf: and r15d, ebx
    r15 = t132;

    // 0x14020d3e3: mov rcx, rsi
    rcx = v4407;

    // 0x14020d3ea: mov rbx, rsi
    rbx = v4407;

    // 0x14020d3fe: mov rax, rbx
    rax = v4447;

    // 0x14020d401: sub rax, r13
    rax = t133;

    // 0x14020d404: mov rdi, qword ptr [rsp + 8]
    rdi = v3878;

    // 0x14020d409: sub rax, rdi
    rax = v4456;

    // 0x14020d416: add r14, rax
    r14 = t134;

    // 0x14020d419: or r10d, r15d
    r10 = t132;

    // 0x14020d451: mov r12, qword ptr [rsp + 0x50]
    r12 = v2673;

    // 0x14020d456: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2742;

    // 0x14020d468: mov r8, r9
    r8 = v4559;

    // 0x14020d472: mov rcx, r8
    rcx = v4572;

    // 0x14020d479: mov rax, r8
    rax = v4572;

    // 0x14020d494: mov r8, r9
    r8 = v4559;

    // 0x14020d49e: mov rcx, r8
    rcx = v4623;

    // 0x14020d4a5: mov r11, r8
    r11 = v4623;

    // 0x14020d4cc: add r8, r13
    r8 = v3769;

    // 0x14020d4d9: sub r10, r8
    r10 = t135;

    // 0x14020d500: mov rdi, r9
    rdi = v4559;

    // 0x14020d50a: mov rcx, rdi
    rcx = v4760;

    // 0x14020d511: mov rsi, rdi
    rsi = v4760;

    // 0x14020d543: mov r11, r9
    r11 = v4559;

    // 0x14020d54d: mov rcx, r11
    rcx = v4844;

    // 0x14020d554: mov rdi, r11
    rdi = v4844;

    // 0x14020d57f: mov rdi, rcx
    rdi = v4905;

    // 0x14020d593: mov rcx, r9
    rcx = v4923;

    // 0x14020d59a: mov rdx, r9
    rdx = v4923;

    // 0x14020d5b0: mov rbp, qword ptr [r12]
    rbp = v2710;

    // 0x14020d5c4: sub rdx, r13
    rdx = t136;

    // 0x14020d5c7: sub rdx, qword ptr [rsp + 8]
    rdx = v4997;

    // 0x14020d5cc: sub rdx, r14
    rdx = v5005;

    // 0x14020d5cf: sub rdx, r10
    rdx = v5013;

    // 0x14020d5dc: add rsi, rdx
    rsi = t137;

    // 0x14020d5df: add r8, rbp
    r8 = t138;

    // 0x14020d5e2: add r8, r10
    r8 = v5039;

    // 0x14020d5ef: add rdx, r8
    rdx = t139;

    // 0x14020d5f2: mov rcx, rdi
    rcx = v4952;

    // 0x14020d5fe: add rdx, rsi
    rdx = v5057;

    // 0x14020d606: mov r11, qword ptr [rsp + 0x48]
    r11 = v3140;

    // 0x14020d611: mov r8b, byte ptr [rsp + 0x10]
    r8 = t140;

    // 0x14020d616: or r8b, sil
    r8 = t141;

    // 0x14020d619: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14020d61e: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14020d626: sub rsi, rdi
    rsi = t142;

    // 0x14020d631: or r8, rcx
    r8 = v5130;

    // 0x14020d634: imul r8, rsi
    r8 = v5120;

    // 0x14020d638: add r8, rdi
    r8 = t143;

    // 0x14020d63b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14020d648: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x14020d667: mov r9d, dword ptr [rsp + 0x28]
    r9 = t144;

    // 0x14020d66f: mov ecx, dword ptr [rsp + 0x2c]
    rcx = t145;

    // 0x14020d673: and ecx, dword ptr [rsp + 0x34]
    rcx = t146;

    // 0x14020d684: mov r9, rbp
    r9 = v4977;

    // 0x14020d6bc: or edx, r15d
    rdx = t132;

    // 0x14020d71c: mov rbp, qword ptr [rsp + 0x58]
    rbp = v4681;

    // 0x14020d72b: mov rsi, qword ptr [rsp + 0x38]
    rsi = v4952;

    // 0x14020d765: mov r9, r10
    r9 = v5169;

    // 0x14020d7c0: mov rdx, rbp
    rdx = v5462;

    // 0x14020d7ea: mov rcx, qword ptr [rsp + 0x40]
    rcx = v4977;

    // 0x14020d7f2: add rdi, qword ptr [rsp + 0x78]
    rdi = t147;

    // 0x14020d7f7: mov r14, qword ptr [rsp + 0x70]
    r14 = v3627;

    // 0x14020d800: add rbx, qword ptr [r12 + 0x120]
    rbx = t148;

    // 0x14020d808: sub rbx, rdi
    rbx = v5778;

    // 0x14020d815: add r8, rbx
    r8 = t149;

    // 0x14020d818: mov r15, qword ptr [rsp + 0x68]
    r15 = v3865;

    // 0x14020d821: mov r11, qword ptr [rsp + 0x10]
    r11 = v5156;

    // 0x14020d82a: mov r9, rax
    r9 = v5812;

    // 0x14020d82d: sub r9, rdi
    r9 = v5814;

    // 0x14020d830: sub r9, r8
    r9 = v5816;

    // 0x14020d840: add r8, rdi
    r8 = v5774;

    // 0x14020d84d: add rdi, r8
    rdi = v5850;

    // 0x14020d854: add rdi, rbx
    rdi = v5852;

    // 0x14020d869: mov r8, r10
    r8 = v5169;

    // 0x14020d875: mov rbx, r10
    rbx = v5169;

    // 0x14020d884: add rbx, r10
    rbx = v5169;

    // 0x14020d8cb: add r8, rdi
    r8 = v6025;

    // 0x14020d8f5: mov rdi, qword ptr [rsp + 0x88]
    rdi = v3186;

    // 0x14020d8fd: imul rax, rdi
    rax = t150;

    // 0x14020d90b: imul rcx, rdi
    rcx = t151;

    // 0x14020d919: add rdi, rcx
    rdi = t152;

    // 0x14020d925: sub rcx, rdi
    rcx = v6087;

    // 0x14020d932: add r8, rcx
    r8 = t153;

    // 0x14020d939: sub rcx, r8
    rcx = v6105;

    // 0x14020d946: add r9, rcx
    r9 = t154;

    // 0x14020d94d: sub rcx, r9
    rcx = v6127;

    // 0x14020d95a: lea rbx, [rcx + r10]
    rbx = t155;

    // 0x14020d964: sub rcx, rbx
    rcx = v6149;

    // 0x14020d971: add r14, rcx
    r14 = t156;

    // 0x14020d978: sub rcx, r14
    rcx = v6165;

    // 0x14020d97b: add rcx, r10
    rcx = t157;

    // 0x14020d982: add rax, r11
    rax = t158;

    // 0x14020d985: add rax, rdi
    rax = v6207;

    // 0x14020d988: add rax, r8
    rax = v6215;

    // 0x14020d98b: add rax, r9
    rax = v6223;

    // 0x14020d98e: add rax, rbx
    rax = v6231;

    // 0x14020d991: add rax, r14
    rax = v6239;

    // 0x14020d994: add rax, rcx
    rax = v6247;

    // 0x14020d9a1: add rcx, rax
    rcx = t159;

    // 0x14020d9a4: add rcx, qword ptr [rsp + 8]
    rcx = t160;

    // 0x14020d9b0: pop rbp
    rbp = v2057;

    // 0x141964f67: mov rbp, rsp
    rbp = v6294;

    // 0x141964f71: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x141964f79: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v6037;

    // 0x141964f95: mov rdx, rcx
    rdx = v6329;

    // 0x141964f98: sub rdx, r10
    rdx = t161;

    // 0x141964f9b: mov rax, rdx
    rax = v6333;

    // 0x141964f9e: sub rax, r14
    rax = t162;

    // 0x141964fab: add rdi, rax
    rdi = t163;

    // 0x141964fda: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141965003: add r14, r10
    r14 = t164;

    // 0x141965006: mov rbx, r10
    rbx = v6316;

    // 0x141965010: add r14, rdi
    r14 = v6452;

    // 0x141965024: mov rdi, rcx
    rdi = v6329;

    // 0x141965027: mov r10, r8
    r10 = v6410;

    // 0x14196502d: mov r8, rdi
    r8 = v6505;

    // 0x14196504b: add rax, r9
    rax = v6537;

    // 0x141965076: add rax, r8
    rax = v6606;

    // 0x14196508a: sub rdx, rax
    rdx = t165;

    // 0x141965097: add rdi, rdx
    rdi = t166;

    // 0x14196509e: add rax, rbx
    rax = t167;

    // 0x1419650a1: add rax, rdi
    rax = v6664;

    // 0x1419650d6: imul rsi, r15
    rsi = v6730;

    // 0x1419650dd: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141965102: add rax, rdi
    rax = v6786;

    // 0x14196510c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141965119: mov r11, rax
    r11 = v6817;

    // 0x14196511f: mov r13, r12
    r13 = v4557;

    // 0x141965122: mov r12, rax
    r12 = v6817;

    // 0x14196513a: mov r10, r8
    r10 = v6859;

    // 0x141965148: add r10, r9
    r10 = v6872;

    // 0x141965152: mov rsi, r15
    rsi = v6884;

    // 0x141965159: add rsi, r10
    rsi = v6876;

    // 0x1419651c7: mov r11, rdx
    r11 = v6914;

    // 0x14196528f: mov r11, rax
    r11 = v7379;

    // 0x141965299: mov r14, r13
    r14 = v6830;

    // 0x14196529c: mov r13, qword ptr [r13 + 0x158]
    r13 = v2059;

    // 0x1419652ad: mov r8, r13
    r8 = v7426;

    // 0x1419652b0: xor r8, rdi
    r8 = t168;

    // 0x1419652b3: imul r8, rdi
    r8 = t169;

    // 0x1419652b7: mov rcx, r8
    rcx = v7439;

    // 0x1419652ba: shr rcx, 0x3c
    rcx = t170;

    // 0x1419652be: mov rsi, r8
    rsi = v7439;

    // 0x1419652c1: shr rsi, 0x20
    rsi = t171;

    // 0x1419652c5: shr rsi, cl
    rsi = t172;

    // 0x1419652d5: xor rsi, r8
    rsi = t173;

    // 0x1419652d8: imul rsi, rdi
    rsi = t174;

    // 0x1419652e6: mov rdi, r13
    rdi = v7426;

    // 0x1419652e9: xor rdi, rdx
    rdi = t175;

    // 0x1419652ec: imul rdi, rdx
    rdi = t176;

    // 0x1419652f0: mov rcx, rdi
    rcx = v7500;

    // 0x1419652f3: shr rcx, 0x3c
    rcx = t177;

    // 0x1419652f7: mov rax, rdi
    rax = v7500;

    // 0x1419652fa: shr rax, 0x20
    rax = t178;

    // 0x1419652fe: shr rax, cl
    rax = t179;

    // 0x14196530b: mov r9, r13
    r9 = v7426;

    // 0x14196530e: xor r9, r8
    r9 = t180;

    // 0x141965311: imul r9, r8
    r9 = t181;

    // 0x141965315: mov rcx, r9
    rcx = v7540;

    // 0x141965318: shr rcx, 0x3c
    rcx = t182;

    // 0x14196531c: mov r10, r9
    r10 = v7540;

    // 0x14196531f: shr r10, 0x20
    r10 = t183;

    // 0x141965323: shr r10, cl
    r10 = t184;

    // 0x141965326: xor rax, rdi
    rax = t185;

    // 0x141965329: imul rax, rdx
    rax = t186;

    // 0x14196532d: xor r10, r9
    r10 = t187;

    // 0x141965330: imul r10, r8
    r10 = t188;

    // 0x141965334: xor r10, rsi
    r10 = t189;

    // 0x141965341: xor r8, r10
    r8 = t190;

    // 0x14196534e: mov rdi, r13
    rdi = v7426;

    // 0x141965351: xor rdi, rdx
    rdi = t191;

    // 0x141965354: imul rdi, rdx
    rdi = t192;

    // 0x141965358: mov rcx, rdi
    rcx = v7618;

    // 0x14196535b: shr rcx, 0x3c
    rcx = t193;

    // 0x14196535f: mov r9, rdi
    r9 = v7618;

    // 0x141965362: shr r9, 0x20
    r9 = t194;

    // 0x141965366: shr r9, cl
    r9 = t195;

    // 0x141965369: xor r9, rdi
    r9 = t196;

    // 0x14196536c: imul r9, rdx
    r9 = t197;

    // 0x141965370: xor r9, rsi
    r9 = t198;

    // 0x14196537d: xor rcx, r9
    rcx = t199;

    // 0x141965380: mov r15, qword ptr [rbp - 0x28]
    r15 = v6397;

    // 0x141965384: imul rbx, r15
    rbx = v7470;

    // 0x14196538f: xor rax, rsi
    rax = t200;

    // 0x1419653a3: add rdx, rax
    rdx = t201;

    // 0x1419653a8: or rcx, r8
    rcx = t202;

    // 0x1419653ab: sete dil
    rdi = t203;

    // 0x1419653b9: mov r9, r13
    r9 = v7426;

    // 0x1419653bc: xor r9, r8
    r9 = t204;

    // 0x1419653bf: imul r9, r8
    r9 = t205;

    // 0x1419653c3: mov rcx, r9
    rcx = v7754;

    // 0x1419653c6: shr rcx, 0x3c
    rcx = t206;

    // 0x1419653ca: mov r10, r9
    r10 = v7754;

    // 0x1419653cd: shr r10, 0x20
    r10 = t207;

    // 0x1419653d1: shr r10, cl
    r10 = t208;

    // 0x1419653d4: xor r10, r9
    r10 = t209;

    // 0x1419653d7: imul r10, r8
    r10 = t210;

    // 0x1419653db: xor r10, rsi
    r10 = t211;

    // 0x1419653ed: sete al
    rax = t212;

    // 0x1419653f0: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2054;

    // 0x1419653f4: mov r12, r14
    r12 = v7424;

    // 0x141965401: mov r9, rcx
    r9 = v7820;

    // 0x141965404: mov r10, rcx
    r10 = v7820;

    // 0x141965407: xor r9, r8
    r9 = t213;

    // 0x14196540a: imul r9, r8
    r9 = t214;

    // 0x14196540e: mov rcx, r9
    rcx = v7837;

    // 0x141965411: shr rcx, 0x3c
    rcx = t215;

    // 0x141965415: mov rsi, r9
    rsi = v7837;

    // 0x141965418: shr rsi, 0x20
    rsi = t216;

    // 0x14196541c: shr rsi, cl
    rsi = t217;

    // 0x14196541f: and eax, edi
    rax = t218;

    // 0x141965425: xor rsi, r9
    rsi = t219;

    // 0x141965428: imul rsi, r8
    rsi = t220;

    // 0x141965436: mov r9, r10
    r9 = v7828;

    // 0x141965439: xor r9, r8
    r9 = t221;

    // 0x14196543c: imul r9, r8
    r9 = t222;

    // 0x141965440: mov rcx, r9
    rcx = v7907;

    // 0x141965443: shr rcx, 0x3c
    rcx = t223;

    // 0x141965447: mov rdi, r9
    rdi = v7907;

    // 0x14196544a: shr rdi, 0x20
    rdi = t224;

    // 0x14196544e: shr rdi, cl
    rdi = t225;

    // 0x141965451: xor rdi, r9
    rdi = t226;

    // 0x141965454: imul rdi, r8
    rdi = t227;

    // 0x141965458: xor rdi, rsi
    rdi = t228;

    // 0x141965465: mov r9, r10
    r9 = v7828;

    // 0x141965468: mov r11, r10
    r11 = v7828;

    // 0x14196546b: xor r9, r8
    r9 = t229;

    // 0x14196546e: imul r9, r8
    r9 = t230;

    // 0x141965472: mov rcx, r9
    rcx = v7967;

    // 0x141965475: shr rcx, 0x3c
    rcx = t231;

    // 0x141965479: mov r10, r9
    r10 = v7967;

    // 0x14196547c: shr r10, 0x20
    r10 = t232;

    // 0x141965480: shr r10, cl
    r10 = t233;

    // 0x14196548d: xor rcx, rdi
    rcx = t234;

    // 0x141965490: xor r10, r9
    r10 = t235;

    // 0x141965493: imul r10, r8
    r10 = t236;

    // 0x141965497: xor r10, rsi
    r10 = t237;

    // 0x1419654a4: xor r8, r10
    r8 = t238;

    // 0x1419654a7: or r8, rcx
    r8 = t239;

    // 0x1419654b4: mov r9, r11
    r9 = v7958;

    // 0x1419654b7: mov r14, r11
    r14 = v7958;

    // 0x1419654c1: xor r9, rdi
    r9 = t240;

    // 0x1419654c4: imul r9, rdi
    r9 = t241;

    // 0x1419654c8: mov rcx, r9
    rcx = v8063;

    // 0x1419654cb: shr rcx, 0x3c
    rcx = t242;

    // 0x1419654cf: mov r10, r9
    r10 = v8063;

    // 0x1419654d2: shr r10, 0x20
    r10 = t243;

    // 0x1419654d6: shr r10, cl
    r10 = t244;

    // 0x1419654d9: xor r10, r9
    r10 = t245;

    // 0x1419654dc: imul r10, rdi
    r10 = t246;

    // 0x1419654e0: xor r10, rsi
    r10 = t247;

    // 0x1419654ed: xor rcx, r10
    rcx = t248;

    // 0x1419654f0: imul rdx, rax
    rdx = t249;

    // 0x1419654f4: mov r9, r15
    r9 = v7674;

    // 0x1419654fa: mov r10, qword ptr [rbp - 0x10]
    r10 = v6318;

    // 0x14196550b: sub rdi, rdx
    rdi = t250;

    // 0x141965515: imul rdi, rax
    rdi = v8138;

    // 0x141965519: or rcx, r8
    rcx = t251;

    // 0x141965521: sete al
    rax = t252;

    // 0x141965524: and eax, r9d
    rax = t253;

    // 0x141965527: mov r11, rax
    r11 = v8175;

    // 0x141965538: mov r8, r14
    r8 = v8043;

    // 0x14196553b: xor r8, rax
    r8 = t254;

    // 0x14196553e: imul r8, rax
    r8 = t255;

    // 0x141965542: mov rcx, r8
    rcx = v8206;

    // 0x141965545: shr rcx, 0x3c
    rcx = t256;

    // 0x141965549: mov r9, r8
    r9 = v8206;

    // 0x14196554c: shr r9, 0x20
    r9 = t257;

    // 0x141965550: shr r9, cl
    r9 = t258;

    // 0x141965553: xor r9, r8
    r9 = t259;

    // 0x141965556: imul r9, rax
    r9 = t260;

    // 0x14196555a: xor r9, rsi
    r9 = t261;

    // 0x14196555d: add rdi, rdx
    rdi = t262;

    // 0x141965560: sub r9, rdi
    r9 = t263;

    // 0x14196556d: add rax, r9
    rax = t264;

    // 0x141965570: imul rax, r11
    rax = t265;

    // 0x141965574: mov r8, rax
    r8 = v8279;

    // 0x141965577: mov r11, r12
    r11 = v7822;

    // 0x14196557a: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v5864;

    // 0x14196558c: mov rsi, r14
    rsi = v8287;

    // 0x141965596: mov rcx, rsi
    rcx = v8300;

    // 0x14196559d: mov rdx, rsi
    rdx = v8300;

    // 0x1419655a7: add r8, rdi
    r8 = t266;

    // 0x1419655aa: mov r12, r8
    r12 = v8329;

    // 0x1419655be: mov rdi, r14
    rdi = v8287;

    // 0x1419655c8: mov rcx, rdi
    rcx = v8361;

    // 0x1419655cf: mov rax, rdi
    rax = v8361;

    // 0x1419655e3: mov r9, qword ptr [rbp - 0x68]
    r9 = v6378;

    // 0x1419655f4: sub rsi, r8
    rsi = t267;

    // 0x14196562d: mov rdi, r14
    rdi = v8287;

    // 0x141965637: mov rcx, rdi
    rcx = v8498;

    // 0x14196563e: mov r8, rdi
    r8 = v8498;

    // 0x141965672: mov r8, r14
    r8 = v8287;

    // 0x14196567c: mov rcx, r8
    rcx = v8582;

    // 0x141965683: mov r9, r8
    r9 = v8582;

    // 0x1419656ad: mov r9, qword ptr [r11 + 0x170]
    r9 = v2049;

    // 0x1419656be: mov r8, r9
    r8 = v8662;

    // 0x1419656c1: xor r8, r10
    r8 = t268;

    // 0x1419656c4: imul r8, r10
    r8 = t269;

    // 0x1419656c8: mov rcx, r8
    rcx = v8675;

    // 0x1419656cb: shr rcx, 0x3c
    rcx = t270;

    // 0x1419656cf: mov rsi, r8
    rsi = v8675;

    // 0x1419656d2: shr rsi, 0x20
    rsi = t271;

    // 0x1419656d6: shr rsi, cl
    rsi = t272;

    // 0x1419656e3: mov rbx, r9
    rbx = v8662;

    // 0x1419656e6: xor rbx, rdi
    rbx = t273;

    // 0x1419656e9: imul rbx, rdi
    rbx = t274;

    // 0x1419656ed: mov rcx, rbx
    rcx = v8715;

    // 0x1419656f0: shr rcx, 0x3c
    rcx = t275;

    // 0x1419656f4: mov r15, rbx
    r15 = v8715;

    // 0x1419656f7: shr r15, 0x20
    r15 = t276;

    // 0x1419656fb: shr r15, cl
    r15 = t277;

    // 0x1419656fe: xor rsi, r8
    rsi = t278;

    // 0x141965701: imul rsi, r10
    rsi = t279;

    // 0x141965705: xor r15, rbx
    r15 = t280;

    // 0x141965708: imul r15, rdi
    r15 = t281;

    // 0x14196570c: xor r15, rsi
    r15 = t282;

    // 0x141965719: xor rdi, r15
    rdi = t283;

    // 0x141965726: mov r10, r9
    r10 = v8662;

    // 0x141965730: xor r9, r8
    r9 = t284;

    // 0x141965733: imul r9, r8
    r9 = t285;

    // 0x141965737: mov rcx, r9
    rcx = v8804;

    // 0x14196573a: shr rcx, 0x3c
    rcx = t286;

    // 0x14196573e: mov rbx, r9
    rbx = v8804;

    // 0x141965741: shr rbx, 0x20
    rbx = t287;

    // 0x141965745: shr rbx, cl
    rbx = t288;

    // 0x141965748: xor rbx, r9
    rbx = t289;

    // 0x14196574b: imul rbx, r8
    rbx = t290;

    // 0x14196574f: xor rbx, rsi
    rbx = t291;

    // 0x14196575c: xor r8, rbx
    r8 = t292;

    // 0x141965769: mov rbx, r10
    rbx = v8784;

    // 0x14196576c: xor rbx, r9
    rbx = t293;

    // 0x14196576f: imul rbx, r9
    rbx = t294;

    // 0x141965773: mov rcx, rbx
    rcx = v8871;

    // 0x141965776: shr rcx, 0x3c
    rcx = t295;

    // 0x14196577a: mov r15, rbx
    r15 = v8871;

    // 0x14196577d: shr r15, 0x20
    r15 = t296;

    // 0x141965781: shr r15, cl
    r15 = t297;

    // 0x141965784: or r8, rdi
    r8 = t298;

    // 0x141965787: xor r15, rbx
    r15 = t299;

    // 0x14196578a: imul r15, r9
    r15 = t300;

    // 0x14196578e: xor r15, rsi
    r15 = t301;

    // 0x14196579b: xor rcx, r15
    rcx = t302;

    // 0x1419657a0: or rcx, r8
    rcx = t303;

    // 0x1419657aa: mov rcx, qword ptr [r11]
    rcx = v5082;

    // 0x1419657b1: mov r15, qword ptr [r11 + 8]
    r15 = v2048;

    // 0x1419657b5: mov rcx, qword ptr [r11 + 0x30]
    rcx = v5148;

    // 0x1419657bd: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x1419657d5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6473;

    // 0x1419657ee: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6556;

    // 0x141965804: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6614;

    // 0x14196581a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6672;

    // 0x141965829: setne dil
    rdi = t304;

    // 0x14196583e: mov rcx, r14
    rcx = v9079;

    // 0x141965845: mov r8, r14
    r8 = v9079;

    // 0x141965869: mov rax, r8
    rax = v9137;

    // 0x14196586c: sub rax, r12
    rax = t305;

    // 0x14196586f: mov r10, qword ptr [rbp - 0x88]
    r10 = v8446;

    // 0x141965876: sub rax, r10
    rax = v9157;

    // 0x141965883: add r8, rax
    r8 = t306;

    // 0x141965896: mov r14, qword ptr [rbp - 0x10]
    r14 = v6318;

    // 0x1419658ab: mov rsi, r13
    rsi = v7426;

    // 0x1419658ae: xor rsi, rdx
    rsi = t307;

    // 0x1419658b1: imul rsi, rdx
    rsi = t308;

    // 0x1419658b5: mov rcx, rsi
    rcx = v9221;

    // 0x1419658b8: shr rcx, 0x3c
    rcx = t309;

    // 0x1419658bc: mov rax, rsi
    rax = v9221;

    // 0x1419658bf: shr rax, 0x20
    rax = t310;

    // 0x1419658c3: shr rax, cl
    rax = t311;

    // 0x1419658d0: mov r9, qword ptr [rbp - 0x30]
    r9 = v7680;

    // 0x1419658d4: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6798;

    // 0x1419658df: xor rax, rsi
    rax = t312;

    // 0x1419658e2: imul rax, rdx
    rax = t313;

    // 0x1419658f0: mov rsi, r13
    rsi = v7426;

    // 0x1419658f3: mov r9, r13
    r9 = v7426;

    // 0x1419658f6: xor rsi, rdx
    rsi = t314;

    // 0x1419658f9: imul rsi, rdx
    rsi = t315;

    // 0x1419658fd: mov rcx, rsi
    rcx = v9291;

    // 0x141965900: shr rcx, 0x3c
    rcx = t316;

    // 0x141965904: mov rbx, rsi
    rbx = v9291;

    // 0x141965907: shr rbx, 0x20
    rbx = t317;

    // 0x14196590b: shr rbx, cl
    rbx = t318;

    // 0x14196590e: xor rbx, rsi
    rbx = t319;

    // 0x141965911: imul rbx, rdx
    rbx = t320;

    // 0x141965915: xor rbx, rax
    rbx = t321;

    // 0x141965922: xor r13, rbx
    r13 = t322;

    // 0x14196592f: mov rsi, r9
    rsi = v9282;

    // 0x141965932: xor rsi, rdx
    rsi = t323;

    // 0x141965935: imul rsi, rdx
    rsi = t324;

    // 0x141965939: mov rcx, rsi
    rcx = v9358;

    // 0x14196593c: shr rcx, 0x3c
    rcx = t325;

    // 0x141965940: mov rbx, rsi
    rbx = v9358;

    // 0x141965943: shr rbx, 0x20
    rbx = t326;

    // 0x141965947: shr rbx, cl
    rbx = t327;

    // 0x14196594a: xor rbx, rsi
    rbx = t328;

    // 0x14196594d: imul rbx, rdx
    rbx = t329;

    // 0x141965951: xor rbx, rax
    rbx = t330;

    // 0x14196595e: xor rcx, rbx
    rcx = t331;

    // 0x141965972: mov r14, r10
    r14 = v9165;

    // 0x141965975: mov r10, qword ptr [rbp - 0x80]
    r10 = v8329;

    // 0x141965979: add rdx, r10
    rdx = v9440;

    // 0x141965986: sub rsi, rdx
    rsi = t332;

    // 0x14196598d: or rcx, r13
    rcx = t333;

    // 0x141965990: sete bl
    rbx = t334;

    // 0x14196599d: mov r12, r9
    r12 = v9282;

    // 0x1419659a0: xor r12, r13
    r12 = t335;

    // 0x1419659a3: imul r12, r13
    r12 = t336;

    // 0x1419659a7: mov rcx, r12
    rcx = v9484;

    // 0x1419659aa: shr rcx, 0x3c
    rcx = t337;

    // 0x1419659ae: mov r11, r12
    r11 = v9484;

    // 0x1419659b1: shr r11, 0x20
    r11 = t338;

    // 0x1419659b5: shr r11, cl
    r11 = t339;

    // 0x1419659b8: xor r11, r12
    r11 = t340;

    // 0x1419659bb: imul r11, r13
    r11 = t341;

    // 0x1419659c2: xor r11, rax
    r11 = t342;

    // 0x1419659d8: sete r11b
    r11 = t343;

    // 0x1419659e3: mov r12, r11
    r12 = v9554;

    // 0x1419659f0: xor r9, rdi
    r9 = t344;

    // 0x1419659f3: imul r9, rdi
    r9 = t345;

    // 0x1419659f7: mov rcx, r9
    rcx = v9572;

    // 0x1419659fa: shr rcx, 0x3c
    rcx = t346;

    // 0x1419659fe: mov r11, r9
    r11 = v9572;

    // 0x141965a01: shr r11, 0x20
    r11 = t347;

    // 0x141965a05: shr r11, cl
    r11 = t348;

    // 0x141965a08: xor r11, r9
    r11 = t349;

    // 0x141965a0b: imul r11, rdi
    r11 = t350;

    // 0x141965a0f: xor r11, rax
    r11 = t351;

    // 0x141965a12: sub r11, r10
    r11 = t352;

    // 0x141965a15: sub r11, r14
    r11 = v9619;

    // 0x141965a18: sub r11, r8
    r11 = v9627;

    // 0x141965a1b: sub r11, rsi
    r11 = v9635;

    // 0x141965a28: add rcx, r11
    rcx = t353;

    // 0x141965a2b: add rdx, qword ptr [rbp - 0x48]
    rdx = t354;

    // 0x141965a2f: add rdx, rsi
    rdx = v9661;

    // 0x141965a3c: add rbx, rdx
    rbx = t355;

    // 0x141965a43: add rbx, rcx
    rbx = v9679;

    // 0x141965a54: mov r11, qword ptr [rbp - 0x10]
    r11 = v6318;

    // 0x141965a71: mov r10, qword ptr [rbp - 0x20]
    r10 = v9021;

    // 0x141965a82: imul rdi, r15
    rdi = t356;

    // 0x141965a86: lea rsi, [r8 + r15]
    rsi = t357;

    // 0x141965a8a: add r10, r8
    r10 = v9723;

    // 0x141965a8d: add rdi, r8
    rdi = t358;

    // 0x141965a90: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7867;

    // 0x141965a94: imul rcx, rsi
    rcx = t359;

    // 0x141965a98: sub r10, rcx
    r10 = t360;

    // 0x141965a9b: imul r10, qword ptr [rbp - 0x70]
    r10 = v9787;

    // 0x141965aa0: sub rdi, rcx
    rdi = t361;

    // 0x141965aa3: add rcx, r10
    rcx = t362;

    // 0x141965aa6: sub rdi, r10
    rdi = t363;

    // 0x141965aa9: sub rsi, rcx
    rsi = t364;

    // 0x141965aac: add rdx, rcx
    rdx = t365;

    // 0x141965aaf: mov r14, qword ptr [rbp - 0x28]
    r14 = v8175;

    // 0x141965ab3: or r14, qword ptr [rbp - 0x60]
    r14 = v9839;

    // 0x141965ab7: mov r8, r14
    r8 = v9841;

    // 0x141965aba: mov r13, qword ptr [rbp - 0x90]
    r13 = v9108;

    // 0x141965ac1: or r8, r13
    r8 = v9848;

    // 0x141965ac4: imul r8, rsi
    r8 = t366;

    // 0x141965ac8: sub rdi, r8
    rdi = t367;

    // 0x141965acb: sub rsi, r8
    rsi = t368;

    // 0x141965ace: add rdx, r8
    rdx = t369;

    // 0x141965ad1: mov rax, qword ptr [rbp - 0x18]
    rax = v9423;

    // 0x141965ad9: sub rsi, rdi
    rsi = v9871;

    // 0x141965adc: add rdx, rdi
    rdx = v9879;

    // 0x141965ae9: add rdi, rdx
    rdi = t370;

    // 0x141965aec: mov r15, r12
    r15 = v9561;

    // 0x141965af3: add rdi, rsi
    rdi = v9911;

    // 0x141965af6: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8285;

    // 0x141965b0c: mov r8, qword ptr [rbp - 0x50]
    r8 = v8974;

    // 0x141965b10: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9055;

    // 0x141965b17: sub r8, rcx
    r8 = v9968;

    // 0x141965b20: or rdi, r14
    rdi = v9841;

    // 0x141965b23: mov rsi, rax
    rsi = v9887;

    // 0x141965b26: or rsi, r12
    rsi = v9561;

    // 0x141965b2d: mov rdx, rsi
    rdx = v9998;

    // 0x141965b30: or rdx, r13
    rdx = v9850;

    // 0x141965b33: or rdx, rdi
    rdx = v9989;

    // 0x141965b36: imul r8, rdx
    r8 = t371;

    // 0x141965b3a: add r8, rcx
    r8 = v10032;

    // 0x141965b41: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7958;

    // 0x141965b48: mov rax, qword ptr [rbp - 0xb0]
    rax = v9004;

    // 0x141965b4f: sub rcx, rax
    rcx = v10055;

    // 0x141965b52: imul rcx, rdx
    rcx = t372;

    // 0x141965b56: add rcx, rax
    rcx = v10067;

    // 0x141965b59: mov rax, qword ptr [rbp - 0x20]
    rax = v9021;

    // 0x141965b5d: mov r10, rax
    r10 = v10079;

    // 0x141965b78: and r11, r12
    r11 = v10101;

    // 0x141965b9d: or r8, rax
    r8 = v10135;

    // 0x141965baa: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8987;

    // 0x141965bb1: imul r10, r11
    r10 = t373;

    // 0x141965bb5: sub r11, r8
    r11 = v10193;

    // 0x141965bb8: mov rax, r13
    rax = v9850;

    // 0x141965bbb: or rdi, r13
    rdi = v9989;

    // 0x141965bbe: imul rdi, r11
    rdi = t374;

    // 0x141965bc2: sub r10, r8
    r10 = v10195;

    // 0x141965bc5: add r8, rdi
    r8 = v10216;

    // 0x141965bc8: sub r10, rdi
    r10 = t375;

    // 0x141965bcb: sub r11, rdi
    r11 = t376;

    // 0x141965bce: mov r12, qword ptr [rbp - 0x18]
    r12 = v9423;

    // 0x141965bd6: add r8, r10
    r8 = v10228;

    // 0x141965bd9: sub r11, r10
    r11 = v10244;

    // 0x141965be0: add r11, r8
    r11 = v10258;

    // 0x141965bea: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6817;

    // 0x141965bf1: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v7379;

    // 0x141965bfb: mov rdi, r8
    rdi = v10301;

    // 0x141965bfe: mov r11, r8
    r11 = v10301;

    // 0x141965c01: mov r13, qword ptr [rbp - 0x58]
    r13 = v7867;

    // 0x141965c05: imul rdi, r13
    rdi = t377;

    // 0x141965c13: mov r15, qword ptr [rbp - 0x10]
    r15 = v6318;

    // 0x141965c1d: sub r8, rdi
    r8 = t378;

    // 0x141965c2a: add r10, r8
    r10 = t379;

    // 0x141965c2d: or rsi, r14
    rsi = v9841;

    // 0x141965c30: lea rcx, [rdi + rbx]
    rcx = t380;

    // 0x141965c34: mov r8, r11
    r8 = v10311;

    // 0x141965c37: sub r8, rdi
    r8 = t381;

    // 0x141965c3a: mov r11, qword ptr [rbp - 0x70]
    r11 = v8146;

    // 0x141965c3e: imul r10, r11
    r10 = v10348;

    // 0x141965c42: add rcx, r10
    rcx = t382;

    // 0x141965c45: sub r8, r10
    r8 = t383;

    // 0x141965c48: mov rdi, rax
    rdi = v10207;

    // 0x141965c4b: or rsi, rax
    rsi = v10356;

    // 0x141965c4e: imul r8, rsi
    r8 = t384;

    // 0x141965c52: add r8, rcx
    r8 = t385;

    // 0x141965c5c: mov rax, qword ptr [rbp - 0xc8]
    rax = v8662;

    // 0x141965c63: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9038;

    // 0x141965c67: sub rax, rcx
    rax = v10429;

    // 0x141965c6a: imul rax, rdx
    rax = t386;

    // 0x141965c6e: add rax, rcx
    rax = v10441;

    // 0x141965c82: add rcx, qword ptr [rbp - 0xf0]
    rcx = t387;

    // 0x141965c96: mov r8, r15
    r8 = v10321;

    // 0x141965c99: add rcx, rdx
    rcx = t388;

    // 0x141965c9c: mov r10, qword ptr [rbp - 0x60]
    r10 = v8433;

    // 0x141965ca4: mov rax, qword ptr [rbp - 0x48]
    rax = v8959;

    // 0x141965ca8: mov rdx, rax
    rdx = v10499;

    // 0x141965cab: sub rdx, rcx
    rdx = v10501;

    // 0x141965cb8: add rsi, rdx
    rsi = t389;

    // 0x141965cbb: add rsi, qword ptr [rbp - 0x98]
    rsi = t390;

    // 0x141965cc6: mov r15, rdi
    r15 = v10397;

    // 0x141965cc9: sub rdx, rsi
    rdx = v10503;

    // 0x141965cd6: add rdi, rdx
    rdi = t391;

    // 0x141965cd9: add rsi, rcx
    rsi = v10495;

    // 0x141965ce6: add rcx, rsi
    rcx = v10561;

    // 0x141965ced: mov r14, r12
    r14 = v10252;

    // 0x141965cf0: add rcx, rdi
    rcx = v10563;

    // 0x141965cfa: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6378;

    // 0x141965d01: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8974;

    // 0x141965d05: add ecx, 0x8d111bf5
    rcx = t392;

    // 0x141965d25: add rcx, rax
    rcx = t393;

    // 0x141965d28: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6503;

    // 0x141965d36: add rsi, rax
    rsi = t394;

    // 0x141965d39: add rsi, rbx
    rsi = t395;

    // 0x141965d3c: lea edx, [rsi - 0x78242589]
    rdx = t396;

    // 0x141965d52: shr rsi, 0x20
    rsi = t397;

    // 0x141965d56: add esi, 0xb3509b64
    rsi = t398;

    // 0x141965d77: add rcx, qword ptr [rbp - 0xe0]
    rcx = t399;

    // 0x141965d85: mov r12, r9
    r12 = v9933;

    // 0x141965d92: imul rcx, r13
    rcx = t400;

    // 0x141965da0: imul rsi, r13
    rsi = t401;

    // 0x141965dae: add rdx, rsi
    rdx = t402;

    // 0x141965db1: imul rdx, r11
    rdx = v10764;

    // 0x141965db5: sub rsi, rdx
    rsi = t403;

    // 0x141965dc2: add rdi, rsi
    rdi = t404;

    // 0x141965dc5: imul rdi, qword ptr [rbp - 0x28]
    rdi = t405;

    // 0x141965dca: sub rsi, rdi
    rsi = t406;

    // 0x141965dd7: add r8, rsi
    r8 = t407;

    // 0x141965dde: sub rsi, r8
    rsi = v10798;

    // 0x141965deb: add r9, rsi
    r9 = t408;

    // 0x141965df2: sub rsi, r9
    rsi = v10820;

    // 0x141965dff: add r10, rsi
    r10 = t409;

    // 0x141965e06: sub rsi, r10
    rsi = v10842;

    // 0x141965e13: add r11, rsi
    r11 = t410;

    // 0x141965e1b: add rcx, rbx
    rcx = t411;

    // 0x141965e1e: add rcx, rdx
    rcx = t412;

    // 0x141965e21: add rcx, rdi
    rcx = t413;

    // 0x141965e24: add rcx, r8
    rcx = v10902;

    // 0x141965e27: add rcx, r9
    rcx = v10910;

    // 0x141965e2a: add rcx, r10
    rcx = v10918;

    // 0x141965e2d: add rcx, r11
    rcx = v10926;

    // 0x141965e3a: add rdx, rcx
    rdx = t414;

    // 0x141965e3d: add rdx, qword ptr [rbp - 0x38]
    rdx = t415;

    // 0x141965e48: pop rbp
    rbp = v6289;

    // 0x1404026de: mov rsp, r12
    rsp = v10748;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9925;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10036;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10071;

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
    r9 = v10278;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10410;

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
    rdx = v10445;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10992;

    // 0x14014ff7b: mov rax, rcx
    rax = v10986;

    // 0x14014ff88: mov r10, rsi
    r10 = v11120;

    // 0x14014ff8b: imul r10, r8
    r10 = t416;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11128;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t417;

    // 0x14014ff96: mov rcx, r10
    rcx = v11128;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t418;

    // 0x14014ff9d: shr rbx, cl
    rbx = t419;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11042;

    // 0x14014ffa3: xor rbx, r10
    rbx = t420;

    // 0x14014ffa6: imul rbx, r8
    rbx = t421;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t422;

    // 0x14014ffad: shl rax, 0x30
    rax = t423;

    // 0x14014ffb1: or rax, r9
    rax = t424;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t425;

    // 0x14014ffc9: neg rcx
    rcx = t426;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t427;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t428;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t429;

    // 0x14014fff8: imul rdx, rbx
    rdx = t430;

    // 0x140150003: sub r9, rdx
    r9 = t431;

    // 0x140150006: mov rdx, rax
    rdx = v11184;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t432;
    *(uint8_t*)0x7fff001fee4e = t433;
    *(uint8_t*)0x7fff001fee4d = t434;
    *(uint8_t*)0x7fff001fee4c = t435;
    *(uint8_t*)0x7fff001fee4b = t436;
    *(uint8_t*)0x7fff001fee4a = t437;
    *(uint8_t*)0x7fff001fee49 = t438;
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
    *(uint8_t*)0x7fff001fee77 = t439;
    *(uint8_t*)0x7fff001fee76 = t440;
    *(uint8_t*)0x7fff001fee75 = t441;
    *(uint8_t*)0x7fff001fee74 = t442;
    *(uint8_t*)0x7fff001fee73 = t443;
    *(uint8_t*)0x7fff001fee72 = t444;
    *(uint8_t*)0x7fff001fee71 = t445;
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
    *(uint8_t*)0x7fff001fee97 = t446;
    *(uint8_t*)0x7fff001fee96 = t447;
    *(uint8_t*)0x7fff001fee95 = t448;
    *(uint8_t*)0x7fff001fee94 = t449;
    *(uint8_t*)0x7fff001fee93 = t450;
    *(uint8_t*)0x7fff001fee92 = t451;
    *(uint8_t*)0x7fff001fee91 = t452;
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
    *(uint8_t*)0x7fff001feecf = t453;
    *(uint8_t*)0x7fff001feece = t454;
    *(uint8_t*)0x7fff001feecd = t455;
    *(uint8_t*)0x7fff001feecc = t456;
    *(uint8_t*)0x7fff001feecb = t457;
    *(uint8_t*)0x7fff001feeca = t458;
    *(uint8_t*)0x7fff001feec9 = t459;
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
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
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
    *(uint8_t*)0x7fff001fef2f = t467;
    *(uint8_t*)0x7fff001fef2e = t468;
    *(uint8_t*)0x7fff001fef2d = t469;
    *(uint8_t*)0x7fff001fef2c = t470;
    *(uint8_t*)0x7fff001fef2b = t471;
    *(uint8_t*)0x7fff001fef2a = t472;
    *(uint8_t*)0x7fff001fef29 = t473;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t474;
    *(uint8_t*)0x7fff001fef3e = t475;
    *(uint8_t*)0x7fff001fef3d = t476;
    *(uint8_t*)0x7fff001fef3c = t477;
    *(uint8_t*)0x7fff001fef3b = t478;
    *(uint8_t*)0x7fff001fef3a = t479;
    *(uint8_t*)0x7fff001fef39 = t480;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t481;
    *(uint8_t*)0x7fff001fef46 = t482;
    *(uint8_t*)0x7fff001fef45 = t483;
    *(uint8_t*)0x7fff001fef44 = t484;
    *(uint8_t*)0x7fff001fef43 = t485;
    *(uint8_t*)0x7fff001fef42 = t486;
    *(uint8_t*)0x7fff001fef41 = t487;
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
    *(uint8_t*)0x7fff001fef67 = t488;
    *(uint8_t*)0x7fff001fef66 = t489;
    *(uint8_t*)0x7fff001fef65 = t490;
    *(uint8_t*)0x7fff001fef64 = t491;
    *(uint8_t*)0x7fff001fef63 = t492;
    *(uint8_t*)0x7fff001fef62 = t493;
    *(uint8_t*)0x7fff001fef61 = t494;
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
    *(uint8_t*)0x7fff001fef97 = t495;
    *(uint8_t*)0x7fff001fef96 = t496;
    *(uint8_t*)0x7fff001fef95 = t497;
    *(uint8_t*)0x7fff001fef94 = t498;
    *(uint8_t*)0x7fff001fef93 = t499;
    *(uint8_t*)0x7fff001fef92 = t500;
    *(uint8_t*)0x7fff001fef91 = t501;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t502;
    *(uint8_t*)0x7fff001fef9e = t503;
    *(uint8_t*)0x7fff001fef9d = t504;
    *(uint8_t*)0x7fff001fef9c = t505;
    *(uint8_t*)0x7fff001fef9b = t506;
    *(uint8_t*)0x7fff001fef9a = t507;
    *(uint8_t*)0x7fff001fef99 = t508;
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
    *(uint8_t*)0x7fff001fefb7 = t509;
    *(uint8_t*)0x7fff001fefb6 = t510;
    *(uint8_t*)0x7fff001fefb5 = t511;
    *(uint8_t*)0x7fff001fefb4 = t512;
    *(uint8_t*)0x7fff001fefb3 = t513;
    *(uint8_t*)0x7fff001fefb2 = t514;
    *(uint8_t*)0x7fff001fefb1 = t515;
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

    // 0x1403973a4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f8b971: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f8b97f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140f8b991: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140f8b9a3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140f8b9b8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14020ce91: push rbp
    *(uint8_t*)0x7fff001fee37 = t488;
    *(uint8_t*)0x7fff001fee36 = t489;
    *(uint8_t*)0x7fff001fee35 = t490;
    *(uint8_t*)0x7fff001fee34 = t491;
    *(uint8_t*)0x7fff001fee33 = t492;
    *(uint8_t*)0x7fff001fee32 = t493;
    *(uint8_t*)0x7fff001fee31 = t494;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14020cfb4: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x14020cfcd: cmp r10, rcx
    *(bytes<0>*)<sym> = t516;

    // 0x14020cfd8: and ecx, edi
    *(bytes<0>*)<sym> = t517;

    // 0x14020cfda: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fee2f = t518;
    *(uint8_t*)0x7fff001fee2e = t519;
    *(uint8_t*)0x7fff001fee2d = t520;
    *(uint8_t*)0x7fff001fee2c = t521;
    *(uint8_t*)0x7fff001fee2b = t522;
    *(uint8_t*)0x7fff001fee2a = t523;
    *(uint8_t*)0x7fff001fee29 = t524;
    *(uint64_t*)0x7fff001fee28 = v3186;

    // 0x14020cff2: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xae8385e690042f3c;

    // 0x14020d000: mov dword ptr [rsp + 0x30], esi
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14020d007: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001fee20 = v3229;

    // 0x14020d085: cmp r8, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x14020d090: mov dword ptr [rsp + 0x34], ebx
    *(uint8_t*)0x7fff001fedd4 = t526;
    *(uint32_t*)0x7fff001fedd4 = t527;

    // 0x14020d0d3: cmp r10, rcx
    *(bytes<0>*)<sym> = t528;

    // 0x14020d0da: mov r11d, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x14020d0dd: mov dword ptr [rsp + 0x28], r8d
    *(uint32_t*)0x7fff001fedc8 = t529;

    // 0x14020d11b: cmp r10, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x14020d128: mov dword ptr [rsp + 0x2c], r8d
    *(uint8_t*)0x7fff001fedcc = t531;
    *(uint32_t*)0x7fff001fedcc = t532;

    // 0x14020d130: and ecx, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x14020d15e: mov qword ptr [rsp + 0x70], r10
    *(uint64_t*)0x7fff001fee10 = v3627;

    // 0x14020d16d: mov qword ptr [rsp + 0x78], r11
    *(uint8_t*)0x7fff001fee1f = t534;
    *(uint8_t*)0x7fff001fee1e = t535;
    *(uint8_t*)0x7fff001fee1d = t536;
    *(uint8_t*)0x7fff001fee1c = t537;
    *(uint8_t*)0x7fff001fee1b = t538;
    *(uint8_t*)0x7fff001fee1a = t539;
    *(uint8_t*)0x7fff001fee19 = t540;
    *(uint64_t*)0x7fff001fee18 = v3656;

    // 0x14020d198: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x8d1d7888c6e41a48;

    // 0x14020d209: mov dword ptr [rsp + 0x18], r12d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14020d21e: mov qword ptr [rsp + 0x68], rcx
    *(uint64_t*)0x7fff001fee08 = v3865;

    // 0x14020d227: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001feda8 = v3878;

    // 0x14020d23b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x816f4265ad040e14;

    // 0x14020d245: mov dword ptr [rsp + 0x24], edi
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x14020d284: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2a29c33283649c86;

    // 0x14020d28d: mov dword ptr [rsp + 0x20], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14020d2d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa538b166496eb090;

    // 0x14020d2d7: mov dword ptr [rsp + 0x1c], r14d
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x14020d3c8: cmp r9, rcx
    *(bytes<0>*)<sym> = t541;

    // 0x14020d3cf: and r15d, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x14020d41f: mov qword ptr [rsp + 0x60], r10
    *(uint64_t*)0x7fff001fee00 = v4491;

    // 0x14020d432: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x7b428e11a7c70b81;

    // 0x14020d446: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x7b428e11a7c70b82;

    // 0x14020d449: mov qword ptr [rsp + 0x48], rbp
    *(uint64_t*)0x7fff001fede8 = v3140;

    // 0x14020d4c3: mov qword ptr [rsp + 0x58], rcx
    *(uint64_t*)0x7fff001fedf8 = v4681;

    // 0x14020d4ef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb177bcd49d34cbc8;

    // 0x14020d533: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7db9c33d1c40b84d;

    // 0x14020d572: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb1ae8915746535cc;

    // 0x14020d5f5: mov qword ptr [rsp + 0x38], rdi
    *(uint64_t*)0x7fff001fedd8 = v4952;

    // 0x14020d601: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fedaf = t543;
    *(uint8_t*)0x7fff001fedae = t544;
    *(uint8_t*)0x7fff001fedad = t545;
    *(uint8_t*)0x7fff001fedac = t546;
    *(uint8_t*)0x7fff001fedab = t547;
    *(uint8_t*)0x7fff001fedaa = t548;
    *(uint8_t*)0x7fff001feda9 = t549;
    *(uint64_t*)0x7fff001feda8 = v5082;

    // 0x14020d643: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fedb0 = v5156;

    // 0x14020d650: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t543;
    *(uint8_t*)0x7fff001fee46 = t544;
    *(uint8_t*)0x7fff001fee45 = t545;
    *(uint8_t*)0x7fff001fee44 = t546;
    *(uint8_t*)0x7fff001fee43 = t547;
    *(uint8_t*)0x7fff001fee42 = t548;
    *(uint8_t*)0x7fff001fee41 = t549;
    *(uint64_t*)0x7fff001fee40 = v5082;

    // 0x14020d654: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t550;
    *(uint8_t*)0x7fff001fee76 = t551;
    *(uint8_t*)0x7fff001fee75 = t552;
    *(uint8_t*)0x7fff001fee74 = t553;
    *(uint8_t*)0x7fff001fee73 = t554;
    *(uint8_t*)0x7fff001fee72 = t555;
    *(uint8_t*)0x7fff001fee71 = t556;
    *(uint64_t*)0x7fff001fee70 = v5148;

    // 0x14020d667: mov r9d, dword ptr [rsp + 0x28]
    *(bytes<0>*)<sym> = t529;

    // 0x14020d66f: mov ecx, dword ptr [rsp + 0x2c]
    *(bytes<0>*)<sym> = t532;

    // 0x14020d673: and ecx, dword ptr [rsp + 0x34]
    *(bytes<0>*)<sym> = t557;

    // 0x14020d687: mov qword ptr [rsp + 0x40], rbp
    *(uint64_t*)0x7fff001fede0 = v4977;

    // 0x14020d6c7: mov dword ptr [rsp + 4], esi
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x14020d73e: mov dword ptr [r12 + 0x198], ebx
    *(uint32_t*)0x7fff001fefd8 = 0xf2e85fea;

    // 0x14020d7d8: mov dword ptr [r12 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0xf8341cf;

    // 0x14020d857: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v5864;

    // 0x14020d892: cmp r9, r8
    *(bytes<0>*)<sym> = 0x2000;

    // 0x14020d89c: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14020d8ce: mov qword ptr [r12 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v6037;

    // 0x14020d8e3: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v6058;

    // 0x141964f66: push rbp
    *(uint8_t*)0x7fff001fee37 = t558;
    *(uint8_t*)0x7fff001fee36 = t559;
    *(uint8_t*)0x7fff001fee35 = t560;
    *(uint8_t*)0x7fff001fee34 = t561;
    *(uint8_t*)0x7fff001fee33 = t562;
    *(uint8_t*)0x7fff001fee32 = t563;
    *(uint8_t*)0x7fff001fee31 = t564;
    *(uint64_t*)0x7fff001fee30 = v6289;

    // 0x141964fbb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb22e67afc623d2f0;

    // 0x141964fcf: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x20ad2fff588a63fe;

    // 0x141964fd6: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6397;

    // 0x141964fec: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x20ad2fff588a63fd;

    // 0x141964ff2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141964ff8: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6378;

    // 0x141965009: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t565;
    *(uint8_t*)0x7fff001fed46 = t566;
    *(uint8_t*)0x7fff001fed45 = t567;
    *(uint8_t*)0x7fff001fed44 = t568;
    *(uint8_t*)0x7fff001fed43 = t569;
    *(uint8_t*)0x7fff001fed42 = t570;
    *(uint8_t*)0x7fff001fed41 = t571;
    *(uint64_t*)0x7fff001fed40 = v6316;

    // 0x141965013: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t572;
    *(uint8_t*)0x7fff001fee16 = t573;
    *(uint8_t*)0x7fff001fee15 = t574;
    *(uint8_t*)0x7fff001fee14 = t575;
    *(uint8_t*)0x7fff001fee13 = t576;
    *(uint8_t*)0x7fff001fee12 = t577;
    *(uint8_t*)0x7fff001fee11 = t578;
    *(uint64_t*)0x7fff001fee10 = v6473;

    // 0x141965047: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v6503;

    // 0x14196504e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6556;

    // 0x141965079: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6614;

    // 0x1419650a4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t579;
    *(uint8_t*)0x7fff001fedfe = t580;
    *(uint8_t*)0x7fff001fedfd = t581;
    *(uint8_t*)0x7fff001fedfc = t582;
    *(uint8_t*)0x7fff001fedfb = t583;
    *(uint8_t*)0x7fff001fedfa = t584;
    *(uint8_t*)0x7fff001fedf9 = t585;
    *(uint64_t*)0x7fff001fedf8 = v6672;

    // 0x1419650b2: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x55;
    *(uint8_t*)0x7fff001fee26 = 0x7f;
    *(uint8_t*)0x7fff001fee25 = 0x79;
    *(uint8_t*)0x7fff001fee24 = 0xe;
    *(uint8_t*)0x7fff001fee23 = 0xfc;
    *(uint8_t*)0x7fff001fee22 = 0xe5;
    *(uint8_t*)0x7fff001fee21 = 0xc4;
    *(uint64_t*)0x7fff001fee20 = v6318;

    // 0x141965105: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x81;
    *(uint8_t*)0x7fff001fed7e = 0x3b;
    *(uint8_t*)0x7fff001fed7d = 0xcf;
    *(uint8_t*)0x7fff001fed7c = 0x4;
    *(uint8_t*)0x7fff001fed7b = 0x60;
    *(uint8_t*)0x7fff001fed7a = 0x64;
    *(uint8_t*)0x7fff001fed79 = 0x68;
    *(uint64_t*)0x7fff001fed78 = v6798;

    // 0x141965125: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6817;

    // 0x141965194: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419651d1: cmp r9, r10
    *(bytes<0>*)<sym> = v6872;

    // 0x1419651d8: cmp rdx, r10
    *(bytes<0>*)<sym> = v6914;

    // 0x141965202: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x5feb55;

    // 0x14196523a: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141965249: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141965254: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x1839b34;

    // 0x141965292: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xad;
    *(uint8_t*)0x7fff001fed5e = 0x13;
    *(uint8_t*)0x7fff001fed5d = 0x7;
    *(uint8_t*)0x7fff001fed5c = 0x36;
    *(uint8_t*)0x7fff001fed5b = 0x68;
    *(uint8_t*)0x7fff001fed5a = 0x5f;
    *(uint8_t*)0x7fff001fed59 = 0xeb;
    *(uint64_t*)0x7fff001fed58 = v7379;

    // 0x14196538b: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v7680;

    // 0x141965392: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t586;
    *(uint8_t*)0x7fff001fed56 = t587;
    *(uint8_t*)0x7fff001fed55 = t588;
    *(uint8_t*)0x7fff001fed54 = t589;
    *(uint8_t*)0x7fff001fed53 = t590;
    *(uint8_t*)0x7fff001fed52 = t591;
    *(uint8_t*)0x7fff001fed51 = t592;
    *(uint64_t*)0x7fff001fed50 = v7699;

    // 0x1419653ea: cmp r10, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x14196541f: and eax, edi
    *(bytes<0>*)<sym> = t594;

    // 0x141965421: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t595;
    *(uint8_t*)0x7fff001fedde = t596;
    *(uint8_t*)0x7fff001feddd = t597;
    *(uint8_t*)0x7fff001feddc = t598;
    *(uint8_t*)0x7fff001feddb = t599;
    *(uint8_t*)0x7fff001fedda = t600;
    *(uint8_t*)0x7fff001fedd9 = t601;
    *(uint64_t*)0x7fff001fedd8 = v7867;

    // 0x1419654ba: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t602;
    *(uint8_t*)0x7fff001fed66 = t603;
    *(uint8_t*)0x7fff001fed65 = t604;
    *(uint8_t*)0x7fff001fed64 = t605;
    *(uint8_t*)0x7fff001fed63 = t606;
    *(uint8_t*)0x7fff001fed62 = t607;
    *(uint8_t*)0x7fff001fed61 = t608;
    *(uint64_t*)0x7fff001fed60 = v7958;

    // 0x141965511: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8146;

    // 0x141965524: and eax, r9d
    *(bytes<0>*)<sym> = t609;

    // 0x14196552a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t610;
    *(uint8_t*)0x7fff001fee0e = t611;
    *(uint8_t*)0x7fff001fee0d = t612;
    *(uint8_t*)0x7fff001fee0c = t613;
    *(uint8_t*)0x7fff001fee0b = t614;
    *(uint8_t*)0x7fff001fee0a = t615;
    *(uint8_t*)0x7fff001fee09 = t616;
    *(uint64_t*)0x7fff001fee08 = v8175;

    // 0x1419655f7: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t617;
    *(uint8_t*)0x7fff001fedb6 = t618;
    *(uint8_t*)0x7fff001fedb5 = t619;
    *(uint8_t*)0x7fff001fedb4 = t620;
    *(uint8_t*)0x7fff001fedb3 = t621;
    *(uint8_t*)0x7fff001fedb2 = t622;
    *(uint8_t*)0x7fff001fedb1 = t623;
    *(uint64_t*)0x7fff001fedb0 = v8329;

    // 0x1419655fe: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8433;

    // 0x141965606: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8446;

    // 0x14196561c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x673dca64b88ae547;

    // 0x141965661: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x707fc5f35dc3c88a;

    // 0x1419656a3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb44046196301fc4d;

    // 0x141965729: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t624;
    *(uint8_t*)0x7fff001fed6e = t625;
    *(uint8_t*)0x7fff001fed6d = t626;
    *(uint8_t*)0x7fff001fed6c = t627;
    *(uint8_t*)0x7fff001fed6b = t628;
    *(uint8_t*)0x7fff001fed6a = t629;
    *(uint8_t*)0x7fff001fed69 = t630;
    *(uint64_t*)0x7fff001fed68 = v8662;

    // 0x1419657a3: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v8285;

    // 0x1419657ad: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t631;
    *(uint8_t*)0x7fff001fedee = t632;
    *(uint8_t*)0x7fff001feded = t633;
    *(uint8_t*)0x7fff001fedec = t634;
    *(uint8_t*)0x7fff001fedeb = t635;
    *(uint8_t*)0x7fff001fedea = t636;
    *(uint8_t*)0x7fff001fede9 = t637;
    *(uint64_t*)0x7fff001fede8 = v8959;

    // 0x1419657b9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t638;
    *(uint8_t*)0x7fff001fede6 = t639;
    *(uint8_t*)0x7fff001fede5 = t640;
    *(uint8_t*)0x7fff001fede4 = t641;
    *(uint8_t*)0x7fff001fede3 = t642;
    *(uint8_t*)0x7fff001fede2 = t643;
    *(uint8_t*)0x7fff001fede1 = t644;
    *(uint64_t*)0x7fff001fede0 = v8974;

    // 0x1419657c4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t645;
    *(uint8_t*)0x7fff001fed76 = t646;
    *(uint8_t*)0x7fff001fed75 = t647;
    *(uint8_t*)0x7fff001fed74 = t648;
    *(uint8_t*)0x7fff001fed73 = t649;
    *(uint8_t*)0x7fff001fed72 = t650;
    *(uint8_t*)0x7fff001fed71 = t651;
    *(uint64_t*)0x7fff001fed70 = v8987;

    // 0x1419657dd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9004;

    // 0x1419657f6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9021;

    // 0x14196580c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9038;

    // 0x141965822: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9055;

    // 0x141965851: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9108;

    // 0x141965862: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x70;
    *(uint8_t*)0x7fff001fed9e = 0xdc;
    *(uint8_t*)0x7fff001fed9d = 0xae;
    *(uint8_t*)0x7fff001fed9c = 0x99;
    *(uint8_t*)0x7fff001fed9b = 0x5b;
    *(uint8_t*)0x7fff001fed9a = 0x47;
    *(uint8_t*)0x7fff001fed99 = 0x86;
    *(uint64_t*)0x7fff001fed98 = v9137;

    // 0x14196589a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x85e29b6b6ec382f4;

    // 0x1419658db: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9252;

    // 0x14196596a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9423;

    // 0x1419659cf: cmp r11, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x141965a46: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t653;
    *(uint8_t*)0x7fff001fedfe = t654;
    *(uint8_t*)0x7fff001fedfd = t655;
    *(uint8_t*)0x7fff001fedfc = t656;
    *(uint8_t*)0x7fff001fedfb = t657;
    *(uint8_t*)0x7fff001fedfa = t658;
    *(uint8_t*)0x7fff001fedf9 = t659;
    *(uint64_t*)0x7fff001fedf8 = v9691;

    // 0x141965afd: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t653;
    *(uint8_t*)0x7fff001fee46 = t654;
    *(uint8_t*)0x7fff001fee45 = t655;
    *(uint8_t*)0x7fff001fee44 = t656;
    *(uint8_t*)0x7fff001fee43 = t657;
    *(uint8_t*)0x7fff001fee42 = t658;
    *(uint8_t*)0x7fff001fee41 = t659;
    *(uint64_t*)0x7fff001fee40 = v9691;

    // 0x141965b00: mov qword ptr [r9 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t660;
    *(uint8_t*)0x7fff001fee4e = t661;
    *(uint8_t*)0x7fff001fee4d = t662;
    *(uint8_t*)0x7fff001fee4c = t663;
    *(uint8_t*)0x7fff001fee4b = t664;
    *(uint8_t*)0x7fff001fee4a = t665;
    *(uint8_t*)0x7fff001fee49 = t666;
    *(uint64_t*)0x7fff001fee48 = v9925;

    // 0x141965b29: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9561;

    // 0x141965b3d: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t667;
    *(uint8_t*)0x7fff001fee76 = t668;
    *(uint8_t*)0x7fff001fee75 = t669;
    *(uint8_t*)0x7fff001fee74 = t670;
    *(uint8_t*)0x7fff001fee73 = t671;
    *(uint8_t*)0x7fff001fee72 = t672;
    *(uint8_t*)0x7fff001fee71 = t673;
    *(uint64_t*)0x7fff001fee70 = v10036;

    // 0x141965b7e: cmp r11, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x141965b8b: cmp r11, rax
    *(bytes<0>*)<sym> = v10103;

    // 0x141965b91: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t674;
    *(uint8_t*)0x7fff001fee96 = t675;
    *(uint8_t*)0x7fff001fee95 = t676;
    *(uint8_t*)0x7fff001fee94 = t677;
    *(uint8_t*)0x7fff001fee93 = t678;
    *(uint8_t*)0x7fff001fee92 = t679;
    *(uint8_t*)0x7fff001fee91 = t680;
    *(uint64_t*)0x7fff001fee90 = v10071;

    // 0x141965be3: mov qword ptr [r9 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t681;
    *(uint8_t*)0x7fff001fef2e = t682;
    *(uint8_t*)0x7fff001fef2d = t683;
    *(uint8_t*)0x7fff001fef2c = t684;
    *(uint8_t*)0x7fff001fef2b = t685;
    *(uint8_t*)0x7fff001fef2a = t686;
    *(uint8_t*)0x7fff001fef29 = t687;
    *(uint64_t*)0x7fff001fef28 = v10278;

    // 0x141965c55: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t688;
    *(uint8_t*)0x7fff001fef36 = t689;
    *(uint8_t*)0x7fff001fef35 = t690;
    *(uint8_t*)0x7fff001fef34 = t691;
    *(uint8_t*)0x7fff001fef33 = t692;
    *(uint8_t*)0x7fff001fef32 = t693;
    *(uint8_t*)0x7fff001fef31 = t694;
    *(uint64_t*)0x7fff001fef30 = v10410;

    // 0x141965c71: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t695;
    *(uint8_t*)0x7fff001fefb6 = t696;
    *(uint8_t*)0x7fff001fefb5 = t697;
    *(uint8_t*)0x7fff001fefb4 = t698;
    *(uint8_t*)0x7fff001fefb3 = t699;
    *(uint8_t*)0x7fff001fefb2 = t700;
    *(uint8_t*)0x7fff001fefb1 = t701;
    *(uint64_t*)0x7fff001fefb0 = v10445;

    // 0x141965cf3: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10577;

    // 0x141965d05: add ecx, 0x8d111bf5
    *(bytes<0>*)<sym> = t702;

    // 0x141965d14: mov dword ptr [r9 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0x72eee40b;

    // 0x141965d3c: lea edx, [rsi - 0x78242589]
    *(bytes<0>*)<sym> = t703;

    // 0x141965d4b: mov dword ptr [r9 + 0x1a4], edx
    *(uint32_t*)0x7fff001fefe4 = 0x78242589;

    // 0x141965d56: add esi, 0xb3509b64
    *(bytes<0>*)<sym> = t704;

    // 0x141965d65: mov dword ptr [r9 + 0x1a8], esi
    *(uint32_t*)0x7fff001fefe8 = 0x4caf649c;

    // 0x141965d6c: mov dword ptr [r9 + 0x1ac], 0x233af01e
    *(uint32_t*)0x7fff001fefec = 0x233af01e;

    // 0x141965d7e: mov qword ptr [r9 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t705;
    *(uint8_t*)0x7fff001feff6 = t706;
    *(uint8_t*)0x7fff001feff5 = t707;
    *(uint8_t*)0x7fff001feff4 = t708;
    *(uint8_t*)0x7fff001feff3 = t709;
    *(uint8_t*)0x7fff001feff2 = t710;
    *(uint8_t*)0x7fff001feff1 = t711;
    *(uint64_t*)0x7fff001feff0 = v10729;

    // 0x1404026e1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x26;
    *(uint64_t*)0x7fff001fee38 = 0x1404026e6;

    // 0x1404026ee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x26;
    *(uint64_t*)0x7fff001feff8 = 0x1404026f2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t712;
    *(uint8_t*)0x7fff001feff6 = t713;
    *(uint8_t*)0x7fff001feff5 = t714;
    *(uint8_t*)0x7fff001feff4 = t715;
    *(uint8_t*)0x7fff001feff3 = t716;
    *(uint8_t*)0x7fff001feff2 = t717;
    *(uint8_t*)0x7fff001feff1 = t718;
    *(uint64_t*)0x7fff001feff0 = v10998;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t719;
    *(uint8_t*)0x7fff001fefee = t720;
    *(uint8_t*)0x7fff001fefed = t721;
    *(uint8_t*)0x7fff001fefec = t722;
    *(uint8_t*)0x7fff001fefeb = t723;
    *(uint8_t*)0x7fff001fefea = t724;
    *(uint8_t*)0x7fff001fefe9 = t725;
    *(uint64_t*)0x7fff001fefe8 = v11006;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t726;
    *(uint8_t*)0x7fff001fefe6 = t727;
    *(uint8_t*)0x7fff001fefe5 = t728;
    *(uint8_t*)0x7fff001fefe4 = t729;
    *(uint8_t*)0x7fff001fefe3 = t730;
    *(uint8_t*)0x7fff001fefe2 = t731;
    *(uint8_t*)0x7fff001fefe1 = t732;
    *(uint64_t*)0x7fff001fefe0 = v11038;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t733;
    *(uint8_t*)0x7fff001fefde = t734;
    *(uint8_t*)0x7fff001fefdd = t735;
    *(uint8_t*)0x7fff001fefdc = t736;
    *(uint8_t*)0x7fff001fefdb = t737;
    *(uint8_t*)0x7fff001fefda = t738;
    *(uint8_t*)0x7fff001fefd9 = t739;
    *(uint64_t*)0x7fff001fefd8 = v11036;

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
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;
```
